"""Zero-dependency automated auditor for R&D dossier bundles.

Validates refs.json schema, HTML citation cross-references, figure files,
honest-limitations presence, draft hygiene, and optional online link/DOI checks.

Usage:
    python scripts/verify_dossier.py <dossier_dir> [--check-links]
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

VALID_FLAGS = {"P", "S", "T", "M"}
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME)\b|\[insert\b", re.IGNORECASE)
SUP_RE = re.compile(r'<sup\s+class=["\']r["\']\s*>\s*\[([^\]]+)\]\s*</sup>', re.IGNORECASE)
IMG_RE = re.compile(r'<img\s+[^>]*src=["\']([^"\']+)["\']', re.IGNORECASE)
STD_URL_RE = re.compile(r'https?://(?:www\.)?(?:astm|iso)\.org/[^\s"\'<>]+', re.IGNORECASE)
DOI_RE = re.compile(r'\b(10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)\b')
USER_AGENT = "citation-first-research-auditor/1.0 (https://github.com/HasanMfar/citation-first-research)"


def parse_citation_ids(raw: str) -> list[int]:
    """Expand a citation group like '1,2,5' or '1-3' / '1–3' into integer IDs."""
    ids: list[int] = []
    for part in raw.split(","):
        token = part.strip().replace("–", "-").replace("—", "-")
        if not token:
            continue
        if "-" in token:
            bounds = token.split("-", 1)
            if bounds[0].strip().isdigit() and bounds[1].strip().isdigit():
                start, end = int(bounds[0].strip()), int(bounds[1].strip())
                if start <= end and (end - start) <= 200:
                    ids.extend(range(start, end + 1))
                    continue
        if token.isdigit():
            ids.append(int(token))
    return ids


def audit_refs(refs_path: Path) -> tuple[list[dict], set[int], list[str], list[str]]:
    """Validate refs.json schema and return (entries, valid_ids, errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []
    valid_ids: set[int] = set()

    try:
        data = json.loads(refs_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [], valid_ids, [f"refs.json invalid JSON: {exc}"], warnings

    if not isinstance(data, list) or len(data) == 0:
        return [], valid_ids, ["refs.json must be a non-empty JSON array"], warnings

    entries: list[dict] = []
    for idx, entry in enumerate(data):
        if not isinstance(entry, dict):
            errors.append(f"refs.json[{idx}] is not an object")
            continue
        entries.append(entry)
        ref_id = entry.get("id")
        if not isinstance(ref_id, int):
            errors.append(f"refs.json[{idx}] missing integer 'id'")
        elif ref_id in valid_ids:
            errors.append(f"Duplicate ref id in refs.json: {ref_id}")
        else:
            valid_ids.add(ref_id)

        if not str(entry.get("citation", "")).strip():
            errors.append(f"refs.json id={ref_id} missing 'citation'")
        flag = entry.get("quality_flag")
        if flag not in VALID_FLAGS:
            errors.append(f"refs.json id={ref_id} invalid quality_flag={flag!r} (expected P/S/T/M)")
        if not str(entry.get("verification_status", "")).strip():
            warnings.append(f"refs.json id={ref_id} missing 'verification_status'")
        if not (str(entry.get("url", "")).strip() or str(entry.get("domain", "")).strip()):
            warnings.append(f"refs.json id={ref_id} has neither 'url' nor 'domain'")

    return entries, valid_ids, errors, warnings


def check_online_sources(entries: list[dict]) -> tuple[list[str], list[str], int, int]:
    """Verify DOIs via Crossref API and direct URLs via HTTP HEAD/GET."""
    errors: list[str] = []
    warnings: list[str] = []
    dois_checked = 0
    urls_checked = 0

    for entry in entries:
        ref_id = entry.get("id")
        doi = str(entry.get("doi", "")).strip()
        if not doi:
            blob = f"{entry.get('citation', '')} {entry.get('url', '')}"
            m = DOI_RE.search(blob)
            if m:
                doi = m.group(1).rstrip(".,;)")

        if doi:
            dois_checked += 1
            api_url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
            req = urllib.request.Request(api_url, headers={"User-Agent": USER_AGENT})
            try:
                with urllib.request.urlopen(req, timeout=8) as resp:
                    if resp.status != 200:
                        warnings.append(f"ref [{ref_id}] Crossref returned HTTP {resp.status} for DOI {doi}")
            except urllib.error.HTTPError as exc:
                if exc.code == 404:
                    errors.append(f"ref [{ref_id}] DOI not found on Crossref (404): {doi}")
                else:
                    warnings.append(f"ref [{ref_id}] Crossref HTTP {exc.code} for DOI {doi}")
            except Exception as exc:
                warnings.append(f"ref [{ref_id}] Crossref lookup error for DOI {doi}: {exc}")

        url = str(entry.get("url", "")).strip()
        if url.startswith(("http://", "https://")) and "vertexaisearch.cloud.google.com" not in url:
            urls_checked += 1
            for method in ("HEAD", "GET"):
                req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
                try:
                    with urllib.request.urlopen(req, timeout=8) as resp:
                        if resp.status >= 400:
                            warnings.append(f"ref [{ref_id}] URL returned HTTP {resp.status}: {url}")
                    break
                except urllib.error.HTTPError as exc:
                    if exc.code == 405 and method == "HEAD":
                        continue
                    if exc.code in (404, 410):
                        errors.append(f"ref [{ref_id}] Dead URL (HTTP {exc.code}): {url}")
                    else:
                        warnings.append(f"ref [{ref_id}] URL check blocked/error (HTTP {exc.code}): {url}")
                    break
                except Exception as exc:
                    warnings.append(f"ref [{ref_id}] URL check failed ({exc}): {url}")
                    break

    return errors, warnings, dois_checked, urls_checked


def audit_dossier(dossier_dir: Path, check_links: bool = False) -> int:
    """Run all checks on <dossier_dir> and return 0 on pass, 1 on failure."""
    errors: list[str] = []
    warnings: list[str] = []

    report_path = dossier_dir / "report.html"
    refs_path = dossier_dir / "refs.json"

    if not report_path.is_file():
        errors.append(f"Missing required file: {report_path}")
    if not refs_path.is_file():
        errors.append(f"Missing required file: {refs_path}")

    if errors:
        for err in errors:
            print(f"[FAIL] {err}")
        return 1

    entries, valid_ids, ref_errs, ref_warns = audit_refs(refs_path)
    errors.extend(ref_errs)
    warnings.extend(ref_warns)

    html = report_path.read_text(encoding="utf-8")

    # 1. Citation cross-reference check
    cited_ids: set[int] = set()
    for match in SUP_RE.finditer(html):
        cited_ids.update(parse_citation_ids(match.group(1)))

    missing_refs = sorted(cited_ids - valid_ids)
    if missing_refs:
        errors.append(f"report.html cites missing ref IDs not in refs.json: {missing_refs}")

    orphan_refs = sorted(valid_ids - cited_ids)
    if orphan_refs:
        warnings.append(f"refs.json contains uncited orphan IDs: {orphan_refs}")

    # 2. Figure existence & size check
    img_srcs = IMG_RE.findall(html)
    for src in img_srcs:
        if src.startswith(("http://", "https://", "data:")):
            continue
        img_path = dossier_dir / src
        if not img_path.is_file():
            errors.append(f"Missing image referenced in report.html: {src}")
        elif img_path.stat().st_size < 1024:
            errors.append(f"Image file suspiciously small (<1 KB): {src} ({img_path.stat().st_size} B)")

    # 3. Limitations & hygiene checks (strip HTML tags & collapse whitespace)
    plain_text = re.sub(r"<[^>]+>", " ", html)
    lower_text = re.sub(r"\s+", " ", plain_text).lower()
    if "not establish" not in lower_text and "limitations" not in lower_text:
        errors.append("report.html missing mandatory honest-limitations section ('not establish' / 'limitations')")

    placeholders = PLACEHOLDER_RE.findall(plain_text)
    if placeholders:
        errors.append(f"report.html contains unresolved placeholders: {sorted(set(placeholders))}")

    refs_text = refs_path.read_text(encoding="utf-8")
    for url in STD_URL_RE.findall(html):
        if url not in refs_text:
            warnings.append(f"Standard URL in report.html not verified in refs.json: {url}")

    # 4. Optional online DOI & URL verification
    dois_checked = 0
    urls_checked = 0
    if check_links:
        net_errs, net_warns, dois_checked, urls_checked = check_online_sources(entries)
        errors.extend(net_errs)
        warnings.extend(net_warns)

    # Print summary
    print(f"Audited dossier: {dossier_dir}")
    print(f"  Refs in refs.json : {len(valid_ids)}")
    print(f"  Cited in HTML     : {len(cited_ids)}")
    print(f"  Figures checked   : {len(img_srcs)}")
    if check_links:
        print(f"  DOIs verified     : {dois_checked}")
        print(f"  URLs verified     : {urls_checked}")

    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")

    if errors:
        print(f"RESULT: FAIL ({len(errors)} error(s), {len(warnings)} warning(s))")
        return 1

    print(f"RESULT: PASS (0 errors, {len(warnings)} warning(s))")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit an R&D dossier bundle.")
    parser.add_argument("dossier_dir", help="Path to dossier directory containing report.html and refs.json")
    parser.add_argument(
        "--check-links",
        action="store_true",
        help="Verify DOIs via Crossref API and direct URLs via HTTP HEAD/GET",
    )
    args = parser.parse_args()
    return audit_dossier(Path(args.dossier_dir).resolve(), check_links=args.check_links)


if __name__ == "__main__":
    sys.exit(main())
