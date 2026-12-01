# Maintenance day: v2.28.1 (2026-10-24)

## Scope
Semih's request: "Assetler, kurgu, kural, geliştirilebilecek alanlar, eklenebilecek özellikler" (assets, game design, rules,
areas to improve, features to add). Item 8 (logistics tiers) is postponed.

## How the audit was done
`/workspace/scratch/p281/audit.py` plays the game on desktop (1280×800) and an iPhone 13 at four stages:
1. a fresh game;
2. 6 minutes into run 1 (greedy sim);
3. right after the 3rd Replant;
4. late game (every building level 45–145, all research, premium open).

At each stage it:
- screenshots the fit view and every sheet;
- scans the sheet text for NaN, undefined, Infinity, null or negative money;
- checks that no element sticks out past a phone screen;
- records console errors.

Other checks:
- `saves.py` loads 9 damaged or odd saves.
- Balance: `bal.py` (late greedy player over 4 Replants) and `test/balance.py` (early-game bot) on v2.28 against the fixes.
- All 37 test files.

## Fixed in v2.28.1
| Area | Problem found | Fix |
|---|---|---|
| Mobile UI | Market table ran 23 px off a phone in late game (long names such as "Timber-frame Houses"). The Sell buttons were cut off. | On phones, names wrap and cell padding is tighter. |
| Mobile UI | Toasts (run goals, events) covered the title and ✕ of a full-height sheet. | With a full sheet open, toasts stack above the bottom bar. |
| Scene | "⚙️ Machine breakdown" callouts could hang over lots that a Replant had just emptied. | Callouts for buildings at Lv 0 are dropped; at most 4 show at once. |
| Saves | A damaged save with `"buildings":null` crashed the game every tick. Text or Infinity coins and negative levels loaded as-is. | `merge()` will not swap an object or number for the wrong type. New `sanitizeState()` clamps levels, stocks and coins. |
| Rules / text | The Replant card said the same thing twice ("Requires 15.8M…" and "First Seeds at 15.8M…"). | The second line now shows progress ("… · 42% there"). |
| Rules / text | The *Export Contracts* upgrade had the same name as the Shipping Yard's export contracts. | Renamed to **Export Licence**; the effect is unchanged. |
| Rules / text | *Masterworks* said "luxury goods" but boosts plywood, toys, boats, cabinets and luxury furniture. | The description now lists exactly what it boosts. |
| Balance | Open v2.24 note: premium workshops were held back by paper and chairs. | The Luxury Showroom takes 2 chairs instead of 4. Results are in the table below. |
| Tests | `v224` greedy sim was not seeded and flaked at its 10 % plywood threshold. (`v20`/`v12`/`v26` stale layout checks were already fixed in v2.28.) | The `v224` sim now uses a seeded `Math.random`. New `test/v2281.py` covers the fixes above. |

### Balance results (`bal.py`, seed 1, 4 Replants, late greedy player)
| | v2.28 | v2.28.1 |
|---|---|---|
| Earned, run 4 | 6.67e14 | 7.38e14 (+11 %) |

- The early-game bot (`test/balance.py`) is unchanged; only a premium recipe changed.
- Three tweaks were tried and dropped:
  - A Wood Chipper at 2× speed made the first 5 minutes about 10× faster, which is not low-risk.
  - A Paper Mill at 30 chips cut paper-bound time to about 75–91 %.
  - A Boat Yard at 1 chair made boats faster.
  - The last two both let the Toy Workshop or Boat Yard eat more plywood, and plywood shortage came back (the `v224` check rose
    from about 0 % to 15–19 %). Plywood is the real late-game pinch point: see (a) 1 and 3.

## (a) Improvement areas found but not fixed
In priority order, with the reason each was left:

1. *(Done in v2.50: Drum Chipper and Chair Line, leveled yield from the same logs and the same planks. They unlock after a Replant, Legacy 25, and only grow once the Wood Chipper is past Lv 28 and Carpentry past Lv 56, so the opening minutes and the early bot stay as they were. At equal levels the Pellet Press and Paper Mill stop waiting on chips from Lv 50, and Cabinets, the Showroom and the Boat Yard stop waiting on chairs from Lv 59. The v2.24 plywood check stays near 0 %.)* **Structural chip and chair shortage.**
   - The greedy sim shows Pellet Press and Paper Mill chips-bound, and Cabinets, Showroom and Boat Yard chairs-bound, whenever
     every building is levelled evenly.
   - Fixing it properly means changing early recipes (Chipper, Carpentry), which changes the first minutes of every run.
   - *Better:* a "bottleneck" hint in the building sheet ("Upgrade the Wood Chipper: +X/s for Pellet Press and Paper Mill").
     That needs UI work.
2. *(Done in v2.33 + v2.39: the Veneer & Decor line, and the Panel Press keeps pace with the Peeler.)* **Late veneer surplus (v2.24 note).**
   - The Peeler is never input-bound, and spare veneer sells at $3.5.
   - It is harmless, but it is a dead end. A veneer consumer (for example a Veneer Dryer station, or decor panels) is a feature.
3. *(Done in v2.39: press yield ×1.4 from Lv 1, supply parity with its workshops' research, Zero-waste/Throughput for the primary mills only; see CHANGELOG 2.39.)* **Plywood becomes the late bottleneck after this release.**
   - Parquet, Toy Workshop and Timber-frame Houses all wait on the Plywood Mill, which needs research to unlock.
   - Watch it; a Plywood Mill station or a manager perk would fix it. This is why the Paper Mill and Boat Yard tweaks were dropped. Any paper or chair relief has to come with more plywood.
4. *(Done in v2.46: Sharper Axes / Golden Axe add a 1 % / 4 % of logs/s floor per tap.)* **Chopping upgrades are dead late.**
   - *Golden Axe* (×5 chop) and *Sharper Axes* barely matter once collectors run, because clicks are tiny next to the income.
   - Making them scale with logs/s would change their role. That is a design call.
5. **Name clash ahead.** *(Done in v2.29: Global Expansion / Trade Routes / Trade branch, ids kept.)*
   - The *Global Logistics* upgrade and the *Trade Logistics* research both say "logistics", and item 8 will add "logistics tiers".
   - Rename them when item 8 lands, so the new system owns the word.
6. *(Done in v2.47: Peeler Knives, Log Carriage, Daylight Press and RF Curing. Each is a leveled ×2 speed line, priced at 15× the building and scaled by forest value, so the early game is unchanged and a Replant does not make them pocket change. Workstations were already complete. Research already covers the Peeler, Beam Saw and Glulam Plant through the shared mill nodes, and the Plywood Mill through its own unlock, Laser Grading and Cold Press. The ×2 sits on top of the Plywood Mill's supply parity, and it does not speed the Veneer Panel Press. The Plywood Mill still has no named manager, the same as the Toy Workshop and the Boat Yard.)* **No upgrades for the newer lines.**
   - The Veneer Peeler, Plywood Mill, Beam Saw and Glulam Plant have workstations and research, but no ×2 upgrade like the older
     lines. That is new content and changes balance.
7. *(Done in v2.38: the First steps guide, `js/onboard.js`.)* **Onboarding.**
   - A fresh game opens on 16 locked lots with "Earn 2.00K" style tags. The only call to action is "Build: 0/40 logs" on the
     Sawmill. There is no pointer to "tap the forest to chop".
8. *(Done: part 1 in v2.43, one toast at a time on phones with priorities, merging and a 🔔 log, compact premium-order offer; part 2 in v2.44, calm scene: info-only lot tags and scene chips hide at the phone fit zoom in the late game, `js/declutter.js`.)* **Mobile clutter at late game.**
   - The premium order card, two or three toasts, the event bar, the jump, upgrade and alert buttons and the lot tags all compete
     for space.
   - Needs a priority/stacking rule rather than a CSS tweak.
9. *(Done in v2.29.)* **The fit view on phones leaves out the Shipping dock** (helper strip, v2.27). The Dock chip reaches it, but a new player
   may not find it.
10. *(Done in v2.45: `tools/test_all.py` runs independent suites in parallel and the load-sensitive suites serially, with per-suite logs and a JSON summary; the v28 soak can be shortened with `--quick`.)* **Test speed.** The suite takes about 10 minutes on 4 workers.
    - `v28` (perf) and `v225` (timing) are still sensitive to machine load and pass when rerun alone.
    - *(Done in v2.49 for the two suites that were still flaking: `test/_pace.py` freezes `Date.now()` so `v240`'s full-yard tap and `v234`'s HUD order line no longer race the live loop, and the fixed sleeps in those suites are gone. `v28` and `v225` stay on the serial schedule. `v240` stays there too, for its frame-cost check and the balance sims.)* A deterministic clock (`TT.simulate`) instead of `wait_for_timeout` in the remaining timing checks would make them stable. The v2.45 scheduler keeps those checks away from parallel CPU load.

## (b) New feature ideas
Effort: S ≈ a day, M ≈ 2–3 days, L ≈ a week or more.

| # | Idea | Pitch | Player value | Effort |
|---|---|---|---|---|
| 1 | **Bottleneck Advisor** *(shipped in v2.29)* | A "Fix the chain" card shows the one upgrade that unblocks the most income right now (from `bstat.lim` and the flow edges). | Turns the paper/chairs/chips puzzle into a clear next step; good for new players. | S |
| 2 | **Logistics tiers (item 8)** | Forklift, truck and rail capacity tiers that cap how fast goods move between phases and to the dock. | A new progression axis that uses the existing fleets and the bent highway. | L |
| 3 | **Replant Blueprints** | Before a Replant, save the build order of up to 3 lines; the next run auto-builds them as coins allow. | Cuts the repetitive early clicking of every run. Fits Replant 2.0 and the Builders' Yard. | M |
| 4 | **Veneer & Decor line** | A Phase 2 *Decor Panels* workshop (veneer + glue → panels) feeding a Phase 3 *Interior Fit-out* (panels + cabinets). | Uses the late veneer surplus and gives Timber-frame Houses an upscale sibling. | M |
| 5 | **Workstation sets** | Owning all 3 workstations of a building at Lv 5/10 gives a set bonus (for example, managers' perks doubled). | A mid-term goal for the stations system and a reason to max one line. | S |
| 6 | **Research "Specialist" branches** *(shipped in v2.62)* | At tier 5, pick one of two mutually exclusive capstones per branch (for example mass production vs boutique prices). Re-pick on Replant. | Meaningful choice and different builds per run. | M |
| 7 | **Insurance claims & safety drills** *(shipped in v2.41)* | Mishaps leave a claim you can file (mini-decision: payout now or a premium discount). Drills cut setback odds for a while. | Makes bad luck a decision, not only a loss. | S |
| 8 | **Order chains** | Multi-step clients (houses → furniture → cabinets for the same chalet project) with a bigger final reward and a story line. | Story ("kurgu") and a reason to keep several premium lines running. | M |
| 9 | **Seasonal contracts** | Each season brings a themed export contract with a trophy (winter: pellets and charcoal; spring: houses). | Ties the world clock and weather into goals; good for daily play. | S |
| 10 | **Town growth** *(shipped in v2.55)* | Delivered Timber-frame Houses appear as a small village by the south gate; more houses bring more market-van demand. | Visible progress and a world that reacts to the new top product. | M |
| 11 | **Staff careers** *(part 1 in v2.59, part 2 in v2.63)* | Trained staff can be promoted to foremen who run a whole phase column (small aura bonus, a name tag in the world). Part 2 adds a Speed / Thrift / Safety focus and a Plant Manager for the Research Lab. | Gives the staff system a long-term arc. | M |
| 12 | **Photo mode / share card** | One tap hides the UI and frames the whole factory with a stats banner, ready to share. | Low cost, good for showing off the art. | S |

### Suggested order
1. Bottleneck Advisor (1), Workstation sets (5), Seasonal contracts (9): quick, high value, low risk.
2. Then item 8, logistics tiers (2).
3. Then Veneer & Decor (4) or Order chains (8) for content.
