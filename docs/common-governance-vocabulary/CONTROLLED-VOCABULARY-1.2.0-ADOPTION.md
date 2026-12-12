# CGV controlled edition 1.2.0 — adoption record

**Status:** Adopted MINOR change by maintainer decision on 12 December 2026 at the exact artifact hash below.

**Basis:** On 12 December 2026, in the #GovernanceCommons Claude project, the maintainer replied "go aheasd" [sic] to a proposal to draft the next controlled edition covering the revision group: authorization, capability, exception, delegation, consent, assurance, competence, and authority, with *rule* and *norm* still deferred. That reply directed drafting only; it is not a decision to adopt. Edition 1.2.0 builds on [edition 1.1.0](CONTROLLED-VOCABULARY-1.1.0.md), adopted on 12 December 2026 in its [adoption record](CONTROLLED-VOCABULARY-1.1.0-ADOPTION.md), and on the [semantic foundation candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md) and the semantic foundation review approved in the [D01–D06 decision](REVIEW-DECISION-2026-12-12.md).

## Terms added

| ID | Term | Origin | Change from candidate wording |
| --- | --- | --- | --- |
| CGV-T-0013 | Authority | Register (C, P); candidate 0.2.0 | "Legitimate standing" replaced by "a power conferred … by an identifiable governing source." Distinguished from permission: authority gives decisions or acts effect, including on others' permissions and obligations. |
| CGV-T-0014 | Competence | Register intake; candidate 0.2.0 `institutional-competence` | Label shortened; *competent* controlled with it. Made case- and time-specific so that it differs from authority. Skill and proficiency excluded. |
| CGV-T-0015 | Authorization | Register (P, C); candidate 0.2.0 | Defined as the act; permission (`CGV-T-0009`) is the state. Adds an identified recipient and links effectiveness to permission. A purported authorization by a non-competent actor is not an authorization. |
| CGV-T-0016 | Delegation | Pilot; framework draft; candidate 0.2.0 | Conveys authority, not permission, so it differs from authorization. Assignment of work and credentials excluded. Does not by itself end or transfer the grantor's accountability. Does not presume that a system can receive authority. |
| CGV-T-0017 | Capability | Register (P); candidate 0.2.0 | Actual ability only. The register's "or declared function" is removed: a declaration is a claim (`CGV-T-0011`) about capability. "Technical conditions" broadened to "conditions." No separate ID for *capability claim*. |
| CGV-T-0018 | Consent | Register (O, S); candidate 0.2.0 | "Under an identified process" removed from the definition, resolving the candidate's own contradiction. Consenting party need not be a principal. "Standing in the matter" replaced by "a recognized interest or right." |
| CGV-T-0019 | Exception | Pilot; framework draft; candidate 0.2.0 `exception-case` | Names the circumstance only. The candidate's umbrella sense is not adopted. A departure is permitted either by a pathway the applicable rule itself provides or by a discretionary waiver. "An exception was granted" is restated as one of those. |
| CGV-T-0020 | Exception disposition | Candidate 0.2.0 | Waiver, denial, and escalation as distinct outcomes; a disposition by a non-competent actor is purported. |
| CGV-T-0021 | Waiver | Candidate 0.2.0 | New: a waiver is an authorization (`CGV-T-0015`) whose subject is a departure, creating a permission to depart without amending the rule. A waiver is needed only where no applicable rule already permits the departure. |
| CGV-T-0022 | Assurance | Register (C, E); candidate 0.2.0 | Fixed as justified confidence. The register's "confidence claim" and the candidate's "evaluation" readings are separated into the next two IDs. |
| CGV-T-0023 | Assurance activity | Candidate 0.2.0 | Given its own ID. Producing evidence is distinguished from evaluating it. |
| CGV-T-0024 | Assurance finding | Candidate 0.2.0 | Given its own ID. A finding is a claim; negative findings stay visible. |

Each entry in the edition states its definition, distinctions, positive and negative example, and source, as the policy requires for a MINOR addition. Identifiers are assigned sequentially from `CGV-T-0013`, in dependency order.

## Design choices for the maintainer's review

These choices go beyond the candidate wording and are the ones most worth checking before deciding.

1. **Validity is built into the act terms.** Following `CGV-T-0006` Approval and `CGV-T-0009` Permission, authorization, delegation, exception disposition, and waiver each require a competent actor. A record by an actor who is not competent is a *purported* act. This applies consistently the convention the review asked for.
2. **Authority is defined as a power, not as standing or permission.** This keeps authority distinct from permission and avoids using *standing* both here and in consent.
3. **Competence is case-specific authority.** Authority is what a source confers; competence is whether it reaches this act, in this case, at this time. The policy's phrase "competent GC maintainer decision" reads naturally in this sense.
4. **Exception names the circumstance only.** The alternative was an umbrella term covering case, request, and disposition. The umbrella was rejected because it left "an exception was made" ambiguous. A departure can be permitted by the applicable rule's own pathway, where the rule provides one, or by a waiver where a discretionary decision is needed. *Exception request*, *denial*, and *escalation* get no separate IDs.
5. **Assurance gets three IDs.** The alternative was one term with activity and finding as attributes, which the candidate left open. Separate IDs were chosen because ordinary usage ("an assurance engagement," "assurance was given") switches between all three.
6. **Capability claim and exception request get no IDs.** Each is covered by an existing term plus a qualifier: `CGV-T-0011` Claim for the first, and ordinary meaning for the second.
7. **System actors and authority are left open.** `CGV-T-0016` does not presume that a governing source can confer authority on a system. `CGV-T-0018` states that a system cannot itself consent, which matches `CGV-T-0001` and `CGV-T-0010` in limiting the relevant party to a person or institution.

## Dependency review

The policy requires review of existing controlled terms when a word they use becomes controlled. Each finding below is that the existing entry's reading does not narrow or change. If the maintainer disagrees with any finding, that entry's change is MAJOR and this edition must be renumbered 2.0.0 with a MAJOR change record.

- **Authority (`CGV-T-0013`).** `CGV-T-0005` Decision right is defined as "authority, assigned under an identifiable governing source … to decide a class of cases." The new term makes decision right a kind of authority, conferred by the same kind of source; it adds no condition that 0005 lacks. `CGV-T-0006` Approval depends on decision right and is unaffected. `CGV-T-0001` says that "authority identifies power to decide or act"; this is a distinction, not part of the definition, and the new term is consistent with it and broader in also covering power over permissions and obligations. `CGV-T-0002` and `CGV-T-0003` say that a software choice does not "by that fact" carry institutional authority; the new term does not change that.
- **Authorization (`CGV-T-0015`).** `CGV-T-0009` Permission already says "authorization is the act that grants it" and that a purported, revoked, or expired authorization creates no permission. The new term matches. `CGV-T-0004` lists "purported authorization" as a possible premise; the new term treats a purported authorization as a claim about authorization, which is the same reading. `CGV-T-0006` says approval of a document need not authorize any action; the new term matches.
- **Delegation (`CGV-T-0016`).** `CGV-T-0001` says "delegating action does not by itself end an applicable accountability relationship." Read with the controlled term, the sentence covers delegation; assigning work without conveying authority does not end accountability either, and `CGV-T-0016` keeps the same qualification: delegation does not *by itself* end or transfer the grantor's accountability, while an applicable arrangement may separately end or reassign it. The definition and necessary elements of `CGV-T-0001` are unchanged. `CGV-T-0010` Principal's positive example mentions "a delegation record" for an assistant preparing a draft. Under the controlled term, preparing a draft may involve only assigned work and a permission, not conveyed authority, so the example's label is loose. The example illustrates that the arrangement identifies the principal, and that point holds whatever the record is called; the definition of `CGV-T-0010` does not depend on it. Because editions are immutable, the example is carried forward unchanged; a later edition can relabel it as a PATCH.
- **Capability (`CGV-T-0017`).** `CGV-T-0005` and `CGV-T-0009` say that capability is ability and does not confer a decision right or follow from permission. The new term matches.
- **Consent (`CGV-T-0018`).** `CGV-T-0006` says consent "is a different concept with a different party and basis." `CGV-T-0010` says a person affected by an action is not thereby its principal. The new term matches both.
- **Assurance (`CGV-T-0022`).** `CGV-T-0007` says "assurance is evaluated confidence," and `CGV-T-0012` says provenance does not establish that an item is "assured." The new term matches both.
- **Competence (`CGV-T-0014`).** No existing entry uses the word. `CGV-T-0005` deliberately avoided it in edition 1.1.0; that wording stays. The policy's "competent GC maintainer decision" is not a controlled entry but reads consistently with the new term.
- **Exception, exception disposition, waiver (`CGV-T-0019` to `CGV-T-0021`).** No existing entry uses these words.

Words still uncontrolled that 1.2.0 definitions rely on, for review when they are adopted: *action* and *case* (throughout), *governing source* and *standing rule* (0005, 0009, 0013, 0014), *scope* and *conditions* (throughout), *revocation* and *expiry* (0015, 0016, 0021), *arrangement* (0008, 0010, 0016, 0019), *departure* and *rule* (0019 to 0021; *rule* remains deferred), *voluntary*, *informed*, and *recognized interest or right* (0018), *criteria*, *method*, and *independence* (0022 to 0024), *role* (0003), and *forum* (0001). If adopting one of them narrows or changes how an entry reads, that is a MAJOR change to the entry.

## Not adopted

Every other candidate term and all relationships remain candidates, including `rule-in-use`, `adopted-rule`, `capability-claim` as a separate concept, `exception-request`, escalation, revocation, expiry, accountability forum, authorized state, self-assessment, and independent assurance. `Rule` and `norm` remain deferred pending direct review of the full institutional grammar primary source.

## Compatibility impact

Additive. `CGV-T-0001` to `CGV-T-0012` are unchanged. No component contract uses a CGV identifier. Independently owned vocabularies, including the portfolio Capability Contract package, keep their own meanings; `CGV-T-0017` notes that a crosswalk is needed before equating them. Uses citing 1.1.0 remain valid for that edition.

## Proposed artifact

SHA-256 of `CONTROLLED-VOCABULARY-1.2.0.md` as proposed: `4162637B69FA551D53ACE4CFF074042247C1E925155A8C081C4408B8351E9B97`. The hash is computed over the file as committed, with LF line endings. Any edit before the decision changes the hash and must be recorded here.

**Revisions before decision:** The first proposed text, at commit `541d3da`, had hash `F9BB63113082D8083515857BABEEE249CD6F89B6BD2E3964F16628132D78226A`. After a review of PR 27 that the maintainer shared on 12 December 2026, two refinements were made. That review is not a decision source.

1. `CGV-T-0019`, `CGV-T-0020`, and `CGV-T-0021`: a departure can be permitted by an alternative or exception pathway that the applicable rule itself provides, as well as by a discretionary waiver. The earlier text said a departure was permitted only by a waiver.
2. `CGV-T-0016`: delegation does not *by itself* end or transfer the grantor's accountability, and an applicable governance arrangement may separately end or reassign it. This matches the wording of `CGV-T-0001`.

The hash above reflects both refinements. Neither changes an existing entry, so the edition remains MINOR.

## Decision

Maintainer decision (AL:2, [charter authority table](../charter.md)):

- [x] Adopt edition 1.2.0 at the hash above, adding `CGV-T-0013` to `CGV-T-0024`.

Decision date and source: 12 December 2026, #GovernanceCommons ChatGPT conversation. The maintainer replied "i approve" to the explicit decision request to approve or reject CGV 1.2.0 after review of PR 27 at commit `3b98e35e0b0dd43927cdd808d22ccbd0da3de690`. The assistant independently verified the SHA-256 above before recording the decision.
