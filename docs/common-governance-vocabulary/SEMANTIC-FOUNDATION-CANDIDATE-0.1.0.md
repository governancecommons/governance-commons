# CGV semantic foundation — candidate 0.1.0

**Status:** Review candidate, 12 December 2026. This is an implementable semantic proposal, not an adopted controlled vocabulary, institutional grammar, ontology, component contract, or conformance standard. Terms and relation keys below are local review handles, not stable public identifiers. A competent GC decision at an exact revision is required before any entry becomes canonical.

## Basis and intended use

The [11 December decision](APPROVAL-2026-12-11.md) accepted the [eight-term framework draft](CGV-DRAFT-0.1.0.md) and [language map](LANGUAGE-LANDSCAPE.md) for development. The [12 December reconciliation](CGV-FRAMEWORK-RECONCILIATION-2026-12-12.md), commit `9541a7c`, identifies semantic conflicts and reusable records at pinned revisions; it remains an assessment pending maintainer acceptance. The [candidate register](CGV-CANDIDATE-REGISTER.md) supplies wider intake, not approved definitions. [GC-CHARTER-007/008](../charter.md) control the initiative boundary, four pillars, ARA principles, three governance domains, and separation of research, adoption, implementation, and conformance.

This edition supports three immediate tasks: reading a governance claim without conflating unlike concepts; reviewing the authority and evidence needed for a particular decision; and building a field-level crosswalk to independently owned contracts. It does not allocate decision rights. The source document or project's owner retains authority over its terms and interfaces.

Each proposed definition below is GC wording. A source pointer indicates provenance or a relevant conflict, not source endorsement or exact equivalence. Status for every row is **proposed**. The term-level acceptance record must pin the source passage and revision, state the original-domain meaning, resolve overlap, and record the competent decision. The approved charter relationships are already authoritative in their own text; that does not adopt the dictionary wording here.

## Core concepts

| Review key | Proposed GC meaning | Required distinction and rejection example | Primary review source |
| --- | --- | --- | --- |
| `decision-premise` | Information, value, constraint, assumption, or authorization available to an actor and used in choosing an action. | A later rationale is not proof that the actor had the premise at decision time. Keep the authority source separately identifiable. | [Pilot: decision premise](CGV-DRAFT-0.1.0.md#decision-premise) |
| `decision-right` | Competently assigned authority for an identified actor to decide a class of cases within a stated scope. | A role label, credential, or tool permission alone does not establish the right. | [Pilot: decision right](CGV-DRAFT-0.1.0.md#decision-right); [charter authority](../charter.md) |
| `rule-in-use` | Recurring institutional expectation or constraint inferred through a stated observation method in a bounded setting. | A written rule with no behavioral evidence is not a rule-in-use; repeated behavior is not automatically binding. | [Pilot: rule-in-use](CGV-DRAFT-0.1.0.md#rule-in-use) |
| `delegation` | Bounded conveyance of permission to act by an actor competent to grant it, with source, recipient, scope, conditions, and end identifiable. | Assignment of work or possession of a credential does not transfer a decision right; a grant cannot exceed the grantor's authority. | [Pilot: delegation](CGV-DRAFT-0.1.0.md#delegation); [reconciliation](CGV-FRAMEWORK-RECONCILIATION-2026-12-12.md#terminological-conflicts-and-duplication) |
| `approval` | Affirmative case decision by an actor holding the applicable decision right, bound to a proposal or action, revision, scope, and conditions. | A passing check, silence, acknowledgment, or recorded status flag alone is not approval. | [Pilot: approval](CGV-DRAFT-0.1.0.md#approval) |
| `evidence` | Inspectable material that supports or challenges a bounded claim under a stated method and context. | A link or signature alone does not establish truth, acceptance, or conformance. | [Pilot: evidence](CGV-DRAFT-0.1.0.md#evidence) |
| `accountability` | Answerability of an identified person or institution for a decision, action, or effect through an applicable explanation, review, challenge, or remedy route. | Naming a software agent as accountable without a responsible institution or effective review route is insufficient. | [Pilot: accountability](CGV-DRAFT-0.1.0.md#accountability); [charter ARA](../charter.md#gc-charter-008--research-standards-and-institutional-governance-mission) |
| `exception` | Documented handling of a case outside a normally applicable path, with trigger, competent authority, bounded scope, reason, and review or expiry. | Denial and escalation are possible dispositions, not waivers; an exception label cannot override higher authority. | [Pilot: exception](CGV-DRAFT-0.1.0.md#exception) |

## Dependency concepts for the first crosswalk

| Review key | Proposed GC meaning | Boundary to test | Intake source |
| --- | --- | --- | --- |
| `authority` | Legitimate permission to decide or act derived from an identifiable governing source, actor, scope, and applicable conditions. | An asserted or technically enforced permission does not establish legitimacy. `decision-right` is the decision-class form of authority. | [Charter](../charter.md); [candidate register](CGV-CANDIDATE-REGISTER.md#framework-commitments-and-ara) |
| `responsibility` | Duty assigned to an actor to perform or oversee specified work within a governance arrangement. | Duty does not itself confer a right to decide or discharge accountability. | [Charter ARA](../charter.md#gc-charter-008--research-standards-and-institutional-governance-mission); [candidate register](CGV-CANDIDATE-REGISTER.md#framework-commitments-and-ara) |
| `capability` | Ability or declared function to perform an action under specified technical conditions. | Ability, declaration, interface access, and authorization are separate claims. Owning capability contracts retain their own terms. | [Candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process); [reconciliation](CGV-FRAMEWORK-RECONCILIATION-2026-12-12.md#existing-capabilities-that-can-be-reused) |
| `authorization` | Bounded permission for an action or class of actions supplied by an applicable authority source or competent decision. | A case authorization may exercise an existing right; it does not create an unlimited right or prove technical capability. | [Candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process) |
| `permission` | Allowance to perform a defined action under stated boundaries. | The record must identify its source and whether it is institutional, contractual, or technical; a boolean alone is ambiguous. | [Candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process) |
| `principal` | Person or institution on whose behalf an actor acts in a specified arrangement. | Do not infer a principal from an agent identity, recipient, or countersignature alone. | [Candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process) |
| `consent` | An affected principal's agreement where the applicable process calls for it. | Consent is not maintainer approval, receipt acknowledgment, or possession of a protocol token. Its applicable context must be named. | [Candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process) |
| `claim` | Bounded assertion about a subject, state, event, or relationship, with a stated scope and time or revision where relevant. | A record of the assertion is not evidence that it is true. | [Candidate register](CGV-CANDIDATE-REGISTER.md#claims-research-and-assurance) |
| `provenance` | Trace of a source, artifact, or claim's origin and derivation. | Provenance supports inspection; it does not establish truth or adequate evidence. | [Candidate register](CGV-CANDIDATE-REGISTER.md#claims-research-and-assurance); [pilot evidence](CGV-DRAFT-0.1.0.md#evidence) |
| `assurance` | Bounded evaluation of a claim under a stated method, criteria, assessor, evidence, and limits. | A passing schema check or report format is not independent assurance. | [Candidate register](CGV-CANDIDATE-REGISTER.md#claims-research-and-assurance); [reconciliation](CGV-FRAMEWORK-RECONCILIATION-2026-12-12.md#existing-capabilities-that-can-be-reused) |
| `rule` | A purported institutional constraint whose force must be established from an applicable source and adoption decision. | Written presence or analytic classification alone does not establish binding force. A formal grammar must refine this definition after direct source review. | [Candidate register](CGV-CANDIDATE-REGISTER.md#institutional-statements-and-observed-practice); [grammar candidate](INSTITUTIONAL-GRAMMAR-CANDIDATE.md) |
| `norm` | A shared expectation in an institutional setting, with its source and consequences separately examined. | Do not use this term as a synonym for an adopted rule. Rule/norm/strategy classification remains provisional pending direct primary-source review. | [Candidate register](CGV-CANDIDATE-REGISTER.md#institutional-statements-and-observed-practice); [grammar candidate](INSTITUTIONAL-GRAMMAR-CANDIDATE.md) |

## Relationship semantics for review

These relation keys are provisional. A relation instance must identify both endpoints, the relevant context, a source or observation, and its status. A missing link is **unknown**, not false; a recorded link is a claim until checked. Direction cannot be silently reversed.

| Review key and direction | Minimum truth conditions for a supported instance | Invalid inference to reject |
| --- | --- | --- |
| `decision uses premise`: decision → premise | Premise was available to the actor before or during that decision; the decision record or other evidence supports use. | A post hoc explanation proves prior use. |
| `decision exercises right`: decision → decision-right | Right's source was in force, actor and case were within scope, and conditions held at decision time. | A credential or role name supplies the right. |
| `approval authorizes action`: approval → bounded action | Competent affirmative decision binds the action's scope and revision; any conditions and expiry are satisfied. | Successful action or green CI implies approval. |
| `delegation derives from authority`: delegation → authority source | Grantor held the delegable authority; recipient, scope, conditions, and end are identifiable; higher constraints remain effective. | A handoff or countersignature expands the grantor's scope. |
| `evidence supports claim`: evidence → claim | Claim and observation are bounded; method, provenance, and relevant revision/time permit inspection of support and contradictions. | A citation guarantees the claim. |
| `provenance describes evidence`: provenance → evidence | Origin and derivation are traceable for that evidence item. | Valid provenance proves sufficient or truthful evidence. |
| `rule governs action`: applicable rule → action class | Competent adoption, effective version, scope, priority, and conditions are established for the case. | Repeated practice or a draft creates binding authority. |
| `observed practice differs from written rule`: observation → written rule | A specified sample and period support the practice claim; exact written rule and its effective version are identified. | Discrepancy itself waives or amends the rule. |
| `exception disposes case`: competent exception decision → case | The applicable path, exception power, trigger, scope, disposition, and expiry or review are identified. | A denial is a waiver or an unauthorized actor can override a higher rule. |
| `assurance evaluates claim`: assurance result → claim | Criteria, method, evidence set, assessor, independence status, result, and limits are stated. | A conformance-shaped report or local test proves institutional validity. |

## Review assertions and negative cases

The following are acceptance tests for this proposal's meanings, not tests of a deployed component:

1. **Capability without authority:** An account can deploy. Without a competent publication decision and scoped permission, `capability` may be supported; `decision-right`, `approval`, and `approval authorizes action` remain unestablished.
2. **Recorded approval without legitimacy:** A record says `approved` and identifies a person. If the applicable right, exact proposal revision, or decision time is absent, the approval claim remains unverified.
3. **Scoped valid delegation:** A competent actor grants drafting within one repository until a deadline. The recipient may prepare a draft within that scope; publication and post-expiry action do not follow from the grant.
4. **Evidence without assurance:** A test log at a pinned commit supports that the named tests passed there. It does not establish acceptance, broader conformance, or independent assurance.
5. **Practice without enactment:** Three observed escalations may support a bounded practice claim under an adequate sampling method. They do not adopt a rule or establish that every future case must be escalated.
6. **Accountability survives delegation:** A delegated action may be recorded as performed by an agent while the relevant person or institution remains answerable under the applicable arrangement. Identify the review or remedy route before asserting effective accountability.
7. **Exception authority fails:** A reviewer denies a waiver request. That denial does not authorize departure; a waiver by an actor without applicable exception power is invalid even if recorded.

For every case, record **supported**, **contradicted**, or **unknown** for each relevant claim, with the target revision and evidence. Structural validity is a separate result. Neither `unknown` nor `contradicted` can be converted to `supported` because a field exists.

## Acceptance and implementation boundary

Before adoption, the maintainer should review each definition and relation against the exact owning source, decide `accept`, `revise`, `split`, `reference`, `defer`, or `exclude`, and record the decision at a fixed revision. The eight pilots and twelve dependency terms are the initial review set; this edition does not dispose of the remaining candidate register. Any accepted controlled edition needs an identifier/version policy and a change process. A relation may be accepted independently of a machine format.

The [institutional grammar candidate](INSTITUTIONAL-GRAMMAR-CANDIDATE.md) is a separate next step. The first contract crosswalk should use this vocabulary to mark what Dossier, Matrix, ATP, SDK Governance Records, and GC ConformanceReport can state, and what remains institutionally unverified. Changes to those contracts require their owners' decisions and compatibility review. No JSON schema, RDF/OWL model, validator, or public edition is implied by this document.
