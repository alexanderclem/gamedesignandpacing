# Which action earns another try?

**[Mine a Rock for Gems and nine other one-action games](mine-a-rock-for-gems.md)** · December 13 · Ranked concepts and prototype pacing

**[December 12 chart analysis and revised top ten](trend-shortlist-2026-12-12.md)** · [Earlier shortlist](top-ten.md)

[36 candidates with scores and individual risks](candidates.csv)

These are proposed working titles and mechanics. Originality here means independently brainstormed. Titles have not been cleared for publication. Scores represent my design judgment before testing. The ranking is useful for choosing unlike prototypes, not forecasting success.

## Selection rule

Each dimension ranges from 1 to 5. Use 1 when substantial extra design work or instructions are required, 3 for plausible with caveats and 5 when the action itself provides the benefit. The unweighted sum is out of 45. The second score emphasizes the gameplay lead's priorities.

| Criterion | Weight | Evidence that could justify 5 in a real test |
|---|---:|---|
| Clarity | 1 | Can explain the objective after five seconds |
| Touch | 2 | One comfortably reachable action, no precision cursor dependency |
| Input simplicity | 1 | Can take a first turn without a control lesson |
| Agency | 3 | Can predict and deliberately change a result |
| Upgrade depth | 1 | Two options change different decisions |
| Collection | 1 | New entries have a use beyond a count |
| Spectator appeal | 1 | A bystander can recognize a close outcome |
| Low expansion cost | 2 | New challenges reuse established systems |
| Ordinary replay | 2 | Chooses another try without an exceptional reward |

Weighted maximum is 70. Each of the top two loses one point for spectacle. A two-point reduction in assumed agency would cost six weighted points and drop either below several alternatives. Treat small differences as ties. Neither leading idea has been playtested.

## A. Toad Taxi · 44/45, 69/70

**Pitch.** Hold to charge a jump. Land beside a waiting rider and take them to a lily pad.

The first decision is whether to bank a nearby delivery or attempt a moving landing that serves a second rider. A short landing can put the player on an intermediate pad with an extra hop instead of erasing the entire route. The first practice route should demonstrate that recovery. The next route moves the destination while leaving the player's controls alone.

- **Ordinary play.** Charge, release, see the landing error and adjust. Test a stationary target first. A player who just missed should be able to say “earlier” or “later.”
- **Progress.** Choose a wider landing margin or access to longer crossings. Extra reach should preserve the ability to make short hops. Do not force relearning the entire timing curve after a purchase.
- **Collection.** Riders can request a preferred stop. A familiar rider can offer a route the player has not tried. Keep income separate from the active challenge so choosing a favorite does not silently cut earnings.
- **Expansion.** Alter pad motion, shortcuts, current and rider order one at a time. Leave at least one reliable path. Other players can watch the same crossing without blocking it.
- **Failure criterion.** If players feel that two matching releases land differently, remove moving pads and compare device conditions before changing the economy.

## B. Raindrop Relay · 44/45, 69/70

**Pitch.** Move one leaf. Send a falling drop into a thirsty pond.

The first layout makes the consequence of moving the leaf obvious. A second offers a safe pond and a split path. A third changes the drop origin, leaving the prior solution visible. The next attempt starts from the previous leaf position, making each miss useful. Try discrete sockets before free dragging on a small screen.

- **Ordinary play.** Choose, watch the bounce, correct one thing. A drop that lands in a shallow side pool advances a small recovery objective.
- **Progress.** Unlock a second leaf or a broader receiving pond. One increases possible solutions, the other increases consistency. Verify that the new piece opens routes that were actually impossible.
- **Collection.** Different pond species prefer different flows. Allow an older resident to contribute to a new route. Avoid random outcomes that contradict where the drop visibly landed.
- **Expansion.** Recombine positions from a validated layout library. Check that every generated objective has a reachable solution. Store the last known working arrangement.
- **Failure criterion.** If players solve once and then press the identical button without looking, vary the next objective or test the alternative concept. A longer grind will not fix a solved puzzle.

## C. Ferry the Flock · 42/45, 65/70

**Pitch.** Dock a ferry at islands, bring back passengers and add their earning power to the home terminal.

A third test is useful if participants prefer planning to precision. Take a short safe crossing or wait for a profitable connection. Change tide or passenger demand before adding more currency tiers. A failed trip can salvage a small fare. The [simulation](../simulations/README.md) studies the economy behind this idea. It deliberately simplifies execution into a success probability and does not simulate physical docking or player route decisions. It is not evidence that the activity is enjoyable.

## Head-to-head test

Start with gray boxes, two routes, one input and an identical bank of ordinary results. No rare prizes or daily offers. Counterbalance A then B versus B then A. For the first block, fix the outcome sequence for completed tasks to isolate learning. For the second, let skill change the result and log why people switch.

1. **Five seconds.** Ask the participant to act without an explanation. Record what they think the target is.
2. **Three attempts.** Ask for a prediction before attempt three. Score whether they can intentionally shorten a jump or redirect a drop.
3. **Five ordinary successes.** Offer a choice between consistency and reach. Ask what changed after the next attempt. Use equivalent opportunities and fixed prices.
4. **First failure.** Measure time to another meaningful choice. Track whether they change the relevant input, repeat blindly or leave.
5. **Free choice.** Give a neutral option to stop or choose either game again without additional rewards. Record the choice and reason. Do not let the moderator recommend a favorite.

Compare voluntary replay, errors by input family, successful prediction and player explanation. If replay differs only when exceptional rewards are enabled, the deciding variable is likely the prize. If both have poor independent retries, test one of the planning-oriented candidates before expanding either.
