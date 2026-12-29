#!/usr/bin/env python3
"""Checks that what the pages read is what the data say, and that nothing internal ships.

    python3 scripts/validate_leaderboard.py

1. the two shipped copies are the build of the data — leaderboard-data.js (embedded in the pages) and data/leaderboard.json
   (fetched at run time) equal a fresh build byte for byte, and carry the same payload;
2. every view of every track is well formed: ranks run 1..n, every row has its headline score and the population of its
   track, scores lie in the unit interval, hand rows carry no derived clip counts;
3. every organizer row says when it was evaluated;
4. no published text file carries a path under a home directory.

Exit code 0 when everything holds.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_leaderboard as build          # noqa: E402
import scrub_provenance_paths as scrub     # noqa: E402

failures: list = []
checks = 0


def check(ok: bool, what: str) -> None:
    global checks
    checks += 1
    if not ok:
        failures.append(what)


def main() -> int:
    payload = build.build()
    shipped_js = build.OUT_JS.read_text(encoding="utf-8")
    shipped_json = build.OUT_JSON.read_text(encoding="utf-8")
    check(shipped_js == build.render_js(payload), "leaderboard-data.js is not the build of the data (re-run scripts/build_leaderboard.py)")
    check(shipped_json == build.render_json(payload), "data/leaderboard.json is not the build of the data (re-run scripts/build_leaderboard.py)")
    embedded = json.loads(shipped_js.split("window.LEADERBOARD_DATA = ", 1)[1].rstrip().rstrip(";"))
    check(embedded == payload, "the embedded copy and the fetched copy do not carry the same payload")
    official = {b["benchmark_id"].removeprefix("egohoir-v1-").replace("-", "_"): b
                for b in payload["registry"] if b["tier"] == "official"}
    check(set(official) == {"native_hand", "native_hoi", "lite_hoi", "stereo_hoi"}, "unexpected submission tracks")
    check("exploratory_agentic" not in payload["tracks"] and
          all(b["benchmark_id"] != "egohoir-v1-exploratory-agentic" for b in payload["registry"]),
          "Agentic belongs to Lite, not a second leaderboard")
    sources = build.load(build.DATA / "organizer" / "sources.json")
    check(official["stereo_hoi"]["frame_pairs"] == 3000, "Stereo: incorrect number of image pairs")
    for track, manifest in (("lite_hoi", "lite80.tsv"), ("stereo_hoi", "stereo20.tsv")):
        benchmark = official[track]
        check(benchmark["manifest"] == manifest, f"{track}: wrong submission manifest")
        check(benchmark["task"] == "hand_object" and benchmark["headline_metric"] == "S" and
              payload["tracks"][track]["columns"] == payload["tracks"]["native_hoi"]["columns"],
              f"{track}: task, score and columns must match Hand–Object")
    lite = build.load(build.DATA / "organizer" / "rows" / "lite_hoi.json")
    check(lite["records"].get("agentic_report.json") == sources["tracks"]["lite_hoi"]["agentic_report_sha256"],
          "Lite: unexpected baseline report")
    baseline = [r for r in lite["entries"] if r["source"]["kind"] == "agentic_reevaluation"]
    expected = {r["method_id"]: r["report_key"] for r in sources["rows"]["lite_hoi"] if r["kind"] == "agentic"}
    check(len(baseline) == len(expected) == 4 and
          all(r["source"]["semantics"] == "A" and expected.get(r["method_id"]) == r["source"]["report_key"]
              for r in baseline), "Lite: incorrect baseline sources")
    paper = {r["method_id"]: r for r in payload["tracks"]["lite_hoi"]["views"]["paper"]["rows"]}
    check({r["method_id"] for r in baseline} == set(paper) == set(expected), "Lite: baseline method mismatch")
    for entry in baseline:
        row = paper[entry["method_id"]]
        check(row["S"] == entry["scores"]["S"] and
              all(row[k] == v for k, v in entry["metrics_mm"].items()),
              f"Lite: published baseline changed for {entry['method_id']}")
    for track, body in payload["tracks"].items():
        if track in official:
            benchmark = official[track]
            check(benchmark["benchmark_id"] == body["benchmark_id"], f"{track}: registry ID mismatch")
            check(benchmark["headline_metric"] in {c["key"] for c in body["columns"]}, f"{track}: wrong metric columns")
        if "pending" in body["views"]:
            check(set(body["views"]) == {"pending"} and not body["rows"], f"{track}: pending board must be empty")
        check(body["rows"] == body["views"][body["default_view"]]["rows"], f"{track}: inconsistent default rows")
        scored = [c["key"] for c in body["columns"] if c.get("fmt") in ("score2", "score3")]
        for key, view in body["views"].items():
            rows = view["rows"]
            check([r["rank"] for r in rows] == list(range(1, len(rows) + 1)), f"{track}/{key}: ranks do not run 1..{len(rows)}")
            for r in rows:
                where = f"{track}/{key}: {r['method_name']}"
                if track in official:
                    check(r["leader_key"] == official[track]["headline_metric"], f"{where}: wrong ranking metric")
                check(r.get(r["leader_key"]) is not None, f"{where}: no headline score")
                check(r["population"] == body["population"], f"{where}: population {r['population']} is not {body['population']}")
                for value in [r.get(c) for c in scored] + [r.get("a")]:
                    check(value is None or 0.0 <= value <= 1.0, f"{where}: a score left the unit interval ({value})")
                check("passed" not in r and "failed" not in r, f"{where}: a derived clip count re-entered a row")
                if key == "organizer":
                    check(bool(r.get("evaluation_date")), f"{where}: the row does not say when it was evaluated")
                    check(r.get("verification") == view["verification"], f"{where}: verification {r.get('verification')} in a {view['verification']} view")
            print(f"  {track}/{key}: {len(rows)} rows checked")
    if scrub.main(["--check"]) != 0:
        failures.append("an internal path is still published")
    for failure in failures:
        print(f"FAIL {failure}")
    print(f"{checks} checks, {len(failures)} failed — " + ("ALL CHECKS PASSED" if not failures else "NOT READY TO PUBLISH"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
