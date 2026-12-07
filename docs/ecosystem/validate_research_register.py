"""Validate a non-normative Governance Commons research register (stdlib only)."""

import json
import re
import subprocess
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
    "assurance", "status", "maintainer_decision", "revision_history", "workstreams",
}
PILLARS = {
    "Human Dignity", "Interoperability", "Shared Trust Principles",
    "Responsible Governance",
}
DOMAINS = {"normative", "operational", "assurance"}
ID = re.compile(r"^[A-Za-z][A-Za-z0-9._:-]*$")
REVISION = re.compile(r"^[0-9a-f]{40}$")
PINNED_REF = re.compile(r"(?:@[0-9a-f]{40}:|/(?:blob|commit)/[0-9a-f]{40}(?:/|$))")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def identifier(value):
    return isinstance(value, str) and bool(ID.fullmatch(value))


def text(value):
    return isinstance(value, str) and bool(value.strip())


def state(value):
    return isinstance(value, str) and value in STATES


def immutable_ref(value):
    return text(value) and bool(PINNED_REF.search(value))


def identifiers(value, allow_empty=False):
    return (isinstance(value, list) and (allow_empty or bool(value))
            and all(identifier(item) for item in value)
            and len(set(value)) == len(value))


def decision(value):
    """A decision needs a named authority and a resolvable evidence locator."""
    return (isinstance(value, dict)
            and all(text(value.get(key)) for key in
                    ("id", "authority", "date", "scope", "outcome", "evidence_ref"))
            and value["outcome"] in {"accepted", "rejected", "deferred"}
            and bool(DATE.fullmatch(value["date"]))
            and immutable_ref(value["evidence_ref"]))


def validate(data):
    """Return structural and traceability errors; human review remains necessary."""
    errors = []
    if not isinstance(data, dict):
        return ["register must be a JSON object"]
    if not isinstance(data.get("schema_version"), str) or data["schema_version"] not in {
        "gc-ecosystem-research.v1", "gc-str-research.v1"
    }:
        errors.append("unsupported schema_version")
    if not isinstance(data.get("visibility"), str) or data["visibility"] not in {"private-draft", "public-assessment"}:
        errors.append("visibility must be private-draft or public-assessment")
    for collection in ("workstreams", "records", "candidates"):
        if not isinstance(data.get(collection), list):
            errors.append(f"{collection} must be an array")
    if errors:
        return errors

    workstreams = data["workstreams"]
    records = data["records"]
    candidates = data["candidates"]
    workstream_ids = [w.get("id") for w in workstreams if isinstance(w, dict)]
    source_ids = [r.get("id") for r in records if isinstance(r, dict)]
    candidate_ids = [c.get("id") for c in candidates if isinstance(c, dict)]
    for label, ids, items in (("workstream", workstream_ids, workstreams),
                              ("source", source_ids, records),
                              ("candidate", candidate_ids, candidates)):
        if len(ids) != len(items) or not all(identifier(item) for item in ids) or len(set(ids)) != len(ids):
            errors.append(f"{label} IDs must be nonempty, valid and unique")

    for item in workstreams:
        if not isinstance(item, dict):
            continue
        wid = item.get("id") or "<missing workstream id>"
        if not text(item.get("title")) or not state(item.get("status")):
            errors.append(f"{wid}: workstream needs title and valid status")
        if not identifiers(item.get("objectives")):
            errors.append(f"{wid}: workstream objectives must be nonempty unique IDs")

    for record in records:
        if not isinstance(record, dict):
            errors.append("source record must be an object")
            continue
        rid = record.get("id", "<missing source id>")
        missing = REQUIRED_SOURCE - record.keys()
        if missing:
            errors.append(f"{rid}: missing fields {sorted(missing)}")
        for field in ("citation", "author", "source_class", "framework", "claim",
                      "evidence_quality", "applicability", "assurance"):
            if not text(record.get(field)):
                errors.append(f"{rid}: {field} must be nonempty text")
        if not isinstance(record.get("publication_year"), int) or isinstance(record.get("publication_year"), bool):
            errors.append(f"{rid}: publication_year must be an integer")
        for field in ("disciplines", "concepts", "limitations", "competing_interpretations"):
            value = record.get(field)
            if not isinstance(value, list) or not value or not all(text(item) for item in value):
                errors.append(f"{rid}: {field} must be a nonempty text array")
        for field in ("cgv", "standards", "assets"):
            value = record.get(field)
            if not isinstance(value, list) or not all(text(item) for item in value):
                errors.append(f"{rid}: {field} must be a text array")
        try:
            url = urlparse(record.get("url") if isinstance(record.get("url"), str) else "")
            valid_url = url.scheme == "https" and bool(url.netloc)
        except ValueError:
            valid_url = False
        if not valid_url:
            errors.append(f"{rid}: source URL must be HTTPS")
        if not state(record.get("status")):
            errors.append(f"{rid}: invalid status")
        for field, allowed in (("pillars", PILLARS), ("domains", DOMAINS)):
            value = record.get(field)
            if not isinstance(value, list) or any(not isinstance(item, str) or item not in allowed for item in value):
                errors.append(f"{rid}: invalid {field}")
        history = record.get("revision_history")
        if not isinstance(history, list) or not history or any(
            not isinstance(item, dict) or not text(item.get("date")) or not text(item.get("change"))
            for item in history
        ):
            errors.append(f"{rid}: revision_history needs dated changes")
        links = record.get("candidate_requirements", [])
        if not identifiers(links, allow_empty=True) or any(item not in candidate_ids for item in links if isinstance(item, str)):
            errors.append(f"{rid}: unresolved candidate requirement ID")
        work_links = record.get("workstreams")
        if not identifiers(work_links) or any(item not in workstream_ids for item in work_links if isinstance(item, str)):
            errors.append(f"{rid}: unresolved workstream ID")
        status = record.get("status")
        expected_outcome = "accepted" if status in ("accepted", "integrated", "validated") else status
        if expected_outcome in ("accepted", "rejected", "deferred"):
            if not decision(record.get("maintainer_decision")) or record["maintainer_decision"]["outcome"] != expected_outcome:
                errors.append(f"{rid}: disposition requires an evidenced maintainer decision")
        elif record.get("maintainer_decision") is not None and not decision(record["maintainer_decision"]):
            errors.append(f"{rid}: malformed maintainer decision")

    for candidate in candidates:
        if not isinstance(candidate, dict):
            errors.append("candidate must be an object")
            continue
        cid = candidate.get("id", "<missing candidate id>")
        sources = candidate.get("sources")
        if not identifiers(sources) or any(item not in source_ids for item in sources if isinstance(item, str)):
            errors.append(f"{cid}: sources must resolve to registered records")
        if not text(candidate.get("concept")) or not text(candidate.get("requirement")):
            errors.append(f"{cid}: concept and requirement are required")
        work_links = candidate.get("workstreams")
        if not identifiers(work_links) or any(item not in workstream_ids for item in work_links if isinstance(item, str)):
            errors.append(f"{cid}: unresolved workstream ID")
        status = candidate.get("status")
        if not state(status):
            errors.append(f"{cid}: invalid status")
        expected_outcome = "accepted" if status in ("accepted", "integrated", "validated") else status
        if expected_outcome in ("accepted", "rejected", "deferred"):
            if not decision(candidate.get("maintainer_decision")) or candidate["maintainer_decision"]["outcome"] != expected_outcome:
                errors.append(f"{cid}: disposition requires an evidenced maintainer decision")
        elif candidate.get("maintainer_decision") is not None and not decision(candidate["maintainer_decision"]):
            errors.append(f"{cid}: malformed maintainer decision")
        if state(status) and status in {"integrated", "validated"} and not immutable_ref(candidate.get("implementation")):
            errors.append(f"{cid}: integration needs an exact implementation reference")
        if status == "validated" and not immutable_ref(candidate.get("assurance_evidence")):
            errors.append(f"{cid}: validation needs assurance evidence")

    # Links must be reciprocal, so an orphan cannot be hidden on either side.
    sources_by_id = {r.get("id"): r for r in records if isinstance(r, dict) and identifier(r.get("id"))}
    candidates_by_id = {c.get("id"): c for c in candidates if isinstance(c, dict) and identifier(c.get("id"))}
    for sid, source in sources_by_id.items():
        for cid in source.get("candidate_requirements", []) if isinstance(source.get("candidate_requirements"), list) else []:
            target = candidates_by_id.get(cid) if identifier(cid) else None
            if target is not None and isinstance(target.get("sources"), list) and sid not in target["sources"]:
                errors.append(f"{sid}: candidate {cid} lacks reciprocal source link")
    for cid, candidate in candidates_by_id.items():
        for sid in candidate.get("sources", []) if isinstance(candidate.get("sources"), list) else []:
            target = sources_by_id.get(sid) if identifier(sid) else None
            if target is not None and isinstance(target.get("candidate_requirements"), list) and cid not in target["candidate_requirements"]:
                errors.append(f"{cid}: source {sid} lacks reciprocal candidate link")

    external = data.get("external_registries", [])
    if not isinstance(external, list):
        errors.append("external_registries must be an array")
        external = []
    registry_map = {}
    for registry in external:
        if not isinstance(registry, dict):
            errors.append("external registry must be an object")
            continue
        kind = registry.get("kind")
        revision = registry.get("revision")
        ids = registry.get("ids")
        if not isinstance(kind, str) or kind not in {"research", "standards"} or kind in registry_map:
            errors.append("external registry kind must be unique and supported")
            continue
        if not text(registry.get("repository")) or not isinstance(revision, str) or not REVISION.fullmatch(revision):
            errors.append(f"{kind}: external registry needs repository and full commit revision")
        relative = registry.get("records_path")
        if not text(relative) or relative.startswith(("/", "\\")) or ".." in Path(relative).parts:
            errors.append(f"{kind}: invalid records_path")
        if not identifiers(ids, allow_empty=True):
            errors.append(f"{kind}: external registry IDs malformed")
            ids = []
        registry_map[kind] = set(ids)

    applicability = data.get("applicability_records", [])
    if not isinstance(applicability, list):
        errors.append("applicability_records must be an array")
        applicability = []
    applicability_ids = []
    for item in applicability:
        if not isinstance(item, dict):
            errors.append("applicability record must be an object")
            continue
        aid = item.get("id")
        applicability_ids.append(aid)
        kind = item.get("registry")
        external_id = item.get("external_id")
        if not identifier(aid) or not text(item.get("project")) or not text(item.get("judgment")):
            errors.append(f"{aid}: applicability needs ID, project and judgment")
        if not isinstance(kind, str) or kind not in registry_map or not identifier(external_id) or external_id not in registry_map.get(kind, set()):
            errors.append(f"{aid}: unresolved external registry reference")
        if not state(item.get("status")):
            errors.append(f"{aid}: invalid applicability status")
        for field, known in (("source_ids", source_ids), ("candidate_ids", candidate_ids)):
            links = item.get(field, [])
            if not identifiers(links, allow_empty=True) or any(link not in known for link in links if isinstance(link, str)):
                errors.append(f"{aid}: unresolved {field}")
        status = item.get("status")
        expected_outcome = "accepted" if status in ("accepted", "integrated", "validated") else status
        if expected_outcome in ("accepted", "rejected", "deferred"):
            if not decision(item.get("maintainer_decision")) or item["maintainer_decision"]["outcome"] != expected_outcome:
                errors.append(f"{aid}: evidenced decision required")
        elif item.get("maintainer_decision") is not None and not decision(item["maintainer_decision"]):
            errors.append(f"{aid}: malformed maintainer decision")
    if not all(identifier(item) for item in applicability_ids) or len(set(applicability_ids)) != len(applicability_ids):
        errors.append("applicability IDs must be nonempty, valid and unique")
    return errors


def verify_external(data, paths):
    """Check declared IDs in immutable Git revisions of owning registries."""
    errors = []
    declared = {item.get("kind"): item for item in data.get("external_registries", [])
                if isinstance(item, dict) and isinstance(item.get("kind"), str)}
    for kind, path in paths.items():
        item = declared.get(kind)
        if item is None:
            errors.append(f"{kind}: no matching external registry declaration")
            continue
        relative = item.get("records_path")
        if not text(relative) or relative.startswith(("/", "\\")) or ".." in Path(relative).parts:
            errors.append(f"{kind}: invalid records_path")
            continue
        try:
            raw = subprocess.check_output(
                ["git", "-C", str(path), "show", f"{item['revision']}:{relative}"],
                stderr=subprocess.PIPE,
            )
            source = json.loads(raw)
        except (KeyError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
            errors.append(f"{kind}: cannot read pinned registry: {exc}")
            continue
        entries = source.get("records") if isinstance(source, dict) else None
        if not isinstance(entries, list):
            errors.append(f"{kind}: pinned registry lacks records array")
            continue
        actual = {entry.get("id") for entry in entries
                  if isinstance(entry, dict) and identifier(entry.get("id"))}
        missing = set(item.get("ids", [])) - actual
        if missing:
            errors.append(f"{kind}: declared IDs absent at pinned revision: {sorted(missing)}")
    return errors


def main():
    if len(sys.argv) < 2 or len(sys.argv[2:]) % 2:
        print("usage: python validate_research_register.py REGISTER.json [--external KIND=REPO_PATH]...", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    paths = {}
    for flag, value in zip(sys.argv[2::2], sys.argv[3::2]):
        if flag != "--external" or "=" not in value:
            print("ERROR: expected --external KIND=REPO_PATH", file=sys.stderr)
            return 2
        kind, path = value.split("=", 1)
        paths[kind] = Path(path)
    if paths and not errors:
        declared_kinds = {item.get("kind") for item in data.get("external_registries", [])
                          if isinstance(item, dict)}
        if set(paths) != declared_kinds:
            errors.append("--external must supply every declared registry kind")
        else:
            errors.extend(verify_external(data, paths))
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1
    mode = "external IDs checked at pinned revisions" if paths else "structural checks only"
    print(f"OK: {len(data['workstreams'])} workstreams, {len(data['records'])} sources, {len(data['candidates'])} candidates; {mode}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
