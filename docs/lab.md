# Set up the lab

Choose the quick purchase below or the [full manufacturing and accounting journey](workshop.md). Both use the same prerequisites. For an independent test without cached images or a preinstalled browser, follow the [cold-start procedure](cold-start.md). Repeat the build command with 15, 17 or 18 for each additional version.

**Goal** — turn a real order confirmation into one checked event. No production connection, browser extension, AI key or hosted service is required. The experimental company buys 12 panels, 12 brackets and 48 rubber feet. Each run gets an empty company and a new PostgreSQL cluster.

## Before you start

Use a dedicated local Docker host with Linux x86-64 containers, Docker Compose v2 with --wait or later, Python 3.11+ including SQLite, Node 22+ and npm. Tested on Windows with Docker Desktop, Node 24, Python 3.12 and Chrome. Linux and WSL are intended targets. Windows paths should stay short. ARM and remote Docker contexts are untested. Budget 4 cores, 8 GiB available memory and 15 GiB free disk for one profile, more for multiple images. Allow several minutes for initialization and longer for a first build. These are planning allowances.

Use a clean checkout. Work from its root. Keep output outside the checkout. Use an isolated workstation without untrusted local processes. Historical images are research specimens. The database uses trust on an internal per-run Docker network, with no mapped port. The app has no external route. Its factory account is rotated inside the container before a forwarding service exposes a temporary loopback-only browser port. No external traffic should reach this lab. Do not mount real data or reuse a service.

## Install

```sh
docker compose version
docker pull postgres@sha256:f377d590e5474681d4d7838635031a2b50647923b7abfa803ce9b5ff35d5c663
npm ci --prefix lab --ignore-scripts --no-audit --no-fund
node lab/node_modules/playwright/cli.js install chromium
python -B lab/build.py 13
```

For the full Playwright download set `$env:LAB_BROWSER = "chromium"` in PowerShell or `export LAB_BROWSER=chromium` in Bash before continuing. This was the successful Odoo 13 retry after the default headless shell timed out. For already installed Google Chrome, omit the browser install only for a warm run. In PowerShell use `$env:LAB_BROWSER = 'chrome'` or in Bash use `export LAB_BROWSER=chrome`. On a minimal Linux machine install the browser's OS prerequisites using the [Playwright installation guide](https://playwright.dev/docs/browsers). No browser is bundled.

## Make the first observation

```sh
python -B lab/run.py 13 ../trial-13
python -B lab/reconstruct.py ../trial-13
```

Expect **PurchaseConfirmed**, order P00001 in a fresh default company, with quantities 12, 12 and 48. A cursor can differ between executions. Compare against the checked-in sample with python -B lab/reconstruct.py examples/purchase-13. This small purchase-demo/1 contract proves a transition to purchase. It says nothing about receipt, invoice or physical delivery. The [workshop/1](../contracts/CONTRACT.md) contract is used by the [connected journey](workshop.md) and offline examples.

## Repeat with other releases

```sh
python -B lab/build.py 15
python -B lab/run.py 15 ../trial-15
python -B lab/build.py 17
python -B lab/run.py 17 ../trial-17
python -B lab/build.py 18
python -B lab/run.py 18 ../trial-18
```

| Community | Install source | Verification |
|---|---|---|
| 13.0.20221005 | Official odoo image | Immutable digest in build.py |
| 15.0.20250101 | Official nightly Debian package | SHA-256 before build |
| 17.0.20250101 | Official nightly Debian package | SHA-256 before build |
| 18.0.20250101 | Official nightly Debian package | SHA-256 before build |

[build.py](../lab/build.py) records the package URLs and exact digests. The 13 Debian attempt from another date failed historically. Never silently substitute a later build. For 15/17/18 an independently obtained **matching** package can be supplied as a second argument to build.py. Base and PostgreSQL images are pinned. APT mirrors and transitive packages can change. Record image IDs and the local dependency lockfile before comparing runs. For the short order only, LAB_IMAGE permits an explicitly verified prebuilt local equivalent. A local override is a provenance claim by the operator. Always check the selected version. Prefer one profile at a time. The full journey uses the default build tags or the pinned 13 digest.

## What happens

1. Compose creates a random project. The app installs sales, purchasing, inventory, manufacturing and accounting with no demo data. The [fixture](../lab/fixture.py) creates a fictional supplier, three products and a draft via XML-RPC. In the product configuration 18 uses a storable flag, older builds use product type.
2. [Enrollment](../lab/observe.py) publishes only the order and line fields used by the exercise. PostgreSQL 16 runs with logical WAL and a 512 MB slot cap. The replication session exports a consistent snapshot. The observer imports it before closing that session. Never equate a separately timed snapshot with that cut.
3. [Playwright](../lab/confirm.cjs) verifies the document and supplier, confirms once and records visible state. The independent database check compares line identities and quantities across the opening snapshot, each projected update and the closing snapshot.
4. After stopping writers, the observer checks the slot start, peeks the bounded pgoutput stream and decodes transaction frames. [Reconstruction](../lab/reconstruct.py) refuses changed lines, unsupported operations, incorrect grouping or incomplete frames. A projected line update can carry unchanged values. The demo requires exactly one confirmation and matching final state. Event output appears after commit verification. This is a closed batch with no continuous acknowledgement or live stream recovery guarantee.

## Troubleshooting and cleanup

- An existing output directory is refused. Use a fresh sibling, preserve failures and keep run.json, intent.json, browser.json, initial.json, final.json, cdc.jsonl and events.jsonl together. Browser text and raw logs stay local.
- If a package disappears or the checksum differs, stop. Record the URL, build date and hash. Never disable verification. For registry failures check Docker's access and platform.
- For a timeout check available memory, disk, Docker health and browser dependencies. A timed-out confirmation may already have committed. Inspect evidence and use a new company before trying again.
- The runner tears down its own Compose project and volumes on exit. After a host crash inspect the exact project printed at startup and recorded in run.json. With LAB_IMAGE set to the same image and RELAY_CODE set to pass, run docker compose -p PROJECT -f lab/compose.yaml ps -a. Only after matching this disposable project run the same command with down --volumes in place of ps -a. Do not prune shared resources. Images and output files persist until you remove them individually.
- Discard an interrupted trial if commit completeness cannot be established. Compare the observed order, customer intent and event separately. See [research reproduction](research.md) for experiments beyond this workflow.
