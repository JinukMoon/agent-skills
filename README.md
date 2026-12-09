# agent-skills

AI agent skills for research and everyday life.

Built for [Claude Code](https://claude.ai/code), but the core scripts are LLM-agnostic Python.

## Installation

Just tell Claude Code:

> "Install all skills from https://github.com/JinukMoon/agent-skills into my skills."

Claude Code will clone this repo and copy the skills to `~/.claude/skills/`.

Each skill's `SKILL.md` contains its own setup guide (Python dependencies, renderer selection, etc.).
On first use, each skill asks once for any personal settings it needs (paths, author info, etc.)
and stores them locally on your machine — no personal data lives in this repo.

## Available Skills

### Research

| Skill | Description |
|-------|-------------|
| [structure-visualizer](skills/research/structure-visualizer/) | Render atomic/molecular structures as publication-quality PNG (OVITO Tachyon / POV-Ray) |
| [pptx-to-pdf](skills/research/pptx-to-pdf/) | Convert PPTX to PDF by rasterizing each slide as a 7K image — renders identically on any machine regardless of installed fonts |
| [paper-reading](skills/research/paper-reading/) | Deep-read a scientific paper PDF and produce full Korean translation + critical review |
| [pre-proof](skills/research/pre-proof/) | Final proofreading / anomaly hunt for manuscripts before submission (10-pass checker) |
| [scientific-paper-coach](skills/research/scientific-paper-coach/) | Review or write scientific manuscripts against a 200+-item academic-writing checklist (distilled from an SNU scientific-writing course) — PASS/FAIL review mode + checklist-first write mode |
| [jcr-if-extract](skills/research/jcr-if-extract/) | Extract Clarivate JCR Impact Factors for a journal list, accumulate a multi-year IF database, plot long-run trends, and generate a single-file HTML report with year-over-year movers |
| [paper-figure-pptx](skills/research/paper-figure-pptx/) | Paper-figure pipeline: matplotlib draws the ink, every label becomes an editable PowerPoint text box, and PNG + fully vector SVG are regenerated from the hand-edited PPTX |
| [paper-figure-craft](skills/research/paper-figure-craft/) | How to design a Nature Catalysis-grade paper figure — panel gridding, structure renders, graphs, workflows and near-zero white space, learned from 41 hand-picked reference figures (pairs with paper-figure-pptx) |
| [pptx-formatter](skills/research/pptx-formatter/) | PPT formatter + pre-proof: fix only what you point out (animations proven untouched), plus an audit of fonts, same-level sizes, alignment, line breaks and overflow read from real PowerPoint |

### Life

| Skill | Description |
|-------|-------------|
| [snu-tennis-reserve](skills/life/snu-tennis-reserve/) | Auto-grab SNU tennis court reservations the moment they open (Monday 9:30 KST) via Playwright |
| [snu-etl-video-downloader](skills/life/snu-etl-video-downloader/) | Download SNU eTL/LCMS lecture videos by content_id (parallel, with failure detection) |
| [whisper-transcribe](skills/life/whisper-transcribe/) | Transcribe lecture videos to text with OpenAI Whisper (ffmpeg extraction + GPU pipeline, battle-tested pitfalls included) |
| [qr-code](skills/life/qr-code/) | Generate print/slide-ready QR code PNGs (860×860, high error correction, black frame) from URLs/phone/text and verify each by decoding it back |

## Examples (structure-visualizer)

### Molecules

| H2O | NH3 | CH4 | CO2 | C2H6 |
|:---:|:---:|:---:|:---:|:---:|
| ![H2O](skills/research/structure-visualizer/examples/01_H2O_transparent.png) | ![NH3](skills/research/structure-visualizer/examples/02_NH3_transparent.png) | ![CH4](skills/research/structure-visualizer/examples/03_CH4_transparent.png) | ![CO2](skills/research/structure-visualizer/examples/04_CO2_transparent.png) | ![C2H6](skills/research/structure-visualizer/examples/05_C2H6_transparent.png) |

| C2H4 | C6H6 | CH3OH | HCOOH | CH3CHO |
|:---:|:---:|:---:|:---:|:---:|
| ![C2H4](skills/research/structure-visualizer/examples/06_C2H4_transparent.png) | ![C6H6](skills/research/structure-visualizer/examples/07_C6H6_transparent.png) | ![CH3OH](skills/research/structure-visualizer/examples/08_CH3OH_transparent.png) | ![HCOOH](skills/research/structure-visualizer/examples/09_HCOOH_transparent.png) | ![CH3CHO](skills/research/structure-visualizer/examples/10_CH3CHO_transparent.png) |

### Slabs & Surfaces

| Ru55O20 / graphene | Ru309O52 / graphene |
|:---:|:---:|
| ![Ru55O20](skills/research/structure-visualizer/examples/12_Ru55O20_on_graphene.png) | ![Ru309O52](skills/research/structure-visualizer/examples/18_Ru309O52_on_graphene.png) |

| ZnO + water | Co2MnO4 + water |
|:---:|:---:|
| ![ZnO_water](skills/research/structure-visualizer/examples/15_ZnO_water_interface.png) | ![Co2MnO4_water](skills/research/structure-visualizer/examples/16_Co2MnO4_water_interface.png) |

## License

MIT
