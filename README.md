![semantic-cdc — a laptop stand drawn on graph paper, with a question mark in place of its missing bracket](assets/workshop.png)

# semantic-cdc · From rows to business events

**Databases record changes. Applications give them meaning.**  
How much of that meaning can we recover automatically?

Twice we bought parts, made laptop stands and invoiced a customer. Twice the invoice showed **€376 due**. On the second run, we forgot to buy the brackets.

The integration faithfully reported the wrong purchase. Our fictional workshop ended up with **−10 brackets and −40 rubber feet**. [The very first pilot failed.](research/reports/01.md)

[Five-minute demo](#try-it-in-five-minutes) · [Live lab](docs/lab.md) · [Research notebooks](research/index.md)

## From rows to a receipt

When an application’s API leaves out a fact another system needs, can you recover it from the database? We use PostgreSQL change data capture (CDC) to observe committed changes during real Odoo workflows. Semantic modeling is the step where we decide which rows describe the same thing.

![Two details of four and six rubber feet reconcile with one movement of ten. The resulting events are one receipt and a stock increase of ten.](assets/receipt.svg)

One movement records ten feet. Its two details record four and six. Add all three rows and you’d count twenty feet even though only ten arrived. Our [rules](integration/semantics.py) count the details once, check the movement and reconcile the stock change. Only **StockChanged** updates the inventory projection.

AI agents propose explanations and design tests. A deterministic adapter turns verified changes into business events. We use formal methods to ask which explanations still fit and what observation could prove them wrong.

## Things we thought we knew

<!-- begin:examples -->
| Assumption | What actually happened |
|---|---|
| The right invoice balance means the workflow succeeded. | We forgot to buy the brackets. Both runs still showed €376 due. [Phase 1](research/index.md#phase-1) |
| Every completed movement has details. | A completed movement had zero demand and no detail at close. [Phase 15](research/index.md#phase-15) |
| PAID proves bank settlement. | Both payments were still unmatched. Clearance was unknown. [Phase 4](research/index.md#phase-4) |
| Faithful reconstruction proves the intended correction ran. | The workflow reversed the wrong payment. [Phase 8](research/index.md#phase-8) |
| A perfect fit establishes correctness. | The model missed two prices at 91% and 94% confidence. [Phase 14](research/index.md#phase-14) |
| A revised rule keeps the fixes we already made. | A previously correct seven-cent tax became eight cents. Replay caught it. [Phase 16](research/index.md#phase-16) |
<!-- end:examples -->

[More counterexamples](research/counterexamples.md) · [How we test a claim](docs/method.md)

## Choose a starting point

### Try it in five minutes

Python 3.11+ with SQLite. No server, network or AI account required.

```sh
python -B examples/receipt.py
python -B lab/reconstruct.py
```

Look for **GoodsReceived** with details 4 and 6, then **StockChanged** with delta 10. The second command prints **PurchaseConfirmed** from a sanitized PostgreSQL capture. **Confirmation and receipt are separate events.** The receipt example assumes positive movement details. The zero-demand finding above concerns a different historical profile.

### Run a real ERP experiment

[Install the lab](docs/lab.md) with Docker Compose, Node and Playwright. Then run one isolated company from the repository root.

```sh
python -B lab/run.py 13 ../trial-13
```

Watch for **PurchaseConfirmed**. Ready to build something? [Run the whole workshop](docs/workshop.md) with the matching image.

```sh
python -B lab/journey.py 13 ../stands-13
```

Follow a panel from a split receipt into a stand. Ship the order in two batches, correct a payment and take a return. Each run removes its services and leaves the evidence with you.

### Reproduce and challenge the research

```sh
python -B tools/check.py
```

[Repeat the finite analyses](docs/research.md), change a rounding rule, or try to make a reversal point to the wrong payment. The suite also checks all four historical receipt projections.

## Which experiment is worth paying for?

<!-- begin:highlights -->
In [one pricing study](research/reports/13.md), agents enumerated 128 possible policies. A carefully chosen quote settled all seven observable questions in each company for **3 experimental units**, versus 9 for the standard battery. Reading a quote cost one unit and creating one cost three. Both approaches reached the same coverage. The investigators had been given the model family.

[Later](research/reports/16.md), every final rule fit every quote its author had seen. The teams still missed **one to three of five** new quotes. Independent investigators were more useful on the factory floor. One had observed 55 feet recorded but only 54 reserved. Pooling that evidence ruled out the other’s prediction of 55 reserved without another experiment.
<!-- end:highlights -->

Small, scoped experiments. The results describe these cases and budgets. They cannot establish a general ranking of AI strategies.

## What runs today

<!-- begin:status -->
[Connected journeys](docs/workshop.md) cover one retired manufacturing and accounting case per release on new installations. [Cold-start instructions](docs/cold-start.md) and [validation results](docs/validation.md) cover fresh image and browser downloads. Migration and production use remain untested.

| Odoo | Order | Journey | Earlier study |
|---|---|---|---|
| 18 | Passed | Passed | Reference workshop |
| 17 | Passed | Passed | Matched replay |
| 15 | Passed | Passed | Qualified on follow-up |
| 13 | Passed | Passed | Corrected evaluator in first trial |
<!-- end:status -->

[Research notebooks](research/index.md) · [Architecture and contracts](docs/architecture.md) · [Reproduction record](docs/validation.md) · [Contributing](CONTRIBUTING.md)

Human-directed, AI-assisted research and engineering. [Semantic Core](https://github.com/mihafreenode/semantic-core) informed how we separate claims, evidence and checks. Original work is available under [Apache 2.0](LICENSE) where rights permit. [Attribution](NOTICE.md).