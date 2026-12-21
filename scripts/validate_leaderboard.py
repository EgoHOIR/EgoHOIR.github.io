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
    for track, body in payload["tracks"].items():
        scored = [c["key"] for c in body["columns"] if c.get("fmt") in ("score2", "score3")]
        for key, view in body["views"].items():
            rows = view["rows"]
            check([r["rank"] for r in rows] == list(range(1, len(rows) + 1)), f"{track}/{key}: ranks do not run 1..{len(rows)}")
            for r in rows:
                where = f"{track}/{key}: {r['method_name']}"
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
