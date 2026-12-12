# CGV controlled vocabulary: identifiers and change control

**Status:** Adopted for CGV controlled terms, 12 December 2026, by the documented GC maintainer's direction to make the Bovens-based accountability meaning canonical. This policy implements the identifier and version-control prerequisite in [D05](REVIEW-DECISION-2026-12-12.md). It governs GC term identity only; it does not govern another project's vocabulary or contract.

## Identity and editions

- An accepted concept receives an opaque, permanent local identifier in the form `CGV-T-NNNN`, assigned sequentially. The identifier denotes the concept, not a spelling, URL, file path, or implementation field. It is never reused.
- A controlled edition has a `MAJOR.MINOR.PATCH` version and an exact text artifact. A candidate document, review key, or register row is not a controlled edition.
- The first controlled edition is [0.1.0](CONTROLLED-VOCABULARY-0.1.0.md). It contains one term, `CGV-T-0001` (accountability). Its limited coverage does not close the 71-concept working intake.
- A claim of conformance or implementation must cite the edition and applicable term IDs. This policy and the first edition define meanings; they do not establish a conformance program or validator.

## Changes

| Change | Edition increment | Required decision |
| --- | --- | --- |
| Typographical, formatting, or link correction with no semantic effect | PATCH | Maintainer records the exact correction and why meaning is unchanged. |
| Add a separately reviewed concept or compatible example or source note | MINOR | Maintainer records source, distinction, positive and negative case, and scope. Existing accepted meanings remain intact. |
| Change an accepted meaning, its essential boundary, or the interpretation of an existing identifier | MAJOR | Maintainer records the prior meaning, proposed meaning, compatibility impact, and migration or deprecation treatment. |

An edition is immutable once recorded. Changes produce a new edition and preserve prior artifacts and decision records. Terms can be marked **deprecated** in a new edition with a reason and preferred successor; deprecation does not delete or reassign the old ID. A split creates new IDs and a mapping from the prior ID. A merge retains historical IDs and records the replacement and scope. Conflicts with another vocabulary require a source-specific crosswalk and owning-authority review; shared words do not transfer authority.

Only a competent GC maintainer decision at an exact edition can accept, amend, or deprecate a CGV controlled term. Changes to GC charter authority follow the charter's own procedure. Independent component owners decide any corresponding contract changes. Public site publication is a separate decision.
