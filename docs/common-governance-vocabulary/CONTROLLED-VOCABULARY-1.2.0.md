# Common Governance Vocabulary — controlled edition 1.2.0

**Status:** Edition 1.2.0, prepared 12 December 2026. Its adoption state is recorded only in the [1.2.0 adoption record](CONTROLLED-VOCABULARY-1.2.0-ADOPTION.md), so this text does not change when a decision is made. While that record shows adoption pending, the latest adopted edition governs. The [identifier and change policy](CONTROLLED-VOCABULARY-POLICY.md) governs this edition.

**Change from 1.1.0:** MINOR. Adds twelve separately reviewed concepts, `CGV-T-0013` to `CGV-T-0024`, covering the revision group: authority, competence, authorization, delegation, capability, consent, exception and its disposition, and assurance. `CGV-T-0001` to `CGV-T-0012` are carried forward unchanged. The adoption record reviews each existing entry that uses a newly controlled word and finds that none of their readings narrows or changes. *Rule* and *norm* remain deferred. No other entry or relationship in the [semantic foundation candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md) is adopted.

**Reading these entries:** Each definition is GC wording. A source note identifies research context or the candidate it came from; it does not claim that the source uses the term identically. Words in a definition that are not yet controlled terms, such as *action*, *case*, *governing source*, *revocation*, and *expiry*, keep their ordinary meaning in GC framework work until a later edition controls them. The adoption record lists those dependencies for review under the policy. Defining a term creates no decision right, obligation, component field, or compliance test.

| ID | Term |
| --- | --- |
| CGV-T-0001 | Accountability |
| CGV-T-0002 | Decision |
| CGV-T-0003 | Actor |
| CGV-T-0004 | Decision premise |
| CGV-T-0005 | Decision right |
| CGV-T-0006 | Approval |
| CGV-T-0007 | Evidence |
| CGV-T-0008 | Responsibility |
| CGV-T-0009 | Permission |
| CGV-T-0010 | Principal |
| CGV-T-0011 | Claim |
| CGV-T-0012 | Provenance |
| CGV-T-0013 | Authority |
| CGV-T-0014 | Competence |
| CGV-T-0015 | Authorization |
| CGV-T-0016 | Delegation |
| CGV-T-0017 | Capability |
| CGV-T-0018 | Consent |
| CGV-T-0019 | Exception |
| CGV-T-0020 | Exception disposition |
| CGV-T-0021 | Waiver |
| CGV-T-0022 | Assurance |
| CGV-T-0023 | Assurance activity |
| CGV-T-0024 | Assurance finding |

## CGV-T-0001 — Accountability

**Canonical definition:** A relationship in which an identified person or institution (the actor) is obliged to explain and justify a decision, action, or effect to an identifiable forum that can question the actor and judge the account, with possible consequences for the actor under the applicable governance arrangement.

**Necessary elements for a concrete claim:** Identify (1) the answerable person or institution, (2) the forum, (3) the conduct or effect at issue, (4) the source and scope of the duty to account, (5) the forum's ability to question and judge, and (6) the possible consequence and its basis. A consequence need not already have occurred or be imposed directly by the forum. It can be formal or informal. Correction or remedy can be a consequence where the arrangement provides it. The definition alone does not assign any of these roles or powers.

**Distinctions:** Responsibility names a duty to perform or oversee work; authority identifies power to decide or act. Accountability concerns answerability to a forum for conduct or effects. A software agent or other system cannot itself be the actor in this relationship. Its conduct can be the conduct at issue, for which an identified person or institution answers. Delegating action does not by itself end an applicable accountability relationship. A log entry, a named agent, or a route for feedback alone does not establish the whole relationship.

**Positive example:** An identified institutional owner must explain a publication decision to a designated review body, which can examine the decision, question the owner, issue a finding, and require a correction under an applicable policy. The claim is supported only when that policy and the body's powers are established for the case.

**Negative example:** A software agent is labeled "accountable" because it produced a log. No answerable person or institution, forum, duty to explain, judgment power, or possible consequence is identified.

**Intellectual source and GC interpretation:** Mark Bovens, ["Analysing and Assessing Accountability: A Conceptual Framework"](https://doi.org/10.1111/j.1468-0386.2007.00378.x), *European Law Journal* 13(4), July 2007, pp. 447–468. The full article was reviewed for this edition. Bovens defines accountability as a relationship between an actor and a forum in which the actor is obliged to explain and justify conduct, the forum can pose questions and pass judgement, and the actor may face consequences (p. 450). He identifies the actor as an individual or an organisation (p. 450). He treats the *possibility* of sanctions, not their imposition, as constitutive (p. 451), and prefers "consequences" to "sanctions" because consequences may be formal or informal and need not be brought by the forum itself (p. 452). His seven-element test is Box 1 (p. 452). The canonical wording and necessary-element test above are GC's adaptation for bounded governance claims. This edition does not adopt Bovens' typology of accountability forms or his evaluative perspectives.

**Authority and effect:** [GC-CHARTER-008](../charter.md) already names Accountability as a peer ARA principle. This edition controls the meaning of *accountability* when CGV is invoked in GC framework work. It creates no new forum, sanction, decision right, component field, compliance test, or obligation for an independently governed project.

## CGV-T-0002 — Decision

**Canonical definition:** A choice by an identified actor among available courses of action, including the choice not to act, made in a specified context at an identifiable time.

**Distinctions:** A decision is the choice itself. Its decision premises are what informed it; a decision record is evidence that it was made; an approval is one kind of decision, made under a decision right. Whether a decision was within a decision right, justified, or effective is a separate claim. A choice by a software actor is a decision for analysis, but it does not by that fact carry institutional authority.

**Positive example:** On a stated date, a maintainer chooses to defer publication of a draft until its reuse rights are confirmed.

**Negative example:** "The draft was not published." This states an outcome without identifying who chose, among which options, or when. It may reflect a decision, an oversight, or a failure.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process) entry, sources E and O. Herbert A. Simon's *Administrative Behavior* treats organizational decisions as choices among alternatives shaped by premises; it is research context for the link to `CGV-T-0004`, not a quoted definition.

## CGV-T-0003 — Actor

**Canonical definition:** A person, institution, or system whose conduct is under analysis in a specified governance context, identified with its kind.

**Distinctions:** Actor is the broadest party term. Being an actor does not make a party a principal, give it a decision right, or make it the answerable party in an accountability relationship. `CGV-T-0001` limits that answerable party to a person or institution; this entry does not widen it. A role is a function an actor may occupy; a role label does not identify the actor.

**Positive example:** An analysis names the maintainer (person), the GC initiative (institution), and a deployment service (system) as the actors in a publication case, each identified by kind.

**Negative example:** "The system decided." The actor's kind is given, but not which system or in what context. A software selection does not by itself carry institutional authority, and the sentence does not identify who held any applicable decision right.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process) entry, sources O and P. The [institutional grammar candidate](INSTITUTIONAL-GRAMMAR-CANDIDATE.md) uses actor as the party a statement addresses. The canonical wording is GC's.

## CGV-T-0004 — Decision premise

**Canonical definition:** Information, value, constraint, assumption, instruction, or purported authorization that was available to an actor at the time of a decision and used in making it, including a decision not to act.

**Distinctions:** A premise informs a decision; it does not justify it. A later rationale does not show that a premise was available or used at the time. A mistaken or invalid premise, including an authority claim that later proves invalid, can still have been a premise. Record an authorization premise's source separately and test its validity as its own claim.

**Positive example:** A reviewer defers publication because the source's reuse rights are unconfirmed. The unconfirmed rights status is a decision premise.

**Negative example:** After a release is challenged, its owner cites a policy that was adopted the following week. That policy was not a premise of the release decision.

**Source and GC interpretation:** The [framework draft](CGV-DRAFT-0.1.0.md#decision-premise) and [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#pilot-concepts). Simon's account of decision premises motivates the concept; the time-of-decision test and separate recording of authority are GC's.

## CGV-T-0005 — Decision right

**Canonical definition:** Authority, assigned under an identifiable governing source, for an identified actor to decide a class of cases within a stated scope and conditions.

**Distinctions:** A decision right is standing authority over a class of cases; an approval or other decision exercises it in one case. Capability is ability; responsibility is duty; neither confers a decision right. A role label, credential, or technical permission does not establish one.

**Positive example:** The charter's authority table assigns the GC project maintainer AL:2 decisions; a recorded decision on a controlled term cites that row.

**Negative example:** An account can merge pull requests, so its holder is said to have the right to approve any policy change.

**Source and GC interpretation:** The [framework draft](CGV-DRAFT-0.1.0.md#decision-right), [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#pilot-concepts), and the [charter authority table](../charter.md). The 0.2.0 wording "an actor competent to decide" is replaced by "assigned under an identifiable governing source" so the definition does not depend on the uncontrolled term *competence*.

## CGV-T-0006 — Approval

**Canonical definition:** An affirmative decision by an actor holding the applicable decision right, bound to an identified proposal or action, to its revision where one exists, and to a stated scope and conditions.

**Distinctions:** A record saying "approved" is a claim about approval until the right, subject, revision, and conditions are checked. Silence, acknowledgment, and a passing automated check are not approval unless an applicable rule gives them that effect. Consent is a different concept with a different party and basis. Approval of a document need not authorize any action.

**Positive example:** The maintainer accepts revision `abc1234` of a draft for publication under a stated condition, and the record cites the decision right exercised.

**Negative example:** CI passed on the branch, so the change is recorded as approved.

**Source and GC interpretation:** The [framework draft](CGV-DRAFT-0.1.0.md#approval) and [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#pilot-concepts), including the "revision where one exists" refinement.

## CGV-T-0007 — Evidence

**Canonical definition:** Inspectable material that supports or challenges a bounded claim under a stated method and context.

**Distinctions:** A claim is what is asserted; evidence bears on it; provenance traces the evidence's origin; assurance is evaluated confidence. A link, signature, or citation alone does not establish truth, adoption, or conformance. Evidence that challenges a claim must remain visible alongside evidence that supports it.

**Positive example:** A build log tied to an exact commit and test command supports the claim that those tests passed at that revision.

**Negative example:** "Fully compliant," with a link to a repository home page and no revision, criteria, method, or result.

**Source and GC interpretation:** The [framework draft](CGV-DRAFT-0.1.0.md#evidence), [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#pilot-concepts), and GC's [ecosystem evidence discipline](../ecosystem/README.md).

## CGV-T-0008 — Responsibility

**Canonical definition:** A duty assigned to an actor to perform or oversee specified work within a governance arrangement.

**Distinctions:** This is role responsibility. It does not confer a decision right, and it is not accountability, which concerns answerability to a forum. It does not by itself identify causal or moral blame for an outcome.

**Positive example:** A release procedure assigns a named reviewer the duty to check reuse rights before each public release.

**Negative example:** An agent ran the deployment, so it is said to be responsible and no person needs to answer for the result.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#framework-commitments-and-ara), sources C and P, and [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts). [GC-CHARTER-008](../charter.md) names Responsibility as a peer ARA principle; this entry defines the term, not the principle.

## CGV-T-0009 — Permission

**Canonical definition:** An allowance for an actor to perform a bounded action under stated conditions, arising from an effective authorization or from an applicable standing rule. A permission claim identifies its source and whether the allowance is institutional, contractual, or technical.

**Distinctions:** Permission is the resulting state; authorization is the act that grants it. A purported authorization that is invalid, revoked, or expired creates no permission. Whether an authorization is effective for the case is assessed as a separate claim. A technical allow flag is a technical permission and is not by that fact an institutional one. Permission to act is not a decision right, and it does not imply capability.

**Positive example:** A recorded maintainer decision allows an assistant to edit files in one repository until a stated date. The record names the source and classes the allowance as institutional.

**Negative example:** An access token accepts write requests, so the holder is said to have institutional permission to publish.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process), source P, and [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts). *Authorization* remains an uncontrolled word here until its revision is adopted.

## CGV-T-0010 — Principal

**Canonical definition:** A person or institution, possibly one of several, on whose behalf an actor acts in a specified arrangement.

**Distinctions:** A principal is identified by the arrangement, not by the acting party. An agent identity, a recipient, or a countersignature does not by itself identify the principal, and an actor need not have a single principal. A person affected by an action is not thereby its principal.

**Positive example:** A delegation record names the GC initiative as the institution on whose behalf an assistant prepares a draft.

**Negative example:** A protocol message is countersigned by a second agent, so that agent is recorded as the principal.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process), sources O and S, and [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts).

## CGV-T-0011 — Claim

**Canonical definition:** A bounded assertion about a subject, state, event, or relationship, with its scope and, where relevant, its time or revision.

**Distinctions:** Recording an assertion does not make it true. A claim's status is assessed separately as supported, contradicted, or unknown on the evidence. A claim is distinct from the evidence for it and from any approval of it.

**Positive example:** "The named tests passed at commit `abc1234` on 12 December 2026."

**Negative example:** "The system is safe," with no subject boundary, criteria, time, or revision.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#claims-research-and-assurance), sources E and T, and [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts).

## CGV-T-0012 — Provenance

**Canonical definition:** A trace of the origin and derivation of a source, artifact, or claim, including the agents and activities involved where known.

**Distinctions:** Provenance supports inspection. It does not establish that the traced item is true, sufficient as evidence, or assured.

**Positive example:** A dataset record identifies the source export, the script and commit that transformed it, and who ran it and when.

**Negative example:** A report carries a valid provenance chain, so its conclusion is treated as verified.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#claims-research-and-assurance), sources E and O, and [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts). [W3C PROV-O](https://www.w3.org/TR/prov-o/) informs the reference to agents and activities; it is research context, not an adopted CGV format.

## CGV-T-0013 — Authority

**Canonical definition:** A power conferred on an identified actor by an identifiable governing source to make decisions or perform acts that have effect under that source, including creating, changing, or ending permissions or obligations, within a stated scope and conditions.

**Distinctions:** The power is the one the source confers. What an actor can in fact do is capability (`CGV-T-0017`). Authority differs from permission (`CGV-T-0009`): a permission allows an actor's own bounded action, while authority gives an actor's decisions or acts effect under the source, including effect on what others may or must do. A decision right (`CGV-T-0005`) is authority to decide a class of cases. Responsibility (`CGV-T-0008`) is a duty and accountability (`CGV-T-0001`) is answerability; neither confers authority, and holding authority removes neither. A role label, title, credential, or technical access does not establish authority. A claim that an actor holds authority identifies the actor, source, scope, conditions, and time, and is assessed as its own claim. Whether the authority reaches a particular act in a particular case is competence (`CGV-T-0014`).

**Positive example:** The charter's authority table confers on the GC project maintainer the power to make AL:2 decisions. An adoption record for a controlled edition cites that row as the source of the maintainer's authority.

**Negative example:** A repository administrator can change branch protection, so the administrator is said to have authority to amend GC charter entries. Technical access is shown, but no governing source confers that power; the charter reserves charter changes to its AL:3 procedure.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process), sources C and P, and [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts). The candidate's "legitimate standing" is replaced by "a power conferred … by an identifiable governing source," so legitimacy is located in the source rather than in an uncontrolled evaluative word, and *standing* is not used in two senses (see `CGV-T-0018`). The review's point that the power to delegate or adopt is a power rather than a permission draws on W. N. Hohfeld, "Some Fundamental Legal Conceptions as Applied in Judicial Reasoning," *Yale Law Journal* 23(1), 1913, pp. 16–59. That work is research context, cited from established scholarship and not re-reviewed for this edition; GC does not adopt Hohfeld's scheme of jural relations. [GC-CHARTER-008](../charter.md) names Authority as a peer ARA principle; this entry defines the term, not the principle, and allocates no authority. Actual GC authority is allocated by the charter.

## CGV-T-0014 — Competence

**Canonical definition:** An actor's authority, under the applicable governing source, to perform a specified governance act, such as deciding, granting, delegating, approving, adopting, or disposing of an exception, in a specified case at the time of the act. An actor that holds it is *competent* for that act.

**Distinctions:** In CGV, *competence* and *competent* are institutional terms. Skill, proficiency, expertise, or qualification is not competence in this sense; use those words, or capability (`CGV-T-0017`), for ability. Authority (`CGV-T-0013`) is the power a source confers; competence asks whether that power reaches this act, in this case, now, with its scope, conditions, onward limits, and time all holding. An actor can hold authority yet not be competent for an act outside its scope, or after the authority has expired or been revoked. An actor holding the applicable decision right (`CGV-T-0005`) is competent to decide cases within it while its conditions hold. Competence is assessed as its own claim: a record that an act was done does not show that the actor was competent to do it.

**Positive example:** The maintainer, holding AL:2 authority under the charter, adopts a controlled vocabulary edition at an exact hash. The maintainer is competent for that act.

**Negative example:** A reviewer with deep subject expertise records that a candidate term is adopted. Expertise is shown, but no source confers on the reviewer authority to adopt controlled terms, so the reviewer is not competent for that act and the term is not adopted.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#additional-intake-after-semantic-foundation-review--12-december-2026) intake row for institutional competence, [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts) `institutional-competence`, and the semantic foundation review's finding that *competent* carried the validity test in several definitions without being defined. The label is shortened to *Competence*, with the adjective controlled alongside it, and "in a specified case at the time of the act" is added so that competence is distinct from authority. This is a GC term, not a legal conclusion about any jurisdiction's doctrine of competence.

## CGV-T-0015 — Authorization

**Canonical definition:** An act or decision by which an actor competent to do so grants an identified actor permission for a bounded action or class of actions, within a stated scope and conditions.

**Distinctions:** Authorization is the act; permission (`CGV-T-0009`) is the resulting state. An authorization that was valid when made yields permission only while it stays effective: not revoked, not expired, and within its conditions at the time of action. A record that purports to authorize, made by an actor not competent to grant that permission, is a purported authorization, not an authorization, and creates no permission. Authorization grants permission, not authority; conveying authority is delegation (`CGV-T-0016`). A decision right is standing authority over a class of cases; an authorization is a grant. An approval (`CGV-T-0006`) of an action authorizes it only where the approving actor is competent to grant permission for that action and the approval identifies it; approval of a document or term is not authorization. Permission can also arise from a standing rule without any authorization. Issuing a credential or configuring access is not by that fact an institutional authorization; record which kind of permission results, as `CGV-T-0009` requires.

**Positive example:** The maintainer records a decision allowing an assistant to edit files in one repository until a stated date. The decision is an authorization; the allowance it produces is the permission in the `CGV-T-0009` example.

**Negative example:** An assistant's session token is issued with write scope, and the issuance is recorded as the maintainer's authorization to publish. A technical grant is shown; no competent actor's grant of institutional permission to publish is identified.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process), sources P and C, [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts), and the semantic foundation review's recommendation that authorization be the act of granting, with permission as the resulting state. This edition adds an identified recipient, uses `CGV-T-0014` for "competent," and states how an authorization's effectiveness bears on the permission defined in edition 1.1.0.

## CGV-T-0016 — Delegation

**Canonical definition:** A bounded conveyance of authority, to decide a class of cases, to act, or both, by an actor competent to delegate it, to an identified recipient, with scope, conditions, any limit on onward delegation, and end or revocation identifiable.

**Distinctions:** Delegation conveys authority (`CGV-T-0013`); authorization (`CGV-T-0015`) grants permission. A recipient of delegated authority can itself make decisions or acts that have effect, including authorizing others, and can delegate onward only where the grant allows; a recipient of permission can only act within it. Assigning work or a duty (`CGV-T-0008`) without conveying authority is not delegation. A credential, account, or tool access does not convey authority. A grant cannot exceed the authority the grantor is competent to delegate, and its continuing effect at the time of use is assessed separately. Delegation does not by itself end or transfer the grantor's accountability (`CGV-T-0001`); an applicable governance arrangement may separately end or reassign an accountability relationship, and that is its own claim. Whether the recipient acts on the grantor's behalf, making the grantor a principal (`CGV-T-0010`), depends on the arrangement and is not implied by delegation alone. Whether a governing source can confer authority on a system actor is for that source to determine; this entry does not presume that it can.

**Positive example:** For one month, the maintainer delegates to a named reviewer the authority to decide whether submitted source excerpts meet the reuse policy, with no onward delegation. Publication decisions are excluded from the grant.

**Negative example:** The maintainer asks an assistant to prepare and test a draft, and the assistant is then said to hold delegated authority to publish it. Work was assigned, and permission to edit may have been granted, but no authority was conveyed and publication lay outside any grant.

**Source and GC interpretation:** The [framework draft](CGV-DRAFT-0.1.0.md#delegation), [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#pilot-concepts), and the semantic foundation review. The framework draft's "transfer of permission" is replaced by "conveyance of authority," so that delegation and authorization are different acts. The [OpenID Foundation AAuth Working Group](https://openid.net/announcing-the-agent-auth-aauth-working-group/) includes delegation and revocation in its scope; that is research context, not a semantic match or an adopted interface.

## CGV-T-0017 — Capability

**Canonical definition:** An actor's actual ability to perform a specified action under specified conditions.

**Distinctions:** Capability is what an actor can do. It is not what the actor may do (permission, `CGV-T-0009`), what it may decide (decision right, `CGV-T-0005`), or whether its acts have effect (authority and competence, `CGV-T-0013` and `CGV-T-0014`). A declaration, manifest, interface description, or advertised function is a claim (`CGV-T-0011`) about capability, not capability itself; it is supported only by evidence (`CGV-T-0007`) of actual ability under the stated conditions. A successful action at another revision, time, or set of conditions is evidence about capability, not capability now. Capability does not imply permission, and permission does not imply capability. Independently owned capability declarations, including the portfolio Capability Contract package, keep their own meanings; treating one of their terms as this concept needs a source-specific crosswalk.

**Positive example:** A test run at an exact commit shows that a deployment service, with its configured credentials, can publish a site build to the staging host. The evidence supports a bounded capability claim for that service, revision, and set of conditions.

**Negative example:** A tool's manifest lists "publish," so the tool is recorded as capable of publishing and therefore permitted to. Only a declaration is shown: neither actual ability nor any permission is established.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process), source P, [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts) `capability` and `capability-claim`, and the semantic foundation review's finding that the register's "ability or declared function" contradicted its own distinction between ability and declaration. The declared sense is removed from the definition and handled as a claim; no separate identifier is assigned to *capability claim*. The candidate's "specified technical conditions" is broadened to "specified conditions" because actors include persons and institutions.

## CGV-T-0018 — Consent

**Canonical definition:** Voluntary, informed agreement, expressed in an identifiable way, by a person or institution with a recognized interest or right in a matter, to a specified action, use, or arrangement concerning it.

**Distinctions:** The consenting party need not be a principal (`CGV-T-0010`) or hold any decision right; people affected by an action, and holders of rights in what it uses, are often neither. Consent is not approval (`CGV-T-0006`): approval exercises a decision right, while consent is the agreement of a party whose interests or rights are engaged. Either can exist without the other. Acknowledgment of a notice, a receipt, a protocol token, or silence does not by itself show consent. Whether consent is required or sufficient, how it must be given, and whether it can be withdrawn depend on the applicable process or law and are separate claims; consent given where no process requires it is still consent. Consent given by a representative is the party's consent only where the representative's authority to give it is established. A system can record or convey consent but cannot itself consent.

**Positive example:** A contributor whose interview is quoted in a research note is shown the excerpt and its intended publication, and agrees in writing to its use in that note.

**Negative example:** The maintainer approves the use of contributor interview excerpts in a publication, and the record lists the contributors as having consented. Approval is shown; each contributor's consent remains unknown.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#actors-authority-and-decision-process), sources O and S, [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts) and its negative case 9, and the semantic foundation review. The register's "an affected principal's agreement where the applicable process requires it" is not adopted, because affected parties are often not principals. The candidate's "under an identified process" is removed from the definition, because it contradicted the candidate's own statement that consent can exist where no process requires it; the process now governs whether consent is required and what effect it has. "Standing in the matter" is replaced by "a recognized interest or right in a matter."

## CGV-T-0019 — Exception

**Canonical definition:** A case for which the normally applicable rule or path does not fit, or from which a departure is sought.

**Distinctions:** An exception is the circumstance. It is not a departure, a permission to depart, or a decision. A departure from the normal path is permitted in one of two ways: by the applicable rule itself, where it provides an alternative or exception pathway and the case meets that pathway's conditions, or by a waiver (`CGV-T-0021`) granted in an exception disposition (`CGV-T-0020`), where the departure needs a discretionary decision. Record which applies. Using a pathway the rule provides needs no waiver; whether the case meets that pathway's conditions is its own claim. Say that an exception exists or was raised, not that one was granted; record a discretionary grant as a waiver, and a rule-provided pathway by citing the rule and its conditions. A request to depart should identify the case, the applicable rule or path, the trigger, the departure sought, and the reason; *exception request* keeps its ordinary meaning and has no separate identifier. The procedure for handling exceptions belongs to the applicable arrangement and is not controlled here. A departure taken with neither a rule-provided pathway nor a waiver is an unpermitted departure, not a handled exception.

**Positive example:** A source's licence terms are unclear, so the normal reuse check can return neither pass nor fail. The reviewer raises the case as an exception for disposition.

**Negative example:** "The team was granted an exception to skip the rights check." The sentence describes a permitted departure, not a circumstance, and identifies no disposition, competent actor, or scope. Under this edition the claim is stated as a waiver with those elements, and it is unsupported until they are shown.

**Source and GC interpretation:** The [framework draft](CGV-DRAFT-0.1.0.md#exception), [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#exception-distinctions) `exception` and `exception-case`, and the semantic foundation review. The candidate's umbrella sense, covering case, request, and disposition together, is not adopted: it allowed "an exception was made" to mean any of the three. *Exception* names only the circumstance, which the candidate called `exception-case`.

## CGV-T-0020 — Exception disposition

**Canonical definition:** A decision on an exception, by an actor competent to dispose of it, that grants a waiver, with or without conditions, refuses the departure sought, or refers the exception to another actor, with its scope and any review or expiry stated.

**Distinctions:** A disposition is a decision (`CGV-T-0002`) that exercises a decision right (`CGV-T-0005`) over exceptions. Its outcomes are distinct. A waiver permits a bounded departure. A denial refuses the departure sought and grants no permission. An escalation refers the exception onward and grants no permission; until a competent actor disposes of the exception, a departure is permitted only where an applicable rule itself provides for it. A recorded disposition by an actor not competent to dispose of the exception is a purported disposition, and any waiver it purports to grant is ineffective even if the record is well formed. No disposition can permit departure from a rule that the deciding actor's authority does not reach, including a rule of a higher authority.

**Positive example:** The owner of the reuse policy, who holds authority under that policy to decide its exceptions, reviews the unclear-licence case. The owner refuses use of the full source and grants a waiver for a two-sentence quotation in one note, to be reviewed in six months.

**Negative example:** A reviewer with no authority over reuse exceptions marks a request "waived," and the departure is treated as permitted. The record exists; the disposition is purported, and the departure is not permitted.

**Source and GC interpretation:** [Candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#exception-distinctions) `exception-disposition`, its relation test "exception disposition resolves request," and its negative cases 7 and 8. *Escalation* and *denial* keep their ordinary meanings as glossed here and have no separate identifiers.

## CGV-T-0021 — Waiver

**Canonical definition:** An exception disposition that permits a bounded departure from an otherwise applicable rule or path, for an identified case or class of cases, within a stated scope and conditions and with any review or expiry stated.

**Distinctions:** A waiver is the form of authorization (`CGV-T-0015`) whose subject is a departure. It creates a permission (`CGV-T-0009`) to depart within its bounds; it does not amend or repeal the rule. A waiver is needed only where no applicable rule already permits the departure: a departure permitted by a pathway the rule itself provides is not a waiver. A conditional waiver is a waiver whose permission holds only while its conditions hold. Whether a waiver is effective at the time of the departure (within scope, unexpired, unrevoked, conditions met) is assessed separately. A denial or escalation is not a waiver. A waiver cannot exceed the competence of the actor who grants it. Repeated waivers do not change the rule; whether a pattern of them shows a rule in use is a separate question for the deferred rule work.

**Positive example:** Under the waiver in the `CGV-T-0020` example, the note quotes two sentences from the source before the review date.

**Negative example:** Eight months later, the same waiver is cited to quote a full chapter of the source in a different note. The departure is outside the waiver's case, scope, and review period, so no permission covers it.

**Source and GC interpretation:** [Candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#exception-distinctions) `waiver` and the [framework draft](CGV-DRAFT-0.1.0.md#exception). The candidate's "under an applicable exception power" is expressed through `CGV-T-0020`, which requires a competent actor. Stating that a waiver is an authorization of a departure is new in this edition.

## CGV-T-0022 — Assurance

**Canonical definition:** Justified confidence that a bounded claim holds, grounded in one or more assurance activities and stated with its basis, assessor, degree of independence, and limits.

**Distinctions:** Assurance is the confidence. The evaluation that grounds it is an assurance activity (`CGV-T-0023`), and the recorded result is an assurance finding (`CGV-T-0024`). In a record, *assurance* alone is read as this confidence; use the longer terms for the activity or the result. Evidence (`CGV-T-0007`) supports or challenges a claim; assurance is confidence evaluated from evidence under a method. A passing check, a report in a familiar format, a certificate label, or provenance (`CGV-T-0012`) alone is not assurance. Independence is stated and supported, not inferred from a title; assurance grounded in self-assessment is stated as such and is not independent assurance. Assurance does not establish adoption, conformance, or certification; each of those is a separate claim with its own criteria and decision. The charter's *assurance domain* names an area of work, which this entry does not redefine.

**Positive example:** A reviewer who had no part in drafting a controlled edition evaluates, at an exact commit, whether each entry meets the change policy's requirements for a MINOR addition, and finds that it does. GC states confidence in that bounded claim, naming the reviewer, the reviewer's independence from the drafters, and the limit that fidelity to sources was not evaluated.

**Negative example:** "CI passed, so the release is assured." A check result is shown; no claim boundary, criteria, assessor, independence, or limits are stated.

**Source and GC interpretation:** The [candidate register](CGV-CANDIDATE-REGISTER.md#claims-research-and-assurance), sources C and E, [candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts), and the semantic foundation review's finding that the register ("a confidence claim") and the candidate ("an evaluation") defined assurance two ways. This edition fixes the meaning as the confidence and gives the activity and the result their own identifiers. The register's "confidence claim" is not adopted as the definition: the confidence is stated in a finding, which is itself a claim.

## CGV-T-0023 — Assurance activity

**Canonical definition:** An evaluation of a bounded claim by an identified assessor against stated criteria and a stated method, using evidence, with the assessor's independence from the claim's subject stated.

**Distinctions:** Producing evidence is not the activity: running a test produces evidence, and evaluating the results against criteria is the activity. The activity is distinct from the finding it yields (`CGV-T-0024`) and from the assurance it may ground (`CGV-T-0022`). An automated check can be part of the method, but running it without stated criteria, method, and assessor is not an assurance activity. Self-assessment is an assurance activity whose independence is stated as none or limited.

**Positive example:** The reviewer's evaluation of the controlled edition in the `CGV-T-0022` example, against the change policy's MINOR requirements, at the stated commit.

**Negative example:** A team runs its own test suite and labels the run an independent audit. Evidence was produced, but no criteria, method, or assessor were stated, and independence is claimed by label alone.

**Source and GC interpretation:** [Candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts) `assurance-activity` and the [candidate register](CGV-CANDIDATE-REGISTER.md#claims-research-and-assurance) rows for self-assessment and independent assurance, which remain candidates.

## CGV-T-0024 — Assurance finding

**Canonical definition:** The recorded result of an assurance activity, stating the claim evaluated, the conclusion, and the criteria, method, evidence, assessor, independence, time or revision, and limits on which the conclusion rests.

**Distinctions:** A finding is itself a claim (`CGV-T-0011`) about the evaluated claim and depends on the activity behind it. A finding can be negative or qualified; a finding that a claim is not supported is still a finding and must remain visible. A finding applies at its stated time or revision and does not carry over to a changed subject. A label such as "assured," "audited," or "passed" without these elements is not a finding.

**Positive example:** The record of the review in the `CGV-T-0022` example states the claim, the conclusion, the criteria and method, the commit, the reviewer and the reviewer's independence, and that source fidelity was excluded.

**Negative example:** A badge in a project's README reads "Audited," with no claim, assessor, date, criteria, or limits.

**Source and GC interpretation:** [Candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md#dependency-concepts) `assurance-finding` and its relation test "assurance finding evaluates claim," which remains a candidate.
