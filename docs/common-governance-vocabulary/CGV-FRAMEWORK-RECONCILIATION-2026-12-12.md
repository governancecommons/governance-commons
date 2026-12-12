# CGV framework reconciliation — 12 December 2026

**Status:** Evidence-linked assessment and proposed next work. This assessment does not adopt CGV terms, change a specification, create a machine-readable institutional grammar, certify an integration, or authorize publication. It answers the immediate assignment in the maintainer-supplied “Governance Commons — Next Steps” note. The note's P0–P4 ordering and demonstration are recommendations, not previously adopted requirements.

## Scope and inspected revisions

The target is the newly approved Common Governance Vocabulary (CGV) **development baseline**, its local follow-up drafts, and the existing contracts that could express or inspect governance facts. Inspection was read-only outside this GC assessment. No component integration test, installed-artifact qualification, human usability study, or release check was run.

| Source | Revision inspected | Relevant boundary |
| --- | --- | --- |
| GC framework repository | local `9a872f0` (public `origin/main` `62a221d`) | [Charter](../charter.md), [approved CGV draft](CGV-DRAFT-0.1.0.md), [language map](LANGUAGE-LANDSCAPE.md), [58-term candidate register](CGV-CANDIDATE-REGISTER.md), [grammar analysis candidate](INSTITUTIONAL-GRAMMAR-CANDIDATE.md), [review decision](APPROVAL-2026-12-11.md) |
| Agent Dossier | `e2e3bd7f1fb1064e7c92ccb3c8b81ab504371a15` | `schemas/agent-dossier-instance.schema.json`, `agent-dossier.yaml` |
| Agent Matrix | `02f859f7d789fef7c67045751443689b71238c80` | `agent-matrix.yaml`, `schemas/sections/identity-lifecycle.schema.json` |
| Agent Team Protocol (ATP) | `bf05054c01d1619c0f5056fb347665e24053195d` | `schemas/sections/delegation-protocol.schema.json`, `docs/delegation-lifecycle-revocation-evidence.md` |
| Governance Commons SDK | `f3a7e433410f2dda1b963db63af8e2d554cfec83` | `governance_commons/schemas/governance-record.schema.json`, `governance_commons/governance_records.py`, `docs/architecture/workflow-governance-record-mapping.md`, fixtures |
| ONS | `6fd80cd` | `README.md`: independent naming and namespace grammar |
| time.loc | `b90035e` | `README.md`: independent spatiotemporal context; private development and release limits |
| CRA | `ffc30ff` | `README.md`: independent delivery and assurance workflow; checkout had unrelated working changes, which were not touched |

The core public head matched the previously approved CGV baseline when fetched. The local follow-up commit has **not** been pushed. These observations are dated snapshots, not a claim about future heads.

## Governing decisions and scope

[GC-CHARTER-008](../charter.md) makes common governance vocabulary and institutional grammar substantive GC framework work. It also separates research, proposals, normative adoption, implementation, and validated conformance, while leaving independent projects with their own owners and versions. The [11 December approval record](APPROVAL-2026-12-11.md) accepted the eight-term draft and language map as a **development baseline**; it expressly did not make the definitions canonical or accept a formal grammar. The local [candidate register](CGV-CANDIDATE-REGISTER.md) contains 58 more terms for disposition, while the [grammar draft](INSTITUTIONAL-GRAMMAR-CANDIDATE.md) is an analysis method, not a machine schema.

The current [ecosystem overview](../ecosystem/README.md) already requires source, interpretation, proposal, decision, implementation, and evidence to stay distinct. The [prompting grammar](../PROMPTING-GRAMMAR.md), [review grammar](../REVIEW-GRAMMAR.md), and [relationship taxonomy](../ecosystem/relationship-taxonomy.md) are scoped vocabularies. Their terms can be cross-referenced; a common spelling does not transfer ownership or semantic authority to CGV.

The established CGV direction separates **dictionary, controlled vocabulary, taxonomy, ontology where justified, and institutional grammar**. Schemas and validators are possible implementation mechanisms, subject to a named use case and adoption decision. The pasted next-steps note recommends them; it does not establish them as current deliverables.

## Existing capabilities that can be reused

| Capability or asset | Evidence at inspected revision | Bounded reuse for CGV |
| --- | --- | --- |
| Human-readable governance terms | GC draft has eight detailed entries; candidate register has 58 more with provisional distinctions; the language map separates language families | Use as the intake and conflict backlog. The additional 58 rows are not source-pinned definitions or accepted controlled terms. |
| Source and decision trace | [Research register overview](../ecosystem/README.md) describes source identity, applicability, candidate status, maintainer decision, implementation, and validation as separate records; `docs/ecosystem/research-register-template.json` begins with private-draft visibility | Reuse the **traceability pattern** for CGV term decisions. Do not publish the populated private register or treat a structural validator pass as scholarly/semantic acceptance. |
| Agent identity and declared scope | Dossier schema lines 44–64 require `identity.agent_id`, `agent_class`, and `authority_scope`; lines 227–236 define tool permission, scope, and `approval_required`; the canonical YAML describes lifecycle checks | Refer to existing declarations when testing *actor*, *capability*, *authority scope*, and *approval requirement*. A declaration or flag does not itself demonstrate a competent human decision. |
| Operational policy | Matrix `agent_trust_levels` at lines 964–1076 defines permitted capabilities, prohibited actions, human approval conditions, escalation, and revocation; identity lifecycle schema lines 68–76 has revocation propagation fields | Crosswalk CGV permission, prohibition, trust, approval, and revocation vocabulary to Matrix's actual policy fields. A trust tier is not the same thing as institutional legitimacy or a charter decision right. |
| Bounded delegation | ATP grant schema lines 7–32 requires issuer, recipient, task, scope, constraints, issuance, expiry, and countersignature. Its lifecycle evidence document lines 19–40 distinguishes grant, use, revoke, expiry, and task completion | Reuse ATP's grant and lifecycle cases to test CGV *delegation*. ATP owns its semantics; CGV should not duplicate the grant schema or claim person-principal authorization from an agent countersignature. |
| Governance event evidence | SDK Governance Record schema lines 8–56 has record families for decision, approval, action, escalation, revocation, validation, conformance, and provenance; `relations`, contexts, and extensions can carry additional references | Map CGV concepts to existing records where a real case warrants it. Optional context or an extension field is storage, not validation of a new CGV meaning. |
| Structural and bounded semantic validation | SDK `governance_records.py` lines 67–88 checks active authority and a required approval flag for authorized/completed actions; lines 91–133 checks revocation timing; the validator returns a ConformanceReport | Use these checks as **specific** evidence in a test case. They do not establish that the authority source is institutionally competent, that a human understood the decision, or that the whole lifecycle is integrated. |
| Conformance result format | Core `docs/conformance/conformance-report.schema.json` requires target spec/version, profile, per-rule results, summary, and conformance state | Reuse for a future validator only after CGV has an adopted, versioned rule set. A report about an existing schema is not a CGV conformance determination. |
| Identifiers and time context | ONS owns naming grammar; time.loc owns richer time/location provenance. Core `schemas/gc-agent-event.schema.json` line 115 defines `gc_time_loc` as a UTC timestamp string | Reference ONS and time.loc by their exact independently governed contracts. `gc_time_loc` is **not** a time.loc context object; mapping it to richer context needs a separate versioned decision. |
| Delivery assessment | CRA can collect bounded audit evidence at an exact target commit | Apply it to a future implementation or demonstration only where its checks are applicable. A CRA report cannot decide CGV semantics or establish institutional adoption. |

## Terminological conflicts and duplication

| Finding | Evidence | Reconciliation decision proposed |
| --- | --- | --- |
| **Capability, authority, and decision right are different kinds of claim.** | [CGV pilot](CGV-DRAFT-0.1.0.md#decision-right) separates ability from permission. Dossier declares capabilities/scope; Matrix gates trust and actions; ATP delegates a subset of an issuer's effective scope. | Keep capability, permission to act, and right to decide separately. A crosswalk may link them for a specified actor, action, and time; no single field substitutes for all three. |
| **Approval flags do not prove approval or consent.** | Dossier `tool_permission.approval_required` is boolean; Matrix has `requires_human_approval_for`; SDK Governance Record has an `approval.status` and approver reference. SDK `GR-AUTH-001` checks status values, not whether the approver had the applicable institutional right. | Use the [pilot approval definition](CGV-DRAFT-0.1.0.md#approval) to ask who decided, under what authority, for which revision and scope. Keep consent and acknowledgment separate. |
| **Delegation, handoff, and a runtime grant overlap but are not synonyms.** | ATP grant carries issuer/recipient/task/scope/time/signature; SDK Governance Record `handoff.authority_transfer` carries a transfer flag/reference/scope; Dossier identifies an agent and scope. | Preserve ATP grant as the delegation source and treat a handoff record as evidence of a transfer claim. An explicit mapping must prove that the two reference the same bounded authority. |
| **Validation, verification, conformance, and assurance are used at different levels.** | CGV candidate register and prompting grammar distinguish terms; SDK Governance Record `validation.result` permits `valid`, `invalid`, `conformant`, `non-conformant`; ConformanceReport has `conformant` and `conformance_level`. | Define the evaluated object and criteria for each claim. Do not read `validation.result=conformant` as proof of independent assurance or adoption. Existing enum values remain valid at v1. |
| **Workflow mapping uses display names that differ from schema values.** | SDK mapping lines 88–89 names `human-approval` and `authorized-action`; SDK schema line 11 permits `approval` and `action`, and valid fixtures `human-approval.json` / `authorized-action.json` use those schema values. | Document these as workflow labels or fixture names, with an explicit map to `record_type`. Do not add new v1 enum values merely to make prose match. |
| **The `gc_time_loc` name can be misread as a time.loc object.** | Core event schema line 115 defines a timestamp string; independent time.loc README describes richer provenance and uncertainty. | State the existing event field's exact meaning in CGV crosswalks. Any richer binding must have a new contract and compatibility assessment. |
| **Historical lifecycle labels remain in v1 schemas.** | Core agent-event schema includes `pass_written` and related historic event types even though [GC-CHARTER-006](../charter.md) retired PASS/RUN as a *mandatory future method*. | Keep historical event meanings for existing records. Do not erase enum values or turn the retired method into a current CGV obligation. |

These are **semantic and documentation findings**, not a request to change the independent specifications. The [58-term register's proposed overlap resolutions](CGV-CANDIDATE-REGISTER.md#proposed-overlap-resolutions) give additional cases for review.

## Missing semantic relationships

The current [pilot map](CGV-DRAFT-0.1.0.md#small-relationship-map-for-review) is explanatory prose; the candidate register has no stable IDs or typed relations. For a future controlled vocabulary, the following relations need an owner, exact source and target concepts, scope, direction, and counterexample before acceptance:

| Candidate relation | Why it matters | Negative case to preserve |
| --- | --- | --- |
| `decision uses premise` | Connects Simon-informed decision context to an actual choice | A later rationale is not evidence that the premise was available to the decision maker at the time. |
| `decision exercises decision right` | Connects a case decision to a charter or policy authority source | Tool access or a role name does not establish the right. |
| `approval authorizes scoped action` | Separates affirmative decision from subsequent execution | A successful action or passing CI check is not approval. |
| `delegation derives from bounded grant` | Connects grantor, recipient, task, capability, time, and revocation | A handoff or countersignature cannot exceed the grantor's authority. |
| `evidence supports bounded claim` and `provenance describes evidence origin` | Separates observed support from derivation metadata and assurance judgment | A citation or valid signature alone does not make a claim true. |
| `rule-on-paper differs from observed rule-in-use` | Makes documentary and behavioral evidence comparable | Repeated behavior does not enact a valid rule. |
| `exception has competent disposition` | Keeps waiver, denial, and escalation distinct | A denial is not a waiver; no exception can override higher authority by label alone. |
| `assurance evaluates claim under method` | Separates self-assessment, independent review, and conformance | A report format or green local test does not demonstrate assessor independence. |

The relation names above are **illustrative prose**, not stable identifiers or an ontology. A small typed crosswalk with positive and negative examples should precede any RDF/OWL or general graph commitment.

## Grammar and schema dependencies

1. **Dictionary first.** Resolve the high-impact terms in the [pilot](CGV-DRAFT-0.1.0.md) and [candidate register](CGV-CANDIDATE-REGISTER.md) against their owning source, context, example, counterexample, and decision authority. The 11 December approval is a development baseline, not canonical term acceptance.
2. **Institutional statement analysis next.** The [grammar candidate](INSTITUTIONAL-GRAMMAR-CANDIDATE.md) records actor, action/object, deontic force, conditions, authority source, consequence/review, and evidence status. It has constructed examples, but no direct primary-text verification of the full Crawford–Ostrom article and no accepted rule/norm/strategy classification. Test it against actual adopted and observed GC statements, including ambiguous and invalid cases.
3. **Typed relationships only where needed.** Decide whether the near-term use case requires a human-readable crosswalk or machine reasoning. Source-pinned concept and relation definitions, not a JSON shape alone, would be needed for the latter.
4. **Schema mapping before schema change.** Map a candidate institutional statement and one bounded human–AI decision to existing Dossier, Matrix, ATP, Governance Record, and ConformanceReport fields. Mark absent facts explicitly. The SDK Governance Record schema allows contexts and extensions but does not validate CGV semantics; the core ConformanceReport and event schemas have closed top-level properties. A new required field or enum meaning would require owner review and a versioned compatibility path.
5. **Validation after adoption.** A validator must target an adopted vocabulary/grammar edition with explicit rules and negative fixtures. Existing record and report validators test their own contracts only. No current check establishes end-to-end institutional conformance.

## Compatibility implications

- Existing ONS, Dossier, Matrix, ATP, SDK, time.loc, and CRA source contracts retain independent ownership under [GC-CHARTER-007/008](../charter.md). CGV may crosswalk them; it cannot silently re-own their terms or release cadence.
- Keep existing v1 `$id`, enum values, required properties, and recorded historical events stable. An added required CGV field, changed meaning of `authority` or `approval`, or changed report result would affect existing instances and validators. Propose an additive optional mapping or new version only after a consumer scan.
- The SDK Governance Record's open `extensions` and context objects allow experimentation, but untyped additions are not a portable interoperability contract and cannot support a conformance claim without adopted semantics and a validator.
- Distinguish local structural validity, owning-project semantic checks, integration evidence, human acceptance, and independent assurance in every report. None is inferred from the previous one.
- The private unpublished GC-STR-001 source assessments informed candidate discovery. Public wording needs a rights-safe, source-pinned editorial review; this assessment does not publish those materials.

## Implementation priorities and acceptance criteria (proposed)

| Order | Work | Reviewable acceptance evidence | Owner boundary |
| --- | --- | --- | --- |
| 1 | Complete source and conflict disposition for the eight pilots and the highest-impact additional terms: authority, responsibility, capability, authorization, permission, principal, consent, claim, provenance, assurance, rule, and norm | One record per term with source revision/passage, original-domain meaning, proposed GC meaning, example, counterexample, overlap decision, owner, and status; no unresolved term silently marked canonical | GC framework may propose definitions; owning source terms remain in their source |
| 2 | Type the minimal decision/authority/evidence relations above | Positive and negative examples for each relation, direction and scope stated, and explicit non-equivalence cases; competent CGV adoption decision for any controlled IDs | GC controls its own vocabulary only |
| 3 | Validate the institutional analysis method against real cases | At least one adopted rule, one proposed rule, and one observed practice analyzed with exact source, authority, actor, condition, consequence, and uncertainty; direct review of the cited primary grammar source before claiming ADICO/IG compatibility | GC research/framework decision, not an ATP or SDK schema change |
| 4 | Produce a field-level compatibility matrix for one bounded human–AI decision | Exact Dossier/Matrix/ATP/SDK versions; allow and deny or expiry/revocation cases; every mapped field, absent field, and authority check recorded; existing validators' actual outputs captured separately | Each independent owner decides changes to its contract |
| 5 | Decide whether a machine representation is warranted | Named use case, human reader, query or validation need, identifier/version policy, consumer scan, migration plan, negative fixtures, and owning approval before any new schema or validator is declared | No new subsystem by default |
| 6 | If separately authorized, run one end-to-end demonstration | Human decision tied to exact scope and revision; bounded delegation; observed execution and time; record and report at pinned versions; failed authorization and revocation cases; independent review where claimed; limitations reported | Demonstration is optional under the charter and does not prove general conformance |

The first three items are **framework development**. The latter three are contingent integration or implementation choices, not current obligations imposed on independent projects. The assessment is complete at its review-only scope; each proposed change needs its own competent decision and evidence.

## Validation and limits

This pass inspected exact local source files and repository heads, and fetched the GC remote head. It checked field definitions and the SDK's bounded authorization rules by reading source and fixtures. It did **not** run component validators, execute an integrated workflow, inspect deployed services, test a human approval interface, verify primary scholarly text in full, or perform a rights review. The `C:\dev\cra` working tree had unrelated edits, which were not touched. A source-level match is a candidate mapping, not proof of runtime interoperability or conformance.
