# Data licenses & attribution

This page documents the third-party datasets referenced by the EgoHOIR benchmark website, the attribution we use, and what we deliberately do *not* host. Third-party data is not covered by the EgoHOIR site code license; each dataset remains governed by its own terms. The license of each dataset, as its publisher states it, is listed in the toolkit repository: [`docs/datasets.md`, "Dataset sources and licenses"](https://github.com/EgoHOIR/EgoHOIR/blob/main/docs/datasets.md). The license summaries on this page are authoritative in English.

License verification for this page was carried out against the official dataset pages on 2026-12-01; the asset classes and the modification notes were last updated on 2026-12-15. Terms may change — always consult the official source before reuse.

## 1. Datasets referenced by the benchmark

### HOT3D — shown: RGB samples · GT renders · overlays

**Official entry:** [facebookresearch.github.io/hot3d](https://facebookresearch.github.io/hot3d/) · downloads via [projectaria.com](https://www.projectaria.com/datasets/hot3D/) and [Hugging Face (bop-benchmark/hot3d)](https://huggingface.co/datasets/bop-benchmark/hot3d).

**Terms (per the HOT3D Dataset License Agreement):** sequence data and annotations other than hand annotations are released under **CC BY-SA 4.0**; **hand annotations** (MANO / UmeTrack parameterizations) are released under **CC BY-NC-SA 4.0**; **3D object models** are released under CC BY-SA with an additional no-sale clause (models and derivatives may not be sold or incorporated into products for sale).

**What this site shows:** short source-RGB excerpts and derivative visualizations (GT hand–object overlays, shaded GT renders, robot-replay renders, prediction overlays) built from HOT3D sequences and annotations.

**Basis & conditions:** overlay and interaction renders combine components with different terms — sequence RGB (CC BY-SA 4.0), hand annotations (CC BY-NC-SA 4.0), object models (CC BY-SA + no-sale), and EgoHOIR's own analysis. Each render was checked component by component (including ShareAlike and NonCommercial clauses); the attribution covers every source. MANO model files themselves are *not* redistributed — only rendered output.

**Attribution:** “HOT3D © Meta Reality Labs, released under CC BY-SA 4.0 (sequence data) and CC BY-NC-SA 4.0 (hand annotations); object models CC BY-SA with no-sale clause. Renders by EgoHOIR.”

### HOI4D — shown: RGB samples · GT renders · prediction overlays

**Official entry:** [hoi4d.github.io](https://hoi4d.github.io/)

**Terms:** the dataset is released under **CC BY-NC 4.0** — sharing and adaptation are permitted for non-commercial purposes with appropriate credit.

**What this site shows:** short source-RGB excerpts of the same public release, re-encoded for the web; GT hand skeletons, hand meshes and interaction renders of those excerpts; and method-prediction overlays composited on them (object and hand meshes drawn by the evaluated methods).

**Basis & conditions:** CC BY-NC 4.0 with attribution to the HOI4D authors (Liu et al., “HOI4D: A 4D Egocentric Dataset for Category-Level Human–Object Interaction”, CVPR 2022). Non-commercial academic use only. The prediction overlays composited on the excerpts are adaptations of the excerpts.

**Attribution:** “HOI4D © the HOI4D authors, CC BY-NC 4.0.”

### H2O — shown: RGB samples

**Official entry:** [h2odataset.ethz.ch](https://h2odataset.ethz.ch/) · [github.com/taeinkwon/h2odataset](https://github.com/taeinkwon/h2odataset)

**What this site shows:** short source-RGB excerpts, re-encoded for the web.

**Attribution:** “H2O: Two-Hand and Object Datasets (© ETH Zurich). Kwon et al., 2021.” cited in the EgoHOIR paper.

### FPHA — shown: RGB samples

**Official entry:** [github.com/guiggh/hand_pose_action](https://github.com/guiggh/hand_pose_action)

**What this site shows:** short source-RGB excerpts, re-encoded for the web.

**Attribution:** “First-Person Hand Action (FPHA) dataset, © its authors. Garcia-Hernando et al., CVPR 2018.” cited in the EgoHOIR paper.

## 2. Asset classes shown on this site

| Asset class | Contains | License basis | Where |
|---|---|---|---|
| **Paper figures** (overview figure, evaluation pipeline) | diagrams, GT/prediction renders, small dataset thumbnails as composed by the paper | EgoHOIR publication materials; underlying data as above | homepage overview figure; Benchmark page |
| **Source-RGB excerpts** | original dataset imagery (HOT3D, HOI4D, H2O, FPHA) | HOT3D sequence data CC BY-SA 4.0 · HOI4D CC BY-NC 4.0 | dataset overview strips |
| **GT overlay / interaction renders** | HOT3D and HOI4D RGB with GT hand skeletons, hand meshes and object poses (HOT3D hand annotations CC BY-NC-SA, object models CC BY-SA, no-sale) | HOT3D checked per component (ShareAlike / NC; see §1) · HOI4D CC BY-NC 4.0; renders by EgoHOIR | hero carousel, qualitative viewer |
| **Method prediction overlays** | HOT3D and HOI4D RGB with the object and hand predictions of the EgoHOIR benchmark runs; the homepage viewer also shows shaded prediction renders on a neutral background | source imagery as above; predictions by the EgoHOIR benchmark evaluation | “Explore method outputs”, method cells, qualitative viewer |
| **Statistics & tables** | EgoHOIR evaluation outputs | EgoHOIR’s own results | leaderboard section |

## 3. Notes and limitations

- **No implied endorsement.** This site is an independent academic benchmark effort; Meta Reality Labs, ETH Zurich, and the HOI4D/FPHA authors neither endorse nor support it. No dataset-provider logos or trademarks are used.
- **No raw-data redistribution.** Full sequences, complete ground-truth archives, GT meshes, and body-model files are *not* downloadable from this site. Obtain them from the official channels above.
- **Modifications.** HOT3D excerpts may be rectified (fisheye→pinhole), rotated for display, cropped, re-encoded, or composited with renders. HOI4D, H2O and FPHA excerpts are re-encoded, and where a prediction overlay is shown, composited with that render.
- **Third-party model assets.** GT hand renders use the MANO/UMeTrack parameterizations that ship with the HOT3D hand annotations under CC BY-NC-SA 4.0; prediction hand renders are the evaluated methods’ own MANO-based outputs. MANO model files themselves are licensed separately by MPI and are not part of this website.
- **Site code.** Website code and evaluation visualizations are © the EgoHOIR authors. This statement does not license the third-party data shown alongside it — see the per-source terms above.

## 4. Corrections

If you believe any asset on this site is shown outside its license terms, or attribution needs correcting, please open an issue on the benchmark repository or contact the maintainers so it can be removed or fixed promptly.
