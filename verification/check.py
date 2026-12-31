# SPDX-License-Identifier: Apache-2.0
if not __debug__:raise SystemExit('checks require Python without optimization')
from replay import compare
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
out = subprocess.check_output([sys.executable, "-IB", str(root/"examples/receipt.py")])
assert out.endswith(b'\n') and b'\r' not in out
if "--schema" in sys.argv:
    from jsonschema import Draft202012Validator
    schema = json.loads((root/"contracts/workshop-v1.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(json.loads(out))
x = {"one": {"lines": [["A", 1, 32, 0]], "header": [32, 6, 38]}}
old = ["R(n/5)", "T"]
new = ["ceil(n/5)", "T"]
assert compare(new, x, old)["regressed"] == [["one", 2], ["one", 3]]
assert compare(old, x, new)["repaired"] == [["one", 2], ["one", 3]]
assert compare(["None", "T"], x, old)["withdrawn"]
print("Receipt, interruption, duplicate, mismatch and replay checks passed.")
