# DEV-PATH — Governance Commons Ecosystem Path

**AUTHORITY LEVEL: AL:2**
**Status:** ACTIVE
**Updated:** 2026-06-05

---

## CANONICAL DOC RULE

`DEV-PATH.md` owns: ecosystem phases, authority model, design decision record.
`DEV-PLAN.md` owns: current execution state, release train, compatibility matrix, gap checklist.

Sub-repo planning files (`agent-dossier/ROADMAP.md`, `agent-project-orchestrator/DevPath-v1.0.md`, etc.)
are **AL:1** — they govern their own repos and do not supersede this file.
This file does not contain per-repo task lists. It sets ecosystem structure and phase gates only.

---

## AUTHORITY MODEL

| Level | Scope | Who can change |
| --- | --- | --- |
| AL:3 | Ecosystem charter — inviolable invariants, licensing model, GC naming, **publish timing, public registry releases, tag creation that triggers publish workflows** | Founder only. Recorded as GC-CHARTER entries. |
| AL:2 | This file + DEV-PLAN — compatibility constraints, release milestones, design decisions, **PASS exit criteria, opening/closing PASSes, GC release milestone declarations** | GC project maintainer. Changes require a GC-PASS entry. |
| AL:1 | Individual repo devpaths — implementation, architecture, release cadence within a spec's scope | Spec owner, independently of ecosystem cadence. |

**Boundary rule:** AL:2 sets compatibility constraints and release milestones. It cannot dictate
implementation choices or release cadence inside any AL:1 repo devpath.

**Agent boundary rule:** Agents (human-assisted or autonomous) operating in this ecosystem are
bound by `governance/agent-constraints.yaml` (GC-CONSTRAINT-001). Key restrictions:

- Agents MUST NOT write or modify PASS exit criteria without maintainer sign-off (AL:2)
- Agents MUST NOT open or close a PASS gate without maintainer confirmation (AL:2)
- Agents MUST NOT publish to any public registry or create publish-triggering tags (AL:3)
- Agents MUST NOT record a DevPath/DevPlan decision as final without maintainer sign-off (AL:2)
- Agents proposing AL:2+ changes MUST flag them: `PROPOSED — requires AL:2 sign-off`
- When uncertain whether a change requires AL:2+ approval, agents MUST ask before writing

---

## PRODUCT CONTEXT

Governance Commons is the portable standards layer in a two-layer product stack:

```text
Governance Commons (governancecommons.org)
  Standards, schemas, specs, compliance mappings, audit contracts
  Portable across organizations and portfolios
        │
        ▼
DevX Control Plane (devx-control-plane)
  Registry, dashboard, planning templates, boundary doctrine, agent routing
  The operational layer developers clone and run
```

**GC without DCP** is a standard without an implementation — useful for enterprises and compliance, harder to adopt for solo developers and small teams.
**DCP without GC** is tooling without a standard underneath — useful but not defensible long-term.
**Together** they are a complete AI project governance stack.

### Product Tracks

There are two go-to-market tracks. Both draw from the same underlying stack.

**Starter track** — lightweight, public, adoption-focused. A simple `.governance/` folder structure with compatibility files for AGENTS.md, CLAUDE.md, Cursor rules, and Copilot instructions. Entry point for solo developers and small teams. Validates market demand. Builds brand.

**Full dev track** — the deep technical stack. Agent identity specs, zero-trust protocols, handoff envelopes, NIST/ISO compliance mappings, audit log chains, conformance reporting. Entry point for teams that need governed multi-agent infrastructure and compliance evidence.

The starter track is the doorway. The full dev track is the engine. They share the same brand and domain.

### OSS Core Baseline Freeze

Founder direction recorded 2026-06-09: the PASS-5 Batch 2 specification surface is the
open-source Governance Commons core baseline. From this point until the first public GC
release declaration, baseline work is limited to release polish, website publication,
schema/static asset publication, bug fixes, documentation corrections, compatibility cleanup,
and public release mechanics. New category-defining capability work belongs in PASS-6 as
optional profiles, not in the frozen OSS baseline.

This is a freeze, not a fork. Governance Commons remains the open standard core. Commercial
or paid-tier value should be implemented around optional PASS-6 profiles, hosted services,
developer tooling, evidence automation, managed registries, audit replay, policy packs, and
control-plane UX. Forking is deferred unless a future licensing, IP, or operational boundary
requires it.

---

## THREE DESIGN DECISIONS

Source 102 identified three decisions that determine whether multi-repo ecosystem architecture
works in practice. Answers are binding at AL:2. Full rationale in `DEV-PLAN.md`.

**DDR-1 — Version conflict handling.**
Specs declare `BREAKING:` + `breaking_consumers:` in their CHANGELOG when a breaking change
is proposed. The ecosystem DEV-PLAN records a coordinated update item. Downstream specs enter
compat-hold. The next GC release milestone is blocked until all named consumers resolve.
Machine-readable contract: `compat:` field in `projects.yaml`.

**DDR-2 — Release train mechanics.**
Each spec ships on its own cadence with no shared devpath. GC release milestones (e.g., GC v1.2.0)
are informational pinning contracts that name the minimum compatible version of each spec.
They do not gate any spec's CI. Adopters who need a stable multi-spec combination pin to a GC
milestone. The milestone is declared `READY` only after all named versions are published and the
compatibility matrix shows no open compat-hold items.

**DDR-3 — Authority model.**
Answered in the table above. Key boundary: AL:2 cannot reach into AL:1 scope.

**DDR-4 — Aspirational peer ecosystems.**
hbl and osprey are not real repos yet. They MUST NOT appear in architecture diagrams as
established peers until they exist. They are recorded as `status: planned` in `projects.yaml` only.

**DDR-5 — Inter-repo reference mechanism.**
Repos reference each other by git tag pin or semver range declared in `compat:` fields.
Prose references in specs use schema URIs. No repo inherits from another — reference only.

**DDR-6 — Timestamp requirement.**
All governance artifacts — PASS records, handoff envelopes, telemetry events, registry entries,
governance documents, and agent-produced scaffolding or implementation outputs — MUST carry a
machine-readable timestamp at the point of creation or emission. No governance artifact is
audit-complete without a timestamp. Timestamps MUST use ISO 8601 / RFC3339 UTC
(`YYYY-MM-DDTHH:MM:SSZ`). This is an AL:2 requirement effective 2026-06-06. The requirement is
implemented across five layers, each scoped to the PASS where it becomes enforceable.

**Canonical field naming (per ONS separator semantics):**

- Document level: `time.loc:` (colon-qualified key, human-readable metadata block)
- Schema level: `*_at` suffix — `created_at`, `emitted_at`, `accepted_at`, `authored_at`
- Telemetry level: `timestamp` (existing field in telemetry_trace_schema) + `time_loc` key in APO telemetry.emit() calls

**Five-layer implementation scope:**

| Layer | Artifact / system | Required field(s) | PASS | Gap / item |
| --- | --- | --- | --- | --- |
| L1 | DEV-PLAN, DEV-PATH, registry files, ONS CHANGELOG entries | `time.loc:` header field | PASS-0 — done | Convention |
| L2 | agent-dossier handoff envelopes; telemetry lifecycle events | `emitted_at` (REQUIRED), `accepted_at` (OPTIONAL); event types: `pass_written`, `scaffold_started`, `scaffold_completed`, `implementation_started`, `implementation_completed`, `doc_written`, `registry_updated` | PASS-1 | GC-1-A-TL-01, GC-1-A-TL-02 |
| L3 | observability-contract.yaml gc.agent.* event schema | `time_loc` required field on every gc.agent.* event | PASS-4 | GC-3-E-01 (existing) |
| L4 | agent-project-orchestrator telemetry.emit() | `time_loc` required key in every emit call; runtime validation rejects emission without it | PASS-2 | GC-1-D-TL-01 |
| L5 | GC release milestone review gate | All specs in the milestone declare timestamp conformance at their declared profile level | PASS-0 — this DDR | AL:2 rule |

**DDR-7 — OSS baseline freeze, version boundary, and fork posture.**
The PASS-5 Batch 2 surface is the frozen OSS core baseline for the first public Governance
Commons release. PASS-5 completion work may prepare and publish that baseline, but MUST NOT
add new baseline scope. Versioning should happen at the GC release-manifest boundary soon;
forking should not happen now. PASS-6 is the proper home for optional category-defining
profiles and commercial-capability implementation paths.

**DDR-9 — Review grammar promotion boundary.**
`C:\dev\docs\REVIEW-GRAMMAR.md` is the local portfolio working grammar for commands such as
normalize, validate, verify, trace, adversarial audit, meta-audit, authority audit, registry
audit, and close the loop. Governance Commons now carries a draft portable profile at
`profiles/review-grammar/`. The profile may be used by adopters as draft guidance, but it is
not release-pinned as a GC standard until accepted by a future GC PASS or RFC.

---

## ECOSYSTEM PHASES

Each phase maps to one or more PASSes in `DEV-PLAN.md`. Phase exit criteria must all be met
before the next phase begins. Per-repo implementation work happens inside each repo's own devpath.

---

### PASS-0 — Ecosystem Planning Baseline

**Goal:** Governance Commons has root planning infrastructure, authority model, and machine-readable
project registry. The five design decisions are answered and binding.

**Exit criteria:**

- DEV-PATH.md, DEV-PLAN.md, TRACKS.md, projects.yaml, tools/gc-status.ps1 all exist and are current
- Three source_102 design decisions answered and recorded (DDR-1 through DDR-5)
- tools/gc-status.ps1 runs against all sub-repos without errors
- All sub-repos listed in projects.yaml with correct group, status, and compat fields

**Status:** 🔄 In progress

---

### PASS-1 — Spec Correctness and Validation

**Goal:** All four specs meet a minimum public quality bar. Schemas validate their own examples.
Normative language is unambiguous. Stale documentation corrected. No spec contradicts its own schema.

**Exit criteria:**

- ONS: RFC 2119 normative language throughout; stale header fixed; conformance schema aligned
- ONS: cluster registration protocol defined and registry file exists
- Agent Dossier: package metadata present; JSON Schema validation wired into tooling; PASS ID enforced
- Agent Dossier: handoff envelope `emitted_at` field (REQUIRED) and `accepted_at` field (OPTIONAL) defined in spec and schema — Layer 2 timestamp requirement (DDR-6)
- Agent Dossier: telemetry_trace_schema extended with lifecycle event types: `pass_written`, `scaffold_started`, `scaffold_completed`, `implementation_started`, `implementation_completed`, `doc_written`, `registry_updated` — Layer 2 timestamp requirement (DDR-6)
- Agent Matrix: formal SLA/SLO schema; MCP alignment stub; multi-provider SKU fields
- APO: DevPath + Tracks reflect actual implementation state; level-2 escalation reachable; runtime-contract.yaml compiles deterministically
- All specs: valid and invalid test vectors exist for all schemas

**Status:** ✅ COMPLETE — gate review passed 2026-06-07 (GC-PASS-0002.00). All eight exit criteria met. Minor note: agent-matrix lacks invalid test vectors — deferred to PASS-3 tooling work, not blocking.

---

### PASS-2 — Protocol, Security, and Identity Baseline

**Goal:** Move from document-level governance to protocol-aware, zero-trust governance.
Handoff envelopes are cryptographically signed. Agent identity has a cryptographic binding.
Major interoperability protocols (A2A, MCP, CloudEvents) have explicit governance positions.

**Exit criteria:**

- Handoff envelope signature schema defined (JWS/Ed25519)
- Agent identity binding spec defined (public key or DID-compatible reference)
- A2A binding: task lifecycle states, streaming, push notifications, auth headers documented
- MCP governance: tool scopes, trust levels, resource URI rules defined
- CloudEvents binding spec for lifecycle and audit events defined
- STRIDE-style threat model for multi-agent systems published
- Trust establishment, rotation, and revocation rules defined
- APO runtime: `time_loc` is a required key in every `telemetry.emit()` call; runtime rejects emission without it — Layer 4 timestamp requirement (DDR-6, gap GC-1-D-TL-01)

**Status:** ✅ COMPLETE — gate review passed 2026-06-07 (GC-PASS-0012.00). All 8 exit criteria met.

---

### PASS-3 — Tooling, SDKs, and Packaging

**Goal:** Adoption does not require cloning repos and running scripts manually.
Validator packages are installable. CI integration is one file copy away.

**Exit criteria:**

- governance-commons-py package builds clean (sdist + wheel), passes twine check, publish workflow in place
- governance-commons-js package builds clean (ESM + CJS + types), passes npm pack, publish workflow in place
- TypeScript reference implementation for ONS exists (prerequisite for VS Code extension)
- GitHub Actions validate-dossier.yml workflow template exists and is usable by adopters
- Conformance report format defined (machine-readable pass/fail with spec version and rule IDs)
- CLI wrappers with stable command names for Python and TypeScript validators

Note: actual registry publish (PyPI + npm) is a PASS-5 exit criterion, not PASS-3.

**Status:** ✅ COMPLETE — gate review passed 2026-06-08 (GC-PASS-0013.00). All 6 exit criteria met.

---

### PASS-4 — Observability and Evidence

**Goal:** Governance events produce standard telemetry. Compliance evidence is machine-readable,
signed, and exportable to external audit systems.

**Exit criteria:**

- observability-contract.yaml defines gc.agent.* OTEL semantic conventions (span names for task start/handoff/escalation/completion, metric names, log body schema)
- observability-contract.yaml: all gc.agent.* events carry mandatory `time_loc` field; canonical lifecycle event types (`gc.agent.pass.written`, `gc.agent.scaffold.started`, `gc.agent.scaffold.completed`, `gc.agent.implementation.started`, `gc.agent.implementation.completed`, `gc.agent.doc.written`, `gc.agent.registry.updated`) are defined with required fields — Layer 3 timestamp requirement (DDR-6, gap GC-3-E-01)
- Agent lifecycle events have a canonical structured event schema
- Tamper-evident audit log hash chaining spec defined
- Signed compliance evidence export format defined
- NIST AI RMF, EU AI Act, ISO 42001 control mappings produce machine-readable evidence artifacts
- Anomaly detection event categories defined

**Status:** ✅ COMPLETE — gate review passed 2026-06-08 (GC-PASS-0015.00). All 7 exit criteria met. Note: EU AI Act coverage satisfied via `control_frameworks` reference in `schemas/gc-compliance-evidence.schema.json` (GC-4-E-04); standalone mapping deferred to PASS-5 or later.

---

### PASS-5 — Public Release Train

**Goal:** Governance Commons ships as a coherent versioned ecosystem without collapsing
child repo autonomy. Release consumers can see exactly which spec versions are included.
Each child repo can still patch independently.

**Exit criteria:**

- governance-commons-py published to PyPI (moved from PASS-3)
- governance-commons-js published to npm (moved from PASS-3)
- Release train manifest format defined and used for GC v1.2.0 declaration
- GitHub org (governancecommons) created; all spec repos transferred or mirrored
- governancecommons.org live with ecosystem and per-standard pages
- GitHub Releases exist for all included spec versions
- RFC/proposal process documented and publicly accessible
- ADOPTERS.md and conformance badge criteria defined
- All included spec versions have release notes and migration notes

**Status:** 🔵 OPEN — PASS-4 gate review GC-PASS-0015.00 cleared on 2026-06-08

---

### PASS-6 — Category-Defining Profile

**Goal:** Ahead-of-curve features shipped as optional, versioned, testable profiles.
Baseline adopters are not forced into experimental features. Governance Commons has
demonstrable technical leadership beyond table-stakes compliance.

**Exit criteria (select three of the following to advance):**

- Federated Agent Trust Network protocol proposal published
- Constitutional governance layer (constitution.yaml) spec published
- Temporal authority window schema defined and validated
- Budget governance spec (cost-overrun → escalation) defined
- Governance diff and audit replay format defined
- Edge/offline governance profile defined
- ONS LSP prototype path documented
- Review grammar profile or RFC accepted, if the local root grammar proves stable enough to
  promote beyond the `C:\dev` portfolio

**Status:** ⬜ Not started

---

## GC-PASS REGISTRY

| GC-PASS | Description | Date | Status |
| --- | --- | --- | --- |
| GC-PASS-0001.00 | Ecosystem planning infrastructure declared — PASS-0 bootstrap | 2026-06-05 | 🔄 |
| GC-PASS-0002.00 | PASS-1 gate review — all 8 exit criteria passed; PASS-2 open | 2026-06-07 | ✅ |
| GC-PASS-0012.00 | PASS-2 gate review — all 8 exit criteria met; PASS-3 open | 2026-06-07 | ✅ |
| GC-PASS-0013.00 | PASS-3 gate review — all 6 exit criteria met; PASS-4 open | 2026-06-08 | ✅ |
| GC-PASS-0014.00 | GC-CONSTRAINT-001 — agent authority constraints registered; DEV-PATH authority model strengthened | 2026-06-08 | ✅ |
| GC-PASS-0015.00 | PASS-4 gate review — all 7 exit criteria met; PASS-5 open | 2026-06-08 | ✅ |

---

*This file sets ecosystem structure and phase gates. Per-repo task execution lives in each repo's own devpath.*

---

## INDUSTRY GAP ANALYSIS — Governance Commons

**Framework:** 12-question gap analysis (c:\dev\docs\gap-analysis-framework.md v1.1)
**Applied:** 2026-06-16
**Scope:** Governance Commons as an AI agent governance standards ecosystem
**Gap states:** `open` | `spec-complete` | `release-complete` | `runtime-complete`

A gap is not closed until: (1) mechanism exists, (2) it is tested, (3) it is observable, (4) it is discoverable.

---

| Q | Area | Priority | Gap | Status | Suggested Action |
| --- | --- | --- | --- | --- | --- |
| Q1 | Regulatory | High | EU AI Act (Aug 2, 2026) not a release gate; GDPR data subject rights not modeled; CO ADMT 2027 not addressed | open | Add jurisdiction profiles to PASS-6: EU AI Act, GDPR, CO ADMT 2027, CA/NY transparency |
| Q2 | Standards | High | SLSA provenance and SBOM open; ISO 42001 + NIST AI RMF + SOC 2 mapped but not published as release artifacts | spec-complete | Finish SLSA provenance, SBOM, release attestations for all published packages |
| Q3 | De Facto | Medium | MCP/A2A/CloudEvents specified and tested; no external adoption proof running against real tooling | spec-complete | Publish examples running against real MCP/CloudEvents tooling, not just schemas |
| Q4 | Best Practice | Medium | Strong schemas/test vectors; no live reference verifier service for signed evidence and audit chains | spec-complete | Build reference verifier service for signed evidence, conformance, audit chains |
| Q5 | Security | High | STRIDE, zero-trust, JWS/Ed25519, revocation defined; PKI key discovery and federated trust immature | spec-complete | Define key discovery, revocation propagation, trust-anchor registry |
| Q6 | Ops | Medium | Governance of operations exists; no public runbooks for validator failure, compromised key, revoked agent | open | Add runbooks for validator failure, compromised key, revoked agent, broken evidence chain |
| Q7 | DevEx | High | SDK exists locally; PyPI/npm publish and first-user install path still open | open | Finish PyPI/npm publish and 5-minute governed-agent example (PASS-5 Batch 4) |
| Q8 | Interop | Medium | Good protocol coverage; no "works with your stack" proof for LangChain, AutoGen, OIDC, GitHub Actions | open | Add GitHub Actions, Prometheus/Grafana, OIDC, LangChain/AutoGen examples |
| Q9 | Process | Medium | RFC and conformance exist; no steering/WG structure established; no named community roles | open | Define community governance roles (Maintainer, Contributor, RFC sponsor) before enterprise adoption claims — these are stewardship roles for the spec community, not product runtime roles; GC has no runtime surface. Required for PASS-5. |
| Q10 | Docs | Medium | Improved; nested spec repos confuse newcomers; no ecosystem map | open | Add ecosystem map and "which repo do I need?" guide |
| Q11 | Testing | Medium | ONS/matrix/SDK have tests; cross-spec conformance suite not packaged | open | Create `gc-conformance-suite` with fixtures across dossier, matrix, ONS, APO |
| Q12 | Ahead | High | Best-positioned repo for category-defining work — constitutional governance, federated trust, temporal authority, audit replay | open | Prioritize constitutional governance layer and audit replay as first PASS-6 optional profiles |

### Doc Vault / DVP additions (2026-06-16)

| Q | Area | Priority | Gap | Status |
| --- | --- | --- | --- | --- |
| Q1 | Regulatory | Medium | ISO 15489, ARMA GARP aligned but no jurisdiction-specific retention law mapping (IRS 7-year, SOX, HIPAA) | open |
| Q2 | Standards | Medium | doc-vault standards-map.md covers alignment; no formal conformance schema for doc vault profile | open |
| Q3 | De Facto | Medium | No integration with OneDrive, Google Drive, Dropbox — where actual business docs live | open |
| Q7 | DevEx | High | DVP installer does not exist yet; adoption requires manual setup | open |
| Q12 | Ahead | High | `.governance/` as machine-readable business constitution — no product owns this space yet | open |

*Do not add per-repo task tables here — update the relevant repo's planning docs instead.*

---

## 2026-07-01 — GC-AUDIT Change Playbook Gap Registered

Registered a GC-AUDIT gap for auditing DEV-ACCORD.06 Change Playbook compliance:
agents should declare the current play before work, map it to BUNT/RUN/DRIVE/PASS,
and complete each play with a local DEV-DOCS update or explicit exemption. The
working artifact is `gc-audit/GC-AUDIT-GAP-ANALYSIS.md`; the queued planning item
is `GC-AUDIT-PLAY-01` in `DEV-PLAN.md`.

Follow-up: user approved the direction that agents propose/declare the play,
users authorize ambiguity or escalation, and every play ends with a DEV-DOCS
check.

Follow-up: user approved repo-root append-only `PLAY.jsonl` as the PLAY record
home; `read`, `plan`, `execute`, `verify`, and `close` as the five timing
categories, each with `started_at`, `ended_at`, and `duration_ms`;
environment-level `time_loc`; and `authorized_by` plus `authorization_note` for
authorization tracking.

## 2026-07-01 — DEV-PLAYBOOK Amendment and PLAY.jsonl Schema Locked

DEV-ACCORD.06 amended to declare **DEV-PLAYBOOK** as the umbrella term for the four
Change Playbook execution levels plus the PLAY declaration/lifecycle model, and to
lock the full `PLAY.jsonl` record schema (status, declared_at, time_loc, authorized_by,
authorization_note, scope, touches, five timing categories with started_at/ended_at/
duration_ms, dev_docs_check, commit_ref, preflight). New cluster invariants
DEV-ACCORD-CI-30 through DEV-ACCORD-CI-32 declared.

Two new GC-AUDIT implementations registered: `validate-playbook.ps1` (schema/lifecycle
conformance for PLAY.jsonl) and `validate-format.ps1` (provider-based format/syntax
surface; Phase 1 active provider is parse-only PowerShell syntax, no execution).
Both registered in `GC-AUDIT-REGISTRY.yaml` as `gc-audit.playbook` and
`gc-audit.format`. `validate-format.ps1` and conditional `validate-playbook.ps1`
checks are wired into `validate-recent-work.ps1` Level 1 and into the
`gc-audit.validate` composite steps, keeping diagnostic and composite-validate
surfaces consistent while allowing repos without PLAY.jsonl to skip cleanly.
`gc-audit/PLAY-OBLIGATIONS.md` updated to point to the DEV-ACCORD.06 amendment as
schema authority and to add the `status` and `touches` field close requirements.

## 2026-07-01 - GC-AUDIT Validator Portability Hardening

Follow-up DRIVE: executable GC-AUDIT PowerShell involved in Level 1 now avoids
non-ASCII punctuation so Windows PowerShell and PowerShell 7 parse the same source.
`validate-recent-work.ps1` runs `validate-playbook.ps1` only when the target repo
has `PLAY.jsonl`, preserving zero-trust read-only validation without forcing
uninitialized repos into false failures. The format validator remains named
`validate-format.ps1`, but its documented scope is now provider-based script
format validation with `powershell-script-parse` as the only active Phase 1 provider.

Follow-up RUN: ZT8 evidence-bundle principal checks now key off explicit
`security.evidenceBundles` registry policy instead of a hardcoded Marlin keystore
path. Disabled evidence bundles pass only when `enabled: false` carries a reason;
enabled bundles require a contained relative `principalStore` with principal JSON
records. This closes the advisory keystore warning without weakening fail-closed
behavior for repos that enable evidence signing.

Follow-up RUN: PLAY telemetry is now displayed by `validate-playbook.ps1` and
surfaced through `validate-recent-work.ps1` Level 1 when `PLAY.jsonl` exists.
The displayed buckets are read, plan, execute, verify, close, plus total duration,
so agents can report the five approved timing categories at PLAY close.

Follow-up DRIVE: the five remaining GC-AUDIT integration gaps are closed to
first-enforcement level. `schemas/gc-play-record.schema.json` is the canonical
PLAY record contract; `validate-playbook.ps1 -Json` emits `gc-audit.result.v1`;
`validation_profile` is required and checked against the BUNT/RUN/DRIVE/PASS
profile map in `GC-AUDIT-REGISTRY.yaml`; normalization preview/apply reports have
`schemas/gc-audit-normalize-report.schema.json`; and evidence principals have
`schemas/gc-evidence-principal.schema.json` for the future evidence-bundle
signing path.

Follow-up RUN: PLAY closeout output now requires three visible items after every
PLAY: the five-bucket telemetry table, latest PLAY summary, and next recommended
logical step. `validate-playbook.ps1` emits all three in human output and JSON.

Follow-up PASS: DEV-ACCORD.06 now declares universal PLAY closeout output as a
GC-wide rule for every GC-conformant agent, environment, platform, adapter, and
runtime. Every PLAY closeout must include the telemetry table, latest PLAY summary,
and next recommended step; platform/UI/API differences may change rendering but
not content.

## 2026-07-01 - DEV-ACCORD.11 - Compound PASS Operating Rhythm Hardening (GC-PASS-0018.00)

PASS: batch-language now defaults to a compound PASS proposal instead of a chain
of separate single PASSes. DEV-ACCORD.06 is amended to declare (1) a
compound-PASS trigger-phrase table ("as much as possible", "batch it", "all N",
"parallelize", cross-repo work), (2) a required compound PASS brief (goal /
sub-PASS lanes / repos / files / validation gates / commit plan / blockers) that
the human must confirm before any file edit begins, (3) next-recommended-step
classification (`Compound PASS` / `Single PASS` / `DRIVE` / `RUN` / `BUNT` /
`Blocked`) refining DEV-ACCORD-CI-35, and (4) a release/evidence-review threshold
— required only at compound-PASS close, release-gate/version change, or explicit
request, not after every small RUN or BUNT. Adds DEV-ACCORD-CI-36 through
DEV-ACCORD-CI-38. `gc-audit/PLAY-OBLIGATIONS.md` and `gc-audit/CONTRACTS.md`
updated to summarize the brief format and classification rule, pointing to
DEV-ACCORD.06 as authority.

This PASS was itself preceded by a confirmed compound PASS brief after an agent
incident: an earlier attempt at this same change was made directly to
DEV-ACCORD.06 without declaring a PLAY or presenting a brief, was caught by the
portfolio owner, and was reverted before any commit. DEV-ACCORD-CI-38 (compound
PASS brief precedes execution) exists directly because of that incident.

## 2026-07-01 - validate-registry.ps1 timestamp comparison fix (DRIVE)

Fixed a false-positive bug in `gc-audit/tools/validate-registry.ps1`'s timestamp
comparison: `ConvertFrom-Json` on this PowerShell version auto-converts ISO 8601
registry timestamp strings to `[datetime]` objects with `Kind=Utc`, while the
file-side PASS-header timestamp was parsed with a plain `[datetime]::Parse()`
that converts `Z`-suffixed UTC timestamps to local time — shifting the date
backward for any machine west of UTC. Registry data and PASS-header timestamps
were both already correct; only the validator's comparison logic was wrong. Fix
normalizes both sides to UTC (`AdjustToUniversal`/`AssumeUniversal` styles,
explicit Kind check) before comparing dates. `validate-registry.ps1` now passes
cleanly with 0 errors on the `gc` profile (previously 9 false-positive errors
across DEV-ACCORD.01-.09).

## 2026-07-02 - validate-recent-work.ps1 24h window UTC normalization (DRIVE, same bug class)

Audited every `[datetime]::Parse()` call site in `gc-audit/tools/` for the same
timezone bug class as the registry fix above. Three of four sites were safe
(single-source or uniform-treatment comparisons). `validate-recent-work.ps1`'s
24-hour PLAY window filter compared `$play.declared_at` (from `ConvertFrom-Json`,
which auto-converts `Z`-suffixed timestamps to naive-equivalent local values on
reparse) against `$since` (local `Get-Date`) without UTC normalization — the same
bug class, capable of shifting the effective cutoff by a full UTC offset for
`Z`-suffixed `declared_at` values. Fixed by introducing `$sinceUtc` and
normalizing `$playTime` to UTC before comparison, leaving the existing
`$since`-based file-mtime comparisons (lines 188, 214) untouched since those are
already Local-vs-Local and were never affected.

## 2026-07-02 - passchangelog.md row-number collision correction (fix, GC-PASS-0019.00)

`GC-PASS-0006.00` and `GC-PASS-0013.00` were each assigned twice in
`passchangelog.md` (pre-existing, not introduced by recent work). Per
DEV-ACCORD.02, the row number is not a PASS identity, so no PASS reference is
broken, but the collision is a data-integrity defect in the audit log. Fixed
with an append-only correction entry (`GC-PASS-0019.00`) per CANON.01 R-IM-6 and
PROTECTED.md's append-only rule for `passchangelog.md` — the four original rows
are unchanged; the correction entry documents the collision and adds a
pre-assignment collision-check constraint for future row numbers. Full-file scan
confirms `GC-PASS-0014.00` onward are unique.

## 2026-07-02 - validation_profile DEV-ACCORD-CI-30/32 conflict fixed (DRIVE)

An earlier DRIVE (GC-AUDIT caller-contract closure) added a hard-required
`validation_profile` field to `validate-playbook.ps1` and
`schemas/gc-play-record.schema.json` without adding it to the DEV-ACCORD.06
PLAY.jsonl schema table or giving it the legacy-tolerance carve-out `status`
received — a direct conflict with DEV-ACCORD-CI-30/32 (schema fields are owned
by DEV-ACCORD.06; no other artifact may redefine them undocumented). This broke
real Level 1 runs against any pre-amendment PLAY.jsonl, including the
portfolio-root file, with a hard `[FAIL]` and exit code 1. Fixed: DEV-ACCORD.06
amended to formally declare `validation_profile.profile` and
`validation_profile.checks` in the schema table (retroactive declaration
closing the CI-30/32 gap); `validate-playbook.ps1` changed to treat missing
`validation_profile` as a legacy-tolerated warning, matching `status` — malformed
`validation_profile` (present but wrong shape) remains a hard error.
`PLAY-OBLIGATIONS.md` and `CONTRACTS.md` updated to match. Two new cluster
invariants declared in DEV-ACCORD.06 (CI-39: validation_profile is a declared
schema field; CI-40: future PLAY.jsonl schema additions default to
legacy-tolerated for pre-existing records, preventing this exact gap from
recurring) — see DEV-ACCORD.06 for full invariant text. Verified:
`pwsh -File validate-playbook.ps1` at the portfolio root now exits 0 with 2
warnings instead of exiting 1 with 1 error.

## 2026-07-02 - PASS-ID citation correction: "DEV-ACCORD.11" was never registered (fix, GC-PASS-0020.00)

The 2026-07-01 compound-PASS-default amendment above was drafted and cited under
the working name "DEV-ACCORD.11" in its DEV-ACCORD.06.md heading, in the
passchangelog GC-PASS-0018.00 entry, in this file's 2026-07-01 note, and in
commit `2d4a24d`'s `Pass-ID: DEV-ACCORD.11` trailer — without ever being assigned
a canonical ID, given its own file, or entered in `passes/passes.registry.json`.
`validate-registry.ps1` did not catch it: that validator only cross-checks `.md`
files under `passes/` that declare their own `Canonical ID:` header, and no such
file existed for this name. Corrected in place: a note now sits above the
misattributed heading in DEV-ACCORD.06.md, and `passchangelog.md` GC-PASS-0020.00
records the full history. The governed identity of both the compound-PASS-default
content and the validation_profile content is DEV-ACCORD.06 / GC:2014, not a
separate PASS. The `2d4a24d` commit trailer is left unamended per this
portfolio's git-history policy. New cluster invariant DEV-ACCORD-CI-41 requires
any future PASS-ID citation (trailer, heading, or cross-reference) to resolve to
an actual registry entry.

## 2026-07-02 - DEV-ACCORD-CI-41 turned into an automated pre-commit gate (DRIVE)

New validator `gc-audit/tools/validate-pass-citations.ps1` (registered as
`gc-audit.pass-citations`) checks that PASS-shaped heading citations and
`Pass-ID:` commit trailers resolve to `passes/passes.registry.json`, catching
the exact failure class that let "DEV-ACCORD.11" through undetected. Wired into
`.pre-commit-config.yaml` at two stages: `pre-commit` (scans only the added
lines of the staged diff for markdown files - not whole-file content, so
pre-existing citations like the historical DEV-ACCORD.11 heading are not
retroactively flagged every time the file is touched again) and `commit-msg`
(scans the commit message's trailing trailer block for a `Pass-ID:` value).
`standalone`, `N/A`, and `none` remain valid non-citation trailer values.
GC-PASS-NNNN.NN row-index tokens and `<...>` schema-example placeholders are
explicitly excluded from citation matching. Both git hook types installed via
`pre-commit install --hook-type pre-commit --hook-type commit-msg`.

Two false positives were found and fixed during verification, both the same
bug class fixed elsewhere this session: (1) whole-file scanning would have
retroactively failed on the pre-existing DEV-ACCORD.11 heading on every future
unrelated edit to DEV-ACCORD.06.md - fixed by scanning only the staged diff by
default. (2) commit-msg trailer detection initially matched a line-wrapped
prose sentence in a commit body that happened to start with "Pass-ID:" (quoting
the historical bug for explanation) - fixed by restricting the scan to the
actual trailing trailer block, merging consecutive trailer-shaped paragraphs
(this repo's convention places a blank line before `Co-Authored-By:`, splitting
the true trailer block across two paragraphs). Verified against real commit
history: correctly PASSes on `33c24ef`, `6e5eca5`, `91cb208`, `c48fea3`, and
correctly FAILs on `2d4a24d` (the actual historical bad commit) when re-checked
directly, without altering that commit.

## 2026-07-02 - validate-pass-citations.ps1 widened for the leading-alias heading convention

`cockpit`'s own heading convention (`## CKP.08.04 Closure - Title`, alias
first, no wrapping parens) was not recognized by this validator's heading
regex, which only matched governance-commons' trailing-parenthetical style
(`## Amendment - ... (DEV-ACCORD.11)`). Found and flagged (not fixed) during
cockpit's `CKP.08.06` PLAY; fixed here as part of a follow-on compound PASS.
Added a second regex, `$leadingHeadingRegex`, checked as a fallback when the
trailing-parenthetical pattern doesn't match. Verified against real content:
correctly resolves `cockpit/docs/specifications/CKP.08.04-feature-parity-audit.md`'s
`# CKP.08.04 Feature-Parity Audit` heading (now registered) when scoped to
cockpit's own registry; correctly still flags the same pre-existing
uncorrected headings this validator already found before the widening
(`DEV-ACCORD.06.md`'s historical `(DEV-ACCORD.11)` heading, cockpit's
uncorrected `## CKP.08.04a Implementation Note` heading, and residual
single-level `CKP.03`/`CKP.04`/`CKP.05`/`CKP.06`/`CKP.08` headings in
cockpit's `DEV-PLAN.md` that predate the two-level registration - flagged,
not bulk-fixed, since that file is caution-tagged for bulk edits and not
git-tracked). Re-verified against the full commit-history self-test
(`33c24ef`/`6e5eca5`/`91cb208`/`c48fea3` pass, `2d4a24d` correctly fails) -
no regression from the widening.

## 2026-07-02 - Validation loop stop rule added to DEV-ACCORD.06 (PASS)

After a Cockpit/Marlin/Niji compound PASS, final validation surfaced two separate
conditions: a real repo-topology/policy issue and an agent-loop failure. The real
issue was that validation crossed into repository identity/topology and branch
protection policy instead of remaining inside the authorized product work. The
agent-loop failure was continuing to chase the higher-level validation profile
and attempting GC-AUDIT validator changes instead of stopping, reporting a
blocker, and asking for explicit authorization.

DEV-ACCORD.06 now declares the validation loop stop rule and tooling-change
authorization rule. Agents must stop validation escalation after the same failure
class repeats or when the fix would require validator/tooling/topology/policy
changes outside the authorized PLAY. Product/app PLAYs may run existing
registered validators and ordinary inspection commands, but they must not invent
new validation scripts, edit audit tooling, register validators, or introduce new
validation profiles without a separate human-authorized GC-AUDIT or DEV-ACCORD
PLAY. New invariants CI-42 through CI-44 make honest blocked validation closure
conformant and unauthorized scope expansion non-conformant.

## 2026-07-02 - Git remote identity correction guard added to DEV-ACCORD.06 (DRIVE)

After the validation-loop amendment, a repo-topology correction was still
misapplied: the actual defect was that `C:\dev` had the wrong `origin` URL, while
`C:\dev\marlin-registry` correctly pointed to the Marlin Registry repo. The
correct fix was only `git remote set-url` on the incorrect repo. Moving or
detaching `.git` was not authorized and was the wrong failure model.

DEV-ACCORD.06 now declares the remote-first correction rule. If ambiguity is
caused by an incorrect Git remote URL, the first fix is to update only that
remote after reporting the current path, current remote, intended remote, and
duplicate child-repo remote status. Nested repos are explicitly valid when the
portfolio design permits them. `.git` directory operations now require exact
human authorization naming the operation; broad "topology" or "repo identity"
authorization is not enough. New invariants CI-45 and CI-46 cover the rule.

## 2026-07-21 - DEV-PLAN.md corrected against releases/gc-v1.2.0.yaml (fix, from ECOSYSTEM-BOUNDARY.00 Phase 1)

A cross-repo stranger-proof audit (`c:\dev\docs\ecosystem-roadmap.md`,
Phase 1) found `DEV-PLAN.md` disagreeing with the actual release
artifact: `releases/gc-v1.2.0.yaml` has carried `status: ready` since
2026-06-17, with `pinned_version` populated and `compat_status: ok` for
all four specs, while `DEV-PLAN.md`'s own PASS-5 Batch 4 task list still
listed GC-5-F-04 ("advance status from planned to ready...") as open, and
the Release Train Status table still labeled GC v1.2.0 "Planned."

Corrected both to match the artifact: GC-5-F-04 marked done, the Batch 1
GC-5-F-01 entry's stale parenthetical updated, and the status table row
changed from "Planned" to "Ready (M2) since 2026-06-17." GC-5-F-02 and
GC-5-F-03 (PyPI/npm publish) remain genuinely open — they are blocked on
external OIDC/NPM_TOKEN account setup, which this fix does not touch and
cannot resolve from inside a repo edit.

## 2026-08-05 - GC-AUDIT.01.00 (working name, not yet registered) — diagnostic accuracy fixes in validate-recent-work.ps1 and validate-format.ps1 (fix)

Prompted by a real, observed defect: `marlin audit release --project cockpit`
reported "no pending items in DEV-RELEASE.md files" and "no open PASS gates"
even though cockpit's `DEV-RELEASE.md` intentionally retains real, unfinished
v1.0.0 entry conditions. Confirmed as a validator classification defect, not
a reason to close those gates — the fix corrects diagnostic accuracy, it does
not close or alter any repo's actual release state.

Four real, reproduced bugs, all in `validate-recent-work.ps1` except the
last:

1. **PASS-status parsing (GC-AUDIT.01.01).** Level 4's "open PASS gates"
   check did a whole-file substring match for `status:\s*(open|draft|
   in.progress|pending)` instead of reading a PASS file's own authoritative
   header field. Reproduced live: `CANON.02.md` (real `Status: ACCEPTED`)
   was flagged as open because its body separately discusses registry
   *entry* statuses in passing ("a binding entry (status: draft, accepted,
   sealed, or reserved)"). Fixed with `Get-PassStatus`, a line-anchored
   reader for the two real header conventions in this portfolio
   (`**Status:**` and NP-METADATA `- Status:`).

2. **Release-readiness semantics (GC-AUDIT.01.02).** The DEV-RELEASE.md
   check only grepped for the literal words pending/blocked/not ready/tbd/
   todo. Reproduced live against cockpit: real `- [ ]` entry-condition
   gates and `⬜`/"In progress" status cells contain none of those words,
   so real open gates were invisible. Fixed with `Get-ActiveReleaseVersion`
   (the Release Table row whose status cell contains "in progress" — the
   convention already in real use in cockpit's and marlin's own
   DEV-RELEASE.md files) and `Get-ActiveReleaseGaps` (counts real unchecked
   `- [ ]` items scoped to that version's own section only — a future or
   historical release's unchecked items are not this version's gate).

3. **Repository and archive boundaries (GC-AUDIT.01.03).** This script's
   own `Get-GitRoots` had no exclusion filter, unlike every sibling script
   in this tool family. Reproduced live: `lasso_archive` and
   `lasso-mvp_archive` are real git repos at the portfolio root with no
   archive marker the old filter recognized, so a portfolio-root run mixed
   them into "dirty repos" and "recent commits" as active work. Fixed with
   one `$excludeRegex` (matching the standard convention, extended to also
   match a whole segment ending in `_archive`/`-archive`, bare or nested),
   applied consistently to every `Get-ChildItem -Recurse` call and
   `Get-GitRoots` in this file.

4. **Marker and script signal quality (GC-AUDIT.01.04).** Two separate
   fixes. First, Level 3's open-marker scan matched `\[ \]` (any markdown
   checkbox) case-insensitively, plus ordinary prose uses of "placeholder"/
   "stub"/"TBD" — reproduced live against cockpit at a 720h window: 16
   "hits," all 16 false (9 were DEV-RELEASE.md's legitimate future/active
   checklists, already handled correctly and separately by item 2 above;
   the rest were ordinary English sentences using these words normally, or
   quoted mentions like `"TBD" again` — discussing the term, not marking
   something as "TBD"). Fixed by removing `[ ]` from the pattern, requiring
   case-sensitive matches (genuine markers in this portfolio are
   conventionally shouted), and excluding matches wrapped in quotes on
   both sides. Second, `validate-format.ps1` line 106's
   `$scriptFiles = $scriptFiles | Select-Object -Unique` unwrapped to a
   bare string when exactly one file survived, and `Set-StrictMode
   -Version Latest` then threw `PropertyNotFoundException` on `.Count`,
   silently printing a blank count. Fixed with `@(...)` around the
   pipeline. Root `*.ps1` scripts were re-validated as part of this fix
   (all 20 real scripts in this repo still parse cleanly), not as a
   separate sweep.

**New regression suite (GC-AUDIT.01.05):** `gc-audit/tests/*.Tests.ps1`,
Pester (brownfield black-box, per `TESTING-STRATEGY.md`) — 11 tests across
5 fixture files, each building a real minimal fixture directory (real
`.git` repos for the archive-boundary fixture, real PLAY.jsonl/DEV-RELEASE.md/
PASS.md shapes for the others) rather than mocking the scripts under test.
Covers: the CANON.02-shaped metadata false positive, a future release's
gates correctly not counted alongside a genuine open gate that is still
caught, an archived repo excluded from active-repo scanning, a malformed
PLAY record warning instead of crashing the scan, and the single-file
format-check count. All 11 pass; all four fixes verified live against the
real repos that exposed them (governance-commons, cockpit) in addition to
the fixture suite.

No repo's release state, PASS status, or gate was altered by this work —
only how accurately those real states are reported.

## 2026-08-05 — GC-AUDIT.01.00 Corrective Closure and Registration

Independent review confirmed the original fixes but found four closure gaps.
The active-release reader only supported table rows, so this repo's own
section-scoped `**Status:** In progress` declaration and nested v1.2.0
admission criteria were invisible. Reported active gates were warnings that
still ended with a misleading clean `Result: PASS`. The shared exclusion
policy omitted the real `.pytest-tmp-*` and `.test-tmp-*` scratch conventions.
Finally, the compound PASS was declared closed but left under a working name.

The release reader now supports both table and section-metadata conventions,
keeps nested subsections inside the active version until the next peer release
section, and makes active release or PASS gates fail Level 4. Custom pytest and
test scratch trees are excluded from repository discovery and every recursive
content scan. Brownfield fixtures cover both release shapes, nonzero gate exit
semantics, nested admission criteria, future-release isolation, and malformed
PLAY files inside both scratch conventions.

The compound PASS is registered at closure as `GC:2019`
(`GC-AUDIT.01.00`), with lanes `GC:2020` through `GC:2024`
(`GC-AUDIT.01.01`-.05). This supersedes the earlier working-name note; no
product release gate was closed by the diagnostic work.

## 2026-08-10 - DEV-PLAN.md GC-5-G-02 staleness corrected (fix)

A PASS-5 Batch 3/4 walkthrough (live `gh release list`/`gh release view`/
`gh api` checks against the `governancecommons` org, not just a re-read of
DEV-PLAN.md) found GC-5-G-02 marked open with a stale note ("agent-dossier +
APO tags exist") when GitHub Releases with substantive release notes have
existed for all four v1.2.0-pinned specs since 2026-06-09 through
2026-06-18: agent-dossier v1.1.0, agent-matrix v1.4.0, ons v1.2.0 + v1.3.0,
agent-project-orchestrator v1.1.0. The row was never updated after the
releases were cut. Corrected in `DEV-PLAN.md` PASS-5 Batch 3 to `C` with the
verified publish dates.

The same walkthrough confirmed GC-5-G-03 (governancecommons.org live site)
and GC-5-G-04 (freeze notice) are genuinely still open, not stale:
`governance-commons-www` exists but is private, `has_pages: false`, no
GitHub Pages configured, last pushed 2026-06-09. Verification notes added
to both rows in `DEV-PLAN.md`. GC-5-F-02/GC-5-F-03 (PyPI/npm publish)
remain genuinely blocked — `publish-py.yml`/`publish-js.yml` exist and are
active in `governance-commons-registry` but have zero runs, since they only
trigger on `sdk-v*` tags and PyPI trusted-publisher registration / npm
token setup are still pending human account-level action per the
2026-07-11 pause note (`1c79553`). No product release gate was opened or
closed by this fix — only DEV-PLAN.md's accuracy against already-existing
GitHub state.

## 2026-08-10 - GC-SITE.01.00 Public Site Launch Opened

**PASS ID:** GC-SITE.01.00
**Canonical ID:** GC:3001
**Status:** OPEN
**Track:** Golf - public web presence
**Wave:** PASS-5 Batch 3
**Timestamp:** 2026-08-10T18:56:12Z
**Authority:** AL:1
**Author:** Codex, authorized by jj-ervin

**Goal:** Correct the prior PLAY closeout reference and publish the complete
Governance Commons ecosystem site at `governancecommons.org`.

**Sub-PASS lanes:**

- GC-SITE.01.01 / GC:3002 - replace the prior PLAY record's `pending`
  commit reference with `d035bd9`.
- GC-SITE.01.02 / GC:3003 - publish an ecosystem landing page, per-standard
  pages, validator and schema links, conformance badge instructions, and a
  verified HTTPS custom-domain deployment.

**Done when:** both repositories validate and publish from their current
`main` branches; the organization website repo owns the Pages deployment;
the legacy personal Pages binding is removed; the domain serves the Astro
site over valid HTTPS; and DEV-DOCS record GC-5-G-03 as done.


## 2026-10-05 — Local reconciliation receipt

Authorized continuation: Jesse directed "DO IT" for the recommended Governance Commons reconciliation and governance debt work. Changes remain local and uncommitted. Current SDK remote 0.2.0 supersedes the older local working tree as canonical implementation; the unpublished local TypeScript parity/version draft is preserved separately. Agent Matrix examples are aligned with current schemas; the unsupported additional compliance event mapping remains queued. ONS lint whitespace and bootstrap authority pointers are repaired. GC-AUDIT recognizes public-safe stubs, existing local onboarding authority and registry-selected planning owners, with regression tests. Protected histories and queued ideas are retained. No RFC activation gate, release gate, public publication or trading action is completed by this work.

Reconciliation validation receipt (2026-10-05): SDK 219 Python tests and Node checks pass; Matrix nine CI validations and 232 tests pass; ONS validation and lint pass; 13 new authority regression fixtures plus 19 existing fixtures pass with compatible Pester runtimes. SDK draft files and 24 stale generated files are preserved; final wheel/sdist/npm archives exclude unpublished drafts. Bootstrap: zero errors, eight warnings. Planning: two errors, twelve warnings, both errors at protected Kinjuu DEV-PATH header. Registry: 126 pointers resolve. Governed closure remains OPEN; unchecked release gates remain unchecked. No commit or push.

## 2026-10-06 — Release authority and commit-readiness review

Kinjuu header format repaired under Jesse's explicit narrow exception; historical body unchanged. GC release ownership is `governance-commons/DEV-RELEASE.md`; the retained dev-docs copy is historical. Four historical completion checkboxes are reconciled against published registries, existing notes and ready manifest. Public Python 0.2.0 and npm 0.1.1 remain divergent from coordinated current SDK source. Website HTTPS proof remains open. SDK/Matrix/ONS working-tree changes are reviewed for commit readiness, not automatically committed or published.

## 2026-10-24 — OBDD-CA.01.00 proposed conformance and assurance surface

Founder/maintainer Jesse Ervin supplied OBDD-CA-01 and confirmed the compound
PASS brief for implementation in `C:\dev\governance-commons` and publication to
the Governance Commons GitHub repository. The proposed annex is implemented with
a versioned assurance-record schema, fail-closed adopter template, semantic
validator, negative and positive regression cases, and a dedicated CI gate.
The upstream `GC-DD-01` Outcome-Bound Development Directive landed before this
work was published and is the proposed base directive for the v1.1 candidate
annex.

The draft registry allocations are GC:2025 through GC:2028. Status remains
`draft` / **Proposed** pending formal approval. Validator success establishes
record completeness and consistency only; it does not establish legal
applicability, evidence authenticity, independent assessment, certification, or
release readiness.

## 2026-10-24 — Owner approval of OBDD v1.1

Jesse Ervin, acting as owner and authorized approver, formally approved
GC-DD-01 and OBDD-CA-01 for OBDD v1.1. GC-DD-01 is registered as
GC-DD.01.00 / GC:2029. OBDD-CA.01.00 through OBDD-CA.01.03 / GC:2025 through
GC:2028 are promoted from `draft` to `accepted`, with the annex linked to the
base directive.

This is first-party owner approval of the Governance Commons standard surface.
It is not an independent assessment, legal determination, or external
certification. Those claims remain prohibited without their own evidence and
authorized process.

## 2026-12-08 — Prospective PASS/RUN retirement

The dated DEV-ACCORD.00 amendment supersedes mandatory PASS/RUN and PLAY
bookkeeping for new work. Existing PASS records, authority decisions and
release evidence retain their original meaning. AL:2 and AL:3 decisions still
need the competent human authority and reviewable record, but no new GC-PASS
entry is required solely to make a change legitimate. The earlier authority
table and agent boundary bullets describe the historical process; read them
with this prospective amendment.

---

## 2026-12-08 — Research, standards and institutional governance direction

Under [GC-CHARTER-008](docs/charter.md#gc-charter-008--research-standards-and-institutional-governance-mission), the founding maintainer has confirmed that Governance Commons is an independent research, standards and institutional governance initiative, not a software development organization.

The earlier PRODUCT CONTEXT, two-layer product stack, commercial product tracks, and umbrella software release path are historical descriptions and no longer direct prospective GC work. Independent projects retain their own development plans, product strategies, interoperability contracts, and release authorities. GC neither owns their development obligations nor depends on their release cadence for its research mission.

The existing GC-STR-001A–P strategic work remains the basis for development of the four pillars, Authority–Responsibility–Accountability as peer principles of Responsible Governance, common governance vocabulary and institutional grammar, Ostrom and Simon foundations, polycentric institutional architecture, normative/operational/assurance domains, standards engagement, and public education. Research and candidate proposals must not be confused with normative adoption, implementation or validated conformance.

GC work proceeds through existing planning records and proportionate engineering and research practices; mandatory PASS/RUN and PLAY bookkeeping remain retired. Historical phases, decisions, evidence and independently versioned artifacts remain intact. No replacement roadmap, software initiative, release declaration or normative adoption is created by this amendment.

## 2026-12-13 — CANON founding decision re-indexed; cluster registry ONS version corrected

The maintainer directed that the duplicate `passchangelog.md` row number
`GC-PASS-0006.00` be resolved by giving the later of its two decisions its own
row number. The CANON cluster founding decision (2026-06-20, AL:2, commit
`30af70f`) was assigned after the PASS-6 opening (2026-06-16, commit `0a0e561`),
so it is re-indexed as `GC-PASS-0029.00`. `GC-PASS-0006.00` now refers only to
the PASS-6 opening. The new row copies the original decision text verbatim and
adds a re-index note; the original row keeps its old heading unedited, as
`GC-PASS-0019.00` constraint (1) requires. `registry/clusters.yaml` (CANON
`registry_record`) and the `CANON.00.md` outputs list now point to the new row.
The `GC-PASS-0013.00` collision is unchanged.

The same change corrects `registry/clusters.yaml` `meta.ons_version` from
`1.3.0` to `1.4.0`. The registry cites `ons.yaml § cluster_registration_protocol`,
which was added after the ONS `v1.3.0` tag and is part of ONS 1.4.0 (stable,
`jj-ervin/ons` `574d4476`), the version the GC SDK is aligned to (see the
2026-12-06 GC-SEP-003 record in `DEV-PLAN.md`). ONS `main` now declares 1.5.0
with `status: draft`; that draft is not claimed here. The protocol text is
identical in 1.4.0 and the 1.5.0 draft.
