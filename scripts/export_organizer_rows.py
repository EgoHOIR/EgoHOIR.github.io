#!/usr/bin/env python3
"""Organizer re-evaluation rows for the leaderboard, built from the organizers' own records.

    python3 scripts/export_organizer_rows.py --records DIR [--rows data/organizer/rows]

DIR holds the records; none of them is copied into the repository (they carry internal paths):
  runs/<name>/run.json, runs/<name>/results/summary.json   one completed run of the public evaluator (run_official.py)
  hand_scores.json                                         the hand-only re-evaluation, one entry a method
  agentic_report.json                                      the original 80-clip Lite baselines, A semantics

data/organizer/sources.json says which record feeds which row and how the organizer view of a track is described.
Every number of a row is read from its record.  The paper-reported rows in data/leaderboard/*.json are not touched.

Writes data/organizer/rows/<track>.json: the rows of the organizer view, the lede of that view, and the sha256 of every
record a number came from.  scripts/build_leaderboard.py merges these rows with the paper-reported ones.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = "egohoir.website.organizer-rows.v1"
HOI_METRICS = ("D_N", "D_V", "D_L", "D_HO_V", "D_HO_L")
SITE_KEYS = {"D_HO_V": "D_HO,V", "D_HO_L": "D_HO,L"}       # the site's column names
INTERNAL = ("/home/", "/tmp/", "/mnt/", "run_roots")          # nothing of this may reach a published file


def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unit(value) -> float:
    value = float(value)
    if not 0.0 <= value <= 1.0:
        raise SystemExit(f"a score left the unit interval: {value}")
    return value


def mm(value) -> float | None:
    return None if value is None else round(float(value), 4)


class Exporter:
    def __init__(self, records: Path, sources: dict):
        self.records, self.sources = records, sources
        self.used: dict[str, str] = {}       # record file -> sha256, for the provenance block

    def record(self, relative: str) -> tuple[Path, object]:
        path = self.records / relative
        if not path.is_file():
            raise SystemExit(f"record missing: {path}")
        self.used[relative] = sha256(path)
        return path, read(path)

    def visualization_ids(self, track: str, method_name: str) -> list:
        """The viewer cells of the method's paper-reported row, so the view switch keeps the links."""
        paper = ROOT / "data" / "leaderboard" / f"{track}.json"
        if paper.is_file():
            for entry in read(paper)["entries"]:
                if entry["method_name"] == method_name:
                    return list(entry.get("visualization_ids") or [])
        return []

    # ---------------------------------------------------------------- the three kinds of record
    def from_run(self, spec: dict, track: str, population: int) -> dict:
        _, run = self.record(f"runs/{spec['run']}/run.json")
        _, summary = self.record(f"runs/{spec['run']}/results/summary.json")
        if run["status"] != "completed" or not run["evaluation_completed"]:
            raise SystemExit(f"{spec['run']}: the run did not complete")
        benchmark_id = self.sources["tracks"][track]["benchmark_id"]
        if (int(summary["population"]["expected_clips"]) != population or run["bundle"]["benchmark_id"] != benchmark_id
                or (track in ("lite_hoi", "stereo_hoi") and (summary["benchmark_id"] != benchmark_id
                    or summary["track"] != "hand_object" or not summary["evaluation_completed"]))):
            raise SystemExit(f"{spec['run']}: not a run of {self.sources['tracks'][track]['benchmark_id']} over {population} clips")
        counts = summary["status_counts"]
        means = summary["metric_means"]
        finished = run["finished_at"]
        return {
            "entry_id": spec["entry_id"], "method_id": spec["method_id"], "method_name": spec["method_name"],
            "benchmark_id": run["bundle"]["benchmark_id"], "benchmark_version": "v1", "dataset_version": "v1",
            "evaluator_version": summary["evaluator_version"], "protocol_version": None, "population": population,
            "scores": {"S": unit(summary["scores"]["S"]), "a": unit(summary["scores"]["a"]),
                       "q": None if summary["scores"]["q"] is None else unit(summary["scores"]["q"])},
            "metrics_mm": {"pass_rate": round(counts.get("VALID", 0) / population, 6),
                           **{SITE_KEYS.get(k, k): mm(means[k]["mean_m"] * 1000) if means[k]["mean_m"] is not None else None
                              for k in HOI_METRICS}},
            "metric_counts": {"gate_passed": counts.get("VALID", 0), "gate_failed": counts.get("GATE_FAILED", 0),
                              "not_delivered": counts.get("MISSING_PREDICTION", 0),
                              "notes": "Errors are means over gate passes; S is computed over the whole population."},
            "per_dataset": None, "verification": "organizer_scored",
            "source": {"kind": "official_run", "run_id": run["submission_id"], "submission_sha256": run["submission"]["sha256"],
                       "seed_set": run["seed_set"], "packed_clips": run["bundle"]["packed_clips"], "finished_at": finished,
                       "note": spec.get("note", "")},
            "paper_url": None, "code_url": None, "evaluation_date": finished[:10], "paper_display": None,
            "visualization_ids": self.visualization_ids(track, spec["method_name"]),
        }

    def from_hand(self, spec: dict, track: str, population: int) -> dict:
        _, report = self.record("hand_scores.json")
        # A row may select its record by key hash when the record's own label is
        # an internal one that must not be published; otherwise its public name
        # is the record key.
        if "record_key_sha256" in spec:
            wanted = spec["record_key_sha256"]
            matches = [k for k in report["methods"]
                       if hashlib.sha256(k.encode("utf-8")).hexdigest() == wanted]
            if len(matches) != 1:
                raise SystemExit(f"{spec['entry_id']}: record key hash matched {len(matches)} methods")
            record_method = matches[0]
        else:
            record_method = spec["report_method"]
        overall = report["methods"][record_method]["overall"]
        score = overall["score"]
        if int(score["population"]) != population:
            raise SystemExit(f"{record_method}: population {score['population']} is not {population}")
        return {
            "entry_id": spec["entry_id"], "method_id": spec["method_id"], "method_name": spec["method_name"],
            "benchmark_id": self.sources["tracks"][track]["benchmark_id"], "benchmark_version": "v1", "dataset_version": "v1",
            "evaluator_version": "v1", "protocol_version": None, "population": population,
            "scores": {"hand_score": unit(score["S"]), "a": unit(score["a"]), "q": unit(score["q"])},
            "metrics_mm": {"global_mpjpe_mm": mm(overall["mpjpe_cam_weighted_mm"]), "wrist_mpjpe_mm": mm(overall["mpjpe_rr_weighted_mm"])},
            "metric_counts": {"coverage_fraction": unit(overall["coverage"]), "coverage_unit": "hand-frame",
                              "clips_with_prediction": int(score["evaluated_clips"]), "notes": spec.get("note", "")},
            "per_dataset": None, "verification": "organizer_scored",
            "source": {"kind": "hand_reevaluation", "report": "hand_scores.json", "report_method": spec["report_method"],
                       "generated_utc": report["generated_utc"], "note": spec.get("note", "")},
            "paper_url": None, "code_url": None, "evaluation_date": report["generated_utc"][:10], "paper_display": None,
            "visualization_ids": self.visualization_ids(track, spec["method_name"]),
        }

    def from_agentic(self, spec: dict, track: str, population: int) -> dict:
        _, report = self.record("agentic_report.json")
        if track == "lite_hoi" and self.used["agentic_report.json"] != self.sources["tracks"][track]["agentic_report_sha256"]:
            raise SystemExit("Lite: unexpected Agentic baseline report")
        node = report
        for key in spec["report_key"].split("/"):
            node = node[key]
        node = node.get("summary", node)
        scored, errors = node["score_A"], node["errors_A_over_high_mm"]
        if int(node["population"]) != population:
            raise SystemExit(f"{spec['report_key']}: population {node['population']} is not {population}")
        passed = int(scored["n_high"])
        return {
            "entry_id": spec["entry_id"], "method_id": spec["method_id"], "method_name": spec["method_name"],
            "benchmark_id": self.sources["tracks"][track]["benchmark_id"], "benchmark_version": "v1", "dataset_version": "v1",
            "evaluator_version": "v1", "protocol_version": None, "population": population,
            "scores": {"S": unit(scored["S"]), "a": round(passed / population, 6), "q": unit(scored["q"])},
            "metrics_mm": {"pass_rate": round(passed / population, 6), **{SITE_KEYS.get(k, k): mm(errors[k][0]) for k in HOI_METRICS}},
            "metric_counts": {"gate_passed": passed, "not_passed": population - passed,
                              "clips_with_output": int(node["records_with_output"]),
                              "notes": "Errors are means over gate passes, placed by the method's own pose; S is computed over the 80 clips."},
            "per_dataset": None, "verification": "organizer_scored",
            "source": {"kind": "agentic_reevaluation", "report": "agentic_report.json", "report_key": spec["report_key"],
                       "semantics": "A", "generated_utc": report["generated_utc"], "note": spec.get("note", "")},
            "paper_url": None, "code_url": None, "evaluation_date": report["generated_utc"][:10], "paper_display": None,
            "visualization_ids": self.visualization_ids(track, spec["method_name"]),
        }

    def track(self, track: str) -> dict:
        described = self.sources["tracks"][track]
        makers = {"run": self.from_run, "hand": self.from_hand, "agentic": self.from_agentic}
        allowed = {"lite_hoi": {"agentic", "run"}, "stereo_hoi": {"run"}}
        specs = self.sources["rows"].get(track, [])
        if track in allowed and any(spec["kind"] not in allowed[track] for spec in specs):
            raise SystemExit(f"{track}: incompatible result source")
        entries = [makers[spec["kind"]](spec, track, int(described["population"])) for spec in specs]
        if not entries:
            raise SystemExit(f"{track}: no row")
        dates = sorted(entry["evaluation_date"] for entry in entries)
        return {"schema": SCHEMA, "benchmark_id": described["benchmark_id"], "tier": described["tier"], "population": int(described["population"]),
                "generated_by": "scripts/export_organizer_rows.py", "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                "view": {"key": "organizer", "verification": "organizer_scored", "lede": described["lede"], "updated": dates[-1]},
                "records": dict(sorted(self.used.items())), "entries": entries}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--records", type=Path, required=True, help="the organizers' records (see the module docstring)")
    parser.add_argument("--rows", type=Path, default=ROOT / "data" / "organizer" / "rows")
    args = parser.parse_args(argv)
    sources = read(ROOT / "data" / "organizer" / "sources.json")
    args.rows.mkdir(parents=True, exist_ok=True)
    for track in sources["tracks"]:
        if track == "stereo_hoi" and not sources["rows"].get(track):
            if (args.rows / f"{track}.json").exists():
                raise SystemExit(f"{track}: leaderboard file present without source rows")
            continue
        document = Exporter(args.records, sources).track(track)
        text = json.dumps(document, indent=1, ensure_ascii=False) + "\n"
        leaked = [needle for needle in INTERNAL if needle in text]
        if leaked:
            raise SystemExit(f"{track}: the rows carry an internal path ({leaked})")
        (args.rows / f"{track}.json").write_text(text, encoding="utf-8")
        print(f"{track}: {len(document['entries'])} rows, updated {document['view']['updated']}")
        for entry in document["entries"]:
            shown = entry["scores"].get("S", entry["scores"].get("hand_score"))
            print(f"  {entry['method_name']:<14} {shown:.4f}  {json.dumps(entry['metrics_mm'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
