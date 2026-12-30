import ast,csv,json
from pathlib import Path
root=Path(__file__).resolve().parent
for script in root.rglob("*.py"):
    ast.parse(script.read_text(encoding="utf-8-sig"))
d=root/"docs"
data=json.loads((d/"result.json").read_text())
with (d/"check.csv").open() as f:
    rows=list(csv.DictReader(f))
assert len(rows)==1380
assert [sum(int(row[k]) for row in rows) for k in ("usable","negative")]==data["counts"][2:4]
assert round(data["percent"],1)==26.2
assert (root/"preview/Below-Zero.png").read_bytes()[:8]==bytes.fromhex("89504e470d0a1a0a")
print("Source syntax, archived totals and preview passed")
