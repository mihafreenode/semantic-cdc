# Reproduce from an empty lab

This is a release test. For a shorter introduction follow the [purchase guide](lab.md). Use a new disposable Docker engine or VM with an empty image store and empty builder cache. Do not clear someone else's Docker data. Use Linux x86-64 containers, Docker Compose with --wait, Buildx, Python 3.11+ with SQLite, Node 22+ and npm. On Linux install [Chromium system dependencies](https://playwright.dev/docs/browsers) first. Allow room for the browser, downloads, layers and build cache in addition to the running company. Prefer 25 GiB free disk, four cores and 8 GiB available memory for serial testing. These are planning allowances.

Run from a fresh unpacked tree. Start with `docker image ls` and `docker buildx du`. If they show previous lab inputs, switch to an empty engine. Do not supply a saved package or a system browser. The `chromium` channel selects the full Playwright download. Leaving the channel unset selects a separate headless shell. The following directories must be new.

### Windows PowerShell

```powershell
$env:LAB_BROWSER = "chromium"
$env:LAB_IMAGE = ""
$env:NODE_PATH = ""
$env:PYTHONUTF8 = "1"
$env:PLAYWRIGHT_BROWSERS_PATH = "$PWD/../fresh-browsers"
$env:npm_config_cache = "$PWD/../fresh-npm"
```

### Bash

```sh
unset LAB_IMAGE NODE_PATH
export LAB_BROWSER=chromium
export PYTHONUTF8=1
export PLAYWRIGHT_BROWSERS_PATH="$PWD/../fresh-browsers"
export npm_config_cache="$PWD/../fresh-npm"
```

### Both shells

The browser check rejects system browser channels, resolves the downloaded Chromium installation and launches a headless page without contacting Odoo. It cannot prove a directory was empty before installation. Keep this environment for the entire exercise. Run one command at a time and stop on failure. Use the same Python executable throughout.

```sh
npm ci --prefix lab --ignore-scripts --no-audit --no-fund
node lab/node_modules/playwright/cli.js install chromium
node lab/check-browser.cjs
python -B tools/check.py
docker pull postgres@sha256:f377d590e5474681d4d7838635031a2b50647923b7abfa803ce9b5ff35d5c663
python -B lab/build.py 13
python -B lab/journey.py 13 ../cold-13
python -B verification/workshop.py 13 ../cold-13
```

Repeat the last three commands with **15**, **17** and **18** in both arguments and folder names. See the [expected results](workshop.md). A shared PostgreSQL download and a shared base acquired during this exercise are acceptable. Distinguish such a campaign from four independently cold machines. Keep a log of original inputs, failed attempts, build times, image IDs and the browser revision. The verify command replays the stream offline and corrupts event copies in memory. Add `--schema` in an environment with jsonschema 4.18+ to check every envelope.

### Common traps

- A preinstalled Chrome channel can conceal a missing Playwright download. Check the browser installation log for both Chromium and its headless shell. Ensure your terminal still has the same browser path when starting the journey.
- Docker's pull command may report an existing digest without transferring any layers. A new Compose project isolates companies but shares the Docker image store.
- The nightly packages are large. A quiet download may still be progressing. If an upstream file disappears, record the failure. A retained file with the exact digest can support a separate recovery experiment. Never count that as a successful upstream download.
- Keep output folders outside the repository. Treat even fictional run outputs as local evidence. Follow the [cleanup guide](lab.md#troubleshooting-and-cleanup) with the workshop-specific [Compose file](../lab/workshop.yaml). Discard the isolated engine after recording results. No global pruning is needed.

See the [reproduction record](validation.md) for what was actually tested and which dependencies remain external.