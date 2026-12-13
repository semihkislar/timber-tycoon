<h1 align="center">🌲 Timber Tycoon</h1>

<p align="center">
  <b>An isometric lumber-factory idle game for your browser and phone.</b><br>
  Chop logs, build a sawmill, and grow it into a three-phase timber empire with belts, drones, clients and research.
</p>

<p align="center">
  <a href="https://semihkislar.github.io/timber-tycoon/"><b>▶&nbsp;&nbsp;Play now</b></a>
  &nbsp;·&nbsp;
  <a href="https://semihkislar.github.io/timber-tycoon/versions.html">All versions</a>
  &nbsp;·&nbsp;
  <a href="CHANGELOG.md">Changelog</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-2.67-6b8e23" alt="version 2.67">
  <img src="https://img.shields.io/badge/platform-browser%20%7C%20mobile%20%7C%20PWA-8b5a2b" alt="platform">
  <img src="https://img.shields.io/badge/no%20install-play%20in%20browser-2e7d32" alt="no install">
</p>

<p align="center">
  <a href="https://semihkislar.github.io/timber-tycoon/"><img src="screenshots/highlights/desktop.png" alt="Timber Tycoon v2.67: the late-game factory" width="900"></a>
</p>

No download or account needed. It runs in any modern browser, plays well on phones, and can be installed as an app
(PWA). Your progress is saved in the browser, and your crews keep working while you are away.

---

## ✨ Highlights

### New in v2.67: Price audit
After a Replant, a price that forgot to follow the forest showed up as pocket change. The Loading Dock's benefit line was the one that did: it read **+0/s** on a new run, because it looked only at the coins coming in that second, and a new run starts at zero. It now uses the same income the dock's price already uses. Buildings, upgrades, workstations, orders and contracts were checked the same way and already followed forest value. A first run is unchanged.

### Recent releases
| Version | Feature | What it does |
|---|---|---|
| **v2.66** | 🪵 **Yard detail** | Each built workshop keeps a small stack of its own goods. The fence has hedges, planters and a bench, and a pickup, a cart and a pallet jack sit in the empty bays. |
| **v2.65.2** | 🏷️ **Scene labels** | On a full factory, a building's level and its production chip sit in their own places, and the notes by the Research Lab no longer pile up. |
| **v2.65.1** | ✅ **Test stability** | Cargo drones wait for a free pad, and the checks that watch double-tap, Supply Flow, the Log Yard tap and the order timer no longer fail at random. |
| **v2.65** | 🏭 **The Premium row, finished** | The Premium workshops stand on the same isometric paving as the rest of the yard, and each one has its own roof, walls and door. |
| **v2.64** | 🏭 **Room to play** | The rows stand further apart and Phase 3 spreads over two columns. The Log Yard holds 10 minutes of logs, the village asks for goods, and every building has a Flow tab. |
| **v2.63** | 🧢 **A focus for each foreman** | A phase foreman can switch from Speed to Thrift (less input) or Safety (fewer fires and shorter breakdowns). With a foreman in every phase, a skill-10 worker can become Plant Manager. |
| **v2.62** | 🎓 **Research specialist capstones** | At Tier V, each branch offers two specialisations. The first pick of a branch is free, it lasts for this run, and a Replant clears it so you choose again. |
| **v2.61** | 💰 **Prices that survive a Replant** | A storm, an empty Log Yard, a shipping truck, a vessel hold and the village's house-kit counts follow forest value. On a first run they are the old numbers. |
| **v2.60** | 📍 **Find the village** | Town is on the location list from the first minute. The Market line opens it too. An empty lot shows foundations and a kit sign, and a stage-up toast has a Look button that does not move the camera on its own. |
| **v2.59** | 👷 **A foreman for each phase** | A worker at skill 5 can run a phase. The column works 5% faster, and 10% at skill 10, on top of managers, workstations and research. |
| **v2.58** | 🏘️ **The village keeps its feet on the ground** | A resident no longer crosses a roof or vanishes into a wall. Houses are drawn in two depths, so the near half stays in front of the walker. |
| **v2.57** | 📜 **Paper and pellets keep up** | The Paper Mill and the Pellet Press get more out of the same chips from Lv 25. A full bark or chip store no longer stops the Veneer Peeler or the Beam Saw. The advisor names the export that is taking a good. |
| **v2.56** | 🎚️ **A lighter scene for slow browsers** | A new Graphics setting (Auto, High, Low). Low turns off smoke, puddles, tree shadows and night lights and draws at 30 fps; Auto switches to it when the game stays under 40 fps. The fence and the seed beds are drawn once and reused. |
| **v2.55** | 🏘️ **A village by the south gate** | Timber-frame houses finished this run settle by the south gate and grow from a hamlet into Timber Town. A bigger town pays up to +15% on Phase 1 and Phase 2 goods at the Town Market. |
| **v2.54** | 📄 **The page matches the sources** | The game is one script, built from the files in `js/`. A check now fails when that script is out of date, so a forgotten rebuild cannot ship. Prices and recipes are unchanged. |
| **v2.53** | 🖼️ **A smoother open on a big desktop window** | On a large or high-density desktop window the scene no longer asks the GPU for a huge canvas, so the frame rate stays smooth. An opening card covers the first view. Phones stay as sharp as they were. |
| **v2.52** | ✅ **Checks that stay green** | The suites for orders, belts, seasonal contracts, the first-steps guide and notifications wait until the page is ready. Nothing in the mill changed. |
| **v2.51** | 💰 **Prices that keep up after a Replant** | The power plant, Builders' Yard, shipping yard, harbour, trade routes and managers follow forest value, and after a Replant they cost at least a short stretch of income. The first run still pays the old prices. |
| **v2.50** | 🪵 **Chips and chairs catch up** | Drum Chipper and Chair Line get more chips and chairs from the same logs and planks from the mid game. The price is 15× that building's current upgrade, and at least 30 seconds of income. |
| **v2.49** | ⏱️ **Order timer stays readable** | On a phone, a project's countdown stays clear of the 🔗 step badge. A very long amount ellipsizes instead of covering the timer. |
| **v2.48** | 📱 **Calm waiting badges** | A late-game phone at the fit zoom hides spare-stock and mild "waiting" badges. The worst real bottleneck still shows (up to three), and the building you point at keeps its badge. Zoom in, or set Scene labels to Always, and every badge comes back. |
| **v2.47** | 🔪 **Upgrades for the newer lines** | Peeler Knives, Log Carriage, Daylight Press and RF Curing give the Veneer Peeler, Beam Saw, Plywood Mill and Glulam Plant a leveled ×2 (Lv 5 is ×2.4). Prices follow forest value. The early game is unchanged. |
| **v2.46** | 🪓 **Axes that keep up** | Sharper Axes and Golden Axe are worth at least 1 % and 4 % of your logs/s per tap, so chopping still matters once the crews are fast. The early game keeps the old ×2 / ×5. |
| **v2.45** | 🚒 **Fire Station prices that keep up** | Fire Station levels follow your forest value and cost at least 15 s – 10 min of income; the early game pays the old 60K ×6 ladder. |
| **v2.44** | 📱 **Calm scene on phones** | Late-game phones hide info-only tags at fit zoom; alerts and affordable lots stay, and zooming in brings everything back. |
| **v2.43** | 🔔 **Calm notifications** | Phones show one notification at a time, most important first; repeats merge (×N), a tap dismisses, the 🔔 log keeps the last 40, and new premium-order offers shrink to one row. |
| **v2.42** | 🛡️ **Insurance that scales** | Insurance prices follow your forest value and income (at least 20 s / 1 min / 3 min of income), so they still matter late in a run; the early game pays the old prices. |
| **v2.41** | 📝 **Insurance claims & safety drills** | Setbacks leave claims you can file for a payout or bank as a discount; safety drills stop 40 % of setbacks for 8 minutes. |
| **v2.40** | ↪ **Log Yard overflow** | When the Log Yard is full, collectors keep working: extra logs go to the Wood Chipper's overflow chute and the power plant instead of being thrown away. |
| **v2.39** | 🟧 **Late-game plywood balance** | Every sheet of veneer gives ×1.4 more plywood, and the Plywood Mill keeps pace with the workshops it feeds, so Parquet, Toys and Houses stop waiting on plywood late in the game. |
| **v2.38** | 📘 **First steps for new players** | A brand-new game opens with a short guide (tap the forest, hire a free Lumberjack, build and upgrade the Sawmill, take a first order) with a pointer on the scene. **Skip ✕** hides it, **Settings → 📘 Replay** brings it back, and it gives nothing for free. |
| **v2.37** | 📦 **Seasonal export contracts** | Every season brings one themed export contract (spring houses and glulam, summer boats and toys, autumn furniture, winter pellets and charcoal). It is sized on your output, pays 1.5–2.5× plus a 20 % seasonal premium, and has a trophy for each season. |
| **v2.36** | 🧰 **Workstation sets** | Level all three workstations of a building together: Lv 5 gives 🧰 Tuned Line (×1.10 speed), Lv 10 gives 🏅 Master Set (×1.25 speed and the manager's skill doubled, within its caps). |
| **v2.35** | 📐 **Replant Blueprints** | Save your factory as a plan: target levels, priorities, crew, upgrades, logistics and settings. After a Replant, a planning office rebuilds it with real coins at normal prices. You choose its budget (25 / 50 / 100 %) and can pause it any time. It is unlocked by research and has up to three plan slots (A/B/C). |
| **v2.34** | 🔗 **Order chains** | Clients bring three-step projects, such as the Royal Embassy library: archive paper → reading-room chairs → library cabinets. Each delivery unlocks a bigger step, and finishing all three pays a **30 % chain bonus**. |
| **v2.33** | 🪞 **Veneer & Decor line** | The Veneer Panel Press (Phase 2) and the Decor Studio (Phase 3) turn spare veneer into veneered panels and decor furniture. They use only stock that no other line needs. |
| **v2.30–2.32** | 🚜 **Logistics tiers** | **Forklift Depot** with calm forklifts (tier 1), **conveyor belts** across the lane (tier 2) and a **Drone Port** on the dock roof (tier 3). Each tier boosts output from the same inputs. |

The yard from v2.66:

<img src="screenshots/highlights/desktop-yard.png" alt="The late-game yard: lumber stacks, hedges and a parked pickup along the Premium row" width="720">

### The core game
- 🏭 **Isometric production chain.** 6 kinds of collectors bring in logs for 22 buildings making 24 goods: planks, chips,
  veneer, plywood, glulam beams, furniture, timber-frame houses and more. Watch trucks, forklifts and workers move every
  good across the yard.
- 🪜 **Three factory phases.** Phase 1 turns logs into raw materials, Phase 2 processes them, and the Phase 3 Premium Row
  builds luxury goods. Logs are raw material only, so value comes from processing.
- 🛠️ **Leveled upgrades and workstations** with milestone gates, plus **line specialisations** (⚡ High-speed, ♻️ Lean,
  💎 Master craft) from Lv 50.
- 🔬 **Research 2.0.** A 67-node tree in 5 branches and 5 tiers, fuelled by paper in the Research Lab. Repeatable nodes keep the
  late game going. At Tier V, each branch picks one capstone for the run.
- 👷 **Staff and managers.** Hire, train and assign staff with roles and wages. A trained worker can become the foreman of a phase, with a Speed, Thrift or Safety focus, and a Plant Manager can speed the Research Lab. Named managers bring skills, and your staff
  walk and work in the world.
- 🌱 **Replant (prestige).** Restart the forest for Forest Legacy, then spend it in the Seed Shop and chase run goals. Costs
  scale with forest value, so every run stays meaningful.
- 📋 **Clients and contracts.** A client order board, three-step client projects, daily contracts, seasonal export
  contracts, export contracts at the Shipping Yard, and a trade map with a harbour and rail.
- ⚡ **Biomass power plant**, a 🚒 **fire station**, 🏗️ **Builders' Yard** crews that auto-upgrade, and a 🌳 planting crew
  that keeps the forest stocked.
- ⛈️ **Setbacks and insurance.** Occasional storms, floods, thefts, breakdowns and audits, capped small and fair, with
  repairs, insurance and safety upgrades as counter-play. Setbacks only happen while you play.
- 🌗 **Day–night cycle, four seasons and weather**, each with gameplay effects. Windows light up at night, and trucks drive
  with headlights.
- 🔀 **Supply Flow view.** Isometric producer → consumer arcs with rates and colour-coded health.
- 🏆 **Trophies** for milestones and every factory system.
- 📱 **Mobile-first.** Touch camera with momentum, pinch and double-tap. Draggable sheets, a needs-attention list, hold-to-buy,
  landscape mode, haptics and a calm notification queue with a 🔔 log. Installable as an app.

## 🖼️ Gallery

| | | |
|:---:|:---:|:---:|
| <img src="screenshots/highlights/desktop-night.png" alt="Night shift" width="300"><br>**Night shift** | <img src="screenshots/highlights/desktop-supply-flow.png" alt="Supply Flow with the Bottleneck Advisor" width="300"><br>**Supply Flow + Advisor** | <img src="screenshots/highlights/blueprint.png" alt="Replant Blueprints tab" width="300"><br>**Replant Blueprints** |
| <img src="screenshots/highlights/order-chains.png" alt="Order chain project card" width="300"><br>**Order chains** | <img src="screenshots/highlights/drones.png" alt="Drone Port on the Shipping dock" width="300"><br>**Drone Port** | <img src="screenshots/highlights/belts.png" alt="Conveyor belts across the lane" width="300"><br>**Conveyor belts** |
| <img src="screenshots/highlights/town.png" alt="Timber Town, the village by the south gate" width="300"><br>**Timber Town** | <img src="screenshots/highlights/foreman.png" alt="A phase foreman with a name tag" width="300"><br>**Phase foreman** | |

**On a phone (iPhone 13):**

| | | | | |
|:---:|:---:|:---:|:---:|:---:|
| <img src="screenshots/highlights/mobile.png" alt="Phone: the factory" width="190"><br>Factory | <img src="screenshots/highlights/mobile-onboarding.png" alt="Phone: First steps guide" width="190"><br>First steps | <img src="screenshots/highlights/mobile-seasonal.png" alt="Phone: seasonal export contract" width="190"><br>Seasonal contract | <img src="screenshots/highlights/mobile-order-chains.png" alt="Phone: order chains" width="190"><br>Order chains | <img src="screenshots/highlights/mobile-night.png" alt="Phone: night" width="190"><br>Night |

Screenshots from every release are in [`screenshots/history/`](screenshots/history/).

## 🎮 How to play
1. **Tap the trees** to chop your first logs, then hire **Lumberjacks**. Logs flow into the Log Yard by themselves.
   New games show a short **First steps** guide for this (replay it in ⚙️ Settings).
2. **Build a Sawmill** and the next buildings in the chain. Turn on **auto-sell** for goods you don't process further.
3. **Upgrade** buildings, buy **workstations** and **upgrades**, and hire **staff** and **managers** to speed up each line.
4. When a building waits on an input, follow the **Advisor's** hint or open **Supply Flow** (🔀) to find the bottleneck.
5. Take **client orders**, **projects**, **daily** and **seasonal contracts** for big rewards. Open Phase 2, then the Premium Row.
6. When growth slows, **Replant** for Forest Legacy, buy Seed Shop perks, and come back faster. A **Blueprint** rebuilds
   your layout for you.

**Controls:** drag to pan, scroll or pinch to zoom, double-tap to zoom in, tap a building to open its card. On desktop:
arrow keys pan, <kbd>+</kbd>/<kbd>−</kbd> zoom, <kbd>F</kbd> toggles Supply Flow, <kbd>Esc</kbd> closes a sheet.

## 💻 Run locally
The game is a static site. `index.html` loads one deferred script, `js/game.js`, built from the files in `js/`.

```bash
git clone https://github.com/semihkislar/timber-tycoon.git
cd timber-tycoon
python3 tools/build_js.py          # after editing js/*.js
python3 tools/build_js.py --check  # fails if js/game.js is stale; writes nothing
python3 -m http.server 8000
# open http://localhost:8000/
```

It needs `http://`, not `file://`, because the sprite atlas is fetched. Tests use Python + Playwright
(`pip install -r requirements-dev.txt && playwright install chromium`), for example `python3 test/v252.py`.
`test/v23.py` compares day and night screenshots with Pillow, which is in that file. If Pillow is missing,
the suite says how to install it and stops.

## 🗂️ Project structure
```
index.html             game shell. Loads deferred js/game.js
css/style.css          styles
js/                    game code (edit these). js/game.js is the bundle index.html loads
tools/build_js.py      rebuild js/game.js after editing js/*.js (--check compares, writes nothing)
assets/                sprite atlases and PWA icons
manifest.webmanifest   PWA manifest      sw.js  service worker (network-first)
releases/vX.Y/         playable snapshot of every release (see versions.html)
docs/                  design notes and DEVELOPMENT.md (code map, workflow, conventions)
test/                  Playwright suites and screenshot scripts
tools/                 release, asset, icon and profiling scripts
screenshots/           highlights/ (README images) and history/vX.Y/ (per-release shots)
lumber-idle.html       redirect for the old single-file URL
```

For the code map, tests and the release workflow, see **[docs/DEVELOPMENT.md](docs/DEVELOPMENT.md)**.

## 📜 History
Timber Tycoon has shipped a new version almost every day since v1.0 (Oct 6, 2026).
- **[CHANGELOG.md](CHANGELOG.md):** every change, version by version.
- **[versions.html](https://semihkislar.github.io/timber-tycoon/versions.html):** play any past release in your browser.
