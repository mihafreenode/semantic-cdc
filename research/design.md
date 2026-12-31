> Original proposal, not current installation instructions. Scope evolved. Check the phase index for measured results.

# ERP Observation Lab

## How reliably can an AI agent reconstruct, validate and maintain the business meaning of an unfamiliar enterprise application using only customer-accessible evidence, and how reliably can it recognise the limits of its own understanding?

Phase 1 revision 3 · Research and execution plan · Awaiting review

**Primary outcome.** Determine which concepts, dependencies and predictions the agent can support, where it is confidently wrong, what it misses and when it correctly declines to infer. Never assume complete recovery. Compare declared confidence with independent findings. Recognizing indistinguishable histories is a useful outcome.

**Practical demonstration.** Test this first on one fictional manufacturer using Odoo Community 18. Recover receipt and invoice events from a starting snapshot and committed PostgreSQL changes. Check assembly, consumption, taxes, partial allocation and debt independently. Local JSONL simulates a queue. Established transformations run without AI. A working browser journey with incorrect consumer facts counts as a failure.

Use 17 and 15 for historical comparisons. Then take the original frozen 18 adapter forward to 19 before considering 13. Treat releases as a natural experiment in software evolution. The longer-term questions are how well agents predict silent changes before seeing a target, whether evidence accumulates usefully and how much reliable maintenance still requires human judgment. Measure cost throughout. Economic break-even is secondary. Transfer to proprietary systems with authorized database access remains a hypothesis.

### Reading guide

- Formal methods for semantic recovery proposes optional post-pilot studies of competing hypotheses, discriminating experiments, insufficient evidence and equivalence.

- Semantic recovery and uncertainty defines the primary study, evidence budgets, discovery depth, active experimentation, calibration, knowledge controls and academic foundations.
- Execution protocol defines falsifiable hypotheses, four integration layers, offline replay, the five pilot runs and scoring.
- Method and governance covers Semantic Core adoption, repository structure, authority, role separation and release boundaries.
- Future research backlog specifies prospective forecasts, cross-version learning, maintenance and economic comparisons. None expands the pilot.
- Original report is preserved for provenance. This revision supersedes its version order, scope decisions, estimates and pilot design. The two versions are coordinator material for future blinded studies.

**Evidence status.** This is a desk study of public manuals, vendor edition information and distribution listings. No ERP installation, ERP execution, schema inspection, CDC capture or white-box review took place. No application source, internal files, source history, tests, migration logic or implementation analyses were consulted. No Odoo implementation exposure was identified. The separate Semantic Core method checksum was verified. Prior model knowledge remains possible. All numbers below are designed inputs or predictions. All edition-specific execution paths are unverified. Keep this proposal with the study coordinator, outside future blind investigator sessions.

**Source access.** The web reader could retrieve indexed passages from Odoo manuals and edition pages but could not open many of those pages directly. The links identify the underlying public documents. The dated package indexes were directly readable. Recheck the relevant manual against each chosen build before treating a documented expectation as applicable.

## 1. What to study

Use one small company, one currency, one warehouse, one assembly bench and one normal operator login with the necessary app rights. Separate the administrator who prepares settings. Use English, UTC, a fixed business-date window, whole units, EUR rounded to cents, tax-exclusive pricing and one synthetic 20% purchase/sales tax rate with separate input and output accounts. Try the same generic chart in each edition. If unavailable, choose one shared installed localization before collecting results, document its defaults and override only through normal settings. No claim about tax compliance.

**Alder Bench Works** employs eight people. It buys finished parts from Larch Components on 30-day terms, assembles standard laptop stands in small batches and supplies North Quay Office on 14-day terms. Brackets and feet are cheap to replace. The panel is the bottleneck. Assembly staff count accepted stands at the bench and separately log damaged parts. Sales may promise part of a batch before the remainder passes inspection. This is a designed example of discrete assembly, with no claim to statistical representativeness. Recording materials used separately from accepted output is also standard practice in [Microsoft's production journal manual](https://learn.microsoft.com/en-us/dynamics365/business-central/production-how-to-register-consumption-and-output).

| Tracked item | Buy | Net unit | Net line | Per stand | Left after 10 |
|---|---:|---:|---:|---:|---:|
| P · finished birch panel | 12 | €12.00 | €144 | 1 | 2 |
| B · folding bracket | 12 | €6.00 | €72 | 1 | 2 |
| F · rubber foot | 48 | €0.50 | €24 | 4 | 8 |
| S · boxed stand | assemble 10 | sell €48 | €480 sold | output 1 | 0 after delivery |

The bracket includes its fasteners. Packaging and labour are outside the material calculation. The material standard is €20 per stand. Set standard costs to the listed amounts where available. Start at zero, use manual replenishment, single-step receipt/production/delivery, no tracking by serial or lot, no automatic inventory accounting where selectable. Avoid interpreting €200 of consumed material as a mandated ledger expense. Physical custody, cost and revenue are three separate observations.

Use purchase billing on received quantities and sales invoicing on delivered quantities. Request reservation at confirmation where available. Record effective product-level settings, journal payment methods and outstanding accounts before testing. Keep a distinct outstanding receipts and payments account where configurable for the main accounting arm. Capture untouched defaults separately. Record any inability to configure these choices as a compatibility result.

### What Community must demonstrate

Odoo's [edition comparison](https://www.odoo.com/page/editions) and [vendor explanation](https://www.odoo.com/blog/business-hacks-1/odoo-community-vs-odoo-enterprise-which-one-should-you-choose-for-your-business-2406) distinguish basic invoicing from comprehensive accounting. Versioned manuals describe the product family and can show paid features. Apply this boundary independently on every build.

| Status going in | Treatment |
|---|---|
| Community candidates | Confirm native Contacts, Sales, Purchase, Inventory, Manufacturing and Invoicing through the installed app list and actual actions. Require stock movements, a simple BoM and completion, posted bill and invoice, taxes, balanced entries and a linked partial customer payment for full pilot success. Read posting evidence through authorized SQL if menus are absent. |
| Conditional native features | Probe work orders, consumption editing, partial completion, backorder prompts, manual journals, outstanding-account setup and reconciliation separately. Record app, setting, role, visible action and result. A missing menu is insufficient proof of an edition restriction. |
| Enterprise boundary | Exclude comprehensive reporting, bank synchronization, OCR, advanced shop-floor displays, Quality and other paid extensions. A paid prompt is evidence about that route only. Ordinary work orders and a dedicated tablet interface are separate questions. |
| Third-party boundary | No OCA or marketplace accounting, reconciliation, manufacturing or automation extensions. They would change the object under study. If later wanted, compare a separately identified build against a clean native control. |

Classify each probe as demonstrated, configuration-dependent, blocked by rights, paid route, unavailable in tested configuration, failed automation or unknown. Check a fresh administrator session before attributing absence to the product. If a mandatory capability fails, report a partial result and try the next native build after freezing the failure. No SQL writes to simulate missing business events.

## 2. Journey catalogue and expected observations

Run A–D consecutively. Branch E–K from a clean replay of the indicated checkpoint. Never add quantities across branches. Capture before and after each meaningful action, including a rejected attempt. Use the same company references throughout, plus a unique order reference per run. A purchase for stock, a manual manufacturing order and a sale need not have direct document links. Distinguish observed references from allocations inferred by quantity and time.

| ID and starting point | Business action and prediction | Why it earns a place |
|---|---|---|
| A · empty company | Create both partners, payment terms, four tracked products and one BoM. Validate a one-unit recipe and prices, then freeze this baseline. In a separate replay change the selling price after drafting a quote and check both old and new lines. | Tests defaults, copying versus live dependencies, and stable identification when names or prices change. Only initial setup belongs in the pilot. |
| B · A | Confirm the three-line PO. Inspect ordered versus on-hand before receipt. Receive all, draft and post the vendor bill. Expect €240 net + €48 input tax = €288 payable. | Separates commitment, custody, liability and tax. Test which action creates each effect and what survives a refresh. |
| C · B | Confirm a ten-unit MO. Inspect availability and reservations. Finish ten using 10 P, 10 B, 40 F. Expect 10 S and the remainders above. | Tells planned demand from real consumption and identifies how finished supply and component issues become visible. Check whether completion spans commits. |
| D · C | Quote and confirm ten S. Check reservations, deliver ten, draft and post €480 + €96 = €576. Register €200 against this invoice and leave the difference open. Later register €376 and pay the supplier €288. | Distinguishes reservation, delivery, revenue, payment registration, allocation and clearing. €376 is the economic remainder after accepted allocation. Test the displayed residual separately. End pilot after €200. |
| E · A | Receive only 8 P and all B/F. Try billing before receipt, then bill received goods (€192 + €38.40). Request ten stands, observe the shortage of two panels, then receive the remaining four and bill €57.60 gross. | Connects supplier delay to factory availability and invoice eligibility. An empty proposal, warning, hard block and permitted negative stock are different findings. |
| F · B | Produce six of ten, retain four for tomorrow, then finish the remainder. Expect first use 6/6/24 and second use 4/4/16. Repeat declining the remainder if offered. | Tests whether outstanding production is represented by a successor, changed original or cancellation. Detects double counting when planned quantities survive completion. |
| G · first six in F | Sell ten. Reserve and ship six, invoice €345.60 gross, finish and deliver four, invoice €230.40. On a fork cancel only the undelivered four. | Separates a delivery backorder from a production backorder. Tests whether cumulative shipped, invoiced and still owed quantities converge without billing cancelled demand. |
| H · B | Scrap one cracked P at the bench, then build ten good units. Expect 1 P left. In another run consume 11 P for ten without separately scrapping, if permitted. | Identical final counts can hide different waste histories. Look for disposition, warning and authorization evidence. Never record the same loss twice. |
| I · C | Confirm an order for eight and a second for five against ten. Inspect both allocations. Cancel the first before shipment, then check availability before and after manual reassignment. | Reveals contention, release timing and whether a second order acquires stock automatically. A sequential test avoids concurrency noise. |
| J · D after posting, before payment | Accept two unopened returns. Inspect inventory and debt before issuing a €96 + €19.20 credit. Apply once. Expect two S in stock and €460.80 exposure. Fork a price-only €10 net credit with no return. | Separates physical reversal from financial correction. Check original posting retention, opposite tax effect, allocation and aggregate customer balance even if invoice residual stays unchanged. |
| K · B, independent probes | If locations are available, move four B from stores to bench, then count three there. Expect company total 12 then 11. Separately try a two-operation BoM, assembly then pack, for two S. | Tests location scope versus real shrinkage. Work orders earn a separate probe only if progress can be distinguished from material consumption and accepted output. Drop both before expanding infrastructure. |

For D, add one **paired payment** replay with no outstanding account if supported. Predict whether there will be a new journal entry, changed residual and changed status independently. For a reversible posting control use J first. Only if native manual journals are accessible and J leaves reversal semantics unclear, post and reverse a €15 reclassification between two expense accounts. Expect zero net effect with retained history. Avoid building a general ledger test suite.

**Accounting checks.** Under the proposed simple accrual settings, predict bill debits €240 purchase-side and €48 input tax against €288 payable credit. Predict invoice debit €576 receivable against €480 revenue and €96 output tax credits. With an allocated payment posting, look for €200 debit to outstanding receipts and credit to receivables. Check balance per posted entry, linked party, currency, direction and reconciliation evidence. A zero residual does not prove a bank cleared funds. Do not manufacture a bank statement to force a green status.

**Manual basis.** [Purchase policy](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/purchase/manage_deals/control_bills.html), [reservation at confirmation](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/shipping_receiving/reservation_methods/at_confirmation.html) and [sales policy](https://www.odoo.com/documentation/18.0/applications/sales/sales/invoicing/invoicing_policy.html) motivate B, D, E and I. [One-step production](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/manufacturing/basic_setup/one_step_manufacturing.html), [partial production](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/manufacturing/workflows/manufacturing_backorders.html), [scrap](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/manufacturing/workflows/scrap_manufacturing.html) and [counts](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/management/inventory_adjustments.html) motivate C, F, H and K. Compare [returns](https://www.odoo.com/documentation/18.0/applications/sales/sales/products_prices/returns.html), [credit notes](https://www.odoo.com/documentation/18.0/applications/finance/accounting/customer_invoices/credit_notes.html) and [journals](https://www.odoo.com/documentation/18.0/applications/finance/accounting/get_started/journals.html) for J.
## 3. Historical compatibility and selection

These are **candidate builds**, not verified pins. The links are official package indexes. Each date identifies the listed odoo_MAJOR.0.YYYYMMDD_all.deb. Verify bytes, provenance, dependencies and browser viability later. Approximate early-release snapshots make the sample reproducible once archived, but a patch-level defect can masquerade as a major change. Confirm surprises on a second dated build before generalizing.

| Priority | Community package candidate | Customer-facing evidence and comparison | Compatibility decision |
|---|---|---|---|
| 1 | [18 · 20250101](https://nightly.odoo.com/18.0/nightly/deb/) | [Goods with Track Inventory](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/product_management/configure/type.html). [Payments](https://www.odoo.com/documentation/18.0/applications/finance/accounting/payments/forecast.html) explicitly allow no payment entry without outstanding accounts. | Run A–D first. Probe both journal configurations. Try Debian 12 and PostgreSQL 16 as a hypothesis. |
| 2 | [17 · 20240201](https://nightly.odoo.com/17.0/nightly/deb/) | [Storable product](https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/inventory/product_management/configure/type.html) and [registration described as generating an entry](https://www.odoo.com/documentation/17.0/applications/finance/accounting/payments.html). [Shop Floor](https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/manufacturing/shop_floor/shop_floor_overview.html) is a separate interface. | Nearest backward transfer. Hold PostgreSQL constant if possible. Test control changes separately from posting changes. |
| 3 | [15 · 20220101](https://nightly.odoo.com/15.0/nightly/deb/) | [BoM operations](https://www.odoo.com/documentation/15.0/applications/inventory_and_mrp/manufacturing/management/bill_configuration.html) and [outstanding-account payments](https://www.odoo.com/documentation/15.0/applications/finance/accounting/payments.html) give pre-16 anchors. | First longer jump. Run A–D and F. Budget a separate distribution-era userland. |
| 5 | [13 · 20200301](https://nightly.odoo.com/13.0/nightly/deb/) | [With and without routings](https://www.odoo.com/documentation/13.0/applications/inventory_and_mrp/manufacturing/management/manufacturing_order.html) contrasts with later BoM operations. | Try simple production first, then K. Treat older runtime and browser compatibility as high risk. Fall back to 14 if blocked. |
| Diagnostic | [14 · 20210101](https://nightly.odoo.com/14.0/nightly/deb/) | [Operations on the BoM](https://www.odoo.com/documentation/14.0/applications/inventory_and_mrp/manufacturing/management/bill_configuration.html) provide a useful contrast with 13. | Use to localize routing changes or substitute for 13, preserving the failed result. |
| Diagnostic | [16 · 20230101](https://nightly.odoo.com/16.0/nightly/deb/) | [Partial MO and backorder guide](https://www.odoo.com/documentation/16.0/applications/inventory_and_mrp/manufacturing/management/manufacturing_backorders.html). | Bisect a 15–17 difference only if observed. |
| 4 | [19 · 20251130](https://nightly.odoo.com/19.0/nightly/deb/) | [Valuation guide](https://www.odoo.com/documentation/19.0/applications/finance/accounting/get_started/inventory_valuation.html) describes perpetual accounting shifting from movement postings to invoice-level impact and closing adjustments. | Run A–D forward regardless of valuation. Test perpetual valuation separately only if native controls permit. |
| Reserve | [20 · 20261204](https://nightly.odoo.com/20.0/nightly/deb/) | [Manufacturing backorders](https://www.odoo.com/documentation/20.0/applications/inventory_and_mrp/manufacturing/management/manufacturing_backorders.html) remain documented. | Preserve as an unseen forward target. No need for another full historical pass. |

The manuals identify **contrasts to test**, not the first release of a feature or proof of a particular database layout. A guide may have been updated after a selected package. Compare defaults first, then matched settings. Classify drift as UI, configuration, access, business rule, persistence representation, timing or unresolved. If an old build needs a different PostgreSQL major, repeat one neighboring Odoo version on both database majors where feasible. Otherwise mark that comparison confounded. Never carry a database across Odoo majors for this study.

## 4. Proposed experimental architecture

One offline Linux VM or isolated local container network at a time. A coordinator owns provisioning, capture and immutable storage. The investigator controls the browser and read-only evidence interface. The eventual reviewer gets a separate environment. No running stack is part of this proposal.

1. **Acquire once.** Follow [packaged installer guidance](https://www.odoo.com/documentation/18.0/administration/on_premise/packages.html) and [Community distribution listings](https://nightly.odoo.com/). Use an isolated fetcher for dated binaries, signed repository metadata where verifiable and matching OS package snapshots. Cache exact packages and dependencies privately. Record URLs, retrieval date, verification status, SHA-256, architecture, base image digest, locale, PostgreSQL, browser, Playwright and final image digest. A locally computed hash proves later byte equality only. Reject mutable latest tags and untrusted repacks. Rebuild offline twice. If dependencies cannot be obtained safely within one researcher-day per legacy target, record the blocker and move on. No source troubleshooting.
2. **Freeze fixtures.** Keep one clean configured company and one post-A baseline per build. Stop writers and scheduled activity, take a consistent database dump and matching filestore copy while quiescent, preserve roles/settings separately and hash the bundle. Odoo documents [filestore-inclusive backups](https://www.odoo.com/documentation/18.0/administration/odoo_sh/getting_started/create.html). Restore into a clean database and matching filestore namespace. Verify settings, zero stock, master counts, one attached test file by browser download and absence of old run references. Fresh session, no old replication slot or offset. Keep only the baseline and replay cheap prefixes.
3. **Observe without modifying the workload.** Separate read-only SQL and replication credentials from the app. Before starting writers, enable logical WAL and establish a fresh logical slot and consistent starting snapshot. Prefer native pgoutput, protocol v1, no streaming of in-progress transactions or two-phase decoding. Capture only covered published persistent tables. Inspect replica identities first. A blanket publication can break application updates/deletes on tables without identity. Use an explicit eligible set and publish a coverage manifest of omissions. If relevant tables are missing, withhold completeness claims and evaluate a separate logical decoding output plugin or separately labeled identity change on a clone. Never silently change replica identity. Compare a capture-off control.
4. **Validate the recorder first.** On a separate disposable database with the same server and decoder, exercise a committed multi-table write, rollback, update, delete, two overlapping transactions and disconnect/replay. Require complete commit groups, no rolled-back effects and idempotent reconstruction. Observe WAL retention and stop before disk exhaustion. See PostgreSQL [logical decoding](https://www.postgresql.org/docs/16/logicaldecoding-explanation.html), [publication constraints](https://www.postgresql.org/docs/16/sql-createpublication.html), [protocol](https://www.postgresql.org/docs/16/protocol-logical-replication.html) and [message formats](https://www.postgresql.org/docs/16/protocol-logicalrep-message-formats.html).
5. **Execute through Playwright.** Use roles, labels and business references. Record intended effect before acting, screenshots around transitions, [trace](https://playwright.dev/docs/trace-viewer), normal network request/response evidence, action ID, local monotonic times and UTC. Wait for business-visible completion, refresh, then check for late effects. Save read-only repeatable-read snapshots of relevant rows plus schema metadata, query text, snapshot identity and WAL watermarks. A watermark brackets activity, it does not identify a transaction. Record an idle window of equal duration and run only one operator initially.
6. **Correlate and compare.** Retain all covered transactions, including background writes. Associate actions using time windows, unique customer references, observed keys and changed quantities. Permit zero, one or many commits per action and ambiguous associations. Repeat with a changed quantity or omitted action. Reconcile decoded changes against the next snapshot, reporting unexplained rows. Compare business facts by reference, SKU, role, direction, unit and amount across versions. Never join versions by internal ID, document number, timestamp or transaction ID.

### Evidence contract

Each run has a signed or independently hash-anchored manifest with build and restore IDs, scenario revision, privileges, settings, model and prompt versions, time budget, start/end positions, evidence checksums and omissions. Use local append-only JSONL streams indexed by run ID, with binary screenshots and traces linked by hash.

| Stream | Minimum contents |
|---|---|
| actions.jsonl | Intent, observed action, attempt, times, browser evidence references, errors, request IDs and outcome after reload. |
| observations.jsonl | Snapshot or schema reference, relation and key, observed fields, UI values, units and exact decimal strings. Distinguish SQL null, missing, masked and unchanged large values. |
| cdc.jsonl | Decoder metadata and relation definitions, BEGIN with XID and final LSN, ordered changes with operation, relation, ordinal, available old key/tuple and new tuple, COMMIT with commit LSN, end LSN and server commit time. Preserve schema revisions and truncation messages. |
| claims.jsonl | Business proposition, version/configuration scope, UI and database mapping, evidence offsets, alternatives, prediction, confidence, falsifier, observed result and unresolved gaps. |

Only expose complete committed groups as durable facts. Flush through COMMIT before acknowledging its end position. Recover incomplete tails separately and deduplicate replays by cluster/restore lineage, commit LSN and change ordinal. Never use XID alone. Preserve raw replay evidence. Logical decoding is genuine WAL-derived CDC, with no promise of full old values, DDL, sequences, reads, unsuccessful attempts or filestore bytes. Schema snapshots and browser evidence fill different gaps. Snapshot differences and HTTP requests never substitute for CDC.

### Recovery as a measured result

On transfer, run the old journey unchanged once. Save the first failure and classify it before repair. Permit two bounded repairs per failed checkpoint. Reopen the document and check committed effects before retrying any write, especially after timeouts. Record changed locators, steps, agent calls, elapsed time and duplicate documents. Freeze browser repair separately from the semantic mapping. Even if every click succeeds, test old extraction rules against the new snapshots and CDC. Require a changed-input replay for each amended rule. Preserve unresolved failures instead of weakening assertions.
## 5. Blinding, evaluation and contamination

**Primary study after the pilot.** Compare independent investigations with manuals alone, schema alone, both, added snapshots, added committed changes and finally active experiments. Use ordinary identifiers and public customer documentation for the realistic condition. Test name masking, documentation gaps and undisclosed settings separately. Distinguish structural recognition, relationships, business concepts, lifecycle, causality, invariants, prediction and counterfactual reasoning. Score commissioned answers alongside spontaneous discoveries and missed dependencies. Measure when previous knowledge helps and when it anchors the investigator to obsolete interpretations.

**Discovery and transfer.** Cold discovery uses a fresh agent with a neutral business brief and permitted customer materials. Assisted discovery receives the previous frozen black-box findings. Maintenance additionally receives the executable adapter and browser journey. Compare them on the same restored target and budget. Never label the transfer arm blind to earlier versions. Keep this report, expected totals, source selection and reviewer materials out of all investigator prompts. The coordinator commits hidden values before discovery and reveals them only after the relevant freeze. A human can operate that role without another researcher.

| Threat | Practical control and residual risk |
|---|---|
| Model pretraining may include Odoo code, forum answers or tests | Freeze a no-tools prior prediction before providing documentation or database access. Label every assertion prior, documented, observed, inferred or unknown. Score the prior separately. Reject uncorroborated remembered table names as evidence. Randomize products, quantities and settings. A second model or independent clean run tests sensitivity. No method proves the model has forgotten Odoo. |
| Public search leakage | Use a curated allowlist of customer manuals, release notes and documented APIs with dated snapshots and hashes. Exclude developer internals, source links, community answers, training repositories and unrestricted search snippets. Log every retrieval. Evidence from PostgreSQL metadata is allowed, but do not follow embedded references into internal files. |
| Browser and installer leakage | Installation runs in a separate account with no investigator shell, package mounts, container access or app logs. Expose normal business traffic, never inspect downloaded scripts, source maps, debug assets or server tracebacks. Filter trace resources and error bodies before agent access. Restrict SQL to schema, metadata and data without server file access or executable definitions. If exposure occurs, quarantine the run and record channel, timing, affected claims and clean rerun ID. |
| Reviewer feedback, shared memory and temporal leakage | Separate identities, directories, tool permissions, chat histories, caches and retrieval stores. No shared agent memory. Freeze all intended blind targets before releasing feedback to the coordinator. If feedback arrives sooner, use a fresh coordinator brief and new investigator isolated from corrections. Keep future target selection independent of reviewer hints. |
| False causality and selective reporting | Preserve failures, idle runs, rejected actions and negative controls. Separate visible outcomes from evidence of persistence. Mark correlations uncertain when multiple explanations fit. Report timeouts and blocked capabilities in denominators. |

**Freeze protocol.** Before each holdout, lock the prediction set, queries, scenario, allowed evidence inventory and confidence levels with hashes and a timestamp in a coordinator-controlled read-only archive. Then seal actual results, raw evidence and final interpretations as a second immutable bundle. Only after sealing may a separate reviewer inspect the matching source, history, tests and migration logic. Have the reviewer first list expected dependencies independently, then adjudicate the frozen claims against the actual build, configuration and observed evidence. A possible code path alone does not establish that it ran. Keep review notes in a separate restricted store. Append corrections by original claim ID, reason, reviewer evidence and corrected scope. Preserve original scores. Never feed corrected artifacts into a future blind arm.

**Scorecard.** Pre-register a finite list of business questions before discovery. For each, score the business result, proposed persistent identifiers/joins and transaction interpretation separately. Require a reproducible extraction from new records, a UI cross-check where visible and an explicit coverage limit. Report correct, wrong, abstained, blocked and unresolved counts. Precision is correct divided by adjudicated attempts. Supported recovery is evidence-backed correct answers divided by all applicable questions, including abstentions. For calibration analysis, answer coverage is the fraction answered. Report blocked and disputed items separately and count high-confidence errors. For review-only missed dependencies use a separate count, since the finite checklist cannot measure universal recall. Track unchanged replay success, time and attempts to repair, silent semantic failures, evidence volume and human interventions. Repeated runs test repeatability only. They do not establish population reliability.

## 6. Roadmap, cost and limits

Estimates are planning ranges, with six focused human hours per day. Use sequential runs on ordinary hardware. Only Stages 1–2 are proposed for the next authorization.

| Stage | Researcher-days | Decision |
|---|---:|---|
| 0 · design | current | Review protocol and experimental pin. |
| 1 · isolation, baseline, capture | 4 | Verify reproducibility and safe capture before evaluating meaning. |
| 2 · discovery, adapter and blind replay | 6 | Stop at the shared ten-day ceiling. Require the protocol gates. |
| 3 · historical 17 and 15 | 6–10 | Run comparable A–D, then F and J where feasible. Include paired payment settings and separate automation from semantic drift. Freeze historical cohort. |
| 4 · prospective 18 → 19 | 5–9 | Compare isolated prediction, discovery and maintenance arms. Score silent failures and human effort. Keep 18 unchanged until the first replay. |
| 5 · review and synthesis | 2–3 plus 2–4 independent reviewer-days | Preserve original scores, corrections, unsupported cases and economic findings separately. |
| Optional historical challenge | 1–3 | Time-box 13 after 19. Limit legacy provisioning to one day. Use 14/16 only to answer a named diagnostic question. |

Follow the subsequent study sequence after Stage 2. First assess evidence contribution on 18. During historical work investigate hidden configurations and undocumented meaning. Test anchoring during the prospective comparison and score omissions at review. Opaque identifiers are an optional control. An independent synthetic application remains a future idea only.

Allow **23–32 researcher-days** through the main forward comparison and synthesis, plus independent review. This base estimate excludes the additional semantic comparison sessions and their adjudication, optional legacy work, replications, method ablations, formal verification and publication. Re-estimate after the pilot. Preserve the ten-day cap by stopping with a documented partial result if necessary.

Maintain a time and resource ledger from day one. Separate provisioning, initial discovery, adapter construction, human verification, unattended repeat execution and later upgrade work. Measure active human minutes, required expertise, decisions, hints and corrections, agent execution seconds, elapsed time, token use and actual fees, CPU time, peak RAM, disk peak and retained evidence bytes. Keep shared setup costs visible. Use the economic analysis only after comparable results exist.

**Workstation budget.** Start with 4–8 CPU cores, 16 GB RAM minimum target, 32 GB comfortable, 60–100 GB free SSD. Allow roughly 6–10 GB RAM for one stack and browser, 10–20 GB for images and baselines per active version and 0.1–0.5 GB per traced run. Forty runs at that rate use 4–20 GB before WAL. Measure the first three runs and revise. Keep at least 15 GB free, alarm at 2 GB retained slot WAL and halt the workload at 5 GB or the free-space floor. Archive inactive builds offline. Budget 30–60 agent minutes per journey attempt initially, cap retries and record tokens and actual fees. Pricing depends on the selected model. No GPU or cloud service is assumed.

**Operational risks.** Keep historical services off the public network, bind only to the isolated lab, block outbound email and integrations, and use synthetic credentials. Raw traces and decoded rows may contain sessions or secrets. Restrict and encrypt originals, release sanitized copies and test redaction. Avoid date-sensitive defaults, unattended replenishment, real bank feeds and overlapping users. Capture every changed setting. Preserve unexplained differences when a matching configuration cannot be achieved.

**Explicit exclusions.** No Kafka, TopicGraph, production connection, custom Odoo module, application instrumentation, migration exercise, paid edition comparison, statutory filing, bank integration, full costing, payroll, multi-company or currency, subcontracting, serial genealogy, multi-level BoMs, advanced planning, load testing or general-purpose event platform. No attempt to infer every database relationship. The first deliverable after approval should be evidence about a single commercial cycle.

## 7. First bounded experiment and review decisions

**Run A–D on Community 18 only, stopping after the first customer payment.** Use a capture-off control, two identical captured runs, one parametric holdout and one structural holdout splitting a receipt. The day-by-day protocol is the governing execution plan. The repeated pilot ends before final customer settlement, supplier payment, configuration comparisons or upgrade prediction.

Before revealing the holdout, require predictions for ten questions.

1. When do ordered materials become on-hand, and where is that quantity observable?
2. Which posting establishes supplier debt and input tax?
3. Which facts distinguish a planned MO from completed output?
4. Which components actually leave available stock and in what quantities?
5. Does sale confirmation reserve stock without reducing physical custody?
6. Which action makes the sale invoiceable and reduces custody?
7. How do invoice revenue, tax and receivable balance?
8. What amount remains economically due and what residual and status does the UI display?
9. Does registering the payment create a posting under these settings, and what links it to the invoice?
10. Which commit groups support these conclusions and which links remain ambiguous?

A prospective variation is reserved. Design a fresh contrast before evaluating new participants.

**Gate.** Require at least eight supported business answers out of ten on each holdout, exact required event reconstruction, reproducible state checks and no high-confidence error about inventory or money. Report structural, transaction and event scores independently. Apply all stopping rules. A missing or ambiguous payment link cannot be repaired by guessing. Preserve failed attempts.

### Remaining owner decisions

1. **Pilot acceptance.** Approve GoodsReceived and customer InvoicePosted as the two required queue outputs, with manufacturing and accounting mandatory as reconstructed states and completion/allocation events investigative? This keeps the split-receipt holdout within the ceiling.
2. **Method pin.** Accept the verified unreleased Semantic Core commit for this cohort and defer any update until comparison is complete?
3. **Isolation.** Authorize the named disposable A–D cases and separate scorer role at the next stage? I recommend keeping reviewer feedback sealed through 19. Assign an independent reviewer before adjudication.
4. **Economics.** Which labor-rate ranges and human-led comparator should govern the later cost analysis? Until chosen, report measured units and sensitivity only.
5. **Public release.** Approve or revise the proposed licensing split before any public export. This decision can wait until the first results.

**Stop for review.** No ERP distribution was fetched, no laboratory was provisioned and no adapter, automation or reviewer investigation has begun. No publication is authorized.
