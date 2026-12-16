#!/usr/bin/env python3
"""Build the static full-text index used by the GitHub Pages dashboard."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "search-index.json"
MAX_CHARS = 4200
OVERLAP = 450


def heading_slug(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"[`*_]", "", value).lower()
    value = re.sub(r"[^\w -]", "", value).strip()
    return re.sub(r"\s+", "-", value)


def plain_text(value: str) -> str:
    value = re.sub(r"```[^\n]*", " ", value)
    value = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"<[^>]+>", " ", value)
    value = re.sub(r"^[#>\s]+", "", value, flags=re.MULTILINE)
    value = re.sub(r"[`*_]", "", value)
    return re.sub(r"\s+", " ", value).strip()


def split_text(value: str) -> list[str]:
    if len(value) <= MAX_CHARS:
        return [value] if value else []
    parts = []
    start = 0
    while start < len(value):
        end = min(len(value), start + MAX_CHARS)
        if end < len(value):
            boundary = value.rfind(" ", start + MAX_CHARS // 2, end)
            if boundary > start:
                end = boundary
        piece = value[start:end].strip()
        if piece:
            parts.append(piece)
        if end >= len(value):
            break
        start = max(start + 1, end - OVERLAP)
    return parts


def document_entries(path: Path) -> list[dict[str, str]]:
    relative = path.relative_to(ROOT).as_posix()
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    page_title = path.stem.replace("-", " ").title()
    section = "Overview"
    section_id = ""
    section_number = 0
    sections: list[tuple[str, str, list[str]]] = []
    body: list[str] = []
    slugs: dict[str, int] = {}

    def flush() -> None:
        nonlocal body
        if body:
            sections.append((section, section_id, body))
            body = []

    for line in lines:
        match = re.match(r"^(#{1,3})\s+(.+?)\s*#*\s*$", line)
        if not match:
            body.append(line)
            continue
        level, heading = len(match.group(1)), match.group(2)
        if level == 1:
            flush()
            page_title = plain_text(heading) or page_title
            section = "Overview"
            section_id = ""
            section_number = 0
            continue
        flush()
        section_number += 1
        section = plain_text(heading) or f"Section {section_number}"
        base_slug = heading_slug(heading)
        slugs[base_slug] = slugs.get(base_slug, 0) + 1
        section_id = base_slug if slugs[base_slug] == 1 else f"{base_slug}-{slugs[base_slug]}"
    flush()

    if not sections:
        sections = [("Document", "", lines)]

    entries: list[dict[str, str]] = []
    for section, anchor, section_lines in sections:
        content = plain_text("\n".join(section_lines))
        chunks = split_text(content)
        for index, chunk in enumerate(chunks, start=1):
            suffix = f" · part {index}" if len(chunks) > 1 else ""
            url = quote(relative, safe="/-._~")
            if anchor:
                url += "#" + quote(anchor, safe="-_~")
            entries.append({
                "title": page_title,
                "section": f"{section}{suffix}",
                "path": relative,
                "url": url,
                "content": chunk,
            })
    return entries


def main() -> None:
    entries = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        entries.extend(document_entries(path))
    OUTPUT.write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"Indexed {len(entries)} sections from {len(list(ROOT.rglob('*.md')))} Markdown files into {OUTPUT.name} ({OUTPUT.stat().st_size:,} bytes).")


if __name__ == "__main__":
    main()
