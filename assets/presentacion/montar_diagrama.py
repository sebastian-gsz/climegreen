"""Builds diagrama.html (draft for stack-diagram's build.py) from the skill template."""

import sys
from pathlib import Path

here = Path(__file__).parent
template = Path(sys.argv[1]).read_text(encoding="utf-8")

head = template.split("</head>")[0]
head = head.replace('<html lang="en">', '<html lang="es">')
head = head.replace("<!-- TITLE -->", "Arquitectura de ClimeGreen")
# Appwrite pink for the vendor group instead of the template's warm orange
head = head.replace("--color-g1:      oklch(68% 0.15 55);", "--color-g1:      oklch(70% 0.19 12);")
head = head.replace("--color-g1-soft: oklch(78% 0.12 55);", "--color-g1-soft: oklch(80% 0.12 15);")
head = head.replace("--color-g1-ink:  oklch(52% 0.14 50);", "--color-g1-ink:  oklch(56% 0.20 15);")
head = head.replace("--color-g1-tint: oklch(96.5% 0.015 60 / .5);", "--color-g1-tint: oklch(96.5% 0.025 15 / .5);")
head = head.replace("--color-g1:      oklch(70% 0.14 55);", "--color-g1:      oklch(72% 0.17 15);")
head = head.replace("--color-g1-soft: oklch(58% 0.11 55);", "--color-g1-soft: oklch(60% 0.12 15);")
head = head.replace("--color-g1-ink:  oklch(78% 0.12 55);", "--color-g1-ink:  oklch(80% 0.12 15);")
head = head.replace("--color-g1-tint: oklch(26% 0.030 60 / .40);", "--color-g1-tint: oklch(26% 0.040 15 / .40);")
head = head.replace("width: 1000px; height: 540px;", "width: 1000px; height: 530px;")
head = head.replace("svg.edges { position:absolute; inset:0; width:1000px; height:540px;", "svg.edges { position:absolute; inset:0; width:1000px; height:530px;")

(here / "diagrama.html").write_text(head + "</head>\n" + (here / "cuerpo.html").read_text(encoding="utf-8"), encoding="utf-8")
print("ok")
