"""Flags text that likely overflows its box or the slide, and overlapping text boxes."""

import math

from pptx import Presentation
from pptx.util import Emu

prs = Presentation(__file__.rsplit("\\", 1)[0] + "/ClimeGreen-Arquitectura.pptx")
EMU = 914400
SW, SH = prs.slide_width / EMU, prs.slide_height / EMU
issues = 0
for n, slide in enumerate(prs.slides, 1):
    boxes = []
    for sh in slide.shapes:
        if not sh.has_text_frame or not sh.text_frame.text.strip():
            continue
        x, y, w, h = sh.left / EMU, sh.top / EMU, sh.width / EMU, sh.height / EMU
        need = 0
        for p in sh.text_frame.paragraphs:
            size = max((r.font.size.pt for r in p.runs if r.font.size), default=18)
            chars = sum(len(r.text) for r in p.runs)
            # ~0.5 em average glyph advance for Latin text
            lines = max(1, math.ceil(chars * size * 0.5 / 72 / max(w, 0.1)))
            spacing = p.line_spacing if isinstance(p.line_spacing, float) else 1.2
            need += lines * size * spacing * (1.15 if spacing == 1.2 else 1.0) / 72
            need += (p.space_after.pt if p.space_after else 0) / 72
        if need > h * 1.25:
            issues += 1
            print(f"slide {n}: text needs ~{need:.2f}in in {h:.2f}in box: {sh.text_frame.text[:50]!r}")
        if x < 0 or y < 0 or x + w > SW + 0.01 or y + need > SH:
            issues += 1
            print(f"slide {n}: outside slide: {sh.text_frame.text[:50]!r}")
        boxes.append((x, y, w, max(h, need), sh.text_frame.text[:30]))
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            if a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]:
                issues += 1
                print(f"slide {n}: overlap {a[4]!r} <-> {b[4]!r}")
    if not slide.has_notes_slide or not slide.notes_slide.notes_text_frame.text.strip():
        issues += 1
        print(f"slide {n}: missing notes")
print("slides:", len(prs.slides), "issues:", issues)
