# EgoHOIR — benchmark website

The static site of the EgoHOIR benchmark. Every file in this repository is served as it is; there is no build step to
publish it. Open `index.html` through a local web server to look at it locally (`python3 -m http.server`), not from the
file system: the pages fetch data and media over HTTP.

## Leaderboard

The leaderboard is data-driven. A page draws first from `leaderboard-data.js`, the copy embedded in it, and then replaces
it with `data/leaderboard.json` as soon as that file is read (`assets/leaderboard-loader.js`). If the file cannot be read,
the embedded copy stays. So an update of the leaderboard is a change to the data files and a push; no page is edited.

The page shows the organizer re-evaluation. The data also carries the paper-reported view; the two are ranked separately:

| View | Rows | Where they come from | Shown |
|---|---|---|---|
| Organizer re-evaluation | `data/organizer/rows/<track>.json` | written by `scripts/export_organizer_rows.py` from the organizers' evaluation records | yes |
| Paper-reported | `data/leaderboard/<track>.json` | the values the paper reports | data only |

The two views follow the same scoring rules; they can differ in rounding and, for one gate-edge case, in the pass
decision. The hand–object rows of the organizer view were scored with the public evaluator of the benchmark repository
from one bundle a method; the hand-only and agentic rows come from the organizers' re-evaluation. The paper-reported
rows hold the values printed in the paper. A row names the convention it follows where one departs from the plain rule
(a hand rule, a depth convention, a missing camera-frame position).

On the hand-only track the organizer view weighs every clip by its annotated hand frames (126,541 across the population)
and reports both MPJPE columns as means over all valid hand frames; a clip without a prediction leaves its frames in the
denominator. The paper-reported rows hold the current paper's values under the same accounting. Two rows carry a convention: CHORD e2e's
camera-frame hand position comes from the method's own output, and WiLoR delivers the hand's lateral position and a
relative depth but no camera, so its depth is converted with a focal length estimated from the video alone — no dataset
camera parameter is used.

### Updating the numbers

```bash
python3 scripts/export_organizer_rows.py --records <directory of the organizers' records>   # 1. rebuild the organizer rows
python3 scripts/build_leaderboard.py                                                      # 2. write leaderboard-data.js and data/leaderboard.json
python3 scripts/validate_leaderboard.py                                                   # 3. must end with "ALL CHECKS PASSED"
```

Then commit and push. The evaluation records are not part of this repository; `data/organizer/sources.json` says which
record feeds which row. The paper-reported rows change only when the paper's values do.

## Layout

```
index.html, leaderboard.html, benchmark.html,
submit.html, qualitative.html                      the pages (bilingual: English and Chinese)
datasets.html, downloads.html                      redirects: datasets.html leads to the toolkit's docs/datasets.md, downloads.html to it
hot3d-home*.html, hot3d-leaderboard.html,          redirects to the pages these old addresses moved to
method.html
DATA_LICENSES.md                                   what the site shows of each source dataset, and the attribution
robots.txt, sitemap.xml                            crawler policy and the canonical public pages
assets/                                             shared chrome, styles, favicon, the leaderboard loader, vendored MathJax
leaderboard-data.js                                 the embedded leaderboard payload (generated)
data/leaderboard.json                               the fetched leaderboard payload (generated)
data/leaderboard/*.json                             paper-reported rows (hand-maintained)
data/organizer/rows/*.json                          organizer re-evaluation rows (generated)
data/organizer/sources.json                         which record feeds which organizer row
data/benchmark_registry.json, data/methods.json     tracks and methods
unified_cells/, unified_control/, full_cells/,       media
method_media/, interaction_media_groups*/, paper_media/, source_media_preview/
scripts/                                            the three leaderboard scripts and the path check
```

## Addresses the organizers set

| What | Where it is written |
|---|---|
| The submission form, and whether a track is open | `data/benchmark_registry.json`, on each official track: `release_status`, `submission_enabled`, `submission_mode`, `submission_url`. Change it there and re-run the three scripts of the leaderboard; the Submit page links the form of the first official track that is open and names one |
| The public toolkit's repository | `index.html` (the Submit and GitHub buttons of the hero), `submit.html` (the toolkit commands of "Pack and submit"), `datasets.html`, and `data/benchmark_registry.json` (`prediction_spec.source`). It is `github.com/EgoHOIR/EgoHOIR` since 2026-12-11; `github.com/unilabsim/EgoHOIR` redirects there. The commands and paths the pages quote are those of the toolkit's package layout (`uv run <command>`, files under `src/egohoir_eval/`, datasets under `docs/`) |
| The homepage Submit button | `index.html`: the hero Submit button links the open submission form in `data/benchmark_registry.json` (`submission_url`); update both if the form changes |
| The paper on arXiv | `index.html`: the arXiv button of the hero (`https://arxiv.org/pdf/2612.20864`), the citation block (`eprint` 2612.20864, `primaryClass` cs.CV), and the `<head>` citation metadata / JSON-LD `ScholarlyArticle` record |

## Discovery metadata

Each public page carries a canonical URL (`https://egohoir.github.io/...`), title, meta description, Open Graph and Twitter
cards (image: `paper_media/teaser.jpg` or `method.jpg`). The homepage additionally carries Google Scholar `citation_*`
metadata and Schema.org JSON-LD (`WebSite`, `ScholarlyArticle`, `SoftwareSourceCode`). `sitemap.xml` lists the five canonical
pages; legacy redirect pages carry `noindex, follow` and a canonical link to their target. When adding a public page, add its
canonical URL and `sitemap.xml` entry too.

## Scripts

| Script | Does |
|---|---|
| `scripts/export_organizer_rows.py` | organizer rows from the organizers' records; reads `data/organizer/sources.json` |
| `scripts/build_leaderboard.py` | the payload of both copies, from the data; deterministic |
| `scripts/validate_leaderboard.py` | both copies are the build of the data; every view is well formed; no internal path is published |
| `scripts/scrub_provenance_paths.py` | reduces a provenance path under a home directory to its last two components (`--check` only reports) |

Python 3 with its standard library is enough for all of them.

The Benchmark page typesets its formulas with MathJax 3 (Apache-2.0), vendored in `assets/vendor/mathjax/`; no CDN is needed at run time.
