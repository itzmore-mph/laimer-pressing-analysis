# Konrad Laimer's pressing at EURO 2024

This project compares how often Konrad Laimer pressed at UEFA EURO 2024, and how often Austria won the ball back after his pressures, with the tournament's central and defensive midfielders. It uses StatsBomb Open Data and is Project 1 of Soccermatics Pro.

**Research question:** does Laimer stand out through how often he presses, how often a regain follows, or both?

![Laimer pressed more than most midfielders, but a regain followed his pressures no more often than for the typical midfielder](figures/fig1_intensity_vs_regain_rate.png)

The coach report is [report/report.pdf](report/report.pdf): two pages and a one-page method appendix. The full analysis, including definitions, checks, limitations and a decision log, is in [laimer_pressing_analysis.ipynb](laimer_pressing_analysis.ipynb).

## Findings in brief

- **How often he presses.** He made 24.3 pressures per 90 minutes, adjusted to 50% possession. The median midfielder made 15.9. He ranks 7th of 55 midfielders, at the 89th percentile. Counting only his minutes in central midfield, he is still 7th.
- **How often a regain follows.** He made 61 pressures while the opponent had the ball, and 8 of them (13.1%) were followed by an Austria regain within 5 seconds. The median is 15.0%, which puts him 30th of 55, at the 47th percentile. The 95% Wilson interval runs from 7% to 24%, so his rate cannot be told apart from a typical midfielder's.
- **Both together.** After the possession adjustment he had 2.6 regain-associated pressures per 90, against a median of 2.1 (20th of 55). His volume makes up for a slightly below-median rate, but it does not make him stand out.
- **Team context.** Austria rank 3rd of the 24 teams for possession-adjusted pressures per 90. His midfield partner Nicolas Seiwald pressed at the same level, with 24.4 per 90 and a 15.2% regain rate.
- **Robustness.** The regain-rate conclusion holds in every check, with Laimer between the 33rd and the 47th percentile:
  - including regains that followed an opponent shot;
  - timing the regain at the start of the new possession;
  - counting all pressures in the denominator;
  - using a 270-minute threshold.

These findings come from four matches and 283 minutes. They show association, not cause: a regain after his pressure does not mean he won the ball himself.

## Method in brief

| Step | Choice | Notebook section |
|---|---|---|
| Regain | A pressure made while the opponent has the ball, followed by a new StatsBomb possession of the pressing team that is not a kick-off after a goal, with no opponent shot in between. The ball must be won within 5 s of the pressure (StatsBomb timestamp, same period). It counts as won at the pressing team's last on-ball action before its possession, such as a tackle, otherwise at the start of its possession. Non-ball events such as injury stoppages are skipped. | 8, 9 |
| Regain rate | Regain-associated pressures / pressures made while the opponent had the ball | 11 |
| Playing time | Starting XI, substitutions and red cards, measured on the match clock. Laimer's minutes per position come from tactical shifts. | 10 |
| Possession adjustment | pressures × 0.5 / opponent's share of passes, per match. This applies to all per-90 volume metrics. Teams are compared per 90 minutes, because five matches went to extra time. | 10, 11, 12 |
| Comparison group | Players whose most frequent position is central or defensive midfield, with at least 180 minutes (n = 55) | 12 |
| Uncertainty | 95% Wilson interval for the regain rate | 12 |

## Data

- **Source:** [StatsBomb Open Data](https://github.com/statsbomb/open-data), UEFA Euro 2024 (competition 55, season 282, all 51 matches). Penalty shoot-outs are excluded.
- **Access:** `mplsoccer.Sbopen`.
- **Caching:** On the first run the notebook downloads all 51 matches and saves them to `data/` as pickle files, which takes a few minutes. Later runs read the cache. `data/` is not in the repository.

Data provided by Hudl StatsBomb. Figures carry the attribution "Data: StatsBomb Open Data".

## Setup

You need Python 3.12.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Then open `laimer_pressing_analysis.ipynb` in Jupyter or VS Code and run all cells from the project root. The notebook writes the two report figures to `figures/`.

## Structure

```text
laimer_pressing_analysis.ipynb   full analysis (Sections 1-15 and decision log)
figures/                         the two report figures, written by Section 14
report/
  report.md, report.css          coach report (source)
  report.pdf                     coach report (built)
requirements.txt
```

## Building the PDF

This step needs [pandoc](https://pandoc.org/) and Google Chrome. Run it from `report/`:

```bash
pandoc report.md -s --embed-resources --css report.css -o report.html
chrome --headless=new --no-pdf-header-footer --print-to-pdf=report.pdf report.html
```

On Windows, call Chrome by its full path, for example `"C:\Program Files\Google\Chrome\Application\chrome.exe"`, and pass an absolute `file:///` URL of `report.html`.
