# Governance Commons — Charter

**AUTHORITY LEVEL: AL:3**
**Status:** ACTIVE
**Established:** 2026-06-05

AL:3 entries are inviolable invariants. They can only be changed by the founding maintainer and
require a new GC-CHARTER entry in this file. AL:2 decisions (ecosystem plan) and AL:1 decisions
(per-repo devpaths) operate within the constraints set here, not above them.

---

## GC-CHARTER-001 — Founding Maintainer

**jj-ervin** (Jess Ervin) is the founding maintainer of Governance Commons.

AL:3 decisions require founding maintainer approval. There is no other mechanism for changing
charter entries while the project is pre-public-governance. A steering committee or working group
structure, when established (target PASS-5), will define how AL:3 authority is delegated.

---

## GC-CHARTER-002 — Licensing

All Governance Commons specifications, schemas, tooling, and documentation are licensed under
**Apache License 2.0** unless explicitly stated otherwise in a sub-repo's LICENSE file.

Contributions to Governance Commons repos imply the contributor grants a license under Apache 2.0.
No contributor license agreement (CLA) is currently required. This will be revisited at PASS-5
when the public release train and GitHub org are established.

---

## GC-CHARTER-003 — Project Name and Namespace

The canonical project name is **Governance Commons**. The canonical domain is **governancecommons.org**.

- All schema `$id` URLs MUST use the `governancecommons.org` base domain
- The GitHub organization MUST be `governancecommons` when created
- Per-standard subdomains (`agent-dossier.org`, etc.) redirect to `governancecommons.org/{standard}/`
- Naming policy: Adopters may make accurate nominative statements (e.g., "compatible with Agent Dossier"), but implied endorsement, certification, or official affiliation is prohibited. No official certification program currently exists.
- Publication namespaces: `governance-commons` on PyPI is a transitional exception; it will be deprecated once a functional `@governancecommons/toolkit` (or equivalent GC Toolkit package) exists and has carried a deprecation notice for at least one release cycle. Other package registries MUST use scoped names (e.g., `@governancecommons/toolkit` for npm).

---

## GC-CHARTER-004 — Standard Independence

The active Governance Commons specification family consists of Agent Dossier, Agent Matrix,
and ONS. Each specification
is independently versioned and independently releasable. No standard requires another to
release in lock-step. Agent Team Protocol is emerging pre-release work and is not part of the
GC v1.2.0 pinned baseline.

Agent Project Orchestrator is classified as a reference-runtime candidate, not a
specification. It earns the reference-runtime label only once it consumes canonical released
Agent Dossier schemas. Vendoring remains permitted for offline use where each vendored schema
records its release tag, immutable commit SHA, schema path, and content digest, with automated
drift detection.

GC ecosystem release milestones (e.g., GC v1.2.0) are informational pinning contracts for adopters.
They do not gate or block any standard's own release cadence. Compatibility tables are split into normative standards compatibility (from which umbrella releases are derived) and non-normative "tested with" runtime and tooling versions. Tooling or runtime versions (such as `min_orchestrator_version`) no longer determine an umbrella standards release. Umbrella releases are generated or validated from component compatibility data, not hand-authored.

This invariant (DDR-2 at AL:2) is promoted to AL:3 because collapsing standard independence would
require migrating all standards and all adopters simultaneously — a class of change that cannot be
undone without breaking the ecosystem.

---

## GC-CHARTER-005 — Reference, Not Inherit

Governance Commons standards reference each other; they do not inherit from each other.

A standard may declare a `compat:` constraint naming a minimum version of a peer standard, but
it MUST NOT embed or reproduce normative content from a peer standard's source files. Cross-standard
references use published schema `$id` URIs and git tag pins. This ensures each standard can be
adopted independently without pulling in the full ecosystem.

---

## Appendix: Authority Level Summary

| Level | Who | Scope | Change mechanism |
| --- | --- | --- | --- |
| AL:3 | Founding maintainer only | Charter invariants (this file) | New GC-CHARTER-NNN entry |
| AL:2 | GC project maintainer | Ecosystem plan, compatibility constraints, release milestones | Recorded maintainer decision and reviewable evidence |
| AL:1 | Spec owner | Per-repo devpath, architecture, release cadence | Reviewable change record in the owning repository |

## GC-CHARTER-006 — Prospective change recording

The founding maintainer authorized retirement of PASS/RUN as a mandatory
development methodology effective 2026-12-08. New AL:1 and AL:2 decisions
require the competent authority and a reviewable record, but no numbered PASS
entry solely to authorize or close the work. Existing PASS entries retain their
historical meaning. This change does not alter the AL:3 founder sign-off rule
or release and conformance evidence requirements.

---

## GC-CHARTER-007 — Initiative and independent work

**Founder direction, 2026-12-08.** Governance Commons is the initiative and
meeting place for research, discussion, public explanation, suggestions, and
community participation around its governance pillars. Its name and brand
identify that initiative and its website, not a software suite, standards
family, coding method, or repository-governance system.

Protocols, practices, specifications, and software discussed here are to have
their own names, owners, versions, repositories, and evidence. Governance
Commons may convene work, compare sources, recommend improvements, and link to
independent artifacts. Association with the initiative does not make an
artifact a Governance Commons standard or software product, confer adoption or
conformance, or transfer its authority.

This entry prospectively supersedes GC-CHARTER-003's GC-domain and package-name
requirements for independently owned artifacts, GC-CHARTER-004's active GC
specification-family and umbrella-release framing, and GC-CHARTER-005's
description of a GC standards family. Existing release pins, published schema
`$id` values and URLs, package identities, repository locations, licenses, and
historical records remain valid evidence at their original versions. Their
replacement or transfer requires an explicit, versioned compatibility and
publication decision by each owning project. This entry itself performs no
rename, transfer, release, or change to a published contract.

---

## GC-CHARTER-008 — Research, standards and institutional governance mission

**Founder direction, 2026-12-08.** Governance Commons is an independent, open research, standards and institutional governance initiative, not a software development organization. Its mission is to advance responsible, interoperable governance of human–AI and multi-agent institutions.

Its four pillars are Human Dignity, Interoperability, Shared Trust Principles, and Responsible Governance. Authority, Responsibility, and Accountability are peer principles of Responsible Governance. The initiative develops its intellectual and institutional foundations through interdisciplinary research, including the work of Elinor Ostrom and Herbert A. Simon; polycentric governance, separation of powers, checks and balances, subsidiarity, meaningful human oversight, and institutional accountability; and normative, operational, and assurance domains.

The initiative's substantive activities are research, governance framework development, common governance vocabulary and institutional grammar, standards research and engagement, technology-neutral assessment and conformance criteria, public education, and publication. It may develop and propose governance guidance and standards-oriented work without representing independently owned specifications as a GC standards family. Research findings, proposals, normative adoption, implementation, and validated conformance are distinct states.

Software products, SDKs, CLIs, runtimes, portals, and implementation services are not standing development obligations of Governance Commons. Independent implementations retain their own owners, names, repositories, licensing, versioning, and release decisions. Demonstrations or reference implementations are optional and must serve an identified research or governance objective; existing technologies are preferred where adequate. The public website serves research, publication, education, and community engagement, not a mandatory software distribution train.

This entry clarifies GC-CHARTER-007 and supersedes prospective software-product and umbrella-release obligations in earlier planning records. It does not erase historical work, alter published contracts or licenses, certify an implementation, approve a candidate requirement, or declare a release complete. The existing strategic research and governance framework remain in scope.
