# Konrad Laimer's pressing at EURO 2024

**A player analysis written for a coach.** Does Austria's midfielder stand out by how often he presses, by how often Austria win the ball back afterwards, or both? This project uses StatsBomb Open Data to compare him with the 55 central and defensive midfielders at UEFA EURO 2024.

**[Read the report (PDF, 2 pages plus a 2-page appendix)](report/report.pdf)** · [Analysis notebook](laimer_pressing_analysis.ipynb) · [Data: StatsBomb Open Data](https://github.com/statsbomb/open-data)

Moritz Philipp Haaf · Project 1 of Twelve's Soccermatics Pro course

## The answer: top-tier pressing volume, typical regain rate

| | Laimer | Median of 55 midfielders | Laimer's rank |
|---|---:|---:|---:|
| Pressures per 90, adjusted to 50% possession | **24.3** | 15.9 | 7th |
| Quick-regain rate (team regain within 5 s of his pressure) | **13.1%** (8 of 61) | 15.0% | 30th |
| Pressures followed by a quick regain, per 90, adjusted | 2.6 | 2.1 | 20th |

Austria ranked 3rd of 24 teams for adjusted pressing volume, behind only Croatia and Spain. Sample: 4 matches, 283 minutes.

![Laimer against the 55 midfielders: pressing volume against quick-regain rate](figures/fig1_volume_vs_regain_rate.png)

## Hypotheses and verdicts

I stated the hypotheses before the analysis, each with the result that would contradict it.

| | Hypothesis | Contradicted if | Result | Verdict |
|---|---|---|---|---|
| **H1** Volume | Top quarter of the 55 midfielders for adjusted pressures per 90 | Below the 75th percentile | 7th of 55 (89th percentile), still 7th with only his central-midfield minutes | Supported |
| **H2** Regain rate | Middle half for quick-regain rate | Top or bottom quarter | 47th percentile; the 95% Wilson interval (6.8% to 23.8%) includes the median | Not contradicted |
| **H3** Team context | Austria in the top quarter of teams, Laimer in the top half of his squad | Austria outside the top six, or Laimer in the bottom half of Austria's outfield players with 180+ minutes | Austria 3rd of 24; Laimer 3rd of 12, with Nicolas Seiwald (24.4 per 90, 15.2%) pressing just as much | Supported |

H2 is not contradicted, but that does not show his rate equals a typical midfielder's: four matches cannot separate them. One regain more or fewer moves his rate by 1.6 percentage points.

## Where he pressed

![Pitch map of Laimer's 61 pressures made while the opponent had the ball](figures/fig2_pressure_map.png)

Most of his pressing was in midfield. As a right winger or number 10 he pressed higher up the pitch, with one quick regain from 14 attacking-third pressures. Half of the eight quick regains followed pressures in Austria's defensive third (4 of 13). That split looks striking, but midfielders overall regain at a similar rate in every third (13% to 15%), and four of the eight came in one 37-minute spell on the right wing against France. It is a lead for video analysis, not a pattern.

## What it means for the coach

1. **Pick him for workload, not hit rate.** He presses at a volume few midfielders reach; regains follow at a normal rate per pressure.
2. **Judge him as part of a pair.** With Seiwald he gave Austria two high-volume pressers inside Ralf Rangnick's pressing system.
3. **Use video for what event data misses.** Did his high pressures from the right wing force long balls or rushed decisions without an immediate regain? The report appendix lists the eight regains with match clock times.

## Method

| Step | Choice |
|---|---|
| Pressure | StatsBomb *Pressure* event: a player closes down an opponent who is receiving, carrying or releasing the ball. It need not win the ball. |
| Quick regain | After a pressure made while the opponent has the ball, the pressing team wins the ball within 5 s and starts the next possession (not a kick-off after a goal), with no opponent shot in between. The ball counts as won at the pressing team's last on-ball action before that possession, otherwise at the possession's start. |
| Quick-regain rate | Pressures followed by a quick regain / pressures made while the opponent had the ball. |
| Possession adjustment | Per match: pressures × 0.5 / opponent's share of passes. Teams are compared per 90 minutes of match time because five matches went to extra time. |
| Playing time | Starting XI, substitutions and red cards on the match clock; minutes per position from tactical shifts. |
| Comparison group | Most frequent position is central or defensive midfield, at least 180 minutes (n = 55). |

The notebook's decision log lists every choice, the alternatives considered and the reasons.

### Validation

There is no predictive model, so there is no train/test split or leakage risk. The analysis is checked in four ways:

- **Hand-read event sequences** confirm that the regain rule labels real passages of play correctly (notebook Section 9).
- **Tournament-wide checks of the rule:** no regain is timed on a non-ball event or before its pressure, and the regained possessions start mostly in open play.
- **Uncertainty:** a 95% Wilson interval for his regain rate.
- **Sensitivity analysis** (Section 12): across four versions of the regain rule (including regains after an opponent shot, timing the regain at the start of the possession, counting all pressures in the denominator) he stays between the 33rd and 47th percentile. A 270-minute threshold and his central-midfield minutes alone leave the conclusions unchanged.

### Limitations

- **Small sample:** four matches and 283 minutes.
- **Association, not cause:** a regain after his pressure is a team outcome. Laimer himself made the ball-winning action in four of the eight.
- **Event data only:** pressures that force a back pass or a long ball without a regain are not rewarded, and off-ball positioning is not visible.
- **Regain rule:** results depend on the rule's details and on StatsBomb's possession definition. Pressures that make the opponent put the ball out are undercounted, because the regain is then timed at the restart.
- **Independence:** the interval treats pressures as independent. His 61 pressures fall in 54 opponent possessions, so the real uncertainty is somewhat larger.
- **Approximations:** possession is estimated from pass share, and first-half added time is not counted in the minutes.

## Status

| | |
|---|---|
| **Implemented and validated** | Data loading and caching, pressure and regain detection with hand-checked sequences, playing time and possession adjustment, benchmarking against the 55 midfielders and 24 teams, sensitivity checks, Wilson interval, report figures and tables, PDF build. |
| **Not implemented (out of scope)** | A role-adjusted comparison group, a possession-time (instead of pass-share) adjustment, and the video follow-up suggested in the report. |

## What this project shows

- Turning a coach's question into testable hypotheses with stated rejection criteria, set before looking at the results.
- Building a custom metric from raw event data (the quick-regain rule) and validating it by reading the underlying sequences.
- Fair comparison: per-90 and possession adjustment, a position-based peer group, team context and an explicit uncertainty interval.
- Communicating to a non-technical reader: a two-page report with a clear verdict, practical implications and honest caveats, built reproducibly from the notebook's outputs.

## Reproduce

Requires Python 3.12. To build the PDF you also need [pandoc](https://pandoc.org/) and Google Chrome.

```bash
git clone https://github.com/itzmore-mph/laimer-pressing-analysis.git
cd laimer-pressing-analysis
python -m venv .venv               # or: uv venv --python 3.12 .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt    # or: uv pip install -r requirements.txt
```

1. **Run the analysis.** Run all cells of `laimer_pressing_analysis.ipynb` from the project root. The first run downloads all 51 matches through `mplsoccer.Sbopen` and caches them as pickle files in `data/` (not in the repository); later runs read the cache. Section 14 writes the figures to `figures/` and the tables to `report/tables/`.
2. **Build the report.**

   ```bash
   python report/build_report.py
   ```

   The script inserts the notebook's tables into `report/report.md`, converts it to HTML with pandoc and prints `report/report.pdf` with headless Chrome. Set the `PANDOC` or `CHROME` environment variables if either program is not found.

The appendix tables come straight from the notebook; the numbers in the report text were checked against it. The figures and report use Avenir Next (bundled with macOS); other systems fall back to Arial or Helvetica Neue, so line breaks may differ slightly.

## Repository structure

```text
laimer_pressing_analysis.ipynb    full analysis: Sections 1-15 and decision log
figures/
  fig1_volume_vs_regain_rate.png  Figure 1: volume against regain rate, 55 midfielders
  fig2_pressure_map.png           Figure 2: where he pressed (61 pressures in opponent possession)
  figA1_team_pressing.png         Appendix figure: team pressing volume, 24 teams
report/
  report.md, report.css           report source and styling
  tables/                         tables written by the notebook
  build_report.py                 builds report.pdf
  report.pdf                      the deliverable
requirements.txt                  pinned dependencies
```

## Data and attribution

[StatsBomb Open Data](https://github.com/statsbomb/open-data), UEFA Euro 2024 (competition 55, season 282, all 51 matches; penalty shoot-outs excluded). Data provided by Hudl StatsBomb; every figure carries the attribution. Use of the data is subject to the StatsBomb Open Data terms. Figures made with [mplsoccer](https://github.com/andrewRowlinson/mplsoccer) and Matplotlib.
