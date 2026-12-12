# CGV-T-0001 accountability revision — 12 December 2026

**Status:** Proposed MAJOR change, pending maintainer decision. Nothing in this record is adopted until the decision section below is completed at the exact artifact hash.

**Basis:** A review of commit `6ecfc2f` found that [edition 0.1.0](CONTROLLED-VOCABULARY-0.1.0.md) defines the answerable party as "an identified actor," while the [0.2.0 candidate](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md), the source, and the edition's own negative example all require a person or institution. The maintainer supplied the full Bovens article and directed that the fixes be drafted with page citations.

## Change record

| Item | Record |
| --- | --- |
| Identifier | `CGV-T-0001` (accountability). The identifier is kept; the concept is narrowed, not replaced. |
| Prior meaning (0.1.0) | "A relationship in which an identified actor is obliged to explain and justify…" Any identified actor, including a software agent, could be read as the answerable party. |
| Proposed meaning (1.0.0) | "A relationship in which an identified person or institution (the actor) is obliged to explain and justify…" A software agent's conduct can be at issue, but a person or institution answers for it. |
| Why | Bovens identifies the actor as an individual or an organisation (p. 450). The 0.1.0 negative example already depends on there being "no answerable person or institution." |
| Other changes | Source note cites the full article by page (pp. 450–452) instead of the abstract alone. Necessary element 1 and the distinctions are aligned with the narrowed actor. Consequences are stated to be formal or informal (p. 452). |
| Edition increment | MAJOR, to 1.0.0. The change narrows an accepted meaning's essential boundary. The [policy](CONTROLLED-VOCABULARY-POLICY.md) applies its table to 0.x editions as well. |
| Compatibility impact | A use of CGV-T-0001 under 0.1.0 that named only a software agent as the accountable actor no longer satisfies the definition. No such use is known in GC framework documents. No component contract uses the identifier. |
| Migration | Uses that cite 0.1.0 keep that meaning for their stated edition. New uses cite 1.0.0. A 0.1.0 claim naming a software agent as the actor should be restated to name the answerable person or institution. |
| Deprecation | None. 0.1.0 stays recorded and immutable as the prior edition. |

## Proposed artifact

SHA-256 of `CONTROLLED-VOCABULARY-1.0.0.md` as proposed: `68B2DAD8B8DB18C85720419DB1C2ED4AD809876C73AF136864B0E0023A270059`. The edition's status line points to this record instead of stating an adoption state, so recording the decision does not change the hash. Any other edit before the decision changes the hash and must be recorded here.

## Decision

To be completed by the maintainer (AL:2, [charter authority table](../charter.md)):

- [ ] Adopt edition 1.0.0 at the hash above, superseding 0.1.0 for new uses.
- [ ] Confirm the [identifier and change policy](CONTROLLED-VOCABULARY-POLICY.md) text as amended in the same change.

Decision date and source: *pending*.

**Withdrawn entry:** Commit `e7a0852` recorded an adoption whose quoted source was later identified, in a PR 25 review comment, as an assistant's reply rather than the maintainer's own statement. That entry is withdrawn. Adoption and policy confirmation remain pending until the maintainer's own explicit decision is supplied and recorded with accurate provenance.
