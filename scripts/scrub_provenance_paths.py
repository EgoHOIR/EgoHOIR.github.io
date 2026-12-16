#!/usr/bin/env python3
"""Take internal file paths out of the site's provenance strings.

    python3 scripts/scrub_provenance_paths.py [--check]

The viewer pages under unified_cells/ embed, for every mesh they show, where the organizers' file came from (a path under
their home directory, with its size and sha256), and interaction_media_groups/retarget_ego_manifest.json embeds the output
packs of the retargeting runs.  No page reads a path: the viewers load their meshes from relative URLs of this site.  The
paths are replaced by their last two components, which keeps the file name and the clip it belongs to and drops every
directory above them.  Size and sha256 stay, so the provenance is still checkable.

--check only reports: the exit code is 1 when an internal path is left, which is what scripts/validate_leaderboard.py runs.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT = {".html", ".js", ".json", ".md", ".txt", ".svg", ".css", ".webmanifest"}
INTERNAL = re.compile(r'"/home/[^"]*"')          # a JSON string that is an absolute path under a home directory


def last_two(path: str) -> str:
    parts = [part for part in path.strip("/").split("/") if part]
    return "/".join(parts[-2:])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="report only; exit 1 when a path is left")
    args = parser.parse_args(argv)
    left = 0
    for path in sorted(p for p in ROOT.rglob("*") if p.is_file() and p.suffix in TEXT and ".git" not in p.parts and "scripts" not in p.parts):
        text = original = path.read_text(encoding="utf-8")
        found = INTERNAL.findall(text)
        if not found:
            continue
        for absolute in sorted(set(found), key=len, reverse=True):
            text = text.replace(absolute, '"' + last_two(absolute[1:-1]) + '"')
        if args.check:
            left += len(found)
            print(f"  internal path left in {path.relative_to(ROOT)}: {len(found)}")
        else:
            path.write_text(text, encoding="utf-8")
            print(f"  {path.relative_to(ROOT)}: {len(found)} paths reduced to their last two components")
    if not args.check:
        return 0
    print("no internal path under a home directory is published" if not left else f"{left} internal paths are still published")
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
