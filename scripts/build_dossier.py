"""Build helper for R&D dossier bundles (pure Python stdlib).

Capabilities:
  --render-refs : Export references.bib from refs.json and optionally inject
                  Appendix A HTML between <!-- AUTO_REFS_START --> and <!-- AUTO_REFS_END -->.
  --standalone  : Inline local images (base64) and linked report_base.css into
                  report_standalone.html for single-file sharing.
  --pdf         : Render report.pdf using headless Edge/Chrome/Chromium if installed.

Usage:
    python scripts/build_dossier.py <dossier_dir> [--render-refs] [--standalone] [--pdf]
"""

import argparse
import base64
import html as html_lib
import json
import mimetypes
import re
import shutil
import subprocess
import sys
from pathlib import Path

IMG_RE = re.compile(r'(<img\s+[^>]*src=["\'])([^"\']+)(["\'])', re.IGNORECASE)
CSS_LINK_RE = re.compile(r'<link\s+[^>]*href=["\']([^"\']*report_base\.css)["\'][^>]*>', re.IGNORECASE)
AUTO_REFS_RE = re.compile(r"(<!--\s*AUTO_REFS_START\s*-->).*?(<!--\s*AUTO_REFS_END\s*-->)", re.DOTALL)


def render_refs(dossier_dir: Path) -> None:
    """Generate references.bib and optionally update AUTO_REFS markers in report.html."""
    refs_path = dossier_dir / "refs.json"
    entries = json.loads(refs_path.read_text(encoding="utf-8"))

    bib_lines: list[str] = []
    html_lines: list[str] = []
    for entry in entries:
        ref_id = entry["id"]
        citation = str(entry.get("citation", "")).strip()
        flag = str(entry.get("quality_flag", "S")).upper()
        domain = str(entry.get("domain", "")).strip()
        url = str(entry.get("url", "")).strip()
        doi = str(entry.get("doi", "")).strip()

        # BibTeX entry
        safe_title = citation.replace("{", "").replace("}", "")
        bib = [f"@misc{{ref{ref_id},", f"  title = {{{safe_title}}},"]
        if url:
            bib.append(f"  howpublished = {{\\url{{{url}}}}},")
        elif domain:
            bib.append(f"  howpublished = {{{domain}}},")
        if doi:
            bib.append(f"  doi = {{{doi}}},")
        bib.append(f"  note = {{Quality flag: {flag}}}")
        bib.append("}")
        bib_lines.append("\n".join(bib))

        # HTML Appendix A line
        src_hint = f' (<span class="mono">{html_lib.escape(url or domain)}</span>)' if (url or domain) else ""
        badge = f'<span class="lv {flag.lower()}">{flag}</span>'
        html_lines.append(f'<p class="ref">[{ref_id}] {html_lib.escape(citation)}{src_hint} {badge}</p>')

    bib_path = dossier_dir / "references.bib"
    bib_path.write_text("\n\n".join(bib_lines) + "\n", encoding="utf-8")
    print(f"[OK] Wrote {bib_path} ({len(entries)} entries)")

    report_path = dossier_dir / "report.html"
    if report_path.is_file():
        html_text = report_path.read_text(encoding="utf-8")
        if AUTO_REFS_RE.search(html_text):
            block = "\n".join(html_lines)
            updated = AUTO_REFS_RE.sub(rf"\1\n{block}\n\2", html_text)
            report_path.write_text(updated, encoding="utf-8")
            print(f"[OK] Injected {len(entries)} refs into {report_path}")


def build_standalone(dossier_dir: Path) -> Path:
    """Create report_standalone.html with base64-inlined images and optional CSS."""
    report_path = dossier_dir / "report.html"
    html_text = report_path.read_text(encoding="utf-8")

    # Inline report_base.css if linked
    skill_css = Path(__file__).resolve().parent.parent / "assets" / "report_base.css"
    def replace_css(match: re.Match) -> str:
        candidate = dossier_dir / match.group(1)
        css_file = candidate if candidate.is_file() else skill_css
        if css_file.is_file():
            return f"<style>\n{css_file.read_text(encoding='utf-8')}\n</style>"
        return match.group(0)

    html_text = CSS_LINK_RE.sub(replace_css, html_text)

    # Inline local images as base64 data URIs
    inlined = 0
    def replace_img(match: re.Match) -> str:
        nonlocal inlined
        prefix, src, suffix = match.group(1), match.group(2), match.group(3)
        if src.startswith(("http://", "https://", "data:")):
            return match.group(0)
        img_path = dossier_dir / src
        if not img_path.is_file():
            return match.group(0)
        mime, _ = mimetypes.guess_type(img_path.name)
        mime = mime or "image/png"
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        inlined += 1
        return f"{prefix}data:{mime};base64,{b64}{suffix}"

    html_text = IMG_RE.sub(replace_img, html_text)
    out_path = dossier_dir / "report_standalone.html"
    out_path.write_text(html_text, encoding="utf-8")
    print(f"[OK] Wrote {out_path} ({inlined} images inlined, {out_path.stat().st_size:,} bytes)")
    return out_path


def find_chromium_binary() -> str | None:
    """Locate Edge, Chrome, or Chromium for headless PDF rendering."""
    candidates = [
        "msedge",
        "chrome",
        "google-chrome",
        "chromium",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]
    for cand in candidates:
        found = shutil.which(cand) if "\\" not in cand else (cand if Path(cand).is_file() else None)
        if found:
            return found
    return None


def export_pdf(dossier_dir: Path, source_html: Path) -> None:
    """Render report.pdf via headless Chromium/Edge."""
    browser = find_chromium_binary()
    if not browser:
        print("[WARN] No Edge/Chrome/Chromium binary found; skipped PDF export.")
        return

    pdf_path = dossier_dir / "report.pdf"
    cmd = [
        browser,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        source_html.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode == 0 and pdf_path.is_file() and pdf_path.stat().st_size > 1024:
        print(f"[OK] Wrote {pdf_path} ({pdf_path.stat().st_size:,} bytes)")
    else:
        print(f"[WARN] PDF export failed (exit {res.returncode}): {res.stderr.strip()}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build artifacts for an R&D dossier bundle.")
    parser.add_argument("dossier_dir", help="Path to dossier directory")
    parser.add_argument("--render-refs", action="store_true", help="Export references.bib and update AUTO_REFS")
    parser.add_argument("--standalone", action="store_true", help="Build single-file report_standalone.html")
    parser.add_argument("--pdf", action="store_true", help="Export report.pdf via headless Edge/Chrome")
    args = parser.parse_args()

    dossier_dir = Path(args.dossier_dir).resolve()
    if not dossier_dir.is_dir():
        print(f"[FAIL] Not a directory: {dossier_dir}")
        return 1

    if not (args.render_refs or args.standalone or args.pdf):
        args.render_refs = True
        args.standalone = True

    if args.render_refs:
        render_refs(dossier_dir)

    source_html = dossier_dir / "report.html"
    if args.standalone:
        source_html = build_standalone(dossier_dir)

    if args.pdf:
        export_pdf(dossier_dir, source_html)

    return 0


if __name__ == "__main__":
    sys.exit(main())
