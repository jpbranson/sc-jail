import json
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

from sc_jail import iml, xfer
from sc_jail.config import Config
from sc_jail.http import SourceError

NOW = datetime(2026, 9, 19, 8, 0, tzinfo=timezone.utc)


def page(start, total, ids, release="", booking="BK{}", person="P{}"):
    rows = []
    for ident in ids:
        cells = [
            f"<a class=\"underlined\" href=\"javascript:submitInmate('{ident}','')\">TEST PERSON</a>",
            booking.format(ident),
            person.format(ident),
            "01/01/1990",
            release,
        ]
        rows.append("<tr>" + "".join(f"<td>{v}</td>" for v in cells) + "</tr>")
    return f"Showing {start} to {start + len(ids) - 1} of {total} results<table>{''.join(rows)}</table>"


def test_iml_page_uses_links_not_table_number():
    html = "<table><tr><td>Unrelated layout</td></tr></table>" + page(1, 3, [1, 2])
    start, end, total, records = iml.parse_page(html)
    assert (start, end, total, len(records)) == (1, 2, 3, 2)


@pytest.mark.parametrize(
    "html",
    [
        "<html>Service unavailable</html>",
        "Showing 1 to 30 of 30 results",
        page(1, 1, [1], release="not a date"),
        page(1, 1, [1], booking=""),
    ],
)
def test_iml_rejects_error_partial_or_changed_dates(html):
    with pytest.raises(SourceError):
        iml.parse_page(html)


@pytest.mark.parametrize(
    ("trace", "kind"),
    [
        ("org.hibernate.SessionException: Session is closed!\n\tat org.hibernate.internal."
         "AbstractSessionImpl.errorIfClosed(AbstractSessionImpl.java:133)",
         "org.hibernate.SessionException"),
        ("Unreadable fault", "unknown"),
    ],
)
def test_iml_server_error_names_only_the_exception_class(trace, kind):
    html = ("An abnormal error occured, and the error page could not be displayed.<br>\n"
            f"Please give the following information to tech support:<br>\n<pre>{trace}</pre>")
    with pytest.raises(SourceError) as raised:
        iml.parse_page(html)
    assert str(raised.value) == f"IML server error ({kind})"


def test_iml_booking_without_permanent_id_is_kept_but_counts_no_one():
    _, _, _, records = iml.parse_page(page(1, 1, [1], release="09/19/2026", person=""))
    assert records[0]["booking_number"] == "BK1" and records[0]["permanent_id"] == ""
    rows = [{"permanent_id": "", "booking_number": "1", "release_date": ""},
            {"permanent_id": "A", "booking_number": "2", "release_date": ""}]
    metrics, active, seen = iml.summarize(rows, NOW)
    assert (metrics["population"], metrics["listed_records"], metrics["bookings"]) == (1, 2, 2)
    assert active == seen == ["A"]


def test_iml_pagination_includes_first_and_last(monkeypatch):
    class Session:
        def __init__(self, *a, **kw):
            self.responses = iter(["form", page(1, 3, [1, 2]), page(3, 3, [3])])

        def __enter__(self):
            return self

        def __exit__(self, *a):
            pass

        def request(self, *a, **kw):
            return SimpleNamespace(text=next(self.responses))

    monkeypatch.setattr(iml, "SourceHTTP", Session)
    result = iml.collect(Config(page_delay=0), NOW)
    assert result["metrics"]["population"] == 3
    assert result["metrics"]["pages"] == 2


@pytest.mark.parametrize("last", [page(3, 4, [3, 4]), page(3, 3, [1])])
def test_iml_rejects_shifted_or_duplicate_results(monkeypatch, last):
    class Session:
        def __init__(self, *a, **kw):
            self.responses = iter(["form", page(1, 3, [1, 2]), last])

        def __enter__(self):
            return self

        def __exit__(self, *a):
            pass

        def request(self, *a, **kw):
            return SimpleNamespace(text=next(self.responses))

    monkeypatch.setattr(iml, "SourceHTTP", Session)
    with pytest.raises(SourceError):
        iml.collect(Config(page_delay=0), NOW)


def test_iml_uses_its_own_budget_and_reports_partial_progress(monkeypatch):
    budgets = []

    class Session:
        def __init__(self, *args, **kwargs):
            budgets.append(kwargs["budget"])
            self.responses = iter(["form", page(1, 3, [1, 2])])

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def request(self, *args, **kwargs):
            try:
                return SimpleNamespace(text=next(self.responses))
            except StopIteration:
                raise SourceError("Source collection exceeded its time budget") from None

    monkeypatch.setattr(iml, "SourceHTTP", Session)
    with pytest.raises(SourceError, match="1 pages, 2/3 records"):
        iml.collect(Config(page_delay=0, source_timeout=100, iml_timeout=360), NOW)
    assert budgets == [360]


def test_iml_concurrent_pages_are_consumed_in_order(monkeypatch):
    import threading

    later_finished = threading.Event()
    offsets = []

    class Session:
        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def request(self, method, path, **kwargs):
            data = kwargs.get("data", {})
            if method == "GET":
                return SimpleNamespace(text="form")
            if data["flow_action"] == "searchbyid":
                return SimpleNamespace(text=page(1, 5, [1, 2]))
            offset = int(data["currentStart"])
            offsets.append(offset)
            if offset == 3:
                assert later_finished.wait(2)
                return SimpleNamespace(text=page(3, 5, [3, 4]))
            assert offset == 5
            later_finished.set()
            return SimpleNamespace(text=page(5, 5, [5]))

    monkeypatch.setattr(iml, "SourceHTTP", Session)
    result = iml.collect(Config(page_delay=0), NOW)
    assert set(offsets) == {3, 5}
    assert [row["result_id"] for row in result["records"]] == ["1", "2", "3", "4", "5"]
    assert result["metrics"]["population"] == 5
    assert result["metrics"]["pages"] == 3


def roster_session(listings, switch_at=(), size=2):
    """Serve a roster that becomes the next listing from each numbered page request in switch_at."""
    offsets = []

    class Session:
        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def request(self, method, path, **kwargs):
            if method == "GET":
                return SimpleNamespace(text="form")
            data = kwargs["data"]
            offset = 1 if data["flow_action"] == "searchbyid" else int(data["currentStart"])
            offsets.append(offset)
            ids = listings[sum(len(offsets) >= s for s in switch_at)]
            return SimpleNamespace(text=page(offset, len(ids), ids[offset - 1:offset - 1 + size]))

    return Session, offsets


@pytest.mark.parametrize(
    ("later", "expected_offsets"),
    [
        ([1, 2, 3, 4, 5, 6, 7], [1, 3, 5, 3, 5, 7]),
        ([1, 2, 3, 4, 6], [1, 3, 5, 3, 5]),
    ],
    ids=["added-after-frontier", "removed-after-frontier"],
)
def test_iml_continues_when_the_total_changes_past_the_pages_read(
    monkeypatch, later, expected_offsets
):
    Session, offsets = roster_session([[1, 2, 3, 4, 5, 6], later], switch_at=[3])
    monkeypatch.setattr(iml, "SourceHTTP", Session)
    result = iml.collect(Config(page_delay=0, iml_page_workers=1), NOW)
    assert offsets == expected_offsets
    assert [row["result_id"] for row in result["records"]] == [str(i) for i in later]
    assert result["metrics"]["population"] == len(later)
    pages = json.loads(result["artifacts"][0][1])
    assert result["metrics"]["pages"] == len(pages) == (len(later) + 1) // 2


def test_iml_rejects_a_changed_total_when_read_pages_moved(monkeypatch):
    Session, offsets = roster_session([[1, 2, 3, 4, 5, 6], [1, 3, 4, 5, 6]], switch_at=[3])
    monkeypatch.setattr(iml, "SourceHTTP", Session)
    with pytest.raises(SourceError, match=r"pagination shifted.*earlier pages changed"):
        iml.collect(Config(page_delay=0, iml_page_workers=1), NOW)
    assert offsets == [1, 3, 5, 3]


def test_iml_resumes_after_each_of_several_verified_changes(monkeypatch):
    listings = [list(range(1, 9)), list(range(1, 10)), list(range(1, 11))]
    Session, offsets = roster_session(listings, switch_at=[3, 6])
    monkeypatch.setattr(iml, "SourceHTTP", Session)
    result = iml.collect(Config(page_delay=0, iml_page_workers=1), NOW)
    assert offsets == [1, 3, 5, 3, 5, 7, 5, 7, 9]
    assert [row["result_id"] for row in result["records"]] == [str(i) for i in range(1, 11)]


def test_iml_rejects_a_total_that_changes_again_before_any_page_is_accepted(monkeypatch):
    listings = [list(range(1, 7 + max(0, n - 2))) for n in range(20)]
    Session, offsets = roster_session(listings, switch_at=range(1, 20))
    monkeypatch.setattr(iml, "SourceHTTP", Session)
    with pytest.raises(SourceError, match="pagination shifted"):
        iml.collect(Config(page_delay=0, iml_page_workers=1), NOW)
    assert offsets == [1, 3, 5, 3, 5]


def test_iml_discards_in_flight_pages_after_a_changed_total(monkeypatch):
    import threading

    before, after = list(range(1, 10)), list(range(1, 11))
    seen, lock = [], threading.Lock()
    stale_sent = threading.Event()

    class Session:
        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def request(self, method, path, **kwargs):
            if method == "GET":
                return SimpleNamespace(text="form")
            data = kwargs["data"]
            offset = 1 if data["flow_action"] == "searchbyid" else int(data["currentStart"])
            if offset == 7:
                # Without this wait the scan can cancel the offset-9 request before it is sent.
                assert stale_sent.wait(2)
            # Offset 7 first sees the new total while offset 9, in the same batch, is stale.
            with lock:
                ids = after if offset < 7 and offset in seen or offset == 7 or 9 in seen else before
                seen.append(offset)
            if offset == 9:
                stale_sent.set()
            return SimpleNamespace(text=page(offset, len(ids), ids[offset - 1:offset + 1]))

    monkeypatch.setattr(iml, "SourceHTTP", Session)
    result = iml.collect(Config(page_delay=0), NOW)
    assert sorted(seen) == [1, 3, 5, 5, 7, 7, 9, 9]
    assert [row["result_id"] for row in result["records"]] == [str(i) for i in after]
    assert result["metrics"]["pages"] == 5


def test_iml_timeout_is_configurable_and_bounded(monkeypatch):
    monkeypatch.setenv("SCJ_IML_TIMEOUT_SECONDS", "450")
    assert Config.from_env().iml_timeout == 450
    assert Config.from_env().source_timeout == 240
    monkeypatch.setenv("SCJ_IML_PAGE_WORKERS", "1")
    assert Config.from_env().iml_page_workers == 1
    for value in (0, 3, 1.5, True):
        with pytest.raises(ValueError):
            Config(iml_page_workers=value)
    for value in (0, -1, float("inf"), float("nan"), 481):
        with pytest.raises(ValueError):
            Config(iml_timeout=value)


def test_release_dates_and_duplicate_people_use_memphis_day():
    rows = [
        {"permanent_id": "A", "booking_number": "1", "release_date": ""},
        {"permanent_id": "A", "booking_number": "2", "release_date": ""},
        {"permanent_id": "B", "booking_number": "3", "release_date": "2026-09-18"},
        {"permanent_id": "C", "booking_number": "4", "release_date": "2026-09-19"},
    ]
    # 01:00 UTC is still September 18 in Memphis.
    metrics, active, _ = iml.summarize(rows, datetime(2026, 9, 19, 1, tzinfo=timezone.utc))
    assert metrics["population"] == 2
    assert active == ["A", "C"]


def test_xfer_workbook_counts_bookings_not_charge_rows():
    records, bookings = xfer.parse_workbook(Path("tests/fixtures/injail.xls").read_bytes())
    assert len(records) == 3
    assert bookings == ["TEST-BK-1", "TEST-BK-2"]
    assert records[0]["DOB"].startswith("1990-01-01")


@pytest.mark.parametrize("raw", [b"<html>login</html>", b"", b"not excel"])
def test_xfer_rejects_non_workbooks(raw):
    with pytest.raises((SourceError, ValueError)):
        xfer.parse_workbook(raw)


def listing(path="%2FSCSO-InJail%2FSCSO-InJail.xls"):
    return f"""<response><files><file><FileName>SCSO-InJail.xls</FileName>
    <FileSize>123</FileSize><FileDate>1789803254</FileDate><FilePath>{path}</FilePath>
    <FileIsDir>0</FileIsDir></file></files><hidden><ErrorResponse>0</ErrorResponse></hidden></response>""".encode()


def test_listing_decodes_paths_and_checks_success():
    assert (
        xfer.parse_listing(listing(), "/SCSO-InJail")[0]["path"] == "/SCSO-InJail/SCSO-InJail.xls"
    )
    with pytest.raises(SourceError):
        xfer.parse_listing(
            listing().replace(b"<ErrorResponse>0", b"<ErrorResponse>1"), "/SCSO-InJail"
        )


def test_listing_cannot_escape_requested_directory():
    with pytest.raises(SourceError):
        xfer.parse_listing(listing("%2Fother%2FSCSO-InJail.xls"), "/SCSO-InJail")


def test_changed_content_same_metadata_is_always_downloaded(monkeypatch):
    binary = Path("tests/fixtures/injail.xls").read_bytes()
    calls = []

    class Session:
        def __init__(self, *a, **kw):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            pass

        def request(self, method, path, **kw):
            calls.append(kw["params"]["Command"])
            data = {
                "Login": b"<response><result>0</result></response>",
                "List": listing().replace(b"<FileSize>123", f"<FileSize>{len(binary)}".encode()),
                "Download": binary,
            }[kw["params"]["Command"]]
            return SimpleNamespace(content=data)

    monkeypatch.setattr(xfer, "SourceHTTP", Session)
    xfer.collect(Config(), NOW)
    xfer.collect(Config(), NOW)
    assert calls.count("Download") == 2


def test_xfer_skips_repeated_full_headers_without_deduplicating_real_rows():
    records, bookings = xfer.parse_workbook(
        Path("tests/fixtures/injail-repeated-headings.xls").read_bytes()
    )
    assert len(records) == 3
    assert bookings == ["TEST-BK-1", "TEST-BK-2"]
    assert not any(xfer.is_heading_record(row) for row in records)


def test_xfer_numeric_and_text_identifiers_agree_and_preserve_padding(monkeypatch):
    import xlrd

    def cell(value, ctype=xlrd.XL_CELL_TEXT):
        return SimpleNamespace(value=value, ctype=ctype, xf_index=0)

    values = ["SYNTHETIC", "00123", "", "", "", "00007", "", "", "", "", "", ""]
    rows = [[cell(v) for v in values] for _ in range(2)]
    rows[0][1] = cell(123.0, xlrd.XL_CELL_NUMBER)
    rows[0][5] = cell(7.0, xlrd.XL_CELL_NUMBER)
    sheet = SimpleNamespace(nrows=3, ncols=12, row_values=lambda _: xfer.REQUIRED,
                            row=lambda n: rows[n-1])
    book = SimpleNamespace(nsheets=1, datemode=0, sheet_by_index=lambda _: sheet,
                           release_resources=lambda: None,
                           format_map={0: SimpleNamespace(format_str="00000")},
                           xf_list=[SimpleNamespace(format_key=0)])
    monkeypatch.setattr(xfer.xlrd, "open_workbook", lambda **_: book)
    records, bookings = xfer.parse_workbook(bytes.fromhex("d0cf11e0a1b11ae1"))
    assert bookings == ["00123"] and len(records) == 2
    assert records[0]["Case #"] == records[1]["Case #"] == "00007"
