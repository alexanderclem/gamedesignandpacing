# Comparing progression curves

[127 reference rows](benchmarks.csv) · [Purchase analysis](../economy/README.md)

One row is a guide value with its source. Ratios compare adjacent entries within the same series. A zero price has no following cost ratio. A missing ratio for Pet Sim is intentional because objectives have unlike units. Prices are normalized to whole units, including decimal K, M, B and T. Dates and versions differ. No table is an exhaustive current game database. The linked Fandom values for egg shop and boat chests came from indexed table extracts, with lower confidence than an open page.

## Which curve is steep?

| System | Example change | Economic meaning |
|---|---|---|
| Throw training, tiers 2 → 3 | Price 50 → 2,000. Output 2 → 4 per rep | Cost rises 40× for 2× output. Without a better roster the next purchase takes far longer. |
| Throw food, tiers in listed order | 150 → 4,000 → 20,000 | The adjacent jumps differ by more than 5×. Compare skipping the middle choice. |
| Snipe regional access | 25 → 750 → 3,000 | 30× followed by 4×. Time cannot be inferred from the threshold alone. |
| Egg training | 120M → 3B while gain goes 80 → 100 | Price rises 25×. Work remaining falls 20% for a divisible fixed gap. |
| Garden seed options | 10 → 50 → 400 → 800 | One-time versus repeated harvest is more important than the price order. |
| Brainrot reset cash | 500K → 1.5M → 12.5M | 3× then 8.33×, subject to required holdings. |
| Fisch equipment | 300, 750, 2,000, 4,500 | Alternative tools. Do not sum all costs as mandatory purchases. |
| Pet Sim rank objectives | 25 ordinary targets, five diamond targets, 50 diamonds | Distinct objectives can progress during the same activity. |
| Bee egg shop | 1,000 → 2,500 → 4,250 → 6,708 | Ratios descend toward about 1.5×. A player still needs a rising supply of honey. |
| Boat chests | 5 → 15 → 45 → 135 | Threefold steps. The player chooses broad supply now versus a higher tier later. |
| Sol gear | +25% versus +40% listed luck | Fifteen percentage points. Neither is the chance to obtain a particular aura. |

## Tests of consistency

**Throw.** [One guide](https://rbxpedia.com/throw-food-for-animals/training/) starts at 18 with five per subsequent level and lists 173 for the second region. 18 + 5 × (28 − 1) + 20 = 173, so level 28 can touch that threshold at best timing. At 341 for the third, 18 + 5 × 61 + 20 = 343. The guide's level 62 works. These are earliest possible crossings. A standard region-level chart may round differently or use a different performance assumption. [Independent training list](https://bloxron.com/throw-food-for-animals/training) agrees on the early prices and cadence. The lists differ on total coverage.

**Snipe.** The [18-area table](https://games.gg/roblox/guides/all-animals-in-snipe-for-animals/) puts the first region at zero and the last at 2 trillion. Positive thresholds alone span 80 billion times from 25. Maintaining a constant travel interval would require training speed to scale by the *differences* between adjacent thresholds. A training rate adequate for 25 → 750 needs about 3.1× the throughput to cover 750 → 3,000 in the same interval. The first training comparison is 725 units versus 2,250.

**Egg.** The [route guide](https://newgame.co.jp/metaverse/en/roblox/107778070777162/steal-an-egg/guide/) and [later index](https://stealanegg.net/egg-index/) cover different world counts. Use the route as a historical example. [Machine values](https://rbxpedia.com/steal-an-egg/guides/treadmills/) are explicitly per step. We have no verified steps per second across all upgrades. A 10,000 gap takes 5,000 starter steps or 834 at 12 per step. Do not silently convert steps into seconds.

**Bee.** The [egg price series](https://bee-swarm-simulator.fandom.com/wiki/Basic_Egg_Shop) implies 14,458 honey for four shop eggs from the beginning. With one free bee this reaches the [five-bee gate](https://www.obbydesk.com/blog/bee-swarm-simulator-beginner-guide) if the player has room and takes no alternate rewards. A fixed initial 200-capacity bag and one honey per pollen would mean 73 full-trip equivalents rounded up. Quests, other eggs, bees and equipment change that calculation. This counterfactual explains why parallel objectives matter.

## A reusable calibration method

1. Pick a desired median time between **decisions**, then measure income, task rate and failure recovery at this stage.
2. Start price at current cash plus target seconds times expected incremental cash per second, minus required spending along the way. Add guaranteed income only if it is absent from the rate estimate.
3. Simulate the low-income and exceptional accounts separately. If a low result cannot recover, change the guaranteed path before inflating the top prizes.
4. For a capability gate, start with required work = reachable work rate × target seconds. Test both simultaneous and sequential earnings. A 90-second training gap and 60-second cash gap take 90 seconds in parallel and 150 sequentially.
5. Re-evaluate when later upgrades change attempt length. A doubling of earnings may arrive together with a doubling of productive actions. Modeling only one can miss the main acceleration.

**Never compare economic health using display suffixes.** Use seconds at current income, attempts to the next relevant outcome and number of consecutive unproductive actions. A trillion can represent a shorter wait than a hundred.
