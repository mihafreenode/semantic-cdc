# Follow a stand through the workshop

Use the [installation guide](lab.md) through **Install** first. Run `python -B lab/build.py VERSION` for each missing image, replacing VERSION with the release number. The same pinned PostgreSQL image and Playwright install serve both labs. Use the repository root, an unoptimized Python interpreter and a fresh output directory per run. Start with one profile. Run serially on a small workstation.

```sh
python -B lab/journey.py 18 ../stands-18
python -B lab/journey.py 17 ../stands-17
python -B lab/journey.py 15 ../stands-15
python -B lab/journey.py 13 ../stands-13
```

The runner configures an empty company through XML-RPC before public browser access. It configures EUR pricing, a generic chart, 20% taxes, supplier and customer terms, three materials and a recipe. One stand needs a panel, a bracket and four rubber feet. Legacy profiles install the chart in a second pass and enable receipt details. The 18 profile assigns outstanding accounts. Each Playwright script creates the business documents through the English interface. Dates follow the UTC run day.

1. Order materials, split the panel details and leave some stock on backorder. Receive the balance and post the supplier bill.
2. Start a production run, use extra feet during the first batch and finish the balance. Check physical stock between actions. In the 13 profile both entries precede one final stock posting.
3. Quote the stands, confirm the sale, check reservations and ship twice. Invoice the delivered goods.
4. Register two payments, remove one allocation and restore it. Check the original and replacement links. On 15 the amounts are identical. Choosing by amount would be guesswork.
5. Receive a partial return against the first delivery and issue the corresponding credit note. The return and the credit are separate actions.

| Release | Stands | First batch | Extra feet | Invoice EUR | Undo payment | Return | Events |
|---|---:|---:|---:|---:|---:|---:|---:|
| 18 | 7 | 3 | 1 | 336 | first | 1 | 40 |
| 17 | 12 | 7 | 2 | 612 | first | 3 | 40 |
| 15 | 15 | 9 | 2 | 864 | second | 2 | 40 |
| 13 | 12 | 5 | 3 | 648 | first | 2 | 34 |

## Read the evidence

Read the printed summary and open `events.jsonl`. Each workshop/1 envelope represents a committed transaction, possibly with an empty event list. Follow the invoice key from InvoicePosted through OpenAmountChanged. Compare `full.jsonl`, `undo.jsonl` and `redo.jsonl` against PaymentAllocated and AllocationRemoved. Compare MaterialsConsumed with the recipe and `produced.jsonl`. Recheck offline after the containers have gone.

```sh
python -B lab/audit.py 18 ../stands-18
```

Use the matching version and folder. Keep the entire folder together and outside Git. The seal detects accidental input edits. It is local and unsigned. To check a failure, read the last intent in actions.jsonl and the console error. A failed click may have committed. Preserve the directory and rerun in a new one. After a host crash follow [cleanup](lab.md#troubleshooting-and-cleanup) with lab/workshop.yaml and set LAB_MODULES to base for cleanup only.

## What the checks establish

[Enrollment](../lab/history.py) creates a publication over 13 business tables, exports the new pgoutput slot snapshot and refuses any nonempty opening in those tables. Configuration is outside this projection. Separate repeatable-read SQL snapshots follow browser checkpoints. With writers stopped, compare the initial slot cursor, message and boundary counts on two peeks and the final row identity set. [Audit](../lab/audit.py) exercises the released historical adapter, interrupts a transaction containing a delete, reopens SQLite, redelivers the stream, and compares the resulting envelopes with a clean replay. It checks document identities, quantities, allocation endpoints, balances and selected unchanged fields against a separate expectation table and database observations. Events are written after verification. The short purchasing demo uses a different contract.

These are retired regression inputs with fixed selectors, English labels, location and account profiles, action routes and document order. The scripts assume a blank database, one warehouse and no concurrent writers. They do not replicate a blind trial, qualify arbitrary configurations, prove lossless capture against a malicious producer or test a continuously acknowledged replication slot. No bank statement, bank settlement, supplier payment, cash refund, valuation audit, migration or statutory tax compliance is inferred. IDs, dates, transaction counts and cursors can vary. Preserve commercial checks when changing a selector. Change both the plan and the corresponding versioned steps deliberately when testing different business intent.

## Challenge a result

```sh
python -B verification/workshop.py 18 ../stands-18
```

This checks checkpoint order, matches envelopes to commits and reconciles movement details and invoice items with terminal SQL rows. It then changes copies of the output in memory. It substitutes planned consumption for actual usage, attributes a correction to the other payment, omits the return and suppresses the reopened balance. Each must fail. Add `--schema` with jsonschema 4.18+ installed to validate every original envelope against the [contract](../contracts/CONTRACT.md). On 15, swapping the payment leaves the amount unchanged. On 13, the partial production record is visible in partok.jsonl before physical posting. These contrasts need intermediate evidence even when closing balances look right.
