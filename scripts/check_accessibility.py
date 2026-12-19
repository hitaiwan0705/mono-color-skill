#!/usr/bin/env python3
"""Screen declared visual placements and review evidence; never certify WCAG compliance."""
import argparse
import itertools
import json
import math
from pathlib import Path
from select_palette import contrast, HEX

NORMAL = 4.5
LARGE = 3.0
NON_TEXT = 3.0
REQUIRED = {
    "all": ("color_independent_meaning", "readable_hierarchy", "grayscale_and_cvd_review",
            "actual_artwork_review", "exact_text_review"),
    "print": ("physical_proof", "viewing_distance_and_lighting"),
    "digital": ("text_equivalent", "semantic_reading_order", "resize_and_reflow",
                "text_spacing", "keyboard_focus_and_targets"),
}

def valid_hex(h):
    return isinstance(h, str) and bool(HEX.fullmatch(h.upper()))

def evaluate_pair(foreground, background, kind="text", font_px=None, bold=False):
    if not valid_hex(foreground) or not valid_hex(background):
        raise ValueError("Use opaque sRGB #RRGGBB colors")
    if kind not in ("text", "graphic"):
        raise ValueError("kind must be text or graphic")
    if font_px is not None and (not isinstance(font_px, (int,float)) or isinstance(font_px,bool)
                                or not math.isfinite(font_px) or font_px <= 0):
        raise ValueError("font_px must be a positive finite number")
    if not isinstance(bold, bool):
        raise ValueError("bold must be boolean")
    # WCAG large-scale: 18 pt regular / 14 pt bold, equivalent to 24 / 18.667 CSS px.
    # Missing rendered size is conservatively ordinary text.
    large = kind == "text" and font_px is not None and font_px >= (14*4/3 if bold else 24)
    minimum = NON_TEXT if kind == "graphic" else LARGE if large else NORMAL
    ratio = contrast(foreground, background)
    return {"foreground": foreground.upper(), "background": background.upper(),
            "ratio": round(ratio, 4), "minimum": minimum, "passes": ratio >= minimum,
            "kind": kind, "large_text": large}

def palette_matrix(inks, paper):
    return [
        {"foreground": a, "background": b, "ratio": round(contrast(a,b),4),
         "normal_text_aa": contrast(a,b)>=NORMAL,
         "large_text_or_essential_graphic_aa": contrast(a,b)>=LARGE,
         "normal_text_aaa": contrast(a,b)>=7}
        for a,b in itertools.combinations(dict.fromkeys([paper,*inks]),2)
    ]

def audit(manifest):
    medium = manifest.get("medium")
    if medium not in ("print","digital","both"):
        raise ValueError("medium must be print, digital or both")
    applicable = list(REQUIRED["all"])
    for m in ("print","digital"):
        if medium in (m,"both"): applicable.extend(REQUIRED[m])
    findings = []
    elements = manifest.get("elements", [])
    if not isinstance(elements,list) or not elements:
        findings.append({"id":"placements","status":"pending","reason":"No actual essential placements declared"})
    for element in elements:
        ident=element["id"]
        backgrounds=element.get("backgrounds")
        if not backgrounds:
            findings.append({"id":ident,"status":"pending","reason":"Actual adjacent/background colors not verified"})
            continue
        if not isinstance(backgrounds,list):
            raise ValueError("backgrounds must be a list of actual colors")
        pairs=[evaluate_pair(element["foreground"],b,element.get("kind","text"),
                             element.get("font_px"),element.get("bold",False)) for b in backgrounds]
        findings.append({"id":ident,"status":"pass" if all(p["passes"] for p in pairs) else "fail","pairs":pairs})
    manual=manifest.get("review",{})
    for key in applicable:
        entry=manual.get(key,{})
        status=entry.get("status","pending")
        evidence=entry.get("evidence","").strip()
        if status not in ("pass","fail","pending","not_applicable"):
            raise ValueError("Invalid review status for "+key)
        if status in ("pass","not_applicable") and not evidence:
            status="pending"
        # Core visual safeguards cannot be waived.
        if status=="not_applicable" and key in REQUIRED["all"]:
            status="pending"
        findings.append({"id":key,"status":status,"evidence":evidence})
    statuses={f["status"] for f in findings}
    return {"scope":"Declared sRGB comparisons and recorded review only; no WCAG conformance certification",
            "status":"fail" if "fail" in statuses else "pending" if "pending" in statuses else "reviewed",
            "findings":findings}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    args=p.parse_args()
    try:
        r=audit(json.loads(args.manifest.read_text(encoding="utf-8")))
        print(json.dumps(r,ensure_ascii=False,indent=2))
        raise SystemExit(0 if r["status"]=="reviewed" else 1)
    except (ValueError,KeyError,TypeError) as e:
        p.error(str(e))
