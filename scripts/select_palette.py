#!/usr/bin/env python3
"""Deterministic color recommendation for a structured brief."""
import argparse
import json
import re
from pathlib import Path

CATALOG = json.loads((Path(__file__).resolve().parents[1] / "design-system/colors.json").read_text())
INKS = {i["id"]: i for i in CATALOG["inks"]}
SUBSTRATES = {i["id"]: i["hex"] for i in CATALOG["substrates"]}
HEX = re.compile(r"^#[0-9A-F]{6}$")
FAMILIES = {
    "blue": ["cobalt", "royal_blue", "powder_blue", "electric_blue", "ultramarine", "slate_blue", "cyan"],
    "green": ["botanical_green", "mint_green", "forest_green"],
    "red": ["signal_red", "oxblood", "brick_red"],
    "orange": ["terracotta", "safety_orange", "tangerine"],
    "purple": ["aubergine"],
    "black": ["charcoal", "carbon", "mint_charcoal"],
}

def luminance(h):
    c = [int(h[i:i+2], 16)/255 for i in (1,3,5)]
    c = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]
    return sum(a*b for a,b in zip(c,[.2126,.7152,.0722]))

def contrast(a,b):
    x,y = sorted([luminance(a),luminance(b)])
    return (y+.05)/(x+.05)

def select(tags=(), mode="two", substrate="substrate_neutral_white", explicit=(), family=None):
    tags = set(t.lower() for t in tags) or {"neutral","legible"}
    paper = SUBSTRATES[substrate]
    explicit = tuple(dict.fromkeys(h.upper() for h in explicit))
    if len(explicit)>2 or any(not HEX.fullmatch(h) for h in explicit):
        raise ValueError("Supply one or two valid #RRGGBB inks")
    if explicit and family:
        raise ValueError("Use explicit inks or family, not both")
    if explicit: mode = "one" if len(explicit)==1 else "two"
    if family: mode = "one"
    count = 1 if mode=="one" else 2
    def result(pid, hexes, score, print_mode):
        text_ink = max(hexes,key=lambda h:contrast(h,paper))
        ratio = contrast(text_ink,paper)
        from check_accessibility import palette_matrix
        return dict(palette_id=pid,ink_hexes=hexes,mode=print_mode,score=score,
                    text_plate=text_ink,contrast=round(ratio,2),passes_text_contrast=ratio>=CATALOG["selection"]["minimum_text_contrast"],
                    accessibility_status="candidate_only" if ratio>=4.5 else "requires_remediation",
                    contrast_pairs=palette_matrix(hexes,paper))
    candidates=[]
    for p in CATALOG["palettes"]:
        ids=p["ink_ids"]; hexes=[INKS[i]["hex"] for i in ids]
        if len(ids)!=count or (explicit and set(hexes)!=set(explicit)): continue
        if family and not any(i.removeprefix("ink_") in FAMILIES[family] for i in ids): continue
        score=CATALOG["selection"]["tag_weight"]*len(tags.intersection(p["intent_tags"]))
        c=result(p["id"],hexes,score,p["mode"])
        if c["passes_text_contrast"] or explicit: candidates.append(c)
    if explicit and not candidates:
        candidates=[result("custom",list(explicit),0,"pure one-ink" if count==1 else "complementary duotone")]
    candidates.sort(key=lambda c:(-c["score"],c["palette_id"]))
    warning=None
    if not candidates:
        warning="No catalog candidate meets the contrast target; request a darker hue-family ink or use paper knockout if readable."
    elif not candidates[0]["passes_text_contrast"]:
        warning="Explicit colors retained; essential text needs a contrast remedy or revised color approval before accessible release."
    elif candidates[0]["score"]==0 and not explicit:
        warning="No intent-tag match; refine tags before committing this candidate."
    return dict(tags=sorted(tags),substrate_hex=paper,selected=candidates[0] if candidates else None,
                alternative=candidates[1] if len(candidates)>1 else None,warning=warning)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tags",nargs="+",default=[])
    parser.add_argument("--mode",choices=["one","two"],default="two")
    parser.add_argument("--substrate",choices=SUBSTRATES,default="substrate_neutral_white")
    parser.add_argument("--ink",action="append",default=[])
    parser.add_argument("--family",choices=FAMILIES)
    a=parser.parse_args()
    try: print(json.dumps(select(a.tags,a.mode,a.substrate,a.ink,a.family),indent=2))
    except ValueError as e: parser.error(str(e))
