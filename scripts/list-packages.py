#!/usr/bin/env python3
"""List Mr.A Store catalog (local or --url)."""
import json,sys,urllib.request,pathlib
if "--url" in sys.argv:
    data=json.load(urllib.request.urlopen("https://raw.githubusercontent.com/Mr-A-AI/mr-a-store/main/catalog.json"))
else:
    data=json.loads((pathlib.Path(__file__).parent.parent/"catalog.json").read_text())
for p in data["packages"]:
    print(f"{p['id']:16} {p.get('version',''):16} {p['category']:22} {p['name']}")
