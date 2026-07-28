import json
nb = json.load(open("ML_r.ipynb", "r", encoding="utf-8"))
cells = nb["cells"]
print("=== All output types ===")
for i, c in enumerate(cells):
    if c["cell_type"] != "code":
        continue
    for j, o in enumerate(c.get("outputs", [])):
        ot = o.get("output_type", "?")
        extra = ""
        if ot == "error":
            extra = f"  {o.get('ename','')}: {o.get('evalue','')[:150]}"
        elif ot == "stream":
            text = "".join(o.get("text", [""]))
            extra = f"  text={text[:150]}"
        elif ot == "display_data":
            data_keys = list(o.get("data", {}).keys())
            has_img = any(k.startswith("image/") for k in data_keys)
            extra = f"  data_keys={data_keys}  has_img={has_img}"
        src = "".join(c.get("source", []))[:60].strip()
        print(f"  Cell {i} out#{j} [{ot}]: {extra}")
    if c.get("outputs"):
        print()
