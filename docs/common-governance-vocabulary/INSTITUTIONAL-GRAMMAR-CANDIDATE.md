# Institutional grammar — analysis candidate 0.1.0

**Status:** Framework research draft, 11 December 2026. This is a method for examining institutional statements, not a GC rule language, validator, or adopted standard. No statement below changes a charter decision, delegates authority, or grants an exception.

## Why a separate grammar

The [Common Governance Vocabulary candidate register](CGV-CANDIDATE-REGISTER.md) proposes terms and distinctions. A grammar asks how those concepts combine in a specific statement: **who** is addressed, **what** action is expected or allowed, **when**, **under which authority**, and **what follows**. A dictionary definition of *approval* cannot by itself answer whether a particular actor may approve a particular case.

[Crawford and Ostrom's “A Grammar of Institutions”](https://www.cambridge.org/core/journals/american-political-science-review/article/grammar-of-institutions/7D37CD3BC5ED2D9FD57D2EE292958F47) analyzes institutional statements as rules, norms, and shared strategies. GC's [organizational decision research](../ecosystem/organizational-decision-research-2026-12-07.md) treats that work as an analytical source, with transfer limits. The full 1995 article has not been directly verified for this draft, so this document does not claim an exact ADICO mapping, classify a statement as a rule solely from its syntax, or claim compatibility with Institutional Grammar 2.0.

## Analysis record for a candidate statement

| Field | Question | Record boundary |
| --- | --- | --- |
| Source text | What exact statement was made, by whom, in which version? | Preserve the quotation or source pointer separately from the analyst's paraphrase. |
| Actor | Who is expected, allowed, or forbidden to act? | Identify person, institution, role, or system; do not infer a principal from a role label. |
| Action and object | What behavior applies to which object or case? | Keep the action observable enough to test; avoid an undefined “ensure compliance.” |
| Deontic force | Is the statement framed as *may*, *must*, *must not*, or as an observed expectation? | Record the actual wording first. Do not infer legal force from a keyword alone. |
| Conditions | When and where does the statement apply? | Specify trigger, scope, expiry, and relevant exceptions if the source states them. |
| Authority source | Who had competence to issue or apply it? | An analytical classification is not an authority grant. Cite the operative charter, policy, contract, or decision. |
| Consequence or review | What happens if the statement is followed, breached, contested, or waived? | Separate sanction, denial, escalation, appeal, and remedy where applicable. Record “unstated” when absent. |
| Evidence status | Is this proposed, adopted, observed, implemented, or validated? | Keep these claims separate and tie each to its own evidence and revision. |

This record is a **review aid**, not a mandatory form. It can be used for natural-language policy, a proposed requirement, or observed practice. It does not require every field to be present in every source; missing fields become explicit questions.

## Worked analyses

The following statements are **constructed examples**, not quotations from GC policy.

### Example A — proposed publication decision

> If the reuse rights for a public draft are unresolved, the authorized publisher must defer release until the rights question is resolved or a competent exception decision is recorded.

| Field | Analysis |
| --- | --- |
| Actor | “Authorized publisher” is a role placeholder; the actual decision holder must be identified from the publication authority source. |
| Action and object | Defer release of the specified public draft. |
| Deontic force | “Must” is in the example text; it is not binding because the example is not adopted policy. |
| Conditions | Unresolved reuse rights; end condition is resolution or a competent exception decision. |
| Authority source | Unspecified. A real case would cite the controlling publication rule and the actor's grant. |
| Consequence or review | Deferral is stated; the route for contesting or granting an exception is not specified. |
| Evidence status | Constructed proposal only; no observed release process or conformance claim. |

**Test case:** A reviewer with only editing access claims to grant the exception. The analysis should leave the grant **unverified** until an authority source is produced.

### Example B — observed practice versus written rule

> During the reviewed period, the team escalated every ambiguous rights question to its maintainer before release.

| Field | Analysis |
| --- | --- |
| Actor and action | Team members referred questions; a maintainer received them. |
| Deontic force | Observed description, with no stated *must* or *may*. |
| Conditions | “Ambiguous rights question” and “reviewed period” require operational definitions. |
| Authority source | None asserted for the practice. A written rule, if one exists, must be inspected separately. |
| Consequence or review | Escalation is observed; the maintainer's decisions and any appeal route are not established. |
| Evidence status | Would require a defined sample of release records and a review method; the sentence alone is a claim. |

**Test case:** One release record lacked escalation. The universal “every” claim fails for the sampled period; the analyst should record the exception and revise the scope rather than silently describe a rule-in-use.

### Example C — a capability is not a decision right

> A service can deploy the website and may do so only when the specified publication decision has been recorded.

The first clause describes a **capability**; the second proposes a **permission condition**. A deployment credential or successful test supports the first clause but does not satisfy the second. A real analysis would identify the publication decision authority, exact approved revision, deployment actor, and recorded outcome. This example does not claim that any existing service implements that control.

## Questions before a formal grammar

1. Verify the relevant original institutional-grammar texts directly, including the rule, norm, and strategy distinctions and any later revisions. Record differences rather than selecting a convenient secondary summary.
2. Define whether GC needs only a human-readable analysis method or a machine-checkable statement language. Name a concrete use case and its decision owner.
3. Reconcile the candidate terms against the approved [language landscape](LANGUAGE-LANDSCAPE.md) and the independently owned specifications they might describe.
4. Test both positive and negative cases: absent actor, ambiguous action, conflicting authority, missing condition, unobserved practice, improper exception, and unsupported assurance claim.
5. If a formal syntax is needed, specify its semantics and version separately. A field list or JSON shape alone would not establish institutional validity.

No formalization or adoption decision is made by this draft.
