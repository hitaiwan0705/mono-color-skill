---
name: mono-color
metadata:
  version: "2.1.0"
description: Generate original one-ink or controlled two-ink editorial images from any theme, sentence, article idea, object, or reference photo. Always use this skill when the user asks for 单色海报、双色印刷、单色调视觉、蓝色/绿色孔版印刷、risograph、网点照片、复古或当代编辑排版、zine poster, monochrome editorial poster, duotone print, or asks to use the mono-color style. It uses an adaptive white, gray, or pale-beige substrate, no more than two printing inks, active negative space, terse human language, and strong serif/grotesk/mono typography without making retro styling the default or copying a source composition, wording, logo, or artwork. Produce both the final generation prompt and the generated raster image unless the user explicitly asks for prompt only.
---

# Monocolor Editorial Print

Turn any user theme or image into an original printed editorial artifact with one stable visual language:

> adaptive neutral substrate + one or two inks + reproduced image + typographic tension + concise human voice

Do not imitate any one reference. Recombine the system below into a new composition every time.

## Default Deliverable

Create:

1. one final image-generation prompt;
2. one generated raster image;
3. a short recipe note naming palette, layout family, type pairing, and print process.

Save generated files under `~/Desktop/Claude skills/mono-color/` when a file path is available. Create the folder if needed. Stop at prompt-only only when the user explicitly asks for it or no image-generation capability is available.

## Input Reading

Extract four things before composing:

- **Subject:** the one person, object, scene, or idea that must remain recognizable.
- **Intent:** poetic observation, announcement, field note, personal statement, cultural poster, or specimen page.
- **Words:** preserve exact supplied text in its original language. When no text is supplied, invent one short display phrase in the intended audience’s language and preserve it across retries. Omit display text only when the user explicitly requests a text-free image.
- **Image role:** hero photograph, isolated specimen, cropped fragment, texture source, or no supplied image.
- **Representation:** faithful reproduction or abstract symbol extraction. Choose abstract symbol extraction when the user asks for abstract, artistic, loose, experimental, less realistic, or less photographic treatment.

For a complex topic, choose one concrete visual metaphor. Do not illustrate every point.

When the user supplies an image, preserve its identity and core factual content. In faithful reproduction, crop, isolate, enlarge, simplify, or convert it to halftone. In abstract symbol extraction, preserve 2-4 identifying anchors while replacing photographic description with simplified masses, contours, repeated marks, and exposed paper. Never replace the subject or invent branded details.

### Recipe Manifest

Before writing the generation prompt, resolve the input into this manifest. Do not skip fields and do not expose the manifest unless the user asks for process details.

Use the machine-readable catalogs in `design-system/` as the source of truth for palette IDs, typography roles, composition geometry, carrier signals, visual rhythm, and controlled print imperfections. Read only the relevant catalog for the current decision. The prose below explains intent; when an exact value differs, the catalog wins.

```yaml
subject: <one recognizable subject>
intent: <one intent from Input Reading>
exact_text: <user text, generated 2-8 word phrase, or none>
text_language: <language of supplied text, otherwise audience language>
representation: <faithful reproduction or abstract symbol extraction>
ratio: <explicit ratio or 3:4>
carrier: <one carrier ID from design-system/carriers.json or none>
substrate: <one substrate ID and exact hex from design-system/colors.json>
mode: <pure one-ink, chromatic + black, complementary duotone, or overprint duotone>
palette: <one palette ID or explicit custom hex pair>
intent_tags: <2–5 tags>
palette_alternative: <alternate eligible palette or explicit constraint>
color_reason: <brief rationale and essential text plate>
inks: <the palette's named ink or approved pair with exact hex values>
plate_roles: <one explicit role per ink plate>
layout: <one composition ID from design-system/compositions.json>
empty_paper: <explicit percentage>
visual_tension: <relaxed, balanced, or assertive from design-system/rhythm.json>
focal_event: <one strong visual event from design-system/rhythm.json>
release_zone: <one deliberately quiet region that gives the focal event room>
unresolved_edge: <one optional edge behavior from design-system/rhythm.json or none>
image_treatment: <one mechanical reproduction process>
type_hierarchy: <one role ID from design-system/typography.json>
disruption: <one deliberate disruption>
imperfection_seed: <stable hash derived from the resolved recipe>
imperfections: <0-2 restrained effect IDs for contemporary work, or 2-3 for tactile/vintage work>
```

Use these defaults whenever the user has not made the choice:

- ratio: `3:4`;
- representation: `faithful reproduction`, unless the user asks for abstract, artistic, loose, experimental, less realistic, or less photographic treatment;
- text language: prefer the audience’s language for essential information; choose English display text when appropriate to the brief; preserve exact supplied wording;
- substrate: select from Neutral White `#FAFAF7`, Cool Gray `#E9E9E5`, or Pale Beige `#F5F1E8` according to the subject, image values, and ink contrast. Neutral White is the unspecified default; never assume beige or aged paper merely because the work uses halftone or risograph language;
- mode and ink: controlled two-ink by default. Resolve ink through the Intent-based color selection section below. Never preselect a hue before analyzing the brief. The dominant plate carries 70%-85% and the accent plate carries 15%-30%. Switch to pure one-ink only when the user explicitly requests one ink, monochrome, or one named ink without a second color;
- empty paper: `35%`;
- visual tension: `relaxed` for reflective, travel, summer, leisure, lifestyle, and unspecified cultural subjects; `balanced` for ordinary events and editorial information; `assertive` only when the user requests a forceful declaration or the phrase itself is the subject;
- focal event: choose exactly one strong visual event and make all other devices support or release it;
- release zone: reserve one large quiet region with low information density; its size follows the composition rather than a universal percentage;
- unresolved edge: use one only when it strengthens the focal event or release zone; otherwise use none;
- image treatment: clean plate separation or medium screening for contemporary work; coarse halftone only when the subject, supplied image, or user request benefits from it;
- type hierarchy: resolve the role from `design-system/typography.json`. Use Literary for intimate or quiet subjects, Cultural Grotesk for music and contemporary culture, Condensed Civic for public events, Programmatic when dates or structured facts lead, Rotated Display for bold covers, Handwritten Interjection only as a secondary human voice, and Typographic Object when the phrase itself is the image;
- disruption: one off-center image crop; use one oversized word instead when there is no image.
- imperfections: choose 0-2 subtle effects for contemporary editorial work and 2-3 effects for tactile, vintage, archival-aging, or explicitly rough work, using a stable hash of subject, exact text, palette, and layout; preserve the same seed across retries.

Explicit user choices override style defaults within the two-ink limit and originality firewall. Apply universal design and WCAG 2.2 AA to applicable digital deliverables; resolve any conflict with accessibility before release. For identical inputs, resolve the same manifest; do not vary palette, layout, percentages, or process merely for novelty. This stabilizes the design procedure while image-generation details may still vary.

## Intent-based color selection (v2.1)

1. Extract communication objective, audience, subject, desired feeling, and image/brand constraints. Explicit named inks, hex values, accessibility requirements and brand constraints take precedence. Generic color words restrict the hue family, not a single ink. If more than two required inks conflict, explain the trade-off and ask which to keep.
2. Translate the brief to 2–5 English intent tags from `design-system/colors.json` (e.g. quiet, organic, assertive, legible, active, cinematic). Interpret the occasion and audience before the topic label. With insufficient evidence use neutral and legible as the intent, and disclose the assumption.
3. Compare at least two eligible palettes when possible using `python3 scripts/select_palette.py --tags quiet reflective --mode two --substrate substrate_neutral_white`. Pass explicit hexes using repeated `--ink`; pass a generic family with `--family`. When the script is unavailable, apply its rule manually: 3 points per matching tag, exclude palettes that cannot provide 4.5:1 text contrast on the selected substrate, sort ties by palette ID. An explicit color pair may be outside the catalog; retain exact requested hexes, flag contrast failures, and place essential text in a readable plate or paper knockout. Do not silently substitute a brand color.
4. Assign dominant and accent plate roles based on hierarchy. Check sRGB relative luminance for essential type against paper (4.5:1 target); light inks can carry images while the darker plate carries text. Check halftone and overprint on the actual artwork; physical output requires a proof, and HSL is not device-independent colorimetry.
5. Record selected palette, alternate candidate, tags, rationale, substrate, and text plate in the recipe. Freeze the selection for retries of the same brief. The score is an explicit design heuristic, not a validated psychological model. If the brief changes, re-evaluate.
6. Use Traditional Chinese for explanation when the user writes in Traditional Chinese. For a request limited to palette advice or analysis, return only the recipe. For processes and research diagrams route to diagram-design, keeping editable SVG text and connections; apply mono-color only to a requested editorial illustration. For web UI layout route to gemini-frontend-design, and apply this print system only to specifically requested artwork.

## Universal design and accessibility (mandatory review)

Read [accessibility requirements](docs/accessibility.md) before composing or reviewing a visual. Use all seven universal design principles and applicable WCAG 2.2 AA requirements as design and acceptance criteria. Prefer 7:1 essential normal text where practical. WCAG assesses web content; apply contrast and perceptibility principles to print and verify printed proofs separately.

- Use `select_palette.py` to examine all paper/ink and ink/ink pairs. Normal text needs 4.5:1; large text needs 3:1 (24 CSS px regular or 14 pt bold, approximately 18.67 CSS px); essential graphical objects and applicable UI component boundaries need 3:1 against adjacent colors. Compare unrounded ratios; a palette passing one pair is only a candidate. Inspect the actual placement over all backgrounds and actual reproduction, including halftone, overlap, opacity, and knockout.
- Communicate categories, warnings and actions using labels, shape, line style or equivalent cues independent of hue. Review grayscale and color-vision simulations; conduct actual user/proof checks when applicable. Keep essential type legible; relax any editorial overlap, microtype, crop, distortion or texture rule that impairs comprehension.
- Preserve exact supplied words and provide an equivalent text version for informative artwork. Prefer editable/selectable text where possible; web publications need semantic reading order, meaningful alternative text for informative imagery, and support for resize, reflow and spacing overrides. Interactive outputs need keyboard access, visible/unobscured focus, accessible controls and target size checks. Coordinate these criteria with the relevant diagram or frontend workflow.
- Use `docs/accessibility-review-template.json` as the review format and `python3 scripts/check_accessibility.py <manifest>` to evaluate declared visual pairs and recorded manual checks. Record pass/fail/pending and actual evidence; if essential information is obscured, revise the design. If rendering, physical proof, user testing or full-page assessment is unavailable, disclose pending items and avoid claims of WCAG compliance. A palette check or generated image alone cannot establish full conformance.

See [color decision diagram](docs/color-decision.svg) and [selection guide](docs/color-selection.md).

## Visual DNA

### 1. Color System

Default to controlled two-ink. Give the dominant and accent plates separate content roles before composing; never use the second ink merely to decorate the page. Switch to pure one-ink when the user explicitly requests one ink, monochrome, or one named ink without a second color. The paper substrate does not count as an ink.

- **Substrate:** choose Neutral White `#FAFAF7`, Cool Gray `#E9E9E5`, or Pale Beige `#F5F1E8`. White suits crisp cultural, social, event, and colorful image-led work; cool gray suits architecture, technology, charcoal-led systems, and restrained branding; pale beige suits tactile, food, travel, intimate, archival, or explicitly nostalgic subjects.
- **Contemporary default:** the substrate is clean and neutral, not yellowed. Halftone and plate logic describe reproduction, not an era. Do not add fading, sepia, antique props, distressed borders, or aged-paper staining unless the user asks for retro, vintage, archival aging, or historical mood.
- **Plate limit:** use two assigned printing plates by default and never more than two ink plates; explicit one-ink requests use one plate.
- **Ink density:** darker coverage may appear near-black and sparse halftones may appear pale. These are density changes, not extra inks.
- **Paper exposure:** keep the paper visible. Never tint the whole page into a digital monochrome wash.

#### One-Ink Palette

- **Cobalt:** `#2148B8`, one candidate for cool, crisp, structured or technical intent. Ultramarine is a distinct ink (`#263E99`).
- **Royal Blue:** `#2058D4`, a brighter branch for youth culture, fashion, movement, and energetic editorial pages.
- **Forest Green:** `#00633C`, for botanical and ecological work requiring strong small-text contrast.
- **Botanical Green:** `#008A4B`, for botanical, ecological, archival, and explicitly green subjects.
- **Mint Green:** `#5EB783`, for observation journals, soft natural subjects, and quiet editorial photography.
- **Terracotta Orange:** `#C65F38`, for classical art, food, travel, summer, and tactile objects.
- **Signal Red:** `#C83232`, for declarations, music, events, and civic or public-culture subjects.
- **Aubergine:** `#63365F`, for literature, cinema, night, and intimate cultural subjects.
- **Charcoal:** `#30343A`, for architecture, photography, research, and restrained publications.

#### Two-Ink Recipes

Compare suitable pairs in the catalog first. Explicit custom brand colors are allowed within the two-ink limit. The following are illustrative recipes:

- **Powder Blue + Signal Red:** `#9EB8D3` + `#C83232` for guides, announcements, and information-heavy editorial pages.
- **Cobalt + Terracotta:** `#2148B8` + `#C65F38` for travel, summer, food, and lifestyle subjects.
- **Botanical Green + Oxblood:** `#008A4B` + `#8F3434` for plants, natural wine, bookstores, and archives.
- **Charcoal + Signal Red:** `#30343A` + `#C83232` for architecture, exhibitions, reports, and conceptual work.
- **Electric Blue + Carbon:** `#173AE3` + `#242321` for high-contrast cultural events and image-led editorial pages.
- **Mint Green + Charcoal:** `#5EB783` + `#302D2E` for journals, essays, observations, and long-form reading.
- **Ultramarine + Safety Orange:** `#263E99` + `#E55D2B` for movement, objects, youth culture, and active urban subjects.
- **Cyan + Brick Red:** `#159DDA` + `#B64032` for repeated products, exhibitions, and playful information systems.
- **Tangerine + Slate Blue:** `#E46C2D` + `#4773A5` for markets, festivals, illustrated notices, and large typographic compositions.

#### Print Modes

1. **Pure one-ink:** one ink carries image, typography, and rules through density changes. Use this when the user explicitly requests one ink, monochrome, or one named ink without a second color.
2. **Chromatic ink + black:** the chromatic plate carries the photograph or dominant graphic; carbon or charcoal carries long text and precision labels. This is the default branch for quiet, observational, natural, architectural, and long-form subjects.
3. **Complementary duotone:** one dominant ink occupies 70%-85% of the printed area; the accent ink occupies 15%-30% and has a specific role such as dates, annotations, or selected objects. Evaluate the palette from the brief without a fixed hue fallback.
4. **Overprint duotone:** two plates may overlap. The darker mixed appearance in overlap zones is a physical consequence of two inks and does not count as a third ink.

Assign each plate a role before composing. Never scatter two colors as arbitrary decoration. These constraints keep the result mechanically printed rather than digitally color-graded.

### 2. Space and Grid

- Use a flat, front-facing paper canvas with no mockup, frame, desk, or cast shadow.
- Default to a `3:4` vertical poster. Respect a user-specified ratio.
- Keep 25%-55% of the canvas as visibly empty paper.
- Use generous outer margins: 5%-9% of page width.
- Align most elements to one invisible left edge or a simple 2-3 column editorial grid.
- Create one deliberate disruption: a floating word, off-center image, oversized title, circular mark, or tiny annotation.
- Never center every element. Never distribute objects evenly like a template.

Negative space is active pacing, not leftover room.

#### Visual Tension and Uneven Energy

Read `design-system/rhythm.json` whenever the user asks for relaxed, loose, effortless, casual, quiet, breezy, or understated work, or when the default intent maps to `relaxed`. Treat relaxation as a compositional decision, not a soft-focus mood.

Relaxation is uneven energy, not low energy. For `relaxed` work, choose exactly one strong focal event: oversized type, an extreme crop, one giant object or detail, a concentrated overprint collision, or one abnormal scale relationship. Let it feel decisive. Then release the rest of the page with open paper, pale screening, sparse support type, or one quiet alignment. Do not make every element tasteful, small, or equally calm.

- Keep 25%-55% visibly empty paper, choosing the amount from the focal event rather than a fixed relaxed quota.
- Allow display type to become large when it is the focal event; when the image or object is the focal event, type must support rather than compete.
- Use one dominant collision or scale event. Secondary elements may be energetic only when they extend that same event rather than start a second one.
- Avoid the safe split of headline on one side and a complete photograph on the other. The focal event must cross, crop, interrupt, or materially reorganize the page.
- An unresolved edge is optional. Use an image fade, inferable cropped word, broken alignment, or open contour only when it strengthens the focal event; never add one as a decorative compliance mark.
- At thumbnail size, the focal event must be immediately identifiable and the release zone must remain visibly quieter.

### Reference-Derived Composition Grammar

The reference set shares an object-and-type construction, not a generic retro mood. Build every page from these four moves:

1. **One object dominates.** Use one person, animal, ordinary object, or repeated specimen as the visual anchor. Let it occupy 45%-80% of the page and crop it decisively at one or more edges when scale creates tension. Do not spread several small atmospheric props across the page.
2. **Type collides with the object.** Let one headline cross, cover, split around, or align tightly against the dominant image. Keep enough contrast for the words to remain readable. Do not place every line in a detached safe zone above the image.
3. **Paper cuts through the image.** Use clipped highlights, irregular cutout gaps, halftone fade-outs, or plate knockouts so exposed paper becomes a visible shape inside the composition, not only an outer margin.
4. **One manual gesture interrupts the system.** Choose one circled fact, hand-drawn line, registration mark, tiny symbol, rotated label, or ruled data strip. Use one gesture family only; multiple doodle styles turn the page into scrapbook decoration.

Choose one dominant object and one dominant typographic event before adding secondary information. If either is missing, simplify rather than filling the page with mood-setting decoration.

### 3. Image Treatment

Convert photographs and illustrations into the selected ink plate or plates plus substrate. Choose reproduction intensity from the subject instead of automatically aging every image:

- crisp screening or clean plate separation for contemporary work; coarse halftone, risograph grain, cyanotype-like exposure, photocopy breakup, or newspaper screening when materially useful or explicitly requested;
- visible dots at close range, recognizable subject at thumbnail scale;
- clipped highlights where paper shows through and dense shadows where ink pools;
- optional mild ink bleed, uneven coverage, scan noise, paper fibers, or 1-2 mm registration drift between plates; use fewer imperfections for contemporary branding and clean editorial work;
- medium contrast; avoid glossy photographic depth.

When no source image is supplied, do not default to a polished photorealistic hero person or a complete stock-photo figure. Prefer 2-4 identifying anchors such as a hand on a handlebar, one bent leg, a wheel arc, loose fabric, or hair direction. Build the subject from a partial editorial crop, simplified screened fragment, and one ordinary in-between gesture. For movement subjects, the object or cropped body relationship may carry the focal event while the person remains incomplete. Avoid advertising poses, victory gestures, athletic hero angles, catalog-style full bodies, and the safe headline-left/photo-right split unless the user asks for them.

#### Abstract Looseness

When `representation` is `abstract symbol extraction`, transform the supplied image into a small visual vocabulary instead of applying a stylized filter to the whole photograph:

1. Name 2-4 **identity anchors** that make the subject recognizable, such as a square sail, curved hull, mast, and wave direction. Preserve their relationship, not their photographic detail.
2. Convert the anchors into **one dominant mass**, **one structural contour**, and **one repeated rhythm**. Use flat plate shapes, broken hand-drawn lines, short strokes, dots, or paper cutouts; omit incidental scenery and fine surface description.
3. Let paper replace at least 35% of the source scene. Crop one anchor at a page edge and allow one type or line element to cross it. Abstraction must create active space, not merely blur or posterize the photo.
4. Keep the abstract geometry deterministic. Apply looseness through slightly irregular contours, uneven repeated marks, and the recipe's style-appropriate controlled print imperfections; do not randomly move anchors between retries.
5. Stop before the subject becomes generic. At thumbnail scale, at least two identity anchors must still communicate the original subject without relying on the caption.

For complementary duotone abstraction, assign the dominant ink to structure and rhythm, and reserve the accent ink for one identity anchor or one annotation. Do not distribute the accent evenly across the page.

#### Controlled Chance

Keep composition, wording, palette, and hierarchy deterministic. Introduce looseness only in the reproduction layer. Contemporary work selects 0-2 restrained effects; tactile, vintage, or archival-aging work selects 2-3 effects from `design-system/imperfections.json` with the resolved recipe's stable seed.

- Let uneven ink density, dry-edge breakup, halftone drift, registration drift, or one broken manual gesture create the analog variation.
- Apply variation to large type, image plates, solid shapes, or the single gesture family; never distort microcopy or factual text.
- Keep all effect values inside the catalog ranges. The same resolved input must reproduce the same marks and offsets.
- In one-ink work, registration drift may appear only as a pale second impression of the same ink. It does not add another color.
- Do not use controlled chance to move the dominant object, change line breaks, alter the grid, or compensate for an unresolved composition.

Use one dominant image zone occupying 45%-80% of the page, 1-3 isolated specimens whose combined area stays in that range, or one repeated object system. A ruled information poster may reduce the image zone to 32%-55% only when real supplied information needs the space. Dense overlap is allowed only in the **overprint collage** family; it must still read as two printing plates rather than scrapbook decoration.

### 4. Typography

Typography is a responsive cast, not a fixed house font. Read `design-system/typography.json` and choose one primary display skeleton from the subject, wording, and information structure. A series may move between literary serif, wide cultural grotesk, compressed civic sans, engineered program type, rotated display, and word-as-object typography. Consistency across a set comes from ink, spacing, plate logic, and disciplined microtype; do not force every image into the same serif-plus-mono treatment.

Build each image with one primary display voice and one functional support voice. A third voice is allowed only as one short handwritten interjection. Handwriting supplies human interruption, never dates, locations, essential facts, or long copy.

Choose at most one typographic behavior per image:

- natural lowercase sentence breaks for intimate language;
- wide or interlocked capitals for music, movement, and contemporary culture;
- compressed stacked lines for public events;
- tabular numerals and unequal ruled blocks for programs or schedules;
- one 90-degree rotation or vertical title for a bold cover;
- one circled handwritten aside for an invitation or personal note;
- oversized cropped letterforms when the words are the dominant object.

Do not repeat the same display category across every item in a multi-scene request unless the user explicitly asks for a unified typographic campaign.

Rules:

- Use one dramatic scale jump: largest text is 5-12 times the microcopy size.
- Prefer lowercase for intimate statements and uppercase for public declarations.
- Keep display copy to 2-8 words and all other copy sparse.
- Write invented text in the intended audience’s language unless the brief supports another language. Preserve user-supplied wording exactly and do not translate it unless asked.
- Use exact readable wording only when the user supplies it or it carries the concept. Otherwise use plausible microtype as texture and do not invent organizations, URLs, sponsors, or event facts.
- No gradient type, outline effects, drop shadows, inflated 3D letters, or generic luxury-fashion spacing.
- Oversized type is valid when selected as the one focal event. Otherwise keep it subordinate to the selected image, object, crop, or overprint event.
- In `relaxed` work, create a clear strength difference: one typographic move may be audacious while all supporting type becomes sparse and functional.
- Do not copy a reference's distinctive lettering, exact line breaks, or word arrangement. Translate only the broader contrast, orientation, and voice relationship into an original solution.

### 5. Communication Tone

Write like an independent cultural poster, field journal, or community print notice:

- terse, observant, romantic, and free-spirited without becoming sentimental;
- human and specific rather than inspirational;
- quiet confidence, dry wit, or factual clarity;
- no sales language, CTA, hype, productivity slogans, or brand manifesto voice.

For summer, movement, travel, leisure, music, and night subjects, make romantic freedom the default emotional register. Express it through a physical sensation, an open direction, an unhurried gesture, or a small relationship between subject and space. Favor fresh short fragments such as an observation or invitation, never a generic motivational slogan. For factual, civic, scientific, or archival subjects, let clarity override this romantic default.

If text must be invented, prefer a concise observation, plain declaration, object label, or small contradiction. Never reuse wording visible in reference images or repeat a stock phrase across unrelated outputs.

For romantic, intimate, nostalgic, or poetic prompts, express feeling through one observable relationship: two figures sharing one edge, an object carrying signs of use, a crop that implies closeness, or a small distance between forms. Do not default to string lights, wine glasses, fluttering fabric, stars, flowers, sunset silhouettes, or cinematic haze. Those props describe a romance category; a specific relationship creates romance while preserving the reference set's graphic directness.

## Composition Decision Flow

Choose the layout from the content, not at random. Walk this list from top to bottom and use the first matching rule unless the user explicitly requests a layout:

1. Is the content an event, method, schedule, or factual announcement?
   - Yes: choose **ruled information poster**.
2. Is the subject botanical, collected, or taxonomic?
   - Yes: choose **archival plate** and consider botanical green.
3. Is one ordinary object explicitly requested as a repeated rhythm?
   - Yes: choose **object field**.
4. Does the concept explicitly depend on two images, colors, or type layers physically crossing?
   - Yes: choose **overprint collage** and use overprint duotone.
5. Is there one supplied portrait or scene photograph?
   - Yes, and representation is faithful reproduction: choose **image field**.
   - Yes, and representation is abstract symbol extraction: choose **editorial cover** by default; choose **overprint collage** only when two extracted layers must physically cross.
6. Are there 1-3 supplied isolated objects intended for labels or comparison?
   - Yes: choose **specimen annotation**.
7. Is the user's phrase itself the main visual subject?
   - Yes: choose **type-led declaration**.
8. Is the content reflective, dated, or essay-like with a primary photograph and readable text?
   - Yes: choose **editorial journal**.
9. Otherwise choose **editorial cover**.

### Layout Families

- **Image field:** large screened image crossing at least one page edge; headline overlaps or locks tightly to it; compact footer.
- **Specimen annotation:** 1-3 isolated cutouts with numbered labels, one oversized phrase, and asymmetric empty space.
- **Type-led declaration:** headline controls the page; a smaller screened image interrupts or grounds it.
- **Ruled information poster:** one dominant screened object or scene is crossed by a headline; thin one-ink rules form one metadata band and the date remains subordinate.
- **Archival plate:** title, one rectangular image plate, and a disciplined multi-column caption block.
- **Editorial cover:** title near one edge, one dominant image zone, sparse issue-like microcopy, no fake masthead brand.
- **Object field:** one recognizable object repeated at varied scale, crop, or angle to form a printed rhythm; keep one open zone for title and facts.
- **Overprint collage:** two ink plates carry separate object, image, geometric, or typographic layers and cross in selected zones; use overlap deliberately, not everywhere.
- **Editorial journal:** one primary screened photograph, a strong title or date, and 2-3 disciplined text columns with enough size and contrast for real reading.

## Prompt Compiler

Write the final prompt in five compact paragraphs, in this order:

1. **Canvas and ink:** ratio, exact neutral substrate and reason for choosing it, exact one- or two-ink palette, print mode, plate roles, and flat front-facing page.
2. **Original composition:** chosen layout family, visual-tension profile, one focal event, one release zone, margins, empty-space percentage, grid, dominant object scale and edge crop, optional unresolved edge, and one manual gesture.
3. **Subject:** what appears; for faithful reproduction, describe preservation, crop, size, halftone treatment, and paper exposure; for abstract symbol extraction, name the 2-4 identity anchors, dominant mass, structural contour, repeated rhythm, omitted detail, and where exposed paper cuts through the scene.
4. **Typography and words:** hierarchy, type voices, exact short display text, and the explicit overlap, crossing, split, or tight alignment between headline and dominant object; include a ruled data strip only when needed.
5. **Material and avoids:** dots, fibers, bleed, misregistration, plus the hard negative constraints and any topic-specific cliches to exclude.

Describe only visible outcomes. Do not mention reference artists, studios, sample posters, or “in the style of.”

## Originality Firewall

The reference is evidence for a visual grammar, never a layout to trace.

Before generation, change at least four of these from any supplied reference:

- subject and crop;
- layout family;
- headline wording;
- headline location;
- image shape or count;
- grid structure;
- type pairing;
- metadata treatment;
- ratio;
- disruption device.

Never reproduce a reference's exact object arrangement, line breaks, labels, dates, logos, border system, or distinctive slogan. Never include fake signatures or publication marks. If the user's source image contains protected or branded material, transform only the user's provided material and avoid presenting the result as an official artifact.

## Hard Avoids

Always exclude:

- more than two printing inks, unassigned accent colors, gradients, rainbow accents, neon, or full-color photography;
- clean vector-flat digital poster aesthetics;
- beige lifestyle minimalism or monochrome color wash;
- glossy mockups, 3D depth, cinematic lighting, lens blur, hard shadows;
- centered template symmetry, card grids, UI panels, stickers, decorative blobs;
- scrapbook collage, uncontrolled overlap, grunge overload, or torn-paper styling;
- automatic vintage styling, yellowed paper, sepia aging, distressed borders, nostalgic props, or retro type merely because the image uses halftone or limited inks;
- long paragraphs, marketing copy, CTA buttons, logos, URLs, QR codes;
- exact imitation of a supplied poster or recognizable artist signature.

## Generation and Inspection

1. Generate the image with the compiled prompt.
2. Inspect it at full size and thumbnail size.
3. Regenerate once when any of these fail:
   - a one-ink composition shows a second ink, or a two-ink composition shows a third printing ink;
   - a two-ink composition lacks clear plate roles or uses the accent across more than 30% without a subject-driven reason;
   - the page reads as digitally color-graded rather than physically printed;
   - empty paper falls outside 25%-55%;
   - the subject is unrecognizable;
   - typography lacks a clear 5x or greater scale jump;
   - long text is garbled or invented branding appears;
   - the composition closely follows a supplied reference.
   - a relaxed result has no immediately identifiable focal event or distributes equal emphasis across the whole page;
   - a theme-only person becomes a complete stock-photo figure or the page falls into a safe headline-left/photo-right split;
   - the release zone is filled with decorative microcopy, gestures, or secondary focal points.
4. If exact text renders incorrectly after one retry, generate a text-light base image and state that typography should be overlaid in a layout tool. Do not pretend distorted text is correct.

## Output Format

````markdown
**生成图**

![Monocolor editorial print](absolute-image-path-or-rendered-image)

**最终 Prompt**

```text
[prompt used for generation]
```

**本次配方**

- Mode: [pure one-ink / chromatic + black / complementary duotone / overprint duotone]
- Ink: [exact one- or two-ink palette and hex values]
- Color rationale: [intent tags, alternate candidate, text plate and reason]
- Accessibility: [actual pair checks, redundant cues, text equivalent, review status and pending verification]
- Layout: [layout family]
- Type: [editorial voice + utility voice]
- Process: [halftone/risograph/cyanotype/photocopy treatment]
- Originality: [one sentence naming the major structural departures from references]
````

## Final Quality Gate

First apply the mandatory universal design and accessibility review. Report contrast per actual essential element, redundant cues, equivalent text, and remaining verification. Where readability conflicts with the style checks below, prioritize accessibility.

- Is there one intentionally selected white, gray, or pale-beige substrate and no more than two printing inks?
- Does the result read as contemporary editorial by default, with vintage or aged styling present only when requested?
- If there are two inks, does each plate have a clear role and does the accent remain controlled?
- Does 25%-55% of the page remain visibly empty?
- Is the image reproduced through dots or mechanical print texture rather than a color filter?
- Does one object occupy 45%-80% of the page, except for a justified information-heavy layout?
- Does the headline visibly cross, cover, split around, or lock tightly to the dominant object?
- Does exposed paper form a visible shape inside the image through highlights, gaps, fade-outs, or knockouts?
- Is there exactly one manual gesture family rather than several decorative doodle styles?
- Does the type hierarchy use a 5x-12x scale jump and no more than three type voices?
- Does the page have exactly one immediately identifiable focal event?
- Is there one visibly quieter release zone rather than evenly distributed emptiness?
- For relaxed work, is energy concentrated in the focal event rather than reduced everywhere?
- If no source image was supplied, does the figure feel observed in an ordinary in-between moment rather than posed as an advertisement?
- If type is page-filling, is it the selected focal event while the remaining devices retreat?
- Is the language terse, specific, and non-commercial?
- Is the user's supplied subject preserved?
- Are at least four structural features different from every supplied reference?
- Did the run generate an image unless prompt-only was requested?

## Example Triggers

- “用 mono-color 做一张关于夏天散步的海报。”
- “把这张咖啡照片变成蓝色网点编辑封面。”
- “做一个绿色植物主题的孔版印刷 poster。”
- “沿用之前那套单色、留白、复古印刷的视觉。”
- “Make this portrait into a one-ink editorial zine cover.”
- “用蓝橙双色叠印做一张城市骑行活动视觉。”
- “把这个产品做成重复物件构图的双色孔版印刷封面。”
- “用绿色照片和黑色正文做一页观察日志。”
