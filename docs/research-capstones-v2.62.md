# Research specialist capstones (v2.62)

Maintenance proposal 6 from `docs/maintenance-v2.28.1.md`. Code: `js/research.js` (`CAPS`, `S.cap`). Tests: `test/v262.py`.

## Gate
A branch can be specialised only when both of these are true:

1. **Tier V is open.** `tierOpen(5)` — Forest Legacy at least 2,500 and some line at Lv 200. That is the same gate as every Tier V node (`RTIER[5]`).
2. **That branch's Tier V node is researched.** Science `unified`, Forestry `eternal`, Milling `zerowaste`, Craft `heritage`, Trade `exchange`.

Nothing in the opening of a run can meet this. A save with no `S.cap`, or with a pick whose node is not researched, plays as v2.61.

## The pick
One id per branch, stored in `S.cap`. The first pick of a branch this run is free. Choosing the other one spends Research Points:

```
capSwapCost = round(500 × TIER_K[5] × (1 + 0.06 × nodes done))
```

`TIER_K[5]` is 6 and the 6 % is `RES_GROW`, the same factors as `rpCost`. The base is 500 RP instead of a Tier V node's 250,000, so a switch stays a small fraction of the node that unlocked it. Research Points do not follow forest value (they are the permanent lab currency). The cost is the same at ×1, ×50 and ×675.

`S.cap` is not in the Replant keep. `doPrestige` starts from `freshState`, whose `cap` is `{}`. The nodes and the unspent RP stay. The next run picks again, once a line is back at Lv 200. The Research sheet and the Replant confirm both say so.

A missing, string, or damaged `cap` block is repaired by `capNorm` to the valid ids only. An unknown id is dropped. Effects still require the gate, so a stray id cannot fire early.

## Pairs
Each pair is a focus with a real downside, in the same band as a Tier IV/V node (about ×1.15–×1.30), and it does not repeat that branch's Tier V node. The Tier V node stays on underneath. The Plywood Mill is still not a primary mill (v2.39). Logs are never given a sell price: a street-price capstone puts the log sticker back, and `canSell('logs')` stays false.

The lab uses paper at `bSpeed`, which includes `bldAll`. A Science capstone that changes `bldAll` divides `m.bld.lab` by the same factor, so the lab's paper use stays put and only `M.lab` changes Research Points.

| Branch | Pick | Effect | The other side |
|---|---|---|---|
| Science | ⚡ Field Trials | Workshops ×1.25. Research Points ×0.80. | |
| Science | 🌙 Archive Shift | Research Points ×1.25 and +2 h offline. | Workshops ×0.88. |
| Forestry | 🪓 Clear Cut | Collectors ×1.25, trees yield ×1.20. | Saplings ×0.85. |
| Forestry | 🌱 Standing Timber | Saplings ×1.30. Phase 1–2 goods sell ×1.20. | Collectors ×0.90. Not logs. |
| Milling | 📦 High Volume | Primary mills ×1.20. | Their goods sell ×0.90. |
| Milling | ✨ Finish Grade | Mill goods sell ×1.25. | Primary mills ×0.90. |
| Craft | 🏭 Production Run | Craft workshops ×1.25. | Premium and tech goods sell ×0.90. |
| Craft | 👑 Atelier Edition | Premium and tech goods sell ×1.25. | Craft workshops ×0.90. |
| Trade | 🚚 Bulk Desk | Orders ×1.25, trade payouts ×1.15, trips 15% faster. | Street prices ×0.90. |
| Trade | 💎 Boutique House | Street prices ×1.25. | Orders ×0.85, trade payouts ×0.90. |

Primary mills are the `MIL` list (Peeler, Sawmill, Chipper, Kiln, Pellet Press, Paper Mill, Beam Saw, Glulam). Their goods are whatever those buildings output, never logs. Craft workshops are the `CRAFT` list. Phase 1–2 goods are `townMarketGood` (the Town Market set), which already excludes logs.

Two picks from different branches stack. Two picks in one branch cannot: `S.cap[branch]` holds one id.

## UI and trophies
The pair sits at the top of the current branch in the Research sheet, above the node list. A locked branch says why (the Tier V gate, or the name of the Tier V node). The branch chip carries the active icon. Buttons are at least 44 px. Trophies: Specialist (one capstone), Five Schools (all five branches in one run). Both read 0 on an old save.

## What does not change
Recipes, node costs, the Tier V nodes themselves, unit prices before a pick, the Seed Shop, and the 40-log Sawmill. The first minutes of a run match v2.61. Photo mode is not part of this and is not built.
