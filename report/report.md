---
pagetitle: "Konrad Laimer, pressing at EURO 2024"
---

<header class="masthead">
<p class="kicker">Player analysis · UEFA EURO 2024 · Soccermatics Pro, Project 1</p>
<h1>Konrad Laimer: top-tier pressing volume, typical regain rate</h1>
<p class="dek">How often Austria's midfielder pressed at EURO 2024, where he pressed, and how often Austria won the ball back within five seconds.</p>
<p class="meta"><strong>Konrad Laimer</strong>, Austria · central and defensive midfielder, also used on the right wing · 4 matches, 283 minutes · Moritz Philipp Haaf</p>
</header>

<div class="tiles">
<div class="tile"><p class="tile-value">24.3</p><p class="tile-label">pressures per 90, possession-adjusted</p><p class="tile-note">7th of 55 midfielders · median 15.9</p></div>
<div class="tile"><p class="tile-value">13.1%</p><p class="tile-label">quick-regain rate (8 of 61)</p><p class="tile-note">30th of 55 midfielders · median 15.0%</p></div>
<div class="tile"><p class="tile-value">3rd <span class="of">of 24</span></p><p class="tile-label">Austria's team pressing volume</p><p class="tile-note">behind only Croatia and Spain</p></div>
</div>

## Why his pressing matters

Ralf Rangnick, Austria's head coach since 2022, built his reputation on aggressive pressing and immediate counterpressing at the Red Bull clubs. Laimer came through that system at Salzburg and Leipzig and is known as a relentless presser. At EURO 2024 he played mostly in central midfield next to Nicolas Seiwald, but also on the right wing and as a number 10. If any player embodies Austria's pressing identity, it should be him. The coach's question is what that pressing delivers: does he stand out by **how often** he presses, by **how often Austria win the ball back** afterwards, or both?

<div class="hypothesis">
<p class="box-label">Starting hypothesis</p>
<p>Laimer stands out through <strong>volume</strong>, not through his <strong>regain rate</strong>. Expected: top quarter of the 55 central and defensive midfielders for pressures per 90 (H1), but only the middle half for the share of pressures followed by a quick regain (H2), because a regain is a team outcome and four matches give few events. Austria should rank in the top quarter of teams for pressing, with Laimer in the top half of his own squad (H3).</p>
</div>

<figure class="fig">
<p class="fig-kicker">Figure 1</p>
<p class="fig-title">He pressed like a top-quarter midfielder; quick regains followed at a typical rate</p>
<img src="../figures/fig1_volume_vs_regain_rate.png" alt="Scatter plot of the 55 midfielders. Laimer sits at 24.3 pressures per 90 and a 13.1% quick-regain rate, inside the expected zone of high volume and a mid-range regain rate, next to Seiwald.">
<figcaption>Each dot is one of the 55 central and defensive midfielders with at least 180 minutes. Volume: all pressures per 90 minutes, adjusted to 50% possession. Quick-regain rate: share of pressures made while the opponent had the ball that were followed by a team regain within 5 seconds. A regain is a team outcome: it does not mean Laimer won the ball or that his pressure caused it. Data: StatsBomb Open Data (Hudl StatsBomb), EURO 2024.</figcaption>
</figure>

## The verdict: volume, not regain rate

<div class="verdict-grid">
<div class="verdict"><p class="v-head">H1 · Volume</p><p class="v-tag">Supported</p><p>7th of 55, pressing half as much again as the typical midfielder. Still 7th counting only his central-midfield minutes.</p></div>
<div class="verdict"><p class="v-head">H2 · Regain rate</p><p class="v-tag">Not contradicted</p><p>Mid-table at 13.1%; one regain more or less moves it by 1.6 points. Through volume he still shared in slightly more regains per 90 than typical (2.6 against 2.1).</p></div>
<div class="verdict"><p class="v-head">H3 · Team context</p><p class="v-tag">Supported</p><p>Austria 3rd of 24 teams; Laimer 3rd of 12 Austria outfielders with 180+ minutes. Seiwald matched his volume (24.4 per 90) and rate (15.2%): a pressing pair in a pressing system.</p></div>
</div>

<figure class="fig fig-pitch">
<p class="fig-kicker">Figure 2</p>
<p class="fig-title">Most of his pressing was in midfield; half of the quick regains followed deep pressures</p>
<img src="../figures/fig2_pressure_map.png" alt="Pitch map of Laimer's 61 pressures in opponent possession. Followed by a quick regain: 4 of 13 in Austria's defensive third, 3 of 34 in the middle third, 1 of 14 in the attacking third. Most attacking-third pressures came while he played right wing or number 10.">
<figcaption>His 61 pressures made while the opponent had the ball (10 made while Austria had it are not shown). A dot marks where he pressed, not where the ball was won. "Midfielders overall": the same share for all midfield pressures in that third. Data: StatsBomb Open Data (Hudl StatsBomb).</figcaption>
</figure>

**Where he pressed.** As a right winger or number 10 he pressed higher: 11 of his 14 attacking-third pressures came in those roles, with one quick regain. The four deep regains look striking, but midfielders overall regain at a similar rate in every third (13% to 15%), so his split rests on a handful of events: a lead for video, not a pattern.

## What it means for the coach

<div class="coach">
<div class="coach-item"><p class="c-head"><span class="c-num">1</span>Pick him for workload, not hit rate</p><p>He presses at a volume few midfielders reach; regains follow at a normal rate per pressure.</p></div>
<div class="coach-item"><p class="c-head"><span class="c-num">2</span>Judge him as part of a pair</p><p>With Seiwald he gave Austria two high-volume pressers. The numbers come from Rangnick's system, not a deeper-defending team.</p></div>
<div class="coach-item"><p class="c-head"><span class="c-num">3</span>Use video for what data misses</p><p>Did his high pressures from the right wing force long balls or rushed decisions? Appendix A4 lists the eight regains with match clock.</p></div>
</div>


<div class="page-break"></div>

<header class="appendix-head">
<p class="kicker">Appendix</p>
<h1 class="appendix-title">Supporting numbers</h1>
</header>

<div class="defs">
<p class="box-label">Key definitions</p>
<dl>
<dt>Pressure</dt><dd>StatsBomb <em>Pressure</em> event: a player closes down an opponent who is receiving, carrying or releasing the ball. It need not win the ball.</dd>
<dt>Pressing volume</dt><dd>All pressures per 90 minutes, adjusted to 50% possession per match (pressures × 0.5 / opponent's share of passes).</dd>
<dt>Quick regain</dt><dd>After a pressure made while the opponent had the ball, the pressing team wins the ball within 5 seconds and starts the next possession (not a kick-off after a goal), with no opponent shot in between.</dd>
<dt>Quick-regain rate</dt><dd>Pressures followed by a quick regain / pressures made while the opponent had the ball (61 of Laimer's 71).</dd>
<dt>Comparison group</dt><dd>The 55 players whose most frequent position is central or defensive midfield, with at least 180 minutes at EURO 2024. Rank 1 is the highest value.</dd>
</dl>
</div>

## A1. Laimer against the comparison group

Laimer, his two Austria teammates in the group (Seiwald, Grillitsch) and the group median.

::: compact
<!-- include: tables/benchmark.md -->
:::

## A2. Match by match

He changed position during the France and Poland matches; the Netherlands match was a 34-minute substitute appearance.

::: compact
<!-- include: tables/matches.md -->
:::

## A3. Positions and pitch thirds

As a right winger or number 10 he pressed at about the same rate per 90 as in central midfield, but much higher up the pitch.

::: compact
<!-- include: tables/positions.md -->
:::

By pitch third, with the pooled rate of all central and defensive midfield pressures for comparison:

::: compact
<!-- include: tables/thirds.md -->
:::

## A4. The eight pressures followed by a quick regain

Four came against France in the first 37 minutes, all while he played right wing. Laimer made the action that won the ball in four of the eight; teammates made it in the others. Clock times allow the video follow-up suggested in the main report. Austria's possession can begin later than the ball is won, for example at a throw-in.

::: compact
<!-- include: tables/laimer_regains.md -->
:::

## A5. Team context

<figure class="fig fig-appendix">
<p class="fig-title-small">Team pressures per 90 minutes of match time, adjusted to 50% possession; each dot is one of the 24 teams</p>
<img src="../figures/figA1_team_pressing.png" alt="Strip of the 24 teams' adjusted pressures per 90. Croatia first, Spain second, Austria third at 178.6.">
</figure>

Austria pressed almost as much as Spain and more than every other team except Croatia. Across all Austria players, 15.7% of pressures in opponent possession were followed by a quick regain (7th of 24 teams).

<p class="note">Data provided by Hudl StatsBomb (StatsBomb Open Data). Figures made with mplsoccer and Matplotlib. Four matches is a small sample, and all results show association, not cause. The full method, the hand-checked event sequences behind the regain rule and the sensitivity checks are in the project notebook: github.com/itzmore-mph/laimer-pressing-analysis.</p>
