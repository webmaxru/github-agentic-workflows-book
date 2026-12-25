"""Add Cloudflare Web Analytics to the staged GitHub Pages site only."""

import os
import re
import sys
from pathlib import Path


def instrument(site: Path, token: str) -> None:
    if not re.fullmatch(r"[0-9a-f]{32}", token):
        raise ValueError("Expected a 32-character hexadecimal Cloudflare Web Analytics site token.")
    if not (site / "index.html").is_file():
        raise ValueError(f"Missing staged homepage in {site}")

    src = "https://static.cloudflareinsights.com/beacon.min.js"
    beacon = (
        f"<!-- Cloudflare Web Analytics --><script type='module' src='{src}' "
        f"""data-cf-beacon='{{"token": "{token}"}}'></script><!-- End Cloudflare Web Analytics -->"""
    )
    for page in site.rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        if src in html or "data-cf-beacon=" in html:
            raise ValueError(f"Cloudflare Web Analytics already present in {page}")
        body, end, tail = html.rpartition("</body>")
        if not end:
            raise ValueError(f"Missing </body> in {page}")
        page.write_text(f"{body}  {beacon}\n{end}{tail}", encoding="utf-8")


if __name__ == "__main__":
    instrument(Path(sys.argv[1]), os.environ["CLOUDFLARE_WEB_ANALYTICS_TOKEN"])
