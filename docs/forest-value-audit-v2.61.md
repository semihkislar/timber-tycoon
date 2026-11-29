# Forest-value audit (v2.61)

After a Replant, forest value `cs()` is about ×1 on the first run, ×50 after a strong run, and ×675 after a long one. A count that stays at its first-run sticker is pocket change next to that. This pass listed every price, hire, wage, research cost, order and vessel reward, event reward, town kit count and trophy the player can see, at forest value ×1, ×50 and ×675, with income at 0 and again with a high income.

At ×1 every number below is the v2.60 number, including when income is already high. The opening minutes of a fresh run match v2.60. Logs stay raw material and are never sold.

## Fixed

These were still a fixed count. Each is now that count times forest value. Where a seconds-of-output term was already there, it still wins once it is larger, so a busy mill is unchanged.

| Item | v2.60 (and v2.61 at ×1) | v2.61 at ×50 | v2.61 at ×675 | |
|---|---:|---:|---:|---|
| Storm, logs knocked loose | 40 | 2,000 | 27,000 | fixed. `max(40×cs(), 45 s of the log rate)`. A crew already faster than the floor is unchanged. |
| Log Yard, empty-crew floor | 600 logs | 30,000 | 405,000 | fixed. `max(600×cs(), 3 min of collectors)`. |
| Shipping truck, no sales yet | 1 coin | 50 | 675 | fixed. `max(cs(), seconds of sales)`. At 1,000 coins/s the truck is still 18 s of sales (18,000), which was already above the floor. |
| Vessel hold, no output yet | 20 units | 1,000 | 13,500 | fixed. `max(20×cs(), seconds of that good)`. |
| Hamlet / Village / Timber Town | 1 / 25 / 250,000 kits | 50 / 1,250 / 12,500,000 | 675 / 16,875 / 168,750,000 | fixed. `townNeed` = the stage's kit count × `cs()`. The cottages are the same; a faster run has to finish more kits to raise the next one. Town demand is still +2.5% per stage. |

The Village Green and Timber Town trophies still watch the stage, not a raw kit count. Their text now says the kit count is times forest value, so it is not stuck at 25 and 250,000 after a Replant.

A save stamped below 2.61 keeps the stage it had under the old unscaled counts (1 / 25 / 250 / 2,500 / 25,000 / 250,000). If that stage is higher than the stage the same kit count earns at the save's forest value, `made` is raised to `townNeed` of the old stage at that `runCS`. Compared once, on the kit count as saved. A v2.60 village of 25 kits at ×50 loads as a village: 1,250 kits, +5% Town demand, and the same cottages. A ×1 save is unchanged, including made 10 (hamlet), 25 (village) and 250,000 (Timber Town). A new game is unchanged. A save already stamped 2.61 is left alone. While the save is loaded, `townNorm` and `townStageFor` use the save's `runCS`. The run sitting in memory is still the previous one, and reading `cs()` from it would score the village against the wrong multiplier.

## Already in proportion (unchanged)

Checked at ×1 / ×50 / ×675. The ×1 column is the sticker. The later columns move with forest value, or they are not a coin sticker.

| Item | At ×1 | At ×50 and ×675 | |
|---|---|---|---|
| Buildings, collectors, planters, trees, storage, Premium Area | sticker | × forest value (`bulkCost`, `upCost`, `premCost`, `stoCost`, `plCost`) | ok |
| Leveled upgrades, including Sharper Axes (40) and Golden Axe | sticker × level | × forest value. A first run stays on the sticker even if income is already huge. Drum Chipper and Chair Line also keep the 30 s income floor | ok |
| Workstations, Forklift Depot, belts, Drone Port | sticker | × forest value | ok |
| Power plant, Builders' Yard, shipping yard upgrades, harbour, trade routes, managers, phase foremen | sticker | `keptCoin`: sticker × forest value, and after a Replant at least N seconds of income | ok |
| Insurance, Fire Station, repairs, drills, claims | sticker | max(sticker × forest value, seconds of income), as in v2.42–v2.45 and v2.41 | ok |
| Staff hire, training, wages | sticker | `staffEco` = max(forest value, income / the old reference) | ok |
| Client, daily, chain, seasonal and export rewards and amounts | v2.25 band | the value floor is seconds of income, and income's floor is `2×cs()`. The 20-unit floor only binds while that is the larger number. Export reward floor is `50×cs()` | ok |
| Fire payout and golden-log coins | 150 / 50, and 50 | those floors × forest value, or seconds of income, as in v2.51 | ok |
| Reveal lines (Premium Area, crews, orders at 250, daily at 500) | the old words | × forest value | ok |
| Run goals and the first Seed | 100K … and 10M | × forest value | ok |
| Research points | the RP price | the same RP price. Research 2.0 is a permanent currency and is not repriced by the run | ok, left |
| Seed Shop | the Seed price | Seeds, not coins. Spending them does not change forest value | ok, left |
| Unit sell prices (a plank is 3) | 3, plus the usual multipliers | not multiplied again. Volume follows production, and Town demand is a percent of the sale. Multiplying the sticker by forest value would make a replanted run free | ok, left |
| First Sawmill | 40 logs | still 40 logs. It is paid in logs, which are not sold | ok, left |
| Trophy bonus | +2% each | a permanent percent, not a coin payout | ok, left |
| Recipes | unchanged | unchanged | ok, left |

Logs are not on the market, not in an order, and not in a vessel.
