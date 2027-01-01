from __future__ import annotations

from collections import Counter
from pathlib import Path

import pytest

from clinicops_os.autonomy import termbase
from clinicops_os.autonomy.termbase import (
    HEADER,
    TermbaseError,
    merge,
    qa_report,
    read_rows,
    validate,
    validate_rows,
    write_rows,
)

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "data" / "termbase" / "termbase_public.csv"


def row(**overrides: str) -> dict[str, str]:
    base = {
        "id": "TB-0001",
        "en_term": "medical device",
        "da_term": "medicinsk udstyr",
        "domain": "regulatory",
        "subdomain": "MDR definitions",
        "source_ref": "MDR 2017/745 Art. 2(1)",
        "source_url": "https://eur-lex.europa.eu/legal-content/DA/TXT/?uri=CELEX:32017R0745",
        "context_en": "'medical device' means any instrument",
        "context_da": "»medicinsk udstyr«: ethvert instrument",
        "status": "verified",
        "confidence": "0.95",
        "added_utc": "2026-09-25T00:00:00Z",
        "job_run": "test",
    }
    base.update(overrides)
    return base


def test_public_termbase_file_is_valid_and_matches_expected_state() -> None:
    """State after the 2026-09-27 t0-termbase run (PR #81): the 22 seed rows
    dated 2026-09-25 have been re-verified against MDR 2017/745 Art. 2 at
    EUR-Lex -- 18 promoted to `verified`, 3 downgraded to `candidate`
    (`subdomain = synonym-of:<id>` pointing at the official MDR-DA term),
    and 1 (SSCP) left `unverified-seed` because it is not an Art. 2
    definition -- plus 26 new `verified` rows for definitions (1)-(35) not
    already covered by a seed. See data/termbase/README.md for the schema
    and provenance rules this file must keep satisfying as later slices
    are added; update the expected counts below together with any future
    change to this file.

    2026-10-04 t0-termbase Sunday PR: adds TB-0049..TB-0085 from the
    2026-09-29 run -- MDR 2017/745 Art. 2(36)-(71) not covered by earlier
    rows (28 `verified`), the 'UDI' abbreviation from (15) (`verified`,
    synonym-of:TB-0033) and 8 within-definition sub-terms (`candidate`).

    2026-10-25 t0-termbase Sunday PR: adds TB-0086..TB-0324 from the six
    nightly runs 2026-10-19..2026-10-24, all quoted from the EUR-Lex
    consolidated EN and DA texts -- MDR 2017/745 Chapter I-II headings and
    phrases (Art. 1-21), IVDR 2017/746 Art. 2(1)-(74) definitions, IVDR
    Chapter I-III headings, and IVDR Chapter II-III obligation phrases
    (Art. 10-28). 224 `verified`, 15 `candidate`, append-only: no row
    present before this change was touched. TB-0154 enters the public file
    in its annotated form (the 2026-10-21 run re-pointed its `context_da`
    NOTE at the defining provision TB-0169 and recorded
    `annotated:t0-termbase-2026-10-21` in `job_run`).

    2026-11-01 t0-termbase Sunday PR: adds TB-0325..TB-0582 from the six
    nightly runs 2026-10-25..2026-10-31 (no run on 2026-10-28), all quoted
    from the EUR-Lex consolidated EN and DA texts -- MDR 2017/745 Chapter II
    lettered points (Art. 11(3), 11(5), 11(7), 13(2), 14(2)) and the whole
    of IVDR 2017/746 Chapter II at sentence level (Art. 10-16, incl. the
    Art. 10(8) QMS list and Art. 10(13) in full). 242 `verified`, 16
    `candidate`, append-only: no row present before this change was
    touched.

    2026-11-15 t0-termbase Sunday PR (the 2026-11-08 PR night was missed):
    adds TB-0583..TB-0967 from the nine nightly runs 2026-11-01..2026-11-14
    (no rows on 11-04, 11-05, 11-06, 11-08, 11-11), all quoted from the
    EUR-Lex consolidated EN and DA texts -- MDR 2017/745 Chapter I (Art.
    1(1)-(6), 3, 4) and Chapter II at sentence level (Art. 5-16), and IVDR
    2017/746 Chapter I (Art. 1, 3, 4) and the Chapter II remainder (Art.
    5-9). 351 `verified`, 34 `candidate`, append-only: no row present
    before this change was touched (the first 582 rows are byte-identical
    to the file on PR #116). The same night's own slice -- MDR 2017/745
    Art. 1(7)-(12) (combination products, IVD-incorporating devices,
    machinery) -- adds TB-0968..TB-1003 (29 `verified`, 7 `candidate`),
    also EUR-Lex only.

    2026-11-22 t0-termbase Sunday PR: adds TB-1004..TB-1240 from the four
    nightly runs 2026-11-19..2026-11-22 (no run on 11-16, 11-17, 11-18),
    all quoted from the EUR-Lex consolidated EN and DA texts (20.03.2023)
    -- MDR 2017/745 Art. 1(13)-(16) and the Art. 2 opener (Chapter I
    complete), and Chapter III at sentence level: the chapter title, the
    Art. 25-34 headings, Art. 25-32 in full, Art. 28-31 in full, Art. 33(1)
    -(4) and the Art. 34 opening. 225 `verified`, 12 `candidate`. Two rows
    are changed IN PLACE (the first dated exception to append-only, each
    documented in that night's Drive log): TB-0016 (SSCP seed) promoted
    `unverified-seed` -> `verified` on 2026-11-20 after Art. 32 was quoted
    at source, and TB-1077 (Art. 27(1)) promoted `candidate` -> `verified`
    on 2026-11-21; TB-1079 (Art. 29(1)) was likewise promoted on
    2026-11-22 but enters this file already verified. Every other row
    present before this change is byte-identical to the file on PR #126.

    2026-12-06 t0-termbase Sunday PR: adds TB-1241..TB-1994 from the nine
    nightly runs 2026-11-23..2026-12-06 (no run on 11-24, 11-28..12-02; the
    11-29 PR night was missed), all quoted from the EUR-Lex consolidated EN
    and DA texts (20.03.2023) -- MDR 2017/745 Art. 33(5)-(9) and 34
    (Chapter III complete), Chapter IV Art. 35-50 complete at sentence level
    (notified bodies), the Chapter V title and Section 1/2 headings, Art.
    51-53 complete and Art. 54 complete (clinical evaluation consultation
    procedure). 700 `verified`, 54 `candidate`. Ten rows present before this
    change are changed IN PLACE, each documented in that night's Drive log:
    TB-1120 and TB-1205 (NOTE re-reads, status unchanged, 2026-11-23),
    TB-1240 (2026-11-23), TB-1454 (2026-11-27), TB-1520 (2026-12-03) and
    TB-1747..TB-1749 (2026-12-04) promoted `candidate` -> `verified` after
    the missing half was quoted at source. Every other row present before
    this change is byte-identical to the file on PR #163.

    2026-12-13 t0-termbase Sunday PR: adds TB-1995..TB-2360 from the six
    nightly runs 2026-12-07..2026-12-13 (no run on 12-09), all quoted from the
    EUR-Lex consolidated EN and DA texts (20.03.2023) -- MDR 2017/745 Art.
    55-60 complete (Chapter V Section 2 complete), the Chapter VI title and
    Art. 61 complete (clinical evaluation), the Chapter VII title, Section 1
    Art. 83-86 complete (post-market surveillance, PSUR), the Section 2
    heading and Art. 87-88 complete (vigilance reporting, trend reporting).
    313 `verified`, 53 `candidate`. One row present before this change is
    changed IN PLACE, documented in the 2026-12-13 Drive log: TB-2262
    (83(3)(h) 'trend reporting') promoted `candidate` -> `verified` once the
    Art. 88 heading pair was quoted in both languages. Every other row
    present before this change is byte-identical to the file on PR #173.

    2026-12-20 t0-termbase Sunday PR: adds TB-2361..TB-2865 from the five
    nightly runs 2026-12-14, 12-17, 12-18, 12-19 and 12-20 (no run on 12-15,
    12-16) -- MDR 2017/745 Art. 89-92 complete (Chapter VII Section 2
    complete), the Section 3 title and Art. 93-100 complete (market
    surveillance; Chapter VII complete), the Chapter VIII title and Art.
    101-105 complete (competent authorities, cooperation, MDCG, support by
    the Commission, tasks of the MDCG). 495 `verified`, 10 `candidate`. DA
    side throughout from the EUR-Lex consolidated DA text (20.03.2023; its
    URL is every row's `source_url`). EN side: EUR-Lex consolidated EN
    (20.03.2023) for 12-14, 12-17 and 12-18; for 12-19 and 12-20 the EUR-Lex
    EN page served 0 characters, so the EN side was verified against the
    as-adopted text on legislation.gov.uk (named in each row's NOTE) and
    those 257 rows are capped at confidence 0.85 (headings 0.9) pending an
    EN re-check against the EUR-Lex consolidation. No row present before
    this change is changed; every one is byte-identical to the file on
    PR #182.

    2026-12-27 t0-termbase Sunday PR: adds TB-2866..TB-3482 from the six
    nightly runs 2026-12-21, 12-23, 12-24, 12-25, 12-26 and 12-27 (no run on
    12-22) -- MDR 2017/745 Art. 106-108 (Chapter VIII complete), Chapter IX
    Art. 109-113 complete, Chapter X Art. 114-119 complete; IVDR 2017/746
    Chapter IX Art. 102-106 and Chapter X Art. 107-109 complete, Chapter VII
    Section 1 Art. 78-81 and Section 2 Art. 82-87 (Art. 84(9)-(11) only for
    Art. 84; 84(1)-(8) pending), the Section 3 title and the Art. 88 heading.
    603 `verified`, 14 `candidate`. The MDR rows (12-21, 12-23, 12-24) carry
    the EUR-Lex DA 20.03.2023 URL as `source_url` with the EN side verified
    against the as-adopted text on legislation.gov.uk (named in each NOTE)
    and are capped at confidence 0.85 (headings 0.9) pending an EN re-check;
    the IVDR rows carry the EUR-Lex IVDR EN 10.01.2025 consolidation as
    `source_url` against the EUR-Lex IVDR DA 11.03.2023 consolidation (no
    amendment marker in any rowed provision on either side). No row present
    before this change is changed; every one is byte-identical to the file
    on PR #188.
    """
    assert validate(PUBLIC) == []
    rows = read_rows(PUBLIC)
    assert len(rows) == 3482
    assert Counter(r["status"] for r in rows) == {
        "verified": 3255,
        "candidate": 227,
    }
    assert all(r["domain"] == "regulatory" for r in rows)
    assert all(r["source_url"] for r in rows)
    assert all(
        r["context_en"] and r["context_da"]
        for r in rows
        if r["status"] in {"verified", "candidate"}
    )
    assert PUBLIC.read_text(encoding="utf-8").splitlines()[0] == ",".join(HEADER)


def test_header_must_match_exactly(tmp_path: Path) -> None:
    bad = tmp_path / "bad.csv"
    bad.write_text("id,en_term,da_term\nTB-0001,a,b\n", encoding="utf-8")
    errors = validate(bad)
    assert len(errors) == 1 and "header mismatch" in errors[0]
    with pytest.raises(TermbaseError, match="header mismatch"):
        read_rows(bad)
    with pytest.raises(TermbaseError, match="not found"):
        read_rows(tmp_path / "missing.csv")


def test_valid_row_passes() -> None:
    assert validate_rows([row()]) == []


@pytest.mark.parametrize(
    ("overrides", "fragment"),
    [
        ({"id": "TB-001"}, "id must match"),
        ({"id": "XX-0001"}, "id must match"),
        ({"status": "approved"}, "status 'approved' not in"),
        ({"confidence": "1.5"}, "between 0 and 1"),
        ({"confidence": "abc"}, "between 0 and 1"),
        ({"confidence": "nan"}, "between 0 and 1"),
        ({"en_term": " "}, "en_term must not be empty"),
        ({"da_term": ""}, "da_term must not be empty"),
        ({"source_ref": ""}, "source_ref must not be empty"),
        ({"context_da": ""}, "both context_en and context_da"),
        ({"source_url": ""}, "verified rows need a source_url"),
        ({"source_url": "eur-lex.europa.eu"}, "must start with http"),
        ({"status": "unverified-seed", "confidence": "0.6", "context_en": "", "context_da": ""}, "<= 0.5"),
        ({"added_utc": "2026-09-25"}, "ISO 8601 UTC"),
    ],
)
def test_validation_edge_cases(overrides: dict[str, str], fragment: str) -> None:
    errors = validate_rows([row(**overrides)])
    assert any(fragment in error for error in errors), errors


def test_unverified_seed_without_contexts_is_fine_at_low_confidence() -> None:
    seed = row(status="unverified-seed", confidence="0.4", context_en="", context_da="")
    assert validate_rows([seed]) == []


def test_duplicate_ids_are_rejected() -> None:
    errors = validate_rows([row(), row(en_term="importer", da_term="importør")])
    assert any("duplicate id" in error for error in errors)


def test_wrong_column_count_is_reported(tmp_path: Path) -> None:
    path = tmp_path / "cols.csv"
    path.write_text(",".join(HEADER) + "\nTB-0001,a,b\n", encoding="utf-8")
    errors = validate(path)
    assert errors and "expected 13 columns" in errors[0]


def test_merge_dedups_case_insensitively_and_reassigns_colliding_ids() -> None:
    master = [row(), row(id="TB-0002", en_term="importer", da_term="importør")]
    delta = [
        row(id="TB-0009", en_term="Medical Device", da_term="MEDICINSK UDSTYR"),  # duplicate
        row(id="TB-0002", en_term="distributor", da_term="distributør"),  # id collision
        row(id="TB-0010", en_term="notified body", da_term="bemyndiget organ"),
        row(id="", en_term="label", da_term="mærkning"),  # missing id
    ]
    result = merge(master, delta)
    assert result.added == 3
    assert result.skipped == 1
    ids = [r["id"] for r in result.rows]
    assert ids == ["TB-0001", "TB-0002", "TB-0003", "TB-0010", "TB-0011"]
    assert result.reassigned_ids["TB-0002"] == "TB-0003"
    assert validate_rows(result.rows) == []
    assert master[0]["id"] == "TB-0001", "merge must not mutate its inputs"


def test_merge_source_ref_is_part_of_the_key() -> None:
    master = [row()]
    delta = [row(id="TB-0002", source_ref="MDR 2017/745 Art. 2(1) ")]
    assert merge(master, delta).skipped == 1
    delta = [row(id="TB-0002", source_ref="IVDR 2017/746 Art. 2(2)")]
    assert merge(master, delta).added == 1


def test_qa_report_counts_and_flags_suspicious_rows(tmp_path: Path) -> None:
    rows = [
        row(),
        row(id="TB-0002", en_term="importer", da_term="importør", domain="actors"),
        row(id="TB-0003", en_term="CE", da_term="ce", status="candidate", confidence="0.5"),
        row(id="TB-0004", en_term="2017", da_term="2017", status="candidate", confidence="0.5"),
        row(id="TB-0005", en_term="x" * 81, da_term="y", status="candidate", confidence="0.5"),
        row(id="TB-0006", en_term="Medical device", da_term="Medicinsk udstyr"),
    ]
    path = tmp_path / "qa.csv"
    write_rows(path, rows)
    report = qa_report(path)
    assert report["rows"] == 6
    assert report["by_status"] == {"candidate": 3, "verified": 3}
    assert report["by_domain"] == {"actors": 1, "regulatory": 5}
    assert report["counts"]["duplicates"] == 1
    assert report["duplicates"][0]["ids"] == ["TB-0001", "TB-0006"]
    reasons = {(item["id"], item["reason"]) for item in report["suspicious"]}
    assert ("TB-0003", "identical en_term and da_term") in reasons
    assert ("TB-0004", "identical en_term and da_term") in reasons
    assert ("TB-0004", "term consists of digits only") in reasons
    assert ("TB-0005", "term longer than 80 characters") in reasons
    rendered = termbase.render_qa_report(report)
    assert "duplicates: 1" in rendered and "TB-0005" in rendered


def test_qa_flags_verified_without_url_after_validation_bypass(tmp_path: Path) -> None:
    path = tmp_path / "v.csv"
    write_rows(path, [row(source_url="")])
    report = qa_report(path)
    assert report["suspicious"] == [{"id": "TB-0001", "reason": "verified row without source_url"}]


def test_write_and_read_round_trip_with_commas_and_quotes(tmp_path: Path) -> None:
    tricky = row(
        da_term='overvågning, efter at "udstyret" er bragt i omsætning',
        context_en='"medical device" means, inter alia, any instrument',
    )
    path = tmp_path / "rt.csv"
    write_rows(path, [tricky])
    assert read_rows(path) == [tricky]


def test_cli_validate_merge_and_qa(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    master = tmp_path / "master.csv"
    delta = tmp_path / "delta.csv"
    merged = tmp_path / "merged.csv"
    write_rows(master, [row()])
    write_rows(
        delta,
        [row(id="TB-0001", en_term="importer", da_term="importør"), row(id="TB-0002")],
    )

    assert termbase.main(["validate", str(master)]) == 0
    assert termbase.main(["merge", str(master), str(delta), "--out", str(merged)]) == 0
    assert termbase.main(["validate", str(merged)]) == 0
    merged_rows = read_rows(merged)
    assert [r["id"] for r in merged_rows] == ["TB-0001", "TB-0002"]
    assert merged_rows[1]["en_term"] == "importer", "colliding id reassigned, duplicate skipped"
    assert termbase.main(["qa", str(merged)]) == 0
    assert termbase.main(["qa", str(merged), "--json"]) == 0

    bad = tmp_path / "bad.csv"
    write_rows(bad, [row(status="nonsense")])
    assert termbase.main(["validate", str(bad)]) == 2
    assert termbase.main(["qa", str(bad)]) == 2
    assert termbase.main(["merge", str(master), str(bad)]) == 2
    assert termbase.main([]) == 2
    out = capsys.readouterr().out
    assert "termbase valid" in out and "INVALID" in out and '"by_status"' in out
