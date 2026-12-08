# Governance Commons Ecosystem & Interoperability Commons

**Status:** Research / public documentation
**Authority:** Non-normative unless a document explicitly says otherwise
**Last verified:** 2026-09-30

Focused source review: [NIST and AAIF positioning, 2026-11-05](nist-aaif-positioning-review-2026-11-05.md).

Semantic seam test: [NIST agent identity × GC zero-trust, 2026-11-05](nist-agent-identity-zero-trust-seam-2026-11-05.md).

Source review: [organizational decision and institutional research, 2026-12-07](organizational-decision-research-2026-12-07.md).

## Research register

Use the [template](research-register-template.json) and [structural validator](validate_research_register.py) for research that may affect GC requirements. Keep populated registers private by default. A source record captures its citation, claim, limitations, competing interpretations, applicability, four-pillar and functional-domain links, candidate requirement IDs, status, decision, and revision history. Each candidate links back to registered sources.

Acceptance, rejection and deferral require a maintainer decision with authority, date, outcome and a commit-pinned evidence reference. Integration requires an exact implementation reference. Validation requires assurance evidence at an exact revision. Run `python docs/ecosystem/validate_research_register.py PATH/TO/REGISTER.json`. A passing result checks structure and traceability only; it does not establish scholarly quality, acceptance, implementation correctness, or publication authority.

For external scholarship or standards, `external_registries` identifies the owning repository, full commit revision, record path and stable record IDs. `applicability_records` keeps GC's project-specific judgment separate from those shared records and links to local source and candidate IDs. The validator checks internal references and pin format. To verify declared IDs in the exact external commits, supply every owning checkout using `--external research=PATH --external standards=PATH` as applicable. [Regression checks](tests/test_research_register.py) exercise missing IDs, malformed values, decisions and trace links.

## Strategic governance framework

GC's four organizing pillars are **Human Dignity**, **Interoperability**, **Shared Trust Principles**, and **Responsible Governance**. Authority, responsibility and accountability (ARA) are peer principles within Responsible Governance and inform the other pillars. This orientation guides GC as a meeting place for research, discussion, comparison, and suggestions. Protocols, practices, standards, and software discussed here keep their independent identities and authority; a tool or registry entry is not a source of governance authority.

The framework uses Ostrom's institutional levels and polycentric governance to examine bounded decision centers, rules in use and avenues for challenge. Simon's organizational decision research adds attention to decision premises, human limits, available information and review effort. These are analytical foundations for assessing GC requirements, not automatic adoption of every rule from their original domains. The [source review](organizational-decision-research-2026-12-07.md) records the transfer limits.

GC distinguishes normative obligations, operational decisions and assurance evidence. Its Common Governance Vocabulary work separates definitions, controlled terms, taxonomies, formal relationships and institutional-rule analysis. Research and external standards retain their own source and version identities; GC records project-specific applicability before any adoption decision. A traceable claim connects a pillar and requirement to its authority decision, owning artifact revision and observed evidence. A source citation, a working implementation, a self-assessment and independent conformance are different claims.

An institutional architecture and maturity model can guide future stewardship, standards work, research, participation, appeals and assurance. Describing a target body or maturity stage does not establish that body, delegate authority or verify the stage. Existing GC specifications and independently governed projects keep their own owners and versioned interfaces.

This is a non-normative public summary of the completed local strategic framework. Exact historical wording for some earlier requirements was unavailable; new candidate wording is identified separately and is not presented as recovered text. A GC specification changes only through its existing authority and adoption process.

## Purpose

Governance Commons is intended to function as a **commons**, not as an authority over the ecosystem.

The Commons exists to:

- collect relevant standards, protocols, research, organizations, and implementation work;
- make relationships among them easier to understand;
- preserve primary-source evidence and version context;
- distinguish documented fact from interpretation and proposal;
- identify overlap, complementarity, gaps, conflicts, limitations, and unresolved questions;
- teach the ecosystem to humans and make it easier for systems to navigate;
- surface warnings when a claim, metric, standard, implementation, or interoperability statement has important limitations; and
- contribute useful work back to existing communities where appropriate.

GC does not claim ownership, endorsement, certification, governance authority, or affiliation with external organizations merely because they are documented or linked here.

## Commons model

The public model is:

**Collect → Contextualize → Connect → Verify → Teach → Warn → Contribute**

The goal is information compaction without loss of provenance.

GC should prefer:

**source → evidence → context → interpretation → proposal**

over:

**claim → repetition → assumed authority**

## Relationship vocabulary

| Relationship | Meaning |
| --- | --- |
| REFERENCE | GC points users to relevant external work. |
| ALIGN | GC uses compatible terminology, concepts, or requirements. |
| INTEROPERATE | A concrete technical interoperability relationship exists or is being tested. |
| CROSSWALK | GC documents correspondence or differences between systems. |
| ADOPT | GC deliberately uses an external specification rather than recreating it. |
| CONTRIBUTE | GC has a candidate contribution for an external community. |
| RESEARCH | GC is investigating the relationship; no conclusion is implied. |
| WARN | GC documents a limitation, risk, ambiguity, conflict, or failure mode. |
| DISTINGUISH | GC documents an important semantic or scope difference. |

These labels describe GC's relationship to the work. They do not rate or rank the external project.

## Evidence discipline

Every ecosystem entry should preserve, where available:

- official project or organization name;
- official source URL;
- specification version or revision;
- publication or verification date;
- lifecycle/status;
- primary-source citation;
- scope;
- GC relationship;
- known overlap;
- known difference;
- proposed adoption or interoperability action;
- uncertainty or unresolved questions.

A current statement must not be inferred from an old version merely because the project name is unchanged.

## GC's own work

GC's work should be documented alongside external work rather than above it.

Relevant GC material includes:

- Agent Dossier;
- Agent Matrix;
- ONS;
- Agent Team Protocol;
- Agent Project Orchestrator;
- Governance Record;
- ConformanceReport;
- Governed Event;
- time.loc;
- evidence and authority separation;
- Meaning–Metric Separation;
- Diagnostic Non-Dispositive;
- Non-Exhaustiveness and Anti-Authority;
- provenance-bounded claims; and
- human authority / bounded autonomy.

These are subject to the same documentation discipline: overlap with external work must be acknowledged, and distinctiveness must be demonstrated rather than asserted.

## What this is not

The Commons is not:

- a claim that GC is the universal governance authority;
- a certification registry for external standards;
- a substitute for reading the primary specification;
- a ranking of standards or organizations;
- a statement of endorsement or affiliation;
- a guarantee that an implementation conforms merely because it appears in the ecosystem map.

## Initial ecosystem areas

GC should maintain a living map covering at least:

1. Agent standards and ecosystem coordination
2. Identity, credentials, and trust
3. Authorization, delegation, and revocation
4. Agent interoperability protocols
5. Observability and telemetry
6. Provenance and authenticity
7. AI security
8. AI risk and management systems
9. Impact assessment
10. Evaluation, reliability, and measurement
11. Law, regulation, and standards alignment
12. Academic and independent research
13. Open-source implementations
14. Human oversight and organizational governance

## Current anchor ecosystems

The first research inventory should include, at minimum:

- NIST AI Agent Standards Initiative
- Agentic AI Foundation
- Agent Governance Foundation / AAP
- Model Context Protocol
- Agent2Agent
- Linux Foundation
- W3C Verifiable Credentials and related identity work
- C2PA
- OpenTelemetry
- OWASP GenAI Security Project
- ISO/IEC AI standards, including ISO/IEC 42001, ISO/IEC 42005, and ISO/IEC 23894
- NIST AI Risk Management Framework
- IETF
- IEEE
- OASIS
- ETSI
- CEN/CENELEC
- relevant academic and independent research communities

This list is deliberately non-exhaustive.

## GC position

The central working thesis is:

> **Governance Commons provides common ground for discovering, connecting, comparing, verifying, teaching, and improving governance standards and practices. It does not need to own them.**

GC can be an umbrella in the sense of **common context and navigation**, while external organizations retain authority over their own standards, projects, specifications, and communities.

## Core semantic rule

> **No stage may silently impersonate the authority of another.**

A telemetry system can report an observation without deciding what it means.

An evaluation metric can measure a property without defining the universe it claims to represent.

An authorization system can issue a decision without becoming the sole source of historical evidence about what happened afterward.

A governance record can preserve evidence without acquiring the authority that generated the evidence.

A research summary can explain a source without becoming the source.

## Working evidence chain

**Observation → Evidence → Interpretation → Authority → Action**

These categories may interact, but they are not interchangeable.

The Commons should document the boundaries between them.

## Success condition

The Commons succeeds when useful knowledge becomes easier to find, understand, verify, compare, and apply — including when the correct outcome is to adopt, align with, contribute to, interoperate with, or retire GC work in favor of a better external solution.

That is the point of the Commons.
