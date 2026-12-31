# SPDX-License-Identifier: Apache-2.0
"""One synthetic delivery, two detail lines. Run from any directory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import json

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "integration"))
from adapter import Store, TABLES, EvidenceGap, encode, frames


def changes(quantity="10"):
    batch = [dict(op="B", final=20)]

    def insert(table, key, **values):
        batch.append(dict(op="I", table=table, after=dict(id=key, company_id="1", **values)))

    insert("stock_picking", "1", state="done", partner_id="2", backorder_id=None)
    route = dict(state="done", location_id="4", location_dest_id="8", product_id="3", picking_id="1")
    insert("stock_move", "4", **route, product_uom="1", quantity="10",
           origin_returned_move_id=None, purchase_line_id="5", sale_line_id=None)
    for key, amount in [("6", "4"), ("7", "6")]:
        insert("stock_move_line", key, **route, move_id="4", product_uom_id="1", quantity=amount)
    insert("stock_quant", "8", location_id="8", product_id="3", quantity=quantity)
    batch.append(dict(op="C", commit=20, end=21))
    return [dict(row, ordinal=i, xid=9) for i, row in enumerate(batch)]


def exercise(folder):
    (folder / "initial.jsonl").write_bytes(b'{"pos":"0/1"}\n')
    (folder / "start").write_text("0/1")
    (folder / "coverage.jsonl").write_text("".join(
        encode(dict(name=t, eligible=True))+"\n" for t in sorted(TABLES)))
    stream = "".join(encode(r)+"\n" for r in changes())
    (folder / "cdc.jsonl").write_text(stream)
    batch, = frames(stream.splitlines())
    store = Store(folder / "demo.sqlite", "sample", folder)
    try:
        try:
            store.apply(changes("9"), 1)
        except EvidenceGap as exc:
            assert str(exc) == "unexplained physical stock delta"
        else:
            raise AssertionError("incorrect stock passed")

        def crash():
            raise InterruptedError()

        try:
            store.apply(batch, 1, crash)
        except InterruptedError:
            pass
        assert store.position() == 1 and not list(store.export())
        store.apply(batch, 1)
        duplicate = store.apply(batch, 1)
        assert duplicate is False
        line, = store.export()
        receipt, stock = json.loads(line)["events"]
        assert receipt["type"] == "GoodsReceived"
        assert [x["quantity"] for x in receipt["data"]["lines"]] == ["4", "6"]
        assert stock["type"] == "StockChanged" and stock["data"]["delta"] == "10"
        return line
    finally:
        store.close()


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        sys.stdout.buffer.write((exercise(Path(tmp))+'\n').encode('utf-8'))
