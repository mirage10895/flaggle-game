import re, json, os

html = open("/tmp/flaggle.html", encoding="utf-8").read()
pairs = re.findall(r"<option id=([A-Z]+)>([^<]+)</option>", html)

meta = []
for code, name in pairs:
    if os.path.exists(os.path.join("flags", f"{code.lower()}.png")):
        meta.append({"code": code, "name": name})

meta.sort(key=lambda x: x["name"])
with open("flags.json", "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

print("flags.json écrit :", len(meta), "drapeaux")
