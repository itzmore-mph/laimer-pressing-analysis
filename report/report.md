---
title: "Konrad Laimer at EURO 2024: a lot of pressing, a typical regain rate"
---

<p class="byline">Moritz Philipp Haaf · Soccermatics Pro, Project 1 · Coach report<br>Data: StatsBomb Open Data, UEFA EURO 2024 · Full analysis: <a href="https://github.com/itzmore-mph/laimer-pressing-analysis">GitHub repository</a> · <a href="https://github.com/itzmore-mph/laimer-pressing-analysis/blob/main/laimer_pressing_analysis.ipynb">notebook</a></p>

::: summary
**In short.** Laimer pressed more often than almost 90% of the central and defensive midfielders at EURO 2024. Austria won the ball back after his pressures no more often than after a typical midfielder's. What he brought was pressing volume, and in Austria that volume was shared with Nicolas Seiwald in a team built to press.
:::

## The question

Under Ralf Rangnick, Austria pressed as a team, and Konrad Laimer is one of the players most associated with that style. **Does Laimer stand out through how often he presses, through how often his pressing is followed by Austria winning the ball back, or both?**

I expected the first but not the second. He is compared with the 55 central and defensive midfielders who played at least 180 minutes, using two measures:

- **Pressing volume:** pressures per 90 minutes, adjusted to a match in which both teams have the ball half of the time, because a player can only press when the opponent has the ball.
- **Regain rate:** the share of his pressures, made while the opponent had the ball, after which Austria won it back within five seconds. This shows what followed a pressure, not that the pressure caused it.

## What the data shows

1. **High volume, as expected.** He made 24 pressures per 90 minutes, against 16 for the typical midfielder. Only six of the other 54 pressed more. He pressed just as much when only his minutes in central midfield are counted.
2. **A typical regain rate, as expected.** Austria won the ball back within five seconds after 13% of his pressures (8 of 61), against 15% for the typical midfielder. With so few pressures, this gap is too small to call him better or worse.
3. **A pressing team, not a lone presser.** Austria were the third most intense pressing team of the 24, and his midfield partner Nicolas Seiwald pressed just as much.

Both expectations held: Laimer stands out for how often he presses, not for how often a regain follows.

::: fig
![](../figures/fig1_intensity_vs_regain_rate.png){width=88%}

<p class="caption">Figure 1. Each dot is one of the 55 central and defensive midfielders with at least 180 minutes. Across: pressures per 90 minutes, adjusted for opponent possession. Up: share of the pressures made while the opponent had the ball that were followed by a regain for the player's team within five seconds. Dashed lines: medians, the typical midfielder.</p>
:::

In **Figure 1**, Laimer is far to the right, just below the typical midfielder's line. Seiwald is almost on top of him, so Austria's two central midfielders pressed at the same rate with a similar outcome. Because Laimer pressed so often, he was still involved in slightly more regains per 90 minutes than the typical midfielder, but not enough to stand out.

::: fig
![](../figures/fig2_laimer_pressure_map.png){width=90%}

<p class="caption">Figure 2. All 71 of Laimer's pressures, with Austria attacking from left to right. Blue: followed by an Austria regain within five seconds. Open circles: Austria still had the ball, so there was nothing to win back.</p>
:::

**Figure 2** shows where he pressed. A quarter of his pressures came in the attacking third, more than is typical for a midfielder, and most of those came while he played on the right wing. Only one of these 18 high pressures was followed by a quick regain. Half of the regains after his pressures (4 of 8) came from pressing deep in Austria's own third.

**When he pressed.** Little of his pressing was counterpressing, meaning within five seconds of Austria losing the ball. Only 14% of his pressures were counterpressing, against 20% for the typical midfielder, and only seven of the other 54 had a lower share. For a Rangnick midfielder, that is surprising.

## What this means for a coach

- **In these four matches, his value was pressing volume.** He kept up one of the highest pressing rates of any midfielder at the tournament, also in central midfield. His pressures were not followed by a regain more often than usual, so his extra regains came from pressing more.
- **The numbers belong to a system.** He pressed this much in a team that pressed as a unit, next to a partner who pressed just as much. These data cannot tell whether that volume would carry over to a team that defends deeper.
- **A question for video.** Only one of his 18 pressures in the attacking third was followed by a quick regain. Video could show whether those pressures forced long balls or mistakes that event data does not record.

These findings describe four matches and 283 minutes, and they show association, not cause.

<div class="page-break"></div>

## Appendix: method

**Data and code.** StatsBomb Open Data, UEFA EURO 2024, all 51 matches, penalty shoot-outs excluded. The full analysis, with every check and a decision log, is in [laimer_pressing_analysis.ipynb](https://github.com/itzmore-mph/laimer-pressing-analysis/blob/main/laimer_pressing_analysis.ipynb) ([github.com/itzmore-mph/laimer-pressing-analysis](https://github.com/itzmore-mph/laimer-pressing-analysis)).

**Hypotheses.** Each one has a threshold, set out in the notebook (Section 1), that would contradict it.

| | Hypothesis | Result | Verdict |
|---|------|------|--|
| H1 Intensity | Top quarter of midfielders in adjusted pressures per 90 | 24.3 per 90, 7th of 55 (89th percentile) | Supported |
| H2 Effectiveness | Regain rate between the 25th and 75th percentile | 13.1% against a median of 15.0%, 30th of 55 (47th percentile) | Not contradicted |
| H3 Team context | Austria in the top six of 24 teams; Laimer in the top half of Austria's outfield players with at least 180 minutes | Austria 3rd; Laimer 3rd of 12, level with Seiwald | Supported |

**Metrics.**

- *Adjusted pressures per 90:* for each match, pressures × 0.5 / the opponent's share of passes. These are summed, divided by minutes played and multiplied by 90. Minutes come from line-ups, substitutions and red cards. Regain-associated pressures per 90 use the same adjustment. Teams are compared per 90 minutes because five matches went to extra time.
- *Regain rate:* regain-associated pressures divided by the pressures made while the opponent had the ball. 10 of Laimer's 71 pressures came while Austria still had the ball.
- *Regain-associated pressures* count pressures, not balls won. Austria had 103 of them but won the ball back 76 times.
- *Comparison group:* players whose most frequent position is central or defensive midfield, with at least 180 minutes (55 players).

**Regain rule.** A pressure counts as regain-associated when three conditions hold:

- The next possession belongs to the pressing team and is not a kick-off after a goal.
- The opponent did not shoot in between.
- The ball is won at most 5 seconds after the pressure (StatsBomb timestamps, same period).

The ball counts as won at the pressing team's last on-ball action before its possession starts, for example a tackle that puts the ball out. If there is none, it counts as won when the possession starts. Non-ball events such as injury stoppages are skipped. The rule was checked by hand on event sequences.

**Robustness.** H2 holds in every check:

- including regains after an opponent shot: 47th percentile;
- counting all pressures in the denominator: 38th percentile;
- a 270-minute threshold: 41st percentile, and H1 at the 91st percentile.

With only his 178.5 central-midfield minutes, Laimer has 24.3 adjusted pressures per 90 (still 7th) and a regain rate of 4 of 38 (29th percentile). The other midfielders keep all their minutes, so this check is not fully role-adjusted.

**Uncertainty (H2).** The 95% Wilson interval for his regain rate runs from 7% to 24%. It contains the median, so his rate cannot be separated from a typical midfielder's. It does not show that the two are equal. The interval treats pressures as independent, but his 61 pressures fall in 54 opponent possessions and regains are team outcomes, so the real uncertainty is larger. With four matches, no further tests were used.

**Limitations.**

- The sample is four matches and 283 minutes, and the results show association, not cause.
- Event data does not reward pressures that force a back pass or a long ball.
- When the opponent puts the ball out without a touch from the pressing team, the regain is timed at the restart, so it usually falls outside the window.
- Laimer played 104 of his minutes on the right wing or as attacking midfielder.
- Possession is estimated from pass shares, and first-half added time is not counted in the minutes.

<p class="attribution">Data: StatsBomb Open Data (github.com/statsbomb/open-data). Figures made with mplsoccer and Matplotlib.</p>
