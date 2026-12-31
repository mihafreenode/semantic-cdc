# Reproduction record

## Independent cold start

A second operator started from the 197-file release ZIP with a new npm cache and browser directory. The operator ran the offline suite, installed Playwright 1.62.1 from the lockfile and fetched the Chromium 151.0.7922.34 browser and headless shell. The host supplied Windows, Docker Desktop, Node and Python. No system Chrome or previously built ERP image was selected. Follow the [cold-start procedure](cold-start.md) to repeat the test.

| Odoo | Prior messages | Cold messages | Cold commits | Events | Business facts |
|---|---:|---:|---:|---:|---|
| 13 | 460 | 460 | 31 | 34 | Matched |
| 15 | 565 | 564 | 29 | 40 | Matched |
| 17 | 547 | 547 | 33 | 40 | Matched |
| 18 | 535 | 539 | 33 | 40 | Matched |

**Comparison.** Retain ordered groups of events in each nonempty transaction. Compare type, key and every data field. Ignore generated event IDs, transport metadata and empty transactions for that comparison only. Replay and framing checks still cover every transaction. On 15 the cold run had 14 updates to mrp_production where the previous run had 15. On 18 the cold stream repeated the relation metadata for stock_move and stock_move_line twice more each, adding four messages. The reasons for these differences remain unknown. Using message counts as a business assertion would have failed this reproduction.

**What changed.** The first 13 attempt reached login but timed out after 90 seconds waiting for the application menu with the default headless shell. A fresh company using the full downloaded Chromium channel passed. The run also differed in host load and timing, so the browser alone is an unproven cause. The guide now explicitly selects the full download. A supplemental WSL schema invocation on 15 exited unsuccessfully without a retained diagnostic. Repeating that check on unchanged evidence passed. The independent Windows replay and fault tests had passed on the first attempt. A new [browser check](../lab/check-browser.cjs) tests that setup and refuses an installed Chrome channel. It verifies browser startup, not the ERP login.

**Build isolation.** The coordinator provided an empty docker-container BuildKit builder. The operator exported complete PostgreSQL and Odoo 13 archives from the pinned upstream references, loaded them into the shared engine and checked their root filesystem layer lists against the archives. The other three packages came from the official dated URLs and passed SHA-256 verification. A wrapper redirected the build command to Buildx with --pull, --no-cache and scoped tags. It redirected Compose image references to those freshly loaded tags. The first parallel builds were stopped for disk pressure before loading. A second empty builder ran the builds serially. Base downloads could be shared within the campaign. The engine can deduplicate identical content at import.

**Limits.** This was one shared workstation with scoped commands and a fresh operator context. It did not test a newly installed operating system, four separate empty machines, an unmodified default-engine command sequence, a Git clone or each upstream mirror. This exercise reran the connected journeys and offline checks. The short live purchasing demo was covered by the earlier study. The release update adds documentation and the separately tested browser check. All tested lab, verification, contract and integration files retain their original bytes. Repository pins cannot guarantee future availability of external archives or identical APT dependency resolution.

## Earlier connected journeys with local images

A fresh operator ran the [full workshop](workshop.md) in a clean, allowlisted copy with no workspace history, prior evidence or installed Node modules. The operator ran npm ci, the offline suite, all four journeys and offline audits. The host supplied locally cached Docker images and installed Chrome. The four isolated projects ran concurrently. The operator inspected selected events and relied on automated checks for raw snapshots and return linkage. All four replay summaries matched the live results. The credit notes remained open. The operator received guide pages and scoped commands. Isolation relied on role instructions and a command wrapper on the same host. This was an export rehearsal before the first Git commit. It did not test a network clone or a cold build.

| Odoo | Commits | Events | Checkpoints | Movement details | Open invoice amounts in EUR |
|---|---:|---:|---:|---:|---|
| 18 | 33 | 40 | 27 | 16 | 336 → 234 → 0 → 102 → 0 |
| 17 | 33 | 40 | 27 | 16 | 612 → 404 → 0 → 208 → 0 |
| 15 | 29 | 40 | 28 | 16 | 864 → 432 → 0 → 432 → 0 |
| 13 | 31 | 34 | 30 | 18 | 648 → 423 → 0 → 225 → 0 |

Each invoice sequence covers posting, first payment, coverage, removal and reallocation. On 15 each payment was €432. The amount alone could not show which one was removed. The two production entries on 13 changed warehouse quantities together at closure. The later profiles had two completion events. Each release used a different retired order. Event totals alone cannot isolate a version effect.

The runner, contracts and adapters matched the independent copy by SHA-256. Documentation, catalogue, rendering, allowlist and an additional offline challenge script were updated separately. The coordinator used that script with JSON Schema validation against the four independent outputs. The expected failures were planned consumption substituted for actual usage, a swapped payment identity, a missing return and a suppressed invoice reopening. These are synthetic alterations to event copies. None is a finding about Odoo.

**Development failures** included looking up an inactive currency, passing an invalid partner creation argument and missing legacy receipt detail controls. Several in-flight development runs used earlier capture code that lacked a later evidence seal or count check. They failed acceptance and are excluded above. The clean runs used a single fixed implementation throughout.

## Earlier purchasing check

Local candidate evaluation, 31 December 2026. **Scope** — four clean Odoo companies, one purchase order per release. Each Playwright run confirmed the draft, recorded one committed transaction with eight decoded messages and reconstructed the intended 12, 12 and 48 units. See the [lab guide](lab.md). The first validation used already available dated images, Docker Desktop Compose 5.8.1, Windows Python 3.12.14, Node 24 and Playwright 1.62.1 with installed Chrome.

| Profile | First attempt | Recovery |
|---|---|---|
| 13 | Service refused the fixture call immediately after authentication | Wait for a second successful login. Fresh run passed. |
| 15 | Projected order-line updates triggered an overly strict rejection | Check identity and quantity on each update. Retained capture and fresh run passed. |
| 17 | Complete run passed | No release-specific correction needed in this run. |
| 18 | Direct navigation could not establish the supplier | Use the purchase menu and select the order by its reference. Fresh run passed. |

Sanitized [13](../examples/purchase-13/), [15](../examples/purchase-15/), [17](../examples/purchase-17/) and [18](../examples/purchase-18/) samples preserve the captured row values, order and transaction structure. Cluster identifiers, timestamps and WAL locations were removed or normalized. Browser excerpts retain the action and order reference. Product, supplier, document and line IDs belong to fictional disposable companies. The samples cannot prove the identity of the original source cluster.

## What passed offline

- Synthetic two-detail receipt under four historical mappings, repeated delivery, interruption, incorrect quantity and identity controls.
- Changes identified by candidate review. A draft journal could allocate a nonexistent payment. A later link change could cause removal to name a different payment. The maintained example now rejects both. Retained historical implementations are comparison material.
- Three frozen finite-analysis digests covering eight evidence packages each. Recorded Phase 16 models reproduced every submitted score on the published observation and validation sets.
- The portable scorecards support recomputation of selected metrics. They do not prove that a new investigator will choose identical experiments.

## Independent clean-room check

A fresh reviewer completed six exercises on the first attempt using a separate copy, the documented npm installation, locally installed Chrome and a fresh company from the newly built Odoo 18 image. Both examples, offline suite, installation, live confirmation and replay passed. The two event projections matched including commit cursor. Only guide pages and scoped command results were available to that reviewer. Access was instruction-limited in a shared host environment. The reviewer did not rebuild the image or install Chromium. Subsequent editorial and packaging updates were checked separately.

The coordinator built 18 from a new download, and 15 and 17 from retained official packages rechecked against their SHA-256 pins. All builds succeeded. The coordinator repeated the live purchasing exercise on the newly built 15 and 17 images. Both passed. The independent 18 run used the new 18 image. The 13 run used the locally cached official digest. A new registry pull of that image was not tested. No browser binary or container is embedded.

## Remaining limits

The quick purchase lab and [connected journeys](workshop.md) have separate acceptance checks. The latter use new disposable companies. The original snapshots, filestores and experimental sessions remain outside this release. No migration continuity, production throughput, source-assisted review or unrestricted historical qualification is claimed. Test new configurations separately.
