import csv
import sqlite3
from pathlib import Path

sql_text = Path("sql/01_group_fold_leakage_audit.sql").read_text(encoding="utf-8")
conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE cv_split_assignments (sample_id TEXT, group_id TEXT, fold_id INTEGER)")
rows = [
("S1", "GRP_A", 1),
("S2", "GRP_A", 1),
("S3", "GRP_B", 2),
("S4", "GRP_B", 3),
("S5", "GRP_C", 3),
]
cur.executemany("INSERT INTO cv_split_assignments VALUES (?, ?, ?)", rows)
res = cur.execute(sql_text)
cols = [d[0] for d in res.description]
out_rows = res.fetchall()

out_path = Path("results/group_fold_leakage_audit.csv")
with out_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(cols)
    w.writerows(out_rows)
print(f"Wrote {len(out_rows)} rows to {out_path}")
