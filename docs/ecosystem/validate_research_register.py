"""Validate a non-normative Governance Commons research register (stdlib only)."""

import json
import sys
from pathlib import Path
from urllib.parse import urlparse


STATES = {
    "identified", "under_review", "assessed", "proposed", "accepted",
    "rejected", "deferred", "integrated", "validated",
}
REQUIRED_SOURCE = {
    "id", "citation", "url", "author", "publication_year", "disciplines",
    "source_class", "framework", "concepts", "claim", "evidence_quality",
    "limitations", "competing_interpretations", "applicability", "pillars",
    "domains", "cgv", "standards", "assets", "candidate_requirements",
    "assurance", "status", "maintainer_decision", "revision_history",
}
PILLARS = {
    "Human Dignity", "Interoperability", "Shared Trust Principles",
    "Responsible Governance",
}
DOMAINS = {"normative", "operational", "assurance"}


def validate(data):
    """Return structural and traceability errors; human review remains necessary."""
    errors = []
    if not isinstance(data, dict):
        return ["register must be a JSON object"]
    if data.get("schema_version") not in {
        "gc-ecosystem-research.v1", "gc-str-research.v1"
    }:
        errors.append("unsupported schema_version")
    if data.get("visibility") not in {"private-draft", "public-assessment"}:
        errors.append("visibility must be private-draft or public-assessment")
    for collection in ("workstreams", "records", "candidates"):
        if not isinstance(data.get(collection), list):
            errors.append(f"{collection} must be an array")
    if errors:
        return errors

    records = data["records"]
    candidates = data["candidates"]
    source_ids = [r.get("id") for r in records if isinstance(r, dict)]
    candidate_ids = [c.get("id") for c in candidates if isinstance(c, dict)]
    if len(source_ids) != len(records) or len(set(source_ids)) != len(source_ids):
        errors.append("source IDs must be present and unique")
    if len(candidate_ids) != len(candidates) or len(set(candidate_ids)) != len(candidate_ids):
        errors.append("candidate IDs must be present and unique")

    for record in records:
        if not isinstance(record, dict):
            errors.append("source record must be an object")
            continue
        rid = record.get("id", "<missing source id>")
        missing = REQUIRED_SOURCE - record.keys()
        if missing:
            errors.append(f"{rid}: missing fields {sorted(missing)}")
        url = urlparse(str(record.get("url", "")))
        if url.scheme != "https" or not url.netloc:
            errors.append(f"{rid}: source URL must be HTTPS")
        if record.get("status") not in STATES:
            errors.append(f"{rid}: invalid status")
        for field, allowed in (("pillars", PILLARS), ("domains", DOMAINS)):
            value = record.get(field)
            if not isinstance(value, list) or any(item not in allowed for item in value):
                errors.append(f"{rid}: invalid {field}")
        if not record.get("limitations") or not record.get("applicability"):
            errors.append(f"{rid}: limitations and applicability are required")
        if not record.get("revision_history"):
            errors.append(f"{rid}: revision history is required")
        links = record.get("candidate_requirements", [])
        if not isinstance(links, list) or any(item not in candidate_ids for item in links):
            errors.append(f"{rid}: unresolved candidate requirement ID")
        if record.get("status") in {"accepted", "integrated", "validated"}:
            if not record.get("maintainer_decision"):
                errors.append(f"{rid}: acceptance requires a maintainer decision")

    for candidate in candidates:
        if not isinstance(candidate, dict):
            errors.append("candidate must be an object")
            continue
        cid = candidate.get("id", "<missing candidate id>")
        sources = candidate.get("sources")
        if not isinstance(sources, list) or not sources or any(item not in source_ids for item in sources):
            errors.append(f"{cid}: sources must resolve to registered records")
        if not candidate.get("concept") or not candidate.get("requirement"):
            errors.append(f"{cid}: concept and requirement are required")
        status = candidate.get("status")
        if status not in STATES:
            errors.append(f"{cid}: invalid status")
        if status in {"accepted", "integrated", "validated"}:
            if not candidate.get("maintainer_decision"):
                errors.append(f"{cid}: acceptance requires a maintainer decision")
        if status in {"integrated", "validated"} and not candidate.get("implementation"):
            errors.append(f"{cid}: integration needs an exact implementation reference")
        if status == "validated" and not candidate.get("assurance_evidence"):
            errors.append(f"{cid}: validation needs assurance evidence")
    return errors


def main():
    if len(sys.argv) != 2:
        print("usage: python validate_research_register.py REGISTER.json", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"OK: {len(data['workstreams'])} workstreams, {len(data['records'])} sources, {len(data['candidates'])} candidates; structural checks only")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
