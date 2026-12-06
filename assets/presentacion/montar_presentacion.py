"""Builds presentacion.html from the Signal template (head + runtime) and diapositivas.html."""

import base64
import sys
from pathlib import Path

here = Path(__file__).parent
example = Path(sys.argv[1]).read_text(encoding="utf-8")
lines = example.splitlines(keepends=True)

head = "".join(lines[: lines.index("  </head>\n") + 1])
script_and_tail = "".join(lines[lines.index("    <script>\n"):])
wrapper = "".join(lines[lines.index("  <body>\n"): lines.index("    <div id=\"deck\">\n") + 1])

# The page must stand alone: drop the linked web fonts and name system stacks instead.
start = head.index('    <link rel="preconnect"')
end = head.index("    <style>")
font_note = """    <!--
      Fonts: the template links Google Fonts; this copy uses system fonts instead so the
      file works offline. Serif headlines fall back to Georgia, body to the system sans,
      labels to the system monospace.
    -->
    <style>
      :root {
        --f-display: Georgia, "Times New Roman", serif;
        --f-heading: Georgia, "Times New Roman", serif;
        --f-body: "Segoe UI", system-ui, -apple-system, sans-serif;
        --f-mono: "Cascadia Mono", Consolas, "JetBrains Mono", monospace;
      }
    </style>
"""
head = head[:start] + font_note + head[end:]
head = head.replace('<html lang="zh-CN">', '<html lang="es" data-zcode-design>')
head = head.replace("<title>Signal Template</title>", "<title>ClimeGreen · Arquitectura y despliegue</title>")

extra_style = """    <style>
      .slide .notes { display: none; }
      @page { size: 1920px 1080px; margin: 0; }
      @media print {
        html, body { overflow: visible !important; background: #fff; }
        #nav-dots, #slide-counter { display: none !important; }
        #deck { width: 100% !important; transform: none !important; transition: none !important; }
        .slide { position: relative !important; width: 1920px; height: 1080px; page-break-after: always; break-after: page; }
        [data-anim] { opacity: 1 !important; animation: none !important; }
      }
    </style>
"""
head = head.replace("  </head>\n", extra_style + "  </head>\n")

license_text = Path(sys.argv[2]).read_text(encoding="utf-8")
license_comment = "<!--\nDeck base: Signal template, " + license_text.replace("--", "- -") + "\n-->\n"

slides = (here / "diapositivas.html").read_text(encoding="utf-8")
diagram = base64.b64encode((here / "arquitectura-dark.png").read_bytes()).decode("ascii")
slides = slides.replace("%%DIAGRAMA%%", "data:image/png;base64," + diagram)

out = license_comment + head + wrapper + slides + "    </div>\n    <!-- /deck -->\n\n" + script_and_tail
(here / "presentacion.html").write_text(out, encoding="utf-8")
print("ok", len(out), "chars,", slides.count('<section class="slide'), "slides")
