# Independent time.loc project boundary

Date: 2026-12-03. Related migration: jj-ervin/time-loc issue #27, TL-008F.7D.

Canonical new development: [jj-ervin/time-loc](https://github.com/jj-ervin/time-loc). Governance Commons is not the parent project. Its existing historical time.loc v1.2 record contract remains pinned to the [legacy specification](https://github.com/governancecommons/time-loc/blob/7dd4f9015a820168862cc499f987ee54c7a05f83/spec/time-loc-v1.2.md).

Governed-event PR #1 merged at 945f29e5bb55eecd157816f1b3f250e1c6867dfe after nine CI jobs passed. Its development source isolates its vendored legacy implementation. Published packages remain unchanged; no runtime dependency on the independent successor is established.

Existing DEV-ACCORD.03 repository inventory is historical evidence, not current development authority. DEV-PATH, DEV-PLAN, observability-contract.yaml, transport binding, PLAY records and schemas use time.loc/time_loc as field names or record conventions; these are not package dependency declarations and are not renamed by this cutover. Existing signed records and schema semantics are unchanged.

Reference redirection does not authorize release, archival, publishing configuration changes or runtime migration. Any future adapter or dependency switch requires explicit compatibility evidence. The independent successor remains unreleased. Search-based discovery is not a complete audit of every consumer.
