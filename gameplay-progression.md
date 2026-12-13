# The animal simulator economy, from first action to endgame

**Gameplay research • 12 December 2026 • For the gameplay lead**

[Open the interactive pacing lab](pacing-lab.html) · [Earlier visual reference notes](animal-loop.md)

**My recommendation.** Spend the first playtest on the moment when the player already has a full roster, earns enough to buy something and gets a duplicate. Before that, almost anything feels rewarding. After that, the game needs to explain why another attempt is worthwhile, which purchase would help and how long the next real change will take.

This document has three layers. Sections 1–6 examine reference games. Sections 7–11 give an original playable hypothesis and reproducible simulation. Sections 12–16 cover extending the game, implementation, measurement and the next decisions. The proposed rules have no approval or playtest status. No existing Deck of Darts rule, repository file or Studio place was changed.

## 1. The useful distinction between the four loops

| Game | What I know when I commit | What play can change | When I learn what I got | Main reason to retry |
|---|---|---|---|---|
| [Throw Food For Animals](https://www.roblox.com/games/120219252362013/Throw-Food-For-Animals) | Food, trained power, intended area | The landing point | After the food travels and an animal appears | Cross the next boundary or improve the catch in this area |
| [Snipe For Animals by Marde](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) | A visible candidate and the accessible distance | Which candidate to pursue | The later bonus reveal still matters after choosing | A better candidate appears, or the same one might produce a better copy |
| [Steal An Egg](https://www.roblox.com/games/107778070777162/Steal-An-Egg) | Egg, local threat, distance home, other players | Acquisition, escape, which egg to prioritize | Delivery resolves the chase, hatching resolves the contents | Take a harder route, secure a bigger egg, finish an index entry |
| [Feed Eggs for Animals](https://www.roblox.com/games/112999647407417/Feed-Eggs-for-Animals) | A moving egg, food and reach | Which egg gets fed | After feeding, the creator says every fed egg hatches | A different world, size, mutation or missing discovery |

**Evidence.** Creator listings support the broad activities. The linked recordings document particular historical screens and actions. Published guide tables inform the numerical examples. None supplies reliable retention, real player choices, internal code, an authoritative current loot table or an unbiased distribution of rewards. I did not play these games live. The Feed listing confirms 32 practice eggs, 21 foods, trails from the index and friend rewards. Public data was thin beyond that, so it receives less weight here.

**Design consequence.** Decide what players can deliberately improve on the very next attempt. Choosing a target, changing landing depth, escaping a pursuit and timing a second beat are different answers. A single well-understood answer makes a short game easier to explain and balance. Adding all four before testing makes a bad result difficult to diagnose.

### Five clocks are running

| Clock | When it advances | How players notice | Failure mode |
|---|---|---|---|
| Action | Input and resolution | I can try again | Long unavoidable reveal, no control |
| Income | Time with productive roster | My purchase is closer | Wallet goes up without a reachable purchase |
| Capability | Training, equipment or unlock | I can attempt something new | Larger stat that leaves the same outcomes |
| Collection | Firsts, stronger copies, sets | I have one left here | Last missing result is effectively unreachable |
| Social and event | Other people or time windows | Something different is happening | Solo progress depends on an event being open |

The clever part is overlap. The pen can pay while a player trains. An egg can mature while they run again. A discovery can supply the stat needed for the next biome. A player can advance one objective during another objective's wait. **Adding two waits that both demand the same idle player gives the opposite result.**

## 2. Throw Food, examined as a progression system

### What a single attempt does

1. Choose food and walk to the launch area. The food serves as a persistent loadout choice in the observed store, with equipped, available and priced states in the [shop recording](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=63s).
2. Stop the meter. The [December guide](https://games.gg/roblox/guides/roblox-throw-food-for-animals-beginners-guide/) reports a 0–20 bonus and five power per trained level. On that description, moving from the worst timing to the best is worth approximately four levels of distance. The [illustrated walkthrough](https://allthings.how/throw-food-for-animals-next-update/) gives a slightly wider perfect band. Exact evaluation rules remain uncertain.
3. Watch travel. The [opening flight](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=15s) shows the changing multiplier. The useful feedback is where the attempt falls short. Near a boundary a small timing improvement can change the available animals. Far from it, sustained training matters more.
4. Resolve a local result. The [community calculator](https://www.game.guide/throw-food-for-animals/catch-calculator) models landing depth as a restriction on which ranks are eligible, with food influencing the relative probabilities. Its basic model permits up to rank four near the start, six in the middle and eight toward the back. The page contains inconsistent counts of exceptions. Treat it as a hypothesis about conditional pools.
5. Resolve copy quality. A [recorded result](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=30s) shows a rainbow bunny at $60/s. The [published table](https://throwfoodforanimals.fun/tools/throw-food-for-animals-animal-index/) lists $3/s for the base bunny. The ratio is 20. It does **not** establish a universal rainbow multiplier across updates, sizes and boosts.
6. Compare against the roster. First discovery, better copy, improvement to the earning lineup and sellable spare are four independent judgments. A new weak animal can improve the book without changing earnings. An already discovered species can be the most valuable pickup today.
7. Reinvest. A purchase can improve training throughput, food quality or active capacity. The [illustrated guide](https://allthings.how/throw-food-for-animals-next-update/) also documents bulk sale excluding deployed animals, automatic strongest selection and a return-income message. Exact offline rate and cap were not established.

### Where the difficulty really changes

The [20-zone snapshot](https://games.gg/roblox/guides/roblox-throw-food-for-animals-beginners-guide/) has progressively wider bands. Inclusive widths calculated from its table follow.

| Sample region | Level interval | Width | Four levels as a share of the band |
|---|---:|---:|---:|
| Ocean | 129–163 | 35 | 11.4% |
| Deep Waters | 345–402 | 58 | 6.9% |
| Shadow Realm | 644–810 | 167 | 2.4% |
| Starfall Heights | 2,281–2,629 | 349 | 1.1% |

This is a structural change in agency. A fixed meter bonus can feel powerful early and become almost irrelevant except at a boundary. Width alone cannot tell us **minutes** per area. We would need XP per level, reps per minute, available training tier and time spent away from the bar. The [December event record](https://ropeaks.com/games/10766972131/throw-food-for-animals?limit=23&tab=events) subsequently describes Titan Peaks beyond that table.

The [food directory](https://www.game.guide/throw-food-for-animals/foods) suggests food has a local effective ceiling. A player far ahead on distance can therefore land in a newer biome with poor odds inside it. Conversely someone who overinvests in food may be unable to access the desired pool. This gives two players with similar balances different next purchases.

### A worked early economy

The cited December guide lists early prices of 30, 150 and 4,000 for successive purchases after the starter. The named table lists early rates from 1/s through 25/s. Assume zero balance, no sales, no multipliers, no further action and sufficient active capacity.

| Active rate | 30 | 150 | 4,000 |
|---:|---:|---:|---:|
| 1/s | 30 s | 150 s | 66m 40s |
| 3/s | 10 s | 50 s | 22m 13s |
| 6/s | 5 s | 25 s | 11m 07s |
| 25/s | 1.2 s | 6 s | 2m 40s |
| 60/s | 0.5 s | 2.5 s | 1m 07s |

The 60/s clip is an exceptional starter example. Balancing to it could turn a planned one-minute purchase into a 22-minute wait for a player at 3/s. These are counterfactual savings times and do not describe typical players. In real play, catching a second earner changes the denominator before the timer is over.

**What the apparent price cliffs do.** From 30 to 150 is 5×. From 150 to 4,000 is 26.7×. The same source then lists 20,000, 200,000 and 1,000,000. This alternating pattern creates a nearby purchase and a longer savings project. If the nearby purchase cannot shorten the savings project or change the action, it becomes a trap. The developer should compare time to the next meaningful unlock with and without it.

### How the ceiling keeps moving

The [December 5 event listing](https://ropeaks.com/games/10766972131/throw-food-for-animals?limit=23&tab=events) describes four different ways to extend play. A new zone adds twelve discoveries and a set reward. A seasonal request directs players toward specific catches. A special fusion consumes extras. Training at maximum can charge a later result. Each rescues an activity that could otherwise expire. This is a stronger lesson than the particular holiday theme.

## 3. Snipe, examined as a portfolio of choices

The [opening recording](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=20s) shows candidates before the reward, followed by an [egg reveal](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=29s). This moves some uncertainty earlier. A player can wait for a desirable opportunity, take what is immediately available or change what is accessible through progression. The [community index](https://bloxron.com/snipe-for-animals) describes bonus rolls affecting size and mutation.

### The hidden cost of waiting

Suppose a player can resolve a current candidate in eight seconds for an expected improvement of 2/s in roster income. Another candidate offers an expected improvement of 5/s and takes the same eight seconds after it appears. Ignoring any other benefits, waiting is competitive at most until 5 ÷ (8 + wait) = 2 ÷ 8, or **12 seconds of waiting**. If either candidate also completes a set, that changes the comparison. These illustrative values are independent of the reference game's actual rates.

A visible target system needs data on available choices, skipped opportunities, encounter duration and ownership. Logging only the caught animal would make a rare target look preferred even when it was simply the only available one.

### The roster changes the value of every roll

For rates sorted high to low and capacity K, the ongoing income is the sum of the strongest K. The marginal value of a new eligible individual is max(0, new rate − lowest deployed rate). Use zero for an empty slot. Enforce any species restriction before doing that comparison.

Example with three seats and rates 25, 18, 12, 8 and 5. The total is 55/s. Finding a 15/s animal raises it to 58/s. The pickup is worth 3/s to the lineup. Adding a seat first instead gives 8/s from the existing bench. A 600-coin seat pays back in 75 seconds. With an empty bench that same purchase gives zero immediate income.

The [December walkthrough](https://allthings.how/snipe-for-animals-next-update-winter-is-coming-release-time/) shows a 14-to-16 expansion for 30T and a 16-to-18 expansion for 10Qa. Under decimal suffixes the second costs about 333× the first. The article also discusses a rise from roughly 24.1B/s to 73.1B/s while filling and improving a roster. **That change cannot be attributed to two extra seats alone.** If 14 seats are already filled optimally with an unchanged inventory, the next two cannot earn more than the first fourteen's average each. The increase is bounded by 2/14, or 14.3%. Observed growth near 3× means some other condition changed. This is exactly why upgrade analytics must record inventory and occupancy.

### Optional training and return play

The same guide describes a temporary training bonus, a progression meter, threshold purchases, strongest selection and offline earnings. A sensible question is how much of a session the player spends away from the advertised action. If upgrades primarily extend training and shorten the time available to collect animals, a technically successful economy can undermine the reason people joined.

The [two](https://robloxguides.org/snipe-for-animals-animals.html) [catalogs](https://bloxron.com/snipe-for-animals) reconcile as 144 regular entries, 18 mystery and six limited. A separate limited page lets the ordinary collection have a finish line even when rotation continues.

## 4. Steal An Egg, examined as a risk economy

### The run has separate commitments

**Search → select → hold → carry → return → place → hatch → assign → claim.** The [pickup footage](https://www.youtube.com/watch?v=ATJ8uCuLc0k&t=11s) shows multiple egg sizes and a hold interaction. The [base footage](https://www.youtube.com/watch?v=ATJ8uCuLc0k&t=54s) shows one pet paying while another egg has a timer. The [creator](https://www.roblox.com/games/107778070777162/Steal-An-Egg) includes taking eggs from players. Exact protection windows, dropped-item recovery and who owns a contested egg at each instant weren't verified.

This has more failure surfaces than launching a single object. A person can pick a poor route, select something too heavy, get caught, lose track of home, miss a ready egg, or forget to assign or claim a discovery. Onboarding should measure each transition separately. If many people deliver an egg and never deploy a pet, making the chase easier is unlikely to help.

### Access and extraction are separate thresholds

The [first-run walkthrough](https://newgame.co.jp/metaverse/en/roblox/107778070777162/steal-an-egg/guide/) lists an early path of Forest, Lake at 900, Desert at 10,000, Jungle at 40,000, Snow at 170,000 and Volcano at 700,000. It warns that carrying heavier eggs slows the return. Its later-world count differs from the [December collection](https://stealanegg.net/egg-index/). Treat the thresholds as one historical sequence.

This suggests three different capability states within the same region.

- **Can enter.** The player sees the opportunity and can investigate.
- **Can reliably bring home the easy one.** The region becomes a source of upgrades.
- **Can afford to take a risk on a difficult one.** Old territory has more than one useful visit.

A separate [index report](https://stealanegg.net/egg-index/) describes a speed-10 player encountering an insufficient-speed message. That is compatible with entering the Forest while being ineligible for a particular egg, or with a version change. I would test both access and pickup before specifying a tutorial. Never assume the first object someone approaches is valid just because its region is open.

### Comparing safe and risky runs

An illustrative safe route that succeeds 90% of the time, takes 20 seconds and yields 100 units on success delivers 4.5 units per second. A 35-second route yielding 300 needs success above 52.5% to win. At 40% it yields 3.43. If failure returns the player earlier or adds a recovery delay, replace the flat time with the probability-weighted duration of success and failure. Compare **incremental** roster improvement or sale value over the same time horizon. Never add a recurring rate directly to one-off cash.

To find the right intervention, separately record attempt time, successful return time, failure point, carried category, speed at pickup, what the player already owned, and whether they try the same region again. High failure followed by voluntarily retrying with a lighter item means something very different from high failure followed by leaving.

### A discovery is also a training reward

The [Forest index](https://stealanegg.net/egg-index/) lists eight claims. Summing those rows yields **231,100 cash and 5,100 speed**. The last entry alone contributes 180,000, or 77.9% of the cash. The first two reward 420 and 460 speed. Starting at 10 and claiming both gives **890**. If the 900 threshold from the other guide applies, a player is just 10 short. At two speed per starter step, that is five steps. This is a cross-source illustration, not evidence the developers intentionally aligned those values.

The [raccoon screenshot](https://stealanegg.net/_astro/pet-index-forest.RSUsKap4_ZJXPJ4.webp) shows 45/s, a 4,500 payout and 620 speed. At 2 per step, the speed is 310 starter steps. At 5 per step, 124 steps. At 30 per step, 21 whole steps. The identical discovery has a very different time value depending on when it happens. A weak animal can be worth seeking after it has fallen out of the active lineup.

### Why income has to accelerate

The [RBXpedia training table](https://rbxpedia.com/steal-an-egg/guides/treadmills/) and [second directory](https://www.stealegg.com/en/guides/speed-treadmill-guide/) agree on several early magnitudes but disagree on late machines and even how the stat is labeled. The calculation uses the first source's units per step. Each row assumes a fresh 10,000-point gap.

| Machine price | Gain per step | Whole steps needed | Saved versus previous row |
|---:|---:|---:|---:|
| Free | 2 | 5,000 | — |
| 15K | 5 | 2,000 | 3,000 |
| 250K | 12 | 834 | 1,166 |
| 5M | 30 | 334 | 500 |
| 120M | 80 | 125 | 209 |
| 3B | 100 | 100 | 25 |

The price from 120M to 3B rises 25× for 25% more gain per step. A purchase like this only makes sense with sufficient future training demand and a much larger income stream. If steps take one second and the remaining gap is 10,000, even a 60-second detour to buy the last improvement costs more time than it saves. The one-second assumption is illustrative.

The [base guide](https://rbxpedia.com/steal-an-egg/guides/base-and-pens/) reports seven initial active positions and eighteen at level eleven. It differentiates a first 1K prerequisite that opens training from actual extra capacity. That distinction matters when comparing possible first purchases. A mandatory unlock should be described by what becomes possible, especially if a familiar count stays unchanged.

### Duplicates, fusion and social pressure

[The fusion walkthrough](https://allthings.how/roblox-steal-an-egg-full-fuse-machine-guide/) describes spending three copies of a species plus a fee on a new egg that can turn out worse. This is a sink for a crowded inventory. Its real cost depends on how many inputs were working.

Example. Three active copies earn 10, 8 and 6. Two backups earn 5 and 4. Fusing those three leaves two replacement earners and one output. The output must exceed 15/s to improve on the old 24/s. If the fee is 600 and the output earns 17/s, net gain is 2/s and recovery takes 300 seconds before any hatching downtime or foregone sale proceeds. If all three inputs were already on the bench, the relevant comparison is the weakest active position instead.

A player-facing confirmation should give the income loss if the result is poor, the replacement lineup and whether any input is locked or irreplaceable. I would leave destructive fusion and player theft outside the first prototype. Both require independent evidence of their value and stronger recovery rules.

## 5. How to balance a progression game without borrowing the prices

### Start with the next decision

For every purchase, identify the changed quantity and the first moment the player can observe it.

| Purchase | Immediate benefit | Correct comparison | Common mistake |
|---|---|---|---|
| More capacity | Best idle earners become productive | Added output from current bench | Pricing every slot like the best owned animal |
| More training per action | Fewer actions to reach a threshold | Remaining actions saved over expected horizon | Ignoring whether that threshold is close |
| Better outcome distribution | Higher expected marginal roster gain or more missing results | Compare both distributions against this inventory | Comparing headline rarity alone |
| Next area | Access to a new pool and opportunities | Time to first profitable catch after travel | Assuming that entry instantly upgrades the roster |
| Faster resolution | More attempts per minute | End-to-end cycle including trips and menus | Counting only the input animation |
| Offline allowance | A bounded amount on return | Number of purchases it skips | Multiplying the peak income by the whole absence |

**Time to affordability** = max(0, price − wallet) / effective earnings. If earnings are zero and the wallet is short, there must be a free action or recovery grant. A timer cannot solve that state.

**Buy now or save?** Let the remaining gap to the main goal be G, income R, optional cost C and immediate additional income D. Assuming enough cash to buy now, constant rates and no other changes, the purchase wins when (G + C)/(R + D) < G/R. Equivalently C/D < G/R. A 100-cost seat adding 4/s pays back in 25 seconds. With a 300 gap at 20/s, save. With a 1,000 gap at 20/s, buy. Delayed benefits require including the delay.

**Value of one more draw.** For each outcome, calculate the new best lineup and subtract the old total. Multiply each difference by its probability and add. Record separately the probability of a new species, progress on repeats, one-time payouts and qualitative objectives. A roll with zero expected immediate income improvement can still be the best available route toward a set.

**How many attempts will a rare result take?** For independent fixed odds p, probability of seeing it by n draws is 1 − (1 − p)^n. The mean is 1/p, the median is the first n exceeding 50% cumulative probability. This does not apply unchanged to varying odds or guaranteed redemptions.

| Fixed chance | Median draws | 90% have it by | 90th percentile at 8 seconds each |
|---:|---:|---:|---:|
| 10% | 7 | 22 | 2m 56s |
| 4% | 17 | 57 | 7m 36s |
| 1% | 69 | 230 | 30m 40s |
| 0.1% | 693 | 2,302 | 5h 06m 56s |

At 1%, even after 100 attempts, about 36.6% still lack the item. A single rare mandatory gate creates radically different playtimes among equally capable players. If it is a trophy, that may be intentional. If it blocks the next ordinary region, measure the people who never get there.

### Three useful checks before making another zone

1. **Inversion.** Calculate the probability that a first result in the new region displaces the weakest active earner. If this probability is small, give the region a reason to visit other than earnings.
2. **Obsolescence.** Compare the prior best animal with the new region's median. If every old favorite is replaced immediately, consider a permanent display slot or a reason to use earlier discoveries.
3. **Runaway feedback.** Simulate the first player who hits the strongest early result, then buys the best training tier earlier and compounds again. Compare with a player who gets only duplicates. A modest bonus at the beginning can change many later purchases.

## 6. What I would keep, defer and reject for the first test

**Keep** a free repeatable action, an income-producing collection, an optional performance decision, a visible reachable goal, a reason to return to earlier content and a bounded route through repeated bad luck. This is enough to investigate the central question.

**Defer** paid acceleration, offline production, trading, destructive fusion, cross-player loss, reset loops, timed exclusives and a second currency. Each one changes the value of early decisions or adds a separate design problem. The lab excludes all of them.

**Reject as success criteria** the largest number displayed, the length of the roster and minutes spent waiting. A balance change can increase session length by making progress worse. Pair time spent with voluntary next actions, completion, comprehension and return behavior.

## 7. An original test you could actually build

**Working concept — Call a Band.** A player rings a bell at a traveling bandstand. A local animal answers and joins the permanent songbook. The highest earning performers play together for tips. The player can answer a short rhythm for another arrival or move on immediately. A better-tuned bell changes who tends to answer. More stage seats let additional performers earn simultaneously. Complete a local ensemble and the whole group can play a short paid gig to fund travel.

This uses the previous report's wind-up band as a convenient example. The theme is replaceable. The important design choice is whether the player wants to spend four more seconds on an optional second discovery. It provides a specific action to test without a large map, compulsory AFK training or a separate reset economy.

### First five decisions

1. **Ring.** The first call is free, yields a known starter, automatically seats it and makes the balance move. No equipment selection, pop-up claim or tutorial currency.
2. **Try a second call.** The next ordinary result is guaranteed to differ under the revised preset. The band now has two voices. The game explains a seat through an actual full lineup.
3. **Answer the rhythm or walk away.** The base reward is banked before this decision. A failed response costs only time. An unfamiliar player can safely decline. The reward from the first call cannot be revoked.
4. **Buy a seat, tune or save.** At two owned animals the third seat has zero immediate return. Once a third arrives it has a calculable benefit. The price tag should show the current change in rate, including zero. Tuning should show the before and after chance of discovering anything missing.
5. **Leave or finish the local set.** The next stop opens below full completion. A player may stay for the rare performer or leave and return with their local progress preserved. Finishing locally replaces empty calls with a guaranteed paying activity until departure.

### Candidate interaction, outside the numeric simulator

The eight-second call represents an entire input-to-input cycle. Try one tap to start, a brief call, a directional response from the environment, and a reveal. Give control back as soon as the base answer arrives. An optional encore presents two beats and asks for the same spacing within a broad window. Let players use one key, one controller action or one large touch target. Provide visual and audible cues. A person playing muted should have the same information. Tune the input window on devices before attaching rewards to precision. The simulator represents the entire performance with one success probability.

The ordinary call has no failure. Losing an encore gives feedback about early or late timing and immediately returns to the base action. No streak loss, consumable entry fee or roll paid for on failure. Tie each attempt to a single stop and lock the distribution at acceptance. If the player changes location during resolution, deliver the accepted result once and end the optional follow-up consistently.

A gig after local completion can use an easy version of the same pattern. The simulated one always pays for completing the cycle. Any higher difficulty or bonus for performance would be a separate experiment. Avoid a dimension of input quality that secretly changes the odds table.

### A first-run transcript from the model

The revised Tour preset, trial 1, seed 2654435761. This is a reproducible simulated sequence. It is deliberately ordinary and includes misses.

| Elapsed | Event | Wallet afterward | Income |
|---:|---|---:|---:|
| 0:08 | First performer arrives | 0 | 1/s |
| 0:16 | Second performer automatically joins | 8 | 3/s |
| 0:20 | Missed encore | 20 | 3/s |
| 0:28 and 0:32 | Two repeats, bank two credits | 56 | 3/s |
| 0:44 | Following a third repeat and another miss, buy a seat for 60 | 32 | 3/s |
| 0:52 | Performer 3 fills that seat | 56 | 6/s |
| 1:08 | Tune for 95 after further repeats | 57 | 6/s |
| 1:20 | Performer 4 replaces the weakest | 129 | 10/s |
| 1:40 | Eighth repeat redeems performer 6 | 329 | 22/s |
| 1:52 | Another result, travel now affordable | 593 | 22/s |
| 1:56 | Encore repeats, 470 paid for travel | 211 | 22/s |

The player hit the three-discovery requirement at 0:52. Money delays eligibility by one minute. The optional follow-up uses another four seconds. The seat initially looked useless, and the largest improvement came through the repeat system. Those are good places to observe actual players without prompting them.

## 8. Complete balance sheet for the experiment

**All values from here through the lab are original test settings.** They are deliberately small enough to expose problems in a single playtest. The whole model has 36 distinct earners and at most six active seats. These are data rows. Gray-box placeholders suffice for testing.

| Stop | Six distinct income rates per second | Local tune | Distinct required to leave | Travel fare | Next permanent seat available at this stop if bought in sequence |
|---|---|---:|---:|---:|---:|
| 1 | 1 / 2 / 3 / 5 / 8 / 14 | 95 | 3 | 470 | 3rd for 60 |
| 2 | 5 / 10 / 15 / 25 / 40 / 70 | 475 | 3 | 5,250 | 4th for 300 |
| 3 | 25 / 50 / 75 / 125 / 200 / 350 | 2,375 | 4 | 45,000 | 5th for 1,750 |
| 4 | 125 / 250 / 375 / 625 / 1,000 / 1,750 | 11,875 | 4 | 343,750 | 6th for 12,000 |
| 5 | 625 / 1,250 / 1,875 / 3,125 / 5,000 / 8,750 | 59,375 | 4 | 2,687,500 | At cap |
| 6 | 3,125 / 6,250 / 9,375 / 15,625 / 25,000 / 43,750 | 296,875 | Finish this six | — | At cap |

All prices scale separately in the lab. Travel consumes cash and permanently unlocks the next stop. The songbook, wallet, seats, previous tunes and local repeat progress persist. A seat acts globally. The tuning belongs only to that stop. The best available lineup is selected automatically. No ongoing costs. If all 36 are owned the six strongest are 43,750, 25,000, 15,625, 9,375, 8,750 and 6,250, totaling **108,750/s**. The previous region's top performer survives. A player with only two seats tops out at 68,750/s.

### Odds and exceptions

| Performer, low to high | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Ordinary call | 43% | 27% | 16% | 9% | 4% | 1% |
| Tuned call | 18% | 24% | 25% | 18% | 11% | 4% |

Both rows sum to 100. Base expected raw rate at stop one is 2.36/s and tuned is 3.75/s. These are raw offer averages. They ignore already owned performers, seat limits, guaranteed starters and repeat rewards. At another stop multiply by its base. The opening call overrides the distribution to grant performer 1. In the revised preset the second draw redirects a repeat of 1 to performer 2. Other second outcomes stand.

When performers 1, 2, 3 and 4 are owned, the chance of a missing result moves from 5% to 15% with tuning. When only 1 and 2 are missing, tuning reduces their combined chance from 70% to 42%. A permanent upgrade can hurt a collector on that last stretch. One design revision worth testing is a free switch back to an unlocked earlier tune. The current model keeps tuning on permanently so this issue remains measurable.

**What the upgrade is worth with a real roster.** Suppose the player owns 1, 2 and 3, has two seats and no imminent guaranteed redemption. Income is 5/s. Unseen 4, 5 and 6 improve it by 3, 6 and 12. Ordinary expected improvement per draw is 0.09×3 + 0.04×6 + 0.01×12 = 0.63/s. Tuned is 0.18×3 + 0.11×6 + 0.04×12 = 1.68/s. Buying the third seat adds 1/s immediately. Comparing that guaranteed gain to the next draw is useful. Multiplying the marginal value by fifty draws would be wrong because the cutoff changes after each improvement.

### Repeats and guarantees

Each already known result adds one local credit. A new result leaves existing credit intact. At eight credits grant the highest missing performer automatically and consume eight. No stacking copies, no destructive sell workflow. A player one short of a complete set with three credits needs at most five more draws. If four performers are missing and no credits are banked, the worst case is 32 regular draws. New results only shorten that bound. A successful encore counts as a draw. Elapsed time still depends on the chosen action and missed encores.

This has a downside. The nominal 1% performer can be common in inventories because it is the preferred redemption. Show base probabilities separately from the guaranteed track. If the rarest ordinary animal needs to remain exceptional, reserve an optional non-economic distinction for an achievement. Do not make the mandatory set depend on that distinction.

### Time and skill

An ordinary call costs eight modeled seconds. After the first draw, an eligible encore takes four additional seconds and succeeds 65% of the time. Both calls use the current table. A failed encore leaves the banked result untouched. There is no encore after completing a local set.

Ignoring retirement of the pool and decisions, ordinary throughput is 60/8 = 7.5 draws per minute. Always trying gives 60×1.65/12 = 8.25. The break-even success rate is extra time divided by base time, or **50%**. Below that, a mechanically weaker player is rational to skip the feature. With 30% success, throughput is 6.5. At 100% it is 10. This is exactly the kind of skill gap to check separately by input device.

### When a set fills before departure

The first pass continued drawing already owned animals. The revision replaces that with a guaranteed payment equal to 10% of the current stop's outgoing fare per completed call. It applies only at a fully collected stop with an unpaid onward fare. The band also continues earning. Gigs cannot be farmed on earlier stops after departure in the model. The fare share makes the active path self-adjusting but also links price increases to higher tips. The sensitivity results reflect that link.

## 9. Run the lab

[Interactive HTML](pacing-lab.html) · [All 91 scenario and strategy rows in CSV](strategy-results.csv)

Open the HTML locally. It contains the simulation, all settings and a sample ledger in one file. Select **Revised**, inspect **Tour**, then switch to **No protection**. Compare the median with the time by which 90% have finished all 36. Reset before changing one variable. Try a longer call, slower income, a lower encore success rate and a higher travel price individually.

**Controls.** Call and encore lengths are in seconds. Band income, upgrade prices and fares are percentages of the defaults. Repeat threshold zero disables redemption. The second-discovery switch changes only draw two. The lowest-missing switch changes which performer the repeat track grants. Gig share zero resumes ordinary draws at full sets. The first-pass preset disables both the second-discovery adjustment and gig payments.

**Seven fixed strategies.** All travel immediately at the end of the current action plus any attempted encore when both conditions are met. Seats take priority over tuning if both can be bought. A seat is bought only when the current lineup is full and the next seat is unlocked. A tune is bought only on an incomplete set. Buying occurs after checking travel. Policies are deliberately simple and occasionally make poor decisions.

| Strategy | Behavior | First purchase | Enter stop 6 | All 36 median | All 36 P90 |
|---|---|---:|---:|---:|---:|
| Save | Keep calling, spend only on travel | 1:28 | 11:28 | 15:20 | 16:40 |
| Tune | Buy local tunes | 0:40 | 10:24 | 12:48 | 14:08 |
| Seats | Buy additional seats | 0:32 | 10:24 | 14:40 | 16:08 |
| Both | Buy seats and tunes | 0:32 | 9:36 | 12:08 | 13:20 |
| Encore | Save and try all eligible encores | 1:32 | 10:56 | 14:12 | 15:36 |
| Tour | Both upgrades plus eligible encores | 0:32 | 9:12 | 11:24 | 12:32 |
| Idle | Call to each local quota, then wait for the fare | 1:41 | 19:19 | 28:55 | 33:02 |

Idle still plays to unlock each quota and completes the book afterward. No policy represents a real human. On finishing stop six, all revisit earlier unfinished sets in order with saved credits and tune state. No new purchases or transit delays are simulated during these revisits. Encore strategies continue to use encores. This is why last-stop entry, last-set completion and complete collection have separate clocks.

**Tour at the revised settings.** Median cumulative milestones run 1:32, 3:08, 4:56, 7:00 and 9:12 for arrival at stops two through six. The central 80% reach stop six between 8:28 and 9:56. The last local set finishes at 10:48 median. The typical collection size is 29 on entry to the final stop and 35 when its set fills. Median per-stop time between meeting the local discovery quota and paying the fare is 52, 60, 60, 68 and 84 seconds respectively. These periods can contain productive play. Cumulative time after local sets are completely filled but before travel is 72 seconds median.

**The uncomfortable result.** About 63% of Tour's ordinary and successful encore draws through the end of the last set are repeats. The median is 80 draws through that endpoint. Credit progress does much of the work. If players treat a repeat as a wasted action, the schedule looks healthy on paper and will still feel poor in play.

## 10. Sensitivity tests and what I would change

Each row uses the Tour policy with one adjustment from Revised unless stated. Durations are minutes and seconds. The last column measures time after finishing local sets before travel, including productive gigs.

| Experiment | Enter stop 6 | All 36 median | All 36 P90 | After set |
|---|---:|---:|---:|---:|
| Revised | 9:12 | 11:24 | 12:32 | 1:12 |
| First pass, no gigs or second-draw adjustment | 10:20 | 12:28 | 13:40 | 2:16 |
| Gigs off only | 10:20 | 12:28 | 13:36 | 2:16 |
| Four repeats per redemption | 7:52 | 9:20 | 10:04 | 1:28 |
| Sixteen repeats per redemption | 10:36 | 14:28 | 16:16 | 0:40 |
| No repeat redemption | 11:16 | 22:20 | 32:12 | 0:32 |
| Lowest missing granted first | 9:36 | 12:00 | 13:28 | 1:04 |
| Encore success 30% | 10:20 | 13:32 | 15:08 | 0:48 |
| Encore success 100% | 8:24 | 10:04 | 10:56 | 1:20 |
| Call lasts 12 seconds | 11:12 | 14:44 | 16:16 | 1:00 |
| Band income halved | 11:24 | 13:12 | 14:20 | 2:32 |
| Fares up 50% | 10:12 | 12:08 | 13:16 | 1:52 |
| Upgrade prices at 250% | 9:56 | 12:08 | 13:20 | 1:20 |

**What this says about this model**

- **Bad luck protection matters most to finishers.** Removing redemption delays the median arrival by 2:04 but pushes the full collection P90 out by 19:40. Watching only zone entry would miss the largest effect.
- **Fewer seconds after a set can be a bad sign.** The unprotected version has a smaller gap because so few sets finish promptly. Pair that duration with book completion and total repeats.
- **The second-draw rule has a local purpose.** Gigs alone account for most of the change in the median. Evaluate starter protection with the chance a player sees two different earners in the first two actions. The guaranteed distinct result changes that from 57% to 100% at the opening table. A ten-minute median is a poor measure for a sixteen-second fix.
- **The opportunity cost of skill is visible.** At 30% success the Tour strategy finishes in 13:32, slower than buying both and skipping encores at 12:08. A player doing more can lose time. Test a shorter activity with generous input tolerance, or offer a simpler response route. Never punish a miss by taking away the first answer.
- **Two price changes can hide different problems.** Costly upgrades and high fares have the same full median. Expensive upgrades move the first purchase to 56 seconds. Higher fares keep it at 32. Waiting after filling sets runs 1:20 versus 1:52. The same headline duration hides a different experience.
- **The 12-second variant adds 3:20 to full median.** An extra four seconds of compulsory ceremony can consume far more time than expected. Players continue earning during that time, which partly offsets the delay. Test a shorter repeat resolution before increasing rewards.
- **Winning every encounter is not necessary.** The first version has no reason to keep making calls after completing a region. A paid gig cuts the post-set interval by 64 seconds. Measure whether people actually like doing it. A guaranteed payout does not make a boring activity fun.

### A decision tree for the player

If the local book is complete, take passage when affordable or perform a gig. If the bench already has a valuable performer, compare seat payback with the next fare. With a weak bench, compare the probability of a new result before and after tuning. If the next receipt will redeem the strongest missing animal, take that receipt before deciding. If the base action is quicker than an unreliable encore per expected draw, skip the encore. If the current set has a difficult gap and the next stop is open, the time-efficient strategy can be to return later. The scripted policies do not solve this adaptive optimization. Their differences tell us which decisions deserve an actual player test.

## 11. Reproduction, assumptions and checks

The CSV has 13 settings × 7 strategies. Each cell uses **500** runs, giving **45,500** trajectories for the exported comparison. The same 500 seeds are reused. These are 500 starting random sequences, not 45,500 independent people. Branching decisions consume draws differently. Results are descriptive for the stated policies.

- The HTML contains the readable JavaScript simulation. Trial i starting at 1 uses the low 32 bits of i × 2654435761. Each subsequent random state is (1664525 × state + 1013904223) mod 2^32, divided by 2^32 for a uniform variate. A call consumes the random number even for the forced starter. Encore success uses its own draw before any additional performer. This generator is for reproducible experiments only.
- Earnings accrue using the old lineup over each elapsed time interval. Apply the outcome, grant any redemption and recompute income. Attempt the optional follow-up if eligible. Check travel, then seats, then tune. The Idle policy rounds its wait up to the next whole second. All other modeled waits are explicit actions. Purchases and travel take zero time.
- A local full set replaces calls with paid gigs if enabled and a fare remains unpaid. With gigs disabled, the player keeps making zero-value draws while earning passive income. The last stop ends as soon as all six local performers are owned. Early revisits only resolve missing animals and spend no money.
- All reported time quantiles use nearest rank on sorted runs, taking the 250th for median and 450th for P90. Difference of two medians is a comparison of groups. It does not equal the median difference of paired runs. Repeat percentage is total repeats over total resolved draws through the last set. Guaranteed extras consume no extra draw.
- The full CSV uses seconds. Fields lag1Sec through lag5Sec measure time from meeting each discovery condition to buying its passage. ownedArrival6 and ownedLastSet are cumulative counts. The HTML export is a smaller table for the current settings. The ledger truncates balances for display. All simulated income and expenses retain fractional amounts.
- The simulator checks affordability at purchase, conservation of cash, agreement between active income and the strongest owned set at each exit, and final ownership of 36. I ran the numerical model, exercised all strategies and presets with stubbed display elements and tested the two extremes of the slider ranges together. The browser blocked opening a local file for preview. Layout, native download and actual interaction in a browser remain unchecked.
- **Limitations.** Perfect knowledge, no reading time, no menu friction, no exploration, no quitting, no movement delays, fixed independent success, no network effects, no changing skill and no concurrency. The model has a guaranteed free path. Its completion rates cannot predict real retention. Players may take longer, ignore the optimal route or leave. No numerical targets here are validated by playtests.

## 12. What happens after minute twelve?

The reference games create extended progression through breadth, late upgrades, variants, special sets, events and social comparison. The test economy deliberately runs out of content quickly. It would be a mistake to read a twelve-minute prototype as a release plan.

### Three different purposes for longer play

| Horizon | Player question | Proposed experiment after the basic loop works | What to measure |
|---|---|---|---|
| First minute | Did I cause this? | First answer, second distinct performer, first purchase | Can the player identify the new capability without reading a guide? |
| Minutes 1–5 | What should I buy? | Tune versus capacity versus travel | Can they give a reason for different choices in two inventory states? |
| Minutes 5–15 | What is worth finishing? | Leave early or complete a local set, then return | Which missing result causes a voluntary return? |
| Minutes 15–30 | Can I use what I collected? | Optional concert requests drawing from several stops | Do players change their lineup after finding a strong automatic set? |
| Minutes 30–60 | Can I do something better? | Alternate arrangements of known patterns, personal bests, co-op performances | Replays after rewards are already claimed |
| Later visits | What changed since last time? | Fresh combinations of previously collected animals, a new chapter when ready | Return to a meaningful goal, independent of any login gift |

Only the initial tour is simulated. The remainder are candidate tests ordered by design risk.

### Make the collection useful twice

The biggest weakness of automatic best selection is that it solves the roster for the player. Keep the earning band automatic in the first test. Later, try a separate temporary performance lineup. A request might need one local performer, one rhythm performer and one from a prior region. Let the same animal satisfy only one requirement. Offer only satisfiable requests or clearly indicate the accessible missing source. Do not interrupt income when a player experiments. Test whether people voluntarily recall older animals.

To prevent one dominant lineup, make the objective a constraint rather than a universal multiplier. For instance, a request for three different regions and a request featuring a single complete region favor different collections. Generate and verify at least one solution from actual ownership before showing the request. If there is only one valid lineup, consider it a demonstration. If there are several, observe whether players actually see a choice.

### Introduce copy variation carefully

A later test could add a performance trait to duplicates. Keep the catalog count at 36. Track each species' best result and maintain a separate favorites list. First measure how often an ordinary duplicate becomes a roster improvement. A variant with chance 2% and 1.5× payout multiplies raw expected output by 1.01, yet repeated best-of selection changes its long-term value. At least one such variant appears in about 63.6% of 50 independent copies of that species. A small expected bonus becomes persistent among highly engaged players.

A safer first experiment is a different optional musical part that leaves income unchanged. If players deliberately seek it, collection has value beyond maximizing the wallet. If nobody does, learn that before implementing complex variant storage.

### Bound away earnings by the next decision

Illustrative proposal outside the model. Compute offline payment as the lesser of (saved normal rate × eligible seconds × fraction) and a fraction of the next unpaid fare. At a 50/s rate, 30 minutes away and 10%, the raw amount is 9,000. A 25% cap against a 5,250 fare makes the payment 1,312.50 instead. If a player was already close, the return can complete the purchase. It cannot automatically cross subsequent discovery gates.

Settle income once per absence, preserve a receipt, exclude temporary boosts unless deliberately included and expose the cap in advance. A player at the final stop needs a separate rule, such as stopping fare-based accrual once passage spending is over. Do not silently invent a book reward. Compare return sessions with and without away cash. If returners only collect and leave, the feature has yet to prove useful.

### Resist adding a reset until there is something to replay

At the cap, check which activity expired. If collecting is done, offer uses for old animals. If skill is exhausted, introduce a new performance constraint. If money is meaningless, stop emphasizing income until there is an interesting purchase. A reset that repeats the same 36 outcomes at higher speed may simply erase the only goal the player cared about.

If replay is requested, start with optional timed tours that preserve the permanent collection and use a temporary performance roster. Compare best times within equivalent rule sets. Offer a clean ending and a voluntary restart. No account-wide loss is necessary for that experiment.

## 13. Multiplayer and updates

### What another person adds

1. **Witness.** A friend can see a discovery and how it joins the performance. Test whether they can tell what changed without a global announcement.
2. **Partner.** Try a shared encore where both receive their own reward outcome. Missing a note affects only that person's extra outcome. No partner can cancel a banked result.
3. **Collaborator.** Let a group solve a request with distinct owned performers. Validate eligibility independently for each player. If a partner disconnects, leave a solo completion path.
4. **Competitor.** Only after measuring the above, test optional equal-start challenges with personal bests. Lifetime income primarily measures account age and accumulated advantages.

Do not require a friend for ordinary progression. Do not let someone repeatedly joining and leaving multiply rewards. Use one completion record per eligible participant and performance. Measure solo efficiency separately. A full server should be interesting without penalizing the person who joins an empty one.

### A low-content update sequence to test

- **First update experiment.** Rotate requests using the existing catalog. Record how many unlocks are actually relevant to available players. Replace impossible requests with attainable ones. Make prior rewards available again.
- **Second.** Add a new rhythm or cooperative arrangement. Separate first-time curiosity from repeat attempts after claiming the first reward.
- **Third.** Add a small new region only if players have been exhausting the existing progression. Recalculate the old best lineup's value, the first meaningful replacement and how long a returning player needs to afford the first new choice.
- **Fourth.** Consider rotating optional collections with a permanent completion record separate from the core book. Preserve completed status for prior sets when a new chapter launches.

Before each update, run three saved states through the changes. Use a new account, a player one purchase short and a returning player holding the prior maximum. Check for accidentally invalidated equipment, free skips funded by old balances, unavailable requirements and rewards that can be collected twice.

### Economy discipline

Track coins created by active play, passive band, one-time claims, away payments and events separately. Track money consumed by seats, tunes, travel and optional spending. Once the last meaningful purchase is complete, rising balances are expected. Do not diagnose that alone as price inflation. In a non-trading game the concern is whether future content is skipped. Trading would introduce an entirely different supply and abuse problem.

If monetization is eventually discussed, evaluate the complete free route first. Prefer understandable optional benefits and cosmetics. Avoid making a paid item the only answer to a pacing failure, charging for recovery from preventable data loss or advertising odds that omit the real conditions. No purchase design is part of this model.

## 14. Server rules and data integrity for a future approved prototype

This is an implementation brief. It does not change the existing project contracts. If the team chooses a pivot, agree on its scope and interfaces first. Keep the signed-off numbers in shared config, the deterministic calculations in pure Luau and reward decisions on the server.

### Minimum durable player record

| Field | Purpose | Invariant |
|---|---|---|
| Schema version and rules revision | Migrate and interpret historical balances | Stable IDs, no positional reinterpretation |
| Wallet and accrual remainder | Preserve small rates over time | Nonnegative after accepted purchase, no repeated rounding loss |
| Owned performer IDs | Identity and permanent discovery record | One entry per species in this model |
| Purchased seat count | Global capacity | Two through six |
| Open stop IDs, tune ownership by stop | Permanent access and distribution state | No tune for inaccessible content |
| Local repeat balances | Progress toward determinate missing results | Below threshold while incomplete after settlement |
| Last settlement boundary and prior rate basis | Prevent duplicate passive issuance | Monotonic server time with explicit absence policy |
| Latest transaction IDs and outstanding accepted result | Recover interrupted actions | Idempotent settlement with bounded receipt history |
| Player preferences | Optional accessibility, favorites, volume | No authority over rewards |

Compute active income from owned IDs, config and seats. A cached rate should be checked against that result whenever ownership or capacity changes. A future roster rebalancing should settle prior earnings under the old rate before adopting the new value. Use the smallest required currency unit or fixed-point accrual with a carried remainder. At the very large reference-game magnitudes, a single floating-point value can stop registering small increments. The initial model has no need for exotic suffix arithmetic.

### Transition order

1. **Request call.** Check identity, accessible stop, proximity, current state, cooldown and request shape. Resolve all trusted values from server state. Record the attempt ID and rules revision. Reject overlapping requests.
2. **Settle elapsed earnings.** Price time before any roster change at the existing rate. Duplicate calls with the same accepted ID return the existing result.
3. **Resolve base outcome.** Sample the accepted table and apply any starter exception. A new ID updates ownership. A repeat increments only its local balance. If eligible, consume the required credits and grant one missing entry atomically. Recalculate income. Send a receipt listing cash change, discovery change, repeat progress and the new rate.
4. **Offer follow-up.** Require an eligible base receipt. Validate the input against the server's timing state with a tested latency allowance. Resolve success once. Close the offer on expiry. Never accept a client-declared animal, wallet or success flag.
5. **Purchase.** Settle time, confirm prerequisites and price again, verify the expected prior tier, debit and grant together. Refresh the lineup immediately after capacity changes. A repeated purchase request must not buy the next tier by accident.
6. **Travel.** Verify permanent discoveries and current fare in the same transaction. Mark passage paid only once. Allow free revisits. Only the furthest unpaid passage may generate fare-based gigs.
7. **Interruption.** Reconnect to the last committed state. Recover a stored accepted reward without rolling again. If the server cannot confirm a save, prevent conflicting purchases and make the pending state visible. Avoid assuming that the client saw an animation or clicked a claim.

### Tests before real balances

- Boundary tests at exactly the cumulative probability cutoffs, zero, just below one, fresh first and second pulls, and a fully completed local pool.
- A repeat at seven credits with precisely one missing performer grants exactly one new ID. Replaying that receipt changes nothing. A new performer at seven leaves seven unless the collection is complete, at which point the residual has no spending power.
- An eighth credit completes the current set. The next action is a gig only when onward passage is unpaid. Returning later cannot farm the same fare.
- Load a full two-seat lineup, obtain a weaker discovery, check unchanged rate, then purchase a third seat. The correct former bench performer must appear immediately.
- Settle 10 seconds at 3/s then 10 at 6/s for 90 total. Compare one settlement per frame with sparse settlement at state boundaries. Test the fractional remainder.
- A simultaneous tune and passage with enough money for only one cannot produce a negative wallet. Repeated purchase IDs survive reconnect. A pending receipt survives exit between base result and optional encore.
- Compare touch, keyboard and controller performance on the same pattern, including missed input, held input, high latency, a muted client and interrupted focus. A player can always decline.
- Two players ringing concurrently receive isolated inventories. Leaving a group does not duplicate a completed reward. No globally shared busy flag can block all private progression.

## 15. Measure the player who leaves

Every simulated agent finishes. Real players can quit at any time, so the most important data is often absent from a completion-only report.

### A minimal event plan

| Event | Fields beyond session and elapsed time | Question |
|---|---|---|
| Session began | New or returning, rules revision, input family, prior stop | Are cohorts comparable? |
| Action accepted and resolved | Attempt ID, stop, action duration, base or encore, resolved type, local progress before and after | Did waiting, performance or repetition affect the next action? |
| Encore offered and answered | Eligible, chose, missed or succeeded, response duration | Is this fun, ignored or disproportionately hard on one device? |
| Roster changed | Filled slots, capacity, old and new rate, lowest active, best bench | Did this discovery actually improve income? |
| Upgrade viewed and bought | Tier, price, balance, available alternatives, subsequent change in rate or pool | Can players make an informed purchase? |
| Travel qualified and completed | Separate timestamps for discovery quota, affordability and departure | Is the blocker money, discovery or confusion? |
| Repeat redeemed | Credits spent, missing count, result, previous dry streak | Did the guarantee rescue a stall? |
| Local set filled and gig completed | Time to departure, gigs played, money earned | Did the replacement activity help? |
| Session ended or last observed | Last meaningful action, time since discovery, next requirement | Where did progress stop? |

Use pseudonymous session linkage and aggregate reporting appropriate to the test. No need to capture chat, names, audio or free-form personal information.

### Definitions to settle before testing

- **First independent repeat.** The player starts a second base action without being prompted by the moderator. Divide by everyone who started the test, including those who never found the first action.
- **Repeat recovery.** Among players receiving a first duplicate, measure how many begin another voluntary attempt within two ordinary cycle lengths. Split by whether the duplicate improved something they understood.
- **Meaningful action rate.** Per minute, count discoveries, increases in income, purposeful purchases, departures and completed player-chosen tasks. Report passive ticks separately. A single event satisfying three outcomes should count once for the action metric.
- **Cash versus knowledge delay.** Measure from local quota to fare availability, then from both conditions being met to actual departure. A person knowingly finishing a set may remain by choice. Ask afterward before labeling the delay confusion.
- **Upgrade regret.** Look for players buying a seat with an empty bench who then repeatedly revisit the store or ask why income didn't change. Follow the purchase until the seat's first useful moment.
- **Tail behavior.** Show median and P90 times among completers alongside the fraction of starters reaching each milestone within 1, 3, 5, 10 and 15 minutes. If fewer than 90% of starters reach a milestone by the cutoff, a completers-only P90 is not the population P90.
- **Revisit intent.** Separate a voluntary return to a missing set from mandatory backtracking or a scripted tutorial. Later, distinguish a return solely to collect away money from one that starts a new action.

### First moderated session

Run a small diagnostic round before comparing percentages. Give each participant the same fresh state and one plain instruction to try the game. Avoid explaining the currency first. Capture notes, timestamps and the chosen action.

| Moment | Observe quietly | Ask afterward |
|---|---|---|
| Spawn | Where the player moves and whether they attempt something | What looked possible? |
| First reward | Whether they recognize the new source of earnings | What made the money move? |
| First repeat | Whether they try again, open the book or stop | What did you get that time? |
| First purchase | Which alternative they considered | What did you expect would change? |
| First travel opportunity | Whether they go, stay deliberately or cannot find passage | What did you need to leave? |
| Local completion | Whether they notice the action changed | What would you do if you stayed? |
| End | Whether they choose an extra action with no instruction | What would you come back for? |

Then load two prepared **data states** in the approved test environment. No additional Roblox place is needed. State A has two active performers and an empty bench. State B has a high-value third earner waiting. Give both the same money. If participants always buy the same thing and cannot explain the difference, the capacity decision is failing.

### Experiment priority

1. **Ordinary action.** Test the base call without large bonuses or ultra-rare outcomes. Stop and revise if it needs a jackpot to induce a second attempt.
2. **Repeat comprehension.** Give one known duplicate at a fixed point. Compare visible credit progress with an equally valuable but less explicit credit. Keep expected rewards equal.
3. **Skill choice.** Compare optional encore with a simple immediate retry. Check success and voluntary use by device before changing its payout.
4. **Cash bottleneck.** Compare a paid gig with a shorter fare requirement. Match expected exit time as closely as possible. Ask which gave the participant a reason to keep playing.
5. **Return value.** Only after people independently understand the first tour, add a cross-region request. Check if older performers receive deliberate use after the initial reward.

A few students can identify repeated misunderstandings and obvious mechanical problems. They cannot establish a reliable retention percentage. For larger tests, randomize consistently by player, record the revision, choose one primary outcome and a harm check before looking at results. Include exits and failed attempts. Do not declare a win from an increase in raw playtime alone.

## 16. Smallest useful production sequence

**First slice.** Two stops, six placeholder performers per stop, one ordinary call, an automatic two-seat lineup, local repeat credit, one seat purchase, one tune and one paid passage. Prove that a fresh player can explain their money, make a purchase and reach the second stop. Keep a debug record of each transaction. The six-stop simulator remains a design tool.

**Second slice.** Add an optional encore and measure whether it actually beats or complements the ordinary action for different input groups. Keep already-earned outcomes safe on failure.

**Third slice.** Add local completion gigs and earlier-stop revisits. Test full-set behavior and save recovery. Do not increase the roster to mask a problem with repeated outcomes.

**Fourth slice.** If those checks pass, expand the catalog, add one cooperative request and run the economy with new, returning and near-cap states. Only then decide whether additional regions, copy variants, away income or a recurring event are justified.

### Four prompts for future gameplay work

**Economy review**

> Read the pacing model and the saved results. Treat every number as provisional. Compare capacity, local tuning and saving for passage at an empty bench, a productive bench, one missing discovery and seven repeat credits. Calculate immediate marginal income, probability of a discovery and time to the next passage. Identify dominated purchases. Propose one change and rerun the comparison against the same seeds. No game edits.

**Action review**

> Write a state transition table for the ordinary action and optional encore. Cover acceptance, timing, failure, success, credit redemption, refusal, travel, interruption and reconnect. State what the player can do in each state, what the server can commit and what is already irrevocably earned. Include touch and controller test cases. Keep this as a design proposal.

**Playtest analysis**

> Given anonymized playtest events, reconstruct first independent repeat, time to first meaningful purchase, cash and discovery delays, duplicate recovery, voluntary encore use and exits. Include nonfinishers. Separate confusion from players choosing to stay. Compare devices and flag conclusions unsupported by this sample. Recommend one experiment with the current economy held constant.

**Content review**

> Before suggesting new species, estimate how many current draws improve the roster, how many grant a discovery and how many only advance repeat credit. Calculate the chance that each new region's first answer improves the existing lineup. Propose one use for earlier performers that does not add a permanent economic multiplier. Define a result that would justify dropping the idea.

---

**The pivot decision.** The most convincing result would be a player getting an ordinary repeat, understanding how it helps, making a different purchase because of what they already own and choosing another attempt without a prompt. If that happens in a small test, the team has a concrete reason to invest in a larger collection. Until it does, the model is a way to ask better questions.

