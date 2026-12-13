# Why the animal games feel fast
**Roblox field notes • 12 December 2026 • Research only**

The most revealing detail is a carrot. In [two frames about 0.3 seconds apart](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=15s) the carrot stays near the middle, the floor rushes past it and the number above it goes from 1.02× to 1.65×. Once the player has let go, the game still has something to say about the throw. A few seconds later the screen is answering a different question about the same action. How unusual was it? Then, what is it worth?

**Working hypothesis.** The charm comes from a deliberately crude physical world paired with unusually specific feedback. One action produces a little movie, a collectible, an income stream and a visible reason to try again. Spend the art budget on the few moments when the player is looking directly at the prize.

I sampled public video frames in the opening stretches of three edited recordings, read the creator listings, inspected an index screenshot, and compared published tables. Video times below are positions in those edits. Cuts, commentary, face cameras, subtitles and playback controls obscure parts of the picture. The clips do not establish real time to first catch, drop probabilities, implementation, sound design or retention. I did not join live servers or inspect private game files. Proposed numbers are test settings only.

## 1 / Which games and what keeps the player moving?

| Reference and creator | What the player does | Where the uncertainty lives | What changes the next attempt |
|---|---|---|---|
| [Throw Food For Animals](https://www.roblox.com/games/120219252362013/Throw-Food-For-Animals) · Goofy Chupacabra | Time a throw, follow food into a biome, see an animal arrive, keep earners in a pen or sell extras | Where the food stops, who comes for it and which variant appears | Pull-ups extend reach. Better food affects the potential catch. The next piece of terrain is a preview of progress. |
| [Snipe For Animals](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) · Marde Studios | Choose a visible animal in a lane, reveal the catch, put it to work in the pen | Species is visible earlier. The [community guide](https://bloxron.com/snipe-for-animals) describes bonus dice for size and mutation | Training extends the accessible area. Equipment changes bonus rolls. The pen pays during training. |
| [Steal An Egg](https://www.roblox.com/games/107778070777162/Steal-An-Egg) · and Collect Rare Pets | Take an egg near a guardian, bring it home, incubate, hatch, place a pet, claim discoveries | Will I get home? What is inside? Is it a new entry? Other players can also take eggs. | Speed training, treadmill and home upgrades. [The walkthrough](https://newgame.co.jp/metaverse/en/roblox/107778070777162/steal-an-egg/guide/) distinguishes access speed from the speed needed to escape with a heavy egg. |
| [Feed Eggs for Animals](https://www.roblox.com/games/112999647407417/Feed-Eggs-for-Animals) · Lucky Animals! | Feed moving eggs in lanes. A fed egg hatches a pet. Keep the best earners | Size, mutation and species. The listing names gold, rainbow and ruby | Practice eggs improve distance, food improves throws and index completion awards trails. Listing only, no visual claims here. |

The fourth is my best match for “throw food for egg.” I excluded the [similarly titled monster game](https://www.roblox.com/games/132077119050686/Snipe-for-Animals). Its zone count belongs to another experience.

**The practical difference.** Throw sells the flight. Snipe sells the choice before the reveal. Steal sells the return journey and the wait at home. Feed puts the mystery directly on the moving object. Picking one of those moments for a prototype sets the camera, the animation workload and what a player can understand with sound off.

**The economy has two jobs.** Reach changes what the player can encounter. Quality changes what can happen inside the reachable space. A pen turns time spent comparing, shopping or training into visible earnings. A checklist can reward a low-income discovery even when it will never displace a strong earner. A sale can give a duplicate immediate value. The [illustrated Throw walkthrough](https://allthings.how/throw-food-for-animals-next-update/) places the training bars, stalls, pens and runway together, keeping the distance between these choices short.

## 2 / How many animals?

These are dated counts of entries, with different inclusion rules. A slot, a named animal, a skin, an original mesh and an animal presently visible on the map are five different quantities.

| Game | Defensible snapshot | What the count means |
|---|---|---|
| Throw | [November 17 directory](https://rogames.gg/throw-food-for-animals/animals) lists **182** names. [December 1 table](https://throwfoodforanimals.fun/tools/throw-food-for-animals-animal-index/) contains **266** distinct names with rates. | First source splits 164 regular, 8 shop/egg and 10 named event animals. I counted the second table's rows and unique names separately. The difference of 84 cannot be called 84 newly built models. A [separate map guide](https://www.eldorado.gg/blog/throw-food-for-animals/throw-food-for-animals-maps/) reports 20 maps at its snapshot. |
| Snipe | **144** regular slots across 18 areas, **162** with Mystery, **168** with Scaled | [RobloxGuides](https://robloxguides.org/snipe-for-animals-animals.html) identifies 134 names and counts 18 × 8 regular plus 18 Mystery. [Bloxron](https://bloxron.com/snipe-for-animals) includes six more limited slots. The totals reconcile exactly. |
| Steal | [December 7 index](https://stealanegg.net/egg-index/) gives **142** world slots and **155** limited across 14 event groups | 14 worlds × 8 plus two larger worlds of 16 and 14. **297** entries combined. Some names hidden. The limited section alone exceeds the ordinary catalog. |
| Feed | **32** training eggs and **21** foods in the creator listing | Neither count describes the pet roster. I could not substantiate a species total. |

### The surprising distribution

I grouped all 266 rows of the second Throw table by rarity. Low to high, the counts are Common 6, Uncommon 15, Rare 15, Epic 22, Legendary 22, Mythic 26, Secret 25, Divine 24, Celestial 29, Eternal 19, Cosmic 20, Supreme 24, Sovereign 13 and Astral 6. Only **2.3%** of the names are Common. The Steal world table has **5 of 142** Common but **26** Cosmic. These are counts of designs available in each category. They tell us nothing about how often players receive them.

This is a production clue. The early common set can be small because it recurs often. Players see lots of different higher labels over the course of the game. In Steal, the Forest page has two common, one uncommon, two rare, two epic and one legendary. The [same index](https://stealanegg.net/egg-index/) shows the Snow page starting at Rare. The bottom of the local ladder moves up with the player.

**Visible density.** At [0:20 in Snipe](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=20s) I can distinguish six yellow markers over small yellow animals on the green section, with others deeper in the orange section. At [1:04](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=64s) the foreground contains several body types including a spotted quadruped, two pink ones and a long-eared animal. This is a frame count, with occlusion. No verified spawn cap, pen cap or model count follows from it.

## 3 / Shot notes you can check

### Throw Food · [FoltynPlays recording](https://www.youtube.com/watch?v=55cCOFQ6pzk)

| Jump | What I could see | Design read |
|---|---|---|
| [0:15](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=15s) | Thin luminous trail, small tumbling carrot, white lines across the green track, brown walls with square studs, block trees kept to the edges. Multiplier over a much smaller luck caption. | The stable center and passing lines do most of the work of showing speed. The counter makes an otherwise empty flight consequential. |
| [0:25](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=25s) | Bright translucent green wash, circular contours, tiny colored flecks, spiky blue shape behind the animal. Short angled exclamation above a one-in-62,500 display. | The burst can obscure the model briefly. The probability remains high in the frame. This was an exceptional recorded outcome. It is poor evidence about a normal first roll. |
| [0:30–31](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=30s) | Carrot lies to one side. Bunny occupies roughly a third of frame height. A colored band travels over its body. Its feet go from blue toward pink. A green horizontal glow remains under the odds. Edge streaks point inward. Small multicolor modifier, larger white species name, green $60/s, tiny continue cue. | The environment is still identifiable behind the prize. Color keeps moving after the name is readable. There is a player-controlled hold. |
| [0:37–42](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=37s) | Back to third person. A clover overlaps a wide catch banner. The same glowing animal is small near the avatar, then in a fenced plot with a floating rate. | The prize survives three scale changes. The mutation is a useful identity cue at the smallest size. |
| [1:03](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=63s) | Blurred plot, purple header, red X, three visible gray merchandise columns, large studded carrot, apple and bent banana. One selected with a green perimeter, dark equipped state, lime equip action, orange $150 price, thin horizontal scroll track. | It is possible to see ownership, action and cost in one row without reading a description. Three visible items does not mean three total. |
| [1:13–19](https://www.youtube.com/watch?v=55cCOFQ6pzk&t=73s) | Avatar beside a glowing orange strip, later a tiny red apple sits alone against green ground near a line. | Negative space makes the food easy to locate. The quiet landing creates time to look for an animal. |

The [illustrated meter and catch guide](https://allthings.how/throw-food-for-animals-next-update/) adds a moving slider, a green ideal region and graded timing feedback. It distinguishes a first discovery from an improvement on an owned copy. The [community calculator](https://www.game.guide/throw-food-for-animals/catch-calculator) models landing depth within an area. Treat those as descriptions of behavior. A rising luck display does not prove that all rare probabilities scale linearly by that number.

### Snipe · [Bang Ditz recording](https://www.youtube.com/watch?v=gKhxFUkfiGM)

- [0:05–12](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=5s) · A trail of yellow, dark-edged triangles sits on the checker floor. Left buttons use a red basket and a blue book. A paw sits opposite. Stat and cash start at zero. A small weather image has a countdown. Tall orange walls have a jagged grass fringe.
- [0:20](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=20s) · The next color band is visible before it can be reached. Paired dark openings with stepped pale rims break up the walls. Trees, a short fence, stones and hay give scale. A red boundary label lies inside the view. The floor is the progress bar.
- [0:29](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=29s) · A tiered yellow egg shape fills about a quarter of the picture height. Pale triangular rays spread behind it with isolated gold sparkles. Heavy white bracketed one-in-three odds sit just above. There are black bars in this shot. The edit prevents attributing those bars to the game with certainty.
- [0:41](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=41s) · The modal has a purple striped header over charcoal rows. Separate controls for music, effects, own animals and other players’ animals. A catch notification is still visible behind it. Those visibility choices are worth considering for busy shared spaces.
- [0:55–1:04](https://www.youtube.com/watch?v=gKhxFUkfiGM&t=55s) · The training figure tips and rights itself. A red leave control anchors the bottom. Range is emphasized at top center during training. Later the stat is 9 at bottom left while the tutorial switches from movement to the next action. Cash goes from 77 to 107 across sampled frames. Do not infer a tick interval from an edit.

### Steal · [Restart recording](https://www.youtube.com/watch?v=ATJ8uCuLc0k)

- [0:05](https://www.youtube.com/watch?v=ATJ8uCuLc0k&t=5s) · Speed 10 and $0. Large red arrows with dark edges, home icon over a particular plot, crossed wooden rails, open lime field, tan checker walls. Shop and index are horizontal text buttons. Egg and paw are square icons.
- [0:11–12](https://www.youtube.com/watch?v=ATJ8uCuLc0k&t=11s) · Several little nests and banded eggs of different sizes. A white outline singles out one. A circular hold indicator surrounds the key prompt. Large blue sleeping letters read from the side. The guardian has a state you can see before approaching.
- [0:19](https://www.youtube.com/watch?v=ATJ8uCuLc0k&t=19s) · The object is big relative to the player. A short readiness message sits on it. The pen is mostly empty, so finding the active egg takes little effort.
- [0:55](https://www.youtube.com/watch?v=ATJ8uCuLc0k&t=54s) · A pet label stacks rarity, modified name and $5/s. A detached green +$5 is offset to the left. Nearby an egg has a six-second countdown. The wallet reads $550. Two red badges show 1. One screen contains a rate, a payment, a balance, two notification counts and a timer. They make sense because each lives beside its owner.
- [1:02](https://www.youtube.com/watch?v=ATJ8uCuLc0k&t=62s) · A second view shows how the stepped egg reads beside a tiny pet. Its contour is broad at the belly and pinched toward the top. The grass is quiet enough to carry their shadows.

### Read the [Forest collection screenshot](https://stealanegg.net/_astro/pet-index-forest.RSUsKap4_ZJXPJ4.webp) at two sizes

From far away, look for a cool header, dark frame, vertical landscape, two rows of four colored tiles, progress bar and a larger selected portrait. At close range, notice the black silhouettes retain ears, feet and snouts. Three question marks cover the name. Small oval shadows ground the figures. Rarity is visible before identity. A white rim picks out the owned tile. The selected portrait repeats the same angle against a blue vertical gradient. A green one-eighth bar measures the **local** goal.

The raccoon’s **$45/s** is recurring income. The cash stack **$4.5K** and shoe **+620** are separate claim rewards. In this example the one-time cash equals **100 seconds** of that pet's base rate. The shoe helps access the next area immediately. This makes opening the collection page useful even to someone who ignores completion percentages.

## 4 / Art direction for a fresh production

The following recipes are my interpretation. The recordings cannot identify source meshes, exact font families, shader graphs, part counts or rigging software.

### Read the models in layers

1. **Contour first.** The screenshot raccoon has a broad squared front, two high pointed ears, a dark mask running across both eyes, a projecting square muzzle, short legs and a striped mass behind the body. The carrot is a long stepped orange block plus a contrasting tuft. The apple is almost a red cube with one leaf. The stepped egg approximates a curve using progressively narrower courses. Different subjects use different geometric shortcuts.
2. **Face second.** Large near-black vertical eyes, tiny bright edge or glint, one contrasting patch behind or around them. In the Forest portrait the nose breaks the front plane. At icon scale the dark pattern survives when the small surface detail vanishes.
3. **Material last.** The floor has both large color checks and tiny repeating stud marks. Many props show studs. Broad clean fields on the animals keep faces legible. A thin contour around a figure and a much thicker one around lettering solve different problems. Do not assume every dark edge is a runtime outline.
4. **One diagnostic feature per direction.** Front needs a recognizable face or head attachment. Side needs a strong back, belly or tail. Top needs a distinct width or pattern because a high camera hides short legs. Try a black silhouette test before shading.
5. **Variation needs a hierarchy.** Species changes the outline. Size changes actual scale against a constant landmark. A finish changes color or reflectance. An exceptional effect changes motion or surrounding space. Keep dark eyes readable through all four.

**Example original model brief** · A little wind-up marsh bird with a drop-shaped body assembled from three offset blocks, an oversized flat bill, a bent reed crest, two paddle feet and a crank that turns when it earns. Try a body 2.4 units wide × 1.8 tall × 2.1 deep, a bill projecting 0.8, and two bead eyes about 0.22 wide. Make the crank readable in profile and the crest readable head-on. Use warm ivory, dark plum and tomato red. Check the outline at 48 pixels and again against grass, sky and another pet. These are starting dimensions for an original subject.

**World brief** · Use large changes in hue to explain geography. Leave a broad, calm activity surface. Put repeatable high-contrast props along its perimeter. Give home a landmark visible over a crowd. Make a distant attraction appear smaller through perspective, then let the player eventually stand beside it. Study whether an unfamiliar player can point at home, the activity and the next unlock from one screenshot.

### Type, icons and numbers

The sampled type looks heavy, rounded, wide and tightly set, generally with a dark continuous outer stroke. Counters inside 0, 6, 8 and 9 stay open. Most short action shouts are uppercase. Index headings and merchandise use mixed case. Headlines occasionally tilt. Long values generally stay level. The footage does not establish a particular font file.

| Job | Reference behavior | Original implementation target at 720 px view height |
|---|---|---|
| Main result | White or tinted large lettering with strong dark border, short line | Try 38–46 px with 3–4 px outer stroke and a still resting pose |
| Modifier | Colored word above the main name, sometimes a moving spectrum | 22–26 px, one word and a shape cue. Keep motion off the number |
| Wallet | Lower left, green amount, cash pictogram, compact thousands | 25–30 px, fixed left edge, reserve room for the next suffix |
| Local income | Small green rate attached to pet. Detached gain has a plus sign | 17–21 px with 2 px edge. Suppress distant labels before shrinking further |
| Instruction | Short verb line near actionable space, arrows or key prompt in world | 25–32 px. Change on completed action, dismiss after first success |
| Catalog | Black silhouettes, colored tiles, selection edge and count | 18–22 px labels. Preserve the outline on focus and show status in text |

**Number grammar.** At a glance, distinguish a stock ($3.49K), a rate ($60/s), a change (+$5), a duration (6s), a ratio (1/8), odds (1 in 62,500), a multiplier (1.65×) and an unread count (1). Do not swap these formats between states. Show precise odds only if the server can explain exactly what they mean, including any active modifiers.

**Compact value test cases, proposed.** Keep the exact integer in the detail view. For display, 999 → 999, 1,000 → 1K, 3,499 → 3.49K, 999,999 → 999K, 1,000,000 → 1M. Truncate to three significant digits for spendable values so the display never promises a purchase early. Show exact cost and shortfall at the shop. For a negative delta put the minus before the currency sign. Include a long translated name and a narrow phone in review.

## 5 / How to make a small action feel enormous

**Observed ingredients** include camera changes, a moving luck counter, brief washes, narrow trails, transparent circles, radial spikes, colored flecks, scattered stars, moving body color, outlined text, local cash gains, a held reveal and a smaller follow-up banner. Which pieces are Roblox effects, custom rendering or creator editing remains uncertain. I couldn't isolate clean game audio or track the same floating payment for its whole lifetime.

**Original direction for testing** · Wind-up animals wake up when the player finishes a short rhythm on a toy bandstand. A bird adds a beat to the band and earns tips. The player can hear and see their collection growing. This is a design exercise for a possible pivot, with no change to the agreed Deck of Darts rules.

| Relative time | Animation test | What the player should read |
|---|---|---|
| −160 to 0 ms | Crank draws back 20°, bird compresses to 92% height with feet planted. One quiet ratchet. | My input registered |
| 0–110 ms | Release crank, snap body upward, show a short arc behind the crest. Keep the camera on the stage. | The beat landed |
| 110–320 ms | One pale expanding ring dies away. Body reaches apex and feet trail. A drum hit marks contact on return. | Look here |
| 320–520 ms | Bird straightens, bill opens, crest follows 60 ms late. Name expands from 80% to 108% then settles to 100%. | What joined the band |
| 520–850 ms | Rate arrives on a separate baseline. First discovery adds three paper music notes at the edges. | Why I care |
| After 850 ms | Return controls, leave the bird visible. Subsequent duplicates use a short local tick. | What I can do next |

Add a reduced-motion version with a stable camera, no zoom, static modifier and one fade. Keep the first answer readable even if a second result arrives. A repeat should never require sitting through the full first-discovery presentation.

### Get the money pop right

This is a proposed trajectory, separate from the sampled +$5 still.

- Spawn beside the earner, just outside the persistent text stack. Give it one of three horizontal positions, alternating sides. Keep a clear gap above the rate.
- From 0–90 ms, scale from 0.72 to 1.14 while moving up 8 screen pixels. Settle to 1.0 at 160 ms. Maintain full contrast through 380 ms. Drift another 24 px and fade the fill and stroke together by 620 ms. Keep the baseline horizontal.
- For bursts, combine gains from the same earner over 150 ms. Show at most three nearby gains at once. In a dense group, prefer a single group total. An overlapping +5 and +50 can look like +550.
- Update the real wallet once per confirmed transaction. Visual bursts may be dropped. A server receipt must never be lost or counted again when a tween restarts. If the gain comes from multiple sources, check that the displayed batch equals their sum.
- Give a regular gain a tiny dry tick, a discovery a two-note answer and a major result a short chord. Limit simultaneous ticks. These sounds are suggestions. No reference audio was extracted.

### Movement without a full character animation budget

| State | Suggested pose and mechanism | Failure to look for |
|---|---|---|
| Waiting | Offset idle phase per animal, tiny chest lift, occasional blink or crank twitch | All pets breathing in lockstep |
| Walking | Move the root along the path. Alternate opposite feet, lift only the passing foot, let the head lag turns | A single rigid block sliding over the floor |
| Excited | Crouch, short ballistic hop, foot contact, one damped crest rebound | Uniform scaling lifts the feet through the floor |
| Collecting | Turn toward the source, glance, tip forward, pause at contact, spring upright | The flash hides the reward |
| Special finish | Change body bands slowly while face and income text hold their values | Eyes vanish or text becomes unreadable |
| Distant crowd | Keep broad poses, omit small joints, cap labels and remove ambient bursts | Effects cost grows with every pet in every plot |

### Plausible Roblox construction

- Use authored Parts or original meshes grouped under a stable root. Give feet, bill and crank their own pivots. Share pose names across body families, use different amplitudes. Cast contact shadows or use a light local grounding cue. Test the untreated silhouette first.
- Use [world and screen UI containers](https://create.roblox.com/docs/ui/in-experience-containers) for rates and wallet respectively. Put a label attachment above the highest animated pose, with a separate offset for gains. A [Highlight](https://create.roblox.com/docs/reference/engine/classes/Highlight) can mark the single selected object. Use a [ViewportFrame](https://create.roblox.com/docs/reference/engine/classes/ViewportFrame) for a selected portrait and inexpensive static previews for long lists.
- Use [UI tweens](https://create.roblox.com/docs/ui/animation) on a centered scale container. Stroke text separately from the panel border. Animate one group for the payout so text and outline exit together. Cancel stale animations on reuse. Keep long amounts within bounds before enabling the pulse.
- Reserve [particle bursts](https://create.roblox.com/docs/effects/particle-emitters) for discrete events. Put the broad star shape behind the animal, a small number of flecks in front, and persistent text above both. Reuse emitters. Stop creating effects when the source is offscreen.
- Keep reward selection, ownership, timestamps, balances, purchases and claims on the server. Send presentation data with a unique transaction ID. Never let an animation completion callback award anything. Test two simultaneous claims, reconnect during reveal and an interrupted camera transition.

## 6 / Prompts to hand Astra

These are independent briefs for an original concept. Start with the first two before approving production. For the current repository, keep them as planning exercises until a pivot is agreed.

**Art proof**

> Design three original wind-up wetland animals for a Roblox bandstand. Give one a paddle bill and crank, one a concertina throat and one a shell drum. Draw a front, side and overhead silhouette plan in words. Specify dimensions, pivots, color blocks, face contrast, feet, signature secondary motion and a 48 px portrait crop. Use plastic blocks and stepped curves. Each must be identifiable in solid black. Describe which pieces can be shared and which must be custom. No borrowed models or traced icons.

**Camera and feedback proof**

> Storyboard the first successful beat in six timed poses. Hold the floor fixed through anticipation and landing. Put a single short-lived ring behind the bird, keep the eyes exposed and let the crest lag. Show the name before the rate. Include an ordinary repeat, an exceptional discovery and a reduced-motion version. Mark input acceptance, server confirmation, camera release, every text baseline and the first frame in which the next action works. Explain how the sequence recovers from late confirmation.

**Typography and cash proof**

> Design a Roblox HUD for a toy band with five earners. Show a total, a rate, a gain, a timer and a collection count together. Use heavy rounded lettering with open counters and a dark outer edge. Give each number a permanent home and an unambiguous unit. Specify sample strings, text and outline sizes, anchors, gain paths and overlap rules for 360×800, 800×360 and 1280×720. Include +$5 beside $5/s, a near-million balance, a 23-character name, an obscured earner and ten simultaneous income events. Return a visual test checklist.

**Content and economy proof**

> Plan a miniature collection using three distinct body families with two species each. Give every species a unique sound-making movement and silhouette. Count base models, finish variations and catalog entries separately. Show what a new discovery, an improved duplicate and a weaker duplicate do for a player. Sketch the first five decisions and specify what stays visible between them. Keep all rewards hypothetical, leave paid systems out and identify which design assumptions require playtesting.

**Technical review**

> Review this proposal for Roblox with a server-authoritative economy, local effects, touch and controller support. Produce a data-flow diagram, the minimum state for a confirmed result, race-condition tests and an effects budget. Explain how to handle a late result, double claim, skipped reveal and an offscreen earner. Identify any contract or persistence changes that would need team agreement. Do not edit the current game.

## 7 / What would justify a pivot?

For a 3–5 person team I would first test a single stage, three original animals, one earning event and one improvement the player can see. Split ownership between model/pose, client UI/effects, and server/data. A fourth person can own layout and a fifth can observe new players. The current project's outlined number and button conventions in D-51 are worth retaining for the test. A persistent collection economy would change the scope materially.

1. Show the scene for five seconds with sound muted. Ask where to go and which object can be used. Record where people tap first.
2. Show the result for one second. Hide it and ask what appeared and what it earns. If they remember only confetti, remove an effect layer.
3. Give a second copy. Ask what improved. Check whether the player can distinguish the recurring rate from the deposited cash.
4. Compare a plain reveal and a staged reveal with identical rewards, alternating order. Measure time to voluntary second action, missed labels and early dismissals. Avoid treating a spectacular rare clip as the baseline.
5. Inspect a full scene on a phone, controller and desktop with several players. Count overlapping labels and missed prompts. Compare frame time with effects off and on. No such performance or player test was run for this report.

**Decision rule to discuss.** Before commissioning a large roster, look for players who can explain the prize, find the next improvement and choose to repeat an ordinary attempt without prompting. If they only repeat when given an exceptional roll, the ordinary action needs more work.

**Remaining research gap.** A clean, unedited capture from fresh spawn through several ordinary cycles with visible input, original audio, the full index and a populated pen would allow frame-by-frame measurements of gain lifetime, camera easing, walk cadence, typical wait, sound layering and concurrency. Public edits do not justify precise claims about those details.

