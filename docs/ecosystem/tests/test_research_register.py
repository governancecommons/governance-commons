"""Regression checks for the public research-register validator."""

import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from unittest.mock import patch

from validate_research_register import validate, verify_external  # noqa: E402


def fixture():
    source = {
        "id": "SRC-1", "citation": "Example source", "url": "https://example.org/source",
        "author": "Example Author", "publication_year": 2026,
        "disciplines": ["governance"], "source_class": "primary",
        "framework": "example", "concepts": ["authority"], "claim": "Example claim",
        "evidence_quality": "unverified", "limitations": ["Example only"],
        "competing_interpretations": ["Other explanation"],
        "applicability": "Question for GC", "pillars": ["Responsible Governance"],
        "domains": ["normative"], "cgv": [], "standards": [], "assets": [],
        "candidate_requirements": ["CAND-1"], "assurance": "Review needed",
        "status": "assessed", "maintainer_decision": None,
        "revision_history": [{"date": "2026-12-07", "change": "Initial"}],
        "workstreams": ["WORK-1"],
    }
    candidate = {
        "id": "CAND-1", "sources": ["SRC-1"], "workstreams": ["WORK-1"],
        "concept": "authority", "requirement": "Candidate only",
        "status": "proposed", "implementation": None,
        "assurance_evidence": None,
    }
    return {
        "schema_version": "gc-ecosystem-research.v1", "visibility": "private-draft",
        "workstreams": [{"id": "WORK-1", "title": "Example", "status": "assessed",
                         "objectives": ["ONE"]}],
        "records": [source], "candidates": [candidate],
        "external_registries": [{"kind": "research", "repository": "owner/research-registry",
                                 "revision": "a" * 40, "records_path": "registry/sources.json",
                                 "ids": ["RR-SRC-0001"]}],
        "applicability_records": [{"id": "APP-1", "project": "Governance Commons",
                                   "registry": "research", "external_id": "RR-SRC-0001",
                                   "source_ids": ["SRC-1"], "candidate_ids": ["CAND-1"],
                                   "judgment": "Candidate relevance only", "status": "assessed"}],
    }


class ResearchRegisterTests(unittest.TestCase):
    def test_valid_fixture(self):
        self.assertEqual(validate(fixture()), [])

    def reject(self, change):
        data = copy.deepcopy(fixture())
        change(data)
        self.assertTrue(validate(data))

    def test_missing_and_empty_ids(self):
        for value in (None, "", [], {}):
            with self.subTest(value=value):
                self.reject(lambda data: data["records"][0].update(id=value))

    def test_malformed_types_do_not_crash(self):
        for field, value in (("pillars", "Responsible Governance"),
                             ("status", {}), ("candidate_requirements", [{}]),
                             ("revision_history", "today"), ("url", [])):
            with self.subTest(field=field):
                self.reject(lambda data: data["records"][0].update({field: value}))
        self.reject(lambda data: data.update(schema_version={}))
        self.reject(lambda data: data.update(visibility=[]))
        self.reject(lambda data: data["records"][0].update(url="https://[bad"))

    def test_workstream_and_reciprocal_links(self):
        self.reject(lambda data: data["candidates"][0].update(workstreams=["MISSING"]))
        self.reject(lambda data: data["records"][0].update(candidate_requirements=[]))
        self.reject(lambda data: data["candidates"][0].update(sources=["MISSING"]))

    def test_decision_requires_evidence(self):
        self.reject(lambda data: data["candidates"][0].update(status="accepted", maintainer_decision="yes"))
        self.reject(lambda data: data["candidates"][0].update(
            status="accepted", maintainer_decision={"id": "D-1", "authority": "owner",
                                                    "date": "2026-12-07", "scope": "candidate",
                                                    "outcome": "accepted", "evidence_ref": ""}))
        self.reject(lambda data: data["candidates"][0].update(status="validated"))
        self.reject(lambda data: data["candidates"][0].update(
            status="accepted", maintainer_decision={"id": "D-1", "authority": "owner",
                                                    "date": "2026-12-07", "scope": "candidate",
                                                    "outcome": "accepted", "evidence_ref": "docs/decision.md@main"}))
        approved = fixture()
        approved["candidates"][0].update(status="accepted", maintainer_decision={
            "id": "D-1", "authority": "owner", "date": "2026-12-07",
            "scope": "candidate", "outcome": "accepted",
            "evidence_ref": "docs/decision.md@" + "a" * 40 + ":D-1",
        })
        self.assertEqual(validate(approved), [])

    def test_external_registry_trace(self):
        self.reject(lambda data: data["applicability_records"][0].update(external_id="RR-SRC-404"))
        self.reject(lambda data: data["external_registries"][0].update(revision="moving-main"))
        self.reject(lambda data: data["applicability_records"][0].update(source_ids=["MISSING"]))

    def test_pinned_registry_content(self):
        with patch("validate_research_register.subprocess.check_output",
                   return_value=b'{"records": [{"id": "RR-SRC-OTHER"}]}'):
            errors = verify_external(fixture(), {"research": Path("unused")})
        self.assertTrue(any("absent at pinned revision" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
