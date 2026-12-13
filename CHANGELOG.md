# Changelog

All notable changes to Timber Tycoon are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project uses [Semantic Versioning](https://semver.org/).

## [2.67] — 2026-12-13

**Price audit.** After a Replant, costs and rewards are checked against forest value so nothing on a buy button comes back as pocket change. One line was still doing that. A save from v2.66 still loads. The first minutes of a run match v2.66. Logs stay raw material and are never sold.

### Fixed
- **The Loading Dock said "+0/s" after a Replant.** The dock's price already follows forest value (and, after a Replant, at least a short stretch of income). The benefit line under it did not. It multiplied 2% by the coins you were earning that second. A new run starts that number at zero, so the line read "≈ +0/s" beside a real price. Once forest value is above ×1, a quiet run uses the same income the price uses. If that 2% would still be only a fraction of a coin, the figure is left off instead of printing 0. A first run still shows the old line, including +0/s before the first sale. (`js/shipping.js`, `shDockPerSec`)

### Added
- `test/v267.py`, run by the pull-request check. It builds a late factory, Replants 1, 3 and 6 times, and compares every coin price, workstation, manager, foreman, order, daily, village request, seasonal contract and export reward with the same number on a first run. A price that does not grow with forest value fails the check. Research points, Seeds, village goodwill, the sale price of one good, and the 40-log first Sawmill stay as they were. Desktop click and iPhone 13 / Pixel 7 touch open Shipping and read the dock line. Release shots in `screenshots/history/v2.67/`.

### Unchanged
Recipes, building costs, order rewards, and the first minutes of a run. A save from v2.66, v2.65.2, v2.63 or v2.24 still loads. Logs stay raw material and are never sold. Photo mode stays dropped.

## [2.66] — 2026-12-08

**Yard detail.** The late-game yard is no longer a bare paved band. Each built workshop keeps a small stack of its own goods, the fence has hedges, planters and benches, and a pickup, a hand cart and a pallet jack sit in the empty bays. Prices, recipes and the opening of a run are unchanged. A save from v2.65.2 still loads. Logs stay raw material and are never sold.

### Added
- **Workshop stacks** (`js/yarddecor.js`). A built Phase 1, Phase 2 or Premium workshop gets a pallet and a few crates in that building's product colour. They appear only once the workshop is built, and they grow in four steps as the level crosses a milestone (the same idea as a stock rack's fill steps).
- **Fence-side greenery and parked pieces.** Low hedges, planters and benches follow the inside of the Premium fence. A pickup, a hand cart and a pallet jack sit in open bays. A lamp and a bin stand on the cleared grass by the fence. Worn paving is a slightly darker tint between each door and the aisle. Grass tufts and a few rocks fill the empty grass margin.
- The stacks, greenery and vehicles are cached pictures (`liveSprite`, ids `ydc:` and `yds:`). The worn tint and the grass are painted into the ground chunks (`ydChunkTag`). A settled frame only blits them. Low graphics skips the extras. The late-game phone fit view skips the sprites, so they stay off the bottom bar.
- `test/v266.py`, run by the pull-request check. Release shots in `screenshots/history/v2.66/`.

### Changed
- `tools/bench.py` late-game frame cost, average ms, before → after: day-fit 14.94 → 14.43, day-zoom 8.83 → 9.08, night-fit 17.06 → 17.36, night-zoom 12.14 → 12.00. The same view with the props switched off is 5.80 ms against 5.90 ms with them on.

### Unchanged
Recipes, building costs, order rewards, and the first minutes of a run. A save from v2.65.2, v2.64.2, v2.63 or v2.24 still loads. Logs stay raw material and are never sold. Photo mode stays dropped.

## [2.65.2] — 2026-12-07

**Scene labels.** On a full factory the level tag and the production chip of one building no longer cover each other, a Phase 1 chip no longer sits on the next roof, and the notes by the Research Lab no longer pile up. Prices, recipes and the opening of a run are unchanged. A save from v2.65.1 still loads. Logs stay raw material and are never sold.

### Fixed
- **A building's level and its status sat on the same spot.** Each built building now keeps the level tag above and the status chip below, shifted off the lane, so both stay readable. Phones at the fit zoom still hide info-only tags. (`js/labels.js`, `bldSlots` / `bldLabels`)
- **The lot tags by the Research Lab stacked.** Unbuilt campus tags start in one column, and every screen-space pill is placed by priority. A higher label keeps its anchor. A lower info-only label steps aside, or hides when it still cannot find a gap. Alerts, level tags and status chips stay. The layout is cached, so a settled view does not lay it out again. (`js/labels.js`)

### Unchanged
Recipes, building costs, order rewards, and the first minutes of a run. A save from v2.65.1, v2.64.2, v2.63 or v2.24 still loads. Logs stay raw material and are never sold. Photo mode stays dropped.

## [2.65.1] — 2026-12-06

**Test stability.** Five checks that had been failing since v2.64.2 now pass on their own and in the worker pool. Prices, recipes and the opening of a run are unchanged. A save from v2.65 still loads. Logs stay raw material and are never sold.

### Fixed
- **Two cargo drones could land on the same pad spot.** When all four spots were already reserved, a drone that was ready to come home was sent to its own number anyway, and it set down on the drone already there. It now waits above the workshop until a spot is free. (`js/drones.js`)
- **The drone earnings check swung with the clock.** The scene uses random numbers for particles, so a busy machine left the order board in a different state and the 60 s sales sample came out anywhere from about ×0.8 to ×1.3. The sample now starts from a fixed seed and an empty order board. Drones still only add output. (`test/v232.py`)
- **The iPhone double-tap check was tapping the forest chip.** It searched for empty ground by the world hit test only. On a phone the first hits are the forest chip and the strip just under it, and a touch there never zooms. The check now taps open canvas, clear of the chip, and waits until the zoom has finished. Double-tap on empty ground still zooms. (`test/v248.py`)
- **Supply Flow failed when the worker pool was busy.** The legend is filled in on the next render, and the canvas comparison slept 400 ms for a frame that sometimes never came. The suite now runs the ticks itself, paints, and compares two draws in one turn. The overlay cost is the median of single draws, so one stall does not count. (`test/v216.py`)
- **The Log Yard chop float disappeared between two checks.** The "+ ↪" number only lasts a second of scene time, and the scene keeps moving while the test clock is frozen. On a busy machine the next check arrived after the number had gone. The tap and the read now happen in the same turn. (`test/v240.py`)
- **The order-line height was the scaled card, not the row.** The offer card's entrance animation grows the whole card for half a second, and the measured box reached about 20.6 px, over the 20 px limit, while the row itself stayed 16 px. The check cancels that animation and reads the layout height. (`test/_pace.py`)

### Unchanged
Recipes, building costs, order rewards, and the first minutes of a run. A save from v2.65, v2.64.2, v2.63 or v2.24 still loads. Logs stay raw material and are never sold.

## [2.65] — 2026-12-05

**The Premium row is finished.** The ground is paved with the same isometric tiles as the rest of the yard, and each workshop has its own roof, walls and door. A save from v2.64.2 loads. Nothing in the prices or the recipes changed. The first minutes of a run match v2.64.2.

### Added
- **Isometric paving** for the Premium row (`drawPremGround` in `js/scene7.js`). Diamonds cover the fenced band, a lighter aisle runs in front of the near workshops, and a lane in each gap reaches the workshop behind. The dock apron is the same kind of paving. Low graphics and a late-game phone still skip the lamp glow.
- **A cached facade for every Premium workshop.** Gift boxes, parquet, stationery, cabinets, the showroom, timber-frame houses and the decor studio each have their own wall, roof and door, drawn through the same sprite cache as Phases I and II. A locked or unbuilt lot looks like the other locked lots. The reserve dock is cached the same way.
- `test/v265.py`, run by the pull-request check. Release shots in `screenshots/history/v2.65/`.

### Unchanged
Recipes, building costs, the Premium Area price, orders, and the layout of the two columns. A save from v2.64.2, v2.63 or v2.24 still loads. Logs stay raw material and are never sold.

## [2.64.2] — 2026-12-01

**Stock areas matter again, and prices sit still.**

### Changed
- **Market trucks come in waves** (`js/premium.js`, `mktPick`). Auto-sell used to empty a stock area every tick, so it never filled and a bigger one was never needed. Now the Town Market sends a truck for each good every 45 s by day and every 2 min at night, and it takes the whole surplus. Between trucks the goods pile up. A Lv 0 stock area (1 min) fills before the night truck and the line slows to what the next buildings use; Lv 1 (2 min) and up keep it running. Trucks for different goods arrive in staggered slots. Offline catch-up, orders, contracts and village requests are unchanged. Truck sales count into income/s as a 60 s average, so the HUD does not jump.
- **A stock area is sized on what the building really makes.** Capacity used the building's full speed, so a Sawmill running at 16 % on logs had a "2 min" area that held 12 minutes of its real output. It now uses the input-limited pace, smoothed over 20 s.
- **Prices are set once per level** (`priceLock`). The Fire Station, Builders' Yard, Power Plant and Harbour asked for at least a few seconds of the live income, so their buttons kept running away while income grew. A level's price is now drawn when that level comes up and kept until it is bought; a Replant draws it again. The Log Yard follows the same rule.
- Suites that compare the opening with an older release also turn the truck waves off for that comparison; The older suites load the page through `test/_server.py` with `window.__ttLegacy`, which turns the truck waves, the stock pace and the price lock off so they keep measuring the earlier economy; `test/v264.py` sets `TT_NEW=1` and checks the new rules. `test/v264.py` covers the trucks, the stock pace and the locks.

 — 2026-12-01

### Fixed
- **Village requests could not be reached.** While Timber-frame Houses ran, the Town sheet was rebuilt every time the house-kit count moved, so it jumped back to the top before you could scroll down to the requests and services. The card is now rebuilt only when the stage changes; the count, the bar and the goal line update in place, and a rebuild keeps the scroll position.
- **The Log Yard price kept climbing.** The next level cost at least 20 s × 4^level of the current income, so it chased a growing income and never sat still. A level's price is now set once, when that level comes up, and the income floor grows by ×1.5 per level (was ×4). The forest-value ladder (2,000 × 4^level × forest value) is unchanged.

 — 2026-12-01

**Room to play.** The Log Yard no longer fills in three minutes, a client project and a seasonal contract stop holding slots they don't need, the village by the south gate becomes a customer with its own requests and services, every building has a Flow tab, and the factory has room to breathe: the rows sit further apart and Phase 3 spreads over two columns. A save from v2.63 loads.

### Added
- **Log Yard levels** (`js/yard.js`). The Crew sheet has a Log Yard card: Lv 0–10, each level +5 min of the collectors' output (Lv 10 = 60 min). Prices are 2,000 × 4^L × forest value and at least 20 × 4^L seconds of income. Rebuilt each run.
- **Scrap sale.** Logs that neither the Wood Chipper's chute nor the Power Plant take are sold as scrap at 30% of a log's price, so the collectors keep working. The buyer takes at most half of what the mills use, so hiring far more collectors than the mills can saw still idles them. A switch on the card turns it off (the v2.63 idle yard). Logs stay unsellable on the Market.
- **Village requests** (`js/village.js`). Once the Sawmill runs and 500 × forest value is earned, villagers ask for a Phase 1–2 good the factory makes (1 at a time, +1 with a Phase II line, +1 from the Village stage). A request takes spare stock only, or delivers from storage, needs no order slot and runs 6 min. It pays 1.1–1.4× the goods' value (+10% per town stage) and goodwill 🤝. A 📜 pill over the village shows open requests.
- **Village services.** Goodwill builds the Market Hall (+1% Town Market demand per level), the Woodcutters' Guild (collectors +4% per level) and the Post Office (order and village rewards +5% per level), Lv 0–5 each, on the Town sheet. Replant clears requests, goodwill and services; lifetime counters stay.
- **📊 Flow tab** on the building sheet (`js/bflow.js`), for every built building. Inputs: wanted vs received per second, stock, and each supplier with its status and a button to its sheet (logs point at the Log Yard). Outputs: made per second and where it goes now: the next buildings and their use, client orders, projects, dailies, seasonal contracts and village requests that ask for it, and the Market with an auto-sell switch. Money: earnings per second, what the bottleneck costs, and the next level's cost, speed gain, extra earnings and payback time. A 📊 chip next to 🛠 Stations opens it; on a phone both chips are icon-only so the row fits.
- `test/v264.py`, run by the pull-request check.

### Changed
- **A roomier factory** (`js/scene1.js`). The rows of Phases I and II stand 7 tiles apart (was 5), so the lane runs u 18 → 88 instead of 18 → 68. Layout numbers are still written in the v2.63 lane coordinate and moved with `lsU()`: inside a row (±3.5) a point keeps its offset, so buildings, racks and belts keep their shape, and the gap between two rows stretches from 3 to 7 tiles.
- **Phase 3 in two staggered columns.** Four workshops stand by the aisle (u 22 · 43 · 64 · 85) and three behind them in the gaps (u 32.5 · 53.5 · 74.5), so a forklift reaches the back column straight through a gap. The row is as long as rows I and II; the dock and its access road moved to its end. The west logging zone and its landing moved 10 tiles out to make room.
- **The roads follow.** The highway's diagonal runs on past the longer yard (south run at i 51), the south gate road moved to j 42, and the village moved with it (+10, +10). Dock forklifts cross in the Chipper–Kiln aisle. The camera world is larger (x −1180 … 1240, y −300 … 2020).
- **The fit view grows with the factory.** A fresh run frames exactly as before; each built or revealed lot further down the lane widens the frame (`fitLowY`).
- **The Log Yard holds 10 minutes** of the collectors' output (was 3), never less than 600 × forest value logs.
- **A client project has its own slot.** Starting one no longer needs a free client order slot, and its running step does not count against them. The board shows client orders as n / slots and names the project beside them.
- **A season can bring more than one contract.** A delivered seasonal contract brings the next buyer of the same season 60 s later while at least 4 min of the season remain.
- The Supply Flow overflow line has its own box, so the Logistics button under it is not rebuilt every frame.
- Older suites that compare the opening with an earlier release turn the village off for that comparison (the rest of the opening still matches). `v234` expects a project to start while every client slot is busy; `v240` checks the "no sink" cases with the scrap sale off; `v2201` waits for the bigger yard to fill. Layout suites expect two Phase 3 columns (`v227`, `v228`, `v2211`), the Chipper–Kiln dock aisle (`v227`), the moved south gate (`v228`), and leave the unrevealed Panel Press out of the phone fit (`v229`).

## [2.63] — 2026-12-01

**A foreman can specialise, and a Plant Manager can run the lab.** Each phase foreman keeps the v2.59 speed aura unless you pick Thrift or Safety. Once all three phases have a foreman, one more skill-10 worker can become Plant Manager. A save from v2.62 still loads. A foreman with no focus loads as Speed and behaves the same. The first minutes of a run match v2.62. Logs stay raw material and are never sold.

### Added
- **Foreman focus** (`js/foremen.js`). On the Team card, **Focus** opens Speed, Thrift and Safety. The building sheet and Supply Flow name the choice. Speed is the default.
- **Speed** is the v2.59 aura. Skill 5 is +5% speed. Skill 10 is +10%. It never goes past +10%. It multiplies with the manager, the workstation set and research.
- **Thrift** turns that aura off. The column uses 5% less input at skill 5 and 10% less at skill 10, on the same input path as an engineer and a Lean Line manager. Output stays where it was, so the next phase is not left short and the previous phase is not asked for more.
- **Safety** turns the aura off. Fire risk and breakdown odds in that column fall by the same 5..10%. The cut multiplies with the Fire Marshal, the Fire Station and insurance, and it stays above zero. A breakdown in that column is also shorter, on the same repair hook the engineers already use.
- **The first focus change** for each foreman each run is free. The next one costs 25,000 coins times forest value, and after a Replant at least 20 seconds of income. A Replant keeps the focus and makes the next change free again.
- **Plant Manager.** The post opens only when Phase 1, 2 and 3 each have a foreman. Promote one more hired worker at skill 10. They cannot be a founding manager or a phase foreman. The effect is +3% speed at the Research Lab, the only production building that is not in a phase column. Premium workshops are Phase 3, so they stay with that foreman. The foreman cap stays +10%. The price is 400,000 coins times forest value, and after a Replant at least 60 seconds of income. They stay with the staff on Replant.
- **In the yard.** The Plant Manager wears a white hard hat and walks the central lane, with a stop by the contract office. The name tag is a cached picture, with the same Low-graphics and late-game phone rules as a foreman's tag.
- Trophies: Right Focus (a Thrift or Safety pick), Plant Manager. The Replant confirm says the team stays, including the foremen, their focus and the Plant Manager.
- `test/v263.py`. Release shots in `screenshots/history/v2.63/`. Design notes in `docs/staff-careers-v2.63.md`.

### Balance
Same levels in every line (Phase 1 and 2 at Lv 28, the rest at Lv 16), full speed, made ÷ need. Speed on Phase 1 raises the goods that column makes and leaves the later columns' output where it was. Thrift on Phase 1 uses 10% fewer logs (8,198/s → 7,379/s) and does not change plank output. Safety does not move a single ratio. With a Speed foreman on every phase the ratios stay put. Thrift on every phase leaves output put and lowers what each column consumes, so the ratios rise. A Plant Manager does not move the phase columns. The lab's paper use rises 3%, which is 0.06% of paper demand, so the paper ratio still reads 0.51.

| | Planks | Chips | Veneer | Chairs | Paper | Plywood |
|---|---:|---:|---:|---:|---:|---:|
| No foreman | 0.12 | 0.32 | 0.08 | 0.12 | 0.51 | 0.39 |
| Phase 1 Speed +10% | 0.13 | 0.35 | 0.09 | 0.12 | 0.51 | 0.39 |
| Phase 1 Thrift −10% | 0.12 | 0.32 | 0.08 | 0.12 | 0.51 | 0.39 |
| Phase 1 Safety −10% | 0.12 | 0.32 | 0.08 | 0.12 | 0.51 | 0.39 |
| All three Speed | 0.12 | 0.32 | 0.08 | 0.12 | 0.51 | 0.39 |
| All three Thrift | 0.13 | 0.36 | 0.09 | 0.14 | 0.56 | 0.43 |
| Plant Manager | 0.12 | 0.32 | 0.08 | 0.12 | 0.51 | 0.39 |
| All three Speed and a Plant Manager | 0.12 | 0.32 | 0.08 | 0.12 | 0.51 | 0.39 |

A 20 s run of one Sawmill: Speed earns about +10% (33.3k → 36.7k). Thrift sells the same planks from 10% fewer logs. Safety matches the run with no foreman. No logs are sold.

### Changed
- A pull request also runs `python3 test/v263.py`. The v2.62 check stays.
- `test/v234.py` now runs in the serial group. Its late-game chain-completion sim has failed under a two-worker pool and passes on its own. The assertion is unchanged.

### Unchanged
Recipes, building costs, order rewards, the foreman speed cap, and the price of hiring a foreman. A phase foreman with no saved focus is Speed, and the aura is the v2.59 number. A save from v2.62, v2.61, v2.59, v2.55, v2.39 or v2.24 still loads. A damaged staff block keeps one trained foreman per phase and at most one Plant Manager. The first minutes of a run match v2.62. Graphics quality and the frame cap are unchanged.

### Next ideas
- Photo mode stays dropped. It is not part of this release and is not next.

## [2.62] — 2026-11-30

**Research specialist capstones.** At Tier V, each of the five branches offers a choice of two specialisations. The choice lasts for this run. A Replant clears it, and you pick again. A save from v2.61 still loads. The first minutes of a run match v2.61. Logs stay raw material and are never sold.

### Added
- **Capstones** (`S.cap` in `js/research.js`). A branch opens when Tier V is open — Forest Legacy 2,500 and a line at Lv 200, the same gate as the Tier V nodes — and that branch's Tier V node is researched. The first pick of a branch this run is free. Switching to the other one costs Research Points on the node-cost formula, `round(500 × 6 × (1 + 6% per node done))`. That is a small fraction of the Tier V node. Research Points do not follow forest value. The picks are not kept through Replant.
- **Science.** Field Trials: workshops ×1.25, Research Points ×0.80. Archive Shift: Research Points ×1.25 and +2 h offline, workshops ×0.88. The lab's paper use stays where it was.
- **Forestry.** Clear Cut: collectors ×1.25 and trees yield ×1.20, saplings ×0.85. Standing Timber: saplings ×1.30 and Phase 1–2 goods sell ×1.20, collectors ×0.90. Logs are not in that price.
- **Milling.** High Volume: primary mills ×1.20, their goods sell ×0.90. Finish Grade: those goods sell ×1.25, the mills ×0.90. The Plywood Mill is still not a primary mill.
- **Craft.** Production Run: craft workshops ×1.25, premium and tech goods sell ×0.90. Atelier Edition: those goods sell ×1.25, the workshops ×0.90.
- **Trade.** Bulk Desk: orders ×1.25, trade payouts ×1.15, trips 15% faster, street prices ×0.90. Boutique House: street prices ×1.25, orders ×0.85, trade payouts ×0.90.
- The pair sits at the top of the branch in the Research sheet. A locked branch says why. The branch chip shows the active pick. The Replant confirm says the picks clear and to choose again. Trophies: Specialist, Five Schools.
- `test/v262.py`. Release shots in `screenshots/history/v2.62/`. Design notes in `docs/research-capstones-v2.62.md`.

### Changed
- A pull request also runs `python3 test/v262.py`. The v2.61 check stays. Its save-stamp checks accept 2.61 or newer, because a loaded save is stamped with the version that is shipping.

### Unchanged
Recipes, research nodes, unit prices before a pick, and the Seed Shop. A capstone is a multiplier, not a flat pile of logs or coins, so ×50 and ×675 do not bring back a tiny sticker. A save from v2.61, v2.60, v2.55, v2.39 or v2.24 still loads, and a save with no picks has none. The first minutes of a run match v2.61.

### Next ideas
- Photo mode stays dropped. It is not part of this release and is not next.

## [2.61] — 2026-11-29

**Forest-value price audit, and tests that do not depend on the clock.** A few counts were still the first-run sticker after a Replant. They now follow forest value, and at ×1 they are the v2.60 numbers. The suites that drifted under load now run on a seeded random and a fixed number of ticks. A save from v2.60 still loads. The first minutes of a run match v2.60. Logs stay raw material and are never sold.

### Fixed
- **Storm logs.** A storm with no crew was +40 logs. It is now `max(40 × forest value, 45 seconds of the log rate)`. At ×1 it is still 40. At ×50 / ×675 the floor is 2,000 / 27,000.
- **Log Yard.** The empty-crew floor was 600 logs. It is now `max(600 × forest value, 3 minutes of collectors)`. At ×1 it is still 600. At ×50 / ×675 the floor is 30,000 / 405,000.
- **Shipping trucks.** An idle dock filled a truck at 1 coin. The floor is forest value (1 / 50 / 675). Seconds of sales still set the size once that is larger, so a dock doing 1,000 coins/s is still an 18-second truck.
- **Vessel holds.** The minimum cargo was 20 units. It is now `max(20 × forest value, seconds of that good)`. At ×1 it is still 20. At ×50 / ×675 the floor is 1,000 / 13,500.
- **The village.** Hamlet through Timber Town asked for 1, 25, 250, 2,500, 25,000 and 250,000 house kits on every run. Each stage now asks for that many times forest value (`townNeed`). At ×1 the sign still reads "0 / 1 house kit → Hamlet". At ×50 it reads 50. The cottages and the +2.5% Town demand per stage are unchanged. The two town trophies still watch the stage, and their text says the kit count is times forest value.
- **Village saves.** A save from before 2.61 keeps the town stage it had already reached. The old counts did not follow forest value, so 25 kits at ×50 was a village and would have loaded as an empty lot (the hamlet now needs 50, the village 1,250), dropping the +5% demand and the cottages. On that one load, if the stage under the old counts is higher than under the scaled ones, `made` is raised to `townNeed` of the old stage at the forest value stored on the save (`runCS`). 25 kits at ×50 loads as a village of 1,250 kits. A ×1 save is unchanged (10 kits stays a hamlet, 25 stays a village, 250,000 stays Timber Town). A new game is unchanged. The stage is read from the save's `runCS` while the save is loaded, not from whatever run happens to be in memory. The next save is stamped 2.61, so this does not run again.

The full table, including everything that was already in proportion, is in `docs/forest-value-audit-v2.61.md`.

### Changed
- `test/v2201.py`, `test/v2151.py`, `test/v226.py`, `test/v229.py` and `test/v232.py` no longer share the wall clock with the 100 ms loop. The bot sims run in one seeded pass. The advisor scene steps a fixed number of frames. The drone frame check keeps the same 20% + 1 ms limit and repeats a noisy sample up to three times.
- A pull request runs `python3 tools/build_js.py --check` and `python3 test/v261.py`. The Pages workflow is unchanged.

### Added
- `test/v261.py`. Release shots in `screenshots/history/v2.61/`.

### Unchanged
Recipes, unit sell prices, Research points, the Seed Shop, the 40-log first Sawmill, and the +2% trophy bonus. Buildings, staff, insurance, the Fire Station, axes, the newer lines and foremen were already scaled. A save from v2.60, v2.59, v2.55, v2.39 or v2.24 still loads. The first minutes of a run match v2.60.

### Next ideas
- Research specialist branches: a capstone choice at tier 5, re-picked on Replant.
- Photo mode stays dropped. It is not part of this release and is not next.

## [2.60] — 2026-11-28

**Find the village.** The south-gate lot is on the location list from the start, the Market line opens it, and an empty lot reads as house plots instead of a speck. The wide view leaves the cottages above the toolbar once the first one exists. A save from v2.59 still loads. The first minutes of a run match v2.59.

### Added
- **📍 Town** on the jump list, from the first frame. It opens the Town sheet and frames the lot. The same lot was already drawn; it was easy to miss.
- The Market line **🏘️ Town demand** is a button. It opens the Town sheet and frames the village.
- **Empty foundations** at stage 0, and a larger sign: "0 / 1 house kit → Hamlet". The Town sheet names the Timber-frame Houses workshop as the source of kits, and later stages show the count toward the next name.
- A **Look** button on the toast when the village grows a stage. Tapping it frames the lot. The camera does not move on its own, and an offline catch-up does not raise the toast.
- The village name stays readable on a phone at the fit zoom, and it sits clear of the round buttons.

### Changed
- Once a cottage exists, the fit view includes it and leaves a gap above the bottom bar, on a desktop and on a phone. Before that first kit the frame is the v2.59 frame.

### Fixed
- **Look at the village** stays in the visible Town sheet. The goal line and the workshop line had pushed the button behind the bottom bar until you scrolled. The copy scrolls; the button does not.

### Unchanged
Recipes, prices, town demand percentages and order rewards. Logs stay raw material and are never sold. Residents still do not walk on roofs or chimneys. Low graphics draws the same village it drew in v2.58. A save from v2.59, v2.58, v2.55, v2.39 or v2.24 still loads. The first minutes of a run match v2.59.

## [2.59] — 2026-11-22

**A trained worker can run a phase.** Promote someone at skill 5 or higher to foreman of Phase 1, Phase 2 or Phase 3. One foreman per phase. The whole column works a little faster. A save from v2.58 still loads. The first minutes of a run match v2.58.

### Added
- **Phase foremen** (`js/foremen.js`). On the Team card, **Promote** opens the three phases and **Demote** steps them down. The career opens at Sawmill Lv 25, or when a Phase 2 line reaches Lv 10, or after any Replant. A founding manager is already a foreman of one building and cannot take a column. Skill 4 cannot either.
- **A small aura.** Skill 5 is +5% speed. Skill 10 is +10%. It never goes past +10%. It multiplies with the building's manager, its workstation set and its research. While they run the column they are not also working their old job, so a mill worker's own speed bonus pauses.
- **The price.** Phase 1 is 80,000, Phase 2 is 120,000, Phase 3 is 160,000, times forest value. A first run pays that sticker, even if income is already huge. After a Replant the price is at least 40 seconds of income, the same rule as the power plant and the managers.
- **In the yard.** The foreman walks the doors of that column in a yellow hard hat, with a small name tag. The tag is a cached picture. Low graphics draws the ordinary worker and no tag. On a late-game phone at the fit zoom the tag hides, and it comes back when you zoom in.
- The building sheet and Supply Flow name the foreman of that phase. Trophies: Shift Lead (one foreman), Three Shifts (all three phases).
- `test/v259.py`. Release shots in `screenshots/history/v2.59/`.

### Balance
Same levels in every line (Phase 1 and 2 at Lv 28, the rest at Lv 16), full speed, made ÷ need. A Phase 1 foreman at +10% raises the goods that column makes and leaves the later columns' output where it was. A Phase 2 foreman asks for about 10% more of those goods and makes more chairs, paper and plywood. With a foreman on every phase the ratios stay put and output rises about 10%. A 60 s run with a full log yard did not leave the next phase less fed.

| | Planks | Chips | Veneer | Chairs | Paper | Plywood |
|---|---:|---:|---:|---:|---:|---:|
| No foreman | 0.12 | 0.32 | 0.08 | 0.13 | 0.51 | 0.39 |
| Phase 1 +10% | 0.13 | 0.35 | 0.09 | 0.13 | 0.51 | 0.39 |
| All three +10% | 0.12 | 0.32 | 0.08 | 0.13 | 0.51 | 0.39 |

A Phase 2 foreman on that same factory: planks 0.10 (the column uses more), chairs 0.14, paper 0.56, plywood 0.43.

Greedy play, 12 minutes, Sawmill Lv 184, then a foreman on each phase that exists. Made ÷ need stays on the same number (planks 5.07, chips 3.42, veneer 3.09, chairs 0.38, plywood 0.06). Paper moves from 1.00 to 1.01 because the lab is not in a phase. The amount made rises about 10%.

Offline, a Sawmill with a skill-10 foreman earns 10% more coins (249k → 274k in 40 s). No logs are sold.

### Unchanged
Recipes, building costs, order rewards, Research 2.0, Replant 2.0, and the village. Logs stay raw material and are never sold. A phase foreman stays with the staff when you Replant, the same way the rest of the team stays. The buildings reset, so the aura waits until that column is built again. A save from v2.58, v2.57, v2.55, v2.39 or v2.24 still loads. A damaged staff block keeps one trained foreman per phase and drops the rest. The first minutes of a run match v2.58. Graphics quality and the frame cap are unchanged.

## [2.58] — 2026-11-21

**Residents stay on the street.** In Timber Town a walker could be painted across a roof, or hidden by a wall that was beside them. Each tall building is now two depths, so the near half is in front of the walker and the far half is behind them. A save from v2.57 still loads. The first minutes of a run match v2.57.

### Fixed
- **Village depth.** A cottage, the church, a stall, the well or a tree was one picture, and that picture was sorted at the front corner of its footprint. The church spire is part of that fix: the far-half clip was a canvas-sized rectangle, which the browser drops, so the top of a tall sprite never painted and a walker showed through the clock tower. The clip is now the sprite's own box (`townHalfClip`), and the whole tower stays in the near half (`townSplitLift` 64 for the church). A cottage chimney is the same kind of miss. The stack used to stand on the far corner, about 35px above the footprint centre, and a lift of 14 left it in the far half. That corner also projects onto the street, so a walker at a doorstep stood on the pot even after the lift. The pot now stands on the near corner of the roof, and the cottage lift is 42, so the chimney and the near roof are in the near half. The stall awning (22), the well roof (20), the tree tip (28) and the sign's roof mark (12) clear their own tops the same way. A resident is sorted at their feet, the same way a worker in the yard is. The front corner sits closer to the camera than the near wall, so the whole picture — including the far roof — was drawn after a walker who was already in front of that wall. The same single key put a walker who was east of a stall on top of the awning, and it did the same to a market van and to the short scaffold that appears when a new piece is built. The yard does not sort a building that way: the lot uses its centre and the person uses the ground under their boots. The village sprites stay cached. Each tall one is drawn in two halves, split on the depth line. The far half sorts at the back corner. The near half, including the roof slope that faces you, sorts at the front corner. A resident, a town van and the scaffold fall between those two keys when they are beside the building. Paths, gardens and stakes stay one flat key, under the feet.

### Changed
- Walkers pause at the well, at the stalls and on a cottage doorstep. There is one more of them at Timber Town on a large screen, and only while graphics are not Low. Low keeps the v2.57 walker count, so it does not add a resident or that extra draw. Phones keep the same draw cap. Two more outfits. Cottages grow a short street-side picket and a few flowers, and the church door has a flower box. The picket, the flowers and the outfits are in the cached sprites.
- `test/v240.py` checks the matched-collector case (collectors at the mills, K = 1) against v2.39 good by good: chips, pellets, paper, pellets sold, power and the share of collectors that are working. v2.57's paper and pellet yield curves stay switched off in that suite, so the comparison is still the overflow routing alone. With Town demand forced off, the coin total matches v2.39 as well. The old income bound, up to the +15% Town demand cap, stays as a second check. Collectors are a whole number of lumberjacks, so "matched" can still be up to half a lumberjack ahead of the mills. That sliver is the only overflow on this case. It goes to the chute once the yard is full, and nothing is burned or thrown away. v2.39 had no chute, so it dropped the same sliver, and the goods move by about a hundredth of a percent because of it. That is not a recipe change.

### Added
- `test/v258.py`. Release shots in `screenshots/history/v2.58/`, including the town close-up. `test/v256.py` and `test/v257.py` are unchanged.

### Unchanged
Recipes, building costs, order rewards, town demand percentages, Research 2.0, Replant 2.0, paper and pellet yield, and Log Yard overflow. Logs stay raw material and are never sold. A save from v2.57, v2.56, v2.55, v2.39 or v2.24 still loads. The first minutes of a run match v2.57. Graphics quality and the frame cap are unchanged: Low still drops smoke, shadows and the night light map and still draws at 30 fps.

## [2.57] — 2026-11-18

**Paper and pellets keep up, by-products stop blocking, and the advisor names exports.** An audit of every recipe, input and output. The recipes are consistent: every input has a maker and every building adds value at every level. Four things were not. Recipes, prices, the chips each building uses and the first minutes of a run are unchanged. A save from v2.56 still loads.

### Fixed
- **Paper was the one shared good without a yield curve.** One Paper Mill (10 paper per level) feeds Stationery (40 per level), Toys (16), Gift Boxes (10), Parquet (10) and the Research Lab (6). With the same next-level cost in every building the mill ran at full speed and those five still got 31–96 % of the paper they could use. Planks, veneer, chips, chairs and plywood got a yield fix in v2.15.1, v2.24, v2.29.1, v2.39 and v2.50. Paper did not.
  - `paperYieldAt`: from Lv 25 each Paper Mill level makes **+4 % paper** out of the same chips (×2 at Lv 50, ×4 at Lv 100).
- **Pellets** had the same gap behind it: the Gift Box Atelier (25 pellets per level) got about half of what it could use between its own milestones and the Pellet Press's (1e11–1e12 and 1e15–1e16).
  - `pelletYieldAt`: from Lv 25 each Pellet Press level makes **+2 % pellets** out of the same chips (×1.5 at Lv 50, ×2.5 at Lv 100).
  - Both are ×1 through Lv 25. The building sheet shows "📜 Paper yield ×…" and "🟤 Pellet yield ×…" from Lv 15, and the stores grow with the yield.
- **A by-product paused its building.** With auto-sell off for bark, a full bark store stopped the Veneer Peeler, and the Furniture Factory and the Plywood Mill behind it fell to 0 %. A full chip store stopped the Beam Saw, the Glulam Plant and the houses. The Sawmill's sawdust and the Kiln's glue never did that. Bark (Peeler) and chips (Beam Saw) are now by-products (`BYPROD`): what does not fit is dropped and the building keeps running. The Wood Chipper still pauses on a full chip store, and the Peeler on a full veneer store.
- **The Bottleneck Advisor blamed the maker for an export.** A loading vessel, a client order, a daily contract or a seasonal export contract takes up to 80 % of a good's fresh output before the workshops. In a 10 h run vessels loading chairs held the Luxury Showroom and the Cabinet Studio at 21 % while Carpentry made more chairs than both could use, and the advisor said "⬆ Upgrade the Carpentry Workshop". It now says "🚢 A vessel is loading chairs" (or the order or contract), explains the 80 % in the building sheet and opens the Trade tab or the order board. `PRI_RATE` holds what the exports take beyond the surplus; the export is named when that is at least half of what the workshops miss. When several exports want the same good, the one served first is named (contract, client order, daily contract, then vessel): it uses the shared 80 % budget before the others. A real shortage still says "upgrade".
- **Text:** the Pine Tar Glue node said "½ per charcoal". The rate has been 0.7 since v2.33; the text now reads it from `TAR_GLUE`.

### Balance
Same next-level cost in every building, research tier III, upgrades Lv 3, endless logs. Supply ÷ demand at full speed:

| Budget | 1e8 | 1e9 | 1e10 | 1e11 | 1e12 | 1e13 | 1e14 | 1e15 | 1e16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Paper, v2.56 | 1.11 | 0.57 | 0.68 | 0.45 | 0.31 | 0.27 | 0.52 | 0.38 | 0.27 |
| Paper, v2.57 | 1.64 | 1.13 | 1.66 | 1.31 | 1.06 | 1.05 | 2.28 | 1.85 | 1.46 |
| Pellets, v2.56 | 1.37 | 1.15 | 1.03 | 0.49 | 0.47 | 0.90 | 0.88 | 0.43 | 0.42 |
| Pellets, v2.57 | 1.94 | 1.94 | 1.98 | 1.06 | 1.14 | 2.41 | 2.58 | 1.36 | 1.45 |

- In the 60 s steady run at each budget no workshop waits on paper or pellets, and none waits on plywood because of the extra paper (plywood supply stays at 2.5–13× demand).
- Greedy bot, first run, 6 h, three seeds, v2.56 → v2.57:
  - share of hours 1–6 where the Lab, Stationery, Parquet and Toys wait on paper: 80–97 % → 0 %, 0 % and 51 %. In the third run a vessel was loading paper: the mill made 1.4× what the workshops could use.
  - total earned +12 %, +20 %, +16 %.
  - in the two runs without a paper vessel the Research Lab runs at 100 % instead of 82–89 %, so Research Points come that much faster.
- Equal levels, every research node (the v2.50 table): the paper users ran at 40–44 % at every level from 50 to 200. They now run at 80 % at Lv 50 and 93–100 % from Lv 60. The plywood users dip to 93–95 % at Lv 60 and are at 100 % from Lv 70.
- The 20-minute opening script matches the v2.56 snapshot exactly.

### Not changed
- Vessels, orders and contracts still take up to 80 % of fresh output first. Chairs and paper shipped by a vessel are the remaining waits in the greedy runs; the advisor now names them.
- Glulam can wait on beams (74–92 % fed at some budgets) and houses on glulam (69 % at 1e11). Both are a level choice between two buildings, not a shared good.
- Glue has no store cap, and the bark cap counts the peel yield. Changing either would cut stock a player already holds.
- Mid game the collectors bring 4–6× the logs the mills use (the Log Yard is full and they idle); at the very start they bring 36–84 %.

### Tests
- `test/v257.py`: both curves and their stores, the same chips in, the cost-balanced run at 1e8…1e16, equal levels 50–150, the opening against the v2.56 snapshot, by-products (and the stores that must still pause), the advisor with two vessels, without them, with a real shortage and with a client order, the sheet text on desktop and iPhone 13, a v2.56 save, no console errors or 404s.
- `test/v240.py` and `test/v250.py` switch the two new curves off, so they still compare the overflow routing with v2.39 and the Drum Chipper / Chair Line with v2.49 on their own.

## [2.56] — 2026-11-17

**A lighter scene for slow browsers.** The late-game scene sent about 3,500 to 4,000 canvas commands per frame, and browsers without fast canvas drawing fell well under 60 fps. This release cuts the commands that changed nothing on screen and adds a Low graphics level for the rest. Prices, recipes, orders and the simulation are unchanged. A save from v2.55 still loads.

### Added
- **Graphics setting** (`js/quality.js`): Settings → Graphics, with Auto, High and Low. Low turns off smoke, puddles, tree shadows, stars, rain splashes and trees swaying in the wind, keeps 40% of the rain, snow and leaves, replaces the night light map with one flat tint, and draws at 30 fps. The choice is saved as `S.prefs.gfx`.
- **Auto** (the default) starts on High and measures the real frame rate. Two 4-second windows in a row under 40 fps switch to Low, with one notification. The first 8 seconds and any pause over 1.5 seconds are not counted. The switch is kept on the device for three days (`localStorage` `timberTycoon_gfx_v1`), then High is tried again. Picking High clears it.
- **Frame cap.** A `requestAnimationFrame` tick that comes less than 10 ms after the last drawn frame is skipped, so 120 Hz and faster screens draw every other tick. On Low the gap is 28 ms. The 100 ms simulation loop is not affected.
- `test/v256.py`. Release shot in `screenshots/history/v2.56/`.

### Changed
- **Fence segments are cached.** Every segment along one side of the yard fence is the same drawing, so one cached sprite per direction now serves all of them. The fence was about 570 canvas commands per frame in the late game and is now about 140.
- **Nursery seed beds are cached.** A bed with its 15 saplings is one sprite, keyed by season and tree tier.
- Snowflakes are filled as one path.
- `test/v255.py` accepts VERSION and the service-worker cache at 2.55 or newer.

### Measured
Late-game save, 1280×800, night with rain, median scene frame (draw and raster) in ms, on a machine without a GPU. The numbers show the direction, not what a player's device does.

| Engine | v2.55 | v2.56 High | v2.56 Low |
|---|---:|---:|---:|
| Chromium | 18.6 | 19.4 | 13.3 |
| Firefox | 26 | 22 | 17 |
| WebKit | 98 | 90 | 59 |

Canvas commands per frame in the same scene: 3,846 in v2.55, 3,104 on High, 2,663 on Low. Low also draws half as many frames.

### Unchanged
Everything in the simulation: recipes, prices, orders, research, Replant. High looks the same as v2.55.

## [2.55] — 2026-11-15

**A village by the south gate.** Timber-frame houses finished this run settle on the grass by the south gate. The lot grows from an empty patch to Timber Town, and a bigger town pays more for Phase 1 and Phase 2 goods at the Town Market. Orders, contracts, exports and research are unchanged. Logs stay raw material and are never sold. A save from v2.54 still loads. The first minutes of a run match v2.54.

### Added
- **South-gate village** (`js/town.js`). `made` counts house kits that entered stock from the Timber-frame workshop this run. Stages: Empty lot, Hamlet (1), Village (25), Large village (250), Market town (2,500), Town (25,000), Timber Town (250,000). Each stage adds cottages. From Market town there is a square with stalls and a well. Timber Town adds a church with a clock tower. Windows light at night, roofs take snow in winter, and a few chimneys puff. Residents walk the street (a small draw cap, cached sprites).
- **Town demand.** Each stage adds 2.5% to coins from Town Market sales of Phase 1–2 goods (auto-sell and the Sell button), capped at +15% at Timber Town. `marketPrice()` is the only place the bonus is applied. Orders, contracts, exports and research keep the old price. Logs still cannot be sold.
- Tap the village for a Town sheet: stage, houses this run, progress to the next stage, and the demand bonus now and next. The Market sheet shows "🏘️ Town demand +X%". Supply Flow and the stats list mention it once the village has started.
- One extra Town Market van per two stages. Those vans drive the village street. The ordinary vans are unchanged.
- Trophies: Village Green (reach Village), Timber Town (reach Timber Town).
- `test/v255.py`. Release shots in `screenshots/history/v2.55/`.

### Changed
- Replant clears the village (`made`, `stage` and the announcement flag go back to 0). The best stage stays, so the trophies stay earned.
- An old save that already has houses in stock starts the village from that stock. A damaged town block is repaired and never left as NaN.
- The late-game fit view drops far enough to include the village once the first house is up. Before that, the frame matches v2.54.
- `test/v254.py` accepts VERSION and the service-worker cache at 2.54 or newer, the same way the older suites do.
- `test/v240.py` still requires the matched-collector case to move the same goods as v2.39. The coin total may now be up to 15% higher, which is Town demand once the run has finished houses.

### Unchanged
Recipes, building costs, order rewards, Research 2.0, Replant 2.0, and Log Yard overflow. Logs stay raw material and are never sold. A save from v2.54, v2.53, v2.39, v2.33 or v2.24 still loads. The first minutes of a run match v2.54.

### Next ideas
- Staff careers: trained staff promoted to foremen for a whole phase.
- Research specialist branches: a capstone choice at tier 5, re-picked on Replant.
- Photo mode stays dropped. It is not part of this release and is not next.

## [2.54] — 2026-11-14

**The page matches the sources.** A maintenance release. Prices, recipes, order rewards and the rule that logs are never sold are unchanged. A save from v2.53 still loads.

The page loads one script, `js/game.js`, built from `js/*.js` by `tools/build_js.py`. Editing a source and forgetting the rebuild used to leave the shipped script quietly different from the files in git.

### Added
- `python3 tools/build_js.py --check` builds `js/game.js` and the `TT-SOURCES` list in memory. It exits non-zero if the file on disk or the comment in `index.html` differs, and it writes nothing. The message names which of the two is stale.
- `test/v254.py` runs that check on a clean tree, then on a temporary copy. Changing a source fails the check. Changing only the `TT-SOURCES` comment fails it too. The copy is thrown away, and the real tree is not modified.
- `tools/release.py` still rebuilds before it snapshots. If the bundle still differs after that build, it prints the check's message and refuses to write `releases/`.

### Fixed
- `test/v232.py` measured the frame cost without drones and with 8 drones in two separate windows, one after the other, and took the cheaper of two tries. A pause or a busy stretch during one window moved that median, so the check failed when nothing in the drawing had changed. The fleet stays up. After a warm-up, each round draws a short block with the drones and a short block without them, and the order flips. The first frames of a block are dropped, so a pause left over from the block before does not count. The number compared is the without-drone median plus the median of the rounds' differences, so a pause has to land in every round before it counts. The limit is the same: the drone view stays within 20 % + 1 ms of the view without drones. A cost that is present on every drawn frame still fails it.

### Changed
- `test/v253.py` accepts VERSION and the service-worker cache at 2.53 or newer, the same way the older suites do.
- `test/v251.py` puts the forest, the stock and the weather clock back to a fresh start before the opening-script comparison, and it clears the income reference before it saves and reads the v2.50 plant price. A tick of the live loop in that gap was moving the total by a few coins, or leaving a huge income in the save so the next plant price was no longer the sticker. The prices themselves are unchanged.

### Unchanged
Recipes, building costs, order rewards, Research 2.0, Replant 2.0, and the v2.53 canvas cap. Logs stay raw material and are never sold. A save from v2.53 still loads.

## [2.53] — 2026-11-14

**A smoother open on a big desktop window.** The mill is the same: prices, recipes, order rewards and the rule that logs are never sold are unchanged. A save from v2.52 still loads. Phones stay as sharp as they were.

### Fixed
- **Large windows.** The scene canvas used to grow with the window and the screen's pixel density, up to 2×. A 2560×1440 window at 2× was about 15 million pixels, and the offscreen ground layer was larger still, so the desktop frame rate fell off 60. The backing store is now capped at 4 million pixels (front buffer and ground layer, margin included). At ordinary sizes, including every phone we check, the cap is above the old 2× density, so nothing gets softer. Hit tests, taps and zoom still use CSS pixels.
- **The first view.** The ground used to be built in one turn (a 99-chunk budget, a cold sprite cache and the tree atlas). That turn is now one chunk a frame, the same budget the game already uses while you zoom. An opening card covers the fill-in and fades once the first view is up. The atlas is decoded off that first draw.
- **Script start-up.** The page loads one deferred script, `js/game.js`, built from the same `js/*.js` files by `tools/build_js.py`. The service worker registers after the first frames, on idle, and it still leaves `releases/` and `screenshots/` out of the cache.
- **Sprite drawing.** A run of cached sprites keeps the canvas in device space and restores the world transform once, instead of twice per sprite.

The opening minutes were checked against the v2.46, v2.49 and v2.50 snapshots and match. The v2.50 and v2.51 comparisons pin `Date.now()` for that sim, the same way the v2.47 comparison already did, so a busy machine does not move the total.

## [2.52] — 2026-11-11

**Test-suite stability.** A maintenance release. Recipes, prices, order rewards and the rule that logs are never sold are unchanged. Photo mode is not part of this release.

Five suites were failing on some runs and passing on others. Each one was racing the page, not checking the wrong rule.

### Fixed
- **`test/v225.py` (orders).** The suite slept a fixed moment after loading, then read the order board. If the page was still starting, the read ran before the game existed. If the 100 ms loop ticked in the gap between two checks, it could finish an order or add another offer, so "+2 more" was no longer true. Phone taps used `locator.tap()`, which Chromium sometimes drops under phone emulation, so Accept looked like it did nothing. The day's contracts after a Replant also compared every offer with a flat 5 seconds of income. An Easy contract is 0.55 × that floor (about 2.75 s) whenever the line is still quiet, so the check failed on those draws. It now uses the same difficulty multiplier the later check in that file already used.
- **`test/v231.py` (belts).** Same slow boot. On a phone the suite sampled belt goods twice, 1.5 s of wall clock apart, and hoped they had moved. Under load the scene might not have drawn yet, or the belt had wrapped so the second sample lined up with different goods and looked still. The desktop check already stepped the scene by a known amount; the phone check now does that too. A reload also slept a fixed moment instead of waiting until the game had loaded the save. The calm-speed check measured a straight line between an item's two positions. When the random belt offset put an item on the join, that line was the whole belt and the speed came out near 190 tiles/s. A step that crosses the join is now measured along the belt.
- **`test/v237.py` (seasonal contracts).** The HUD badge and the Season tab are drawn when the game renders. The suite slept and hoped a render had happened. Sometimes it looked while the badge still said nothing, and sometimes a live tick had already moved the offer on from "New". Phone Sign / Deliver taps could be dropped the same way as the order taps.
- **`test/v238.py` (first steps).** The guide card flashes, then its entrance animation runs again and the card is fully transparent for a frame. The wrap-up check used a fixed sleep, and on one run in five it measured the card in that transparent frame and reported it missing. The same sleep could land while a sheet was still sliding, so a click hit the overlay instead of Build. The pointer and the hit test were also read in two separate turns, so a moving camera could make a forest point miss.
- **`test/v243.py` (notifications).** Toasts fade in, and a dismissed toast stays in the page at opacity 0 until a short timer deletes it. The suite counted whatever was on screen after a fixed sleep, which could be mid-fade, and it counted the queue before the next toast had been brought on (that happens about 120 ms after the dismiss). A live tick in a late-game factory could also push another toast between the burst and the check. The "hurry up" check slept 1.7 s and looked once; if the timer was a little late, Ben was not there yet.

The suites now stop the 100 ms loop for the duration of the test (`STOP` in `test/_pace.py`), wait until `TT` exists, and poll until the card, badge or toast they care about is actually there. Phone input is a touch start and a touch end, retried when the game state did not change. `Date.now()` is left alone: freezing it made a reloaded save look hours old and played the guide card's entrance animation again.

- **`test/v24.py` (Fire Station).** Since v2.50 the mid-game income is high enough that the v2.45 floor prices both the build and the next level. Those floors are 15 seconds of income, then 45 seconds, so the ratio is ×3. The suite still required ×6. It also read the price in one turn and paid it in the next, and a tick in between could move the income so the coins set aside no longer covered the station. The buy and the check now happen in one turn, and the expected price is max(sticker × forest value, 15 s then 45 s of income). The twelve fire taps and the 30-second reward check are one turn too: a tick between them was paying wages, and the coin delta came out a hair under 30 seconds of the rate read earlier. The game's pricing is unchanged. The suite now exits non-zero when an assertion fails, like the other suites.
- **`test/v23.py` (day and night).** The brightness comparison needs Pillow. That dependency is now in `requirements-dev.txt`, and if Pillow is missing the suite prints how to install it and stops, instead of a bare import error.
- **`test/v247.py` (early-game comparison).** The two-hour sim is one long call. On a busy machine that call takes long enough for the wall clock to move, and the earnings then missed the v2.46 snapshot by a few thousand coins. The sim now pins `Date.now()` for those ticks, so a loaded run matches a quiet one. Gameplay is unchanged.

### Added
- `test/v252.py`: version and the service-worker cache name are 2.52, a desktop click and an iPhone 13 / Pixel 7 touch boot with no console errors or 404s, and saves from v2.51, v2.50 and v2.39 still load and run. Release shots are `screenshots/history/v2.52/desktop.png` and `mobile.png`.
- `test/v251.py` accepts VERSION and the service-worker cache at 2.51 or newer, the same way the older suites do.

### Unchanged
Recipes, building costs, order rewards, Research 2.0, Replant 2.0, overflow, and the v2.51 forest-value prices. Logs stay raw material and are never sold. A save from v2.51, v2.50 or v2.39 still loads.

## [2.51] — 2026-11-10

**Forest-value pricing audit.** After a Replant, forest value `cs()` is ×50, ×675, ×1e6, ×1e12, and a handful of coin stickers were still the early-game number. A player could be shown, or could pay, a silly tiny price. The rule used since insurance (v2.42) and the Fire Station (v2.45) is: price = max(original × forest value, N seconds of this run's income). This release applies it to everything that was still left out, and leaves the systems that already followed it alone.

### Audited, already in proportion (unchanged)
Buildings, collectors, trees, leveled upgrades (Sharper Axes, Golden Axe, the newer-line upgrades, Drum Chipper, Chair Line), workstations, storage, the Premium Area's purchase, the Forklift Depot, conveyor belts, the Drone Port, staff hire / training / wages, insurance, the Fire Station, repair costs, safety drills, claim values, blueprint steps (they pay those same purchase prices), and client, daily, chain, seasonal and export amounts and rewards (v2.25, still proportional to the goods). Research points stay a permanent currency (Research 2.0). The Seed Shop stays priced in Seeds. The first Sawmill is still 40 logs. Log Yard overflow is unchanged. Logs are still raw material and are never sold. Photo mode is not part of this release.

### Changed
- **Power plant** (`PW_SEC`): 250K ×5, then at least 20 / 30 / 45 / 70 / 100 / 150 / 220 / 320 / 460 / 640 seconds of income.
- **Builders' Yard** (`BY_SEC`): 25K ×12, then at least 15 / 30 / 60 / 120 / 240 / 480 seconds.
- **Shipping yard** (`shSec`): loading dock, forklift fleet, forklift loads and the gantry crane. The sticker is unchanged; the income term grows with the level (dock 15 s ×1.45 per step, forklifts 15 s ×1.8, loads 20 s ×1.7, crane 45 s ×2) so a later step never costs less.
- **Harbour** (`HB_SEC`): 25M ×4, then at least 40 / 70 / 120 / 200 / 320 seconds.
- **Trade routes** (`routeCost`): Istanbul 20 s, Hamburg 35 s, Rotterdam 55 s, Dubai 90 s, New York 140 s, Tokyo 200 s. The dearer city stays dearer.
- **Managers:** hire is still 1,000× the building × rarity, then at least 25 seconds of income (`MGR_SEC`). Each level is still ×2.2 on that hire price. Seeds from Lv 7 are unchanged.
- **Reveal lines** that printed a fixed coin amount now multiply by forest value. At ×1 the words are the same: Premium Area "earn 500K" (`premReveal`), planting crew (`plReveal`, 30 % of the crew's price), client orders at 250 earned (`ORD_OPEN`), daily contracts at 500 earned (`DAILY_OPEN`).
- **Fire payout floor** and the **golden-log coin floor** (150 / 50, and 50) multiply by forest value. The "or N seconds of income" part of those two rewards was already there.
- On a **first run** (forest value ×1) every one of these is the original sticker, even if income is already high. That keeps the opening ladder, and the older suites that buy a running factory for the published price. The income term starts once a Replant has set forest value above ×1, which is when the sticker would otherwise be pocket change.

### Added
- `test/v251.py`: the ×1 ladder matches v2.50 (prices, and an opening script), including at a high income; ×50 / ×675 / ×1e6 / ×1e12 checks that no audited price is below max(sticker × forest value, N seconds of income) and that levels stay in order; systems that already scaled stay in proportion; order rewards match v2.50; Replant keeps the plant and raises the next price; v2.50 / v2.49 / v2.39 / v2.33 / v2.24 and damaged saves; desktop click and iPhone 13 / Pixel 7 touch; release shots; no console errors or 404s.
- `test/v250.py` accepts VERSION and the service-worker cache at 2.50 or newer, the same way the older suites do. Its yield checks are unchanged.

### Unchanged
Recipes, overflow routing, order rewards, Research 2.0, Replant 2.0, tiers, leveled upgrades and workstations. Logs stay raw material and are never sold. A save from v2.50, v2.49, v2.39, v2.33 or v2.24 still loads. The first run's prices match v2.50.

### Noted
`test/v24.py` already fails on v2.50. After its mid-game setup the Fire Station income floor from v2.45 prices both the build and the next level, and those floors are 15 s then 45 s, so the ratio is ×3. The suite still requires ×6. This release does not change that assertion.

## [2.50] — 2026-11-09

**Chips and chairs catch up in the mid game (maintenance (a) 1).** With every building at the same level, the Wood Chipper's recipe (6 chips) cannot feed a Pellet Press (20) and a Paper Mill (40), and Carpentry (1 chair) cannot feed Cabinets, the Luxury Showroom and the Boat Yard (2 chairs each, and a higher base speed). The v2.29.1 chip-yield curve closes the chip gap only around Lv 100. Changing the early recipes was rejected before: a Chipper at ×2 speed made the first five minutes about 10× faster, and a cheaper Paper Mill or Boat Yard brought the plywood shortage back.

### Added
- **Drum Chipper** and **Chair Line**, two leveled upgrades. They raise yield, not speed: the same logs go in, more chips come out; the same planks go in, more chairs come out.
  - Drum Chipper: ×1 through Lv 28, then up to ×4 at Lv 50 when the line is Lv 1. A Lv 50 Chipper can buy the line to Lv 3, which is ×4.6. Lv 5 is ×5.2, and it needs the Chipper at Lv 200, like the other lines.
  - Chair Line: ×1 through Lv 56, then up to ×26 at Lv 60 when the line is Lv 1. At the Lv 3 a Lv 60 workshop can buy, that is ×31. Lv 5 is ×36. The curve starts only once the Plywood Mill can feed Cabinets and the Boat Yard, so the extra chairs do not bring the plywood pinch back.
- Both need Forest Legacy 25 (the Tier II gate, one Replant). A fresh run cannot buy them.
- The building sheet names the line and shows the live yield. The recipe line is the base (6 logs → 6 chips, 4 planks → 1 chair), before yield. Chip yield is `base 1 × level curve × Drum Chipper`. Each line shows its own multiplier now and at Lv 5, so "×4" is not read as the ×13.80 total and "×26" is not read as a cap the line has not reached. Buying stays on the Upgrades list.

### Changed
- **What the lines cost.** The catalog sticker is still 15× the building's first level (the same ratio as Peeler Knives). That sticker is pocket change once the building is at the level that unlocks the line: a Lv 60 Chipper upgrade was 34.1M beside "Drum Chipper next 180K", and a Lv 60 workshop was 451M beside "Chair Line next 1.44M". `upCost` now charges the larger of
  - 15× one more level of that building, at the higher of its unlock level (28 / 56) and its current level, and
  - 30 seconds of income (`RELIEF_SEC`, the same income reference as insurance),
  then ×12 per level, the way every other line grows and the way Sharper Axes keeps a late floor so the number cannot go tiny.
  Forest value scales the building cost and the income floor, so after a Replant the price is still a real purchase. A quiet income at the unlock level pays exactly 15× the building's current upgrade. A 1B/s income pays 30 seconds of it instead.
- `test/v250.py`: yield is output only (logs and planks in do not change, speed does not change), gates, the price at unlock is 15× that building's current upgrade and at least 30 seconds of income (forest value ×1/×50/×675/×1e6/×1e12, and again at Lv 60), the opening script matches v2.49, equal-level bound time vs v2.49, Replant clears the lines, v2.49 / v2.39 / v2.33 / v2.24 and damaged saves, desktop click and iPhone 13 / Pixel 7 touch, release shots, no console errors or 404s.
- `test/v232.py` clears the Drone Port trophies before the Lv 5 / Lv 10 check. The steady-state sim sets the port to Lv 10, and a live-loop tick in that gap was awarding Sky Highway before the climb.

### Balance (equal levels, every non-repeatable research node, workstations at the level gates, each new line bought as far as that level allows)

Chips-bound time is the share of the steady run where the Pellet Press or the Paper Mill is waiting on chips (fed under 95 %). Chairs-bound time is the same for chairs. Fed is the share of full speed the building actually runs at.

| Level | Chips-bound, v2.49 | Chips-bound, v2.50 | Chairs-bound, Cabinets & Boat Yard | Chairs-bound, Showroom | Plywood-bound |
|---|---|---|---|---|---|
| 40 | 100 % (fed 25 %) | 100 % (fed 53 %) | 100 % → 100 % (Chair Line not open) | 100 % → 100 % | 0 % → 0 % |
| 50 | 100 % (fed 31 %) | **0 %** (fed 100 %) | 100 % → 100 % | 100 % → 100 % | 0 % → 0 % |
| 60 | 100 % (fed about 50 %) | **0 %** | 100 % → **0 %** (fed 100 %) | 100 % → **0 %** (now waits on furniture) | 0 % → 0 % |
| 80 | 100 % (fed 71 %) | **0 %** | 100 % → **0 %** | 100 % → **0 %** | 0 % → 0 % |
| 100 | 0 % (the v2.29.1 curve) | 0 % | 100 % → **0 %** | 100 % → **0 %** | 0 % → 0 % |
| 150 | 0 % | 0 % | 100 % → **0 %** | 100 % → **0 %** | 0 % → 0 % |

The Showroom's next limit is furniture, which Chair Line does not make. Cabinets and the Boat Yard run at full speed from Lv 59 without waiting on plywood.

### Unchanged
- Recipes, including the Wood Chipper, Carpentry, the Paper Mill and the Boat Yard. Overflow routing and order rewards. Logs stay raw material and are never sold. The first minutes of a run match v2.49 (the early script and `test/balance.py`). A save from v2.49, v2.39, v2.33 or v2.24 still loads.

## [2.49] — 2026-11-08

**Faster, deterministic tests, and a phone order line that keeps its timer.** The Log Yard tap checks and the HUD order-line check were racing the live 100 ms loop, or measuring a font's line box. Gameplay, recipes, prices and overflow rules are unchanged.

### Fixed
- On a phone, the project step's countdown was painting underneath the 🔗 badge (the active card was capped at 250 px, and the badge took the end of the row). The chain card now uses the same width as the other phone cards, the one that already stops short of the action buttons. The progress row is a single 16 px line: a very long amount ellipsizes, and the timer stays whole and clear of the badge.

### Changed
- `test/_pace.py` freezes `Date.now()` for the suites that were racing the game loop. `loop()` then sees dt 0, so a gap between two checks cannot drain a full Log Yard before `chop()`. Game time still moves only when a test calls `tick` or `TT.simulate`. `paint()` draws one settled frame in place of the old fixed sleeps.
- `test/v240.py`: the full-yard tap and the no-sink tap set the yard, the forest and the sinks in the same turn, and the on-screen tap is one real click or touch while the clock is held. The Wood Chipper lot tap uses the same explicit touch events as the other phone suites. The balance sims and the frame-cost check are unchanged, so the suite stays on the serial schedule.
- `test/v234.py`: the HUD check is "one line, timer clear of the badge", not "the line box is at most 20 px", which failed on a system font whose 12 px line is 21 px tall. The fixed sleeps around the board are gone. The multi-Replant sims are unchanged.
- `tools/test_all.py`: `v240` stays serial. `v234` and `v249` are not load-sensitive.

### Added
- `test/v249.py`: the same tap and HUD checks on desktop, iPhone 13 and Pixel 7, a long amount that must not cover the timer, landscape, and v2.39 / v2.33 / v2.24 / damaged saves.

### Unchanged
- Overflow routing, order-chain rewards, recipes and costs. Logs stay raw material and are never sold. A save from v2.39, v2.33 or v2.24 still loads.

## [2.48] — 2026-11-07

**Calm advisor badges on phones (maintenance item 8, part 3).** v2.44 cleared the info pills from a late-game phone at the fit zoom, and the Bottleneck Advisor was still pinning a round "waiting on X" badge on every starved building.

### Added
- `advBadge` uses the same `dcOn()` / `dcCalm()` gate as the scene pills. On that calm view, spare-stock badges (Panel Press, Decor Studio) and mild orange waits (feed at least 60%) hide until you zoom in.
- Real starvation stays actionable: among the bad waits, only buildings in the top bottleneck from `advList()` (the highest lost-income group that is not spare stock) keep a badge, and at most 3 of them, worst-fed first. The building under the pointer, or open in the sheet, always keeps its badge.
- The kept set is ranked once per frame. Skipped badges bump `scene.dcHid` and `scene.dcAdv`.
- Settings → Scene labels: Auto also says that extra waiting badges hide until you zoom in. Alerts still show.
- `test/v248.py`: desktop late game still shows every forced badge; iPhone 13 and Pixel 7 early game unchanged; late fit hides spare and mild badges and keeps a bad top-bottleneck badge; double-tap zoom and Settings → Always bring them back; landscape phone; read-only; v2.47 and damaged saves; release shots.

### Unchanged
- Desktop, the early game, a zoomed-in phone, and Scene labels → Always. Supply Flow "Top bottlenecks", the building-sheet waiting chip, and the advisor hint are the same. No economy, recipe, cost, or save-schema change, and the badges still write no game state.

## [2.47] — 2026-11-06

**Line upgrades for the newer mills (maintenance #6).** The Veneer Peeler, Beam Saw, Plywood Mill and Glulam Plant had
workstations and research, but no leveled ×2 like Steam Saw, Retort Kilns or Automated Assembly.

### Added
- Four upgrade lines, Lv 0–5, same rules as the older ones (`g(L) = 1 + 0.1·(L−1)`, cost ×12 per level, Lv 2+ needs the
  building at Lv 25 / 50 / 100 / 200): **Peeler Knives** (Veneer Peeler), **Log Carriage** (Beam Saw), **Daylight Press**
  (Plywood Mill), **RF Curing** (Glulam Plant). Lv 1 is exactly ×2 speed; Lv 5 is ×2.4.
- Each base price is 15× that building (the same ratio as Steam Saw to the Sawmill). `upCost` still multiplies by forest
  value, so after a Replant the price stays in proportion to the building and is never a leftover early-game coin.
- The building sheet names the line and its next cost. Buying stays on the Upgrades list.
- Daylight Press multiplies on top of the Plywood Mill's supply parity (`upBld` / `resBld`), so the ×2 still shows when the
  workshops' research was already ahead. The Veneer Panel Press keeps pace with the Peeler's research only, not with Peeler Knives.
- `test/v247.py`: exact ×2 / ×2.4, level gates and texts, forest value ×1/×50/×675/×1e6/×1e12, parity and press pace, early
  game identical to v2.46, Replant reset, v2.46 and damaged saves, logs still unsellable, desktop click and iPhone 13 / Pixel 7
  touch, release shots, no console errors or 404s.
- `test/v22.py`, `test/functional.py` and `test/shot.py` load `bot.js` from the repo instead of a fixed checkout path.

### Unchanged
- Recipes, building costs, workstations, research nodes and managers. Logs stay raw material and are never sold. A fresh run
  cannot buy these lines until the building reaches Lv 2, so the first minutes match v2.46.

## [2.46] — 2026-11-06

**Chopping upgrades scale late (maintenance #4).** Sharper Axes (×2) and Golden Axe (×5) were flat multipliers on a tap
worth 1 log, so once collectors ran at thousands of logs/s they were dead purchases.

### Changed
- Sharper Axes also sets a floor of 1 % of your logs/s per tap, Golden Axe 4 % (`M.chopAxe`, scaled by the v2.22 level rule:
  Lv 5 = 1.4 % / 5.6 %). `chopPower()` = (max(flat chop, `chopAxeVal()`) + Ambidextrous %) × Replant bonus. The flat value
  stays larger until logs/s is in the hundreds, so the early game is exactly unchanged; after a Replant the tap is the larger
  of the two, never tiny. Odd log rates (NaN/∞/0) fall back to the flat value.
- Leveled upgrade texts now scale every number in the description (`upDesc` regex is global).

### Added
- `test/v246.py`: exact early 1/2/10 taps, late 5 % floor + combo, level scaling + text, after-Replant values, odd rates,
  v2.45 and damaged saves, desktop click buy, iPhone 13 / Pixel 7 touch buy, release shots, no console errors or 404s.

## [2.45] — 2026-11-05

**Fire Station prices scale with the game, and test runs get a load-aware schedule.** The fixed v2.4 price ladder became
negligible late in a run, just like Insurance before v2.42.

### Changed
- `stationCost(l)` = max(the original 60K × 6^l price × forest value `cs()`, `STATION_SEC[l]` × the shared safety income
  reference), with `STATION_SEC` = 15 / 45 / 120 / 300 / 600 seconds for build / Lv 2 / 3 / 4 / 5 (`js/staff.js`). The early
  game pays exactly the old prices. Fire protection, station levels, Replant retention and save data are unchanged.
- Staff → Fire Safety explains that the price follows forest value and income. Its scene lot, attention item and buy button all
  use the same scaled cost.
- `tools/test_all.py`: one command runs all `test/v*.py`, `functional.py` and `balance.py`; independent suites use four workers
  by default, while `v20`, `v28`, `v224`, `v226`, `v231`, `v25`, `v2151`, `v2201`, `v232`, `v238`, `v239`, `v240` and `v245` run alone to avoid CPU-load
  flakes. `--workers N` tunes the pool and `--quick` shortens only the v28 soak to 60 seconds. Logs and `summary.json` go to the
  ignored `test/results/` directory. `test/balance.py` no longer hard-codes its checkout path.
- `test/v24.py`: the legacy ×6 assertion now accepts a higher income-floor price.
- Two test-only flake fixes: `v2201` seeds the bot simulation (random offer/event choices previously moved its 5-minute earnings
  threshold), and `v231` measures belt travel from one explicit simulation step instead of subtracting two asynchronous live-scene
  samples, which could pair different goods after the moving belt offset wrapped. Game motion is unchanged. `v238` dispatches touch start/end explicitly instead of `touchscreen.tap()`: Chromium occasionally drops that convenience call under mobile emulation, which left the guide waiting for its fifth chop. Real touch handling is unchanged.

### Added
- `test/v245.py`: exact early-game ladder, income floors, ordered levels, forest value ×50/×675/×1e6/×1e12, odd states, purchase
  affordability and charge, v2.44 and damaged saves, desktop mouse + iPhone 13 / Pixel 7 touch, UI copy, touch targets, release
  screenshots, and no console errors or 404s.

## [2.44] — 2026-11-05

**Calm scene on phones (maintenance item 8, part 2: late-game scene clutter).** In v2.43 the phone fit view of a late-game
factory still drew every scene pill: Lv tags on each building, lock/price tags on lots, helper tags (Tree Nursery, Research
Lab, workshop lots), the 📅 daily-contract chip, Builders' "crews out" and job chips, yard/dock labels and power status.

### Added
- `js/declutter.js`: `dcOn()` = phone (≤ 720 px wide, or a landscape phone ≤ 520 px tall) × camera zoom ≤ `DC_ZOOM` (1.35) ×
  fit × late game (≥ `DC_LATE` = 12 buildings built) × not `S.prefs.dcAll`. `dcCalm()` caches it per frame; `scene.dcHid`
  counts what was skipped.
- `pill()` (js/scene6.js) skips pills marked `{lo:1}` in the calm scene and returns an empty rect. Marked: built-building Lv
  tags (unless hovered/selected), unaffordable or locked factory lots, 📐 plan tags, the Log Yard / Shipping labels, campus
  lots (Research Lab, workshops) and the Tree Nursery, harbour board / unaffordable harbour, power plant status, Builders'
  status, Premium Area lock and Phase 3 tag. The daily-contract office chip and Builders' job chips skip in the calm scene
  (the HUD 📅 chip carries contracts; scaffolding still shows).
- Settings → **Scene labels: Auto / Always** (`S.prefs.dcAll`, saved; damaged values dropped; old saves = Auto).
- `test/v244.py`: v2.43 before shot, desktop unchanged (mouse wheel), iPhone 13 + Pixel 7: early game keeps tags, late fit
  hides info tags, alerts still draw, double-tap touch zoom brings tags back, back to fit, Settings tap + reload, landscape
  phone, read-only check, v2.43 + damaged saves.

### Unchanged
- Desktop, the early game, alerts (fires, FULL, setbacks, retooling, order offers, deliveries, advisor badges), affordable
  factory lots, floating numbers. No game state is written.

## [2.43] — 2026-11-04

**Calm notifications (maintenance item 8, part 1: late-game clutter on phones).** In v2.42 every `toast()` was appended to one
stack: phones showed the first two of up to five, so in a late-game burst routine toasts (weather, level-ups) stayed on screen
and the 6th toast silently removed the oldest, often the setback the player most needed to see.

### Added
- `js/notify.js`: every `toast()` (now a one-line wrapper in `js/logic_b.js`) goes through `ntPush`.
  - Priorities (`ntPri`): 3 setbacks and fires (`bad-toast`), 2 milestones / trophies / golden / forest toasts and feedback for
    something the player just tapped (`window.event`), 1 everything else.
  - At most `NT_CAP_PHONE` = 1 toast on a phone (portrait ≤ 720 px or a landscape phone), `NT_CAP_DESK` = 3 on desktop. The rest
    wait in a queue (≤ `NT_QMAX` = 8), highest priority first; a more important toast takes the slot of a less important one at
    once. While something waits, the toast on screen hurries (≥ 1.2 s on screen). Waiting toasts older than `NT_WAIT`
    (8 / 30 / 45 s by priority) go to the log only.
  - Repeats (`ntKey`: same text with the numbers masked, e.g. "Kiln → Lv 41/42/43") collapse into one toast with a ×N badge,
    on screen, in the queue and in the log.
  - Phone durations `ntDur`: routine 2.2–3.6 s (×0.72), setbacks ≤ 5 s; desktop unchanged. Tap / click dismisses a toast.
  - 🔔 +N pill under the toast (waiting + unseen) opens the notification log (`ntOpenLog`, modal, last `NT_LOG` = 40 of this
    session, newest first, colour by priority, unseen marked).
  - Settings → Notifications: **All / Important** (`S.prefs.ntQuiet`; Important keeps priority ≥ 2 on screen, the rest only go
    to the log) and a 🔔 Log button.
- Compact premium-order offer on phones (`ntOrderCard`, called from `render()`): after `NT_OC_MINI` = 7 s the offer card shrinks
  to one row (client, 🪙 reward, ✕ / ✔ Accept; 180 → 56 px). A new offer pops in full size; desktop is unchanged.
- `test/v243.py`: rules (keys, priorities, caps, durations), desktop burst / click dismiss / expiry / setback never lost,
  iPhone 13 + Pixel 7 touch (one toast, the setback first, fits, clear of the HUD row, forest chip, side buttons, bottom bar
  and order card, ×3 merge, tap dismiss, hurry, pill → log → close, Settings Important by tap + reload), compact order card
  (shrinks, fits, accept and decline by tap, new offer full size, desktop never), landscape phone, v2.42 + damaged saves,
  and a before shot of the same burst on the v2.42 snapshot.

### Changed
- Phone toast style: 13 px, tighter padding, at most ~3 lines (68 px), smaller trophy medal. The old `nth-child` CSS caps are
  gone (the queue decides what shows).
- Toasts take taps (to dismiss); the toast container still lets taps through around them.

### Saves
- No new save data. `S.prefs.ntQuiet` is only written when chosen; a missing or damaged value means **All**.

## [2.42] — 2026-11-04

**Insurance prices scale with the game.** The Insurance ladder was fixed since v2.26 and became trivially cheap late in a run and after Replants.

### Changed
- `insCost(l)` = max(v2.26 price × forest value `cs()`, `INS_SEC[l]` × this run's income), `INS_SEC` = 20 / 60 / 180 s for Lv 1 / 2 / 3
  (`js/mishaps.js`, old price kept as `insBase`). Early game (forest value 1, income below ~7.5K/s) pays exactly 150K / 1.5M / 15M.
  The v2.41 no-claims discount still applies on top. No save changes: old saves load as before.

### Fixed
- Flaky `test/v226.py` check "Repair now … runs again". Root cause: the test repaired a randomly picked building and then
  required it to produce in the next tick, but earlier checks in the same page leave random stocks, so the pick was sometimes
  idle for reasons unrelated to repair (Furniture waiting on veneer, or a full output store). The game was right; the check now
  feeds that building's inputs, empties its outputs and also asserts the breakdown is cleared.
- `test/v241.py` version check accepts later versions; `test/v232.py` Lv 5 drone bound widened to ×1.65 (it read ×1.58 since the
  v2.39 plywood balance, also on the v2.41 tag).

### Added
- `test/v242.py`: early ladder unchanged, income floor, forest value ×50/×675/×1e6/×1e12, odd states, discount, buy + Replant keep,
  v2.41 + damaged saves, repair-runs-again for every building, Safety sheet price + buy by mouse (desktop) and tap (iPhone 13 / Pixel 7).

## [2.41] — 2026-11-03

**Insurance claims & safety drills** (maintenance proposal 7). Bad luck becomes a decision, not only a loss.

### Added
- **Claims** (`js/claims.js`). With Insurance Lv 1+, every setback that hits you (not the ones stopped) leaves a claim, at most
  3 open, each for 10 min. Claim value = the coins lost, at least a few seconds of this run's income (`CL_SEC`: 10–30 s) and
  ≥ 20 × forest value. **File** pays 40 % + 10 % per insurance level now; **Bank** adds a −20 % no-claims discount (up to −60 %)
  to the next safety drill or Insurance upgrade, used up by that purchase.
- **Safety drills.** Once setbacks can happen, pay max(200 × forest value, 90 s of income) for an 8-min drill: 40 % of setbacks
  are stopped ("🦺 Your drilled crews", logged as stopped) and breakdown / storm repair times are ×0.75. 4-min cooldown.
- Safety sheet: Safety drill card and Claims list (File / Bank buttons, expiry timers); the Safety button dot also lights for open claims.
- 2 trophies: 📝 Paperwork Pro (settle 5 claims), 🦺 Safety First (run 5 drills).
- `test/v241.py` (rules, scaling, Replant, saves, desktop mouse + iPhone/Pixel touch).

### Unchanged
- Setback odds, loss caps, Insurance levels and Repair now are as in v2.26. No claims without insurance, so the early game is unchanged.
- Replant keeps the banked discount and stats; open claims and a running drill end. Old saves load with an empty claims state.

## [2.40] — 2026-11-02

**Log Yard overflow: a fix for "Yard full"** (player request). When the Log Yard was full, the collectors stopped and
every collector upgrade above what the mills used was wasted. Now the logs that don't fit go on to the Wood Chipper and
the Biomass Power Plant.

### Root cause
- The Log Yard holds about 3 minutes of collection (`logCap()` = max(600, collector rate × 180)). Once it was full, the
  collectors' extra logs were thrown away every tick, and `S.yardRun` dropped, so the collectors idled and the forest was
  left standing. Logs can't be sold (v2.20.1), so a collector upgrade that outpaced the Phase-1 mills bought nothing.

### Added
- **Overflow to the Wood Chipper.** The logs a full yard can't take go straight to the Chipper's overflow chute. The chute takes
  up to **½ of the Chipper's own log intake** (`OVF_CHIP`), at its normal recipe and chip yield, and only while the chip
  store has room. It never takes logs from the yard stock, so Phase-1 mills are never short.
- **Overflow to the power plant.** Whatever the chute can't take, the Biomass Power Plant burns **before** pellets and charcoal,
  in every log-fuel mode except Off (0.3 fuel per log, as before). It burns no more than its normal fuel need, so the plant
  doesn't get bigger or stronger. The pellets and charcoal it saves are sold or go to contracts.
- Only the logs neither sink takes are lost, and only then do collectors idle. Taps on the forest with a full yard go on as
  overflow too. Without a Chipper or a power plant, the yard works as before.
- **HUD:** the log chip shows "↪ rate" with a teal ring while overflow is used (amber if some collectors still idle). "Yard full"
  now appears only when no sink can take the logs, and its tooltip names the fix.
- **Market → Logs:** the Log Yard bar reads "Full · overflow ↪ 🌀 Chipper X/s · ⚡ Power Y/s", plus the idle rate when there is one.
- **Supply Flow:** a new "↪ Overflow" line, and teal arcs from the Log Yard to the Chipper and the power plant.
- **Bottleneck Advisor:** a full yard with idle collectors is listed under Top bottlenecks with a one-tap fix: build or switch on
  the Wood Chipper, build the Power Plant, allow log fuel, or upgrade the Chipper. The phone attention line uses the same fix.
- **Wood Chipper sheet:** "↪ Overflow chute: up to X logs/s · now Y/s → Z chips/s". **Power Plant sheet:** an "↪ Overflow logs"
  row, and the log-fuel note explains that overflow burns first.
- **Scene:** the Log Yard label reads "↪ overflow", and a calm "↪ 🪵→🍂" / "↪ 🪵→⚡" float rises over the Chipper or the plant
  every few seconds.

### Unchanged
- No Log Yard capacity upgrade, and logs are still never sold, auto-sold, shipped or ordered.
- Chipper recipe and cost, Log Yard cap, plant fuel need and boost, order rewards (v2.25) and costs × forest value.

### Balance (from `test/v240.py`, compared with v2.39)
- The early game is identical: in the 2 h scripted run the yard never overflows, and coins, levels and collectors match exactly.
- Collectors matched to the mills: no change at any stage.
- Collectors bringing 1.5× what the mills use: income **+13.5 %** (start, 1e6), **+9.4 %** (1e7), **+6.4 %** (1e8), **+7.9 %**
  (tier III, 1e10), **+1.8 %** (late, 1e13). Collectors stay busy **83–100 %** of the time instead of **67–79 %**.
- The gain is capped by the two sinks: 3× and 10× surplus give the same gain as 1.5×, at most +13.5 %.
- At tier III, the extra chips lift paper and pellets by **+47 %** (paper 11.6K → 17.1K/s), which eases the chip pinch. More pellets
  are sold (+20 to +85 %; at tier III from almost none to 3K/s) because the plant burns overflow logs instead.
- Power is unchanged everywhere (100 %). Phase-1 mills are never short of logs, no logs are sold, and the stock stays within the cap.
- At forest value ×1 / ×50 / ×675 the gain is the same (+7.9 / +8.4 / +8.4 %), so there are no tiny numbers after a Replant.
- In the greedy 3-run Replant sim the yard never overflows. Runs, Replant times (15 min) and earnings match v2.39.

### Saves
- No new save fields. v2.39 saves and damaged saves load, and overflow starts on the first tick. Offline time uses overflow too.

### Tests
- New `test/v240.py` covers:
  - rules, the split and caps, chute-first priority, log fuel Off, a full chip store, no sinks behaving as before, and manual taps;
  - the early game vs v2.39 and the balance table (5 stages × 4 collector surpluses);
  - forest value, the greedy sim, saves and offline time;
  - HUD, Supply Flow, Market, Chipper and Power sheets and the Advisor fix, on desktop (mouse) and iPhone 13 / Pixel 7 (touch);
  - frame cost, and no console errors or 404s.
- `test/v224.py`: log-fuel checks count overflow logs too. "Backup" still burns no logs from the yard stock.

### Next ideas
- Insurance claims & safety drills (maintenance proposal 7). Photo mode was dropped.
- Paper and chairs for the premium workshops.
- Remaining maintenance items 4, 8 and 10 from `docs/maintenance-v2.28.1.md`.

## [2.39] — 2026-11-01

**Late-game plywood balance** (a next idea from v2.37 / v2.38). Parquet, the Toy Workshop and Timber-frame Houses kept
waiting on the Plywood Mill in the late game, while the Veneer & Decor line competed for the same plywood and veneer.

### Root cause (found by simulation)
- The Plywood Mill costs 3.75× the Parquet Workshop and unlocks through research, so for the same budget it sits about
  7 levels behind its workshops. Their ×2 milestones always land first, and right before each of the mill's own milestones
  it made only **57–85 %** of the plywood its workshops could use (research tiers I–III, cost-balanced 1e8 / 1e9 / 1e11).
- Research sped the workshops up early (Atelier Methods, Toy Line, CNC Workshop, Craftsmanship) while the mill's own boosts
  (Laser Grading, Cold Press) came late. With every other input topped up, all plywood workshops ran at **70–74 %**, and the
  Decor Studio got only 9–39 % of its spare plywood at 1e14–1e15.
- At tier V it flipped: Zero-waste ×2 and Throughput pushed the mill to 2–3× demand, so plywood and veneer were sold raw.

### Changed
- **Press yield ×1.4** (`PLY_PRESS`), and the yield curve's early start now begins at Lv 1 instead of Lv 10. Every sheet of
  veneer gives more plywood; the recipe (4 veneer + 2 glue → 3 plywood), the cost (🪙15M × forest value) and glue use are
  unchanged, so the mill takes no extra veneer or glue.
- **Supply parity.** The Plywood Mill's research speed is now the higher of its own and the plywood-weighted research speed
  of the workshops it feeds (Parquet, Cabinet Studio, Toy Workshop, Boat Yard, Timber-frame Houses). A workshop boost no
  longer outruns the mill. The Decor Studio uses spare plywood only and never sets the pace.
- **Zero-waste Mill ×2 and Throughput** now boost the primary mills only, no longer the Plywood Mill (parity already keeps
  it in step), which removes the tier V over-supply.
- **Veneer Panel Press** keeps pace with the Peeler's research. It still only takes spare veneer that no other line needs,
  so late veneer no longer piles up.
- **Plywood Mill sheet:** the yield line shows "×Y plywood per sheet · Lv N+1: ×Y2", a 🏭 balance line ("At full speed X/s ·
  workshops can use Y/s", green / amber / red with "upgrade the mill" when short) and a 🤝 parity line when it applies. The
  Panel Press sheet shows its Peeler pace. No new HUD elements.

### Balance (from `test/v239.py`)
- Plywood made ÷ what the workshops can use, cost-balanced 1e8–1e15: tier II **0.57–1.46 → 1.13–2.56**, tier III
  **0.57–1.42 → 1.13–2.56**, tier V **1.22–3.04 → 1.20–2.66**.
- Steady state (every input but plywood topped up and a normal factory, tiers II/III/V, 1e9–1e15): no workshop waits on
  plywood, the mill never backs up, the Decor Studio is always fed, and the Furniture Factory and the mill never wait on
  veneer. At tier V less veneer and plywood are sold raw than in v2.38.
- Income in a normal factory: tier II +6 to +13 %, tier III +9 to +20 %, tier V −1 to −8 % (the Zero-waste over-supply that
  was sold raw is gone).
- Greedy 4-run multi-Replant sim: plywood short 0 % of the second half of each run.
- The early game is identical to v2.38 (2 h scripted run, same coins and levels). Costs, order sizes and rewards still scale
  with forest value (audit at ×1 / ×50 / ×675), and the v2.25 order rewards are unchanged.

### Known limits
- At the start of the premium phase (≈1e8) veneer from the Peeler is the limit, not the mill. Parquet runs at 85 % there
  (43 % in v2.38).
- At tiers II–III a normal factory sells more spare plywood raw, because the workshops are held back by paper and chairs
  (maintenance item (a)1), not plywood.

### Saves
- No new save fields. Every older save loads; the new rules apply from the first tick.

### Tests
- New `test/v239.py`: yield and recipe rules, parity maths, Zero-waste / Throughput scope, Panel Press pace, early game vs
  v2.38, the made/need table, relieved and normal steady state, the greedy sim, the forest-value audit for plywood, flooring,
  cabinets, toys, boats, houses and decor orders, a v2.38 save and a damaged save, the sheet lines on desktop (mouse) and
  iPhone 13 / Pixel 7 (touch, full-height sheet, no sideways scroll), and no console errors or 404s.
- `test/v2291.py`: the Plywood Mill early-start check now accepts the v2.39 curve (Lv 10 ≥ ×1).

### Next ideas
- Insurance claims & safety drills (maintenance proposal 7).
- Photo mode / share card (maintenance proposal 12).
- Paper and chairs for the premium workshops: at tiers II–III they hold back Parquet, Toys and Cabinets more than plywood now does.
- Veneer at the start of the premium phase (Peeler pacing around 1e8).
- Remaining maintenance items 4, 8 and 10 from `docs/maintenance-v2.28.1.md`.

## [2.38] — 2026-10-31

**Onboarding for new players** (maintenance notes item 7 from `docs/maintenance-v2.28.1.md`, and a next idea from v2.37). A
fresh game used to open on 16 locked lots with no hint to tap the forest. A brand-new save now gets a short **First steps**
guide for its first minutes. It is a small card plus a pointer on the scene, it can be skipped, and it never gives anything.

### Added
- **Six steps** (the card shows "Step N of 6" with progress dots and a bar where it helps):

  | # | Step | Done when | Pointer / highlight |
  |---|---|---|---|
  | 1 | 🪓 Tap the forest to chop logs | 5 chops (or a Lumberjack / Sawmill) | 👆 on a forest spot next to the Log Yard |
  | 2 | 🧔 Hire your first Lumberjack (free) | 1 Lumberjack | gold ring on 👷 Crew, then on the Lumberjack's **Hire** |
  | 3 | 🪚 Build the Sawmill with 🪵 40 logs | Sawmill Lv 1 | 👆 on the forest until you have 40 logs, then on the Sawmill lot; ring on **🔨 Build** in its sheet |
  | 4 | 🪙 Earn your first coins | coins for the next Sawmill level | 👆 on the forest (more logs → more planks) |
  | 5 | ⬆️ Upgrade the Sawmill | Sawmill Lv 2 | 👆 on the Sawmill; ring on **Upgrade** |
  | 6 | 📋 Take your first client order | an accepted order or daily contract | ring on the order card's **✔ Accept** (before 🪙250: progress to the first call) |

  A wrap-up card ("You're set, Tycoon!") points to ⚠️ hints, 🔀 Supply Flow and the replay in Settings, then closes on
  **Let's go!** or after 40 s. Steps you have already done are skipped, so a player who plays ahead is never held back.
- **Skip ✕** in the card header ends the guide at once (a toast says where to replay it).
- **Settings → First-steps guide → 📘 Replay** shows it again at any time, also for older saves. In a replay, steps that are
  already done show ✅ and wait for **Next ›** instead of skipping by themselves.
- **Layout.** On desktop the card is 300 px wide at the bottom left. On phones it sits above the bottom bar, left of the round
  side buttons. Each time the HUD updates, the card picks the first spot that covers none of the open sheet, the order card,
  the daily chip, the side buttons, the jump bar or the Supply Flow legend. Above a tall sheet it shrinks to a slim strip under
  the HUD. On landscape phones it sits right of the rail and clear of the side sheet. The scene pointer hides behind sheets
  and the card, and the pointer and highlights ignore taps (`pointer-events:none`), so the scene stays the main part of the
  screen. `prefers-reduced-motion` stops the animations.

### Rules
- **Brand-new saves only.** The guide starts when the game finds no save (first visit, or after ⟲ Reset). Every save from
  v2.37 or older loads with the guide marked as not needed (`S.ob.st='old'`) and never sees it unless you press Replay.
- **No free resources.** The guide only reads the game state. It gives no coins, logs, levels or boosts, and there is no
  trophy (a trophy is +2 % production). The early-run pacing and `test/balance.py` are unchanged.
- A run that is already far past the first minutes (🪙1M earned, or after a Replant) ends a running guide quietly. Replant
  keeps the guide state.

### Saves
- New `S.ob` (`st` on / done / skip / old / off, `step`, `rep`). Older saves get `old`. A damaged value (text, null, an
  array, an unknown state, a step out of range) is repaired on load and the guide does not show.

### Tests
- New `test/v238.py`: the whole walkthrough on desktop, iPhone 13 and Pixel 7 by mouse and touch. It taps at the pointer
  to chop, hires through the highlighted buttons, builds the Sawmill by tapping the lot and through its Build button,
  upgrades and accepts the first order. It checks that the card never covers the sheet, bottom bar, side buttons or order
  card, that the pointer stays off sheets, the full-height sheet and landscape layouts, skip (mouse + touch, kept after
  reload), Replay from Settings with Next, reset, the quiet end, Replant, 7 old or damaged saves, that no state outside
  `S.ob` changes while the guide runs, and no console errors or 404s.

### Next ideas
- Late-game plywood balance (Parquet, Toy Workshop and Timber-frame Houses all wait on the Plywood Mill).
- Insurance claims & safety drills (maintenance proposal 7).
- Photo mode / share card (maintenance proposal 12).

## [2.37] — 2026-10-30

**Seasonal export contracts** (maintenance proposal 9 from `docs/maintenance-v2.28.1.md`). Every season of the world clock
(v2.3) now brings one themed export contract from a foreign buyer, with a trophy for each season. It ties the seasons and
weather into goals and gives daily play a 21-minute target.

### Added
- **One contract per season** (a season lasts 21 min), in a new **Season** tab of the Orders sheet (📅 Daily · 📋 Clients ·
  ❄️ Season):

  | Season | Contract | Buyer | Goods it asks for (first the factory makes) | Trophy |
  |---|---|---|---|---|
  | 🌸 Spring | Spring Building Season | Nordic Housing Fair | timber-frame houses, glulam, beams, veneered panels, planks | Spring Builder |
  | 🌻 Summer | Summer Leisure Export | Riviera Leisure Co. | boats, toys, artisan flooring (decking), grill gift boxes, chairs, bark mulch | Summer Trader |
  | 🍂 Autumn | Autumn Home Fair | Harvest Home Fair | luxury furniture, decor, cabinets, furniture sets, stationery, chairs, paper | Harvest Fair |
  | ❄️ Winter | Winter Heating Export | Nordic Heating Co-op | pellets, charcoal, toys, gift boxes, wood chips | Winter Supplier |

- **Two lines per contract:** the season's headline good (the first one on the list that your factory really makes) plus the
  most valuable other themed good you make. A late factory gets glulam + planks in spring or pellets + toys in winter; an
  early one gets planks, chairs or pellets. Logs are never asked for.
- **Sign, skip or let it pass.** Until you sign, the amounts follow your output. A signed contract runs in **its own slot** (it
  does not use a client order slot) until the season ends. Each line takes at least 50 % of that good's output (loaded before
  the power plant takes its fuel) plus any surplus, and **📦 Deliver from storage** tops it up. When the season ends unfilled,
  the contract is simply missed, with no penalty. An unsigned offer is withdrawn in the season's last 3 minutes.
- **Season tab:** a hero in the season's colours, the time to the next season, the contract card (lines with progress, reward,
  trophy), a four-season row with your wins, totals (delivered / missed / earned) and the last contracts.
- **Minimal HUD:** a small **📦 New** / **📦 42 %** badge on the season chip (tap → Season tab), a line in the season popup,
  and the Orders button dot for a new offer. The isometric scene stays as it was. A delivered contract sends an EXPORT van off
  the yard.
- **Trophies (Factory systems):** *Spring Builder*, *Summer Trader*, *Harvest Fair*, *Winter Supplier* (one per season),
  *Four Seasons* (gold: all four) and *Seasoned Exporter* (silver: 10 contracts).

### Balance (v2.25 rules)
- **Amounts:** each line is half of what the line really makes (smoothed output, never above its potential) over a window of
  min(8 min, 60 % of the season left). Each line is ≥ 20 units, worth at least the forest-value floor (10 s × 2 🪙/s × forest
  value), and deliverable (≤ 60 % of the output over the window plus stock). A starved workshop is not asked for. The whole
  contract must be worth ≥ 1 s of this run's income (low enough for cheap heating goods in a big factory). Otherwise the two
  most valuable themed goods are used, and if even they are too small there is no contract that season.
- **Rewards:** 1.5–2.5 × the goods' value (v2.25 `ordPay`), × 1.2 seasonal premium, × 1.25 for premium goods, × managers and
  research. A premium line late in a run also pays +1 🌱, like premium client orders.
- **Unlock:** a Phase II line running and 🪙50K × forest value earned this run. In the greedy bot run the first offer comes
  after about 8 minutes, so the first minutes of every run play as before.
- **Replant:** the contract in hand ends. Trophies, counters and "this season is done" stay, and the new run unlocks it again.
- Fill sims (`test/v237.py`): a signed contract is filled by the lines alone in 5–12 minutes of the 21-minute season, mid game
  and late game (with the power plant burning pellets).

### Saves
- v2.36 and older saves load with no seasonal history. A damaged contract is dropped, damaged counters fall back to 0.

### Tests
- New `test/v237.py`: unlock and early game (greedy bot), the four themes (themed goods only, headline first, no logs),
  amount and reward rules, re-sizing, priority fill over ticks, own slot, deliver from storage, trophies, one contract per
  season, season end (no penalty), skip and withdraw, Replant, forest value ×1 / ×50 / ×675, fill sims for every season (mid
  and late game), saves (round trip, v2.36, damaged), offline, HUD badge and popup, desktop + iPhone/Pixel touch, no console
  errors or 404s.

### Next ideas
- Late-game plywood balance (Parquet, Toy Workshop and Timber-frame Houses all wait on the Plywood Mill).
- Onboarding for new players (a pointer to "tap the forest", first-build guidance).
- Insurance claims & safety drills (maintenance proposal 7).
- Photo mode / share card (maintenance proposal 12).

## [2.36] — 2026-10-29

**Workstation sets** (maintenance proposal 5 from `docs/maintenance-v2.28.1.md`). Levelling all three workstations of a building
together now pays a set bonus, which gives the stations system a mid-term goal and a reason to max one line.

### Added
- **🧰 Tuned Line:** all three workstations of a building at Lv 5 give that building **×1.10 speed**.
- **🏅 Master Set:** all three at Lv 10 give **×1.25 speed** in total, and the building's **manager skill is doubled**
  (for example Emre's Pace Setter on the Sawmill). Skills with a cap keep it: Lucky Batch stays ≤ 60 %, Lean Line ≤ 50 %,
  Fire Marshal ≤ 90 %. A manager never gets a skill they do not have.
- **Workstations tab:** two set rows under the gate line show what each set gives, how many stations already qualify (2/3)
  or ✅, and the manager's name. When a set is at most 4 station levels away, a hint reads "N station levels to 🏅 Master Set ·
  cost".
- **Toast** when a set completes, and a 🧰 / 🏅 badge on the building's level tag in the scene.
- **Trophies (Factory systems):** *Tuned Line* (a Lv 5 set), *Master Set* (a Lv 10 set), *Fully Kitted* (5 Master Sets in one run).

### Balance
- Sets are a speed multiplier on top of everything else, like the stations themselves. Set levels are bought at the normal
  station prices (Lv 5 stations are priced at the building's Lv 150 cost, Lv 10 at Lv 600, × forest value), so a Master Set is
  a late-run goal. Stations reset on Replant, so the sets do too; the trophies stay.
- The Replant Blueprints pacing sims (`test/v235.py`) and the workstation pacing checks (`test/v222.py`) still pass unchanged.

### Saves
- Older saves load as they are: a building whose stations already meet a set gets the bonus at once. Damaged station data
  counts as no set.

### Tests
- New `test/v236.py`: set tiers and effects, manager doubling within caps, buy flow at normal prices, trophies, Replant reset,
  sheet UI and scene badge, saves (v2.35, no stations, damaged), iPhone/Pixel touch. The whole suite (47 files) passes.

## [2.35] — 2026-10-28

**Replant Blueprints (item 12).** Save your factory as a plan: the building levels to aim for, your priorities, the crew and
upgrades, and the settings. After a Replant a planning office rebuilds it for you as coins allow. It pays the normal prices with
the coins you earn, so a new run starts without the repetitive clicking but costs exactly what it did before. This completes
the planning list (items 1–12).

### Added
- **Unlock (research):** *Site Blueprints* (📐, Science · Tier I, 400 RP before tier price and node growth) opens once you have
  done 1 Replant. *Master Plans* (🗺️, Science · Tier II, needs Site Blueprints) adds slots B and C and makes the office twice as fast
  (a step every 0.3 s instead of 0.6 s, up to 25 levels per step instead of 10). Research is kept through Replant, so the unlock
  is permanent.
- **📐 Blueprint tab** in the Replant sheet (next to Replant, Seed Shop and Goals):
  - **📸 Save current layout** stores the factory as it is now. Saving over a plan asks first.
  - **Target levels:** one row per building with its level, the target and a progress bar. Use − / + to change the target in
    steps of 5, and add a building that is not in the plan yet with +.
  - **Priority** per building: • normal, ⏫ high (treated as 4× cheaper), ⏬ low (4× dearer).
  - **Next up:** the next 5 steps with their price. A step the budget can't pay yet is shown in brown.
  - **Status** (restoring / saving up for X / paused / plan complete), a progress bar (levels reached / levels planned),
    ⏸ Pause / ▶ Resume, and a budget of 25 %, 50 % (default) or all of your coins.
  - **Also restore** crew (collectors, planters), upgrades, the wood species, storage, workstations and logistics
    (Forklift Depot, belts, Drone Port). This is one switch, on by default. The Premium Area is always restored when the plan
    has premium workshops.
  - **Settings applied after each Replant:** power fuel, log mode and reserve, plank sharing, auto-sell, staff posts and the
    Builders' Yard picks. *Apply now* applies them mid-run. Staff posts come back as soon as their building is rebuilt.
  - Clear the plan. With Master Plans there are three independent slots: A, B and C.
- **How the planning office works:**
  - It buys through the same purchase functions as a tap, at this run's normal (forest-value) prices.
  - It never spends more than the budget share of the coins you hold at that moment. Anything you buy by hand is simply not
    bought again.
  - It does one step at a time, every 0.6 s. Building steps can buy several levels in one go, up to 10, but only as many as the
    budget pays for.
  - The cheapest step goes first, weighted by your priorities, the way a careful player would buy.
  - It waits for the same unlocks you do: a revealed lot, research, the Premium Area, the workstation a milestone gate needs,
    and the Sawmill built from 🪵 40 logs. The free first lumberjack is the only other step that costs no coins.
  - It also works while you are offline. It stops when the plan is complete.
- **HUD chip 📐 N %** in the sub bar while a plan is being restored (grey with ⏸ when paused). Tap it to open the Blueprint tab.
- **On the map:** an empty lot in the plan shows a blueprint sheet (blue paper, white grid, a dashed outline of the building)
  and a "📐 Plan · Lv 25" tag ("📐 Lv 25" on phones). Levels bought by the office float up as "📐 +3 Lv".
- **Replant confirm:** "📐 Save this factory as Blueprint A first" (ticked when the slot is empty), a line saying the plan is
  rebuilt after the Replant, and 📐 Blueprints in the *Stays* list.
- **Trophies (Factory systems):** *Draughtsman* (save a blueprint), *Back to Plan* (restore a whole blueprint), *Master
  Planner* (restore one 10 times).

### Changed
- Phones: the Replant sheet tabs read 🌱 Replant · 🛒 Shop · 🎯 Goals · 📐 Blueprint, so all four fit on one line (≥ 44 px).

### Balance (pacing sim, `test/sim_v235.js`)
The same Replant is played three ways: by the greedy test player (buys the cheapest thing every 2 s with all its coins), by the
planning office alone with a 50 % budget, and by the office alone with all coins. The plan is the factory at the end of the
previous greedy run. The game's random luck is seeded, so every mode gets the same events.

| Legacy (forest value) | | greedy | office 50 % | office all |
|---|---|---|---|---|
| 0 (×1.36) | earned at 10 / 20 min | 0.92M / 15.3M | ×0.75 / ×0.77 | ×0.83 / ×0.85 |
| | levels in the first minute | 14 | 11 | 12 |
| 400 (×49.7) | earned at 10 / 20 min | 814M / 19.7B | ×0.64 / ×0.74 | ×0.66 / ×0.76 |
| | levels in the first minute | 72 | 61 | 51 |
| 3,000 (×621) | earned at 10 / 15 min | 103B / 597B | ×0.66 / ×0.82 | ×0.72 / ×0.85 |

- The office is never faster than a greedy player. It takes the clicking away, not the cost.
- The cheapest building still costs 1.6–3.9 s of income mid-run (median), as with Replant 2.0.
- Every paid step in the queue costs at least 20 × the forest value. At ×675 forest value the cheapest is 46 ×, so no silly small
  numbers after a Replant.
- An early plan (7 buildings, 119 levels) is fully rebuilt in about 19–20 min. Larger plans reach 86–94 % in 15–20 min.

### Saves
- v2.34 and older saves load with no plan, a 50 % budget and the queue running. A damaged blueprint is replaced by an empty one.
  A damaged plan keeps its valid entries: unknown buildings are dropped, levels are clamped to 0–2,000 and bad settings fall back
  to the defaults.

### Performance
- The median frame cost is flat with the queue running and the chip updating (2.00 → 2.10 ms headless).

### Tests
- New `test/v235.py` (desktop, iPhone 13 and Pixel 7 touch). It covers the unlock (research + 1 Replant) and capture
  (levels, crew, upgrades, stations, settings, staff posts). It edits targets and priorities, then replants: the settings are
  applied, each step is charged exactly the normal price, and no step goes over the budget share, the 0.6 s gap or the unlocks.
  It also covers the free lumberjack and the log-built Sawmill, premium waits, priority order, pause and resume, a 25 % budget,
  the full restore and its trophies, and staff posts. Further checks: a huge forest value (×675), Master Plans slots, three pacing
  sims, the UI (chip, tab, buttons, rows, Replant confirm, planned lots), flat frame cost, saves (round trip, v2.34, damaged
  blueprint, damaged plan), offline, and no console errors or 404s.
- `test/v218.py` accepts the fourth Replant tab.

### Next
- The planning list is complete (items 1–12). Proposals for what comes next are in `docs/maintenance-v2.28.1.md`, section (b):
  for example *Workstation sets*, *Seasonal contracts*, *Town growth* and *Photo mode*.
- Blueprint follow-ups: an "auto-save at Replant" switch, and sharing a plan between slots.

## [2.34] — 2026-10-27

**Order chains (item 11).** Clients now also bring **projects**: a chain of 3 orders for the same client, such as the Royal
Embassy's library (archive paper → reading-room chairs → library cabinets). Only the first order is on offer. Each delivery
unlocks the next, larger order, and the last one pays a chain bonus on top. The project card sits at the top of the Clients
board and shows its progress.

### Added
- **Client projects:** 7 story projects from clients already on the board: Mountain Chalet, Hotel Refit, Suite Interiors,
  Embassy Library, Yacht Fit-out, Grill Season and New District. Each step has a list of goods that fit the story. The project
  uses the first one your factory makes now and never asks for the same good twice. Projects start after your first 2 client
  orders. A new one comes 1.5–3.5 minutes after the last one ends.
- **How a project runs:**
  - 🔗 *Start project* puts step 1 on the board as a normal running order. It needs a free order slot, like any order.
  - Delivering a step pays its reward and moves the next step straight into the same slot.
  - Each step has its own timer (3 / 4 / 5 min, longer for big amounts, at most 15 min). It collects from the line (≥ 70 % of
    the output) and can deliver from storage, like every client order.
  - If a step runs out of time, the project ends. The steps already delivered stay paid, and there is no penalty.
  - An offer you don't start waits 5 min.
- **Escalating rewards, built on the v2.25 rules:**
  - Every step is sized with the v2.25 order sizing (`ordPlan`: real output, at least 20 units, at least 5 s of this run's
    income with forest value as the floor). A growing difficulty factor of ×1 / ×1.5 / ×2.2 is applied, the same knob daily
    contracts use.
  - Each step is worth at least 1.4× the goods of the step before. Earlier steps are kept small enough that the later ones can
    still grow within a 15-minute timer.
  - Every step pays exactly a v2.25 client order (`ordPay`: goods value × 1.5–2.5, × 1.25 premium, × managers × research),
    times a small loyalty step of ×1 / ×1.1 / ×1.2.
  - Each step pays at least 1.25× the one before, and never more than the v2.25 band allows.
  - **Chain bonus:** 30 % of all step rewards, paid with the last delivery. Premium projects late in a run (from 10M × forest
    value earned) also give +1 🌱 Seed, like premium client orders.
- **Board card:** client and project name, progress pips with 🎁, and one row per step: ✔ delivered, ▶ in progress, or locked
  with "≈" (the amount is an estimate until the step unlocks). There is a chain bonus row, a progress bar with "Step 2/3 · got /
  need · ⏱", a live hint and a Start / Decline or 📦 Deliver from storage button. A running step shows only on the project
  card, so it is not listed twice.
  - Phones: every row and button is ≥ 44 px, and nothing scrolls sideways. In the full-height sheet the whole card fits on
    an iPhone 13.
- **HUD order card:** a running step shows a green 🔗2/3 tag. The Orders dot also lights up for a waiting project. Opening
  Orders with a project in hand opens the Clients tab.
- **Order book:** a "🔗 Projects done" line. Delivered steps are marked 🔗 1/3, 2/3, 3/3 in the history.
- **Trophies:** *Project Partner* (complete a project) and *Master Contractor* (10 projects), both in the Factory systems
  section.

### After Replant
- Replant clears the project in hand and keeps the counters. The next run sizes every step on that run's output and forest
  value. The value floor and the minimum reward follow forest value. With no income yet, ×1000 forest value gives ×36 the
  units and 🪙50K instead of 🪙420.
- Multi-Replant sims (5 runs, 4 Replants, late-game and greedy players): no step is ever under 20 units or worth less than
  1 s of income in any run (the direct checks on 350 projects, before and after Replant, find at least 5 s). Step rewards stay at 1.44–2.62× the goods (× loyalty) up to forest value ×14,000. About 2
  projects start in each 30-minute run.

### Saves
- v2.33 and older saves load with no project and zero counters. A damaged project is dropped. A project step whose project
  is missing becomes a plain client order. A saved running project resumes, and offline time fills its step like any order.

### Performance
- The median frame cost is flat with the project card open and updating (5.60 → 5.90 ms headless, inside the ×1.2 + 1 ms
  budget).

### Tests
- New `test/v234.py` (desktop, iPhone 13 and Pixel 7 touch): definitions, offer → start → 3 deliveries → bonus, busy slots,
  failure / decline / expiry, 250-project reward math, Replant scaling, two multi-Replant sims, board UI and HUD, saves
  (round trip, v2.33, v2.24, damaged), offline, flat frame cost, no console errors or 404s.

### Next
- **Item 12: Replant Blueprints.** Before a Replant, save the build order of up to 3 lines. The next run builds them
  automatically as coins allow.
- Ideas for later chain work: 4-step premium projects, and a story line across projects for the same client.

## [2.33] — 2026-10-26

**Veneer & Decor line (item 10).** Late in a run the Veneer Peeler made far more veneer than the furniture, plywood and glulam
lines could use, so most of it was sold raw at a low price. Two new buildings now turn that spare veneer into a finishing line:
veneered panels, and decor furniture from those panels.

### Added
- **Veneer Panel Press (Phase 2):** 8 veneer + 2 planks → 3 Veneered Panels (🟫, list price 30). It shows from 15M earned and
  costs 60M × the run's forest value (×1.21 per level).
  - It stands at the bottom of the Phase 2 column, past the south gate. The yard and its conveyor run on to reach it.
  - From **Lv 50** bigger presses add +5 % capacity per level (×2 at Lv 70), so a late press keeps up with a late peeler.
- **Decor Studio (Phase 3, Premium Row):** 6 panels + 2 plywood → 1 Decor Furniture (🪞, list price 1,200, premium). It costs
  2.5B × forest value (×1.23 per level) and is the last workshop in the Premium Row, with its own gate and a forklift from the press.
- **Spare stock only:** both buildings use their veneer, planks and plywood only *after* every other line has taken what it
  needs. They never slow an older line down. An idle press reserves no planks, so the Sawmill never backs up because of it.
  The panels are the press's own product, so the studio gets them first.
- **Art:** the press is a cream plank hall with a dark tile gable roof, a "PANELS" sign, an animated hot press and stacks of
  panels. The studio is a showroom-style workshop with sideboards, plants and mirrors inside and a roof terrace with a
  sideboard and a potted tree. Crates on the dock use the new decor colour. There are new lamps and planters along the row.
- **Demand:** the Boutique Hotel Group is a new premium client (decor, panels, cabinets, luxury furniture). The Alpine Chalet
  now also likes decor. Trade: Hamburg pays ×1.32 for panels, Dubai ×1.52 and New York ×1.38 for decor.
- **Managers:** Leyla (Panel Press, thrift, from Düzce) and Matteo (Decor Studio, speed, from Milano).
- **Workstations:** Panel Press: Veneer Splicer, Hot Press, Wide-belt Sander. Decor Studio: Veneer Matching, Cabinet Bench,
  French Polish. Both are in craft research. The press has a fire risk like the other wood shops.
- **Bottleneck Advisor, Supply Flow, status:** a line waiting on spare stock shows a calm brown "♻ Running on spare veneer · N %"
  instead of a red bottleneck. It forms its own group, ranks after every real bottleneck, and the hint explains that it only
  takes what the other lines leave over. Supply Flow has arcs Peeler + Sawmill → Press → Studio ← Plywood Mill, and spare
  arcs are never red.
- **Trophies:** *Face Veneer* (build the Panel Press), *Interior Design* (build the Decor Studio), *Grand Interiors* (Decor Studio Lv 50).
- **Logistics:** forklifts bring veneer and planks to the press and carry panels to the studio. The Premium Row now runs one
  forklift per workshop (7). Drones serve the press and studio by tier like every other building. There is no belt, because
  no Phase 1 building faces the press across the lane.

### Changed
- **Pine tar glue:** the Charcoal Kiln's pine tar now gives 0.7 glue per charcoal instead of 0.65, so the Plywood Mill is no
  longer glue-short late (fed 0.94 → 1.0).
- The fit view frames the larger south yard and the new row III end. The camera can pan a little further south.

### Balance (steady-state sim, list prices, v2.32 → v2.33 on the same factory)
- **Early and mid game unchanged:** a 2 h scripted early run earns exactly the same (3,666,495) with the same levels, and mid
  stages earn ×1.00.
- **Veneer sold raw / sales:** late A 18 % → 0 % (×1.03), late B 51 % → 0 % (×1.06), late C 83 % → 0 % (×1.12), end game
  87 % → 0 % (×1.16). After Replant: 1st run ×1.00, 2nd run 51 % → 0 % (×1.06).
- No older building is less fed at any stage, and nothing backs up.
- **Plywood** still piles up late (sold raw 88 % → 86 % late B, 87 % → 83 % end). That comes from the Plywood Mill's own yield
  curve. The Decor Studio uses part of it; a later item can tune the mill.
- Mid-game veneer is still tight for furniture and plywood (a veneer-hungry factory runs them at about half speed). The
  existing "best value first" sharing setting is the tool for that, and the press never takes from them.

### Performance
- The median frame cost is flat with both buildings, their forklifts and stock on screen (6.20 → 6.10 ms headless).

### Saves
- v2.32 saves load with both buildings at Lv 0. Damaged levels are clamped by `sanitizeState()`. Replant resets both
  buildings to the new run's prices; trophies stay.

### Tests
- New `test/v233.py` (desktop, iPhone 13 and Pixel 7 touch). Older tests know about the new buildings (v224 glue 0.7, spare
  lines are not shortages; v228 column ends and Premium Row count; v2211 forklift sources).

## [2.32] — 2026-10-26

**Logistics tiers, part 3 (item 8): cargo drones.** A Drone Port on the Shipping dock's roof is the top logistics tier. Cargo
drones fly the workshops' goods to the dock, so the workshops never wait for an outbound pallet. This completes the ladder:
forklifts (tier 1) → conveyor belts (tier 2) → drones (tier 3).

### Added
- **Drone Port (logistics tier 3):**
  - Unlocks at **Forklift Depot Lv 6**, once at least one conveyor belt is built and the Premium Area is open.
  - Lv 0–10. Every level gives the **Phase III workshops +8 %** output from the same inputs (×1.8 at Lv 10).
  - **Range:** from **Lv 5** the long-range drones also reach the **Phase II** buildings, with +4 % output per level from there
    (×1.04 at Lv 5, ×1.24 at Lv 10).
  - Drones add supply and never demand, so no line can starve because of them.
  - Cost: 400M × 3^level × the run's forest value: 400M, 1.2B, 3.6B … 7.9T for Lv 10. The port is rebuilt each run at that
    run's prices, like the depot and the belts.
- **In the scene:**
  - A steel landing deck on four legs over the Shipping building's roof, with a hazard-striped rim, a landing ring and corner
    beacons that blink in turn.
  - The fleet is 1 + level drones, at most 8 (2 at Lv 1). Each drone takes off from its own spot on the deck, climbs, cruises at
    one calm speed (1.25 tiles/s, the same at every level), descends over a workshop's roof and hovers while a crate of that
    workshop's product is hooked on. It then flies the crate back and lands. More capacity means more drones, never faster ones.
  - The drones are isometric quadcopters: a white shell with a blue canopy, four arms with motors and blurred rotors, skids,
    nav lights and a crate on a short sling, tinted with the good's Supply Flow colour.
  - In flight they bob gently. Their soft shadow lands on whatever is below (the ground, a roof or the deck) and fades with height.
  - A small fleet visits the busiest workshops first; a big one rotates through every building in range.
- **Logistics ladder:** the Shipping sheet's Tier 3 card is now live. It shows the level, the next level's gain (for example
  "Phase III output ×1.32 → ×1.40 · Phase II ×1.00 → ×1.04 (≈ +21.6K/s)"), the fleet and its range, and a build / upgrade
  button. Before the unlock it shows a locked card with the rule. Phones get the short name "Drones".
- **Supply Flow:** the logistics line lists the drones' level and multipliers ("🚁 drones Lv 4 (III ×1.32)"), and arcs from
  drone-served buildings carry a 🚁 on their rate label.
- **Bottleneck Advisor:** if a Phase III workshop is waiting on a Phase II good, the next Drone Port level reaches that maker
  and costs no more than upgrading the maker itself, the fix becomes
  "🚁 Upgrade the Drone Port (Lv 5): Pellet Press ×1.04", and the button opens the Drone Port row. Otherwise it is still
  "upgrade the maker".
- **Trophies:** *Air Freight* (build the Drone Port), *Long Range* (Lv 5), *Sky Highway* (Lv 10).

### Fixed
- **Conveyor belts (v2.31 follow-up):** a forklift or worker just south of a belt arm was drawn behind the whole bridge. The
  bridge sorted as one object at the lane centre. Each belt is now cut into vertical strips, and every strip is a cached sprite
  with its own depth, so traffic in front of an arm is drawn in front and traffic behind it behind. The bridge also stands
  higher (deck at 34 px instead of 22, longer ramps), so vans and forklifts clearly pass underneath.

### Balance (steady-state sim, 120 s, mid/late factory with four Premium workshops)
- No building is less fed with the Drone Port at Lv 5 or Lv 10 than without it, and no line that was fed starts to starve.
- Sales at list prices: ×1.17 at Lv 5, ×1.46 at Lv 10.
- Payback of Lv 1 (time for the extra income to repay the cost) is about 24 min right at the unlock (Depot Lv 6, buildings around Lv 20) and
  about 4 min in a Lv 30 factory. Each level costs ×3 more, so Lv 10 is a late-run goal.

### Performance
- The deck is one cached sprite, and every drone pose (64 headings × 3 rotor frames × cargo) is a cached sprite. Per frame a
  drone costs one shadow ellipse and one blit. With 8 drones and the deck on screen the frame cost is unchanged (median about 6.5–6.9 ms
  headless, either way). In 60 frames, 357 drone draws needed only 3 sprite renders.

### Saves
- New `S.logi.drone` (Drone Port level). v2.31 saves load at Lv 0. `sanitizeState()` clamps damaged values (null, text,
  arrays, out of range, fractions).

### Tests
- New `test/v232.py` (desktop, iPhone 13 and Pixel 7 touch). It checks:
  - the unlock rule;
  - the exact multipliers per level, and ×1.8 Atelier output from the same pellets and paper at Lv 10;
  - the steady-state "nobody less fed" sim at Lv 5 and Lv 10, and the income gain range;
  - costs and forest-value scaling, the cap, the trophies and the Replant reset;
  - fleet size and routes, and calm cruise and climb speeds;
  - hovering above the roof, each crate carrying the right product, landing on free pad spots, and shadow surfaces;
  - cached pad and drone sprites, and a flat frame cost;
  - the Advisor fix and its Top bottlenecks button, the sheet (click and tap) and Supply Flow;
  - round-trip, v2.31 and damaged saves, and no console errors.
- `test/v231.py`: the belt-frame cache check now expects one cached sprite per depth strip.

## [2.31] — 2026-10-26

**Logistics tiers, part 2 (item 8): conveyor belts.** Raised belts carry goods straight across the lane between neighbouring
buildings of the chain, so those links no longer need forklifts. Cargo drones (tier 3) come next.

### Added
- **Conveyor belts (logistics tier 2)** on four links, one per row of the column layout:
  - Sawmill → Carpentry Workshop (planks), Wood Chipper → Pellet Press (chips), Veneer Peeler → Furniture Factory (veneer),
    Beam Saw → Glulam Plant (beams).
  - They unlock at **Forklift Depot Lv 3**. A link needs both of its buildings.
  - Each link has its own level, Lv 0–10. Every level gives:
    - the source **+10 %** of the good the belt carries, from the same logs (×2.0 at Lv 10);
    - the destination **+5 %** output from the same inputs (×1.5 at Lv 10).
  - Belts add supply and never demand, so no line can starve because of them. In a 120 s steady-state test with all
    four belts at Lv 10, no building is less fed than without belts, and the factory earns about 2.5× more.
  - Cost: (2M + 20 × the destination's base price) × 4^level × the run's forest value. Lv 1 costs 2.16M (Sawmill → Carpentry),
    2.5M (Chipper → Pellet Press), 14M (Peeler → Furniture) and 502M (Beam Saw → Glulam). Lv 10 of the first one costs about 566B.
    After a Replant everything scales with the new forest value. Belts are rebuilt each run, like the depot.
- **In the scene:** an L-shaped raised belt leaves the middle of the Phase I building's lane wall, rises to
  bridge height, turns above the middle of the lane and runs into the Phase II building's wall.
  - Both runs follow the iso grid. The steel supports stand just outside the lane, with a light truss over it, so traffic
    drives underneath.
  - Goods ride on the belt at a calm 0.8 tiles/s: 3 at Lv 1, up to 8 at Lv 10, fewer while the line is idle.
  - The building's "Lv n" tag steps aside so it never sits on the belt.
  - A belted link has no cross-lane forklifts any more. The other links keep theirs, with the same calm motion.
- **Logistics ladder:** the Shipping sheet shows the four belt rows: level, the next level's gain (for example
  "Planks ×1.60 → ×1.70 · output ×1.30 → ×1.35 (≈ +2.06K/s)") and a build / upgrade button. Before Depot Lv 3 it shows a locked card. Phones get short names.
- **Supply Flow:** the logistics line lists the belts and their levels, and belted arcs carry a 🛤️ on their rate label.
- **Bottleneck Advisor:** if a building is waiting on a good that a belt carries, and you can afford that belt's next level,
  the fix becomes "🛤️ Build / Upgrade the Sawmill → Carpentry Workshop belt", and the button opens the belt row.
  Otherwise it is still "upgrade the source".
- **Trophies:** *Conveyor Age* (build your first belt) and *Belt Baron* (all four belts at Lv 5).

### Performance
- Each belt frame (supports, truss, bed, wall ports) is drawn once into a cached sprite and then only copied to the screen.
  Per frame a belt costs one stroked path for the moving slats and at most 8 cached cargo icons.

### Saves
- New `S.logi.belt = {sawmill, chipper, peeler, beamsaw}`. v2.30 saves load with every belt at Lv 0.
- `sanitizeState()` clamps damaged values: null, text, arrays, out of range, or fractions.

### Tests
- New `test/v231.py`, desktop and iPhone 13 touch. It checks:
  - the links and unlock rules;
  - exact ×2 source output and ×1.5 destination output at Lv 10, from the same inputs;
  - the steady-state "nobody less fed" sim, costs, the cap, trophies and the Replant reset;
  - grid-aligned geometry: the corner sits above the lane centre, the posts stand outside the lane, and the belt runs wall to
    wall without passing through a building;
  - goods move and sit on the belt line, at a calm speed, with at most 8 per belt;
  - belted links drop their forklifts;
  - belt frames are cached and never redrawn in steady state;
  - the Advisor fix, the sheet (click and tap) and Supply Flow;
  - round-trip, v2.30 and damaged saves;
  - calm forklifts and no console errors.
- New `test/shot_v231.py` (screenshots).

## [2.30] — 2026-10-25

**Logistics tiers, part 1 (item 8): calm forklifts and the Forklift Depot.** Semih's feedback from Oct 20: the forklifts moved far
too fast, looked silly and tired the eyes. Conveyor belts (tier 2) and cargo drones (tier 3) follow in the next releases.

### Why the forklifts were so fast
- Their screen speed came from `shForkSpeed()`: 3.4 tiles/s at the start (twice the v2.12 speed), and every *Forklift Speed*
  and *Gantry Crane* level made it faster, up to about 11 tiles/s.
- They also turned instantly at every corner (or snapped to 8 headings), and never stopped at either end.

### Changed
- **Calm forklifts, all three fleets** (Phase I → II across the lane, Phase II → III through the gates, and down to the Shipping
  dock), in the new `js/logistics.js`:
  - one readable cruising speed of about 1 tile/s, the same at every upgrade level;
  - smooth acceleration and braking, slower through corners, which are now rounded;
  - a short stop at each end to load and unload: the pallet appears or disappears halfway through the stop;
  - a limit on how fast they can turn, and a gentle bounce only while they move.
- **More capacity shows as more forklifts and bigger loads, never as faster driving.**
  - *Forklift Speed* in the Shipping Yard is now **Forklift Loads** (id kept, same loading bonus). From Lv 3 the dock forklifts
    carry double-stacked pallets.
- The Shipping Yard's menu line reads "Docks, logistics & contracts".

### Added
- **Forklift Depot (logistics tier 1)**, in a new 🚜 Logistics section of the Shipping Yard sheet:
  - Lv 0–10. It unlocks with your first Phase II building.
  - Every level gives Phase II and Phase III buildings **+5 % output from the same inputs** (fuller pallets, less handling loss),
    up to ×1.5. It adds supply without adding demand, so no line can starve because of it.
  - Cost: 20K × 5^level × the run's forest value, so prices fit the run after a Replant. The depot is rebuilt each run.
  - Lv 4 adds a forklift to every Phase I → II link (at most 3 per link). From Lv 7 they carry double loads.
  - The card shows the next level's gain in coins per second.
- **Logistics ladder:** the sheet lists the Forklift Depot (tier 1), then conveyor belts (tier 2) and cargo drones (tier 3),
  which are marked as coming.
- **Supply Flow** shows a line with the forklift tier and the Phase II–III boost. Its **Logistics** button opens the
  section.
- **Trophies:** *Pallet Pro* (Forklift Depot Lv 5) and *Depot Master* (Lv 10).

### Saves
- New `S.logi = {fk}`. Older saves start at Lv 0. A damaged value (null, text, out of range) is clamped by `sanitizeState()`.

### Tests
- New `test/v230.py`. It drives the real scene for every fleet, before and after maxing every speed and capacity upgrade, and checks:
  - top speed ≤ 1.1 tiles/s at every upgrade level;
  - acceleration and braking ≤ 1.44 tiles/s²;
  - turn rate ≤ 2.6 rad/s;
  - they roll into each stop below 0.2 tiles/s, and they really stop;
  - loaded on the way out, empty on the way back.
- It also checks the depot:
  - exactly ×1.5 output from the same input at Lv 10, with Phase I untouched;
  - locked before Phase II, forest-value costs and the cap;
  - the trophies, the Replant reset, and old or damaged saves;
  - more forklifts per link (at most 3) and the double loads.
- UI checks:
  - the sheet text, and the click and tap to buy on desktop and iPhone 13, with nothing running off the screen;
  - the Supply Flow line and its jump button;
  - no console errors.
- `v2151`: the phone hint check now retries if the hint row was just re-rendered (a timing flake, also seen in v2.29.1).
- The full suite (41 files) passes, including the `v28` long-session perf test.

## [2.29.1] — 2026-10-24

**Chip balance patch.** Semih: "Wood chipperda dar boğaz var yetmiyor" (the Wood Chipper is a bottleneck and can't keep
up).

### Root cause
- One Wood Chipper level makes 6 chips/s. One Pellet Press level wants 20 and one Paper Mill level wants 40, so feeding
  one level of each takes about 10 Chipper levels at the same milestones.
- The Sawmill, Peeler and Plywood Mill got a yield curve in v2.15.1 / v2.24 to keep up with their consumers. The Chipper
  never did.
- The research doesn't help: Pressure Refiner speeds the Chipper and the Pellet Press by the same +30 %, so the gap stays.
- Sawdust Recovery and Beam Saw offcuts add chips, but not enough.
- Result with every building given the same coins: chips at only 15–47 % of demand. In the greedy multi-Replant sim, the
  Pellet Press and Paper Mill waited on chips 91–100 % of the second half of every run, even with the Chipper at Lv 100
  and its consumers at Lv 70–85.
- The Power Plant burns pellets and charcoal, not chips.

### Changed
- **Chip yield (Wood Chipper):** from Lv 25, each level gets +7 % chips from the same logs. From Lv 100, every milestone
  adds ×1.6, like the Sawmill curve one milestone later.
  - Lv 25: ×1.00 · Lv 40: ×2.05 · Lv 50: ×2.75 · Lv 75: ×4.50 · Lv 99: ×6.18 · Lv 100: ×10.0 · Lv 150: ×15.6.
  - Recipes, price, speed and the logs it uses are unchanged. **Lv ≤ 25 is exactly as before**, so the first minutes of a
    run are untouched.
  - The building card shows "🍂 Chip yield ×…".
- **Plywood Mill early start:** +5 % per level from Lv 10, or the old curve wherever that is higher. Without this, the
  extra paper only moved the wait to plywood (Parquet and the Toy Workshop need both): the `v224` check went from 0 to
  22–52 % plywood-short.

### Results (sims, before → after)
- Cost-balanced (same coins per building, 1e6…1e14), chips supply/demand: 0.42 / 0.47 / 0.29 / 0.15 / 0.29 / 0.19 →
  0.83 / 1.34 / 1.03 / 0.67 / 2.57 / 1.56.
- Greedy play over 3 Replants (seeded): share of the second half where the Pellet Press or Paper Mill waits on chips,
  0.91–1.00 → 0.00–0.01. The Bottleneck Advisor no longer lists chips at the end of any run.
- Plywood stays fed: `v224` greedy plywood-short share is 0 in all 5 runs, and the cost-balanced checks pass.
- Pacing, early bot over 6 seeds:
  - the first 10 minutes are identical;
  - the median earned at 30 min is 4.65e10 → 4.85e10 (+4 %, within seed noise).
- Pacing, late greedy sim (seeded):
  - total earned in run 4: 6.3–7.1e14 → 1.1e15;
  - Seeds per Replant +15–20 %, because the paper and pellet lines finally run.
- The next pinch the advisor shows is the Gift Box Atelier waiting on **pellets**. The Pellet Press isn't short of
  chips; it is just a level choice. Chairs for the Cabinet Studio / Showroom are still the known v2.28.1 item (a).

### Tests
- New `test/v2291.py`:
  - recipes unchanged;
  - Lv ≤ 25 yield = 1;
  - the curve values, and real chips per log at Lv 60;
  - cost-balanced chips ≥ 60 % everywhere (median ≥ 100 %), and fully fed at 1e7 / 1e12 / 1e14;
  - seeded greedy chips-bound share ≤ 10 %;
  - the advisor is clear of chips;
  - the chip yield on the card, desktop and iPhone 13.
- `v224`: the Peeler still matches the Sawmill curve; the Plywood Mill is "at least the Sawmill curve, plus the early start".
- `v224`: the greedy plywood sim now also turns off random fires, like mishaps already were. With more paper flowing, one
  seeded run had a kiln fire that cut glue to 0 for its 60 s burn, which counted as "plywood short" (16 %). That is a setback,
  not a supply balance; fires keep their own tests.
- Full suite (40 files) is green. `v2151` and `v2201` failed only under 4-way parallel load and pass when rerun alone.

## [2.29] — 2026-10-24

**Bottleneck Advisor (item 9).** The game now tells you what is holding production back and takes you to the fix. This
release also clears two small blockers for item 8 (logistics tiers), which comes next.

### Added
- **"Waiting on X" in the scene.** A building that is short of an input shows what it is waiting for, in place of the old
  "!" bubble.
  - Desktop shows a short pill, e.g. "⏳ 🟫 Planks", with the % fed when it is badly starved. Premium workshops get the
    pill beside their level tag; the crowded R&D campus gets an icon badge.
  - Phones, and desktop when zoomed out, show a calm round badge with the input's icon. Only real starvation (below
    60 %) is red and bobs. The selected building still gets the full pill.
- **Building card.** The status chip reads "⏳ Waiting on Chairs". The shortage hint's button now points at the **root**
  fix: the advisor follows the chain. If the Wood Chipper that makes the chips is itself waiting on logs, the button says
  "👷 Hire collectors", with a line explaining why.
  - Fix kinds: upgrade the producer, workstation (when the producer is capped at a gate), build it, research it, turn it
    on, fix it (fire / breakdown) or hire collectors.
- **Supply Flow: Top bottlenecks.** Under the 🔀 legend, waiting buildings are grouped by their root fix and ranked by the
  income they lose (−🪙/s): 3 rows on desktop, 2 compact rows on phones, "+N more". When everything is fed it says so.
  - Rows stay the same DOM nodes while the numbers update, so a tap never lands on a replaced button.
- **Tap to jump.** Tapping a bottleneck row or the card's fix button opens the right sheet (building, Workstations tab,
  Crew or R&D). The camera flies to the building and a gold ring pulses on it for about 3 s.
- The ⚠ attention list uses the same root fix ("Short on Planks (…) · hire collectors").

### Changed
- **"Logistics" is free for item 8.** These were renamed; their ids are kept, so saves keep them and their effects:
  - the upgrade *Global Logistics* → **Global Expansion** (all buildings ×2);
  - the research *Trade Logistics* → **Trade Routes**;
  - the research branch *Logistics* → **Trade**.
- **Phone fit view frames the Shipping dock.** The portrait frame is shifted right and a little deeper. On iPhone 13 and
  Pixel 7, all 10 lots and the dock with its label are on screen, clear of the side buttons. Zoom is about 16 % (iPhone)
  and 11 % (Pixel) further out.

### Tests
- New `test/v229.py` (desktop + iPhone 13 / Pixel 7 touch):
  - advisor logic: root grouping, chain following, every fix kind;
  - card chip and jump button;
  - desktop pills vs quiet phone badges;
  - Supply Flow rows: content, stable nodes, tap-to-jump, the "no bottlenecks" state;
  - phone row size and fit;
  - renames, plus an old save keeping ×2 / +20 %;
  - phone fit view: dock, label and lots.
- `functional.py` accepts "Waiting on". `v29.py`: an attention entry whose root fix is "hire collectors" opens the Crew
  sheet.
- The full suite (39 files) passes, with no FAIL lines.

## [2.28.1] — 2026-10-24

**Maintenance day.** Covers assets, rules and text, balance, save robustness and tests. Item 8 (logistics tiers) is postponed.
The full audit and prioritized proposals are in `docs/maintenance-v2.28.1.md`.

### Fixed
- **Mobile Market table** no longer runs off a phone in late game, so the Sell buttons stay visible. Long names such as
  "Timber-frame Houses" now wrap.
- **Toasts** no longer cover the title and ✕ of a full-height sheet on phones. They stack above the bottom bar while a full sheet
  is open.
- **Seed Shop auto-open** after a Replant (700 ms later) no longer replaces a sheet you opened in the meantime, such as
  Settings.
- **Mishap callouts** ("⚙️ Machine breakdown") no longer hang over lots that a Replant just emptied. At most 4 show at once.
- **Damaged saves:**
  - `merge()` keeps the default when a saved value has the wrong type (null in place of an object, text or Infinity in place of
    a number).
  - The new `sanitizeState()` clamps building levels, collectors, stocks and coins to sane values.
  - A save with `"buildings":null` used to crash every tick; it now loads.
- **Replant card:** the second line repeated the first. It now shows progress to the first Seed ("… · 42% there").

### Changed
- **Balance**, for the open v2.24 note (premium workshops starved of paper and chairs):
  - The **Luxury Showroom** now takes furniture + 2 chairs instead of 4.
  - Late-game sim over 4 Replants: earnings +11 % (run 4: 6.67e14 → 7.38e14).
  - The early-game bot is unchanged.
  - Two other tweaks were tried and dropped, because the extra Toy Workshop and Boat Yard output starved plywood again (the v224
    plywood check went from about 0 % to 15–19 %):
    - Paper Mill at 30 chips per batch instead of 40;
    - Boat Yard at 1 chair instead of 2.
  - Paper and chairs stay structurally short in the greedy sim. See `docs/maintenance-v2.28.1.md` (a).
- **Text:**
  - The *Export Contracts* upgrade is now **Export Licence**, so it no longer shares a name with the Shipping Yard's export
    contracts. Its effect is unchanged.
  - *Masterworks* now lists exactly what it boosts.

### Tests
- New `test/v2281.py`:
  - recipes and the tier rule;
  - the new texts;
  - mishap callouts;
  - 5 damaged saves plus a normal old save;
  - on iPhone 13 and Pixel 7: the late-game Market table fit and toasts with a full sheet.
- `test/v224.py`: the greedy sim now runs with a seeded `Math.random`. It was the flaky check at the 10 % plywood threshold.
- The full suite (38 files) passes.

## [2.28] — 2026-10-23

**Factory layout, part 2: the south yard and a timber-frame line.** Finishes item 7 of Semih's Oct 20 list. The highway now
bends around a new south end of the yard. Three new production buildings sit at the bottom of their phase columns.

### Added: timber-frame line (`js/logic_a.js`, `js/tiers.js`, `js/scene7.js`)
| Building | Phase | Recipe | Base cost | Where |
|---|---|---|---|---|
| **Beam Saw** 🪜 | I | 6 logs → 2 Timber Beams + 2 Wood Chips | 2 M | bottom of the Phase 1 column (south yard) |
| **Glulam Plant** 🌉 | II | 4 Timber Beams → 1 Glulam Beam | 25 M | bottom of the Phase 2 column, straight across from the Beam Saw |
| **Timber-frame Houses** 🏡 (premium) | III | 4 Glulam + 2 Plywood → 1 Timber-frame House | 600 M | last workshop of the Phase 3 row |

- New goods: Timber Beams ($14), Glulam Beams ($220), Timber-frame Houses ($3,200, premium).
- The line avoids paper and chairs, the inputs that held the premium workshops back after v2.24. The Beam Saw's offcuts are
  chipped, so it also adds chips to the pellet and paper lines.
- Fully integrated:
  - tiers (I → II → III, the tier rule holds);
  - research branches (milling: Beam Saw, Glulam; craft: Houses);
  - 3 workstations each and 3 new managers (Baran, Ingrid, Hana);
  - fire risk;
  - supply-flow tints and arcs;
  - the premium gate lift for glulam and tier forklifts for beams;
  - client orders (new client *Alpine Chalet Developers*; City Builders also like beams and glulam);
  - trade likes (Rotterdam: beams, Hamburg: glulam, New York: houses);
  - export contracts.
- Art: the Beam Saw is a timber shed with twin band-saw wheels and stacked beams. The Glulam Plant has a sawtooth hall, a clamp
  press and curved glulam members. The *TIMBER HOMES* workshop has a timber-frame house skeleton on its roof and house frames
  behind the glass.
- 3 new trophies: *Timber Line* (bronze: build a Beam Saw and a Glulam Plant), *Raise the Roof* (silver: build Timber-frame
  Houses) and *Chalet Village* (gold: Timber-frame Houses Lv 50). *Premium Row* now counts all 6 workshops.

### Changed: south yard and highway (`js/scene1.js`, `js/scene2.js`, `js/scene10.js`; design: `docs/layout-v2.28.md`)
- **The highway bends.** It runs along j down to the river bridge, then straight down the screen past the new south yard, then
  along j again further east. The rail line, its bridge, the trains, puddles and lane lines follow the bend.
- **The yard and lane run on to u ≈ 66.** A **south gate road** joins the lane end to the highway.
- **The Phase 3 row is one slot longer.** Its dock and access road moved down, and the road now reaches the bent highway.
- **Vehicles follow the bend:** dock trucks, premium trucks, the client van and market vans. Vans for the lane now use the
  south gate road.
- **Camera:** bounds y1 1320 → 1480. The fit view frames the south yard once a Beam Saw or Glulam Plant stands. The Phase 1 and
  Phase 2 chips frame the longer columns.

### Balance (`/workspace/scratch/p28/bal.py`: greedy late player, all research and premium, 4 Replants, seed 1)
| Run | v2.27 earned | v2.28 earned | change |
|---|---|---|---|
| 1 | 3.11e12 | 3.84e12 | +23 % |
| 2 | 1.06e14 | 1.32e14 | +25 % |
| 3 | 2.22e14 | 2.49e14 | +12 % |
| 4 | 5.57e14 | 6.67e14 | +20 % |

- The new buildings level like their neighbours (Beam Saw Lv 50–63, Glulam Lv 36–45, Houses Lv 18–25).
- The new line is rarely input-bound (Glulam ≤ 6–23 %, Houses 11–30 %), unlike the paper and chairs premium workshops.
- Pellet and paper stay chips-bound in this greedy sim, which upgrades every building evenly; the Beam Saw's chips shrink the gap.

### Compatibility
- Old saves load. The new buildings and goods start at 0 (fresh-state merge). Building positions are still not saved.

### Tests
- New `test/v228.py`: recipes, tiers, research, workstations and managers; layout (bottom of each column, no overlaps, nothing on
  the bent highway, continuous road, camera bounds, no trees); the running line; 63 vehicle paths clear of buildings; south gate
  vans; trucks on the bend; flow; orders; trade; trophies; fit view; taps; drawing at every milestone; a v2.27 save;
  iPhone 13 and Pixel 7 touch.
- `test/v227.py` accepts the longer columns and newer versions; `test/v12.py`, `v20.py` and `v26.py` drop stale v2.27-layout
  assumptions. The full suite passes (desktop + touch, `test/v28.py` perf, old saves). Screenshots: `test/shot_v228.py` → `screenshot-v228-*`.

## [2.27] — 2026-10-22

**Factory layout, part 1 + trophies for the newer systems.** Item 7 of Semih's Oct 20 list. Item 7 is split over releases:
this one ships the column layout, the helper strip on the right and the trophy batch. The new production buildings come in
v2.28, because the yard first has to grow south past the highway (see *Next steps*).

### Changed: factory layout (`js/scene1.js`, design: `docs/layout-v2.27.md`)
- **Every tier is a straight column that runs down the screen in production-chain and unlock order.** Newer buildings sit
  further down their column.
  - **Phase 1** (right of the lane): Sawmill → Wood Chipper → Charcoal Kiln → **Veneer Peeler**. The Peeler moved from its
    odd spot above the Sawmill to the bottom slot, straight across the lane from the Furniture Factory that uses its veneer.
  - **Phase 2** (left of the lane): Carpentry → Pellet Press → Paper Mill → Furniture Factory, unchanged. Each one sits
    straight across from its feeder (Sawmill ↔ Carpentry, Chipper ↔ Pellet Press, Peeler ↔ Furniture).
  - **Phase 3** (its own row on the far left), unchanged: Gift Box Atelier → Parquet → Stationery → Cabinets → Showroom.
- **Helper buildings sit in one strip on the right**, between the Phase 1 column and the highway. From top to bottom: Fire
  Station, R&D campus (Power plant beside it), Contract Office, Builders' Yard and Shipping dock.
  - The **Shipping dock** left the bottom of the Phase 1 column and now sits by the highway. Its forklifts use the aisle between
    the Kiln and the Peeler.
  - The **Builders' Yard** moved here from the bottom-left of the lane. The **Contract Office** (daily contracts) moved here from
    the end of the lane.
  - The strip is paved, with no trees.
- **Vehicles follow the new layout:**
  - Dock trucks, the dock forklift drop, the dock hand, dock-worker and forklift staff spots, and the dock night glow now follow
    the dock (`dk()`).
  - The courier van route is set relative to the office.
  - Town Market vans now come in from the highway at the south end of the lane and leave the same way: in on the outer side of
    the lane, out on the inner side. They used to cut across the new helper strip and the Phase 2/3 columns.
  - A test checks that every forklift, tier lift, van, courier and dock-truck path (28 of them, plus every possible dock run)
    stays clear of every building.
- **Camera and chips:**
  - The quick-jump chips list the production columns first (Forest, Log Yard, Factory, **Phase 1**, **Phase 2**, Phase 3), then
    the helpers (R&D, Power, **📅 Contracts**, Builders, Dock, Harbour).
  - The desktop fit view no longer grows downward when the Builders' Yard opens, because the yard is no longer at the bottom.
  - The world bounds are unchanged; every chip target and moved building is inside them.
  - On phones, the fit view frames the two production columns. The helper strip is one chip away.
- **Supply Flow:** the arcs follow the moved Peeler and dock automatically.
- Removed four stale gold night glows from the pre-v2.21.1 Premium Area. They had no lamps under them and sat in the new
  helper strip.
- **Saves keep every level.** Positions are not saved; they come from the code. A test checks that no `ci`/`cj` is saved.

### Added: 21 trophies for the newer systems (`ACH`, `g:'sys'`)
They have their own **🆕 Factory systems** section in the Trophies sheet, with a counter. Each one gives +2 % production, like
every trophy.

| System | Trophies |
|---|---|
| Workstations | 🛠️ Shop Floor (upgrade one) · 🔧 Tuned Lines (50 levels) · ⚙️ Precision Works (one at Lv 10) |
| Tiers | 🏗️ Three Phases (Phase 1, 2 and 3 running) · 💎 Premium Row (all 5 Phase 3 workshops) |
| Replant 2.0 | 🌲 Evergreen (5 Replants) · 🛒 Seed Shopper (a Seed Shop perk) · 🎯 Goal Getter (every run goal in one run) |
| Research | 🧪 Research Campus (25 nodes) · ♾️ Never Done (a repeatable node) |
| Setbacks | 🍀 Still Standing (first setback) · ☂️ Weathered (10) · 🔩 Quick Fix (5 × Repair now) · 💂 Night Watch (guard stops a theft) · 🛡️ Fully Covered (Insurance Lv 3) |
| Orders | 📋 Full Board (3 client orders at once) · 🏅 Preferred Supplier (50 client orders) · 🚢 Export Desk (10 export contracts) |
| Staff | 🎓 Night School (a finished training) · 🧑‍🏫 Master Class (a hired worker at skill 10) · 👥 Full Payroll (12 staff) |

- Progress is read from counters that already exist (`S.ws`, `S.mish.stats`, `S.orders`, `S.ship.stats`, `S.research`,
  `S.shop`, `S.prestiges`). The one new counter is `S.staff.trained`, which counts finished trainings from now on; old saves
  start at 0.
- "Full Chain" now reads "Build all 8 Phase 1–2 buildings". It said 7 from before the Peeler.

### Balance
- The bot sim (`test/balance.py`, 30 min fresh game) earned 8B–45B with v2.26 and 23B–31B with v2.27 over several runs. That is
  within v2.26's run-to-run spread; a fresh game gets 2–4 of the new trophies in its first half hour. Fully completed, the new
  trophies add up to +42 % production.
- `test/sim_v225.py` (orders across Replants): no small or tiny orders, reward ÷ goods value ≤ ×4.8.
- Order rewards are untouched, as Semih decided.

### Compatibility
- Old saves load with all levels, workstations, staff and trophies. A missing `S.staff.trained` reads as 0.
- Version `2.27`; service worker cache `timber-tycoon-v2.27`.

### Tests
- New `test/v227.py`, 80 checks:
  - columns straight, in order, feeders across the lane;
  - no overlaps between any two buildings or helper yards;
  - helpers right of Phase 1 and left of the highway, no trees in the strip;
  - all vehicle paths clear of buildings, dock forklifts in the Kiln–Peeler aisle;
  - camera bounds and chip order;
  - Contracts chip flies to the office;
  - hit tests and taps on the office, Builders' Yard, dock and Peeler;
  - flow anchors;
  - 21 trophies (finite progress, coverage, unlocks from counters, training counter, sheet section, Replant);
  - a v2.26 save loads, and positions are not saved;
  - iPhone 13 and Pixel 7 taps (chips, ≥ 36 px targets, the Dock chip frames the dock, tapping the office and yard, the
    Trophies sheet fits);
  - no console errors and no 404s.
- Updated for the new positions:
  - `test/v212.py` taps the Builders' Yard at `BYZ`;
  - `test/v213.py` jumps to the dock before tapping it on phones;
  - `test/v29.py` expects the new chip order.
- The whole suite passes (`test/v*.py` + `functional.py`), including the `test/v28.py` perf test (frame cost flat
  13.6 → 11.9 ms over 2 game-hours, p95 28 ms, heap stable).
- Screenshots: `python3 test/shot_v227.py` → `screenshot-v227-{desktop,mobile}-{layout,helpers,peeler,night,jump,trophies}.png`.

### Next steps (rest of item 7, then item 8)
- **v2.28: grow the yard south and add production buildings at the bottom of the columns.** The highway now runs just below the
  Phase 1 column (Peeler), so the yard has to grow south first, by moving the highway and dock road east or adding a bridge.
  Then the new buildings can go at the bottom of the columns. Candidates, each to be balanced and simulated across Replants:
  - Phase 1: a **Veneer Dryer** / second peeling line (veneer capacity for Furniture + Plywood);
  - Phase 2: a **Plywood Press** on the factory floor (plywood capacity beside the R&D Plywood Mill) and a **Glulam Beam** line
    (planks + glue);
  - Phase 3: a **Timber-frame Houses** workshop (beams + plywood).
- Camera bounds, quick-jump chips, Supply Flow and forklift lanes need extending to the longer columns, plus phone framing for
  them.
- Optional: park the Builders' crew trucks at the yard instead of the lane end.
- Then item 8: logistics tiers (forklift → conveyor → drone, with calm, readable forklift speed).

## [2.26] — 2026-10-21

**Bad-luck events ("setbacks").** Item 6 of Semih's Oct 20 list: random setbacks that really affect you, but stay
occasional and fair, are capped small, and come with counter-play.

### Added: seven setbacks (`js/mishaps.js`)
| Setback | What happens | Cap |
|---|---|---|
| ⛈️ Storm damage | Wind rips a roof: one building runs at **half speed for 1–1.5 min**, and rain spoils part of its stored goods | ≤ 8 % of that good, ≤ 1 min of income |
| 🌊 Log Yard flood | Water sweeps logs out of the yard, and the roads turn muddy (collectors −20 % for 40 s) | ≤ 10 % of logs; always leaves 30 s of mill use |
| 🦝 Night theft | Thieves take logs and one stored good | ≤ 6 % of logs (leaves 30 s of mill use) + ≤ 5 % of one good, ≤ 45 s of income |
| ⚙️ Machine breakdown | One building **stops for 1–1.7 min** | one building at a time |
| ⚡ Lightning strike | Starts a fire through the normal fire system (tap the flames, Fire Station) | summer or rain only, never during a fire or its cooldown |
| 🧾 Tax audit | A fine | ≤ 2 % of coins, ≤ 90 s of income |
| 📉 Market crash | Sale prices −30 % for 60 s (shows in the event bar) | 60 s |

- **How often:** one roll every **8–15 min of play** (≈ 4–7 per hour). Never two within 8 min, and only one damaged
  building at a time.
- **Grace periods:** none in the first **15 min of a game** or the first **5 min after a Replant**. Setbacks start once
  3 buildings run.
- **Seasons and weather:**
  - storms ×2.5 in wind, rain or snow and ×1.5 in autumn/winter;
  - floods ×3 in rain, ×1.6 in spring (snow melt) and ×0.5 in snow;
  - thefts ×2.5 at night and ×0.4 by day;
  - breakdowns ×1.3 in winter;
  - lightning only in summer or rain.
  The Safety sheet shows the odds right now.
- **Offline:** no setbacks while you are away, and the next one is at least 2 min after you return. Open repairs keep
  counting down. The welcome-back summary says "🍀 No bad luck while you were away" and lists finished repairs.
- **Notification + scene:** a red toast, a short red screen flash, particles and a floating loss tag over the building /
  Log Yard / HUD coins. A broken building smokes and carries a "🔧 Broken · 72s" / "⛈️ Damaged · 50s" tag. Tapping the tag
  opens the building sheet.

### Added: counter-play
- **Repair now:** in the building sheet (below the Upgrade row, so the buttons don't move) and in the Safety sheet. It costs
  about 20 s of income × the share of time left (half for storm damage).
- **Insurance** (Safety sheet, kept through Replant):
  - Lv 1–3 (🪙150K / 1.5M / 15M) pays back 25 / 50 / 75 % of storm, flood, theft and tax losses, and softens crashes
    (−22.5 / −15 / −7.5 % instead of −30 %).
  - Lv 2+ adds a night guard that stops half of all thefts.
- **Fire Station:** each level cuts storm, flood and lightning odds by 10 % (up to 50 %).
- **Workstations + engineers:** each workstation level makes breakdowns 3 % rarer and shorter (down to ×0.4). An assigned
  engineer cuts them like it cuts fires.
- **Safety & Insurance sheet** (bottom bar "Safety"; on phones in More):
  - a summary and when the next setback is possible;
  - open repairs and insurance;
  - "What can happen", with the cap, counter-play and current odds of each setback;
  - "What happened": a log of the last 20 setbacks with totals (setbacks, stopped, quick repairs, coins lost).

### Sim (real game code, greedy player, 6 runs / 5 Replants, 30–45 min per run, two seeds, setbacks on vs off)
- **Frequency:** 1–3 setbacks per run (≈ 2–4.7 per hour of play). The first one comes ~16–27 min into a run, because the
  grace period comes first and the 8–15 min gap starts after it.
- **Losses:**
  - worst stock loss 7.4 % of one good;
  - building downtime 0–8 % of a run;
  - coins never negative;
  - Replant gains and run lengths unchanged (total earned ≈ 1.09B with vs 1.09B without).
- **No soft-lock:** the yard always keeps 30 s of mill logs. Only one building is down at a time. Coins never go negative.

### Compatibility
- Old saves without `mish` load with no insurance and an empty log. Broken fields are repaired. Replant keeps insurance
  and the log, and clears open repairs.
- Version `2.26`; service worker cache `timber-tycoon-v2.26`.

### Tests
- New `test/v226.py`, 70 checks:
  - grace periods and offline (3 h away rolls nothing, repairs finish, nothing right on return);
  - 4 h frequency;
  - 60 forced rolls of each setback against its cap;
  - breakdown, storm, repair, insurance, night guard, Fire Station and workstation effects;
  - lightning → fire, and rain odds;
  - Replant;
  - the greedy 5-Replant sim (frequency, loss size, no soft-lock);
  - old saves and the welcome-back text;
  - desktop clicks (Safety button, sheet, repairs, insurance, scene tag → building sheet, crash in the event bar);
  - iPhone 13 and Pixel 7 taps (More tile, no sideways scroll, ≥ 40 px buttons, repair);
  - no console errors.
- `test/v225.py`: a running order could complete during the save check (timing race); its amount is now pinned.
- `test/v224.py`: setbacks are switched off in its greedy sim, which measures the veneer/plywood balance (a random Peeler
  breakdown made a run 10–16 % short). The setbacks themselves are tested in `test/v226.py`.
- Screenshots: `python3 test/shot_v226.py` → `screenshot-v226-{desktop,mobile}-{scene,repair,safety,log}.png`.

## [2.25] — 2026-10-21

**Orders that make sense after a Replant + a client order board.** Item 5 of Semih's Oct 20 list: "after a Replant, orders
ask for silly tiny amounts like 5 units".

### Why orders asked for 5 units (root cause)
- **Daily contracts were drawn about 4 seconds into a new run** and kept for the whole day. Replant clears the day's
  contracts, and the game drew new ones as soon as the first Sawmill ran. At that moment almost nothing was being made, so
  the draw fell back to a fixed list of goods (planks, chips, chairs, charcoal, paper, furniture) **sized at 0.05 per second**
  whether you made them or not. That gave "5 Furniture", "5 Charcoal" and "5 Chips". The reward came from an income floor,
  so "5 furniture" could pay 🪙170K, or 🪙40 in a fresh run. In the sim this happened after **every** Replant.
- **Client orders were sized on the smoothed output of one good** (the smaller of what the line could make and a slow
  ~60 s average of what it did make) × 25–40 % of the timer, with a floor of 5. The average lags. Right after a Replant
  everything grows quickly, and a line that is new, just upgraded or briefly short of inputs reads near 0. Premium goods
  were picked 65 % of the time, and they come from the newest Lv 1 workshops. So clients asked for a handful of units, and
  an income floor (25 % of income over the timer) paid **up to 7,000× the goods' value**.
- **Export contracts** (Shipping Yard) used the same idea on *sales*. A good that is mostly used inside the factory sells
  almost nothing, so contracts asked for **1 unit** with rewards up to ×74,000 the goods.
- The minimums (5 units, 🪙50 / 🪙40) were fixed numbers and did not follow forest value.

### Changed: order sizing (client orders, daily contracts, export contracts)
- **Amounts follow what the line really makes.**
  - The deliverable rate is the line's potential output, counted at no less than 35 % even while the average lags
    (`ordRate`).
  - The amount is that rate × 25–40 % of the timer, and at least worth **5 s of this run's income**. It also never drops
    below **20 units**, and it stays deliverable: at most 60 % of the output over the timer plus 80 % of stock (`ordPlan`).
- **Income reference** (`ordInc`): the larger of income now, half of the run's best smoothed income, and
  2 🪙/s × forest value. So amounts scale with production and forest value.
- **Goods that can't carry a real order are skipped.** A brand-new Lv 1 workshop is offered once it can fill an order worth
  5 s of income. Goods you don't make are never offered: the fallback list is gone.
- **Rewards are proportional to the goods.**
  - Client orders pay the goods' value × **1.5–2.5**; daily contracts pay × **1.4–2.2** (before premium, difficulty,
    streak, Client Charmer and research bonuses). Inside that band they follow ~15 % of income over the timer.
  - Export contracts pay value × multiplier; the income floor may top that up to at most 2×.
  - The minimum reward is 🪙50 × forest value (was 🪙50).
  - Bonus Seeds on orders need 🪙10M × forest value earned this run (was a flat 🪙10M, which a late run passes in a second).
- **Daily contracts wait for running lines.** The day's three are drawn once 3 goods can carry a contract, or after the
  run's first 5 minutes with at least 1 (a first game with no Replant still opens at ~🪙500, as before). Until you accept an
  offer, its amount and reward follow your output every 10 s (when they change by ≥ 15 %). Once accepted, it stays fixed.

### Added: client order board (more orders available)
- Clients now call every **45–75 s** (was once every 3–5 min after the last order ended). They wait on a **board**: up to
  2 offers, or 3 once you run Phase II goods. Offers stay up for 4 min (was 75 s), and each one asks for a different good.
- **Run several orders at once:** 1 slot, +1 with a Phase II line, +1 with the Premium Area (up to 3). Each order fills
  from its own line with the same ≥ 70 % priority as before.
- **Clients tab:**
  - A header with slots in use and waiting offers, and what unlocks the next slot.
  - One card per running order (progress, timer, Deliver from storage) and per offer (Accept / Decline). With every slot
    busy, Accept shows "All 3 slots busy".
- **On the scene:**
  - The order card shows **+N** for more orders on the board.
  - The client's bubble says "3 new orders!".
- Saves keep the lists (`S.orders.offers` / `S.orders.acts`). `S.orders.offer` / `.active` still point at the first one.

### Results (sim: real game code, greedy player, 6 runs / 5 Replants, sampled every 15 s)
| | v2.24 | v2.25 |
|---|---|---|
| Day's contracts right after a Replant | **5 units** (fresh player: every run; late player: run 1) | 150 – 1.7M units, only goods you make |
| Client orders worth < 1 s of income | 0–5 per run | **0** |
| Client order reward ÷ goods value, worst | ×47 – ×381 | ≤ ×5 incl. all bonuses (×1.5–2.5 before) |
| Export contracts, smallest | 1 unit, reward up to ×74,000 the goods | ≥ 34 units, ≤ ×5 |
| Smallest order value (any kind) | 0.00 s of income | 4.8 s of income |
| Client orders completed per run (bot accepts all) | 1–5 | 4–28 |
| Orders + dailies, share of the run's earnings (bot) | 0–30 % | 9–45 % |

The late player has all research and the Premium Area, and reaches forest value ×1 → ×12,600. The fresh greedy player
reaches ×1 → ×2.9. Orders now pay less each than the old income floor (~24–45 s of income instead of ~60–117 s), but there
are more of them and they are never silly. A player who fills every order earns about a third of a run from orders; that is
the reward for active play.

### Compatibility
- Old saves: the waiting offer and the running order move onto the board. Missing or broken fields are repaired. A 5-unit
  daily offer from before the update is resized within 10 s.
- Version `2.25`; service worker cache `timber-tycoon-v2.25`.

### Tests
- New `test/v225.py`, 61 checks:
  - after a Replant: no contract before a line runs, and the day's contracts are ≥ 20 units, ≥ 5 s of income and only for
    goods you make; a 5-unit offer is resized; an accepted contract stays fixed;
  - a lagging line, 300 client orders, 200 dailies and 200 export contracts (amount, value, reward band); a new Lv 1 premium
    workshop; the forest-value floors;
  - slots 1/2/3; the board fills to 3 different offers; accept by id, refuse a fourth, deliver, expire, decline;
  - saves and a v2.24 save;
  - multi-Replant sims for a late and a fresh player (`test/sim_v225.py`, which also compares any release:
    `python3 test/sim_v225.py releases/v2.24/index.html`);
  - desktop clicks, iPhone 13 and Pixel 7 taps with fit / size / no sideways scroll;
  - no console errors or 404s.
- `test/v22.py`: the Orders panel check looks for the order's own progress bar (one card per order).
- Screenshots: `python3 test/shot_v225.py` → `screenshot-v225-{desktop,mobile}-{scene,board,daily}.png`,
  `screenshot-v225-mobile-offers.png`.

## [2.24] — 2026-10-20

**Log fuel for the power plant + veneer/plywood balance.** Item 4 of Semih's Oct 20 list.

### Why veneer and plywood were always short (root cause)
- The Veneer Peeler (v2.20) makes **3 veneer per level**, but a Furniture Factory level wants **8** and a Plywood Mill
  level **24** (6 veneer × its built-in ×4 speed). The Sawmill had the same problem and got a yield bonus from Lv 50 in
  v2.15.1. The Peeler never got one, so it fell further behind as the factory grew.
- One step down it was the same: a Plywood Mill level makes 8 plywood/s, but a Boat Yard level wants 56 (14 × ×4).
  Toys want 8, parquet and cabinets 5 each.
- "Fair share" then split far too little between everyone. At equal spending (cost-balanced sim) the Peeler covered 14–30 %
  of the veneer wanted and the Plywood Mill 7–20 % of the plywood. In greedy play over 6 Replant runs every veneer/plywood
  building was short **75–100 %** of the time (100 % in the second half of every run).
- The Peeler's third workstation (Veneer Dryer) raised veneer's *price*, which does nothing for a good that is mostly used.

### Changed: supply chain balance
- **Peel yield and press yield.** The Peeler and the Plywood Mill get the Sawmill's yield curve: from Lv 50 milestones ×1.6
  plus +5 % per level above 50 (`chainYield`). Inputs are unchanged, and bark is not multiplied. Both building sheets show
  the yield and the next level's value.
- **Recipes.**
  - Peeler: 4 logs → **4** veneer + 1 bark (was 3).
  - Plywood Mill: **4** veneer + 2 glue → **3** plywood (was 6 → 2).
  - Furniture: 12 planks + **6** veneer (was 8).
  - Boat Yard: **8** plywood + 2 chairs (was 14).
- **Glue.** Pine-tar glue is .65 per charcoal (was .5), so late Plywood Mills are not glue-bound (`TAR_GLUE`).
- **Station.** The Veneer Dryer is now a 📦 Yield station (was 💎 Quality). Its saved levels carry over.
- **Sharing.** The v2.15.1 "best value first" mode now covers veneer and plywood too (`shareAlloc`, `SHARED_GOODS`). The
  shortage hint on a veneer- or plywood-bound building offers the toggle.
- **Results.**
  - Cost-balanced sim (supply / wanted per second):

    | Budget | Veneer v2.23 | Veneer v2.24 | Plywood v2.23 | Plywood v2.24 |
    |---|---|---|---|---|
    | 1e10 | 11.6K / 38.3K | 43.8K / 23.7K | 3.2K / 16.5K | 14.6K / 12.5K |
    | 1e12 | 15.9K / 117K | 100K / 79.5K | 5.0K / 72.7K | 100K / 50.2K |
    | 1e14 | 40.9K / 166K | 584K / 113K | 13K / 179K | 262K / 124K |

    No veneer- or plywood-bound consumer is left at any budget from 1e8 to 1e14.
  - Greedy play with 5–7 Replants:
    - Veneer was short 75–95 % of the time; now 3–16 % (the first minutes after buying a new consumer). In the second
      half of a run it is 0–2 %.
    - Plywood was short 93–100 %; now 3–21 %. In the second half it is 0 in most runs (worst 17 %).
    - Supply/demand: veneer 0.22–0.45 → 1.3–1.5; plywood 0.13–0.38 → 0.75–1.27. Below 1 only when the plywood users are
      held back by paper or chairs, not by plywood.

### Added: log fuel for the Biomass Power Plant
- The plant can burn **logs** (0.3 fuel per log, like the kiln's 10 → 3). Logs stay raw material: burning counts as use
  (`rates.logs.c`), never as a sale (`canSell('logs')` is still false).
- **🪵 Log fuel** on the plant card has three choices:
  - 🚫 Off.
  - 🔋 **Backup** (default; pellets/charcoal first, surplus logs fill the gap).
  - 🪵 **Logs first** (surplus logs first, pellets/charcoal for the rest, so more of them can be sold or used).
- **Keep in yard:** 30 s / 1 min / 2 min / 5 min of Phase-I log use is always left in the Log Yard, capped at 80 % of the
  yard so a full yard is always usable.
- **Phase I is never starved.** The plant takes logs only after the Sawmill, Peeler, Chipper and Kiln have their full
  share for the tick, only while the collectors bring in at least what they use, and never below the reserve.
- The card shows "Logs burned" and "Log reserve", plus a plain note. It works on phones: 36 px buttons that wrap, and no
  sideways scroll.
- With log fuel on, the plant keeps its size while the Pellet Press or Kiln is off or on fire, so logs can stand in.
- Simulated over 8 runs (7 Replants), "Logs first" burned logs in 45–84 % of samples. There were **0** samples where it
  burned while the Sawmill or Peeler were short of logs. The share of time Phase I was log-short matched log fuel Off:
  .38/.28/.26/.20/.12/.11 vs .37/.33/.21/.23/.13/.08.
- Old saves get Backup with a 60 s reserve. Fuel, level and on/off are kept, bad values are repaired, and Replant keeps
  the settings.

### Tests
- New `test/v224.py`, 54 checks:
  - recipes and yield; bark not multiplied;
  - cost-balanced 1e8–1e14 with no veneer/plywood shortage;
  - greedy 5 runs / 4 Replants with log fuel "Logs first": no shortage, and no burning while Phase I is log-short;
  - full yard, deficit, off, Backup vs Logs first, setters, Replant keep, veneer value sharing;
  - v2.23 and v2.20 saves;
  - desktop clicks, iPhone 13 and Pixel 7 taps with fit/size/no sideways scroll;
  - no console errors or 404s.
- Updated for the new balance:
  - `test/v220.py`: recipes;
  - `test/v25.py`: glue ratio read from `TAR_GLUE`;
  - `test/v210.py`: the pellet/charcoal-only power checks switch log fuel off first.
- Screenshots: `python3 test/shot_v224.py` → `screenshot-v224-{desktop,mobile}-{power,plymill}.png`,
  `screenshot-v224-mobile-power-logs.png`.

## [2.23] — 2026-10-20

**Staff training rework.** Item 3 of Semih's Oct 20 list: "training costs and effects look silly (tiny numbers) after a
Replant". Staff stay through Replant, but their prices were fixed coins (training 40·skill, wage 0.35·skill/s). In a
4-Replant sim, a skill 3→4 training cost 🪙120 while the run made ~🪙58K/s (0.002 s of income); a wage was 🪙1.05/s.

### Changed
- **Staff prices scale like Replant 2.0** (`staffEco` in `js/staffsys.js`). The floor is the forest value `cs()`; once
  this run's income is bigger, prices follow income instead.
  - The income reference is the run's best smoothed income (≈60 s EMA). It never drops within a run and resets on
    Replant (`S.run.inc`).
  - **Training:** 40·skill·rarity × max(cs, income/6), about 6.7·skill·rarity seconds of income (the screenshot review
    showed income/2 meant 1–1.5 h payback for a mill worker; now ~10–30 min).
  - **Wages:** 0.35·skill·rarity × max(cs, income/350), about 0.1%·skill·rarity of income per worker.
  - **Hiring:** 25·skill·rarity × max(cs, income/4), about 6·skill·rarity seconds of income.
  - A fresh game still starts at the old prices.
  - Same 4-Replant sim, run 4 (forest value ×1.5, ~🪙58K/s): training 3→4 **🪙120 → 🪙1.4M**, wage
    **🪙1.05/s → 🪙213/s**, hire **🪙63 → 🪙1.3M**. A training level now costs ~3 Sawmill levels (was ~1/3700).
- **Effects per training level are bigger.** All live in one table, `STAFF_FX`:
  - mill worker +3% → **+5%** speed per level (cap +45% → +60% per building);
  - engineer −2.5% → **−3%** input;
  - lumberjack +2% → **+3%** chop (team cap 40% → 60%);
  - driver +3% → **+4%** haul;
  - forklift +4% → **+5%** loading;
  - dock +1% → **+1.5%** export premium and +2% → +3% truck capacity;
  - firefighter +3% → **+4%** risk cut.
- **The next level is shown in plain words** on worker cards, in the Training tab and in Train all, for example
  "🎓 Next level: +5% Sawmill speed ≈ +🪙1.2K/s". At a team cap it says "team bonus is at its +60% cap" instead of a fake
  gain; an unassigned mill worker or engineer says "+5% per level once assigned".
- The Training tab lists the cheapest first and shows Fast-learner time.

### Added
- **🎓 Train all** (Training tab and Team tab) trains every affordable staff member, cheapest first.
  - The button shows the count and the total ("Train all 2 of 4", then the price).
  - Tapping it opens a confirm sheet listing who gets trained, the new skill, the gain and the price.
  - It never charges more than shown: if the income reference rose while the sheet was open, nothing is paid and the
    sheet re-opens with the new totals.

### Compatibility
- Saves need no migration. A v2.22.1 save has no income reference yet, so prices start at the forest-value floor and
  follow income from the first tick. Training in progress carries on.
- Version `2.23`; service worker cache `timber-tycoon-v2.23`.

### Tests
- New `test/v223.py`:
  - price formulas (fresh / ×4 forest value / 🪙1M/s);
  - the income reference (follows income, never drops, resets on Replant);
  - per-level effects and their text; caps; unassigned staff;
  - Train all: plan, label, confirm sheet, exact charge, disabled at 🪙0;
  - a 4-run multi-Replant sim with checks: ≥ 10 s of income per training level, ≥ half a Sawmill level, wages 0.05–1% of
    income, always paid;
  - v2.22.1 save; iPhone 13 and Pixel 7 touch, including "prices went up while open".
- `test/v2221.py`: version checks are now ≥ 2.22.1.

## [2.22.1] — 2026-10-20

**Staff hotfix: hiring limits and a working Assign button.** These are items 1 and 2 of Semih's Oct 20 list: "you can hire
infinitely many staff" and "the Assign button does nothing".

### Fixed: the staff "Assign" button did nothing
- **Root cause:** tapping Assign did build the building list, but it was appended to the *end* of the staff sheet's
  scrolling body, below every card and off-screen (about 800 px below the fold on desktop and 1,300 px on a phone).
  Its `position: sticky` never applied, because the list was the only child of its own wrapper. So nothing visible
  happened. On top of that, the Team tab rebuilds its HTML whenever a card's numbers change, and energy drains every few
  seconds. That rebuild wiped the hidden list within a few seconds (2–7 s in tests), before anyone could scroll down to it. The list itself
  worked: when it was scrolled into view in time, a tap did assign.
- **Fix:** Assign now opens its own **picker**, a modal bottom sheet on phones and a centred card on desktop. It lives in
  `#modalRoot`, above the staff sheet and outside the body that gets rebuilt, so it opens in view and stays open.
  - Every built building is a 52 px row with its slots (**used/slots**) and what the worker adds there, e.g.
    "⚙️ +9% speed ≈ +🪙106/s" or "🔧 −7.5% input".
  - Full buildings are greyed out with the next slot milestone ("Full · ★2 (Lv 25) adds a slot"). The current building
    is marked "✓ Working here now".
  - **⏳ Unassign** sends the worker back to the log yard.
  - Cancel, a tap outside or Esc closes the picker.
- After a pick the effect applies right away (mill speed / engineer input and fire risk). The card reads "Working at
  the …" and its button turns into **↔ Move**. The worker is highlighted and walks to that building in the scene.
- The building sheet's **"＋ Assign staff (N free)"** opens the same picker the other way round: pick a free mill worker
  or engineer for *this* building. Before, it only opened the Team tab.

### Fixed: unlimited hiring → team limits
Each role now has a hiring limit that grows with the part of the factory it works in. The limits show as **x/y** chips at
the top of the Team tab, each with what raises it. On phones you tap a chip to see that.

| Role | Limit | Raised by |
|---|---|---|
| 🪓 Lumberjacks | 2 + collector types owned (max 8) | buying a new collector type |
| 🚛 Drivers | 1 + machine types owned: truck, harvester, drone, helicopter (max 5) | buying those machines |
| 🏭 Mill crew (mill workers + engineers, shared) | one per open building slot. A slot is 1 per building, 2 at ★2 (Lv 25), 3 at ★4 (Lv 100). A founding foreman keeps his own slot | building factories, levelling them past ★2 / ★4 |
| 🚜 Forklift operators | one per forklift (2–6) | Shipping · Forklift Fleet |
| ⚓ Dock workers | 1 + loading bays (2–4) | Loading Dock Lv 4 / Lv 8 |
| 🚒 Firefighters | 1 + Fire Station level (1–6) | building / upgrading the Fire Station |

- With the mill crew limit, every mill worker or engineer you hire can always get a building slot.
- Limits **never drop**. The highest limit reached is remembered (`S.staff.capHi`, kept through Replant), so a Replant
  never leaves your kept team "over the limit". Founding foremen never count.
- At a limit, the candidate card reads **"🔒 Full · 2/2"** with what raises it, and the Hire button is disabled.
  `staffHireCandidate` refuses as well, and the refusal costs nothing. New candidates are rolled from roles that still
  have room, and the Staff dot ignores candidates you can't hire.

### Saves already over a limit
- **Nobody is removed.** Staff hired before v2.22.1 above a limit stay on the team and keep working with their effects.
  The per-role effect caps from v2.14 still apply, as before.
- Only hiring for that role is paused, until you're under the limit or it grows. The chip turns red ("Lumberjacks 14/8"),
  and a note explains: "… more than the limit (hired before limits existed). Everyone stays and keeps working; hiring is
  paused …". A one-time toast mentions it after loading.
- Over-limit roles get a **Let go** button on their cards (tap twice) if you want to cut wages. It is never automatic.
- Version `2.22.1`; service worker cache `timber-tycoon-v2.22.1`.

### Tests
- New `test/v2221.py` (78 checks):
  - limit formulas and growth; refused hire at a limit (team and coins unchanged); full roles skipped by candidate rolls;
    🔒 Full card;
  - 6 chips with x/y, ≥44 px; every mill-crew hire fits a slot; Replant keeps staff and limits;
  - over-cap v2.22 save: all 19 extras kept and working, hiring paused, red chip and note, two-tap Let go, foremen not
    counted; pre-staff save loads;
  - desktop mouse: Assign opens an on-screen, uncovered picker that survives 6.5 s of Team-tab rebuilds; pick →
    assignment, speed effect, card text, Move label, figure at the Carpentry in the scene; full rows disabled; Esc,
    outside tap, Unassign;
  - building-side picker (engineer −input, "Staff here 1/2");
  - iPhone 13 / Pixel 7 with real touch events: More → Staff, tap a limit to see what raises it, touch Assign → picker
    above the bottom bar → touch pick assigns; a full role can't be hired;
  - snapshot; no page errors or 404s.
- `test/v215.py`: the 49-staff draw-cap/perf scenario adds staff past the limits the way an older save would.
- Screenshots: `python3 test/shot_v2221.py` → `screenshot-v2221-{desktop,mobile}{,-picker}.png`.

### Next (rest of Semih's Oct 20 list, one per following release)
3. ~~Staff training rework~~: done in 2.23.
4. ~~The power plant also accepts logs; veneer and plywood balance~~: done in 2.24.
5. ~~Orders scale after Replant~~: done in 2.25.
6. ~~Bad-luck events~~: done in 2.26.
7. Factory layout: each phase in vertical columns growing downward, helper buildings (power plant, fire station,
   construction, R&D, staff) on the right, the chain order followed and gaps filled; new trophies for the new systems.
8. Logistics tiers: calm, readable-speed forklifts → conveyor belts between adjacent factories → drones.

## [2.22] — 2026-10-19

**Leveled upgrades and workstations inside every factory.** Semih's two ideas: "let's do the upgrade part with levels" and
"factories should have extra upgrade areas inside, e.g. the plank place has 3 workbenches and you can't progress without
upgrading one of them". Design and sim results: `docs/stations-v2.22.md`.

### Added
- **Leveled upgrades:** every Upgrades-panel item is now a line, Lv 0 → 5. Smoke Detectors and Sprinklers go to Lv 3;
  Sawdust Recovery stays one-time.
  - Lv 1 is exactly the old upgrade. Each further level strengthens the same effect: ×2 becomes ×2.1, ×2.2 … ×2.4, and
    −25% risk becomes −30% at Lv 3.
  - Cost is ×12 per level, scaled by forest value.
  - Lv 2+ unlock with what the upgrade is about: the related collector count (15/30/60/100), building level
    (25/50/100/200), buildings built (5/7/9/11) or taps.
  - Cards show **Lv X/N**, level pips and "now → next". A "Next levels unlock with progress" list shows the requirement for
    locked levels.
- **Workstations:** every production building (16; not the lab) has three stations, each with its own level (0–10) and
  effect: ⚙️ speed +5%/lv, 📦 output +4%/lv, 🌲 input −3%/lv or 💎 price +5%/lv.
  - Example, Sawmill: 🪵 Debarker (input), 🪚 Bandsaw (speed), 📏 Edger & Planer (output).
  - Example, Carpentry: Cutting Bench, Joinery Bench, Finishing Bench.
- **Milestone gates:** a building can't pass Lv 25 / 50 / 100 / 200 / 400 until the 2nd / 1st / 3rd / 2nd / 1st station
  reaches Lv 2 / 3 / 4 / 6 / 8.
  - The Upgrade button turns orange: "🔒 Upgrade Bandsaw to Lv 2 · capped at Lv 25 · tap for 🛠 Workstations".
  - The milestone line reads "🔒 Capped at Lv 25 · needs …", and the lot tag gets a 🔒.
  - ×10, Max, lot taps, the Builders' Yard and hold-to-repeat all stop at the cap. Nothing is lost.
- **Workstations view** (mobile first): opened from a 🛠 Stations chip in the buy row (no extra height on phones), with an
  Overview / Workstations tab row. It shows:
  - an isometric mini interior where the three benches grow with their level and the gate's bench is outlined;
  - the gate line;
  - three station cards with level pips, effect now → next, "🔓 Lv 3 lets Sawmill pass Lv 50" and a buy button.
- Station level L costs the building's own level cost at Lv 10/25/50/100/150/200/300/400/500/600 × forest value. Stations
  reset on Replant like building levels and stack on top of research, specialisations and staff.
- **Builders' Yard:** at a cap, the crew fits the station the gate needs, within the budget share.
- **Needs-attention:** "🔒 Sawmill capped at Lv 25 · 🪚 Bandsaw Lv 1 affordable" opens the Workstations tab.

### Compatibility
- Saves: owned upgrades become Lv 1. Buildings already past a gate keep every level and get the minimum station levels
  for free. Levels set directly are never clipped.
- `TT.buyBuilding` (dev/test API) also buys the station levels a purchase needs. The UI never does this silently.
- Version `2.22`; service worker cache `timber-tycoon-v2.22`.

### Tests
- New `test/v222.py` (50 checks): upgrade levels, effects, costs, max, requirements, migration and the Fully Tooled
  trophy; station effects on speed, input, output and price; gates clip ×10/Max; locked button → Workstations tab;
  interior; card buys; cs scaling; Replant reset; old-save grandfathering; iPhone 13 / Pixel 7.
- New pacing sim `test/sim_v222.js` (v2.21.1 vs v2.22: no soft-locks, gate delays, plank flow). The bot and the greedy
  sims count station costs.
- `test/v13.py` divides out station speed. `test/v29.py` maxes stations before the Max-button check.

## [2.21.1] — 2026-10-19

**Phase 3 gets its own row.** Semih: "do Phase 3, but as a separate row". The Premium Area is no longer a square compound by the highway: it is a third fenced row beyond Phase 2, parallel to the other two, so the factory reads left-to-right as three rows **I → II → III** along the lane.

### Changed
- **Row III layout** (`js/scene1.js` `PROW`, `uvIJ`, `inPremRow`): Gift Box Atelier → Parquet → Stationery → Cabinet Studio → Luxury Showroom run down one centre line in unlock order, slightly larger lots than before. `PREM` stays as the row's bounding box + centre for older callers.
- **Premium paving**: screen-square stone setts in a running bond with a light-stone forklift aisle and gold inlay (clearly unlike the diamond yard tiles), marble pads under each workshop, painted "III · PREMIUM" lettering, and a **PHASE 3 · PREMIUM** post sign at the head of the row (English to match the PHASE 1 / PHASE 2 signs).
- **II → III forklift lane**: a paved transfer lane between rows II and III with one gated opening per Phase-2 building (gold "II ▼ III" plates). Forklifts carry chairs / pellets / paper / furniture from the Phase-2 racks through their gate and down the row aisle to the workshop that uses them (one per link, ≤ 6). This replaces the overhead conveyor + receiving table.
- **Phase 3 dock** at the south end of the row (through a "TIMBER CO. RESERVE" arch) with its own access road; the premium trucks and the order client now come from the south on the northbound lane, so they never queue behind the Shipping dock trucks.
- Fence, locked-plot hoarding, survey stakes, lamps and planters follow the row.
- Left forest crew (landing, felling band, jack spots) moved past row III; the strip is cleared of trees and verge deco.
- Camera: `CAM_WORLD.x0` −860 → −1000. Phone focus zooms a little further on Phase 3 workshops so every one sits above the sheet (iPhone 13, Pixel 7).
- Quick-jump chip **💎 Phase 3** (was "Premium") frames the whole row; the Forest chip points at the moved crew; a new order flies to the client by the Phase 3 dock.
- Supply Flow: premium goods now ship from the Phase 3 dock (`pdock`), not the main Shipping dock; II → III arcs follow the new lots.
- Version `2.21.1`; service worker cache `timber-tycoon-v2.21.1`.

### Compatibility
- Saves are unaffected: only levels are stored, never positions. v2.21 saves load with every premium level intact.
- The Boat Yard stays at the harbour slipway (it needs water and the Harbour unlock) and the Toy Workshop stays on the R&D campus; both remain Phase-3 tier buildings.

### Tests
- New `test/v2211.py`: three parallel rows (row III beyond row II with a clear gap, one centre line, unlock order), no lot overlaps, no trees / deco in the row, premium ground for row + dock + road, forest crew outside the row, Phase 3 sign, camera bounds, locked tap → Premium sheet, Phase 3 chip lock/unlock + fly-to, II → III lifts (gate → aisle → door, ≤ 6, moving), Supply Flow to `pdock`, every workshop tappable, v2.21 save, iPhone 13 / Pixel 7 framing above the sheet.
- `test/v22.py`: premium forklift check uses the new lifts; `test/v24.py`: manager count allows the v2.21 peeler manager.

## [2.21] — 2026-10-19

**Town Market Fleet.** Auto-sell and market sales are now visible in the isometric scene: small town delivery vans (and early-game canvas carts) drive to Phase 1–2 stock piles, load tinted crates, and leave with a coin float. Separate from the dock shipping trucks. Also: a hireable manager for the Veneer Peeler.

### Added
- **Town Market Fleet** (`js/marketfleet.js`): 0 vans when idle, up to 3 when income is high. Soft-colour short vans (distinct from dock box trucks); canvas-roof carts while only a few buildings are up. Pickup on the factory apron south of stock piles — not the dock bay road. Sprite-cache friendly (quantised headings, `VBOX_S`, respects `SPR.maxMiss`).
- **Veneer Peeler manager** — Aylin Durmaz (Rare, Lean Line / thrift), hireable once the peeler is built. Fair migration: old saves do not auto-hire her.
- Coin float when a van departs with a load.

### Changed
- Version `2.21`; service worker cache `timber-tycoon-v2.21`.
- `docs/tiers-v2.20.md` §6 follow-up: peeler manager marked shipped.

### Fixed / Compatibility
- Cosmetic only: does not change `flowEdges`, `canSell`, or log raw-material rules from v2.20.1.
- v2.20.1 saves load cleanly; logs still never sell.

### Tests
- New `test/v221.py`: VERSION/sw cache, vans appear when selling and clear when idle, vans leave loaded, peeler in `MANAGERS` and hireable when built, no console errors, iPhone 13 / Pixel 7 smoke, v2.20.1 save still loads (logs not sellable). Re-run `test/v2201.py` and `test/v28.py` (perf).

## [2.20.1] — 2026-10-19

**Logs are raw material only.** Semih: "let's not sell logs directly". Logs now only feed the Phase-1 mills; exports start at Phase 1.

### Removed: every way to sell logs
- Market: the Logs row has no price, no auto-sell and no Sell button. It reads "Raw · not for sale" and shows how full the Log Yard is.
- Auto-sell and "Sell all" never sell logs, even if an old save had auto-sell on.
- Shipping-yard export contracts, client orders, daily contracts and trade ships never ask for logs. The "City Builders Co." client now likes veneer instead.
- Supply Flow: no logs arrow to the dock (logs still flow from the Log Yard into the mills).
- Tier texts: "Raw · raw material, not for sale, feeds Phase 1" and "Phase 1 · from logs only · exports start here". On Phase-1 sheets the margin reads "Earns 🪙X/s from logs, which can't be sold". Margins value logs at 0.

### Early game: the first Sawmill is built with logs
- Every run (fresh game and after each Replant) starts with no Sawmill and 0 coins. **The first Sawmill costs 🪵 40 logs, not coins.** That is about 40 s of one lumberjack or about 40 taps. The amount is flat, so it is never a wall after a Replant. Later levels cost coins as usual.
- The lot reads **"Build: 🪵 x / 40 logs"** with a progress bar. The sheet's Build button reads "🪵 x / 40 logs" with the same bar. Tapping the lot with enough logs builds it.
- **The first Lumberjack of every run is free** (the crew card reads "Free"), so a run with 0 coins can never soft-lock: free lumberjack → logs → Sawmill → planks → coins.
- Sims: with taps, the Sawmill is up within 30 s and ~800 coins are earned in the first minute (v2.20 bot: ~600). With no taps at all, the Sawmill is up within 60 s, both on a fresh game and after a Replant. At 20 minutes the bot earns about the same as in v2.20.

### Log Yard capacity
- The Log Yard holds about 3 minutes of collection (at least 600 logs). When it is full, the **collectors go idle**: no trees are felled (the forest is spared), and no logs are wasted or sold.
- It is shown clearly: the HUD log counter reads "Yard full" with a red outline, the Market row shows a fill bar, the attention button adds "Log Yard full · collectors idle", and chopping into a full yard shows "Log Yard full".

### Saves
- Log auto-sell is switched off. Held log stock is kept as raw stock, even above the new cap, and the mills use it up. Nothing is converted to coins.

### Tests
- New `test/v2201.py`: no sell path for logs (market, auto-sell, orders, daily contracts, export contracts, trade, flow), tier texts, logs-built first Sawmill (lot + sheet label and progress bar, tap-to-build), free first Lumberjack, fresh / idle / after-Replant no-soft-lock sims, Log Yard cap / idle collectors / HUD / attention, v2.20 save migration, iPhone 13 / Pixel 7. `test/bot.js` hires the free Lumberjack, builds the first Sawmill from logs and values buildings by their raw-log surplus; `test/functional.py` follows the new opening.

## [2.20] — 2026-10-19

**Factory tiers**: the yard now reads as one chain, raw → processed → finished. Each building belongs to a tier and is fed only by the tier before it. Design: `docs/tiers-v2.20.md`.

### New: three tiers (`js/tiers.js`)
- **Phase 1 · Primary** (right side of the lane, logs only): Sawmill, **Veneer Peeler (new, 4 logs → 3 veneer + 1 bark, 60K)**, Wood Chipper, Charcoal Kiln.
- **Phase 2 · Secondary** (left side + Plywood Mill, phase-1 goods only): Carpentry, Pellet Press, Paper Mill, Furniture Factory (planks + veneer), Plywood Mill (veneer + glue).
- **Phase 3 · Premium** (Premium Area, Toy Workshop, Boat Yard, phase-2 goods only): Gift Box Atelier (pellets + paper), Parquet (plywood + paper), Cabinet Studio (chairs + plywood), Luxury Showroom (furniture + chairs), Boat Yard (plywood + chairs).
- **Export from every tier**, and value per unit rises with each tier. The building sheet shows the processing margin (what processing earns over selling the inputs raw).
- Planks now feed 2 buildings instead of 7, so plank shortages are gone.

### Scene and UI
- Re-layout: phase 1 on the right of the lane, phase 2 on the left, with "PHASE 1 · PRIMARY" and "PHASE 2 · SECONDARY" ground signs.
- **Forklifts** shuttle pallets across the lane from phase 1 to phase 2 (1–2 per link, coloured by the good). The Premium conveyor carries only phase-2 goods.
- Tier badges (I / II / III) on building sheets and in the Supply Flow view; the flow legend reads Phase 1 → Phase 2 → Premium.
- The Market groups goods by tier.
- Phones: the margin line sits under the Buy row, so Buy stays on screen. The camera can travel further south so a phase-1 lot can sit above an open sheet.
- The needs-attention button opens the building it names.

### Saves
- Recipes change in place and levels are kept; the peeler starts at Lv 0. Old stock stays and can be sold. A one-time toast explains the new chain.

### Tests
- New `test/v220.py` (+ `test/sim_v220_hook.js`): tier rules (no building skips a tier), recipes, margins, layout and lot overlaps, forklifts, production, sheet/market/flow UI, Replant + research consistency, v2.19 migration, and a long shortage sim (phase-2 lines starved < 15% of samples), plus iPhone 13 / Pixel 7. Older tests updated for the new recipes and layout.

## [2.19] — 2026-10-19

**Research 2.0**: the research tree no longer finishes in your second run. It is now a long, permanent track that grows with your Forest Legacy. Design + audit: `docs/research-v2.19.md`.

### New: a deep tree (`js/research.js`)
- **67 nodes in 5 branches** (🔬 Science · 🌲 Forestry · 🪚 Milling · 🪑 Craft · ⚓ Logistics) and **5 tiers**.
- **Tiers open with Forest Legacy**: II at 25, III at 150, IV at 800, V at 2500 plus a line at Lv 200. Some nodes also need a milestone (Drone Fleet, Sawmill Lv 100, harbour Lv 3, Premium Area, …).
- **Costs grow**: base × tier factor × (+6% for every node already researched).
- **♾️ Repeatable nodes** in every branch (Applied Research, Forest Yield, Throughput, Craftsmanship, Market Reach): cost ×1.6 per level, effect +5% × level^0.7.
- New effects: offline cap +2 h / +4 h, Power Plant boost +25% / +50%, client orders & daily contracts pay +20% / +30%, trade speed, collector and mill boosts, premium prices.
- **No Seeds in research** any more; Seeds belong to the Seed Shop.
- The lab costs 500K (was 3M) so research starts in your first run. RP grows only ~Legacy^0.3, so Replanting can't rush the tree.
- Research and unspent RP are still kept through Replant.

### UI (mobile first)
- R&D → Research: lab card, overall progress with the next tier gate, 5 branch chips (ready dot), tier sections with lock reasons, 44 px node rows; tap a row to open it inline with the Research button.

### Saves
- Researched nodes stay researched. The Seeds you once paid for Automation (5) and Masterworks (10) are refunded to your Seed Shop wallet.

### Tests
- New `test/v219.py` (+ `test/sim_v219_hook.js`): tree shape, gates, cost growth, repeatables, effects and hooks, Replant keeps research, v2.18 / v2.17 migration, a 12-run pacing sim (≤ 35% after 5 runs), iPhone 13 / Pixel 7, snapshot. `test/v25.py` / `test/v27.py` updated for the new tree.

## [2.18] — 2026-10-18

**Replant 2.0**: the prestige module is rebuilt. Replanting no longer turns the next run into hundreds of free levels; every run starts fast and still matters. Design + audit: `docs/replant-v2.18.md`.

### New: Forest Legacy, Seed Shop, run goals (`js/replant.js`)
- **🌳 Forest Legacy**: every Seed you ever earn counts, it never goes down. Production bonus ×(1 + 0.1·L^0.8).
- **🌱 Seeds** are now a currency for the **Seed Shop**; spending them never lowers your bonus. 9 permanent items: Fertile Soil, Veteran Crews, Mill Know-how, Trusted Brand, Seed Money, Nursery Head Start, Arboretum, Premium Charter, Deep Roots.
- **Gain** = 3·(earned / (10M × forest value))^0.4, +8% per run goal, +15% per Deep Roots level. Live preview, "next Seed at …" and an ideal-time hint (wait / keep growing / replant now).
- **Forest value**: each new run is priced at your forest's power^0.88: building, collector, upgrade, wood, storage and premium costs, the first-Seed threshold and coin goals scale with it, so costs stay meaningful after a Replant.
- **12 run goals** (earn 100K…10T, Carpentry, Sawmill Lv 25, Furniture Factory, Lv 50, Premium Area, Research Lab, Lv 100).
- **Confirm sheet**: gain, Legacy and bonus before → after, two columns *Resets* / *Stays*. After replanting the Seed Shop opens if you can afford something.
- Mobile-first Replant sheet with three tabs (Replant · Seed Shop · Goals), 44 px touch targets.

### Saves
- Old saves migrate fairly: Legacy = Seeds held + Seeds already spent (research, managers); your Seeds stay spendable; the run in progress keeps its old bonus until the next Replant.

### Tests
- New `test/v218.py` (+ `test/sim_v218.js`): formulas, cost scaling, shop, goals, keep/reset list, confirm sheet, v2.17 migration, an 8-run pacing sim, iPhone 13 / Pixel 7, snapshot. Old suites updated where costs now follow the forest value.

### Next
- v2.19 Research 2.0 (deeper tree gated by Legacy, repeatable nodes) — plan in the design doc.

## [2.17] — 2026-10-18

**Line specialisations**: from Lv 50, every production building can run one of three specialised lines. It's a real choice about where your chain needs help.

### New: Specialisations (`js/spec.js`)
- At **Lv 50 (★3)** a 🎛️ Specialisation block opens in the building sheet with three lines:
  - ⚡ **High-speed line**: +40% speed, but each item takes +15% input.
  - ♻️ **Lean line**: −20% input per item. This helps when the building's inputs are short (for example planks for the Carpentry).
  - 💎 **Master craft**: the building's goods sell for +25%. That includes orders, daily contracts and trade, which all pay from the price.
- **Tiers grow with the building**: I at Lv 50, II at Lv 100 (×1.6 speed / −30% input / +40% price) and III at Lv 200 (×1.8 / −40% / +60%). The sheet shows ◆◇◇ and the level for the next tier.
- **Advisor**: a 💡 hint suggests a line and says why ("it is short on Logs", "Furniture Factory wants more Chairs", "100% of its goods are sold"). Each option shows a live estimate, e.g. "≈ +229 Chairs/s", "saves ≈ 458 Planks/s" or "≈ +🪙12K/s at today's sales".
- **First pick is free and instant.** Switching later **retools** the line for 30 s at 25% speed. It needs a second tap ("Tap again") so a stray tap never costs you, and offline time counts toward the retool.
- Premium and R&D buildings can specialise too. The Research Lab can't, because it makes no goods.

### Scene
- Every specialised building gets a **cloth banner on a steel post** at its front corner. The banner is blue ⚡, green ♻️ or gold 💎, with a vector emblem, a gold hem, 1–3 gold tier pips, a gold finial and snow on the arm in winter. It turns grey with a wrench while retooling and pops up when you pick a line.
- The level tag shows the line icon (e.g. "Lv 120 ★★★★ ⚡"). A "🔧 Retooling 23s" tag floats over a building while it retools.
- Banners are cached sprites (one blit each, about 10 µs).

### Also
- Needs-attention lists "🎛️ Sawmill: pick a specialisation" for every unpicked Lv 50+ building and opens the sheet at the block.
- The Lv 50 / 100 / 200 milestone toasts announce the unlock or the new tier.
- Two new trophies: **Specialist** (specialise a line) and **Master Lines** (3 lines at Specialisation III).
- The building sheet's input rates now include input savings (manager thrift and lean lines). So does the supply flow view.

### Compatibility
- **Replant**: your picks are remembered and switch back on once a building reaches Lv 50 again. A running retool is dropped. Building levels and upgrade/hire costs reset exactly as before.
- v2.16 and older saves load with no specialisations (`S.spec = {}`). Malformed entries are dropped.

### Tests
- New `test/v217.py`. It covers:
  - version, `sw.js` and the script tag
  - lock below Lv 50, the teaser, and the tiers
  - tap pick, effects (×1.4 / ×1.15, Lean ×0.8 with 20% fewer logs used in the sim, Craft ×1.25 price) and Tier II
  - the two-tap switch, the retool (25%, countdown, finish, offline)
  - the advisor, the attention entry, the milestone toast, trophies, the banner sprite and its cost
  - Replant, v2.16 save migration plus malformed entries
  - iPhone 13 and Pixel 7 taps, and the snapshot

## [2.16] — 2026-10-17

**Supply flow view**: an isometric overlay that shows the whole production chain at a glance.

### New: Supply flow (`js/flow.js`)
- Tap the new **🔀** button (or press **F**) to turn it on.
- Animated arcs rise over the roofs from each producer (or the Log Yard for logs) to every building that uses its goods. Up to 6 more arcs run from the factory to the Shipping dock for the goods that earn the most when sold.
- Arc width follows the flow rate, and moving dashes and arrowheads show the direction. Each arc has a rate label such as "🟫 255/s"; labels never overlap.
- Colours show health from the smoothed v2.15.1 shortage value: resource colour = fed, amber = low, red = short, green = sold.
- A legend at the top counts the short links. Buildings stay tappable with the view on.
- Mobile-friendly: 52 px button and the legend fits phone screens.

### Compatibility
- Purely visual: the save format is unchanged (the on/off choice lives in localStorage `tt_flow`). v2.15.1 saves load as before.
- The Replant cost reset is unchanged.

### Tests
- New `test/v216.py`: toggle (button and F key), legend, edges (Log Yard → Sawmill, Sawmill → Carpentry, sold → dock), red link when starved, pixels change, persistence, save untouched, tapping, Replant, overlay draw cost, v2.15.1 save migration, iPhone 13 and Pixel 7, snapshot.

## [2.15.1] — 2026-10-16

**Plank balance fix**: the Sawmill now keeps up, and shortage warnings are calmer and say what to do.

### Root cause
- A simulated early/mid/late game showed no new plank sink from v2.12–v2.15. Staff only ever speed the Sawmill up, and the shipping, Builders' Yard and forklift changes don't consume planks.
- The shortage was structural. One Sawmill (2 planks per speed unit) fed up to seven plank users (6 to 120 planks per unit, with ×4–×5 speed on premium and research buildings).
- With upgrades spread evenly by cost, the Sawmill covered only 19% of plank demand once premium unlocked, falling to 2–4% in the late game.
- Warnings flashed at a 1.5% shortage, once per building.

### Balance
- Sawmill: 4 logs → **3** planks (was 2). Plank price 4 → 3, so early plank income only rises about 12%.
- **Saw yield** from Sawmill Lv 50: each milestone gives ×1.6 planks per log, plus 5% per level above 50 (×3.9 at Lv 79, ×16 at Lv 158). Log use is unchanged and the plank storage cap grows with it.
- Leaner plank recipes:
  - Carpentry 6 → 4
  - Furniture 20 → 12
  - Parquet 12 → 6
  - Cabinets 10 → 6
  - Plywood 10 → 6
  - Boat Yard 30 → 18
  - Showroom 20 → 12
- Sawdust chips are unchanged.
- Result: the cost-balanced simulation is now fully fed at every stage. Greedy play stays at least 99.9% fed at 10, 30, 60 and 120 minutes.

### Plank allocation
- New toggle in the shortage hint: **shared fairly** (default, the old behaviour) or **best value first**.
- In best-value mode every consumer keeps 30% of its fair share, and the rest goes to the building that earns the most per plank.
- Orders, daily orders and trade ships now share one priority budget, at most 80% of fresh output beyond the surplus. Before, each could take its own 65–80%.

### Warnings
- Shortages are smoothed over about 6 s, so one-tick dips stay quiet. The card status reads "Short on Planks" below 90% and "Slightly short" for small dips.
- Attention entries are grouped per input, e.g. "🟫 Short on Planks (Carpentry 40%, Furniture 35%) · upgrade the Sawmill". Tapping it jumps to the Sawmill.
- The building sheet shows a hint: "Sawmill makes X/s, buildings want Y/s", with an **Upgrade Sawmill →** button and the allocation toggle. The hint sits below the buy row so it never moves the buttons.
- The Sawmill sheet shows saw yield (from Lv 40).

### Tests
- New `test/v2151.py`: greedy early/mid/late simulation plus cost-balanced premium/research states (plank supply must stay sustainable), allocation modes, priority budget, smoothed and grouped warnings, the hint jump on desktop, iPhone and Pixel, and save migration.

## [2.15] — 2026-10-16

**Staff in the world**: your hired staff now walk and work in the factory scene. Tired workers take real campfire breaks.

### Scene (`js/staffworld.js`, new)
- Every hired staff member appears as an animated isometric worker in their own area:
  - lumberjacks chop trees in the forest work zones (the tree shakes and throws chips)
  - drivers direct trucks at the log yard
  - mill workers carry goods and hammer at their assigned building; engineers inspect it with a clipboard
  - forklift operators marshal at the Shipping Yard drop; dock workers carry crates round the dock to the truck bays
  - firefighters stand by at the fire station
  - unassigned mill workers and engineers wait at the log yard
- Each role has its own hard-hat and hi-vis vest colours, plus a small role marker that shows the worker's rarity. The marker keeps a readable size when you zoom out.
- Resting workers walk to the campfire and sit on tree-stump stools, with a 💤 marker. Long commutes fade out and back in, so nobody walks through a building.
- Productivity bubbles: now and then a working worker shows their real effect (e.g. "🪓 +6% chop", "🔧 −10% input"). At most 3 show at once.
- Founding foremen stay at their building as the manager, so they are drawn only once.

### Tap and find
- Tap a worker to open the Team sheet scrolled to their card. The card is highlighted, the worker gets a ring and a name tag, and the camera moves so the worker stays visible above the sheet.
- Tap the portrait on a Team card (📍) to fly the camera to that worker. For founding foremen it flies to their building. The portrait button is at least 52 px.
- Team cards show what each worker is doing: working, waiting for an assignment, tired (80%), or "☕ On a break at the campfire · back in 1m 7s".

### Gameplay: campfire breaks (`js/staffsys.js`)
- Below 15% energy a worker takes a real break: no output while resting, energy refills at 1.2/s (+10% with a Local hero on the team), and they return at 100%. A break lasts about 70 s.
- In v2.14, tired workers stayed near 15% energy and worked at 80% for good. Now a long session averages about 91% output.
- The fatigue setting and the Steady trait still turn breaks off. Wages, training, Replant (keeps staff, still resets upgrade and hire costs) and offline progress are unchanged.

### Fixes
- Building sheets threw "updateBldMgr is not defined" in v2.14, so the sheet stopped updating part-way and the fire note never showed. The sheet is restored and now shows the building's foreman card and a **Staff here** list (used/total slots, a 44 px chip per worker that opens their card, and an Assign / Team button).
- An energy of 0 no longer reads as 100 (`w.energy||100`).

### Perf
- Workers use the cached `human()` sprites. Looks are shared per role and face, so sprite keys stay stable. Stools and markers are cached sprites, and bubbles use the cached pills.
- At most 24 workers are drawn on desktop and 14 on phones. All workers are still simulated, which is cheap.
- `test/v215.py`: median frame cost with 49 staff is 5.8 ms, against 5.1 ms with none. `test/v28.py` long-session perf still passes.

### Compatibility
- v2.14 saves migrate: every worker gets `brk` and a numeric energy. Tired v2.14 workers go on their first break right away. v2.13 saves still migrate managers to founding foremen.
- `test/v213.py` and `test/v214.py` now check the `sw.js` cache version with ≥, so later releases keep passing.

### Tests
- New `test/v215.py`. It covers:
  - version, `sw.js` and the script tag
  - v2.14 and v2.13 save migration
  - every role working in its area, the poses, and the role looks
  - breaks: start, no output, a seat at the campfire, the status line, the end of the break, the return to work, the fatigue setting, the Steady trait, a long-session average and offline range
  - tap a worker → card in view and highlighted; 📍 → camera
  - the building sheet's Staff here list and fire note
  - bubbles; the draw cap and frame cost with 49 staff; one seat per worker; Replant
  - touch taps on iPhone 13 and Pixel 7, and the release snapshot

## [2.14] — 2026-10-15

**Staff system**: roles, wages, candidates, training and light fatigue. Managers become founding foremen.

### Staff (`js/staffsys.js`, new · `js/staff.js`)
- Seven roles with area effects: Lumberjack, Driver, Mill worker, Engineer, Forklift operator, Dock worker, Firefighter.
- Rotating candidate pool (3–5) with rarity, skill 1–5 and traits (Night owl, Fast learner, Steady, Local hero). Free reroll every 10 minutes.
- Wages scale with skill + rarity (not headcount). Hire cost ≈ one minute of wage. If coins run out, staff work at 50% — nobody is fired.
- Training raises skill (coins + time, offline counts) up to a soft cap of 10.
- Mill workers & engineers assign to buildings (1 slot, 2 at ★2, 3 at ★4). Mobile uses an Assign → building-list sheet.
- Light fatigue: energy drains while working, refills at the campfire; below 30% work at 80%. Settings toggle + Steady trait can disable it.
- Staff sheet tabs: **Team | Candidates | Training**, with Fire Safety kept at the top. More-menu label: "Team, hires & fire".
- Profit bar on the Team tab shows wages vs estimated staff output.

### Migration & Replant
- Existing managers become named Legendary/Epic **Foremen** (mill workers) assigned to their building. Wage waived for life. Legacy `mgr*` bonuses still apply so production does not drop.
- Replant keeps staff and training; upgrade/hire costs still reset. Fire station kept as before.
- Trophies `mgr1` / `mgr6` count hired staff including founding foremen.

### Compatibility
- v2.13 saves migrate automatically. `test/v28.py` perf and `test/v213.py` shipping/manager checks still pass.

## [2.13] — 2026-10-14

**Shipping Yard, new forest machines, staff cost rebalance.**

### Shipping (`js/shipping.js`, new)
- New Shipping Yard sheet (tap the dock, or the Shipping button): a departures board with loading bays, per-bay load bars and departure timers.
- Upgrades: Dock level (1–10, +2% export premium per level, 2 bays at Lv 4 and 3 at Lv 8), forklift count (2–6), forklift speed (5 levels), and a gantry crane (3 levels) for faster loading and bigger contract rewards.
- Forklifts are twice as fast by default (base speed 1.7 → 3.4) and get faster with upgrades.
- Export contracts to trade-map cities: accept, skip or abandon. A harbour route to the city gives +25% reward.
- Load bar and timer drawn over the docked truck. The UI is mobile-friendly, with 44 px buttons and a More-menu entry.

### Forest machines (`js/forestveh.js`, new)
- The harvester has been redrawn (articulated 8-wheel, cab, boom, felling head).
- New forwarder whose log bunk shows its load, and a new skidder.
- The log-truck crane has been redrawn.
- All machines are cached per heading, with night lights and beacons.

### Staff
- Audit: level costs grew ×3.2 per level while the benefit was linear, and Legendary managers cost ×4 for ×2 effect.
- Level cost is now ×2.2 per level. Rarity cost now matches rarity power. Seeds are needed from Lv 7 instead of Lv 6.
- Each card shows "Next level: +X% ≈ +Y/s · pays back in T".
- The Replant cost reset is unchanged.
- The full staff system (roles, wages, training, specialists) is designed in `docs/staff-system-v2.14.md` and planned for v2.14.

### Compatibility
- v2.12 saves migrate automatically (`ship` state is added). Shipping levels survive a Replant.

## [2.12] — 2026-10-14

**Builders' Yard**: construction crews that upgrade your buildings on their own.

### Gameplay (`js/builders.js`, new)
- Unlocks once 3 production buildings are built, and shows in the scene from 2. Building it costs 25K, and each of the 6 levels costs ×12 more.
- Crews in yellow trucks go out to the factory, put up scaffolding, work for a few seconds and then pay the **normal price** for the levels.
  - Per job: up to 3 levels at Lv 1, rising to 100 at Lv 6.
  - Crews: 1 at Lv 1, rising to 4 at Lv 6.
  - Job time: 18 s at Lv 1, falling to 11 s at Lv 6.
- **Plans**:
  - ⭐ Milestones: the next ×2 milestone that is cheapest to reach.
  - 🪙 Cheapest: always the cheapest next level.
  - ⚖️ Lowest level: lifts the lowest-level building first.
- **Budget**: crews never spend more than 10 / 25 / 50 / 100% of your coins at the moment they pay. Nothing is reserved until a job finishes, so buying by hand costs exactly the same.
- **Exclusions and pauses**: you can exclude single buildings or switch the yard off. Burning buildings are skipped. Crews also work offline.
- **Replant**: the yard and its settings are kept. Building levels and costs reset as before, and running jobs are dropped.
- **Perks by level**:
  - Lv 2: tower crane.
  - Lv 3: two-storey site office.
  - Lv 4: floodlight mast.
  - Lv 5: cement silo.
  - Lv 6: gold trim and the ★ flag.
- Two new trophies: **Hard Hats On** (build the yard) and **Skyline** (crews build 1,000 levels).
- On mobile the yard has a **More → Builders** entry, a jump chip and a needs-attention entry ("Builders' Yard: build affordable").

### Scene (`js/scene13.js`, new)
- The yard sits at the bottom of the lane: gravel pad, fence, portacabin, material stacks and sign. The static part is cached as one live sprite. The crane slews and is drawn every frame.
- Crew trucks drive up the lane and back out. Builders appear on scaffolding at the building they're working on.

### Tests
- New `test/v212.py`. It covers:
  - save migration from v2.11 and v2.10.1, unlock and costs
  - plans, budget, paying on completion, opt-outs, the off switch, fires and the crew cap
  - offline building and Replant
  - scene, sheet, taps on desktop, iPhone 13 and Pixel 7, and the release snapshot
- `test/v211.py` now compares versions as tuples.

## [2.11] — 2026-10-13

**Factory facelift**: the core production buildings around the plaza get real materials, level-tier evolution, and stock yards that show what you actually have stored.

### Art: buildings (`js/facade.js`, new · `js/scene4.js`)
- Shared material helpers at the quality bar set by the v2.10.1 chimneys:
  - **Plank / brick / corrugated-metal walls** with kerfs, mortar courses and rib highlights.
  - **Shingle / tile / corrugated roofs** with lit and shaded slopes, a ridge cap and denser texture; winter snow still covers them.
  - **Framed windows** (sill + muntins) that glow at night, **roller / wood doors**, soft contact shadows and a side **sign band**.
- Every plaza building (sawmill, chipper, kiln, carpentry, pellet press, paper mill, furniture factory) was redrawn with those materials.

### Level-tier evolution
Milestones are still Lv 10 / 25 / 50 / 100 / 200 / 400. From Lv 25 a building grows a lean-to wing; from Lv 50 it gains rooftop vents; from Lv 100 it adds solar panels and a flag; Lv 400 keeps the gold trim. Progress on the plaza is visible without opening a sheet.

### Art: stock yards (`js/scene7.js`)
- Side racks are steel frames with wooden shelves and a corrugated back, not empty orange crates.
- Fill is drawn as the real goods (log piles, plank stacks, chip mounds, charcoal/pellet sacks, paper reams, chair crates, branded furniture crates) and **quantised into 5 steps** (`stockStep`) so the live-sprite cache is only rebuilt when the step, level, season or "FULL" flag changes — not every frame.

### Perf
- Buildings stay on the existing live-sprite path (re-render on level-tier / season / lights / running at 8 fps). Stock yards are one live sprite per building, keyed by fill step — no per-frame wobble.
- `tools/bench.py` late-game frame cost (avg ms): day-fit 15.8→15.9, day-zoom 13.3→14.5, night-fit 19.5→20.1, night-zoom 17.5→16.7. The v2.8 long-session test stays flat (p95 &lt; 40 ms, heap stable).

### Tests
- New `test/v211.py`: version, v2.10.1 save load, milestone / stockStep thresholds, cache stability, taps on desktop + iPhone 13 + Pixel 7, release snapshot, no 404s or console errors.

## [2.10.1] — 2026-10-10

Bug-fix release: the fire station is easy to build again, and the chimneys and smoke are redrawn.

### Fixed
- **"I can't build the fire station."** The build button worked, but it was buried. Tapping the station lot (or opening Staff from More) opened the Staff sheet at the top. The **Fire Safety** block came after all 15 manager cards, about 2,800 px down on a phone, below a half-height sheet. Nothing on screen showed where the button was.
  - **Fire Safety is now the first block** in the Staff sheet. The Build/Upgrade button is on screen as soon as the sheet opens, on desktop and on phones.
  - When you can't afford it yet, the button now says **"Need 🪙 X more"** instead of just being greyed out.
  - The **needs-attention** button now lists "🚒 Fire Station: build affordable" and opens the Staff sheet at the station.
- Checked every other buildable with real touch taps on iPhone 13 and Pixel 7, and with a mouse on desktop: production buildings, Research Lab, Premium Area, Harbour, Power Plant and planters (nursery). All of them build with one tap, and none needed a fix.
- **Chimney smoke was emitted about 4× too rarely.** Buildings are redrawn in throttled live sprites (about 15 fps), but smoke emission was tied to the frame time. Emission now uses real time per chimney.
- The power plant's red aviation light sat in the middle of the flue. It now sits on the rim.

### Art: chimneys (`js/chimney.js`, new)
- One shared, high-quality chimney renderer replaces the flat boxes and plain cylinders on the sawmill, carpentry, furniture factory, chipper vent, kiln, paper mill stacks, Gift Box Atelier and power plant.
  - **Square brick/stone stacks**: lit left face, dark right face, staggered brick courses, a corbelled cap and a dark flue opening.
  - Square stacks have a **soot gradient** near the top and **lead flashing** that follows the roof slope. They are seated on the real roof surface (new `gableZ` / `roofSeat`), so they no longer float or poke through. A soft ambient-occlusion shadow sits on the roof.
  - **Round stacks** (kiln, paper mill, power plant, chipper) have a cylindrical shade, brick courses or metal bands, an optional taper, a thick rim and an elliptical dark opening. The power plant keeps its red/white aviation bands, ladder and platform ring.
  - Snow caps in winter.
- Each chimney is **pre-rendered once into an offscreen sprite** (2×/3×/4× by zoom) and stamped with `drawImage`, so rebuilding a building's cache costs one blit per chimney.

### Art: smoke
- Puffs are soft, pre-rendered **multi-lobe sprites** instead of flat discs. Each puff fades in, rises with a slowing climb, grows, wobbles, **drifts with the wind** and fades out.
- Puffs are **tinted by time of day**: darker and cooler at night. Smoke kinds keep their colour (grey, dark kiln smoke, light, steam).
- Smoke is still fully pooled, including vehicle exhaust, which used to allocate a new object per puff. The perf test stays flat.

### Tests
- New `test/v2101.py` (48 checks):
  - On desktop, iPhone 13 and Pixel 7 (real CDP touch), the fire station builds via the scene lot with the button on screen without scrolling, and via More → Staff.
  - The shortfall note shows when you can't afford it, and the attention entry is listed.
  - Every other buildable builds by tap.
  - Chimney sprites are cached with no per-frame rebuilds, and smoke stays pooled.
  - The release snapshot runs.
- `test/v210.py` accepts patch versions (≥ 2.10).
- `tools/shot_chimneys.py` makes the close-up chimney screenshots.

## [2.10] — 2026-10-12

**Biomass Power Plant**: a new late-game building in a forest clearing east of the factory. It burns part of the factory's pellets and charcoal to power every building.

### Gameplay (`js/power.js`, new)
- Unlocks once a **Pellet Press** is built. Building it costs 250K; each of the 10 levels costs ×5 more (Lv 10 ≈ 488B).
- Each level gives **+5% production to all buildings**, up to **+50% at Lv 10**. The bonus scales with how well the plant is fuelled (0–100% efficiency, smoothed over a few seconds).
- It burns 16.5% (Lv 1) to 30% (Lv 10) of the Pellet Press + Kiln output. Fuel modes: **Mix** (default, falls back on the other fuel), **Pellets** only, **Charcoal** only. An on/off switch keeps all your pellets and charcoal for selling.
- Status shows **Running / Low fuel / No fuel / Off**. Low and no fuel appear in the needs-attention list, and that entry opens the power sheet and frames the plant.
- Perks shown in the sheet: Lv 1 boiler house, turbine hall, chimney and substation; Lv 3 cooling tower; Lv 5 twin fuel silos; Lv 7 second chimney; Lv 10 gold trim and ★ flag.
- **Kept through Replant** like the fire station and harbour. Upgrade and hire costs still reset as before.
- Two new trophies: **Lights On** (build the plant) and **Grid Tycoon** (Lv 10).
- Offline earnings include the boost. Saves from v2.9 and older load with the plant unbuilt.

### Scene (`js/scene12.js`, new)
- Detailed isometric plant: brick boiler house with a "TIMBER POWER" band, ribbed steel turbine hall with a roof sign and roller door, banded chimneys with smoke, a hyperboloid cooling tower with steam, fuel silos, a fenced substation, and a power line on wooden poles with sagging wires and gold energy pulses into the factory.
- Gravel clearing and access road to the highway. Lit windows, floodlights and blinking red aviation lights at night. Before it is built, a pegged plot with a price pill shows where it will go.
- Tap the plant to open its sheet. New ⚡ quick-jump chip and a **Power** button (More menu on phones). The camera's world bounds were widened so the plant can be framed.
- The plant is a cached sprite (re-rendered only when its level, season or lights change): about 4.3 ms per frame with it on screen, same as v2.9.

### Tests
- `test/v210.py` (new): migration, unlock and costs, burn share, boost, fuel modes, no-fuel and attention, off switch, max level, trophies, offline, save, Replant, scene taps, sheet buttons, frame cost, jump framing, phone More menu, release snapshot, no 404s or console errors.
- Version checks in the tests now compare version tuples (`ver()` in `test/_server.py`), so "2.10" sorts after "2.9".
- New screenshots: `screenshot-power.png`, `screenshot-power-night.png`, `screenshot-mobile-power.png`.

## [2.9] — 2026-10-10

**Mobile-first controls**: the game is now designed for a phone in portrait first (360–430 px), with a usable landscape layout, and desktop keeps working as before.

### Camera & gestures (`js/input.js`, new)
- One **Pointer Events** layer for touch, pen and mouse (`touch-action:none` on the canvas).
- **One-finger pan with momentum**: the release velocity (last ~110 ms of the gesture) carries on with friction. Holding still before lifting gives no fling. A tap during a glide only stops it.
- **Pinch zoom anchored at the pinch midpoint**. The midpoint also pans, so two fingers can zoom and move at once. Past the zoom limits it resists and springs back on release.
- **Double-tap open ground** zooms ×2 toward that point; a second double-tap flies back out to the fit view. Taps on buildings, trees, fires and golden logs still act immediately, so rapid chopping is unaffected.
- **Rubber-band soft bounds** sized to the world (`CAM_WORLD`, limits depend on zoom and viewport). Dragging past the edge is progressively resisted and springs back.
- **Tap vs drag threshold**: 10 px for touch, 8 px for pen, 5 px for mouse. Taps longer than 650 ms count as long presses, not taps. Gesture timing uses the events' own timestamps, so a slow frame can't turn a tap into a long press.
- **Smooth eased fly-to** (`flyTo` / `flyToWorld`, cubic in-out, 320–900 ms by distance) frames targets in the visible band between the HUD and the bottom bar or open sheet. In landscape it frames them between the rail and the side sheet.
- **Generous hit areas**: when hit polygons overlap, the nearest object centre wins. A tap up to 12 screen px outside a building, office or fire-station outline still counts.
- **No accidental browser gestures**: `viewport-fit=cover`, no user scaling, fixed `html`/`body` with `overscroll-behavior:none`, and non-passive `touchmove` guard outside scrollable areas. This blocks pull-to-refresh, iOS bounce and page pinch. `gesturestart` and `dblclick` are cancelled, and text selection, the long-press callout and tap highlight are off. Safe-area insets are applied on all edges.
- Desktop: mouse drag (with momentum), wheel / trackpad-pinch zoom at the cursor, arrow keys pan, `+`/`-` zoom.

### Keeping 60 fps while panning and zooming
- **Pan-margin ground layer**: the ground is composed once with a margin around the viewport (256 css px, capped at half a chunk of world). Panning at a fixed zoom only shifts the blit. Before, every pan frame redrew all ground chunks scaled (the v2.8 limitation).
- **While zooming**, sprites and buildings missing at the new scale blit their last cached frame scaled. The ground layer is drawn scaled too. Sharp versions are rendered once the zoom settles: at most 4 building re-renders per frame, a few new sprites per frame, and new chunks only where no fallback exists.
- **Chunk cache sized to the viewport** (was a fixed 42). Wide or zoomed-out views (landscape phones) used to thrash it, re-rendering chunks every frame at ~300 ms/frame. They now stay at ~1.6 ms of JS per frame.
- `tools/panbench.py` (new): real CDP touch input on an emulated Pixel 7, late game. Frame cost includes raster flush, headless software rendering:

| gesture | v2.8 avg / p95 / max | v2.9 avg / p95 / max | frames over 16.7 ms |
|---|---|---|---|
| 4 s one-finger pan | 15.5 / 25.4 / **115** ms | 14.0 / 19.4 / **35** ms | 35 % → 19 % (with 28 % more frames rendered) |
| 3 s pinch in/out | 22.1 / 45.7 / **131** ms | 19.2 / 25.3 / **54** ms | p95 and hitches down; most pinch frames still above 16.7 ms in software raster |

### Navigation without swiping (`js/mobile.js`, new)
- **📍 Quick-jump chips**: Forest, Log Yard, Factory, Premium, Harbour, R&D, Dock. Each is a 46 px chip in a scrollable row above the bottom bar that flies the camera there. Locked areas show 🔒 and still fly to the empty plot.
- **⚠️ Needs-attention button** with a count badge. It cycles through fires, full storage, starved buildings and affordable builds/upgrades, in that order. Each tap opens the building sheet, flies the camera and shows a short tip ("⚠ Kiln: starved for Logs 2/5").
- **Auto-focus on events** (Settings toggle, on by default): new fires, golden logs and client orders fly the camera there when off screen. It never interrupts you: it is skipped for 6 s after you touch the camera, during a gesture or with a full-height sheet.
- The building sheet's **‹ › arrows** fly the camera to the next building.

### Mobile-first UI
- **Bottom bar**: 5 thumb targets on phones (Crew, Market, Orders, Upgrades, **More**), each at least 56 px tall. **More** opens a sheet of large tiles for Staff, R&D, Trophies, Replant and Settings, and shows a red dot when any of them has news. Desktop keeps the full bar.
- **Draggable bottom sheets** with **half** (~52 % of the screen) and **full** snap points. Drag the header, tap it, or use ▴/▾ to switch. A downward swipe or fast flick closes the sheet; from full it drops to half. Pulling the content down while it is scrolled to the top drags the sheet. Content scrolls natively with momentum (`touch-action:pan-y`, `overscroll-behavior:contain`) and never pans the scene or the page.
- **Compact top HUD**: coins, income and logs. Tap the numbers or ▾ to show seeds, the scene label and the weather/calendar widget.
- **Bigger text and targets** in sheets: 15 px body text, ≥44 px buttons, 44 px prev/next arrows, larger segmented controls and switches.
- **Hold-to-repeat** on Build/Upgrade, Hire (collectors and planters) and storage buttons. It starts after 420 ms, speeds up to ~20 buys per second and stops on release; the release never buys an extra one. A new **Max** button buys as many levels as you can afford and shows how many (+N).
- **Haptic feedback** via `navigator.vibrate` on taps, buys, snaps, fires and the attention button. It can be turned off in Settings.
- **Toasts** sit under the HUD, at most two at a time on phones, so they never cover the bottom controls or action buttons. The order card and daily chip moved left of the action buttons.
- **Landscape phones** (height ≤ 520 px): the bottom bar becomes a left **rail**, and sheets open as a **right side panel**. The camera frames targets between the two.

### Installable (PWA)
- `manifest.webmanifest` (fullscreen, any orientation) with icons generated from the in-game logo (`python3 tools/build_icons.py` → `assets/icon-192/512/180.png`, maskable 512).
- `sw.js`: **network-first for every request**, so a new GitHub Pages deploy shows up on the next load; the cache is only an offline fallback. It skips `releases/` snapshots and other origins. It is only registered over https and never from a release snapshot.

### Saves
- v2.8 → v2.9: new `prefs` (`autoFocus`, `haptics`, both on), kept through Replant. No gameplay or balance changes.

### Tests
- New `test/v29.py` (140 checks) on **iPhone 13** and **Pixel 7** emulation (`hasTouch`, real CDP touch events):
  - touch: pan with momentum and friction, no fling after holding still, rubber band and spring-back, pinch anchored at the midpoint (0 px drift) with spring-back at the limit, double-tap zoom in/out, tap vs 7 px wobble vs drag, generous hit area
  - navigation: quick-jump chips, needs-attention cycling, ‹ › framing, auto-focus on/off/after-touch
  - sheets: half→full→half→closed by drag, header tap, content scroll not moving the camera or page, pull-down at the top
  - no page scroll or browser zoom; hold-to-repeat (one tap = one level, hold = many, stops on release); Buy max; haptics on/off; toasts clear of the controls
  - pan render path (ground layer reused, sprite caches hit); landscape rail and side sheet; desktop mouse, wheel, click and keys; v2.8 → v2.9 save migration; PWA files; no 404s or console errors
- Updated for the new phone layout: v23 (weather widget lives in the expanded HUD), v24/v25/v26 (5 bottom buttons + More instead of 8–9 squeezed ones), v20 (chunk-cache bound follows the viewport). v28 version checks are now forward-compatible.
- Screenshots: `screenshot-mobile.png`, `screenshot-mobile-sheet.png`, `screenshot-mobile-jump.png`, `screenshot-mobile-landscape.png` (made by `python3 test/shot_mobile.py`) and a refreshed `screenshot.png`.

## [2.8] — 2026-10-10

**Performance & assets**: no more stutter in long sessions, a multi-file project layout, sprite caching and an art pass.

### Profiling (what was wrong)
Measured with Playwright + CDP (`tools/profile.py`): a late-game save (40 min of greedy bot play) fast-forwarded for **2.5 game hours** with the balance bot (24 game-s per real s, Crew/Market/Orders/… sheets opening and closing) while the scene rendered in real time. Every ~12 s: frame cost incl. raster flush, post-GC heap, DOM nodes, listeners, scene/save array sizes, save size/time. GC pauses came from CDP tracing windows at the start and end, plus a heap-snapshot constructor diff.
- **Root cause of the stutter: a memory leak in `shade()`.** The colour-shade cache was keyed by the raw float factor. Animated faces (vehicles, people, building parts) pass a new float every frame, so the cache grew by **~1,000 strings per second, without bound**. The heap snapshot diff: +866K strings / +34 MB in 7 minutes. Post-GC heap went 11 → 68 MB, and the longest GC pause tripled (9 → 27 ms). Over a 1–2 hour real session that means hundreds of MB and ever-longer GC hitches.
  Side bug: `rgb()` inputs came out as `rgb(NaN,…)` and were silently dropped.
- **Frame cost was dominated by rasterising vector paths every frame** (~70 % of main-thread time showed up as raster, not JS): ~50 people, ~90 trees, all buildings and vehicles were redrawn path by path at 60 fps. Scaled or sub-pixel `drawImage` was ~7× slower than integer-aligned blits (micro-benchmarked).
- Not the cause (measured): save size (8.5 KB, 0.1 ms stringify), event/order/trade arrays (all capped), particles/smoke (capped), DOM listeners (stable), HUD DOM updates (< 0.3 ms per render).
- Also found: **opening the Market sheet after buying Steel Spades crashed** (`baseUpgPrice` stub lacked `plantT`). Fixed.

### Before → after (same 2.5-game-hour session, headless Chromium, 1280×800, software raster)
| metric | v2.7 | v2.8 |
|---|---|---|
| post-GC heap, start → end | 11.2 → **68.0 MB** (growing ~8 MB per real minute) | 8.9 → **10.6 MB** (flat) |
| longest GC pause (8 s trace, end of session) | 26.9 ms | 11.1 ms |
| major GC time (8 s trace, end) | 27 ms | 11 ms |
| frame cost incl. raster, avg (first → last third) | 29.7 → 27.2 ms | 20.1 → 19.9 ms |
| frame cost p95 | 34.3 → 30.0 ms | 24.8 → 24.6 ms |

Steady-scene benchmark (`tools/bench.py`, late game, no sheets open): day/fit **22.7 → 13.2 ms**, day/zoomed **17.8 → 11.9 ms**, night/fit **26.2 → 17.5 ms**, night/zoomed **23.2 → 15.1 ms** per frame, i.e. ~1.7× faster.

### Changed: project layout (no longer a single HTML file)
- `index.html`: slim shell (markup only). `css/style.css`: all styles. `js/*.js`: the game as **ordered classic scripts** sharing one global scope, no bundler. Load order is the `<script>` list in `index.html`: logic → ui → systems → `scene1.js` → `sprites.js` → `scene2…11.js` → `main.js`.
- `assets/atlas-trees.png` + `.json`: pre-rendered 2× tree atlas (484 frames: 5 tree tiers × 4 seasons × 11 colour variants, growth stages, stumps). It is built by `python3 tools/build_assets.py`, which runs the game's own `drawTreeRaw` in headless Chromium and packs the frames. The atlas is optional at runtime (`?noatlas` disables it).
- **Releases**: `python3 tools/release.py` copies a full playable snapshot into `releases/v<VERSION>/` and regenerates `versions.html` (newest first). Single-file releases v1.0–v2.7 stay as they are. `lumber-idle.html` now redirects to `index.html`.
- Tests load `index.html` over a local HTTP server (`test/_server.py`, started automatically on a free port). Migration tests open the old single-file releases on the same origin.
- `src/` and `src/build.sh` are gone: edit `js/`, `css/` and `index.html` directly.

### Performance
- `shade()` cache: factors quantised to 1/128 and stored in a bounded `Map`. It parses `#rgb`, `#rrggbb` and `rgb()`.
- **Sprite cache** (`js/sprites.js`): people (pose × 12-frame walk cycle × facing × cargo), trees/saplings/stumps, vehicles (64 headings × bounce/load/doors; exhaust points re-based) and cargo icons are rendered once at the exact device scale. They are then blitted unscaled on whole pixels. LRU with a 20 MP budget, canvas pool, OffscreenCanvas, and at most 24 new sprites per frame (direct drawing while zooming).
- **Live building sprites**: each building is cached in its own canvas and re-rendered at 15 fps while running (3 fps idle), or immediately on level/season/weather/zoom change. Window-light quads are replayed and emitters get the skipped dt, so smoke/particle rates are unchanged.
- **Static ground layer**: with a still camera the visible ground is composed once into a screen-sized layer (invalidated on camera move or chunk re-render). The camera snaps when its easing is below 0.01 px.
- **Light map** at 0.4× resolution, rebuilt every other frame, upscaled once, then multiplied with an unscaled blit.
- Labels/pills cached as bitmaps. Particles and smoke pooled with in-place compaction (no per-frame arrays). Floats capped at 60. Lamps culled off-screen.
- HUD/DOM updates throttled to ~4 Hz, with dirty checks (forest card). Autosave every 30 s plus on tab hide/pagehide (was 10 s).
- **Hidden tabs do no simulation work**. On return the elapsed time is caught up through the offline simulation.

### Art pass (worst-looking assets, redrawn)
1. **Broadleaf trees**: dark outline, shaded/lit leaf clusters, highlight clusters, leaf texture, visible branches, bark-shaded trunk with root flare.
2. **Conifers**: scalloped needle tiers with outline, shadow side, underside band, needle strokes, layered snow caps in winter.
3. **Stumps**: outlined, with root flare, bark ridges, growth rings and a crack. **Saplings**: mulch ring and outlined canopy.
4. **Helicopter**: shaded rounded fuselage, glass cockpit with glare, tapered tail boom with fin and tail rotor, skids, twin-blade rotor disc, strapped log bundle.
5. **Drone**: shaded body, outlined arms, motion-blurred rotors, camera gimbal.
6. **Cargo icons** (conveyors, pallets): small outlined isometric objects (log bundle with end grain, plank stack, chip heap, chair, labelled crates) instead of flat rectangles.
7. **Street lamps**: cast-iron post with base, curved arm and glass lantern.

Screenshots: `screenshot-assets-before.png`, `screenshot-assets-after.png`, `screenshot-assets-compare.png` (side by side), refreshed `screenshot.png`.

### Tests
- New `test/v28.py`: layout/no-404 checks, v2.7 → v2.8 save migration, atlas, sprite-cache hit rate and budget, bounded shade cache, particle caps, 4 Hz HUD, hidden-tab pause + catch-up + save on hide, release snapshot, and a **long-session perf test**. The perf test fast-forwards ~2 game hours (default `V28_LONG_SEC=300` ≈ 2 game hours) and asserts frame cost stays flat and the post-GC heap does not grow.
- Fixed two timing races in `functional.py` / `v27.py` (now read values in one evaluate).

## [2.7] — 2026-10-09

**Planting crew**: the forest is now a resource. Loggers use up grown trees, and you hire planters to put saplings back on the stumps.

### Added
- **Forest stock**: the logging forest has a fixed number of plots, each holding a grown tree, a young tree, a sapling or a stump. Every collector fells grown trees in proportion to its count (lumberjacks least, helicopters most). Manual chopping takes a little too.
  - Full log output while at least ~10 s of felling stands grown. Below that, output falls with the stock. At 0 only what matures gets cut, plus a very slow natural regrowth (a small trickle).
  - Growth: sapling → young → grown (~30 s + ~40 s at base). **Spring ×1.5, summer ×1.1, autumn ×0.85, winter ×0.6.**
- **Planting crew** (new section in the Crew sheet, own cost scaling ×1.15):
  🧑‍🌾 **Planter** (0.1 saplings/s, 🪙60; **the first one is free**), 👩‍🌾 **Planting Team** (0.8/s, 🪙15K), 🏡 **Tree Nursery** greenhouse (6/s, 🪙1.5M), 🛸 **Seed Drone** (45/s, 🪙120M).
  Each hire also adds forest land (+90 plots per sapling/s), which is planted straight away.
- **Upgrades**: ⛏️ Steel Spades (Planters & Teams ×2), 🌾 Fertilizer (growth +50 %), 🌲 Elite Saplings (+50 % logs per tree), 💧 Drip Irrigation (growth +50 %).
- **Research**: 🧬 Tree Genetics (after the Experimental Lab): saplings grow 30 % faster and each tree yields +20 % logs.
- **Forest HUD chip**: cover bar plus the grown-tree count. It turns amber when thinning and pulses red when depleted. Tapping it opens Crew.
  A forest card in the Crew sheet shows the grown / young / sapling / stump bar, felling vs planting rates, the growth multiplier with the season, and log output %.
- **Depletion warnings**: a toast and an in-world bubble say "Forest depleted, hire planters!". The Crew button gets a dot when you can afford a planter.
- **Scene**: the logging zones mirror the stock. Felled trees stay as stumps until planted.
  Planters (varied looks, sapling bag) walk to a stump, **dig** with a spade (dirt flies), set the sapling, **water** it and move on. Team members wear orange/yellow vests.
  Saplings grow in place through visible stages. The **Tree Nursery** greenhouse has glass panels, white mullions, benches of seedlings, seed beds, a gardener, and a warm glow at night.
  **Seed drones** circle over the forest dropping seed pods. Entity caps: ≤ 2 planters + 4 team members + 1 gardener, ≤ 2 drones.
- Trophies: 🌱 **Green Thumb** (plant 1,000 saplings), 🌳 **Reforestation** (plant 100,000).
- `test/v27.py` (60+ checks). Screenshots: `screenshot-planters.png`, `screenshot-depleted.png`.

### Changed
- Save version 2.7. **v2.6 saves migrate with a full forest** and a free planting crew sized to cover the loggers they already own, so nobody loads into a depleted forest.
- **Replant** resets the forest to full and the crew to one free planter. Lifetime saplings planted (trophies) are kept.
- Offline progress simulates felling, planting and growth. The welcome-back card reports saplings planted and forest cover.
- Balance bot buys planters when depletion looms. Over 10 one-hour runs it stays within roughly ±15 % of v2.6 at most checkpoints (see README / report).
- The old single cosmetic planter is replaced by the real planting crew.
- Mobile: compact forest chip. Golden logs now spawn below the HUD sub-bar.

## [2.6] — 2026-10-09

**Daily contracts** — three local-day jobs at the new Contract Office, with streaks, a courier van and an Orders tab.

### Added
- **Daily contracts**: once the Sawmill is running and you have earned ~🪙500, each local calendar day offers **exactly 3 contracts** (Easy / Standard / Hard).
  Deliver amount A of resource R within duration D for coin rewards (Hard ones can also grant a Seed or a short VIP Rush).
  Amounts and rewards scale from current production (same idea as client orders). Mix of common goods plus premium/tech goods when you make them.
- **Up to 2 concurrent** active contracts. Declining frees that day's slot with **no replacement**.
- **Priority fill**: active dailies take surplus plus ≥65 % of that item's output; **Deliver from storage** fills the rest.
- **Streak**: consecutive local days with ≥1 complete. Bonuses while the streak is active: day 3 → +8 %, day 7 → +15 %, day 14 → +25 % contract rewards.
  A single timeout does not break the streak; ending a day with zero completes does.
- **Contract Office / Notice Board** between the Furniture Factory and the Shipping dock: wooden porch, cork board with fluttering papers, night lamp, winter snow on the roof. Tap it to open the Daily tab.
- On complete: toast + confetti and a realistic **courier van** (box truck) loads at the office then drives onto the highway off-screen.
- Orders sheet tabs: **📅 Daily | 📋 Clients**. Defaults to Daily when new offers await. Streak badge, progress cards, history. Notification dot on Orders when a daily offer is waiting. Optional HUD chip while a daily is active.
- Trophies: On the Clock, Three-Day Grind, Week Warrior, Contract Ace.
- `test/v26.py` (60 checks). Screenshots: `screenshot-daily.png`, `screenshot-daily-office.png`, `screenshot-mobile-daily.png`.

### Changed
- Save version 2.6. v2.5 saves migrate automatically: daily state starts empty; everything else is kept.
- **Replant** keeps streak / best streak / total completes; clears today's offers and actives.
- Offline: contracts keep filling from production and timers advance with the existing offline cap (no unfair extra expiry).

### Fixed
- (none required beyond migration init)

## [2.5] — 2026-10-08

A **Research Lab** turns paper into Research Points for a 14-node **research tree**. A **harbour and rail station** on the river ships your goods to six cities on a **trade map**.

### Added
- **Research Lab** on a new **R&D campus** north-east of the yard. It opens once you own a Paper Mill.
  The lab burns paper and makes **Research Points** (RP): +0.015 RP/s per unit of lab speed, more with level, milestones and research.
- **Research tree** with 14 nodes in 6 tiers:
  Wood Science (lab +25 % RP); Carbide Blades, Pulp Chemistry, Steam Bending (+15 % for their buildings);
  Pine Tar Glue (kilns also distil glue); Market Research (all prices +5 %); Kiln Science (kiln & pellets +15 %, fire risk −30 %);
  Trade Logistics (trade payouts +20 %, trips 20 % faster); Automation (all buildings +10 %, costs Seeds); Lab Robotics (lab +50 % RP);
  Masterworks (plywood, toys, boats & luxury goods +25 %, costs Seeds).
  Each node has prerequisites, an RP cost and a detail card with time-to-afford.
- **Three tech buildings** unlocked by research:
  **Plywood Mill** (planks + glue → plywood), **Toy Workshop** (plywood + paper → wooden toys), and **Boat Yard** at the harbour (plywood + planks + glue → wooden boats).
  The Boat Yard has a boat on its slipway under a gantry crane. New goods: Pine Tar Glue, Plywood, Wooden Toys, Wooden Boats.
- **Harbour & Rail Station** (5 levels) on the river by the highway. It has a quay, container cranes, a rail platform and a harbour office.
  Levels add ships (1 → 3) and trains (1 → 2) and bigger holds.
- **Trade map** (🌍 Trade tab): a stylised world map with our mill at Bartın. You can open routes to Istanbul and Hamburg (rail) and to Rotterdam, Dubai, New York and Tokyo (sea).
  Each city pays its own multiplier per good (likes ×1.2–1.7), and demand drifts every 45 s.
  Random **demand spikes** pay ×2 for 2½ min. Tap a good to load the next free ship or train.
  It collects up to 80 % of that good's production until full (or tap **Depart**), then sails and pays on arrival.
  **Auto-repeat** (on by default, toggle in the Trade tab) reloads returning vessels with the same cargo, so trade also runs while you are away.
- Ships and trains **move in the scene**. Ships berth at the quay and steer out to the far fairway when they leave, and trains load at the platform and run along the rail line.
  A ribbon over the harbour shows every vessel's progress. The campus and harbour get street lamps at night, and roofs take snow in winter.
- **R&D button** (🧪) in the bottom bar. It appears once the lab or harbour is available and opens a **Research & Trade** sheet with both tabs.
  A dot shows when a node is affordable or a spike is live.
- Trophies: Eureka!, Think Tank, Bon Voyage, Global Brand.
- `test/v25.py` (86 checks). New screenshots: `screenshot-research.png`, `screenshot-trade.png`, `screenshot-harbour.png`, `screenshot-campus.png`, `screenshot-mobile-research.png`.

### Changed
- Save version 2.5. v2.4 saves migrate automatically: research, RP and trade start empty, tech buildings start unbuilt, and everything else is kept.
- **Replant** keeps research, unspent RP, the harbour level, opened routes and trade stats. Tech buildings reset like the other buildings, and vessels at sea are cleared.
- The camera fit widens to frame the harbour once it is built.
- On landscape screens the R&D sheet can grow to 76 % of the height so the whole tree fits. The bottom bar tightens when the 9th button appears.
- Balance: v2.5 earns ≈ +30 % at 1 h vs v2.4 and is slightly behind at 20 min while the lab pays off (12 seeded bot runs).
  With research and trade unused it is within noise of v2.4.
- Tests: the v2.3 weather-roll check now samples two in-game years instead of one (it was flaky), and the v2.4 bottom-bar check accepts the 9th button.

## [2.4] — 2026-10-08

**Managers** run your buildings and **fires** break out now and then. Tap them out, or build a **fire station** whose red truck answers every call.

### Added
- **12 unique managers**, one per building, each with a hand-drawn SVG portrait, a rarity (Common/Rare/Epic/Legendary) and a special skill:
  Emre Yıldız (Sawmill, Pace Setter), Sofia Rossi (Chipper, Stock Master), Mert Demir (Kiln, Fire Marshal), Elif Kaya (Carpentry, Lucky Batch),
  Kwame Mensah (Pellets, Lean Line), Yuki Tanaka (Paper, Pace Setter), Defne Aydın (Furniture, Lucky Batch), Lucas Moreau (Atelier, Lean Line), Zeynep Çelik (Parquet, Stock Master),
  Priya Sharma (Stationer, Client Charmer), Can Öztürk (Cabinetry, Pace Setter) and Isabella García (Showroom, Lucky Batch).
  Skills: faster production, chance to double each batch, lower input use, bigger storage, better order rewards, fire safety.
  Every manager also adds +3…12 % speed. Managers are hired with coins, levelled 1→10 with coins (levels 6–10 also cost Seeds).
  No random rolls. They keep working offline and stay through Replant.
- **Staff panel** (new 👔 Staff button): manager cards with portrait, rarity, skill and hire/level button, plus the fire-safety block.
  The building sheet shows that building's manager, and a fire note while it burns.
- Managers **walk around their building** in the scene in a suit or a coloured safety vest with a rarity diamond above them.
  Lucky Batch managers pop a "×2" over the building when it triggers.
- **Fires**: occasional fires (kiln ≈3× and pellet press ≈2× more likely; premium buildings never burn, no fires in the first 5 min, offline, or within 2 min of the last one).
  A burning building shows flames, glow, smoke and embers and pauses. **Tap the flames 12×** for a hero bonus (≈30 s of income).
  Unattended, a fire burns out after 60 s with no permanent loss.
- **Fire Station** (5 levels) in the empty yard corner next to the Log Yard: a red truck with a flashing light bar drives to the fire,
  firefighters hop out and spray water arcs, then the truck backs into its bay. Each level: −10 % fire risk, faster dispatch, stronger spray.
  New upgrades **Smoke Detectors** (−25 % risk) and **Sprinkler System** (−35 %). Trophies: Firefighter, Fire Brigade, First Hire, Management Team.
- `test/v24.py` (69 checks). New screenshots: `screenshot-fire.png`, `screenshot-fire-night.png`, `screenshot-managers.png`, `screenshot-mobile-staff.png`.

### Changed
- Save version 2.4. v2.3 saves migrate automatically (managers/station/fire state initialised, everything else kept).
- Balance bot now checks trophies every simulated second, as the real game loop does. Earlier bot runs undercounted trophy bonuses.
  v2.4 with managers earns ≈ +23 % at 1 h vs v2.3 (8 seeded runs). Without managers it is within noise of v2.3.

## [2.3] — 2026-10-08

The world now lives: a **day/night cycle**, **four seasons** and **weather**, each with gameplay effects.

### Added
- **Day/night cycle** (7 min per in-game day). A half-resolution light map is multiplied over the iso scene:
  warm morning, white midday, golden hour, orange dusk and a moonlit blue night that stays readable (≈55 % of daytime brightness).
  After dusk every window lights up, street lamps and the premium area's gold lamps cast light pools, building door lamps,
  the kiln furnace and the campfire flicker, trucks/vans/forklifts drive with headlight beams and red taillights (brighter when braking),
  the premium showroom glass glows, and a starry sky band with a moon appears at the top of the screen.
- **Seasons** (3 in-game days each, a full year is 84 min), with ground, trees and roofs redrawn per season:
  spring cherry-blossom trees, blossoming bushes and petals drifting; lush summer; autumn golden larches, orange/red
  broadleaves, yellowed grass, fallen leaves and leaves blowing across the screen; winter snow on the ground, roofs,
  box tops, bushes and snow-capped trees.
- **Weather events** rolled per season: rain (streaks, splashes, puddles with ripples that dry slowly, overcast tint, headlights on),
  snowfall (winter only), sunny spells (soft sunbeams) and wind (wind streaks, swaying trees, more leaves). Weather is announced with a toast.
- **Gameplay effects**: spring collectors +10 % and stumps regrow ~2× faster; summer buildings +8 %; autumn chairs, furniture,
  cabinets & luxury furniture +25 %; winter charcoal & pellets +35 %, gift boxes +20 %. Rain collectors & chopping −15 %,
  sunny +15 %, snowfall collectors −10 % but charcoal & pellets +15 %, wind kiln +20 %.
- **Season · weather · clock widget** in the top HUD (day/night dial, season & day, weather with its current effect, clock);
  tap it for a season calendar with all effects and the time until the next season.
- `test/v23.py` (43 checks) and new screenshots: `screenshot-night.png`, `screenshot-winter.png`, `screenshot-autumn.png`,
  `screenshot-rain.png`, `screenshot-mobile-night.png`.

### Changed
- The Cold Snap event no longer rolls in summer.
- `test/shot.py` pins the world clock and weather for every shot so screenshots are deterministic; `test/balance.py` accepts a `URL` override.
- Balance: the bot reaches ≈ +13 % lifetime earnings after 1 h compared with v2.2 (seasonal boosts outweigh rain/snow), so progression stays in range.

### Compatibility
- v2.2 saves migrate automatically: the world clock starts at 07:12 on day 1 of spring with fair weather; everything else is kept.
- The calendar keeps running through Replant and while offline.

## [2.2] — 2026-10-08

Three new systems: a **Premium Factory Area**, **premium client orders** and **upgradable stock areas**.

### Added
- **Premium Factory Area**: a fenced compound east of the main yard, between the factory and the highway.
  - Its plot shows from 500K earned and opens for **2M coins**. While locked it shows a "COMING SOON" board.
  - **Showroom levels 2–5** cost 2M × 12^level; each one adds **+25 % to premium prices**.
  - Look: dark walnut buildings with gold cornices, lit glass storefronts with goods inside, kind-specific roof details,
    lamps, planters, and a "TIMBER CO. RESERVE" gate arch.
  - It has its own **RESERVE dock** where black-and-gold premium trucks reverse in, load and leave by their own lane.
    A premium forklift and staff work inside.
  - Main-factory goods visibly travel in on an **elevated overhead conveyor**. A lift tower carries them over the
    carpentry line and they come down to a receiving table.
- **5 luxury workshops** fed only by main-factory products:

  | Workshop | Inputs | Output (price) |
  |---|---|---|
  | Gift Box Atelier | charcoal + pellets | Grill Gift Boxes (230) |
  | Parquet Workshop | planks + charcoal | Artisan Flooring (180) |
  | Stationery House | paper | Premium Stationery (380) |
  | Cabinet Studio | chairs + planks | Designer Cabinets (380) |
  | Luxury Showroom | furniture + planks | Luxury Furniture (1,900) |

  They share the main buildings' levels, milestones and stars, and have a Premium sheet that lists them.
- **Client orders**:
  - Clients start calling once you've earned 250 coins and the Sawmill runs, then every 3–5 minutes.
  - Each offer arrives with an **animated order card**, a red dot on the new **Orders** bottom-bar button, and a client
    **limo that drives up to the premium gate**. The client steps out under a "New order!" bubble.
  - An offer can be accepted or declined within 75 s. You then get **3, 4 or 5 minutes** to deliver.
  - The amount scales with your current output: 25–40 % of what you make over that time.
  - An accepted order is a priority contract. It takes the surplus plus **at least 70 %** of the item's output, and any
    stockpiled stock goes in right away. "Deliver from storage" also hands over the downstream buffer.
  - **Reward**: the larger of 1.8× the goods' sale value or 25 % of your income over the time limit, ×1.25 for premium
    goods. There's a chance of a bonus: **VIP Rush** (all prices ×2 for 45 s) or **+1 Seed** (premium orders, after 10M earned).
  - Orders use main-factory goods early and mostly premium goods once you have them.
  - Delivery celebration: confetti, toast, coin burst, and the client leaving happy. A missed order counts in the order
    book but has no penalty.
  - The Orders panel shows the live offer or progress, an order book (completed / missed / history) and a shortcut to
    the Premium area.
- **Stock areas**: every building now has visible stockpiles on its lot (premium ones in front of the workshop).
  - The **input pallet** empties when the building is short of inputs, and the **output rack** fills with crates of the
    real product.
  - Higher levels add racking (Lv 2), a canopy (Lv 4) and gold trim (Lv 6).
  - **Capacity** is the building's output for 60 s × 2^level, pooled per product.
  - When the output stockpile is full, the building **pauses**. A red "⛔ FULL" pill shows over it, a "FULL" sign on
    the rack, and "Storage FULL" in its sheet.
  - **Upgrades (Lv 1–8)** are in the building sheet. Each costs base cost × 5 × 5^level and doubles capacity, and each
    level adds **+5 % loading speed**.
  - A **Keep stock** toggle turns auto-sell off for that product so stock builds up for orders.
- 3 new trophies: *Order Up!*, *Trusted Supplier*, *Haute Bois*.
- New `test/v22.py` (51 checks). `test/bot.js` now buys the premium area and stock upgrades and accepts orders.
  Screenshots `screenshot-premium.png`, `screenshot-order.png` and `screenshot-storage.png`.

### Changed
- The desktop camera framing is wider so the premium compound fits. On mobile, opening the Premium sheet pans to it.
- On mobile the order card sits above the bottom bar, so toasts never cover it, and it hides while a sheet is open.
- Shortage badges: a mild shortage (≥70 % running) is now a small calm amber "!". The bouncing red alert is only for
  real starvation.
- Dock trucks, premium trucks and the client limo keep a gap from each other in the shared highway lane.
- Balance: with default settings (auto-sell on) the early game never hits FULL. Orders, the premium area and storage
  together make the 30-minute bot run about 2–5× faster than v2.1, depending on which orders come up.

### Compatibility
- v2.1 saves (and older ones) migrate automatically. New fields start empty: premium area locked, stock areas Lv 0,
  no orders yet, premium workshops at 0, auto-sell on for premium goods.
- Offline progress: stockpiles fill to their caps and stop. No new clients call while you're away, but an accepted order
  keeps collecting and can complete (VIP Rush isn't granted offline) or expire.

## [2.1] — 2026-10-08

Feedback addressed: *"the trucks are really bad"* and *"I want realistic people in the forest"*.

### Added
- **Real iso 3D vehicle kit** (`VF`/`vbox`/`vwheel`/`vlog`): every vehicle is now a small 3D model drawn from oriented
  boxes, so it's correct at *any* heading, including smooth turns at corners (it's no longer a flat rotated sprite).
  Visible faces are chosen by normal, faces are shaded, wheels are dark ellipses with hubcaps on the visible side,
  and footprints have a soft two-layer shadow.
- **Log trucks**: a cab with hood, grille, headlights, windshield, side windows, mirrors, roof marker lights and a chrome
  exhaust stack; a ladder headboard, stakes and a 3-2-1 pyramid of round-ended logs. They drive the dirt road,
  brake to a stop beside the log yard, and unload log by log with their own **knuckle-boom crane**
  (the grapple lifts each log off). Then they turn round in a turnaround bulb and drive out. Trucks keep a following
  distance by route progress.
- **Shipping trucks**: a box trailer with a company stripe, ribs and a "TIMBER CO." wordmark (never mirrored), plus five
  liveries. They drive the highway, wait in a queue on the road, and **reverse into the dock bay** on an arc. The rear doors swing open
  so crates are visible inside, and a dock hand carries crates from the platform. A loading bar fills, then the truck pulls out
  with a coin pop.
- Accelerating and braking (brake lights), a slight suspension bounce, and exhaust puffs that scale with throttle.
- **Forklifts** with a seated driver, overhead guard, mast, forks and pallet; the **harvester** is a 6-wheel model with a boom.
- **Realistic people** (`human()`): proportioned figures with a head about 1/7.5 of their height, varied skin tones and hair, men and women,
  hard hats or caps, plaid or hi-vis shirts, arms, legs and boots, plus a walk cycle. Poses: two-handed axe swing (wind-up, strike,
  chips, recoil), chainsaw with vibration and sawdust, log on the shoulder, crate carry, plant, sit, drink,
  wipe brow, look around, clipboard and point.
- **Forest crew AI**: lumberjacks pick a tree and walk to a work spot facing the camera. They chop or saw, the tree **falls in
  the cut direction** with a "Timber!" callout, they buck it, carry the log to a **landing pile** that visibly
  grows, and rest. Stumps stay until regrowth.
- Other forest roles: a **foreman** with a clipboard who paces and points, a **planter** who plants saplings at stumps
  that grow back, and a **tea break** with two people on a log bench and one standing by a campfire with a kettle. Caps are 8 axe + 5 chainsaw crew.
  A 2-person starter crew is always working, so the forest is alive from the first second.
- Yard workers use the same human figure.
- Test helpers `TT.forestPeople()`, `TT.vehicles()` and `TT.LANDINGS`; new `test/v21.py` (28 checks).
- Screenshots `screenshot-forest.png` and `screenshot-trucks.png`.

### Changed
- People are about 15% larger. The default camera now shows the forest band, with a crew working on load on desktop and mobile.
- Removed a lamp post that stood in the log-truck turnaround.

### Compatibility
- v2.0 (and older) saves load unchanged; the version is bumped to 2.1.

## [2.0] — 2026-10-08

> **Visual direction (read this before future releases):** from v2.0 the game is *scene-first* — a full-screen,
> Lumber Inc.-style **isometric 2.5D factory** drawn entirely in code on a canvas. The old 3-column card layout is gone
> for good. New features should show up *in the world* (a building, vehicle, worker, prop or effect on the iso map) and
> only use the bottom sheets for numbers and buttons. Keep the cozy palette (warm earth yard, grass, cream/brown UI),
> tile-aligned ground (no screen-aligned rectangles), shaded 3-face boxes for anything solid, and no external
> images, fonts or CDNs. `lumber-idle.html` is a build artifact: edit `src/*` and run `src/build.sh`.

### Added
- **Isometric factory world** filling the whole viewport (desktop and mobile portrait): diamond-tile grass, a raised
  tile-aligned packed-earth factory yard, a paved production lane with curbs and lamps, concrete pads per lot, a dirt log
  road and an asphalt highway past the shipping dock; depth-sorted (painter's algorithm) objects, soft shadows, drifting
  cloud shadows and a vignette
- **Every building on its own lot** as a shaded 3D model: Sawmill (red gable, spinning saw), Wood Chipper (hopper and fan),
  Charcoal Kiln (brick, glowing arches, tall chimney), Carpentry (timber-frame), Pellet Press (silo), Paper Mill
  (sawtooth roof, turning rollers), Furniture Factory (signage). Buildings grow and gain windows, a cupola, a flag
  and gold trim at milestones; smoke rises from chimneys while running
- Conveyors with moving belts and visible goods run from each building to the lane; yard workers carry the right
  inputs, forklifts haul finished goods to the **shipping dock**, and box trucks back in, load and drive off when goods sell
  (with a big coin pop)
- Forest crews in the world: lumberjacks chopping (tree shake, fall, stump, regrow), chainsaw crews, log trucks on the
  dirt road, harvesters working a stump clearing, drones and a sky-crane helicopter; tree look follows your wood tier
- Unbuilt lots show a dashed construction plot with brambles or cones and a price/“Earn X” tag; an affordable lot glows
  and is built with a single tap (with a build "poof")
- Status in the world: red **!** bubbles over starved buildings, **zzz** and dimming when switched off, level pills with
  milestone stars, milestone star flashes, floating +coin numbers over the dock
- **Tap anything:** a building opens its bottom-sheet card (level, rate, inputs → outputs, milestone stars, status,
  ×1/×10/Max upgrade, on/off, prev/next); the log yard opens Crew, the dock opens Market; tapping the forest chops
  with an axe swing and wood-chip particles. Hit-testing uses the real iso building outlines
- **Camera:** drag to pan, mouse wheel / pinch to zoom (clamped), auto-fit on load, "Fit factory" in Settings; the camera
  slides the selected building above the open sheet
- Slim top bar (coins, income/s, logs/s, Seeds, version badge, mute) and a compact bottom bar (Crew, Market, Upgrades,
  Trophies, Replant, Settings) with notification dots; all panels are bottom sheets
- `src/` with the source parts and `src/build.sh`; `test/v20.py` covering v1.3 save migration, viewport coverage,
  hit-testing of all 7 lots + yard + dock, sheet focus, build-by-tap, pan/zoom bounds, entity caps, pause-when-hidden,
  golden logs in the scene and mobile touch

### Changed
- Whole UI rebuilt around the scene; trophies, market, upgrades, prestige and settings moved into bottom sheets
- `test/functional.py`, `v12.py`, `v13.py` and `shot.py` rewritten for the scene UI; release screenshots:
  `screenshot.png` (desktop mid-game), `screenshot-mobile.png`, `screenshot-sheet.png`, `screenshot-early.png`

### Performance
- requestAnimationFrame loop with DPR-aware canvas; static ground (tiles, roads, static trees) is cached in 512px
  offscreen chunks per zoom level (LRU, bounded); particles and entities are capped; rendering pauses while the tab is hidden

### Fixed / Compatibility
- v1.x saves (v1.0–v1.3) load and migrate; all systems (collectors, chain logic, market/auto-sell, upgrades, tree tiers,
  Seeds prestige, events, golden logs, trophies, milestones, yard workers, offline progress, autosave, SFX) are unchanged

## [1.3] — 2026-10-08

### Added
- **Building milestones** ⭐: at levels 10, 25, 50, 100, 200 and 400 every building doubles its speed (×2 per star, stacking)
- Milestone row on each building card: lit stars, a gold progress bar to the next milestone, and the current speed multiplier
- Milestone celebration: toast, card glow pulse, confetti and a spinning gold star with "×2 speed!" over the building in the scene
- **Yard workers** 👷 (Lumber Inc. style): hard-hat workers in colour-coded vests walk a dirt yard in front of the factory row, carrying logs from a new log pile at the forest edge, planks from the Sawmill, chips from the Chipper and chairs from the Carpentry to the buildings that need them, then walk back empty
- Each building has 1 yard worker plus 1 per milestone (max 5); they slow down when the building is starved and nap ("z") when it is switched off
- Log pile at the forest edge grows with your log stock; delivery pops when cargo is dropped off
- Scene level badges show milestone stars (e.g. `L45 ★★`)
- 3 new trophies: Milestone!, Star Factory (10 stars) and Centurion (any building Lv 100) — 32 in total
- Company stats show milestone stars
- `test/v13.py` covering milestones, yard workers, v1.2 save migration and mobile

### Changed
- Version bumped to `v1.3`; release screenshots show the Buildings tab with milestones

### Fixed / Compatibility
- v1.2 saves load cleanly; milestones come from existing building levels, so older empires get their stars (and the new trophies) straight away

### Next ideas
- ~~Research tree / skill points spent on specialisations~~ → research tree shipped in [2.5], line specialisations in [2.17]
- ~~Daily contracts (deliver X chairs in Y minutes for a reward)~~ → shipped in [2.6]
- Seasonal visuals (autumn/winter forest) and weather in the scene
- ~~Market cart / delivery truck carrying finished goods off-screen~~ → Town Market Fleet in [2.21]
- Managers that auto-upgrade a building to its next milestone

## [1.2] — 2026-10-07

### Added
- **Trophies tab** 🏆 with 29 achievements in bronze, silver and gold (chopping, earnings, crews, logs/s, buildings, wood tiers, upgrades, replanting, golden logs)
- Each trophy permanently gives **+2% to all production** (collectors, buildings, chopping); trophies survive replanting
- Illustrated SVG medals with shine animation, progress bars on locked trophies, "NEW" badges, tab notification dot, and trophy toasts (gold trophies throw confetti)
- **Golden Logs** ✨: a glowing, sparkling golden log occasionally appears over the forest scene for ~13s; tap/click it for a Lucky Haul (coin bonus), **Timber Frenzy** (collectors & chopping ×5 for 20s) or **Gold Rush** (all prices ×3 for 20s)
- Scene label flashes "Golden Log! Tap it!" while one is up; sparkle burst and chime on catch
- Company stats show trophies and golden logs caught
- `test/v12.py` covering trophies, golden logs, v1.1 save migration, mobile tap

### Changed
- Version bumped to `v1.2`; screenshots show the trophy tab and a golden log

### Fixed / Compatibility
- v1.1 saves load cleanly: trophy data is added on load and already-earned trophies unlock at once with a single summary toast

### Next ideas
- Worker carriers walking logs between buildings in the scene (Lumber Inc. style)
- ~~Research tree / skill points spent on specialisations~~ → research tree shipped in [2.5], line specialisations in [2.17]
- ~~Daily contracts (deliver X chairs in Y minutes for a reward)~~ → shipped in [2.6]
- Seasonal visuals (autumn/winter forest) and weather in the scene
- Building-level milestones (×2 speed at levels 25/50/100)

## [1.1] — 2026-10-06

### Added
- Animated empire scene canvas: forest trees (tier + collector count), chopping lumberjacks, trucks/harvesters/drones/helicopters when owned, day/night sky cycle, drifting clouds, birds, falling trees
- Factory row in the scene with per-building art (spinning sawmill blade, kiln/paper smoke); starved or off buildings grey out
- Animated resource flow particles along the factory chain (rate-proportional)
- Custom inline SVG icons for resources, collectors, and buildings
- Chop polish: axe swing animation, wood-chip particle burst, panel screen-shake, floating +N
- Coin counter tick-up animation; purchase progress bars; card hover polish; wood-grain panel textures
- Celebratory confetti/leaf burst on new building unlock and tree-tier advance
- Event banners with small illustration badges
- Optional WebAudio sound effects (chop, buy, unlock, coin, event) with mute toggle (default muted)
- Version badge in header/footer (`v1.1`); version stored in save with backward-compatible migration from v1.0
- Frozen release copy at `releases/timber-tycoon-v1.1.html`

### Changed
- Visual overhaul across header, panels, and market (SVG icons alongside emoji labels)
- Scene scales responsively on mobile; rendering pauses when the tab is hidden

### Fixed
- Save loading migrates missing v1.1 fields (`version`, `muted`) from v1.0 saves

## [1.0] — 2026-10-06

### Added
- Chop logs with floating feedback; 6 wood collectors (Lumberjack → Sky-Crane)
- Production chain: Sawmill, Wood Chipper, Charcoal Kiln, Carpentry, Pellet Press, Paper Mill, Furniture Factory
- Starved / utilization badges on buildings and live production-chain view
- Warehouse & market with auto-sell (surplus only, 2s buffer for downstream)
- 20 upgrades, tree tiers Pine → Ebony (global price multiplier)
- Prestige: Replant the Forest for permanent Seeds (+10% production each)
- Random timed events, offline progress (capped at 8h), autosave every 10s
- `window.TT` test/debug hook; Playwright functional & balance tests

[2.4]: ./releases/timber-tycoon-v2.4.html
[2.3]: ./releases/timber-tycoon-v2.3.html
[2.2]: ./releases/timber-tycoon-v2.2.html
[2.1]: ./releases/timber-tycoon-v2.1.html
[2.0]: ./releases/timber-tycoon-v2.0.html
[1.3]: ./releases/timber-tycoon-v1.3.html
[1.2]: ./releases/timber-tycoon-v1.2.html
[1.1]: ./releases/timber-tycoon-v1.1.html
[1.0]: ./releases/timber-tycoon-v1.0.html

[2.6]: ./releases/timber-tycoon-v2.6.html
