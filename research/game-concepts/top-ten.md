# Ten games worth testing | Gameplay lead's shortlist

**Start with Toad Taxi. Test Pull a Parade alongside it.** The first asks whether a satisfying landing carries the loop. The second asks whether building a group in public does. Raindrop Relay is the strongest alternate if the team enjoys designing puzzles. All names are working names.

## How the list changed

I started with the [36-concept screen](candidates.csv), examined the top thirteen in more detail and compared nearby Roblox creator listings. The links below support the descriptions of neighboring games. They do not establish market size, execution quality, active users or demand. No exclusivity or name clearance is implied. My final order is a design recommendation for a small team making a casual, mobile-first animal game.

For the second pass I favored an action that is understandable from across a room, creates a visible collection, rewards an ordinary attempt, and gets more interesting when another player arrives. I penalized extra simulation complexity and concepts where all the interesting decisions already appear together in a close reference. I used ties in the initial screen to compare different kinds of play. This is why a 65-point parade moves above a 69-point puzzle.

**Common prototype assumptions.** Each proposed cycle time below includes the next chance to act. It is a target for a test, not a measured average. First discovery is reliable. Owned animals do something visibly useful. A repeat can advance a selected missing entry. Earlier progress stays banked. Keep solo play viable. No paid boosts, real-time waits, resets or detailed art are needed for this comparison.

| Rank | Working title | Action before the first reward | Target cycle | First thing to prove |
|---:|---|---|---:|---|
| 1 | Toad Taxi | Release a jump to collect a passenger | 6–10s | A near miss teaches the next jump |
| 2 | Pull a Parade | Steer through a fork and recruit followers | 12–20s to first bank | Players voluntarily extend the line |
| 3 | Raindrop Relay | Angle a leaf to fill a pond | 5–9s | A single correction feels deliberate |
| 4 | Burrow Builder | Turn a tunnel tile ahead of a digger | 8–12s | Route changes beat digging faster |
| 5 | Snowball Nursery | Roll to a requested size and bank | 10–16s | Sometimes stopping small is right |
| 6 | Acorn Couriers | Switch branches to reach a nest | 6–10s | New destinations change the route |
| 7 | Ferry the Flock | Dock, load and choose a crossing | 12–18s | A detour has a real opportunity cost |
| 8 | Conveyor Café | Divert a plate to the right animal | 4–8s | An imperfect order is recoverable |
| 9 | Festival Switchyard | Reunite two passengers at a station | 8–14s | Players predict the next junction |
| 10 | Stack a Caravan | Balance two packages and depart | 15–25s | The second packing attempt is different |

## 1. Toad Taxi

**What the player sees.** A frog, two lily pads and a tiny animal waving for a ride. Hold to stretch the landing distance, then release. Touch down beside the rider and it climbs on. The next jump takes it home or picks up a compatible second rider. The return trip is where the player decides how ambitious to be.

**Why this version.** [Jump for Animals](https://www.roblox.com/games/126870639873289/Jump-for-Animals) describes vertical access, egg recovery and training. [Launch For Animals](https://www.roblox.com/games/118763839690303/Launch-For-Animals) rewards distance and collecting at the landing. [Carry a Frog](https://www.roblox.com/games/79944323076212/Carry-a-Frog) uses partnered obstacle traversal. [Next Passenger](https://www.roblox.com/games/114017027100236/Next-Passenger) uses the destination to set up a story. Our reason to play is **precision and chaining**. A full-power jump should frequently miss the best passenger.

**First 30 minutes to test.** In the first minute, a forgiving stationary pickup, an automatic return and a visible first fare. By minute five, choose a sure single delivery or a second pickup. Introduce a slow moving pad only after two deliberate landings. Through minute fifteen, choose an extra seat or a wider landing margin. During the second half, a rider acquired earlier can request a stop in another pond. Travel should change the pattern of jumps.

**Economy.** A delivered species joins a home stop and earns fares. Additional copies improve familiarity toward a chosen passenger. More seats pay only if the player can chain rides. A wider pad improves consistency. Access to a longer route is a third purchase once both initial options are understood.

**A numerical check.** A single fare of 24 every eight seconds yields 3/s. A double trip taking 14 seconds pays 60 on success and preserves 24 otherwise. Expected rate is (24 + 36p)/14. At 50% reliability the choices tie. At 75% the chain pays about 3.64/s. If a miss adds six recovery seconds the break-even becomes two thirds. This is why a nearby recovery pad is an economy decision.

**Multiplayer and build.** Share the pond but keep pickup eligibility personal. A friend can complete an optional relay on the next pad. Use a small number of deterministic landing sockets and a stationary practice route. Validate landing and rewards on the server. Prototype one pond, five pads, three rider types, two upgrades.

**Drop or revise if** players always hold to the maximum or cannot predict short versus long after three tries. Remove moving pads first. Do not cover inconsistent landings with bigger rewards.

## 2. Pull a Parade

**Pitch.** Run through a street and animals fall into line behind you. A side street adds a new family, a shortcut reaches a bank and a narrow alley forces the tail to take a wider turn. Choose when to march home.

[Be a Snake](https://www.roblox.com/games/138749195186845/Be-a-Snake) illustrates visible growth and competitive movement. Here length is both a recognizable achievement and a routing constraint. The player is shepherding a collection. Banked animals are permanent. Stragglers wait at a nearby rendezvous instead of wiping out the whole run.

**Pacing.** Recruit immediately on a straight path. Put the first voluntary bank just before the first fork. At five minutes offer a wide route for a long line or a short route for a missing species. At fifteen introduce requests such as bringing one swimmer, one flyer and one runner together. By thirty let two parades pass through synchronized gates for a shared, nonessential flourish.

**Progression.** A longer whistle recruits from farther away. A tighter formation shortens the line. An extra leader preserves one small group through a detour. Avoid an upgrade that improves all three. Home income comes from completed groups. Ordinary repeated followers remain helpful for requested group sizes.

**Build and test.** One loop, two forks, six types and a return plaza. Store recent path samples and place cosmetic followers along that path. Authoritative state needs the group membership and checkpoint order, not one physical character for every follower. Test two crowded lines passing on a low-end phone. Track bank size, chosen extension, abandoned tails and time to recover. Cut the growth cap if players cannot tell who belongs to them.

## 3. Raindrop Relay

**Pitch.** Move one leaf, bounce a falling drop into a pond, wake the animal living there. The last leaf angle remains for the next attempt. A missed drop draws a path the player can reason about.

[Grow A Water Garden](https://www.roblox.com/games/83015261285095/Grow-A-Water-Garden) connects water, plants and pets. [Drain Simulator](https://www.roblox.com/games/90235969904609/Drain-Simulator) uses water to solve environmental problems. [Guide the Cats](https://www.roblox.com/games/137470996894512/Guide-the-Cats) demonstrates touch paths with collision constraints. A single drop and one adjustable deflection keep this proposal tractable.

**Pacing.** First try has three snapped angles. The next target requires moving one step. By minute five choose guaranteed water in a near pond or split a drop between two thirsty ponds. Add a second leaf by minute fifteen. Later switch which pond needs water while keeping the same geometry. Let the player rescue a nearly full pond before tackling a difficult one.

**Progression.** Broader catchment protects misses. A splitter creates solutions. Species can request different flows or let a previously filled pond pass a surplus drop to its neighbor. Ensure every selected layout has a reachable route with current equipment.

**Build and test.** Start with six sockets, three angles and three ponds. Use deterministic arcs and an enumerated reachability check. No fluid simulation. Optional pairs take one leaf each. Record whether players deliberately correct the second attempt and how often they reuse an identical solution. If all solutions become static, change objectives before adding more levels.

## 4. Burrow Builder

**Pitch.** A mole moves through a small grid. Rotate the next bend to reach a hidden animal, a supply pocket or a return tunnel. Tracks ahead hint at what lives there.

[Dig for Animals](https://www.roblox.com/games/112864568914230/Dig-for-Animals) already combines depth, improved tools and pets. [Toy Trains](https://www.roblox.com/games/17367418320/Toy-Trains) demonstrates changing a route with a button. Here the meaningful upgrade is seeing or changing the next junction rather than merely increasing digging speed.

**Pacing.** Pause at the first two bends until the player picks. Then introduce a moving approach with a generous timeout. By minute five a side pocket creates the first detour. Through minute fifteen let the player buy another preview tile or a spare redirect. Later create short multi-room rescues with a choice between banking and exploring.

**Economy and return.** Rescued residents staff the burrow. Repeats gradually reveal an unexplored chamber. A collapse returns the digger to its last support, preserving previous discoveries. A friend can mark a possible route but cannot force a turn.

**Test.** Use a 5×5 grid with authored valid routes and no terrain destruction. If the primary reason for failure is not seeing the next cell, slow the approach. If every player takes the same turn, change the opportunity costs.

## 5. Snowball Nursery

**Pitch.** Roll a snowball down a short slope. A small, medium or giant snow animal wakes up depending on the size you bring to a nest. The valuable skill is knowing when to leave the snow.

[Roll the Biggest Snowball](https://www.roblox.com/games/99895929846748/Roll-the-Biggest-Snowball) already advertises downhill growth, stages, pets and resets. Our route needs frequent, rational reasons to stop growing. A particular nest might need a tiny ball to fit under an arch while a larger one requires the long slope.

**Pacing.** Give an early open nest. Offer a second size band after one successful delivery. At five minutes let the player divert into snow or cross a patch that sheds excess size. Later chain a small and large request by splitting the ball. Make missing the requested size pay a smaller ordinary fare with a clear explanation.

**Progression.** Invest in narrower steering, a size brake or an additional nest. New species introduce target windows, not strictly larger numbers. A friend can set an optional target while watching a run.

**Test.** One slope, three lanes and three size bands. Compute size by traversed segments so the exact result is repeatable. Track the distribution of sizes chosen when small and large options have comparable value. If maximum size wins every time, the premise has failed.

## 6. Acorn Couriers

**Pitch.** Release a tiny courier at the top of a tree. At each fork, tap left or right. Deliver the acorn to the nest asking for it, or take an extra branch to pick up a surprise passenger.

[Guide the Hoppers](https://www.roblox.com/games/102332733977326/Guide-the-Hoppers) uses paths and [Toy Trains](https://www.roblox.com/games/17367418320/Toy-Trains) uses direct junction control. Acorn Couriers trades free drawing for quick decisions with one visible branch of advance information. A decision should take longer to understand than to input.

**Pacing.** Begin with a single fork. Then present a common destination and a route toward a missing resident. By minute five, a courier can carry two orders. Add an alternative route back to an earlier nest by minute fifteen. In the last portion of the opening, reorder destinations and reveal requests early enough to plan.

**Economy.** Pay on successful delivery. A nearby incorrect nest forwards the parcel for a reduced fee. Spend on extra route preview, a second pouch or a return shortcut. A complete family starts sending multi-stop requests. Let a friend dispatch another courier on the same tree without reserving the only path.

**Test.** Prototype a directed graph of seven junctions, four nests and two seed types. Instrument route choices across repeated layouts. If the route is memorized, change who wants the delivery rather than adding longer branches.

## 7. Ferry the Flock

**Pitch.** Bring animal commuters across a changing chain of islands. Load the near passenger now, hold a seat for a connection or take a longer route with two stops.

[Sea Rescue Tycoon](https://www.roblox.com/games/127197559284454/Sea-Rescue-Tycoon) already sends survivors back to a productive settlement. [Lifeguard For Animals](https://www.roblox.com/games/105940114108544/Lifeguard-For-Animals) already combines animal rescue, transport and an extensive roster. A plain rescue-to-income game has substantial overlap. I moved this below the first-pass leaders. **Only pursue it if passenger connections are the draw.**

**Pacing.** Dock at a forgiving pier in the first trip. On trip two, show two riders sharing one destination. Introduce a single transfer after five minutes. By fifteen, the seat-versus-speed decision should depend on the active route. By thirty, old ports can supply passengers needed for a joint excursion.

**Economy.** The [multi-session model](../simulations/README.md) gives a starting point for the rewards, not a test of real docking. Its 80% assumed success produces a 51:12 full median against 70:48 at 55%. Keep practice and recovery available. A private arrival claim prevents another player from emptying a pier for everyone else.

**Test.** Three docks and a fixed travel spline, one two-seat boat and one optional connection. Compare waiting for another rider with immediate departure. If the best strategy is to follow one route continuously, remove a route until the remaining choice matters.

## 8. Conveyor Café

**Pitch.** Food glides toward a fork. Tap to send a plate to one of two waiting animal guests. A correct order invites that guest back with a different request.

[Work at a Pizza Place](https://www.roblox.com/games/192800/Work-at-a-Pizza-Place) uses team fulfillment. [Make a Sushi](https://www.roblox.com/games/82471444669675/Make-a-Sushi) emphasizes hands-on food preparation. This project would live at the decision point between ready plates and customers. Avoid building a second cooking game before testing dispatch.

**Pacing.** Start with one animal and one plate. Add a second guest and one repeatable wrong-order recovery. Around five minutes let a player hold a plate for a guest arriving soon. Later introduce pairs that want consecutive dishes. By thirty let another player manage a second lane that can pass plates into the first.

**Economy.** Extra buffer space helps planning. A faster belt creates more opportunities but should be optional because it also reduces input time. Regulars create new order combinations. The special order of a returning guest can advance discovery of a friend. A missed plate loops once before leaving.

**Test.** Two tables, three dishes, one buffer and one switch. Compare success after five attempts, usable decision time and the length of failure chains. Stop escalating when one miss routinely causes the next three.

## 9. Festival Switchyard

**Pitch.** Two toy trains bring animal friends from opposite directions. Change one junction so both arrive at the same festival stage. A good dispatch produces a new performing pair.

[Toy Trains](https://www.roblox.com/games/17367418320/Toy-Trains) explicitly offers track routing and shared play. [Band Rivals](https://www.roblox.com/games/108674465993409/Band-Rivals) uses gigs and audience rewards. Pair compatibility is the proposed reason to care about a junction. Players should be able to explain the intended match before touching the switch.

**Pacing.** Teach one arrival, then add a waiting partner. By minute five an unmatched passenger can wait on a siding. At fifteen let the player decide which performance to complete first. Later offer multiple valid pairings with different benefits. A missed connection goes around a short loop instead of crashing.

**Economy.** A siding preserves options. Earlier schedule visibility improves prediction. A new festival stage allows parallel shows. Recurring passengers are still needed for new combinations. A spectator can choose a request, with the driver retaining control.

**Test.** Six performers provide fifteen unordered pairs. Author just a few pair categories so every new performer does not require bespoke work with every other one. If spectators cannot predict the outcome, simplify the switch before expanding.

## 10. Stack a Caravan

**Pitch.** Load a tiny caravan with animal passengers and odd-shaped cargo. Place a heavy box high to fit one more passenger, or lower it to survive a bumpy shortcut.

[Build and Deliver Packages](https://www.roblox.com/games/108447619050035/Build-and-Deliver-Packages) advertises configurable trucks, cargo and challenging terrain. [Build a Boat](https://buildaboatfortreasurewiki.wiki/guides/beginner/) provides a useful comparison for saved revisions. The smallest viable game here is two or three packing choices followed by a fast, reproducible test. The full vehicle editor is out of scope.

**Pacing.** Try a preloaded cart and one movable crate first. Let the player repair a failed arrangement immediately. By minute five add a passenger with a placement preference. At fifteen allow a choice between a longer stable route and a narrow shortcut. By thirty, challenge a friend with the same cargo manifest and compare deliveries.

**Economy.** Pay for each arrival. A dropped crate costs its own bonus and leaves the remainder valuable. A low rack helps stability. Extra space helps large orders. A familiar passenger can supply a repeatable cargo contract. Save the working layout and allow one-tap changes.

**Test.** Four sockets and three weights are enough. Use a deterministic stability calculation and match visible movement to it. If players blame randomness, can never predict the failure, or spend longer repacking than enjoying the trip, drop the concept.

## Three choices I would park

- **Call a Band.** [Grow a Singing Zootopia](https://www.roblox.com/games/81819380850843/Grow-a-Singing-Zootopia) already advertises singing animal collection and income. [Terra Mania](https://www.roblox.com/games/112733106185735/Terra-Mania-Collect-exotic-pets) describes attracting creatures through songs or rhythms in addition to other methods. The original band's economic research remains useful, but the hook needs clearer separation and muted play is harder to solve.
- **Pocket Rainstorm.** Competes with Raindrop Relay for the same playtest. Splitting a cloud across many plots makes it harder to tell which decision mattered. First establish that one visible drop is enjoyable.
- **River Quilt.** Flexible bridge geometry adds construction edge cases before validating the simple placement choice. Stack a Caravan can test adjustment and replay with fewer dependencies.

## Which one should get the first weekend?

Build Toad Taxi and Pull a Parade with the same temporary animals and a shared wallet. Keep a separate Raindrop Relay paper test ready if neither earns a second voluntary attempt. These are research recommendations only.

| Test | Hold constant | Record |
|---|---|---|
| First five seconds | No spoken instructions, equivalent starting position | What the participant tries first |
| First five results | Same sequence of ordinary economic values | Time to repeat, time to understand and early exits |
| First upgrade | One consistency option and one capacity option | Whether the reason for buying matches what changes |
| First miss | No permanent loss | Time to another useful decision and deliberate adjustment |
| Friend enters | No cash multiplier | Did the player change route, invite help or show a result? |
| Free choice | Both prototypes available, no extra unlock | Which game gets another attempt and why? |

Counterbalance the order. Keep the first test short enough that everyone can try both. Do not interpret a handful of friends as a retention estimate. Pick the winner that generates an intentional adjustment and a voluntary retry after an ordinary result. If performance depends on one exceptional reward, repeat with an ordinary sequence before commissioning content.
