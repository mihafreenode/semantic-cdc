# SPDX-License-Identifier: Apache-2.0
"""Only marked README blocks and derived indexes are generated."""
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
cat = json.loads((root / "research/catalogue.json").read_text(encoding="utf8"))
index = "# Research index\n\nBounded observations in chronological order. Each section summarizes one frozen and reviewed phase. Follow the reports for caveats and the protocols for the original design. Retired evaluation cases are included where safe.\n\n[Cold start](../docs/cold-start.md) · [Full workshop](../docs/workshop.md) · [Reproduction guide](../docs/research.md) · [Counterexamples](counterexamples.md) · [Registers](registers/) · [Scorecards](scorecards/)\n\n[Semantic recovery](semantic-recovery.md) · [Formal methods](formal-methods.md) · [Assurance transfer](phase10-transfer.md) · [Business intent](phase9-business-intent.md)\n\n[Quotation experiments](phase13-catalogue.md) · [Two-domain catalogue](phase14-catalogue.md) · [Criticism](phase15-criticism.md) · [Model replay](phase16-guidance.md)\n\n[Original proposal](design.md) · [Field notes](field-notes.md) · [Model discovery](phase14-guidance.md) · [Independent review](phase15-guidance.md)\n"
seen = set()
for phase in cat["phases"]:
    i = phase["id"]
    if i in seen or phase["state"] != "frozen-reviewed":
        raise ValueError("duplicate or unreviewed phase")
    seen.add(i)
    index += f'\n## Phase {i}\n\n**{phase["title"]}**\n\n{phase["result"]}\n\n[Report](reports/{i:02}.md) · [Protocol](protocols/{i:02}.md)\n'

def table(ids, prefix):
    text = "| Assumption | What actually happened |\n|---|---|"
    for j in ids:
        i, claim, outcome = cat["examples"][j]
        if i not in seen:
            raise ValueError("missing finding")
        text += f"\n| {claim} | {outcome} [Phase {i}]({prefix}index.md#phase-{i}) |"
    return text

chosen = cat["featured"]
if not 5 <= len(set(chosen)) == len(chosen) <= 8:
    raise ValueError("curate 5–8 distinct examples")
status = cat["status"]+"\n\n| Odoo | Order | Journey | Earlier study |\n|---|---|---|---|"
for r in cat["versions"]:
    status += "\n| "+" | ".join(r)+" |"
readme = (root/"README.md").read_text(encoding="utf8")
for k, chunk in [("examples", table(chosen,"research/")), ("highlights",cat["highlights"]), ("status",status)]:
    first, last = f"<!-- begin:{k} -->", f"<!-- end:{k} -->"
    if readme.count(first)!=1 or readme.count(last)!=1 or readme.index(first)>=readme.index(last):
        raise ValueError(k)
    readme = readme.split(first)[0]+first+"\n"+chunk+"\n"+last+readme.split(last)[1]
for name,value in {"README.md":readme,"research/index.md":index,
                   "research/counterexamples.md":"# Counterexamples\n\n"+table(range(len(cat["examples"])),"")+"\n"}.items():
    path=root/name
    if "--check" in sys.argv:
        if path.read_text(encoding="utf8") != value:
            raise SystemExit("stale "+name)
    else:
        path.write_text(value,encoding="utf8",newline="\n")
