# Staff careers, part 2 (v2.63)

Part 1 (v2.59, `js/foremen.js`) let a hired worker at skill 5 run one phase column. The column worked +5% faster at skill 5 and +10% at skill 10, capped at +10%. Part 2 gives that job a choice, and one step above it. The first minutes of a run still match v2.62, because nothing in this file runs until `fmOpen()`.

## Focus

Each phase foreman has `w.ff`: `speed`, `thrift` or `safety`. A missing or damaged value is `speed`, so a v2.59 save loads on the old aura and produces the same numbers.

| Focus | Skill 5 | Skill 10 | What changes |
|---|---:|---:|---|
| Speed | +5% speed | +10% speed | `fmAura` in `bSpeed`. Input rises with the speed, the same as v2.59. |
| Thrift | −5% input | −10% input | `fmIn` in `bInMult`. Output is not touched. |
| Safety | −5% risk | −10% risk | `fmSafe` multiplies `fireRisk` and `mishBldMult`. |

The curve is the v2.59 line, `FM_LO` 0.05 to `FM_HI` 0.10, and `FM_CAP` 0.10 stops a skill above 10. Only the active focus applies. Thrift and Safety do not also grant the speed aura.

Thrift sits on the input path an engineer and a Lean Line manager already use. It multiplies them. It does not replace them, and the product stays above zero (the foreman cut itself never goes below 0.90). Because output is unchanged, the next phase is fed the same amount and the previous phase is not asked for more. Phase 1 Thrift only reduces the log intake. A steady run with Thrift on Phase 2 did not leave Phase 3 less fed.

Safety multiplies the Fire Marshal, the Fire Station and the engineer's fire cut. Insurance still pays its share of a loss; this cut is on the odds, not instead of the payout. `mishBldMult` is also the breakdown length, so a Safety column is repaired sooner on the hook workstations and engineers already use. Lightning in that column is less likely, by the same weight. The multiplier is at least 0.90, so a risk that was already above zero stays above zero.

`w.ffn` counts focus changes this run. The first is free. The next costs `keptCoin(25000, 20)`: 25,000 on a first run, 1,250,000 at forest value ×50 when income is quiet, and 20 seconds of income when that is larger (20,000,000 at 1,000,000 coins/s). ×675 is 16,875,000 or 20 seconds of income. A Replant copies the worker, keeps `ff`, and sets `ffn` back to 0.

## Plant Manager

`pmGate()` is true when the career is open and all three phases have a foreman. `pmPromote` takes one hired worker at skill 10 who is not founding, not training, and not already a foreman. A second one is refused. `fmNorm` keeps the first valid Plant Manager and drops the rest, including one who is also a foreman or below skill 10.

`pmAura` is ×1.03 in `bSpeed` for a building whose `BTIER` is not 1, 2 or 3. Premium workshops are Phase 3 (`atelier` through `decorstudio`, plus the toy workshop and the boat yard). The only production building outside a column is the Research Lab (`lab: 0`). The +3% is speed, so the lab also uses 3% more paper. On the equal-level factory that is 0.06% of paper demand. Phase ratios do not move.

The foreman cap stays +10%. A higher cap would pull a single Speed column further from the v2.59 made/need table, and the lab bonus is the small effect the post is for.

`pmCost` is `keptCoin(400000, 60)`. A first run pays 400,000 even at a huge income. After a Replant the floor is 60 seconds of income: 60,000,000 at ×50 with 1,000,000 coins/s, and 300,000,000 at ×675 with 5,000,000 coins/s. Quiet income at ×50 / ×675 pays the sticker, 20,000,000 / 270,000,000.

The old job pauses, the same way a phase foreman's role bonus pauses (`staffColumn`). They are not assigned to a building while they hold the post.

## In the world

A phase foreman still wears the yellow hard hat and walks that column. The Plant Manager wears a white hard hat (`#ffffff`) and walks `pmSpots`: the verge of the central lane, plus one step south of the contract office, off the building lots. Low graphics keeps the ordinary role colours and draws no name tag. The tag is a cached `pill`, marked `{lo:1}`, so a late-game phone at the fit zoom hides it and a zoom brings it back.

## Saves and Replant

`fmNorm` runs from `migrateSave`. One trained non-founding foreman per phase. Focus must be one of the three names. At most one Plant Manager. A v2.59 foreman with no `ff` field is Speed and the aura is 1.10 at skill 10.

Replant keeps the staff, so it keeps the foremen, the focus and the Plant Manager. The confirm sheet says so. Buildings reset, so the effects wait until those buildings exist again. The first focus change of the new run is free.

Trophies: `fmf` Right Focus, `pm1` Plant Manager. `fm1` and `fm3` are unchanged.

## What was left

Photo mode is not part of this release. The Plant Manager does not raise order rewards, sell prices, or the foreman cap.
