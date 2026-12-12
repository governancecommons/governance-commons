# Common Governance Vocabulary — framework draft 0.1.0

**Status:** Framework development draft for review, 11 December 2026. No term in this draft is adopted as a canonical GC definition by this document. The **principle** of accountability is approved within GC's Authority–Responsibility–Accountability (ARA) framework; its exact vocabulary wording and operational tests still require review. This draft creates no decision right, obligation, exception, standard, ontology, or conformance claim. A public edition, if approved, belongs to the separate publication and website processes.

**Attribution:** Governance Commons framework working draft, AI-assisted. The definitions, examples, and distinctions below are new text informed by the cited sources. No source text is reproduced at length. Source and rights review remains part of publication review.

## Purpose and scope

The Common Governance Vocabulary (CGV) helps a reader distinguish a decision from its authority, the evidence for a claim from approval of that claim, and a written rule from observed practice. This draft develops **eight pilot terms** from an unpublished GC-STR-001 candidate crosswalk. They are not the full CGV. The [language landscape and wider intake](LANGUAGE-LANDSCAPE.md) identify other framework concepts and adjacent vocabularies that require reconciliation.

The intended CGV has five different outputs. A **dictionary** explains meanings and examples; a **controlled vocabulary** assigns stable terms and identifiers after acceptance; a **taxonomy** records specified broader, narrower, or part-of relationships; an **ontology** defines formal entities and relations only where a use case needs them; and an **institutional grammar** analyzes actors, permissions or obligations, conditions, and consequences. This draft is a dictionary and semantic crosswalk. It does not silently deliver the other four outputs.

The [Common Prompting Grammar](https://governancecommons.org/education/prompting-grammar/v/0.1.0/) addresses how people instruct agents. The [review grammar](https://github.com/governancecommons/governance-commons/blob/2ea4f3e/docs/REVIEW-GRAMMAR.md) names review operations and closure states. Neither supplies authority to adopt the governance terms below. Independent standards and projects retain their own definitions and decision processes.

## Candidate dictionary

Each definition is **proposed GC wording**, not a quotation or an assertion that an external source uses the term identically. Examples are illustrative scenarios, not evidence that a named system implements the behavior.

### Decision premise

**Proposed definition:** Information, value, constraint, assumption, or authorization that an actor uses in choosing an action. Record a premise as it was available at the time of decision, with its source and uncertainty where material.

**Distinguish from:** A *decision* is the resulting choice; *evidence* supports a claim about a premise or outcome. A premise can be mistaken, contested, or incomplete. Recording it does not prove that the decision was justified.

**Example:** A reviewer chooses to defer publication because the cited source's reuse rights have not been confirmed. The unresolved rights status is a decision premise.

**Counterexample:** “The draft was deferred” states an outcome without saying what information or constraint informed it.

**Source note:** Simon's work on organizational decisions motivates attention to decision premises and limited information. The proposed recording rule above is a GC editorial application, not a quoted Simon requirement. See [*Administrative Behavior*, 4th edition](https://www.simonandschuster.com/books/Administrative-Behavior-4th-Edition/Herbert-A-Simon/9780684835822) and GC's [organizational decision research](https://github.com/governancecommons/governance-commons/blob/2ea4f3e/docs/ecosystem/organizational-decision-research-2026-12-07.md).

**Acceptance status:** Proposed. Decide whether “authorization” belongs inside premise or should always be linked as a separate authority record. No required GC field is specified.

### Decision right

**Proposed definition:** Authority assigned to an identified actor to make a specified class of decision within a stated scope, under an identifiable source of authority.

**Distinguish from:** *Capability* is ability to perform an action; *responsibility* is a duty; *approval* is an exercise of a decision right in a particular case. A tool permission or role label alone does not establish a legitimate decision right.

**Example:** A charter assigns a maintainer authority to accept a defined category of framework change; a decision record cites that charter provision and the change's scope.

**Counterexample:** An account can merge a pull request, so its holder must be authorized to approve every policy change.

**Source note:** This phrasing reconciles the unpublished candidate crosswalk with the [GC charter's authority levels](https://github.com/governancecommons/governance-commons/blob/2ea4f3e/docs/charter.md) and its approved ARA orientation. It does not grant a right.

**Acceptance status:** Proposed. An owner must decide which GC decisions, if any, will reference this term and which existing authority text controls each one.

### Rule-in-use

**Proposed definition:** A recurring expectation or constraint inferred from observed conduct in a specified institutional setting, distinguished from a written or formally adopted rule.

**Distinguish from:** A *rule-on-paper* is stated in a document. A rule-in-use requires an observation method and enough context to support the inference. Repeated behavior can also reflect convenience, coercion, error, or an undocumented workaround; it is not automatically legitimate or binding.

**Example:** Over a defined observation period, a team consistently escalates ambiguous rights questions to a named reviewer, even though its written guide is silent. The observed practice is a candidate rule-in-use, subject to validation with participants.

**Counterexample:** A guide says all releases receive two reviews, with no observed release records. That is a written rule, not an observed rule-in-use.

**Source note:** Ostrom's institutional analysis distinguishes rules in use from formal descriptions of rules; Crawford and Ostrom's [institutional grammar abstract](https://www.cambridge.org/core/journals/american-political-science-review/article/grammar-of-institutions/7D37CD3BC5ED2D9FD57D2EE292958F47) describes rules, norms, and strategies in recurring situations. The full original article has not been directly verified for this draft; no precise ADICO classification is asserted.

**Acceptance status:** Proposed. Specify observation period, sampling, affected actors, contradiction handling, and review rights before using this as an assessment finding.

### Delegation

**Proposed definition:** A bounded transfer of permission to act from an authorized principal or delegate to another actor, with the source, scope, conditions, and end of that permission identifiable. The recipient cannot acquire broader authority than the grantor can confer.

**Distinguish from:** *Assignment* can transfer work without transferring decision authority. *Approval* authorizes a particular decision or action. *Capability* describes what an actor can do, not what it may do.

**Example:** A maintainer authorizes an assistant to prepare and test a draft within a named repository; publication remains outside the delegated scope.

**Counterexample:** An assistant has a deployment credential, so it may publish any change without a decision by the competent authority.

**Source note:** Unpublished GC candidate and version-pinned delegation assessments inform this wording. The [OpenID Foundation AAuth Working Group](https://openid.net/announcing-the-agent-auth-aauth-working-group/) includes delegation, authorization, supervision, and revocation in its scope; its initial drafts are contributions under consideration, not a proven semantic match or an adopted GC interface.

**Acceptance status:** Existing GC concept; proposed dictionary wording. Reconcile grant, expiry, revocation, and identity semantics with each owning specification before claiming interoperability.

### Approval

**Proposed definition:** An affirmative decision by an actor with the applicable decision right for a specified proposal, action, and context, recorded so its scope and conditions can be checked.

**Distinguish from:** *Consent* may have a different subject and legal or ethical basis. *Acknowledgment* confirms receipt or awareness. A passed automated check is verification evidence, not approval. Silence is not an affirmative decision unless an applicable rule explicitly gives it that effect.

**Example:** The competent maintainer accepts a particular revision for public release and the decision record identifies that revision and any conditions.

**Counterexample:** CI passed, therefore the maintainer approved publication.

**Source note:** The [GC charter](https://github.com/governancecommons/governance-commons/blob/2ea4f3e/docs/charter.md) and [agent authority constraints](https://github.com/governancecommons/governance-commons/blob/2ea4f3e/governance/agent-constraints.yaml) supply GC-specific decision boundaries. OpenID AAuth studies supervision, but that does not make an AAuth protocol event equivalent to a GC institutional approval.

**Acceptance status:** Existing GC concept; proposed dictionary wording. Review the authorized actor, revision binding, denial, expiry, and appeal or reconsideration paths for each use case.

### Evidence

**Proposed definition:** Inspectable material that supports a bounded claim through a stated method and context. A useful evidence reference identifies what was observed, when, where, by whom or what, and the relevant revision or source.

**Distinguish from:** A *claim* says what is asserted. *Provenance* describes origin and derivation. *Verification* evaluates evidence against stated criteria. Evidence can be weak, incomplete, or contradictory; its existence does not approve a claim or establish conformance.

**Example:** A build log tied to an exact commit and test command supports the narrow claim that those tests passed at that revision.

**Counterexample:** “Fully compliant” with a link to the repository home page, but no target revision, criteria, method, or result.

**Source note:** GC's [ecosystem evidence discipline](https://github.com/governancecommons/governance-commons/blob/2ea4f3e/docs/ecosystem/README.md) separates source, evidence, interpretation, and proposal. [W3C PROV-O](https://www.w3.org/TR/prov-o/) supplies a provenance model for entities, activities, agents, and their relations; it does not itself determine whether a claim is true. The proposed evidence definition does not require RDF or PROV-O adoption.

**Acceptance status:** Existing GC concept; proposed dictionary wording. Decide the minimum evidence metadata by claim type before specifying a controlled record.

### Accountability

**Proposed definition:** Answerability of an identified person or institution for a decision, action, or effect, including a way to explain, review, challenge, or remedy it within the relevant governance arrangement.

**Distinguish from:** *Authority* is a decision right; *responsibility* is an assigned duty. Accountability concerns who must answer and what review or remedy is available. Delegating action does not automatically remove the principal's accountability.

**Example:** A named institutional owner must explain a publication decision and provide a route to correct a material error after release.

**Counterexample:** An automated agent is listed as “accountable,” with no responsible person or institution and no route to review the decision.

**Source note:** GC's [charter](https://github.com/governancecommons/governance-commons/blob/2ea4f3e/docs/charter.md) places authority, responsibility, and accountability as peer principles. [UNESCO's Recommendation on the Ethics of Artificial Intelligence](https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence) stresses human responsibility, oversight, and accountability for AI systems. The route to challenge or remedy in this wording is a proposed GC elaboration, not a claim of exact equivalence to UNESCO's language.

**Acceptance status:** Principle approved in the ARA framework; exact definition and operational criteria proposed. Identify the person or institution, review forum, and available remedy before making a concrete accountability claim.

### Exception

**Proposed definition:** A documented treatment of a case outside a normally applicable rule or path, stating the triggering condition, competent authority, bounded scope, reason, and review or expiry condition. A denial or escalation may be the result of exception handling, but is not automatically an exception itself.

**Distinguish from:** A *waiver* permits a departure; an *escalation* sends a decision to another authority; a *denial* refuses permission. These outcomes should remain distinct even if one process handles them. An exception cannot be used to override a higher authority that the decision maker does not possess.

**Example:** A policy permits a named reviewer to extend a response deadline for a specified case and requires the reason and new deadline to be recorded.

**Counterexample:** A mandatory rights check is skipped because the team is busy, with no applicable authority or review.

**Source note:** The unpublished GC candidate crosswalk groups departure, denial, and escalation under an initial exception candidate. This draft narrows that grouping to avoid treating unlike outcomes as synonyms. The [GC authority constraints](https://github.com/governancecommons/governance-commons/blob/2ea4f3e/governance/agent-constraints.yaml) illustrate that some decisions require a specific authority; they do not establish a universal exception mechanism.

**Acceptance status:** Proposed semantic split. Review existing GC and independent-project exception, waiver, denial, and escalation terms before adopting any common process.

## Small relationship map for review

These are explanatory relationships, **not an adopted taxonomy or ontology**:

1. A decision uses premises; evidence may support or challenge those premises and the claimed outcome.
2. A decision right identifies who may decide a class of cases; an approval is one recorded exercise of that right.
3. Delegation can convey bounded permission to act. It does not by itself prove capability, transfer every responsibility, or erase accountability.
4. A written rule states an intended constraint. A rule-in-use is an evidence-based description of practice. A discrepancy between them is a finding to investigate, not automatic permission to change either.
5. An exception process may produce a waiver, denial, or escalation. Each outcome needs its own authority and record.

## Institutional grammar: candidate analysis pattern

For a candidate institutional statement, record **actor**, **action**, **deontic force** (may, must, must not, or an observed expectation), **object**, **conditions**, **authority source**, **consequence or review route**, and **evidence status**. Keep a quotation or exact source reference separate from GC's interpretation. For example:

> When a public draft's reuse rights are unresolved, the authorized publisher must defer release until the rights question is resolved or a competent exception decision is recorded.

The example is an **illustration**, not a GC rule. Before using this pattern as a formal grammar, compare the full original institutional-grammar sources, resolve disputed rule/norm/strategy classifications, define testable semantics, and obtain the relevant GC adoption decision. A machine-readable schema would be a separate, versioned artifact.

## Editorial and adoption decisions still needed

| Decision | Current state | Evidence needed for acceptance |
| --- | --- | --- |
| Exact wording of eight pilot terms | Proposed, except the broader ARA accountability principle | Competent owner review of definition, distinction, example, counterexample, and source note at an exact revision |
| Wider candidate intake | [Language landscape](LANGUAGE-LANDSCAPE.md) lists additional sources and concepts; no complete term count is claimed | One source-pinned record and disposition per candidate; reconcile overlaps with existing vocabularies before selecting controlled terms |
| Controlled IDs and term stability | Not assigned | Decide identifier owner, version policy, deprecated-term handling, and conflict resolution |
| Taxonomy | Explanatory map only | Review each relation's type, direction, scope, and counterexample |
| Ontology | Not proposed for adoption | Named reasoning use case and a formal semantics review before selecting a representation |
| Institutional grammar | Analytical pattern only | Direct source verification, rule/norm/strategy boundary review, GC semantics, and validation cases |
| Publication | Draft only | Editorial, rights, attribution, accessibility, and authority review of the exact version and intended surface |

**Source baseline:** GC repository `2ea4f3e` (local and `origin/main` when inspected on 11 December 2026); the public prompting grammar page was live at that time. External sources above are cited for their own claims and scopes. No cited external body has endorsed this draft.
