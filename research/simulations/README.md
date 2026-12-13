# Ferry experiment | The first 30 minutes and six returns

[Every second of the simulated opening](first-30.csv) · [Results by session](sessions.csv) · [One account's event ledger](trace.csv) · [Python model](tour.py)

**Different experiment from the earlier [six-stop band calculator](../../pacing-lab.html).** This studies a possible ferry game, with a finite collection, failures, offline income and a compulsory-versus-parallel work comparison. No reference title's private economy was reproduced. No real player data enters the model. All agents keep participating until they finish or run out of scheduled time. Participation is an input, not a retention forecast.

## What happens to a typical scripted account?

| Active minute | Average furthest stop | Average discoveries of 64 |
|---:|---:|---:|
| 5 | 2.03 | 9.24 |
| 10 | 3.23 | 16.96 |
| 15 | 4.16 | 23.89 |
| 20 | 5.03 | 30.70 |
| 25 | 6.00 | 36.94 |
| 30 | 6.58 | 41.91 |

The opening CSV includes the initial instant plus 1,800 seconds. At each instant it reports cumulative means and counts of events occurring **at that second** across 500 baseline trials. Travel may share a second with another result. All agents resolve on the same twelve-second grid. Flat intervals are imposed by the model. A person would vary timing.

The median starter buys passage at 3:12. By the end of visit one nobody has reached the eighth stop. By the end of visit two everyone has, but just **2 out of 500** have all 64 discoveries. By visit three 80% finish. By visit four everybody finishes. The model offers no further reason for a fifth visit. A different use of the collection is worth testing before adding another tier.

## Mechanics

- Eight stops, eight unique passengers per stop. Every 12 active seconds the player attempts a trip. First one always gives the weakest local earner unless the exceptional-start scenario is selected. Other trials succeed with probability 0.8. A miss pays six times the local scale in cash, without a draw.
- Successful draw weights in rank order are 36, 25, 16, 10, 6, 4, 2, 1. Their rates are 1, 2, 3, 4, 6, 8, 11, 16 times the area's scale. Scale starts at one and triples each stop. The strongest four unique passengers earn simultaneously.
- Every eighth local repeat awards the highest still missing passenger. A new arrival does not clear prior credit. A full local set changes future work there into guaranteed deliveries worth 4% of the current fare, rounded down.
- Five distinct locals and a paid fare are both required. Fares are 1,800, 3,200, 5,200, 7,800, 11,500, 16,000 and 22,000 multiplied by the departing stop's scale. Travel occurs immediately when eligible. After reaching stop eight, fill missing sets from latest to earliest. Travel and menus consume no time.
- Visit one lasts 30 minutes. Six scheduled returns last 12 minutes each, giving a maximum of 102 active minutes. Between visits add 5% of a 24-hour earning interval, capped by default at 25% of the next fare and floored. The last stop has no unpaid fare and gets no return grant. Completed accounts carry their endpoint forward.
- No parallel income means each action is followed by one equally long collection interval. Earnings accrue only in the collection interval and use the updated roster. This deliberately bundles an extra step and less time for attempts. It is not an estimate of the effect of changing passive earnings alone.

## Results

Every row uses seeds 0–499. Each variant changes one setting. Times are active minutes and seconds. NR means the fraction needed to give that quantile had not finished by the horizon. Gap is the median per-account longest interval without a discovery including time at the end of unfinished runs.

| Variant | Median owned at 30 min | Final stop P50 | Complete P50 | Complete P90 | Gap |
|---|---:|---:|---:|---:|---:|
| Baseline | 41 | 37:00 | 51:12 | 55:24 | 2:24 |
| No repeat credit | 30 | 51:24 | NR | NR | 23:24 |
| Redeem at 4 | 50 | 30:12 | 38:12 | 40:36 | 2:12 |
| Redeem at 16 | 36 | 43:00 | 69:48 | 77:00 | 4:12 |
| 18-second trip | 33 | 45:00 | 73:12 | 79:48 | 3:36 |
| 55% success | 34 | 43:48 | 70:48 | 77:48 | 3:48 |
| 98% success | 48 | 33:12 | 43:12 | 46:24 | 1:48 |
| No away money | 41 | 37:36 | 51:48 | 55:48 | 2:24 |
| Very high away cap | 41 | 31:48 | 49:48 | 54:24 | 2:24 |
| Double fares | 37 | 46:12 | 55:36 | 59:36 | 2:48 |
| Strongest starter | 43 | 35:36 | 50:00 | 54:12 | 2:24 |
| Separate collection step | 24 | 67:12 | 99:36 | NR | 4:48 |
| No salvage | 41 | 37:00 | 51:12 | 55:12 | 2:24 |

The fourteenth scenario stops at 30 minutes as a censoring check. The first-session records match the baseline on shared metrics. The CSV holds 92 session rows. There are 7,000 simulated trajectories with repeated seeds, not 7,000 unique observations of people.

## How to interpret it

1. **An early windfall matters locally.** The best starter moves the first gate from 3:12 to 1:48 but full completion moves by only 1:12. It can still erase the first choice. Inspect the opening rather than trusting the end time.
2. **Overlapping work matters.** When a dedicated collection interval is required, only 64% finish within the full budget. Shortening a repeated detour could help more than doubling a prize.
3. **Recovery money barely changes the median.** That says nothing about whether people tolerate failure. Real participants could leave. Measure behavior immediately after a miss.
4. **The frontier can conceal a broken collection.** Without repeat redemption every account still reaches the last stop. Zero of these 500 finishes all sets within budget. The median account ends with 52 entries. This is the clearest warning against using gate completion alone.
5. **A doubled fare has a smaller effect than it first appears.** Income continues while gathering, completed-set deliveries scale with fares and a longer stay reduces the amount of later backtracking. This intervention changes more than one effective incentive.
6. **The first weak stretch is visible in [seed 42](trace.csv).** Discovery three lands at second 36. The next three results repeat, a miss follows and the next discovery arrives at second 96. The first redemption at second 156 raises the earning rate from 10 to 25. A one-minute gap that early deserves observation.

## Rerun

From this folder run `python3 tour.py` with a recent Python 3 release. It overwrites only the three generated CSVs. Use `python3 -B verify.py` to check the model and associated data. The simulation uses independent deterministic streams for execution and rank selection with offsets per seed. Results are nearest-rank quantiles with unreached milestones sorted after observed times. Funds and the active lineup are checked in code.

The choices to travel immediately, automatically deploy the best four and return to the latest gap are fixed. This is one policy, with no skill learning, voluntary delay, spending, competition, social assistance, interruptions or real lifetime churn. For a real cohort replace the fixed time budget with observed stopping times, record why each player stopped and keep incomplete results in the denominator.
