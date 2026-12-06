# EUDAMED watch — latest snapshot (aggregate)

- Snapshot date: 2026-12-02
- Extracted at (UTC): 2026-12-02T02:26:05+00:00
- Tool: eudamed_watch 1.0.0 (mode: live)
- Snapshot sha256: `9625fe1c237436e47a5c78f4d5c8d4fd292627f1ff7ce2f99ccd2ebbd0ae7003`
- Anonymisation: aggregate+keyed
- Recorded failures: 14 (search_page=14)
- Diff against previous snapshot: diffs/2026-12-02.md

Committed outputs are aggregate-level only and are designed to contain no string identifying a manufacturer, device, trade name, identifier or SS(C)P reference. Per-device rows, where present, are keyed by a truncated HMAC-SHA256 of the Basic UDI-DI under a private key and carry only classification-level fields.

## Totals

| Measure | Value |
|---|---|
| Watchlist entries queried | 14 |
| Search pages fetched | 0 |
| Search pages failed | 14 |
| Rows seen (all entries) | 0 |
| Rows filtered out client-side | 0 |
| Distinct devices (deduped) | 0 |
| Entries truncated by page cap | 0 |
| Entries with zero rows | 14 |

## Classification counts (all entries combined)

- no devices classified in this snapshot

## Standing limits

- Extraction date: 2026-12-02.
- This is a snapshot of what the public EUDAMED record showed at the extraction date. It is not a compliance, conformity or diligence statement about any named company, and must not be quoted as one.
- Trade-name search is a case-insensitive, unanchored substring match. Results can include unrelated devices; rows are filtered client-side by manufacturer_contains where configured.
- Zero results means 'not findable under that search string at that time', not 'not registered'.
- totalElements counts returned by the API are unstable and are reported as approximate; they are for display only.
- pageSize is capped at 50 by the API; page coverage is bounded by --max-pages, so long result lists may be truncated (flagged per entry).
- riskClass/legislation query parameters are ignored by the API; risk class is taken from each row and filtering is client-side.
- No Basic UDI-DI lookup endpoint exists; detail lookups go through a UDI-DI uuid. Only identifiers and link metadata are retrievable; SS(C)P content is never retrievable through this API.
- A basicUdi starting with 'B-' is a legacy (MDD/AIMDD) EUDAMED-generated DI that structurally cannot carry an SS(C)P link (ClinicOps derived screening logic, not quoted Commission law).
- SRN role PR (system/procedure pack producer) records carry no SS(C)P duty and are not looked up.
- Committed snapshots, diffs and LATEST.md are aggregate-level only: they name no manufacturer, device, trade name, identifier or SS(C)P reference. Per-device rows, where present, use pseudonymous HMAC keys.
- sscp_expected is ClinicOps derived screening logic (class III or implantable, MDR, not legacy, not PR). 'sscp_expected_but_absent' means no SS(C)P link was visible in the public record at extraction; it is not a finding that any obligation is unmet.
- Failed pages and lookups are recorded explicitly; a device 'no longer seen' next to a recorded failure may be an extraction artefact, not a registry change.
