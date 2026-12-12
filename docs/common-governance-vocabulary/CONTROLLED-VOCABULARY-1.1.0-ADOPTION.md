# CGV controlled edition 1.1.0 — adoption record

**Status:** Adopted MINOR change by maintainer decision on 12 December 2026 at the exact artifact hash below.

**Basis:** On 12 December 2026 the maintainer approved drafting the next controlled edition: Decision and Actor first, because other definitions depend on them, then the terms the [semantic foundation review](REVIEW-DECISION-2026-12-12.md) recommended accepting with at most minor edits. Edition 1.1.0 builds on [edition 1.0.0](CONTROLLED-VOCABULARY-1.0.0.md), adopted on 12 December 2026 in the [CGV-T-0001 revision record](ACCOUNTABILITY-REVISION-2026-12-12.md).

## Terms added

| ID | Term | Origin | Change from candidate wording |
| --- | --- | --- | --- |
| CGV-T-0002 | Decision | Register (E, O); next-batch priority in candidate 0.2.0 | New GC wording; includes the choice not to act. |
| CGV-T-0003 | Actor | Register (O, P); next-batch priority in candidate 0.2.0 | New GC wording; adds "identified with its kind." Negative example revised in maintainer review: a kind without identity and context is insufficient. |
| CGV-T-0004 | Decision premise | Pilot; candidate 0.2.0 | "Used in choosing an action" replaced by "used in making it, including a decision not to act," matching `CGV-T-0002`. |
| CGV-T-0005 | Decision right | Pilot; candidate 0.2.0 | "An actor competent to decide" replaced by "assigned under an identifiable governing source," removing a circular dependency on *competence*. |
| CGV-T-0006 | Approval | Pilot; candidate 0.2.0 | None in substance. |
| CGV-T-0007 | Evidence | Pilot; candidate 0.2.0 | None. |
| CGV-T-0008 | Responsibility | Register (C, P); candidate 0.2.0 | Distinction from causal or moral blame stated in the entry. |
| CGV-T-0009 | Permission | Register (P); candidate 0.2.0 | "Valid authorization" replaced by "effective authorization"; a purported but invalid, revoked, or expired authorization creates no permission, and effectiveness is assessed as a separate claim. |
| CGV-T-0010 | Principal | Register (O, S); candidate 0.2.0 | None in substance. |
| CGV-T-0011 | Claim | Register (E, T); candidate 0.2.0 | None. |
| CGV-T-0012 | Provenance | Register (E, O); candidate 0.2.0 | None. |

Each entry in the edition states its definition, distinctions, positive and negative example, and source, as the policy requires for a MINOR addition. Identifiers are assigned sequentially from `CGV-T-0002`.

## Dependency review

The policy requires review of existing controlled terms when a word they use becomes controlled.

- **CGV-T-0001 and Actor:** `CGV-T-0001` already limits its answerable party to "an identified person or institution (the actor)." `CGV-T-0003` is broader and includes systems, but it does not widen `CGV-T-0001`, which states its own limit. `CGV-T-0003` says so explicitly. No change to `CGV-T-0001`'s reading.
- **CGV-T-0001 and Decision:** `CGV-T-0001` covers "a decision, action, or effect." `CGV-T-0002` does not narrow that phrase. No change.

Words still uncontrolled that these definitions rely on, for review when they are adopted: *authority* (0005, 0006), *authorization* and *standing rule* (0009), *action* and *case* (0002, 0005, 0006, 0009), *arrangement* (0008, 0010), *role* (0003), and *forum* (0001). If adopting one of them narrows or changes how an entry above reads, that is a MAJOR change to the entry.

## Not adopted

Every other candidate term and all relationships remain candidates, including the revision group (authority, institutional competence, capability, authorization, delegation, consent, assurance, exception and its subtypes, rule-in-use, adopted-rule) and the deferred `rule` and `norm`.

## Compatibility impact

Additive. `CGV-T-0001` is unchanged. No component contract uses a CGV identifier. Uses citing 1.0.0 remain valid for that edition.

## Proposed artifact

SHA-256 of `CONTROLLED-VOCABULARY-1.1.0.md` as proposed: `72419F6D179CCBA186AEA01088EE6D23B4A0889FBA6D39FDEEBEE4861D00FA10`. Any edit before the decision changes the hash and must be recorded here. The hash above reflects the three revisions requested in the maintainer's 12 December review of PR 26 (Permission, Decision premise, Actor negative example).

## Decision

Maintainer decision (AL:2, [charter authority table](../charter.md)), recorded by delegated assistant:

- [x] Adopt edition 1.1.0 at the hash above, adding `CGV-T-0002` to `CGV-T-0012`.

Decision date and source: 12 December 2026; explicit maintainer adoption in ChatGPT conversation `12.12.26.05-C`, following independent SHA-256 verification of the edition at commit `28a36e8fda447bf2bae8763df506ee20aeb64bf9`.
