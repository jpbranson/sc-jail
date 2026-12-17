import threading
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from sc_jail.config import Config
from sc_jail.storage import INDEX_KEY, LEGACY_INDEX_KEY, LocalStore, write_json
from sc_jail.web import create_app, create_collector_app, source_health

CHICAGO = ZoneInfo("America/Chicago")


def daily_history(days, start=date(2026, 9, 21)):
    """Quarter-hour points for consecutive Central days with a weekly pattern."""
    points = []
    for n in range(days):
        day = start + timedelta(days=n)
        midnight = datetime.combine(day, datetime.min.time(), CHICAGO)
        for slot in range(96):
            moment = (midnight + timedelta(minutes=15 * slot)).astimezone(timezone.utc)
            points.append({"observed_at": moment.isoformat(), "slot": moment.isoformat(),
                           "population": 3000 + [30, 27, 0, -8, -19, -22, -8][day.weekday()]})
    return points


def test_empty_dashboard_csv_and_charts(tmp_path):
    client = create_app(Config(), LocalStore(tmp_path)).test_client()
    assert client.get("/").status_code == 200
    assert b"No data" in client.get("/").data
    assert client.get("/chart/population.svg?width=360").status_code == 200
    assert b"Waiting for consecutive" in client.get("/chart/changes.svg").data
    assert client.get("/history.csv").status_code == 200
    assert client.get("/chart/invalid.svg").status_code == 404
    assert b"is being prepared" in client.get("/chart/repeat-visits.svg?width=360").data
    assert client.get("/chart/visit-intervals.svg?width=invalid").status_code == 200
    assert client.get("/api/repeat-visits").json == {}
    assert client.post("/collect").status_code == 404
    assert client.get("/private/checkpoints/iml.json.gz").status_code == 404


def test_dashboard_has_working_chart_sources_without_javascript(tmp_path):
    from bs4 import BeautifulSoup

    client = create_app(Config(), LocalStore(tmp_path)).test_client()
    page = BeautifulSoup(client.get("/?days=30").data, "html.parser")
    fallbacks = page.select("noscript img.plot")
    assert len(fallbacks) == 6
    for plot in fallbacks:
        response = client.get(plot["src"])
        assert response.status_code == 200
        assert response.mimetype == "image/svg+xml"
        assert "days=30" in plot["src"]
    # Script-driven charts carry no src, so the browser never fetches a guessed width
    # before layout; the script requests each chart once at its measured width.
    live = page.select("img.plot-live")
    assert [plot["data-kind"] for plot in live] == [
        "population", "changes", "forecast-iml", "forecast-xfer", "repeat-visits", "visit-intervals"]
    assert all(not plot.has_attr("src") and plot["data-days"] == "30" for plot in live)
    assert ".plot-live{display:none}" in page.select_one("head noscript").decode()
    # Layout and chart initialization arrive atomically with the document.
    assert page.select_one("style").string
    assert not page.select("script[src], link[rel=stylesheet]")


def test_dashboard_marks_refresh_regions_and_chart_versions(tmp_path, monkeypatch):
    from bs4 import BeautifulSoup

    monkeypatch.setattr("sc_jail.web.time.monotonic", lambda: 100.0)
    store = LocalStore(tmp_path)
    version = write_json(store, INDEX_KEY, {"sources": {}})
    app = create_app(Config(), store)
    page = BeautifulSoup(app.test_client().get("/").data, "html.parser")
    regions = [region["data-refresh"] for region in page.select("[data-refresh]")]
    assert regions == ["storage", "metrics", "forecast-values", "repeat-summary", "repeat-values",
                       "source-details", "case-detail"]
    # Refreshable regions never contain a live chart, so refreshing cannot reload one.
    assert not page.select("[data-refresh] img.plot-live")
    assert len(page.body["data-assets"]) == 12
    first = {plot["data-version"] for plot in page.select("img.plot-live")}
    assert len(first) == 1

    write_json(store, INDEX_KEY, {"sources": {}, "updated_at": "new"}, expected=version)
    monkeypatch.setattr("sc_jail.web.time.monotonic", lambda: 200.0)
    page = BeautifulSoup(app.test_client().get("/").data, "html.parser")
    second = {plot["data-version"] for plot in page.select("img.plot-live")}
    assert len(second) == 1 and second != first


def test_stale_and_failed_states_are_honest():
    now = datetime.now(timezone.utc)
    assert source_health({}, now)[0] == "No data"
    assert (
        source_health({"last_success": (now - timedelta(minutes=31)).isoformat()}, now)[0]
        == "Collection overdue"
    )
    assert (
        source_health({"last_success": now.isoformat(), "error": "failure"}, now)[0]
        == "Collection failed"
    )


def test_public_data_does_not_include_archived_personal_data(tmp_path):
    store = LocalStore(tmp_path)
    write_json(store, "private/test.json", {"name": "PRIVATE TEST NAME"})
    client = create_app(Config(), store).test_client()
    for route in ["/", "/api/status", "/history.csv", "/api/repeat-visits"]:
        assert b"PRIVATE TEST NAME" not in client.get(route).data


def test_corrupt_index_returns_unavailable_not_zero(tmp_path):
    store = LocalStore(tmp_path)
    store.write(INDEX_KEY, b"broken")
    client = create_app(Config(), store).test_client()
    assert client.get("/").status_code == 503
    assert b"Data temporarily unavailable" in client.get("/").data
    assert client.get("/").headers["Cache-Control"] == "no-store"


def test_local_collector_endpoint_is_closed(tmp_path, monkeypatch):
    monkeypatch.delenv("K_SERVICE", raising=False)
    client = create_collector_app(Config(), LocalStore(tmp_path)).test_client()
    assert client.post("/collect").status_code == 403


def test_mobile_chart_labels_stay_inside_svg():
    import re
    from xml.etree import ElementTree as ET

    from sc_jail.charts import make_chart, make_forecast_chart
    from sc_jail.forecast import summarize

    now = datetime.now(timezone.utc)
    point = {
        "observed_at": now.isoformat(),
        "slot": now.isoformat(),
        "population": 3000,
        "arrivals": 2,
        "departures": 1,
    }
    index = {"sources": {name: {"history": [point]} for name in ("iml", "xfer")}}
    forecast = summarize({"sources": {"iml": {"history": daily_history(24)}}}, "iml", CHICAGO)
    for svg in (make_chart(index, 7, 378), make_chart(index, 7, 378, changes=True),
                make_forecast_chart(forecast, 378)):
        root = ET.fromstring(svg)
        _, _, view_width, view_height = map(float, root.attrib["viewBox"].split())
        labels = root.findall(".//{http://www.w3.org/2000/svg}text")
        assert len(labels) > 5
        for label in labels:
            if "y" in label.attrib:
                assert 0 <= float(label.attrib["y"]) <= view_height - 2
            size = re.search(r"font-size: ([\d.]+)px", label.attrib.get("style", ""))
            if size:
                assert float(size.group(1)) * 378 / view_width >= 16 - 0.01
        assert "Arial" in svg


def test_repeat_charts_and_api_render_aggregate_values(tmp_path):
    from sc_jail.repeats import record_details, record_roster, summarize_visits

    store = LocalStore(tmp_path)
    stamp = datetime.now(timezone.utc).isoformat()
    registry = {"visits": {}, "coverage_start": stamp, "through": stamp}
    record_roster(registry, [
        {"permanent_id": "PRIVATE-ID", "booking_number": "PRIVATE-ONE",
         "release_date": "2026-01-02"},
        {"permanent_id": "PRIVATE-ID", "booking_number": "PRIVATE-TWO", "release_date": ""},
    ], stamp)
    record_details(registry, [
        {"permanent_id": "PRIVATE-ID", "booking_number": "PRIVATE-ONE",
         "incarceration": {"Commitment Date": "01/01/2026"}},
        {"permanent_id": "PRIVATE-ID", "booking_number": "PRIVATE-TWO",
         "incarceration": {"Commitment Date": "01/05/2026"}},
    ], stamp)
    summary = summarize_visits(registry)
    write_json(store, INDEX_KEY, {"sources": {}, "repeat_visits": summary})
    write_json(store, "private/analytics/repeat-visits.json.gz", registry)
    client = create_app(Config(), store).test_client()
    assert b"Visits per returning person" in client.get("/").data
    assert client.get("/api/repeat-visits").json["repeat_people"] == 1
    for route in ("/", "/api/repeat-visits", "/chart/repeat-visits.svg?width=360",
                  "/chart/visit-intervals.svg?width=1000"):
        response = client.get(route)
        assert response.status_code == 200
        assert b"PRIVATE-ID" not in response.data
        assert b"PRIVATE-ONE" not in response.data
    assert client.get("/private/analytics/repeat-visits.json.gz").status_code == 404


def test_coverage_panel_and_api_are_aggregate_only(tmp_path):
    store = LocalStore(tmp_path)
    now = datetime.now(timezone.utc).isoformat()
    write_json(
        store,
        INDEX_KEY,
        {
            "sources": {},
            "supplements": {
                "iml_details": {
                    "last_success": now,
                    "current": {
                        "available": 80,
                        "eligible": 3200,
                        "fresh": 80,
                        "pending": 3120,
                        "refresh_hours": 24,
                    },
                },
                "xfer_courts": {
                    "last_success": now,
                    "current": {
                        "archived_files": 8,
                        "listed_files": 40,
                        "parsed_files": 8,
                        "pending": 32,
                        "directories": {"/GS-CriminalCourtDispositions": {"status": "empty"}},
                    },
                },
            },
        },
    )
    write_json(store, "private/test.json", {"name": "PRIVATE SYNTHETIC NAME"})
    client = create_app(Config(), store).test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"80 of 3,200 listed bookings" in response.data
    assert b"No disposition files" in response.data
    assert client.get("/api/coverage").json["iml_details"]["current"]["available"] == 80
    for route in ("/", "/api/coverage", "/history.csv"):
        assert b"PRIVATE SYNTHETIC NAME" not in client.get(route).data


def test_warm_index_survives_storage_outage_with_warning_and_backoff(tmp_path, monkeypatch):
    from sc_jail.storage import read_json

    store = LocalStore(tmp_path)
    stamp = datetime.now(timezone.utc).isoformat()
    write_json(store, INDEX_KEY, {"sources": {"iml": {
        "last_success": stamp, "current": {"population": 3210},
    }}})
    clock = [100.0]
    monkeypatch.setattr("sc_jail.web.time.monotonic", lambda: clock[0])
    client = create_app(Config(), store).test_client()
    assert b"3,210" in client.get("/").data
    reads = []

    def unavailable(*_):
        reads.append(True)
        raise OSError("synthetic outage")

    with monkeypatch.context() as m:
        m.setattr(store, "read", unavailable)
        clock[0] = 131
        response = client.get("/")
        assert response.status_code == 200 and b"3,210" in response.data
        assert b"Storage refresh failed" in response.data
        assert response.headers["X-Data-Stale"] == "true"
        assert client.get("/api/freshness").status_code == 503
        assert len(reads) == 1
    clock[0] = 162
    assert "X-Data-Stale" not in client.get("/").headers
    assert read_json(store, INDEX_KEY)[0]["sources"]["iml"]["current"]["population"] == 3210


def test_dashboard_uses_the_legacy_index_only_until_it_holds_the_gzipped_one(tmp_path, monkeypatch):
    clock = [100.0]
    monkeypatch.setattr("sc_jail.web.time.monotonic", lambda: clock[0])
    store = LocalStore(tmp_path)
    write_json(store, LEGACY_INDEX_KEY, {"sources": {"iml": {"current": {"population": 1}}}})
    client = create_app(Config(), store).test_client()

    def status():
        clock[0] += 31
        response = client.get("/api/status")
        return response.json["iml"]["current"]["population"], response.headers.get("X-Data-Stale")

    # Waiting for the collector's first gzipped write is not a storage failure.
    assert status() == (1, None)
    assert status() == (1, None)
    write_json(store, INDEX_KEY, {"sources": {"iml": {"current": {"population": 2}}}})
    assert status() == (2, None)
    store.path(INDEX_KEY).unlink()
    assert status() == (2, "true")


def slow_index_store(tmp_path, monkeypatch):
    """A store whose reads wait until released, as a stalled Cloud Storage read does."""
    store = LocalStore(tmp_path)
    write_json(store, INDEX_KEY, {"sources": {"iml": {"current": {"population": 3210}}}})
    reading, release, finished = threading.Event(), threading.Event(), []
    read = store.read

    def stalled(key):
        reading.set()
        release.wait(10)
        finished.append(key)
        return read(key)

    clock = [100.0]
    monkeypatch.setattr("sc_jail.web.time.monotonic", lambda: clock[0])
    return store, stalled, clock, reading, release, finished


def population(app, results):
    results.append(app.test_client().get("/api/status").json["iml"]["current"]["population"])


def test_requests_use_the_held_index_while_a_reload_waits_on_storage(tmp_path, monkeypatch):
    store, stalled, clock, reading, release, finished = slow_index_store(tmp_path, monkeypatch)
    app = create_app(Config(), store)
    warm, reloaded = [], []
    population(app, warm)
    monkeypatch.setattr(store, "read", stalled)
    clock[0] = 131
    reloader = threading.Thread(target=population, args=(app, reloaded))
    reloader.start()
    assert reading.wait(5)
    during = []
    population(app, during)
    assert during == [3210] and not finished
    release.set()
    reloader.join(5)
    assert reloaded == [3210]


def test_cold_dashboard_waits_for_the_first_index_read(tmp_path, monkeypatch):
    store, stalled, _, reading, release, finished = slow_index_store(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "read", stalled)
    app = create_app(Config(), store)
    results = []
    requests = [threading.Thread(target=population, args=(app, results)) for _ in range(2)]
    requests[0].start()
    assert reading.wait(5)
    requests[1].start()
    requests[1].join(0.3)
    assert requests[1].is_alive() and not results
    release.set()
    for request in requests:
        request.join(5)
    assert results == [3210, 3210] and len(finished) == 1


def test_chart_cache_uses_version_and_width_buckets(tmp_path, monkeypatch):
    calls = []
    clock = [100.0]
    monkeypatch.setattr("sc_jail.web.time.monotonic", lambda: clock[0])
    monkeypatch.setattr("sc_jail.charts.make_chart", lambda *a, **kw: calls.append(a) or "<svg/>")
    store = LocalStore(tmp_path)
    version = write_json(store, INDEX_KEY, {"sources": {}})
    client = create_app(Config(), store).test_client()
    client.get("/chart/population.svg?width=1000")
    client.get("/chart/population.svg?width=1001&retry=ignored&v=ignored")
    assert len(calls) == 1
    write_json(store, INDEX_KEY, {"sources": {}, "updated_at": "changed"}, expected=version)
    clock[0] = 131
    client.get("/chart/population.svg?width=1000")
    assert len(calls) == 2


def test_full_ninety_day_changes_are_bounded_and_preserve_totals():
    from sc_jail.charts import change_bins, make_chart

    now = datetime.now(timezone.utc)
    points = [{"observed_at": (now - timedelta(minutes=15*n)).isoformat(),
               "arrivals": 2, "departures": 1} for n in range(8640)]
    bins, seconds = change_bins(points, 90)
    assert seconds == 86400 and len(bins) <= 91
    assert sum(b["arrivals"] for b in bins) == 17280
    assert sum(b["departures"] for b in bins) == 8640
    svg = make_chart({"sources": {"iml": {"history": points}}}, 90, 1000, changes=True)
    assert len(svg) < 100_000


def test_coverage_backlog_is_not_reported_as_complete():
    stamp = datetime.now(timezone.utc)
    source = {"last_success": stamp.isoformat(), "current": {"pending": 300}}
    assert source_health(source, stamp) == ("Coverage incomplete", "warning")


def test_freshness_health_for_the_project_tracker(tmp_path):
    store = LocalStore(tmp_path)
    fresh = datetime.now(timezone.utc).isoformat()
    write_json(store, INDEX_KEY, {
        "sources": {name: {"last_success": fresh, "current": {}} for name in ("iml", "xfer")},
        "supplements": {"iml_details": {"last_success": fresh, "current": {"eligible": 3200, "fresh": 3200}},
                        "xfer_courts": {"last_success": fresh, "current": {"pending": 0}}},
        "repeat_visits": {"through": fresh},
    })
    response = create_app(Config(), store).test_client().get("/api/freshness")
    health = response.json["health"]
    assert response.status_code == 200
    assert (health["status"], health["last_success_at"], health["expect_every"]) == ("ok", fresh, "15m")
    assert health["detail"] == "IML and XFER collecting normally"
    assert {name: part["status"] for name, part in health["checks"].items()} == {
        "iml": "ok", "xfer": "ok", "iml_details": "ok", "xfer_courts": "ok", "repeat_visits": "ok"}
    assert health["checks"]["iml_details"]["detail"] == "Collecting normally; 3,200 of 3,200 fresh"
    assert health["checks"]["repeat_visits"]["expect_every"] == "1h"


def test_freshness_health_grades_each_product_without_changing_the_status_code(tmp_path):
    store = LocalStore(tmp_path)
    now = datetime.now(timezone.utc)
    fresh, old = now.isoformat(), (now - timedelta(hours=2)).isoformat()
    write_json(store, INDEX_KEY, {
        "sources": {"iml": {"last_success": fresh, "error": "timeout", "current": {}},
                    "xfer": {"last_success": old, "current": {}}},
        "supplements": {"iml_details": {"last_success": fresh,
                                        "current": {"eligible": 3200, "fresh": 3100, "pending": 100}}},
        "repeat_visits": {"through": old},
    })
    response = create_app(Config(), store).test_client().get("/api/freshness")
    health = response.json["health"]
    assert response.status_code == 503  # unchanged: the uptime checks alert on it
    assert (health["status"], health["last_success_at"]) == ("fail", old)
    assert health["detail"] == "iml: Collection failed; xfer: Collection overdue"
    assert {name: part["status"] for name, part in health["checks"].items()} == {
        "iml": "warn", "xfer": "fail", "iml_details": "warn", "xfer_courts": "fail", "repeat_visits": "warn"}
    assert health["checks"]["iml_details"]["detail"] == "Coverage incomplete; 3,100 of 3,200 fresh"
    assert health["checks"]["xfer_courts"]["last_success_at"] is None  # no data yet


def test_forecast_charts_and_values_render_from_history(tmp_path):
    store = LocalStore(tmp_path)
    write_json(store, INDEX_KEY, {"sources": {
        "iml": {"history": daily_history(24)}, "xfer": {"history": daily_history(5)}}})
    client = create_app(Config(), store).test_client()
    page = client.get("/").data
    assert b"View forecast chart values" in page
    assert b"IML roster: over the last" in page
    assert b"In-jail report: Forecast needs two weeks of complete days" in page
    assert b"Mon +30, Tue +27, Wed +0, Thu -8, Fri -19, Sat -22, Sun -8" in page
    iml = client.get("/chart/forecast-iml.svg?width=1000")
    assert iml.status_code == 200 and iml.mimetype == "image/svg+xml"
    assert b"Forecast made the day before" in iml.data and b"Range of 80%" in iml.data
    xfer = client.get("/chart/forecast-xfer.svg?width=360")
    assert xfer.status_code == 200 and b"two weeks" in xfer.data
    assert client.get("/chart/forecast-other.svg").status_code == 404
