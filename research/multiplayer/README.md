# Multiplayer | What changes when a second person joins?

The design problem is what the second player can change about my next decision. The same game can support several relationships. These are design interpretations, with proposals separated below.

| Relationship | Evidence | What to measure |
|---|---|---|
| Witness | [Garden's creator](https://www.roblox.com/games/15007983050/Grow-a-Garden) explicitly describes showing finds to friends. [Snipe settings](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=41s) distinguish own and other animals. | Does seeing another result lead to a new route, inspection or imitation? |
| Rival | [Egg creator](https://www.roblox.com/games/107778070777162/Steal-An-Egg) includes player theft. [Brainrot guide](https://allthings.how/steal-a-brainrot-roblox-efficient-stealing-events-and-rebirths/) describes a recurring home-protection window. | Time spent defending, cost to recover and exit after loss by account age |
| Collaborator | [Boat event coverage](https://allthings.how/build-a-boat-for-treasure-how-to-get-the-r20-event-badge/) shows searching for a stronger team. | Time until everyone contributes, frequency of switching servers, who controls launch |
| Group competitor | [Pet Sim updates](https://www.biggames.io/post/category/pet-simulator-99) feature clan competitions. | Contribution concentration and participation of new accounts |
| Passive helper | [Egg base snapshot](https://rbxpedia.com/steal-an-egg/guides/base-and-pens/) reports a friend bonus. | Does the bonus create interaction or just a higher balance? |

## Why shared servers can change progression

**An audience** provides evidence that a particular result is attainable. If showing a veteran's income makes the first ten minutes look pointless, compare displaying their next action with displaying only lifetime scale. Ask new players what they think they can do next.

**Competition** creates variable costs. Imagine an unassisted 20-second route worth 100. A contested route pays 180 in 24 seconds but costs another 15 seconds to recover on failure. With success probability p, its expected rate is 180p / (24 + 15(1−p)). It beats five per second only above 195/255, about 76.5%. A route which looks lucrative can penalize low-skill or high-latency players.

**Cooperation** can also impose a cost. A solo return of 100 in 20 seconds is five per second. A guided trip paying each person 135 in 18 seconds can absorb at most nine seconds of coordination before it matches that solo rate. Include invitations, waiting for a friend, failed ready checks and reconnects. A two-person test with the moderator as an expert understates those costs.

**Shared scarcity** changes the supply per person. One prize every 30 seconds divided fairly between six people yields one per player every three minutes on average. With two people it is one per minute. The fairness assumption fails if well-equipped players can always take it. Measure the share of eligible people who leave with nothing and how long they waited.

## Proposed test for the ferry prototype

- **Solo.** Choose a short or long route. Deliver, earn, record discoveries. The entire collection must remain attainable alone.
- **Witness.** A nearby friend can see the route and inspect the last discovery without diverting the owner. The interaction cannot take currency.
- **Partner.** A second player can operate a shortcut while the first navigates. Either can opt out. Grant separate outcomes for real contributions. When someone disconnects, let the remaining player finish on the solo route with their original reward intact.
- **Friendly competition.** Offer an optional identical-start crossing with the same conditions for all. Score the best completed time on that route. Keep lifetime wallet comparisons separate.
- **Mixed experience.** Let an experienced player teach by demonstrating the route. Do not let a large wallet instantly purchase another person's first twenty decisions. Compare time until the new player executes a successful independent crossing.

### Trading and theft are separate projects

Before testing transfers, quantify each item's creation rate, destruction rate, active supply and typical number of copies per account. A permanent 1% outcome becomes less scarce with accumulated rolls. If ten thousand independent eligible draws enter a group, the expected gross supply is 100 before sinks. That does not imply anything about market price. A transfer-only market moves existing units. It does not remove them.

A proposed trade requires stable ownership IDs, clear two-sided confirmation, invalidation on offer changes, transaction receipts, conflict handling, recovery and accessible support. Do not introduce it just to give duplicates a use. A bounded local exchange against a specified missing result is enough for the first test.

If testing loss later, try optional races over unbanked opportunities first. Track time to recover measured in useful play, repeated targeting and whether the disadvantaged player voluntarily re-enters. Exit after losing the first meaningful reward should be examined even when the winner plays longer.

### Test matrix

| Population | Deliberate perturbation | Pass condition |
|---|---|---|
| One player | Empty server for a full opening | No goal requires a missing partner |
| Two new players | Both choose the same opportunity | Each understands the result and can retry |
| New plus veteran | Veteran offers help then leaves | New player can finish independently |
| Four with uneven devices | One late input or disconnection | No rollback of already earned progress |
| Busy server | Simultaneous claim at event close | Each qualified account receives at most one receipt |
| Rejoining partner | Leave and rejoin a shared completion | No double award, no repeated loss |

Compare median solo and party progress per active minute, percentage of sessions with reciprocal actions, exit after conflict, and the slowest participant's contribution. Compare like-for-like experience levels. Friend groups selecting themselves into play do not establish that a bonus caused retention.
