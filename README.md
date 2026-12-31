![semantic-cdc — a laptop stand drawn on graph paper, with a question mark in place of its missing bracket](assets/workshop.png)

# semantic-cdc · From rows to business events

**Databases record changes. Applications give them meaning.**  
How much of that meaning can we recover automatically?

Your ERP shows a paid invoice. Can you tell whether someone removed a payment yesterday and put it back a minute later?

We use **change data capture (CDC)** to reconstruct business events that an existing application may leave out of its API. We’re testing how much of that work AI agents can do, and which rules carry over between releases.

Our [first pilot](research/reports/01.md) started with a fictional manufacturer of laptop stands. Two runs ended with **€376 due**. On the second run, we forgot to buy the brackets. The integration faithfully reported the wrong purchase. The workshop finished with **−10 brackets and −40 rubber feet**.

[Five-minute demo](#try-it-in-five-minutes) · [Follow an order](#follow-an-order-through-the-workshop) · [Live lab](docs/lab.md) · [Research notebooks](research/index.md) · [Try another system](docs/agent-guide.md)

## What worked?

| Question | What the experiments showed |
|---|---|
| Can the same event contract span releases? | [Four fresh installations](docs/validation.md) reproduced the workshop on Odoo **13, 15, 17 and 18**. Each needed its own mapping. We haven’t tested an in-place migration. |
| How much did the agents recover? | On [two unseen Odoo 17 journeys](research/reports/06.md), both a fresh investigator and a maintenance agent recovered **80/80 expected events** with **0 mismatches in 664 fields** each. Preparing the lab took substantial engineering. |
| Do the checks catch silent errors? | In a [retrospective test](research/reports/08.md), stronger checks raised detection from **5 to 7 of 8** planted faults. Independent reconstruction caught the swapped products. |

<!-- begin:highlights -->
**Can formal methods save experiments?** With a supplied pricing model, agents searched 128 possible policies. In [two companies](research/reports/13.md), one carefully chosen quotation per company answered all seven observable questions. It cost **3 experimental units per company** against **9** for the standard battery. These units measure evidence acquisition, not money.

**What still goes wrong?** In a [later trial](research/reports/16.md), every final pricing rule fit every quote its author had seen. Each missed at least one of five new quotes. A clean replay is a reason to try a fresh case.
<!-- end:highlights -->

## How it works

![During investigation, agents compare explanations against observations and test a mapping. During replay, a deterministic adapter applies that mapping to committed changes and emits events.](assets/discovery.svg)

**Semantic modeling starts with a question.** Does this field mean ordered, received or consumed? Agents look at the schema, documentation and workflows, then [order 20, receive 12 and consume 8](research/reports/03.md) to see which interpretation holds. The [black-box studies](docs/method.md) excluded application source code and implementation history.

**During replay**, the adapter applies explicit rules. Each committed transaction produces one JSONL record, sometimes with no business events. **No AI call is needed per transaction.** In [event sourcing](docs/architecture.md), the application records events as its history. Here we infer them from the records it kept.

## From rows to a receipt

A supplier delivers ten rubber feet. The database records one movement of ten and two detail rows of four and six. How many feet arrived?

![Two details of four and six rubber feet reconcile with one movement of ten. The resulting events are one receipt and a stock increase of ten.](assets/receipt.svg)

Adding all three rows gives twenty. The [receipt rules](integration/semantics.py) count the details once and check their sum against the movement. Consumers see **GoodsReceived** and **StockChanged**. Only the latter updates inventory.

## Follow an order through the workshop

All four live journeys follow the same business process. In the Odoo 15 run, the customer pays twice in equal amounts. Can the integration tell **which payment** we unlinked and restored?

[![Odoo 15 workshop. Receive 12 brackets and then 8. Build 15 stands using 62 rubber feet. Ship 11 and then 4. Invoice €864, remove and restore the second €432 allocation, take back two stands and issue a separate credit.](assets/journey.svg)](docs/workshop.md)

[Compare the four journeys](docs/workshop.md) · [See the checks](lab/audit.py) · [Run the workshop](#run-a-real-erp-experiment)

In Odoo 13 the workshop records both production entries before a single stock posting. The other three runs post stock in two batches. Here’s what to look for in each run’s `events.jsonl`.

| Odoo | Stands shipped | Invoice | Allocation corrected | Stands returned | Events |
|---|---:|---:|---|---:|---:|
| 18 | 4 + 3 | €336 | First | 1 | 40 |
| 17 | 8 + 4 | €612 | First | 3 | 40 |
| 15 | 11 + 4 | €864 | Second | 2 | 40 |
| 13 | 7 + 5 | €648 | First | 2 | 34 |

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

## Is this specific to Odoo or PostgreSQL?

**The working lab uses both.** We chose the free, open-source Odoo Community edition for its historical releases and connected purchasing, manufacturing and accounting workflows. PostgreSQL logical decoding lets us observe committed changes without modifying Odoo.

| What you can take with you | What you’ll need to establish again |
|---|---|
| A way to [test competing explanations](research/phase13-catalogue.md) | Your application’s rules, identities, units and document states |
| [Intent checks](research/phase9-business-intent.md) and [model replay](research/phase16-guidance.md) | Independent evidence of what should happen and what actually happened |
| The [transaction and event design](contracts/CONTRACT.md) | How your database provides a consistent starting point, commit order and gap detection |

The Playwright workflows and mappings depend on Odoo. The capture code depends on PostgreSQL. **Other products and databases are untested.** Even another Odoo installation needs its configuration checked.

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

### Try the method on your own application

Pick one question your API struggles to answer. For example, can you tell which of two identical payments was removed?

> Read the [agent guide](docs/agent-guide.md). Propose two explanations that fit what we know, then design the cheapest observation that would distinguish them. Tell me what would still be uncertain. Start with a plan only.

The guide includes a worked example and prompts for planning a trial, challenging a mapping and testing an upgrade.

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
