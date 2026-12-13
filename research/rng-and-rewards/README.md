# Rewards | Which outcome actually helped?

## Five decisions hidden behind one reveal

1. **Eligibility.** Which outcomes can occur here? The [Throw calculator](https://www.game.guide/throw-food-for-animals/catch-calculator) models a ceiling by landing depth. If an entry is excluded, doubling its weight still yields zero.
2. **Selection.** How is probability distributed among those eligible? A visible candidate in [Snipe](https://games.gg/roblox/guides/all-animals-in-snipe-for-animals/) is already conditioned on availability and player choice. A list of successful catches cannot recover spawn probabilities.
3. **Copy quality.** Size and mutation can alter a particular result. The [Snipe income examples](https://www.snipeforanimals.net/animals) include variants. Do not treat every listed payment as a base. [Fisch's creator](https://www.roblox.com/games/9050835756/Fisch) advertises many variations. Variations, species, unique behaviors and economically meaningful upgrades are different counts.
4. **Comparison.** Which current earner gets replaced? Is it new to the player? Does it advance a requirement? A weaker unit can still complete a set or unblock a reset.
5. **Recovery.** What does the player obtain from a weak repeat? A sale, crafting input, guaranteed progress, information for the next route or nothing? Log the actual destination.

## Luck is not a probability table

[Sol gear listings](https://rblxguide.com/games/sols-rng/gears) put an early glove at +25% luck with three ingredients in quantities 3, 2 and 1. A [guide to stacking](https://rblxguide.com/games/sols-rng/updates/how-luck-works) distinguishes regular and occasional boosted rolls. Nine ordinary attempts and one double attempt average 1.1 units of the displayed factor. The probability of at least one desired result is **1 − (1 − p)^9 × (1 − q)** where q is the actual probability on that special draw. The average factor alone cannot supply p or q.

Three incompatible meanings of “double luck” for a base 5% event illustrate why the implementation matters.

| Interpretation | Calculation | Result |
|---|---|---:|
| Double the probability directly | 2 × 0.05 | 10% |
| Double only its weight then normalize | 10 / (95 + 10) | 9.52% |
| Two independent chances, keep either success | 1 − 0.95² | 9.75% |

These are hypothetical alternatives. No private selection algorithm was verified. An apparent change in odds can instead be a change in eligibility, encounter frequency or difficulty. In the egg example, 70% successful returns times 10% conditional hatch chance gives 7% per departure only if the observed 10% is representative of successfully returned eggs.

### When more luck makes a collection harder

The [earlier prototype](../../gameplay-progression.md) has two explicit distributions. When only the top two entries are missing, tuning increases the chance of something new from 5% to 15%. When only the bottom two are missing it falls from 70% to 42%. Let players return to a prior unlocked distribution if collecting earlier entries is a goal. Compare switches with actual new discoveries.

### A worked example with the new ferry distribution

The [model](../simulations/tour.py) uses eight probabilities of 36, 25, 16, 10, 6, 4, 2 and 1 percent on successful ordinary trips. If only the first four are owned, 13% of successes are new. At 80% execution success that is 10.4% of trips before repeat credit. With just the last performer missing the raw chance is 0.8% per trip. Median waiting for that final slot is 87 trips or 17m 24s at twelve seconds each without protection. The same roster can reach a new area much sooner.

With eight-repeat protection and exactly one entry missing, starting from zero credit, the last arrival is assured within eight **successful** trips. At 80% success this is at most ten attempts in expectation. There is no finite guaranteed wall time because failures can repeat. The chance of getting the last 1% entry naturally within eight successes is only 7.73%. Over 92% of such final-slot scenarios end via credit. The default grants the highest missing entry first, so that particular last-slot scenario may seldom arise. Report redeemed versus naturally obtained separately.

## How to estimate unknown rates honestly

Separate attempts by title, build, region, equipment, temporary effects, success, input class, starter override, previous misses and pity state. Capture all eligible attempts before inspecting outcomes. For targeted games record every candidate offered, not just the chosen one. For size, report the median, percentiles, range and any visibly rounded values within each controlled group. A creator compilation cannot supply the denominator.

- Zero events in 300 comparable independent attempts still permits about a 1% upper probability at 95% confidence, using 1 − 0.05^(1/300). Zero in 3,000 permits about 0.1%. Absence is weak evidence for rare outcomes.
- Seeing a true 1% outcome at least once with 95% probability requires 299 independent eligible draws. That only establishes detection, not a precise estimate.
- In a streak-dependent system, graph conditional success by count since the last hit. A guaranteed claim changes the distribution. Report the pre-claim natural rate and the all-in acquisition rate separately.
- Measure how often a draw increases income, fills the book, yields useful credit, or does none. These outcomes overlap. Count the union for meaningful draws, not their sum.

**Experiment.** Hold the value of a repeat fixed. Compare automatic credit toward the highest missing result with a player-selected missing result. Test whether people make different choices when one entry raises income but a different one finishes a set. Record result comprehension, time to the next independent action and collection completion among all starters.
