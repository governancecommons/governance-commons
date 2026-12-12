# CGV semantic foundation — candidate 0.2.0

**Status:** Review candidate, 12 December 2026. This revises [candidate 0.1.0](SEMANTIC-FOUNDATION-CANDIDATE-0.1.0.md) under the [D01–D06 review decision](REVIEW-DECISION-2026-12-12.md). Approval of the refinement direction does not adopt these definitions as a controlled vocabulary, create an institutional grammar, or change an independently owned contract. The review keys below are local handles, not stable identifiers.

**Subsequent decision:** [CGV-T-0001 accountability](CONTROLLED-VOCABULARY-0.1.0.md#cgv-t-0001--accountability) was adopted separately as the first canonical term. The candidate wording below remains a historical proposal; the controlled edition governs that term.

## Scope and evidence boundary

The working inventory is the original eight [pilot concepts](CGV-DRAFT-0.1.0.md) plus 58 [wider candidates](CGV-CANDIDATE-REGISTER.md): **66 concepts**. The five additional intake candidates bring the working queue to **71**, subject to individual disposition; they are not all necessarily independent canonical terms. This document develops the first semantic tranche and does not shrink that queue. The approved [11 December baseline](APPROVAL-2026-12-11.md) remains a development baseline only. The [12 December reconciliation](CGV-FRAMEWORK-RECONCILIATION-2026-12-12.md) is accepted as a dated, scoped assessment, with its component-level claims not independently reverified in this review. Its former statement that commit `9a872f0` was unpushed is stale; `origin/main` was `18ecd07` when this revision began.

The meanings below are proposed GC wording. Source pointers identify research or a relevant contract, not endorsement or semantic equivalence. A source-pinned term disposition must still record original-domain meaning, exact passage and revision, GC meaning, positive and negative cases, conflicts, and the competent owner decision. GC's charter governs actual GC authority; Dossier, Matrix, ATP, SDK, ONS, time.loc, and CRA retain their own contracts and decision processes.

## Semantic convention

An **act or record** can purport to approve, delegate, authorize, or dispose of a case. Whether it is **valid and effective** is a separate, time- and scope-dependent claim. A status field, signature, or successful action proves neither institutional competence nor continuing permission. For each case, record the purported act, source, actor, subject, time, scope, conditions, and the evidence for validity separately. Use *supported*, *contradicted*, or *unknown* for bounded claims. Absence from a source is ordinarily unknown; it can contradict a claim of existence only when that source is established as complete and authoritative for the stated scope and period.

## Pilot concepts

| Review key | Proposed GC meaning | Distinction and negative case |
| --- | --- | --- |
| `decision-premise` | Information, value, constraint, assumption, instruction, or purported authorization available to an actor at decision time and used in choosing an action. | A later rationale does not prove earlier use. Record the authorization source separately and test its validity; a mistaken authority premise can still have influenced a decision. |
| `decision-right` | Authority assigned by an applicable source to an actor competent to decide a class of cases within stated scope and conditions. | A role label, credential, or technical permission does not establish this power. |
| `rule-in-use` | Institutional expectation or constraint that participants in a bounded setting actually treat as operative by following, invoking, or enforcing it, whether or not it matches a written rule. | Mere regularity or habit is insufficient. A claim of its existence needs a stated observation method, sample, period, and treatment of contradictory observations. It is not formal adoption. |
| `delegation` | Bounded conveyance of authority to act, to decide a class of cases, or both, by a grantor competent to convey it to a recipient, with scope, conditions, onward-delegation limits, and end or revocation identifiable. | Assignment or a credential alone does not convey authority. A grant cannot exceed the grantor's delegable power or erase the grantor's accountability. A recorded grant may be invalid. |
| `approval` | Affirmative case decision by an actor with the applicable decision right, bound to an identified proposal or action, its revision where one exists, scope, and conditions. | A record saying `approved` is a claim about approval until the right, subject, and effective conditions are checked. Silence, acknowledgment, and a passing check do not establish it. Approval of a document need not authorize an action. |
| `evidence` | Inspectable material that supports or challenges a bounded claim under a stated method and context. | A link or signature alone does not establish truth, adoption, or conformance. Contradictory material must remain visible. |
| `accountability` | Relationship in which an identified person or institution must explain and justify a decision, action, or effect to an identified forum able to question, judge, and apply or require consequences, including correction or remedy where applicable. | Naming an agent without a forum, answerability route, or possible consequence is insufficient. This is proposed GC wording informed by [Bovens](https://doi.org/10.1111/j.1468-0386.2007.00378.x), not adoption of his model as GC policy. |
| `exception` | Umbrella review term for a case outside a normally applicable path or a request to depart from it and its disposition. | Do not call a denial, escalation, or request a waiver. No label overrides a higher authority. Its subtypes below are proposed distinctions, not an adopted process. |

### Exception distinctions

| Review key | Proposed GC meaning |
| --- | --- |
| `exception-case` | Case for which the normally applicable rule or path does not fit, or for which a departure is sought. |
| `exception-request` | Request naming the case, applicable path, trigger, requested departure, and reason. |
| `exception-disposition` | Decision on the request by an actor with applicable exception power, identifying waiver, conditional waiver, denial, or escalation, scope, and review or expiry. A recorded disposition may still be invalid. |
| `waiver` | Disposition that permits a bounded departure under an applicable exception power. |

## Dependency concepts

| Review key | Proposed GC meaning or current disposition | Distinction and negative case |
| --- | --- | --- |
| `authority` | Legitimate standing from an identifiable governing source to decide, act, or create, change, or end others' permissions or obligations within stated scope and conditions. | Power to delegate or adopt a rule is not reducible to technical permission. Identify the actor and source for each claimed power. |
| `institutional-competence` | An actor's legitimate power under the applicable source, scope, and conditions to perform a specified governance act, such as deciding, granting, approving, adopting, or disposing of an exception. | Technical proficiency and a role name do not establish competence. This is a proposed GC term, not a legal conclusion. |
| `responsibility` | Assigned duty to perform or oversee specified work in a governance arrangement. | Role duty does not itself confer a decision right or identify causal or moral blame. |
| `capability` | Actual ability of an actor to perform an action under specified technical conditions. | A declaration, interface, or successful action at another revision is a claim about capability, not capability itself; capability does not imply permission. |
| `capability-claim` | Assertion that an actor has a specified capability under specified conditions. | A claim needs evidence of actual ability before it is supported. Its status as a separate controlled concept remains open. |
| `authorization` | Act or decision by which a competent actor grants permission for a bounded action or class of actions. | A recorded authorization may be invalid; the act and its continuing effect must be assessed separately. Permission may also arise directly from a standing rule. |
| `permission` | Resulting allowance to perform a bounded action under stated conditions, from a valid authorization or an applicable standing rule. | Identify whether the allowance is institutional, contractual, or technical. A technical allow flag is not automatically institutional permission. |
| `principal` | A person or institution, possibly one of several, on whose behalf an actor acts in a specified arrangement. | Do not infer a sole principal from agent identity or countersignature. |
| `consent` | Voluntary, informed agreement by a person or institution with standing in the matter to a specified action, use, or arrangement under an identified process, withdrawable where that process allows. | An affected person need not be a principal. Consent differs from maintainer approval and can exist even where no process requires it. |
| `claim` | Bounded assertion about a subject, state, event, or relationship, with scope and relevant time or revision. | Recording an assertion does not make it true. |
| `provenance` | Trace of the origin and derivation of a source, artifact, or claim, including involved agents and activities where known. | Provenance supports inspection but does not prove truth or sufficiency; [W3C PROV](https://www.w3.org/TR/prov-o/) is research context, not an adopted CGV format. |
| `assurance` | Justified confidence in a bounded claim, grounded in evaluation against a stated method, criteria, and evidence, with assessor, independence, and limits stated. | A passing check or report shape is not independent assurance. `assurance-activity` is the evaluation; `assurance-finding` is its recorded result. These may become attributes or relations rather than separate controlled terms. |
| `adopted-rule` | Rule established by a competent decision under an applicable source, with effective version, scope, priority, and conditions identifiable. | Written presence or repeated practice does not establish adoption. This interim entry replaces 0.1.0's overly narrow `rule` entry. |
| `rule` | **Deferred.** Broader institutional concept pending direct reconciliation of rule, norm, and shared strategy in the full primary grammar source. | Do not define every rule as formally adopted. `rule-in-use` remains a distinct analytical concept. |
| `norm` | **Deferred.** Shared expectation whose boundary with rule and shared strategy needs primary-source review. | Do not use as a synonym for an adopted rule. |

`actor`, `decision`, `action`, `case`, `rule-on-paper` (and the research term *rules-in-form*), `revocation`, `expiry`, and the proposed `accountability-forum` and `authorized-state` remain next-batch questions. `Authorized state` may prove to be an attribute of permission rather than a separate concept. No new term here is accepted merely by appearing in this table.

## Relationship semantics for review

Every asserted relation identifies its endpoints, context, source or observation, status, and relevant time. Direction cannot be reversed by implication. A source declared complete for a defined scope and period may support a negative finding about a missing record; otherwise absence is unknown.

| Review key and direction | Minimum conditions for a supported instance | Invalid inference |
| --- | --- | --- |
| `decision uses premise`: decision → premise | Premise was available at decision time and evidence supports actual use. | A later rationale proves prior use. |
| `decision exercises right`: decision → decision-right | Actor had the right for this case and its conditions held at decision time. | A role or credential supplies the right. |
| `approval authorizes action`: approval → action | Approval concerns that action, the actor had the right at approval time, and the action matches the approved subject, revision if applicable, scope, and conditions at action time. | Approval of a term or revision N authorizes deployment of revision N+1. |
| `delegation derives from authority`: delegation → grantor authority | Grantor's authority includes power to delegate the stated scope; the grant was effective and unrevoked at use time. | Countersignature or a working credential expands the grant. |
| `evidence supports claim`: evidence → claim | Bounded material and method support the claim at the stated revision or time; contrary material is considered. | A citation guarantees truth. |
| `evidence challenges claim`: evidence → claim | Bounded material and method give a reason to doubt or narrow the claim. | Contradictory evidence can be discarded because another item supports the claim. |
| `provenance describes evidence`: provenance → evidence | Origin and derivation of the evidence item are traceable. | Traceability proves the claim. The relation may later widen to other artifacts. |
| `adopted rule governs action`: adopted-rule → action class | Competent adoption, effective version, scope, priority, and case conditions are established. | A draft or repeated practice is binding. |
| `observed practice differs from written rule`: observation → written rule | Sample and period support the practice claim; exact written rule and effective version are identified. | Discrepancy waives or amends the rule. |
| `exception disposition resolves request`: exception-disposition → exception-request | The request, decision maker's exception power, outcome, scope, and review or expiry are established. | Denial equals waiver, or an unauthorized waiver is effective. |
| `assurance finding evaluates claim`: assurance-finding → claim | Criteria, activity, evidence, assessor, independence status, result, and limits are recorded. | A local test proves institutional validity. |

## Negative cases for review

These test proposed meanings, not a deployed component. In each case record supported, contradicted, or unknown for each relevant claim at an exact revision and time.

1. **Capability without authority:** An account can deploy. The publication decision right, approval, and permission remain unknown until their sources are checked.
2. **Recorded approval without legitimacy:** A record says `approved`; the applicable right or subject is missing. The record exists, but valid approval is unknown.
3. **Scoped delegation:** Drafting permission in one repository ends at a deadline. Publication and post-expiry action do not follow.
4. **Evidence without assurance:** A pinned test log supports the named tests passing there, not acceptance or independent assurance.
5. **Practice without enactment:** Repeated escalation may support a bounded rule-in-use claim if participants treated it as operative; it does not adopt a formal rule.
6. **Accountability survives delegation:** An agent performs work; identify the person or institution, forum, answerability, and possible consequence before asserting effective accountability.
7. **Denial is not waiver:** Denial of an exception request permits no departure.
8. **Invalid waiver:** A recorded waiver by an actor lacking exception power is ineffective even if the record is structurally valid.
9. **Consent is not approval:** A maintainer approves data use; the affected person's consent remains unknown until separately established.
10. **Revision drift:** Approval of revision N cannot support action on changed revision N+1 without a decision covering it.
11. **Use after revocation:** A grant is revoked before use; a working credential does not restore its authority.

## Next development and adoption boundary

The next vocabulary tranche prioritizes **decision** and **actor**, then action, case, written rule/rules-in-form, revocation, expiry, exception subtypes, and the proposed forum and state distinctions. Reconcile each against exact sources and test positive and negative uses. The remaining inventory stays queued. Before adoption, decide controlled identifiers, versioning, deprecation, and change control; obtain a competent decision for each accepted term and relation. Decide whether a machine-readable representation has a demonstrated use case before choosing or implementing one. A component crosswalk or governed lifecycle demonstration must separately verify the exact independent contracts and their owners' decisions.
