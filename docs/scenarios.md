# Three workshop notebooks

For the connected, executable version of these themes, follow the [four-release workshop](workshop.md). The contrasts below have separate quantities and purposes.

## Purchasing · automated

A fictional supplier offers panels, folding brackets and rubber feet. Purchase 12, 12 and 48 at unit prices 12, 4 and 1 in the company currency. The pre-tax arithmetic is 240. The published order experiment verifies confirmation, identity and quantities only. It makes no claim about the configured tax or ledger. [Run it](lab.md).

## Manufacturing · contrast to try

Start another disposable company. Plan eight stands with six feet per stand. Record three stands and 22 feet on run one. At standard usage, the remaining five stands need 30. Compare 48 planned with 52 recorded. Observe reservations separately from physical stock, inspect movement parents independently of details and compare before and after close. The [retired examples](../experiments/p16/factory-validation.json) give the specific observations. Their inputs and nine output coordinates are defined in the [Phase 16 report](../research/reports/16.md) and below.

Inputs are planned quantity, first output and first recorded consumption. Coordinates are first warehouse depletion, recorded foot detail quantity, remaining stands, pre-close depletion, pre-close detail quantity, reserved quantity, final depletion, completed foot parents and zero-demand completed foot parents without details. Null means hidden. A reason for a variance requires additional evidence.

## Accounting · independent manual replication

For a fresh, synthetic scenario choose a single EUR company, each units, tax-exclusive prices, line rounding to cents, a 20% sales tax, one receivable installment, a sales journal and an inbound manual payment journal with a receivable counterpart. Invoice ten stands at €48 each. Expect €480 net, €96 tax and €576 due after posting. Register two €288 partial payments, preserving their distinct posting and allocation IDs. Observe €288 then zero due. Remove the **first** allocation, leaving the second intact. Expect €288 due and an available credit of €288. Reapply the first credit and expect zero due and a new edge. Verify independent evidence before asserting bank clearance.

Those numbers are an experiment design. The first historical pilot paid €200, hence €376 due. The [automated financial regression](../verification/regression/payments.py) uses a smaller synthetic ten-unit example. Historical [stand orders](../experiments/stand-orders.json) deliberately vary quantities. Do not mix the expected outcomes across fixtures.