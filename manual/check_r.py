import json
nb = json.load(open("ML_r.ipynb", "r", encoding="utf-8"))
cc = [c for c in nb["cells"] if c["cell_type"] == "code"]
print(f"Cells: {len(cc)} code, {len(nb['cells'])-len(cc)} markdown")
err_count = 0
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code":
        continue
    for o in c.get("outputs", []):
        if o.get("output_type") == "error":
            err_count += 1
            print(f"  Cell {i}: ERROR: {o.get('ename','')}: {o.get('evalue','')[:200]}")
if err_count == 0:
    all_exec = all(c.get("execution_count") for c in cc if c["cell_type"]=="code")
    print(f"  0 errors. All cells executed: {all_exec}")
