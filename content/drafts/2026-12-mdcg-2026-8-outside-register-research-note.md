DRAFT — requires user confirmation before publishing.
<!-- claim-use: research-note -->
<!-- claim-ids: CO-CLM-0023, CO-CLM-0004 -->
<!-- drafted 2026-12-29 by the t0-seo job; POST GATE 1–4 self-checked, gate 5 is Ali's -->

# The register you keep outside EUDAMED

Research note, December 2026. Observation and derivation; not legal advice. No statement is made about any named registrant.

## The structure

EUDAMED is the registry of record for actor and device registration: under MDR Article 31(1) manufacturers, authorised representatives and importers submit their identification information to the electronic system before placing a device on the market, and under Article 11(3) the authorised representative's mandate includes meeting those registration obligations.[1] For legacy devices the register itself assigns a derived key: the EUDAMED DI, formed by placing "B-" in front of the UDI-DI, which the Commission help pages describe as the equivalent of the Basic UDI-DI for the legacy model.[2]

A registry of record is not the same as a complete record. Whenever a function is announced but not yet available, the authoritative state of a device sits partly outside the register, in the manufacturer's or representative's own files. That outside ledger needs the same discipline as the register: a key, a date, an owner and a closure condition.

## What the outside ledger has to carry

From the December 2026 MDCG position paper on device registrations where functionalities are not yet available (MDCG 2026-8), three lines appear to belong in that ledger. They are stated here as candidate claims, below, because the paper is not yet in the ClinicOps claim registry; nothing in this section should be quoted until it is.

1. A pending transfer after a merger or acquisition, with a timer that starts on a date not yet known (the availability of the transfer function).
2. An open "database intervention" request, with its request date and the expected turnaround.
3. A product line deliberately not registered because the required registration mode does not exist yet.

Each line reconciles differently. Line 1 has an authoritative source (the transaction) and an expected downstream surface that does not exist yet, so its status is "not applicable, until" with a watch date. Line 2 has a request record that must be matched against the register once the change lands. Line 3 is the most dangerous: an absence in the register that is correct today and will become a mismatch signal on a date set by the Commission, not by the manufacturer.

## Why this matters for reconciliation

Deterministic comparison only works when the expected state is written down. An exception queue that compares EUDAMED against an internal register will report these three lines as missing evidence unless the register carries the "held outside, because" reason and the date the reason expires. The failure mode is a clean reconciliation report over an incomplete expectation.

Candidate claims and footnotes follow below the rule; the candidate section is not part of the note until the claims are registered.

---
Footnotes

[1] Regulation (EU) 2017/745, Articles 11(1)–(3), 13(4), 31(1)–(2); consolidated text of 10 January 2025, located and summarised 16 November 2026 (registry claim CO-CLM-0023, qualified, primary, review after 2027-05-14). https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02017R0745-20250110

[2] Commission EUDAMED help pages, v2.27.0 published 24 July 2026, re-read 16 November 2026: the EUDAMED DI is generated from the UDI-DI by placing "B-" in front of it and is described as the "equivalent of the Basic UDI-DI" (registry claim CO-CLM-0004, verified, primary, review after 2027-05-15). https://webgate.ec.europa.eu/eudamed-help/en/search-by-module/devices/legacy-devices/basic-concepts/identification-details/generation-of-identification-details-for-a-legacy-device-when-a-udi-di-already-exists.html

Gate check: value chain = manufacturer, AR, Commission (EU-wide); structure taught = the outside ledger and its three line types; asset = MDCG 2026-8 PDF and the registry; primary quotations above, marked as candidates where not yet registered.

---
## Candidate claims (not registered; do not assert externally until registered)

Source for all three: MDCG 2026-8, "Position paper on how to handle device registrations in Eudamed where functionalities are not yet available", cover dated "December 2026", Commission PDF https://health.ec.europa.eu/document/download/987050d1-e67c-4584-b098-3b51e54c11b7_en?filename=mdcg_2026-8.pdf — text obtained by tool extraction on 26 December 2026 (stored copy 22 December 2026 15:11Z, 4 pages). Precondition before registration: a human read of the PDF confirming the extraction is complete, and the posting date from the Commission's MDCG endorsed-documents page.

- CAND-2026-12-26-A (observation, primary): a planned UDI/Device-module functionality will enable transfer of devices, systems and procedure packs including their Basic UDI-DIs and UDI-DIs, "with an expected delivery in Q2 2027"; after a merger or acquisition the data "should be updated (via a transfer action) in the UDI/Device module no later than 6 months from the date when the relevant functionality is available in EUDAMED"; until then, mergers and acquisitions are recorded "in EUDAMED's Actor module ... when they arise".
- CAND-2026-12-26-B (observation, primary): until an editing functionality is available, "the manufacturer or producer can request the Commission to perform such changes via a 'database intervention'"; requests are performed "normally within one month from the date of the request by the user"; "During 2027 changes will be made to EUDAMED to enable the editing of some fields in the UDI/Device module."
- CAND-2026-12-26-C (observation, primary): "The functionality allowing registration of spectacles with Master UDI-DI is not yet available in EUDAMED. Until this functionality is available, no spectacles must be registered in EUDAMED." Spectacles are to be registered "only with a Master UDI-DI (never with a UDI-DI)".

Not attributed to MDCG 2026-8 (absent from the Commission text as served): the step-by-step UI path, the class IIb implantable example, the support mailbox and the "no new release / no XSD change" sentence that appear in one consultancy's summary of 24 December 2026.
