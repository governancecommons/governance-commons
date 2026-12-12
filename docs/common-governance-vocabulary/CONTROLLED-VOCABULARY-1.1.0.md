# Common Governance Vocabulary — controlled edition 1.1.0

**Status:** Edition 1.1.0, prepared 12 December 2026. Its adoption state is recorded only in the [1.1.0 adoption record](CONTROLLED-VOCABULARY-1.1.0-ADOPTION.md), so this text does not change when a decision is made. While that record shows adoption pending, the latest adopted edition governs. The [identifier and change policy](CONTROLLED-VOCABULARY-POLICY.md) governs this edition.

**Change from 1.0.0:** MINOR. Adds eleven separately reviewed concepts, `CGV-T-0002` to `CGV-T-0012`. `CGV-T-0001` is carried forward unchanged. No other entry or relationship in the [semantic foundation candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md) is adopted.

**Reading these entries:** Each definition is GC wording. A source note identifies research context or the candidate it came from; it does not claim that the source uses the term identically. Words in a definition that are not yet controlled terms, such as *authority*, *authorization*, *action*, and *case*, keep their ordinary meaning in GC framework work until a later edition controls them. The adoption record lists those dependencies for review under the policy. Defining a term creates no decision right, obligation, component field, or compliance test.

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
