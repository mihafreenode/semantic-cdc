# A capture is an observation

| Layer | Input | Responsibility |
|---|---|---|
| Capture | PostgreSQL logical decoding | Pair slot and snapshot, retain committed transaction boundaries. |
| Semantic model | Rows and prior state | Define identity, scope, relationships, transitions and unknowns. |
| Adapter | Verified input plus mapping | Emit deterministic, versioned envelopes or refuse insufficient evidence. |
| Assurance | Independently observed effects and declared intent | Test both faithful reconstruction and the business action itself. |

Event sourcing starts with the application's own domain events as the authoritative history. This project reconstructs a limited downstream history from the records an existing application happened to keep. Several explanations may be observationally equivalent.

## Three paths through this repository

**The live order** — [Compose](../lab/compose.yaml) → [fixture](../lab/fixture.py) → [paired enrollment](../lab/observe.py) → [browser](../lab/confirm.cjs) → [pgoutput](../lab/pg.py) → [independent projection](../lab/reconstruct.py). A narrow, single-use order model checks the draft, unchanged identities and quantities, and exactly one transition in a bounded capture. The contract is purchase-demo/1. This path does not use a production checkpoint store.

**The live workshop** — [Company](../lab/company.py) → [Playwright](../lab/drive.cjs) → [checkpoint and slot observations](../lab/history.py) → [per-release adapters](../integration/historical/) → [intent and replay checks](../lab/audit.py). The [workshop guide](workshop.md) connects actual executions to the workshop/1 contract. Only the projected business tables begin empty. The SQL observer checks that precondition before accepting the historical adapters’ empty baseline. Selected configuration IDs are recorded independently.

**The retained-state example** — [fixture generator](../examples/receipt.py) → [SQLite store and outbox](../integration/adapter.py) → [event rules](../integration/semantics.py) → [workshop/1](../contracts/CONTRACT.md). A fingerprint binds a framed batch and previous cursor. The transaction contains both fact changes and outbox events. An interruption before commit rolls both back. An identical redelivery can replay safely. The example accepts an empty synthetic baseline and an exact role mapping. It does not import live purchase-demo data.

[Historical adapters](../integration/historical/) preserve earlier mapping decisions and failure modes with an empty synthetic opening. Do not deploy them. The current example is stricter about payment links and numerical precision. Both rely on trusted, complete input with mapped company, account, currency and location roles. Values such as account 7 and location 8 are disposable fixture keys. Rebind and requalify them for a different installation. The public codes are not a supported API.

## Why this platform?

The freely available, open-source [Community edition](https://www.odoo.com/page/editions) spans several historical releases. Purchasing, inventory, manufacturing, sales and accounting interact inside one company. PostgreSQL [logical decoding](https://www.postgresql.org/docs/current/logicaldecoding-explanation.html) lets an authorized observer follow changes without modifying the ERP. Source availability allows a later independent check. The investigations described here excluded application source and implementation history. Neither the research question nor the separation of evidence from interpretation depends on this particular vendor.