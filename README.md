# Konrad Laimer's pressing at EURO 2024

This project compares how often Konrad Laimer pressed at UEFA EURO 2024, and how often Austria won the ball back after his pressures, with the tournament's central and defensive midfielders. It uses StatsBomb Open Data and is Project 1 of Soccermatics Pro.

**Research question:** does Laimer stand out through how often he presses, how often a regain follows, or both?

![Laimer pressed more than most midfielders, but his pressures were followed by a regain about as often as the average midfielder's](figures/ref_fig1_intensity_vs_regain_rate.png)

The coach report is [report/report.pdf](report/report.pdf): two pages and a one-page method appendix. The full analysis, including definitions, checks, limitations and a decision log, is in [laimer_pressing_analysis.ipynb](laimer_pressing_analysis.ipynb).

## Findings in brief

- **How often he presses.** He made 24.3 pressures per 90 minutes, adjusted to 50% possession. The median midfielder made 15.9. He ranks 7th of 55 midfielders, at the 89th percentile.
- **How often a regain follows.** 16.9% of his pressures were followed by an Austria regain within 5 seconds, against a median of 16.4%. That puts him 25th of 55. The 95% interval runs from 8% to 26%, so his rate is average, not exceptional.
- **Both together.** He had 3.8 regain-associated pressures per 90, against a median of 2.5. This comes from his volume, not from a higher success rate.
- **Team context.** Austria had the 5th most possession-adjusted pressures per match of the 24 teams. His midfield partner Nicolas Seiwald pressed at the same level, with 24.4 per 90 and a 17.3% regain rate.
- **Robustness.** The conclusions hold in two checks:
  - With at least 270 minutes instead of 180, he is at the 91st percentile for intensity and the 53rd for regain rate.
  - Without regains that followed an opponent's shot, his rate is 14.1% against a median of 14.0%.

These findings come from four matches and 283 minutes. They show association, not cause: a regain after his pressure does not mean he won the ball himself.

## Method in brief

| Step | Choice | Notebook section |
|---|---|---|
| Regain | A pressure made while the opponent has the ball is followed within 5 s by a new StatsBomb possession of the pressing team. Kick-offs after a goal are excluded. The regain is timed at the action that ended the opponent's possession, such as a tackle, otherwise at the start of the new possession. | 8, 9 |
| Playing time | Starting XI, substitutions and red cards, measured on the match clock. | 10 |
| Possession adjustment | pressures × 0.5 / opponent's share of passes, per match | 10 |
| Comparison group | Players whose most frequent position is central or defensive midfield, with at least 180 minutes (n = 55) | 12 |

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
