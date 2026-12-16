#!/usr/bin/env python3
"""Build the static full-text index used by the GitHub Pages dashboard."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "search-index.json"
GITHUB = "https://github.com/SathishkumarAndavar/devops-prep-brushup/blob/main/"
MAX_CHARS = 4200
OVERLAP = 450
QUESTION_LINE = re.compile(r"^\s{1,10}(\d{1,3})[.)]\s+(.+?)\s*$")
QUESTION_STARTERS = (
    "what ", "why ", "how ", "when ", "where ", "which ", "who ", "whom ",
    "whose ", "explain ", "describe ", "design ", "compare ", "discuss ",
    "walk through ", "calculate ", "troubleshoot ", "implement ", "choose ",
    "tell me ", "a ", "an ", "your ", "assume ", "given ", "consider ",
    "suppose ", "you have ", "you are ", "a service ", "a system ",
)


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


def relevant_guide(path: str, section: str, question: str) -> tuple[str, str]:
    """Map a question/source section to its curated explanation and diagram."""
    haystack = f"{path} {section} {question}".lower()
    choices = [
        (("tls", "symmetric", "asymmetric", "cipher suite", "certificate"), "preparation/05-networking-security.md", "tls-12-vs-tls-13-complete-handshake-walkthrough"),
        (("dns record", "mx record", "cname", "aaaa", "ptr record"), "preparation/05-networking-security.md", "dns-record-types-what-each-one-answers"),
        (("load balancer", "round robin", "least connection", "load balancing"), "preparation/05-networking-security.md", "load-balancer-algorithms-and-when-to-use-them"),
        (("gke", "autopilot", "computeclass", "node selector", "node selection", "graviton", "gcs bucket", "pdb", "priorityclass", "aws instance type", "karpenter"), "preparation/13-node-selection-storage-cache.md", "follow-this-question-flow"),
        (("redis", "cache-aside", "write-through", "write-behind", "cache invalidation"), "preparation/08-data-dr.md", "redis-and-database-synchronization"),
        (("cassandra", "partition key", "wide-column"), "preparation/10-specializations.md", "cassandra-and-distributed-databases"),
        (("jvm", "garbage collection", "kotlin", "java heap"), "preparation/10-specializations.md", "javakotlinjvm-operations"),
        (("istio", "envoy", "service mesh", "mtls"), "preparation/10-specializations.md", "service-mesh-istio-and-envoy"),
        (("ansible", "hybrid cloud", "configuration management"), "preparation/10-specializations.md", "ansible-and-privatehybrid-cloud"),
        (("aiops", "llm", "inference", "model serving", "gpu scheduling"), "preparation/10-specializations.md", "ai-llms-and-aiops"),
        (("aws vs gcp", "gcp vs azure", "aws vs azure", "cloud provider comparison", "provider comparison"), "preparation/14-cloud-platforms-and-networking.md", "provider-comparison"),
        (("vpc", "vnet", "subnet", "cloud nat", "transit gateway", "expressroute", "interconnect", "direct connect", "private endpoint"), "preparation/14-cloud-platforms-and-networking.md", "provider-comparison"),
        (("terraform", "aws", "gcp", "azure", "cloud platform", "cloud networking"), "preparation/14-cloud-platforms-and-networking.md", "cloud-questions"),
        (("linux", "process", "filesystem", "memory pressure"), "preparation/12-labs-and-runbooks.md", "drill-1-linux-process-and-resource-triage"),
        (("kubernetes", "k8s", "pod", "container", "cluster", "scheduler", "deployment"), "preparation/04-kubernetes.md", "architecture-map"),
        (("security", "iam", "workload identity", "secret", "encryption"), "preparation/05-networking-security.md", "security-control-map"),
        (("cicd", "ci/cd", "gitops", "deployment", "release", "canary"), "preparation/06-cicd-gitops.md", "delivery-flow"),
        (("observability", "opentelemetry", "telemetry", "metrics", "tracing", "slo", "sli"), "preparation/07-observability-sre.md", "telemetry-architecture"),
        (("database", "replica", "replication", "backup", "restore", "rto", "rpo", "shard", "consistency"), "preparation/08-data-dr.md", "database-types-use-cases-and-first-order-sizing-formulas"),
        (("capacity", "autoscal", "overload", "queue", "throughput", "saturation"), "preparation/09-capacity-leadership.md", "from-estimate-to-tested-capacity"),
        (("leadership", "incident", "principal", "resume", "project story", "conflict"), "preparation/11-mock-interview.md", "core-prompts"),
        (("system design", "architecture", "availability", "checkout", "e-commerce", "ecommerce"), "preparation/03-system-design.md", "reference-architecture"),
    ]
    for keywords, guide, anchor in choices:
        if any(keyword in haystack for keyword in keywords):
            return guide, anchor
    return "preparation/README.md", "curriculum-map"


def question_entries(path: Path, page_title: str, section: str, lines: list[str], first_line: int) -> list[dict[str, object]]:
    relative = path.relative_to(ROOT).as_posix()
    candidates = []
    for index, line in enumerate(lines):
        match = QUESTION_LINE.match(line)
        if not match:
            continue
        question = match.group(2).strip()
        lower = question.lower()
        if "?" not in question and not lower.startswith(QUESTION_STARTERS):
            continue
        candidates.append((index, int(match.group(1)), question))

    entries: list[dict[str, object]] = []
    for candidate_index, (line_index, number, question) in enumerate(candidates):
        stop = candidates[candidate_index + 1][0] if candidate_index + 1 < len(candidates) else len(lines)
        raw_answer = "\n".join(lines[line_index:stop])
        content = plain_text(raw_answer)
        if not content:
            continue
        guide, anchor = relevant_guide(relative, section, question)
        guide_url = GITHUB + quote(guide, safe="/-._~") + "#" + quote(anchor, safe="-_~")
        source_url = GITHUB + quote(relative, safe="/-._~") + f"#L{first_line + line_index}"
        for part_index, chunk in enumerate(split_text(content), start=1):
            suffix = f" · part {part_index}" if len(split_text(content)) > 1 else ""
            entries.append({
                "kind": "question",
                "title": page_title,
                "section": section,
                "question": question,
                "number": number,
                "path": relative,
                "line": first_line + line_index,
                "url": guide_url,
                "source_url": source_url,
                "content": chunk,
                "part": suffix.strip(" ·") if suffix else "",
            })
    return entries


def document_entries(path: Path) -> list[dict[str, str]]:
    relative = path.relative_to(ROOT).as_posix()
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    page_title = path.stem.replace("-", " ").title()
    section = "Overview"
    section_id = ""
    section_number = 0
    sections: list[tuple[str, str, list[str], int]] = []
    body: list[str] = []
    body_start = 1
    slugs: dict[str, int] = {}

    def flush() -> None:
        nonlocal body, body_start
        if body:
            sections.append((section, section_id, body, body_start))
            body = []

    for line_number, line in enumerate(lines, start=1):
        match = re.match(r"^(#{1,3})\s+(.+?)\s*#*\s*$", line)
        if not match:
            if not body:
                body_start = line_number
            body.append(line)
            continue
        level, heading = len(match.group(1)), match.group(2)
        if level == 1:
            flush()
            page_title = plain_text(heading) or page_title
            section = "Overview"
            section_id = ""
            section_number = 0
            body_start = line_number + 1
            continue
        flush()
        section_number += 1
        section = plain_text(heading) or f"Section {section_number}"
        base_slug = heading_slug(heading)
        slugs[base_slug] = slugs.get(base_slug, 0) + 1
        section_id = base_slug if slugs[base_slug] == 1 else f"{base_slug}-{slugs[base_slug]}"
        body_start = line_number + 1
    flush()

    if not sections:
        sections = [("Document", "", lines, 1)]

    entries: list[dict[str, object]] = []
    for section, anchor, section_lines, first_line in sections:
        content = plain_text("\n".join(section_lines))
        chunks = split_text(content)
        for index, chunk in enumerate(chunks, start=1):
            suffix = f" · part {index}" if len(chunks) > 1 else ""
            url = quote(relative, safe="/-._~")
            if anchor:
                url += "#" + quote(anchor, safe="-_~")
            url = quote(relative, safe="/-._~")
            if anchor:
                url += "#" + quote(anchor, safe="-_~")
            entries.append({
                "kind": "section",
                "title": page_title,
                "section": f"{section}{suffix}",
                "path": relative,
                "url": url,
                "guide_url": (GITHUB + url if relative.startswith("preparation/") else GITHUB + quote(relevant_guide(relative, section, "")[0], safe="/-._~") + "#" + quote(relevant_guide(relative, section, "")[1], safe="-_~")),
                "source_url": GITHUB + quote(relative, safe="/-._~") + ("#" + quote(anchor, safe="-_~") if anchor else ""),
                "content": chunk,
            })
        entries.extend(question_entries(path, page_title, section, section_lines, first_line))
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
