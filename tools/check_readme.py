# SPDX-License-Identifier: Apache-2.0
"""Exercise a future phase refresh without touching the working tree."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
block = re.compile(r"<!-- begin:(highlights|examples|status) -->.*?<!-- end:\1 -->", re.S)


def editorial(text):
    return block.sub(lambda match: f"[{match[1]}]", text)


with tempfile.TemporaryDirectory() as tmp:
    lab = Path(tmp)
    (lab / "tools").mkdir()
    (lab / "research").mkdir()
    renderer = shutil.copy(root / "tools/render.py", lab / "tools")
    command = [sys.executable, "-B", renderer]
    page = lab / "README.md"
    original = (root / "README.md").read_text(encoding="utf8")
    page.write_text(original, encoding="utf8")
    cat = json.loads((root / "research/catalogue.json").read_text(encoding="utf8"))
    phase = max(row["id"] for row in cat["phases"]) + 1
    cat["phases"].append(dict(id=phase, state="frozen-reviewed", title="Trial", result="Done"))
    cat["highlights"] = "New highlight"
    cat["status"] = "Updated status"
    cat["examples"].append([phase, "New assumption", "New observation"])
    cat["featured"][0] = len(cat["examples"]) - 1
    (lab / "research/catalogue.json").write_text(json.dumps(cat), encoding="utf8")

    subprocess.run(command, check=True)
    updated = page.read_text(encoding="utf8")
    assert editorial(updated) == editorial(original), "Editorial content changed during refresh"
    for token in ("New highlight", "Updated status", "New observation"):
        assert token in updated
    subprocess.run(command + ["--check"], check=True)
    subprocess.run(command, check=True)
    assert page.read_text(encoding="utf8") == updated

    # An end marker moved past a heading must never swallow the next section.
    end = "<!-- end:examples -->"
    for broken in (updated.replace(end, ""), updated.replace(end, "## Editorial copy\n" + end)):
        page.write_text(broken, encoding="utf8")
        result = subprocess.run(command, capture_output=True)
        assert result.returncode and b"ValueError" in result.stderr
        assert page.read_text(encoding="utf8") == broken

print("README refresh preserved editorial content and refused broken boundaries.")
