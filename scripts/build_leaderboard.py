#!/usr/bin/env python3
"""Deterministic site-data build for the EgoHOIR benchmark portal.

Reads
  data/benchmark_registry.json, data/methods.json
  data/leaderboard/*.json          the paper-reported rows (hand-maintained)
  data/organizer/rows/*.json       the organizer re-evaluation rows (written by scripts/export_organizer_rows.py)
and writes the same payload twice:
  leaderboard-data.js              window.LEADERBOARD_DATA — the copy embedded in the pages, so they render at once
  data/leaderboard.json            the copy the pages fetch at run time (assets/leaderboard-loader.js)

So a leaderboard update is a change to the data files and a re-run of this script; no page is edited.  The build is
deterministic: the same data give the same bytes, which scripts/validate_leaderboard.py checks.

Each track carries one row set a source ("view"): `paper` (the rows the paper reports) and, where the organizers have
re-evaluated, `organizer`.  The views are ranked separately — they do not share an accounting — and `rows` is the row
set of the track's default view, for the pages that only need one.

Run:  python3 scripts/build_leaderboard.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT_JS = ROOT / "leaderboard-data.js"
OUT_JSON = DATA / "leaderboard.json"
SCHEMA = "egohoir.presentation.leaderboard.v3"

TRACKS = [
    ("native_hand", "official", 522),
    ("native_hoi", "official", 522),
    ("diagnostic_og", "diagnostic", 522),
    ("exploratory_agentic", "exploratory", 80),
]
# The paper view's lede, as the pages stated it.
PAPER_LEDE = {
    "native_hand": {"en": "Paper-reported results on the fixed 522-clip population.", "zh": "论文报告的结果，固定 522 片段总体。"},
    "native_hoi": {"en": "Paper-reported results on the fixed 522-clip population.", "zh": "论文报告的结果，固定 522 片段总体。"},
    "diagnostic_og": {"en": "Paper-reported results of the object-grounded diagnostic condition.", "zh": "论文报告的物体接地诊断条件结果。"},
    "exploratory_agentic": {"en": "Paper-reported exploratory probe on an 80-clip subset — not a submission track.",
                            "zh": "论文报告的探索性结果，80 片段子集，不作为提交赛道。"},
}
VIEWS = (("organizer", "organizer_scored", DATA / "organizer" / "rows"), ("paper", "paper_reported", DATA / "leaderboard"))

# Presentation column order per track (subset of entry fields; no invented data).
TRACK_COLUMNS = {
    "native_hand": [
        {"key": "method_name", "label": "Method"},
        {"key": "coverage", "label": "Coverage ↑", "fmt": "pct"},
        {"key": "global_mpjpe_mm", "label": "Global MPJPE ↓", "fmt": "mm"},
        {"key": "wrist_mpjpe_mm", "label": "Wrist MPJPE ↓", "fmt": "mm"},
        {"key": "hand_score", "label": "Hand Score ↑", "fmt": "score2"},
        {"key": "runtime_clips_per_hour", "label": "Clips/hour ↑", "fmt": "rate"},
    ],
    "native_hoi": [
        {"key": "method_name", "label": "Method"},
        {"key": "pass_rate", "label": "Pass ↑", "fmt": "pct"},
        {"key": "D_N", "label": "D_N ↓", "fmt": "mm"},
        {"key": "D_V", "label": "D_V ↓", "fmt": "mm"},
        {"key": "D_L", "label": "D_L ↓", "fmt": "mm"},
        {"key": "D_HO,V", "label": "D_HO,V ↓", "fmt": "mm"},
        {"key": "D_HO,L", "label": "D_HO,L ↓", "fmt": "mm"},
        {"key": "q", "label": "q ↑", "fmt": "score3"},
        {"key": "S", "label": "S ↑", "fmt": "score3"},
        {"key": "runtime_clips_per_hour", "label": "Clips/hour ↑", "fmt": "rate"},
    ],
    "diagnostic_og": "native_hoi",
    "exploratory_agentic": [
        {"key": "method_name", "label": "Method"},
        {"key": "pass_rate", "label": "Pass ↑", "fmt": "pct"},
        {"key": "D_N", "label": "D_N ↓", "fmt": "mm"},
        {"key": "D_V", "label": "D_V ↓", "fmt": "mm"},
        {"key": "D_L", "label": "D_L ↓", "fmt": "mm"},
        {"key": "D_HO,V", "label": "D_HO,V ↓", "fmt": "mm"},
        {"key": "D_HO,L", "label": "D_HO,L ↓", "fmt": "mm"},
        {"key": "S", "label": "S ↑", "fmt": "score3"},
        {"key": "runtime_clips_per_hour", "label": "Clips/hour ↑", "fmt": "rate"},
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def presentation_row(entry: dict, track: str, runtime_by_method: dict) -> dict:
    """Flatten an entry into the display row; missing values stay null."""
    scores = entry.get("scores") or {}
    metrics = entry.get("metrics_mm") or {}
    source = entry.get("source") or {}
    row = {
        "method_id": entry.get("method_id"),
        "method_name": entry.get("method_name"),
        "entry_id": entry.get("entry_id"),
        "verification": entry.get("verification"),
        "evaluator_version": entry.get("evaluator_version"),
        "evaluation_date": entry.get("evaluation_date"),
        "runtime_clips_per_hour": runtime_by_method.get(entry.get("method_id")),
        "note": source.get("note") or None,
        "visualization_ids": entry.get("visualization_ids") or [],
        "population": entry.get("population"),
    }
    if track == "native_hand":
        counts = entry.get("metric_counts") or {}
        row["coverage"] = counts.get("coverage_fraction")
        row["coverage_unit"] = counts.get("coverage_unit")
        row["clips_with_prediction"] = counts.get("clips_with_prediction")
        row["global_mpjpe_mm"] = metrics.get("global_mpjpe_mm")
        row["wrist_mpjpe_mm"] = metrics.get("wrist_mpjpe_mm")
        row["hand_score"] = scores.get("hand_score")
        row["leader_key"] = "hand_score"
    else:
        row["pass_rate"] = metrics.get("pass_rate")
        for k in ("D_N", "D_V", "D_L", "D_HO,V", "D_HO,L"):
            row[k] = metrics.get(k)
        row["q"] = scores.get("q")
        row["S"] = scores.get("S")
        row["leader_key"] = "S"
        counts = entry.get("metric_counts") or {}
        row["gate_passed"] = counts.get("gate_passed")
        row["gate_failed"] = counts.get("gate_failed")
    row["a"] = scores.get("a")
    return row


def ranked(rows: list) -> list:
    """Rank by the headline score, descending; nulls last with a stable name tiebreak."""
    key = rows[0]["leader_key"] if rows else None
    order = sorted(enumerate(rows), key=lambda t: (-(t[1].get(key) if key and t[1].get(key) is not None else -1), t[1]["method_name"]))
    return [dict(row, rank=position) for position, (_, row) in enumerate(order, start=1)]


def build() -> dict:
    registry = load(DATA / "benchmark_registry.json")
    methods = load(DATA / "methods.json")
    runtime_by_method = {m["method_id"]: m.get("runtime_clips_per_hour") for m in methods["methods"]}
    payload = {
        "schema": SCHEMA,
        "generated_by": "scripts/build_leaderboard.py",
        "source": "data/leaderboard/*.json (paper-reported) and data/organizer/rows/*.json (organizer re-evaluation)",
        "population": 522,
        "registry": registry["benchmarks"],
        "methods": methods["methods"],
        "tracks": {},
    }
    for track, tier, population in TRACKS:
        views = {}
        for key, verification, folder in VIEWS:
            path = folder / f"{track}.json"
            if not path.is_file():
                continue
            document = load(path)
            if document.get("verification", verification) != verification or document.get("tier", tier) != tier:
                sys.exit(f"{path}: not a {verification} document of the {tier} tier")
            if int(document["population"]) != population:
                sys.exit(f"{path}: population {document['population']} is not {population}")
            for entry in document["entries"]:
                if entry.get("verification", verification) != verification:
                    sys.exit(f"{path}: {entry.get('entry_id')} is a {entry.get('verification')} row inside a {verification} document")
            body = {"key": key, "verification": verification, "lede": document.get("view", {}).get("lede") or PAPER_LEDE[track],
                    "rows": ranked([presentation_row(e, track, runtime_by_method) for e in document["entries"]])}
            if document.get("view", {}).get("updated"):
                body["updated"] = document["view"]["updated"]
            views[key] = body
        if "paper" not in views:
            sys.exit(f"{track}: no paper-reported rows")
        default = "organizer" if "organizer" in views else "paper"
        columns = TRACK_COLUMNS[track]
        if isinstance(columns, str):
            columns = TRACK_COLUMNS[columns]
        notes = load(DATA / "leaderboard" / f"{track}.json")
        payload["tracks"][track] = {
            "benchmark_id": notes["benchmark_id"],
            "tier": tier,
            "population": population,
            "columns": columns,
            "views": views,
            "default_view": default,
            "rows": views[default]["rows"],
            "notes": notes.get("notes"),
            "notes_cn": notes.get("notes_cn"),
        }
    for row in payload["tracks"]["native_hand"]["views"].values():
        for entry in row["rows"]:
            if "passed" in entry or "failed" in entry:
                sys.exit("derived clip counts must not re-enter hand rows")
    return payload


def document(payload: dict) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=1)


def render_js(payload: dict) -> str:
    return ("/* Generated by scripts/build_leaderboard.py — do not edit by hand.\n"
            "   Regenerate: python3 scripts/build_leaderboard.py\n"
            "   Source of truth: data/benchmark_registry.json, data/methods.json, data/leaderboard/*.json,\n"
            "   data/organizer/rows/*.json.  The pages refresh from data/leaderboard.json, the same payload. */\n"
            "window.LEADERBOARD_DATA = " + document(payload) + ";\n")


def render_json(payload: dict) -> str:
    return document(payload) + "\n"


def write(payload: dict) -> None:
    OUT_JS.write_text(render_js(payload), encoding="utf-8")
    OUT_JSON.write_text(render_json(payload), encoding="utf-8")


def main() -> int:
    payload = build()
    write(payload)
    print(f"wrote {OUT_JS.relative_to(ROOT)} and {OUT_JSON.relative_to(ROOT)}")
    for track, body in payload["tracks"].items():
        shown = ", ".join(f"{key}={len(view['rows'])}" for key, view in body["views"].items())
        print(f"  {track}: {shown} (default {body['default_view']}), tier={body['tier']}, population={body['population']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
