# Workshop business events · version 1

One UTF-8 JSON object per line, LF terminated. [Machine schema](workshop-v1.schema.json) is normative for shape. This document governs meaning. A new source connector must preserve these meanings or stop. Source schema versions never select a consumer interpretation. Version 1 is closed. New event types, fields or semantics require a negotiated contract version.

## Transport

One line is one complete committed transaction, even if events is empty. Source is a globally assigned immutable epoch identifier for one database lineage, restore, starting snapshot and mapping generation. Never share it between copies. Cursor and previous are opaque unsigned decimal strings. The first previous is the agreed snapshot cursor. Subsequent previous must equal the preceding cursor. Transaction is diagnostic and may wrap. Apply a line atomically with the consumer cursor. Skip only a byte-identical duplicate at a previously applied source and cursor, reject conflicting content and stop at gaps. Ignore an unterminated tail pending redelivery. A producer may redeliver. No distributed exactly-once guarantee is implied.

Event identity is source/cursor/type/key. Source excludes slashes. Keys are stable within a source and entity domain. Treat all identifiers as strings. Compare quantities as exact decimals and monetary amounts as nonnegative magnitudes in the named currency. Only stock deltas are signed. Within one line all effects are simultaneous. Array order is deterministic for the same input but has no causal meaning. Retain the envelope with the events.

## Domains

| Type | Key and interpretation |
|---|---|
| GoodsReceived | Transfer of accepted supplier goods into custody. priorTransfer references a predecessor when the operation was split. |
| GoodsDelivered | Transfer of actual goods out to a customer. |
| GoodsReturned | Customer goods taken back. Each returnedMovement references an earlier outward movement. No implied financial credit. |
| MaterialsConsumed | Production order. Actual raw quantities executed in this completed batch, including confirmed variance. |
| ProductionCompleted | Production order. Actual output. Group and sequence describe a batch family, without asserting direct genealogy. |
| StockChanged | Product. Net physical delta at location in the transaction. Apply only this event to the on-hand projection. Do not also sum transfer or production quantities into that projection. No reservation or valuation promise. |
| SupplierBillPosted | Commercial document. Increases supplier liability. |
| InvoicePosted | Commercial document. Increases customer receivable. |
| CreditNotePosted | Commercial document. Reduces net sales by positive magnitudes. invoice references the original invoice. No evidence of cash disbursement. |
| PaymentPosted | Payment. Incoming registration with a balanced posting. posting references its journal document. No bank clearance assertion. |
| PaymentAllocated | Allocation. Links one payment credit to an invoice debit. Add this amount once. |
| AllocationRemoved | Same allocation key and original endpoints and amount. Remove the active edge, preserving its history. A new application has its own identity. |
| OpenAmountChanged | Commercial document. Replace the open magnitude and coverage status after all committed changes. Treat credit balances separately from invoices and payables. covered means covered in this ledger. |

Transfer and production lines are executed details. A movement may occur on several lines. Sum by typed detail identity once, preserving movement and order-line references. Use separate namespaces for transfer, production, movement, detail, party, item, product, journal line, commercial document, payment and allocation. Documents and payment postings share the journal document namespace. Items on commercial postings represent commercial lines and carry net amounts. A null link conveys no evidenced value. Amounts use EUR, quantities use each, and this profile reports one internal warehouse.

Events assert observed activity only. Intent, authorization, external settlement, deleted facts without a baseline, undocumented configurations and business causation require separate evidence. A blocked source produces no line for the offending commit. Never treat a stopped stream as proof of business inactivity.
