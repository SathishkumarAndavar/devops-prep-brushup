#!/usr/bin/env python3
"""Build the static full-text index used by the GitHub Pages dashboard."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "search-index.json"
GITHUB = "https://github.com/SathishkumarAndavar/devops-prep-brushup/blob/main/"
MAX_CHARS = 4200
OVERLAP = 450
QUESTION_LINE = re.compile(r"^\s{0,10}(?:#{1,6}\s*)?(?:Q(?:uestion)?\s*)?(\d{1,3})[.):]\s+(.+?)\s*$", re.IGNORECASE)
SECTION_QUESTION_LINE = re.compile(r"^\s{0,10}Questions\s+(\d{1,3})[–—-][^.]*\.\s+(.+?)\s*$", re.IGNORECASE)
QUESTION_STARTERS = (
    "what ", "why ", "how ", "when ", "where ", "which ", "who ", "whom ",
    "whose ", "explain ", "describe ", "design ", "compare ", "discuss ",
    "walk through ", "calculate ", "troubleshoot ", "implement ", "choose ",
    "tell me ", "a ", "an ", "your ", "assume ", "given ", "consider ",
    "suppose ", "you have ", "you are ", "a service ", "a system ", "write ",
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
    question_text = question.lower()
    ai_guides = [
        ("ai/01-foundations/", "ai/01-foundations/README.md", "ai-vs-ml-vs-deep-learning"),
        ("ai/02-mlops/", "ai/02-mlops/README.md", "mlops-lifecycle-and-model-governance"),
        ("ai/03-llm-inference/", "ai/03-llm-inference/README.md", "llm-architecture-and-inference"),
        ("ai/04-rag/", "ai/04-rag/README.md", "rag-ingestion-to-answer-path"),
        ("ai/05-vector-databases/", "ai/05-vector-databases/README.md", "vector-database-query-and-index-path"),
        ("ai/06-agents-aiops/", "ai/06-agents-aiops/README.md", "agent-execution-boundary"),
    ]
    for marker, guide, anchor in ai_guides:
        if marker in path:
            return f"guides/{guide}", anchor
    if "helm" in question_text:
        return "guides/platform/helm-operations.md", ""
    if "kubernetes" in question_text and "secret" in question_text and any(term in question_text for term in ("kms", "sealed secret", "encryption at rest")):
        return "guides/04-kubernetes.md", ""
    if "dockerfile" in question_text:
        return "guides/06-cicd-gitops.md", ""
    if "black-box" in question_text or "white-box" in question_text:
        return "guides/06-cicd-gitops.md", ""
    if "20-core-interview-basics" in path:
        parts = Path(path).parts
        try:
            marker = parts.index("20-core-interview-basics")
            topic = parts[marker + 1], Path(parts[marker + 2]).stem
        except (ValueError, IndexError):
            topic = ("", "")
        if topic in {("cloud", "aws"), ("cloud", "gcp")} and any(term in question_text for term in ("storage class", "storage classes")):
            return "guides/platform/cloud-object-storage.md", ""
        core_guides = {
            ("devops", "fundamentals"): "guides/02-answer-frameworks.md",
            ("devops", "linux"): "guides/12-labs-and-runbooks.md",
            ("devops", "networking"): "guides/05-networking-security.md",
            ("devops", "containers"): "guides/04-kubernetes.md",
            ("devops", "system-design"): "guides/03-system-design.md",
            ("devops", "shell-scripting"): "guides/12-labs-and-runbooks.md",
            ("cloud", "aws"): "guides/14-cloud-platforms-and-networking.md",
            ("cloud", "gcp"): "guides/14-cloud-platforms-and-networking.md",
            ("cloud", "azure"): "guides/14-cloud-platforms-and-networking.md",
            ("cloud", "networking"): "guides/14-cloud-platforms-and-networking.md",
            ("cicd", "jenkins-groovy"): "guides/06-cicd-gitops.md",
            ("cicd", "gitops-release"): "guides/06-cicd-gitops.md",
            ("cicd", "git-build"): "guides/06-cicd-gitops.md",
            ("cicd", "git-commands"): "guides/06-cicd-gitops.md",
            ("iac", "terraform"): "guides/14-cloud-platforms-and-networking.md",
            ("iac", "ansible"): "guides/specializations/ansible.md",
            ("kubernetes", "architecture"): "guides/04-kubernetes.md",
            ("kubernetes", "operations-scheduling"): "guides/platform/kubernetes-scheduling-compute.md",
            ("kubernetes", "networking"): "guides/04-kubernetes.md",
            ("kubernetes", "security"): "guides/05-networking-security.md",
            ("ai", "foundations"): "guides/ai/01-foundations/README.md",
            ("ai", "mlops"): "guides/ai/02-mlops/README.md",
            ("ai", "llm-inference"): "guides/ai/03-llm-inference/README.md",
            ("ai", "rag"): "guides/ai/04-rag/README.md",
            ("ai", "vector-databases"): "guides/ai/05-vector-databases/README.md",
            ("ai", "agents-aiops"): "guides/ai/06-agents-aiops/README.md",
            ("observability", "prometheus"): "guides/07-observability-sre.md",
            ("observability", "otel-logging-tracing"): "guides/07-observability-sre.md",
            ("observability", "slos-alerting"): "guides/07-observability-sre.md",
            ("data", "databases"): "guides/08-data-dr.md",
            ("data", "cassandra"): "guides/specializations/cassandra.md",
            ("data", "redis-cache"): "guides/platform/cache-consistency.md",
            ("data", "messaging"): "guides/08-data-dr.md",
            ("data", "disaster-recovery"): "guides/08-data-dr.md",
            ("security", "identity-secrets"): "guides/05-networking-security.md",
            ("security", "supply-chain"): "guides/15-open-source-platform-ecosystem.md",
            ("platform", "service-mesh"): "guides/specializations/service-mesh.md",
            ("platform", "jvm"): "guides/specializations/jvm-operations.md",
            ("platform", "cloud-storage"): "guides/platform/cloud-object-storage.md",
            ("leadership", "capacity"): "guides/09-capacity-leadership.md",
            ("leadership", "incident-leadership"): "guides/09-capacity-leadership.md",
            ("leadership", "resume-stories"): "guides/11-mock-interview.md",
            ("interview", "answer-frameworks"): "guides/11-mock-interview.md",
        }
        guide = core_guides.get(topic)
        if guide:
            return guide, ""
    # Keep the combined historical question bank, but send each AI question to
    # the focused guide that explains it. Use question text here so the broad
    # "AI/ML" section heading does not make every entry look like one topic.
    if any(term in question_text for term in ("vector database", "vector db", "nearest neighbor", "ann index")):
        return "guides/ai/05-vector-databases/README.md", "vector-database-query-and-index-path"
    if any(term in question_text for term in ("rag", "retrieval-augmented", "retrieval augmented")):
        return "guides/ai/04-rag/README.md", "rag-ingestion-to-answer-path"
    if any(term in question_text for term in ("agent", "aiops", "incident remediation", "tool calling")):
        return "guides/ai/06-agents-aiops/README.md", "agent-execution-boundary"
    if any(term in question_text for term in ("llm", "transformer", "embedding", "quantization", "vllm", "kv cache", "ttft", "inference", "model serving", "gpu workload")):
        return "guides/ai/03-llm-inference/README.md", "llm-architecture-and-inference"
    if any(term in question_text for term in ("mlops", "model registry", "model drift", "training pipeline", "model lifecycle")):
        return "guides/ai/02-mlops/README.md", "mlops-lifecycle-and-model-governance"
    if any(term in question_text for term in ("artificial intelligence", "machine learning", "supervised learning", "unsupervised learning", "deep learning", "classification", "model evaluation")):
        return "guides/ai/01-foundations/README.md", "ai-vs-ml-vs-deep-learning"
    if "17-ai-llm-aiops" in path:
        return "guides/ai/README.md", "choose-the-guide"
    if any(term in question_text for term in (
        "spanner",
        "apigee",
        "cloud dns",
        "cloud pub/sub",
        "cloud run",
        "bigquery",
    )):
        return "guides/14-cloud-platforms-and-networking.md", "google-cloud-service-fundamentals"
    if "21-ansible-private-hybrid-cloud" in path and any(term in question_text for term in (
        "private cloud architecture",
        "hybrid cloud architecture",
        "cloud vpn",
        "network segmentation",
        "infrastructure consistency across gcp",
    )):
        return "guides/14-cloud-platforms-and-networking.md", "gcp-networking"
    if "14-cloud-platforms-and-networking.md" in path:
        if "terraform" in haystack:
            return "guides/14-cloud-platforms-and-networking.md", "terraform-expressions-interpolation-and-collection-patterns"
        if "vpn" in haystack:
            return "guides/14-cloud-platforms-and-networking.md", "vpn-types-topology-protocol-routing-and-high-availability"
    if "10-specializations.md" in path and "ansible" in haystack:
        if "idempotency" in haystack or "idempotent" in haystack:
            return "guides/specializations/ansible.md", "ansible-idempotency-and-safe-repeatability"
        if "collection" in haystack or "variable" in haystack:
            return "guides/specializations/ansible.md", "ansible-collections-variables-and-task-to-task-data-flow"
    if "15-open-source-platform-ecosystem" in path:
        section_routes = [
            ("system and platform architecture", "interview-questions-system-and-platform-architecture"),
            ("infrastructure and kubernetes", "interview-questions-infrastructure-and-kubernetes"),
            ("security and software supply chain", "interview-questions-security-and-software-supply-chain"),
            ("ci/cd and gitops", "interview-questions-cicd-and-gitops"),
            ("observability and operations", "interview-questions-observability-and-operations"),
        ]
        for marker, anchor in section_routes:
            if marker in section.lower():
                return "guides/15-open-source-platform-ecosystem.md", anchor
        return "guides/15-open-source-platform-ecosystem.md", "open-source-platform-map"
    if "mysql" in haystack and ("postgres" in haystack or "postgresql" in haystack):
        return "guides/08-data-dr.md", "mysql-vs-postgresql-interviewer-comparison"
    choices = [
        (("interviewer-led live troubleshooting",), "guides/12-labs-and-runbooks.md", "common-drill-path"),
        (("canary deployment", "canary release", "blue-green deployment", "blue-green release", "rolling update", "deployment rollout strategy", "progressive deployment"), "guides/04-kubernetes.md", "kubernetes-deployment-strategies-rollout-traffic-and-rollback"),
        (("statefulset", "daemonset", "cronjob", "job", "init container", "native sidecar", "sidecar", "readiness probe", "liveness probe", "startup probe", "oomkilled", "oom killed"), "guides/04-kubernetes.md", "workload-controllers-init-containers-sidecars-probes-and-oomkilled"),
        (("password", "salt", "argon2", "bcrypt", "pbkdf2"), "guides/05-networking-security.md", "password-storage-salts-and-slow-password-hashes"),
        (("symmetric", "asymmetric", "cipher suite"), "guides/05-networking-security.md", "symmetric-vs-asymmetric-encryption-concise-answer"),
        (("tls", "cipher suite", "certificate"), "guides/05-networking-security.md", "tls-12-vs-tls-13-complete-handshake-walkthrough"),
        (("dns record", "mx record", "cname", "aaaa", "ptr record"), "guides/05-networking-security.md", "dns-record-types-what-each-one-answers"),
        (("load balancer", "round robin", "least connection", "load balancing"), "guides/05-networking-security.md", "load-balancer-algorithms-and-when-to-use-them"),
        (("gke", "autopilot", "computeclass"), "guides/platform/kubernetes-scheduling-compute.md", "2-gke-autopilot-hardware-requests"),
        (("gcs bucket", "cloud storage", "object storage bucket"), "guides/platform/cloud-object-storage.md", "5-gcs-bucket-options-choose-by-access-location-and-recovery"),
        (("graviton",), "guides/platform/kubernetes-scheduling-compute.md", "graviton-why-it-can-cost-less-and-how-to-prove-the-savings"),
        (("aws instance type", "karpenter"), "guides/platform/kubernetes-scheduling-compute.md", "3-aws-eks-how-to-pass-the-instance-type"),
        (("pdb", "priorityclass", "priority class", "disruption budget"), "guides/platform/kubernetes-scheduling-compute.md", "4-pdb-vs-priorityclass-protect-service-during-disruption"),
        (("node selector", "node selection", "node affinity", "taints and tolerations"), "guides/platform/kubernetes-scheduling-compute.md", "1-how-kubernetes-places-a-pod"),
        (("redis", "cache-aside", "write-through", "write-behind", "cache invalidation"), "guides/platform/cache-consistency.md", "6-redis-and-database-synchronization-patterns"),
        (("cassandra", "partition key", "wide-column"), "guides/specializations/cassandra.md", "cassandra-and-distributed-databases"),
        (("jvm", "garbage collection", "kotlin", "java heap"), "guides/specializations/jvm-operations.md", "javakotlinjvm-operations"),
        (("istio", "envoy", "service mesh", "mtls"), "guides/specializations/service-mesh.md", "service-mesh-istio-and-envoy"),
        (("ansible", "hybrid cloud", "configuration management"), "guides/specializations/ansible.md", "ansible-and-privatehybrid-cloud"),
        (("aiops", "llm", "inference", "model serving", "gpu scheduling"), "guides/ai/README.md", "choose-the-guide"),
        (("aws vs gcp", "gcp vs azure", "aws vs azure", "cloud provider comparison", "provider comparison"), "guides/14-cloud-platforms-and-networking.md", "4-aws-vs-gcp-google-cloud-vs-azure-compare-the-network-model"),
        (("vpc", "vnet", "subnet", "cloud nat", "transit gateway", "expressroute", "interconnect", "direct connect", "private endpoint"), "guides/14-cloud-platforms-and-networking.md", "4-aws-vs-gcp-google-cloud-vs-azure-compare-the-network-model"),
        (("terraform", "aws", "gcp", "azure", "cloud platform", "cloud networking"), "guides/14-cloud-platforms-and-networking.md", "6-high-value-cloud-interview-questions"),
        (("linux", "process", "filesystem", "memory pressure"), "guides/12-labs-and-runbooks.md", "drill-1-linux-process-and-resource-triage"),
        (("kubernetes", "k8s", "pod", "container", "cluster", "scheduler", "deployment"), "guides/04-kubernetes.md", "architecture-map"),
        (("security", "iam", "workload identity", "secret"), "guides/05-networking-security.md", "security-control-map"),
        (("cicd", "ci/cd", "gitops", "deployment", "release", "canary"), "guides/06-cicd-gitops.md", "delivery-flow"),
        (("observability", "opentelemetry", "telemetry", "metrics", "tracing", "slo", "sli"), "guides/07-observability-sre.md", "telemetry-architecture"),
        (("database", "replica", "replication", "backup", "restore", "rto", "rpo", "shard", "consistency"), "guides/08-data-dr.md", "database-types-use-cases-and-first-order-sizing-formulas"),
        (("capacity", "autoscal", "overload", "queue", "throughput", "saturation"), "guides/09-capacity-leadership.md", "from-estimate-to-tested-capacity"),
        (("leadership", "incident", "principal", "resume", "project story", "conflict"), "guides/11-mock-interview.md", "core-prompts"),
        (("system design", "architecture", "availability", "checkout", "e-commerce", "ecommerce"), "guides/03-system-design.md", "2-reference-architecture"),
    ]
    for keywords, guide, anchor in choices:
        if any(keyword in haystack for keyword in keywords):
            return guide, anchor
    path_guides = [
        ("06-system-design", "guides/03-system-design.md", "2-reference-architecture"),
        ("07-containers-kubernetes", "guides/04-kubernetes.md", "architecture-map"),
        ("08-kubernetes-operations", "guides/04-kubernetes.md", "rollout-diagnosis"),
        ("09-kubernetes-security", "guides/05-networking-security.md", "security-control-map"),
        ("10-terraform-aws-gcp", "guides/14-cloud-platforms-and-networking.md", "4-aws-vs-gcp-google-cloud-vs-azure-compare-the-network-model"),
        ("11-linux-process-network", "guides/12-labs-and-runbooks.md", "common-drill-path"),
        ("12-cicd-gitops", "guides/06-cicd-gitops.md", "delivery-flow"),
        ("13-observability", "guides/07-observability-sre.md", "telemetry-architecture"),
        ("14-databases", "guides/08-data-dr.md", "database-types-use-cases-and-first-order-sizing-formulas"),
        ("15-open-source-platform-ecosystem", "guides/15-open-source-platform-ecosystem.md", "open-source-platform-map"),
        ("15-principal-sre", "guides/09-capacity-leadership.md", "incident-leadership"),
        ("17-ai-llm", "guides/ai/README.md", "choose-the-guide"),
        ("18-cassandra", "guides/specializations/cassandra.md", "cassandra-and-distributed-databases"),
        ("19-java-kotlin", "guides/specializations/jvm-operations.md", "javakotlinjvm-operations"),
        ("20-istio-envoy", "guides/specializations/service-mesh.md", "service-mesh-istio-and-envoy"),
        ("21-ansible", "guides/specializations/ansible.md", "ansible-and-privatehybrid-cloud"),
        ("22-capacity-reliability", "guides/09-capacity-leadership.md", "from-estimate-to-tested-capacity"),
        ("23-rakuten-resume", "guides/11-mock-interview.md", "core-prompts"),
    ]
    for marker, guide, anchor in path_guides:
        if marker in path:
            return guide, anchor
    return "guides/README.md", "curriculum-map"


def question_entries(path: Path, page_title: str, section: str, lines: list[str], first_line: int) -> list[dict[str, object]]:
    relative = path.relative_to(ROOT).as_posix()
    candidates = []
    for index, line in enumerate(lines):
        match = QUESTION_LINE.match(line)
        section_match = SECTION_QUESTION_LINE.match(line)
        if not match and not section_match:
            continue
        match = match or section_match
        question = plain_text(match.group(2)).strip()
        lower = question.lower()
        explicit_question = bool(re.match(r"^\s{0,10}(?:#{1,6}\s*)?q(?:uestion)?\s*\d", line, re.IGNORECASE))
        if relative.endswith("04-expanded-500-question-bank/README.md") and lower.startswith(("definition:", "internals:", "implementation:", "failure:", "trade-off:")):
            continue
        if not line[:len(line) - len(line.lstrip())] and "?" not in question and not explicit_question:
            continue
        if "?" not in question and not lower.startswith(QUESTION_STARTERS) and not explicit_question:
            continue
        candidates.append((index, int(match.group(1)), question))
        if relative.endswith("04-expanded-500-question-bank/README.md") and int(match.group(1)) == 500:
            break

    entries: list[dict[str, object]] = []
    for candidate_index, (line_index, number, question) in enumerate(candidates):
        stop = candidates[candidate_index + 1][0] if candidate_index + 1 < len(candidates) else len(lines)
        raw_answer = "\n".join(lines[line_index:stop])
        raw_answer = SECTION_QUESTION_LINE.sub(r"\2", raw_answer, count=1)
        content = plain_text(raw_answer)
        if not content:
            continue
        guide, anchor = relevant_guide(relative, section, question)
        guide_url = GITHUB + quote(guide, safe="/-._~") + (("#" + quote(anchor, safe="-_~")) if anchor else "")
        detail_url = "question.html?path=" + quote(relative, safe="/-._~") + "&line=" + str(first_line + line_index)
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
                "url": detail_url,
                "guide_url": guide_url,
                "guide_path": guide,
                "guide_anchor": anchor,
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
    is_canonical_question = (
        relative.startswith("question-library/topics/")
        and len(relative.split("/")) == 5
        and Path(relative).name != "README.md"
    )
    if is_canonical_question:
        question_line = None
        for index, line in enumerate(lines):
            match = QUESTION_LINE.match(line)
            if match:
                question_line = (index, match)
                break
        if question_line is None:
            raise ValueError(f"Canonical question file has no numbered prompt: {relative}")
        line_index, match = question_line
        question = plain_text(match.group(2)).strip()
        number = int(match.group(1))
        content = plain_text("\n".join(lines[line_index:]))
        guide, anchor = relevant_guide(relative, "Canonical question", question)
        guide_url = GITHUB + quote(guide, safe="/-._~") + "#" + quote(anchor, safe="-_~")
        detail_url = "question.html?path=" + quote(relative, safe="/-._~") + "&line=" + str(line_index + 1)
        source_url = GITHUB + quote(relative, safe="/-._~") + f"#L{line_index + 1}"
        chunks = split_text(content)
        for part_index, chunk in enumerate(chunks, start=1):
            entries.append({
                "kind": "question",
                "title": page_title,
                "section": "Canonical question",
                "question": question,
                "number": number,
                "path": relative,
                "line": line_index + 1,
                "url": detail_url,
                "guide_url": guide_url,
                "guide_path": guide,
                "guide_anchor": anchor,
                "source_url": source_url,
                "content": chunk,
                "part": f"part {part_index}" if len(chunks) > 1 else "",
            })
        return entries

    for section, anchor, section_lines, first_line in sections:
        content = plain_text("\n".join(section_lines))
        chunks = split_text(content)
        for index, chunk in enumerate(chunks, start=1):
            suffix = f" · part {index}" if len(chunks) > 1 else ""
            url = quote(relative, safe="/-._~")
            if anchor:
                url += "#" + quote(anchor, safe="-_~")
            entries.append({
                "kind": "section",
                "title": page_title,
                "section": f"{section}{suffix}",
                "path": relative,
                "url": url,
                "guide_url": (GITHUB + url if relative.startswith("guides/") else GITHUB + quote(relevant_guide(relative, section, "")[0], safe="/-._~") + "#" + quote(relevant_guide(relative, section, "")[1], safe="-_~")),
                "source_url": GITHUB + quote(relative, safe="/-._~") + ("#" + quote(anchor, safe="-_~") if anchor else ""),
                "content": chunk,
            })
        if not relative.startswith("archive/source-records/"):
            entries.extend(question_entries(path, page_title, section, section_lines, first_line))
    return entries


def should_index(path: Path) -> bool:
    relative = path.relative_to(ROOT).as_posix()
    parts = relative.split("/")
    if parts[0] == "archive":
        return False
    if parts[:2] == ["question-library", "by-source"]:
        return False
    return True


def main() -> None:
    entries = []
    markdown_files = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts or not should_index(path):
            continue
        markdown_files.append(path)
        entries.extend(document_entries(path))
    OUTPUT.write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"Indexed {len(entries)} sections from {len(markdown_files)} Markdown files into {OUTPUT.name} ({OUTPUT.stat().st_size:,} bytes).")


if __name__ == "__main__":
    main()
