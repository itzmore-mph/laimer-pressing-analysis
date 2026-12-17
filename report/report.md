---
title: "Konrad Laimer at EURO 2024: a lot of pressing, an average regain rate"
---

<p class="byline">Moritz Philipp Haaf · Soccermatics Pro, Project 1 · Data: StatsBomb Open Data, UEFA EURO 2024<br>For the coaching staff of a pressing team that is assessing Laimer as a central midfielder</p>

::: summary
**In short.** Laimer pressed more often than almost 90% of the central and defensive midfielders at EURO 2024, but his pressures were followed by Austria winning the ball back about as often as a typical midfielder's. What he brings is volume, not a higher success rate, and in Austria that volume was shared with Nicolas Seiwald in a team built to press.
:::

## The question

Under Ralf Rangnick, Austria played a pressing game, and Konrad Laimer is one of the players most associated with it. This report asks one question: **does Laimer stand out through how often he presses, through how often his pressing is followed by Austria winning the ball back, or both?**

Two measures answer it:

- **How often he presses:** pressures per 90 minutes. A player can only press when the opponent has the ball, so the count is adjusted to a match in which both teams have the ball half of the time.
- **How often a regain follows:** the share of his pressures after which Austria won the ball back within five seconds. This shows what happened after his pressure, not that the pressure caused it.

Laimer played 283 minutes in Austria's four matches. He is compared with the 55 central and defensive midfielders who played at least 180 minutes at the tournament. My expectation was that he would stand out in how often he presses, but not in how often a regain follows.

## Key findings

1. **He presses far more than most midfielders:** 24 pressures per 90 minutes, against 16 for the typical midfielder. Only six of the other 54 pressed more.
2. **A regain follows about as often as for other midfielders:** 17% of his pressures were followed by a regain within five seconds. The typical midfielder's figure is 16%.
3. **Together, the volume makes the difference.** Because he presses so often, a regain followed one of his pressures almost four times per 90 minutes, against two and a half times for the typical midfielder.
4. **He is part of a pressing team, not an outlier within it.** Austria were the fifth most intense pressing team of the 24, and his midfield partner Nicolas Seiwald pressed just as much.

::: fig
![](../figures/ref_fig1_intensity_vs_regain_rate.png)

<p class="caption">Figure 1. Each dot is one of the 55 central and defensive midfielders with at least 180 minutes. Across: pressures per 90 minutes, adjusted for how much of the ball the opponent had. Up: share of pressures followed by a regain for the player's team within five seconds. Dashed lines: medians.</p>
:::

**Figure 1** shows the answer in one picture. Laimer is far to the right: he is one of the most frequent pressers in the tournament's midfield. Vertically he sits on the median line: his pressures were neither more nor less often followed by a regain than those of a typical midfielder. Seiwald is almost on top of him, so Austria's two central midfielders pressed at the same rate and with the same outcome. With only 71 pressures, two or three regains more or fewer would change his rate by three to four percentage points, so "average" is the honest reading.

::: fig
![](../figures/ref_fig2_laimer_pressure_map.png)

<p class="caption">Figure 2. All 71 of Laimer's pressures, with Austria attacking from left to right. Blue: followed by an Austria regain within five seconds.</p>
:::

**Figure 2** shows where he pressed. A quarter of his pressures came in the attacking third, more than is typical for a midfielder, mostly when he played on the right wing. Only one of these high pressures was followed by a quick regain. Most of his regains came from pressing deep in Austria's own third, although two of those seven came after an opponent's shot that ended in a goal kick. A high pressure can still help the team by forcing a long ball or a rushed pass, but event data does not record that, so the figure only shows where the ball was actually won back quickly.

**When he pressed.** For a midfielder in a Rangnick team, surprisingly little of his pressing was counterpressing: only 14% of his pressures came within five seconds of Austria losing the ball, against 18% of all pressures at the tournament. Most of his pressing came later in the opponent's possession.

## What this means for a coach

- **Pick him for pressing volume in central midfield.** Over four matches he kept up one of the highest pressing rates of any midfielder at the tournament, most of it as a defensive midfielder and in the middle third.
- **Judge him on how often he presses, not on how often a single pressure wins the ball.** His pressures were followed by a regain about as often as anyone else's. His extra regains come from pressing more, so he adds most in a game plan that asks midfielders to press often.
- **Expect this volume in a system like Austria's.** He pressed this much in a team that pressed as a unit, next to a partner who pressed just as much. In a team that defends deeper, these numbers may not carry over.
- **Check his high pressing on video before using him further forward.** Only one of his 18 pressures in the attacking third was followed by a quick regain. Video would show whether those pressures forced long balls or mistakes that event data does not record.

## Conclusion

At EURO 2024, Laimer stood out through how often he pressed, not through how often a regain followed. His high number of pressures followed by a regain is a result of volume, and that volume was shared with Seiwald in a team built to press. These findings describe four matches and should not be generalised beyond them.

<div class="page-break"></div>

## Appendix: method

**Data.** StatsBomb Open Data, UEFA EURO 2024, all 51 matches, without penalty shoot-outs. Full analysis: `laimer_pressing_analysis.ipynb`.

**Hypotheses.** Each one has a threshold that would contradict it (notebook, Section 1).

| | Hypothesis | Result | Verdict |
|---|------|------|--|
| H1 Intensity | Top quarter of midfielders in adjusted pressures per 90 | 24 per 90, 7th of 55 (89th percentile) | Supported |
| H2 Effectiveness | Regain rate between the 25th and 75th percentile | 17%, 25th of 55 (56th percentile) | Not contradicted |
| H3 Team context | Austria in the top six of 24 teams; Laimer in the top half of Austria's players | Austria 5th; Laimer 4th of 18, level with Seiwald | Supported |

**Metrics.**

- *Adjusted pressures per 90:* pressures × 0.5 / opponent's share of passes, per match, summed, divided by minutes played and multiplied by 90. Minutes come from line-ups, substitutions and red cards.
- *Regain rate:* the share of pressures followed by a regain for the pressing team within 5 seconds.
- *Pressures followed by a regain* count pressures, not balls won. Austria had 127 such pressures but won the ball back 90 times. Laimer's 12 belong to 12 different regains.

**Regain rule.** A pressure counts if it was made while the opponent had the ball and the pressing team won it within 5 seconds. Winning it means one of two things: the team's action ended the opponent's possession (for example a tackle), or its own new possession started. Kick-offs after a goal are excluded. I checked the rule by hand on event sequences. An earlier version used only the start of the new possession. It gave Laimer 8 regains instead of 12 (11% against a median of 14%, 33rd percentile), so H2 holds under both versions. About 16% of all regains at the tournament came after an opponent's shot, for example a goal kick after a miss (2 of Laimer's 12). Without these his rate is 14% against a median of 14% (55th percentile), so H2 is unchanged.

**Comparison group and robustness.** The group is players whose most frequent position is central or defensive midfield and who played at least 180 minutes (55 players). With at least 270 minutes (34 players), Laimer is at the 91st percentile for intensity and the 53rd for regain rate, so H1 and H2 are unchanged.

**Uncertainty (H2).** The 95% interval for his regain rate runs from 8% to 26% (normal approximation). It contains the median of 16%, so his rate cannot be separated from a typical midfielder's. With four matches, no further tests were used.

**Limitations.** The sample is four matches and 283 minutes. The results show association, not cause, because regains are collective. Event data does not reward pressures that force a back pass or a long ball. A quarter of his pressures came while he played as a right winger. Possession is estimated from each team's share of passes, and first-half stoppage time is not counted in the minutes.

<p class="attribution">Data: StatsBomb Open Data (github.com/statsbomb/open-data). Figures made with mplsoccer and Matplotlib.</p>
