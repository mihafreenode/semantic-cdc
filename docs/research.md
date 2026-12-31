# A bench for challenging the results

Start with python -B tools/check.py from the root. It needs no ERP, credentials or network. Add --schema in a Python environment with jsonschema 4.18+ to validate the synthetic envelope. Keep Python assertions enabled. Use a fresh copy for modifications.

| Exercise | Command or entry | What you can challenge |
|---|---|---|
| Connected workshop | [Run a full journey](workshop.md) | Compare a terminal snapshot with the intermediate posting, removal and replacement allocation. Challenge the emitted events with four deliberate errors. |
| Quantity identification | python -B experiments/quantities.py | Compare 24 quantity contrasts. Change the competing rules and see when the preferred experiment stops being informative. |
| Incremental reconstruction | python -B verification/historical/prefix.py | Check 18 allocation histories and 182 split cases. Equal quantities can belong to distinct details. |
| Independent evidence | python -B verification/historical/guards.py | Eight possible worlds and 872 item permutations. Remove a dated unit witness and observe the unresolved pairs. |
| Payment identity | python -B verification/regression/payments.py | Allocate ten, restore the ten-unit debt and remove the edge. The removal must name the same payment. A draft endpoint and a changed origin must both be refused. |
| Release differences | python -B verification/regression/profiles.py | Feed one synthetic receipt through four historical projections twice. Older profiles use qty_done and separate movement quantities. |
| Version distance | python -B experiments/design6.py and python -B experiments/design10.py | Check adjacent WAL cursors, repeated details and equal payment countermodels. |
| Effective authority | python -B verification/historical/binding.py | Challenge a role binding with conflicting or missing evidence. |
| Masked discovery | python -B experiments/masked.py | See how a fully completed order leaves 12 roles and recognition timings possible. Replay five observed windows. |
| Active vs passive | python -B experiments/contrast.py | Compare six pairs of investigators from the 72 recorded probe scores. Change which evidence cards are available. |
| Evidence acquisition | python -B experiments/p13/analyse.py | Recalculate the surviving members of a supplied 128-policy family from ordered quotation packages. |
| Model discovery | python -B experiments/p14/analyse.py | Inspect the pricing and manufacturing alternatives remaining after each observation. |
| Stopping | python -B experiments/p15/analyse.py | Change read order in a copy of the registry and compare the first sufficient prefix. |
| Replay | python -B experiments/reproduce.py | Compare the three preceding analyses to frozen result digests. Re-evaluate each Phase 16 rule on its prefix and held-out examples. |

[Workshop scenarios](scenarios.md) · [Role cards](roles.md) · [Release evidence](validation.md)

The [random selection script](../experiments/randomize.py) replays the seeded Phase 13 choice procedure. The [schema generator](../contracts/generate.py) prints the expected workshop schema to standard output.

## A useful failure to reproduce

In [Phase 16](../research/reports/16.md), inspect the [revision curve](../research/scorecards/16-curves.csv). For pricing role B1, stage 3, the revised formula repairs one record while quote 10 regresses to eight cents instead of seven. The next revision fixes that discrepancy. It still misses three unseen quotes. Open the [archive](../experiments/p16/price.json) and the [later validation examples](../experiments/p16/price-validation.json) separately. Modify a rule on a copy. The scoring script should detect a changed forecast. The rules use rational arithmetic and a constrained grammar for reviewed inputs only.

## Where the records stop

Reports and protocols document all 16 phases. The [scorecards](../research/scorecards/) preserve measured costs and forecasts. The [registers](../research/registers/) project original propositions, dependencies, limits and counterexamples without local custody references. The [orders](../experiments/stand-orders.json) and [historical action plan](../experiments/stand-18.steps) specify longer journeys. The latter is a record of operator actions, not a standalone executable. [Historical intent checks](../verification/historical/intent.py) assume the corresponding full snapshot shape.

The archived experimental cases are retired from blind use. Recomputing a recorded decision sequence cannot regenerate the same AI responses, prove custody of withheld raw records, re-create all historical configurations or validate unrelated upgrades. Build a fresh study from the protocols, freeze predictions and give independent agents new cases. Never give current benchmark answers to participants.