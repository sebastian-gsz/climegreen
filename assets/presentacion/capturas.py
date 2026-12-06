"""Screenshots every slide of the deck for visual review."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

html = Path(sys.argv[1]).resolve()
out_dir = Path(sys.argv[2])
only = [int(n) for n in sys.argv[3:]] or None

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1920, "height": 1080})
    page.goto(html.as_uri())
    page.wait_for_timeout(500)
    total = page.evaluate("document.querySelectorAll('.slide').length")
    for i in range(total):
        if only and i + 1 not in only:
            continue
        page.evaluate(
            """(i) => {
                const deck = document.getElementById('deck');
                deck.style.transition = 'none';
                deck.style.transform = 'translateX(-' + i + '00vw)';
                document.querySelectorAll('.slide').forEach((s, k) => s.classList.toggle('is-active', k === i));
            }""",
            i,
        )
        page.wait_for_timeout(3000)
        page.screenshot(path=str(out_dir / f"slide-{i + 1:02d}.png"))
    browser.close()
print("ok", total)
