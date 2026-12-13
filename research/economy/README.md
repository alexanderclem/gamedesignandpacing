# Economy decisions | When does buying make sense?

[Underlying series](../progression-curves/benchmarks.csv) · [Earlier six-stop tests](../../gameplay-progression.md) · [Multi-session model](../simulations/README.md)

## Keep three ledgers

**Cash flow** records sales, passive earnings, grants, purchases and costs. **Productive capacity** records recurring income, inventory and the best idle replacement. **Capability** records gates, equipment access, discovered entries and other requirements. Never add a one-off reward, an income rate and a probability into one number. State a time horizon first.

### Four first-purchase calculations

1. **Grow a Garden.** [The illustrated guide](https://allthings.how/how-to-play-grow-a-garden-beginners/) buys two seeds for 20 and reports 62 from their sale. Profit on that batch was 42, enough total balance to buy a 50-cost seed with 12 left. [The earlier transcript](https://www.dailymotion.com/video/x9kor1y) mentions 18 for a carrot. Do not turn either sale into a fixed price. At a hypothetical 18 each, two yield only 36 and another cycle is needed. The variance changes when a different action becomes available.
2. **Bee Swarm.** [Two quests](https://allthings.how/bee-swarm-simulator-beginner-guide-hive-honey-and-black-bear-s-first-quests/) require 100 and 250 pollen, paying 200 and 400 honey. At a hypothetical 1:1 conversion, gathering exactly the required pollen plus the quest rewards yields 950. Another 50 finishes the first egg. Filling two 200-capacity trips, meeting both field conditions and collecting both rewards could instead reach 1,000. Timing quest pickup matters. A player who gathers before accepting may need more work.
3. **Build a Boat.** The indexed [gold rules](https://build-a-boat-for-treasure.fandom.com/wiki/Gold) report eight base gold per qualifying stage and a separate 25 for treasure. [Chest prices](https://build-a-boat-for-treasure.fandom.com/wiki/Chests) begin at five. One qualifying stage before failure can therefore pay for a cheap purchase. Two yield 16, enough for the next tier at 15. Zero completed stages is a different onboarding problem. Record the first payout, even on loss.
4. **Steal An Egg.** A [discovery example](https://stealanegg.net/egg-index/) combines a 45/s pet with 4,500 cash and 620 speed. With an empty slot the grant equals 100 seconds of this rate. Replacing a 40/s incumbent improves earnings by only 5/s. The same grant then equals 900 seconds of incremental gain. A full roster makes the immediate reward relatively more important.

### A seat, a faster process or a new area?

For a goal costing G more than the current wallet, at income R, doing nothing takes G/R seconds. An immediately affordable upgrade costing C and adding D per second takes (G+C)/(R+D). With a delay t before it starts helping and unchanged initial earnings, compare t + max(0,G+C−Rt)/(R+D) if the goal isn't reached before activation. Use the earlier crossing if it is. When the upgrade itself takes time away from earning, model the lost cash explicitly.

| Example with 600 remaining, 20/s income, 100 price | Seconds to goal | Decision for that goal |
|---|---:|---|
| Save | 30 | Baseline |
| +5/s immediately | 28 | Buy |
| +5/s after 15 seconds | 31 | Save |
| No useful bench | 35 | Save |
| +10/s immediately | 23.33 | Buy |

In the delayed case, 300 arrives during the delay. There is 400 left at 25/s. A developer logging only the new rate might wrongly call the purchase successful.

**Throughput upgrades.** If an activity uses 12 seconds traveling, 20 seconds gathering and eight converting, doubling gathering speed reduces the cycle from 40 to 30 seconds, raising throughput 33%. To double throughput the whole cycle would need to halve. With a 20-second fixed cost that is impossible at finite gathering speed. Measure each phase before pricing a stronger tool.

**Buying odds.** Suppose a purchase raises the chance of adding a permanent 10/s earner from 5% to 10%. At one attempt every eight seconds, the chance of at least one success in ten draws increases from 40.1% to 65.1%. On a short horizon, late success has little time to earn. For a horizon H, a one-time first success worth D per second and attempt interval T, sum D × max(0,H−iT) × p × (1−p)^(i−1) over i from one to floor(H/T). Subtract the value at the old probability before comparing with the price. This simple result excludes sales and replacement effects.

**Cash alone cannot unlock everything.** The [reset table](https://allthings.how/steal-a-brainrot-rebirth-guide-first-rebirth-requirements-and-rewards/) combines balances with named holdings. The [Pet Sim ranks](https://db.biggames.io/wiki/ranks) include goals in distinct units. In both cases observe the first instant each requirement becomes true and the first instant they are true together. Selling a required unit can move a player backward while making the wallet look healthier.

### What to log when an upgrade goes wrong

- Before buying, record balance, rate, spendable alternatives, active roster, useful bench and remaining goal.
- Immediately afterward, classify the change as current income, later output, access, automation, convenience or a combination. If the result is conditional, name the condition.
- At the next five attempts, compare changed opportunities and actually realized benefits. Observe time to the next purchase separately from time to the first useful effect.
- When assessing a reset, time recovery to the former income **and** access to a genuinely new decision. [Pet Sim](https://petsimulator99-wiki.wiki/guides/rebirths/) carries some assets across area resets. [Brainrot](https://allthings.how/steal-a-brainrot-roblox-efficient-stealing-events-and-rebirths/) has historically asked players to give up more. Do not assume these have the same recovery cost.

## Balancing a later chapter

Test three starting accounts. An underpowered player with no bench needs a guaranteed route to earnings. A median account should have a meaningful choice between two investments. A returning account with the previous maximum should see something new before its savings automate the whole chapter. Report how many purchases the existing wallet can make immediately, how many earlier earners survive and when a player must first make a decision unrelated to spending.

If excess cash is the only issue, preserve it and offer optional uses. If no activity is worth doing with the strongest roster, an expensive store purchase will only postpone that problem.
