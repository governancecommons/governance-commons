# CGV controlled vocabulary: identifiers and change control

**Status:** Adopted for CGV controlled terms, 12 December 2026, by the documented GC maintainer's direction to make the Bovens-based accountability meaning canonical. This policy implements the identifier and version-control prerequisite in [D05](REVIEW-DECISION-2026-12-12.md). It governs GC term identity only; it does not govern another project's vocabulary or contract.

**Policy confirmation:** The original adoption record cites a direction to make the accountability term canonical, which does not by itself approve this policy text. Explicit maintainer confirmation of the policy, as amended, is recorded in the [CGV-T-0001 revision record](ACCOUNTABILITY-REVISION-2026-12-12.md).

## Identity and editions

- An accepted concept receives an opaque, permanent local identifier in the form `CGV-T-NNNN`, assigned sequentially. The identifier denotes the concept, not a spelling, URL, file path, or implementation field. It is never reused.
- A controlled edition has a `MAJOR.MINOR.PATCH` version and an exact text artifact. A candidate document, review key, or register row is not a controlled edition.
- The first controlled edition is [0.1.0](CONTROLLED-VOCABULARY-0.1.0.md). It contains one term, `CGV-T-0001` (accountability). Its limited coverage does not close the 71-concept working intake.
- The change table below applies to every edition, including those numbered 0.x. The common semantic-versioning allowance for unrestricted change before 1.0.0 does not apply: an identifier's meaning is protected from its first controlled edition.
- A claim of conformance or implementation must cite the edition and applicable term IDs. This policy and the first edition define meanings; they do not establish a conformance program or validator.

## Changes

| Change | Edition increment | Required decision |
| --- | --- | --- |
| Typographical, formatting, or link correction with no semantic effect | PATCH | Maintainer records the exact correction and why meaning is unchanged. |
| Add a separately reviewed concept or compatible example or source note | MINOR | Maintainer records source, distinction, positive and negative case, and scope. Existing accepted meanings remain intact. |
| Change an accepted meaning, its essential boundary, or the interpretation of an existing identifier | MAJOR | Maintainer records the prior meaning, proposed meaning, compatibility impact, and migration or deprecation treatment. |

An edition is immutable once recorded. Changes produce a new edition and preserve prior artifacts and decision records. Terms can be marked **deprecated** in a new edition with a reason and preferred successor; deprecation does not delete or reassign the old ID. A split creates new IDs and a mapping from the prior ID. A merge retains historical IDs and records the replacement and scope. Conflicts with another vocabulary require a source-specific crosswalk and owning-authority review; shared words do not transfer authority.

A controlled definition may use words that are not yet controlled terms, such as *actor*, *forum*, *decision*, or *action*. When one of those words is later accepted as a controlled term, review every controlled term that depends on it. If the new term narrows or changes how an existing term reads, record that as a MAJOR change to the existing term.

Only a competent GC maintainer decision at an exact edition can accept, amend, or deprecate a CGV controlled term. This is an AL:2 decision under the [charter authority table](../charter.md): a recorded maintainer decision with reviewable evidence. Changes to GC charter authority follow the charter's own procedure. Independent component owners decide any corresponding contract changes. Public site publication is a separate decision.
