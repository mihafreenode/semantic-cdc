# After every frozen phase

The coordinator works outside all blind sessions. Check the original evidence seal and independent review. Resolve discrepancies in a dated correction, preserving the earlier finding. Separate discovery, validation and retrospective checks.

1. Classify each artifact for direct publication, restructuring, summary or private retention. Verify rights and attribution. Exclude real records, hidden cases and internal identifiers. A new review is required for any changed bytes.
2. Edit [the catalogue](../research/catalogue.json). Add only frozen and reviewed results. Update the status, version scope and limitations. Revisit earlier claims. Record tentative work separately in [directions](next.md).
3. Review “Things we thought we knew” across the entire programme. Retain the best five to eight in featured, using zero-based example indexes. Link each to its evidence summary. Keep other examples in the catalogue. Review the hand-written introduction separately.
4. Run python -B tools/render.py then python -B tools/render.py --check and python -B tools/check.py. Check local links and externally cited authorities. Keep newly added confidential inputs out of generated pages. Reassess the original installation assumptions against a fresh output directory. Inspect the result in a clean, explicitly allowlisted export. Review every added file, scan for private data and test from outside the lab.
5. Inspect rendered desktop and mobile layouts in both themes. Regenerate only the examples, research highlights and status blocks. Recheck local illustrations, readable labels and accessible text. Keep research history and distribution history separate. Never initialize a public repository from a working lab. Release requires explicit authorization.

## README ownership

A phase refresh owns only the text between the matching `begin` and `end` comments for `highlights`, `examples` and `status`. The current README owns the surrounding prose, navigation and artwork. Keep highlights focused on what worked, how much was checked and where the evidence stops. Keep links to the underlying cases. Avoid replacing them with a latest-phase announcement.

Run `python -B tools/check_readme.py` to simulate a phase update on a disposable copy. It checks that changing all three blocks preserves the rest of the README and that a second render has no effect. Review the real diff as well. If a marker is missing or displaced, restore it from the last reviewed version before regenerating.

The [journey illustration](../assets/journey.svg) follows the Odoo 15 case. When changing a workshop profile, check the illustration, its alternative text and the four-run comparison against [the executable expectations](../lab/audit.py) and [workshop guide](workshop.md). Update these together in a deliberate editorial change. Keep the [agent guide](agent-guide.md) applicable outside the lab.

## Reproduction checks

Run the [full workshop](workshop.md) from a clean export whenever provisioning, capture, browser plans, adapters or the acceptance checks change. Keep the four independent run results separate from the historical qualification table. Verify the event schema and record any difference between the tested tree and final candidate.

Release check — follow the [cold-start procedure](cold-start.md) when package pins, browser dependencies or image recipes change. Record installer failures separately from application failures. Revalidate upstream availability before a public release.
