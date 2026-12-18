# Konrad Laimer's pressing at EURO 2024

How often did Konrad Laimer press at UEFA EURO 2024, and how often did Austria win the ball back quickly after his pressures? This project compares him with the tournament's 55 central and defensive midfielders using StatsBomb Open Data. It is Project 1 of Twelve's Soccermatics Pro course.

**Deliverable:** [report/report.pdf](report/report.pdf), a single self-contained PDF.

- **Pages 1 and 2, player analysis for a coach:** football context and starting hypothesis, Figure 1 (pressing volume against quick-regain rate for the 55 midfielders), the verdict on each hypothesis, Figure 2 (pitch map of where he pressed) and three practical implications.
- **Pages 3 and 4, appendix:** short definitions, Laimer against the comparison group, match-by-match, position and pitch-third tables, the eight pressures followed by a quick regain, and Austria's team pressing.

The method, validation, sensitivity checks, uncertainty interval and limitations are documented in the notebook, not in the PDF.

![Laimer against the 55 midfielders: pressing volume against quick-regain rate](figures/fig1_volume_vs_regain_rate.png)

## Findings in brief

- **Pressing volume.** 24.3 pressures per 90 minutes, adjusted to 50% possession, against a midfield median of 15.9: 7th of 55. Still 7th counting only his central-midfield minutes.
- **Quick-regain rate.** 8 of his 61 pressures made while the opponent had the ball (13.1%) were followed by an Austria regain within 5 seconds, against a median of 15.0% (30th of 55). The 95% Wilson interval (6.8% to 23.8%) includes the median, so his rate cannot be told apart from a typical midfielder's. That does not mean the two are equal.
- **Team context.** Austria were 3rd of 24 teams for adjusted pressing volume. Nicolas Seiwald pressed as much as Laimer (24.4 per 90) with a similar rate (15.2%).
- **Zones.** 4 of his 8 pressures followed by a quick regain were in Austria's defensive third (4 of 13 there, against 1 of 14 in the attacking third). The numbers are small, and four of the eight came in one 37-minute spell on the right wing against France.

These findings come from four matches and 283 minutes. They show association, not cause: a regain after his pressure is a team outcome, not a ball he necessarily won himself.

## Status

| | |
|---|---|
| **Implemented and validated** | Data loading and caching, pressure and regain detection with hand-checked sequences, playing time and possession adjustment, benchmarking against the 55 midfielders and 24 teams, sensitivity checks, Wilson interval, all report figures and tables, PDF build. |
| **Not implemented (out of scope)** | A role-adjusted comparison group, a possession-time (instead of pass-share) adjustment, and the video follow-up suggested in the report (whether his advanced pressures forced long balls or rushed decisions without an immediate regain). |

## Method in brief

| Step | Choice |
|---|---|
| Regain | A pressure made while the opponent has the ball is *regain-associated* if the next possession is the pressing team's (not a kick-off after a goal), the opponent does not shoot in between, and the ball is won within 5 s of the pressure. The ball counts as won at the pressing team's last on-ball action before its possession, otherwise at the start of that possession. |
| Regain rate | Regain-associated pressures / pressures made while the opponent had the ball. |
| Possession adjustment | Per match: pressures × 0.5 / opponent's share of passes. Teams are compared per 90 minutes because five matches went to extra time. |
| Playing time | Starting XI, substitutions and red cards on the match clock; minutes per position from tactical shifts. |
| Comparison group | Most frequent position is central or defensive midfield, at least 180 minutes (n = 55). |
| Uncertainty | 95% Wilson interval for the regain rate; sensitivity checks for the regain definition, the denominator, a 270-minute threshold and his central-midfield minutes. |

The notebook's decision log lists every choice, the alternatives and the reasons.

## Data

- **Source:** [StatsBomb Open Data](https://github.com/statsbomb/open-data), UEFA Euro 2024 (competition 55, season 282, all 51 matches). Penalty shoot-outs are excluded.
- **Access:** `mplsoccer.Sbopen`.
- **Caching:** the first run downloads all 51 matches and saves them to `data/` as pickle files. Later runs read the cache. `data/` is not in the repository.
- **Leakage and validation:** this is a descriptive analysis with no predictive model, so there is no train/test leakage. Validation consists of hand-read event sequences, tournament-wide consistency checks and sensitivity analyses (notebook Sections 9 and 12).

Data provided by Hudl StatsBomb. Every figure carries the attribution.

## Setup

You need Python 3.12.

```bash
python -m venv .venv            # or: uv venv --python 3.12 .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt # or: uv pip install -r requirements.txt
```

## Reproducing the report

1. Run all cells of `laimer_pressing_analysis.ipynb` from the project root (Jupyter or VS Code). Section 14 writes the three figures to `figures/` and the tables to `report/tables/`.
2. Build the PDF. This needs [pandoc](https://pandoc.org/) and Google Chrome:

   ```bash
   python report/build_report.py
   ```

   The script inserts the tables into `report/report.md`, converts it to HTML with pandoc and prints it to `report/report.pdf` with headless Chrome. Set the `PANDOC` or `CHROME` environment variables if either program is not on the default path.

The numbers in the appendix tables come straight from the notebook. The numbers in the report text were checked against the notebook state.

The figures and the report use Avenir Next, which ships with macOS. On other systems the figures fall back to Arial and the report to Helvetica Neue or Arial, so line breaks may differ slightly.

## Structure

```text
laimer_pressing_analysis.ipynb   full analysis (Sections 1-15 and decision log)
figures/
  fig1_volume_vs_regain_rate.png report Figure 1: volume against regain rate for the 55 midfielders
  fig2_pressure_map.png          report Figure 2: where he pressed (61 eligible pressures)
  figA1_team_pressing.png        appendix Figure A1: team pressing volume, 24 teams
report/
  report.md, report.css          report source
  tables/                        tables written by the notebook (the appendix uses five of them)
  build_report.py                builds report.pdf
  report.pdf                     the submission
requirements.txt
```
