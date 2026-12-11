#!/usr/bin/env python3
"""Minimal BlenderKit client (same API the BlenderKit add-on / MCP servers use).

  bk.py search "<query>" [model|material|hdr] [n]     -> free assets only
  bk.py get <assetBaseId|id> <out_dir> [blend|resolution_2K|...]

Downloads free assets anonymously; set BLENDERKIT_API_KEY for account assets.
"""
import json, os, sys, uuid, urllib.parse, urllib.request

API = "https://www.blenderkit.com/api/v1"
HDR = {"User-Agent": "blenderkit-cli/1.0"}
if os.environ.get("BLENDERKIT_API_KEY"):
    HDR["Authorization"] = "Bearer " + os.environ["BLENDERKIT_API_KEY"]


def req(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=60) as r:
        return r.read()


def search(q, kind="model", n=12):
    query = f"{q} asset_type:{kind} is_free:true order:-score"
    d = json.loads(req(f"{API}/search/?query={urllib.parse.quote(query)}&page_size={n}"))
    return d.get("results", [])


def find(asset):
    for key in ("asset_base_id", "id"):
        d = json.loads(req(f"{API}/search/?query={urllib.parse.quote(f'{key}:{asset}')}"))
        if d.get("results"):
            return d["results"][0]
    raise SystemExit(f"asset {asset} not found")


def get(asset, out, ftype="blend"):
    r = find(asset)
    files = {f["fileType"]: f for f in r["files"]}
    if ftype not in files:
        raise SystemExit(f"{r['name']}: no {ftype}; have {list(files)}")
    meta = json.loads(req(files[ftype]["downloadUrl"] + f"?scene_uuid={uuid.uuid4()}"))
    url = meta["filePath"]
    os.makedirs(out, exist_ok=True)
    name = os.path.basename(urllib.parse.urlparse(url).path)
    dest = os.path.join(out, f"{r['name'].replace('/', '_').replace(' ', '_')}__{name}")
    if not os.path.exists(dest):
        with open(dest, "wb") as f:
            f.write(req(url))
    with open(dest + ".json", "w") as f:
        json.dump({k: r.get(k) for k in ("id", "assetBaseId", "name", "license", "author",
                                          "dictParameters", "assetType")}, f, indent=1, default=str)
    print(dest)
    return dest


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "search":
        kind = sys.argv[3] if len(sys.argv) > 3 else "model"
        n = int(sys.argv[4]) if len(sys.argv) > 4 else 12
        for r in search(sys.argv[2], kind, n):
            p = r.get("dictParameters", {})
            q = (r.get("ratingsAverage") or {}).get("quality") or 0
            print(f"{r['assetBaseId']} | {r['name'][:44]:44} | q{q:.1f} | faces {p.get('faceCount')}")
    elif cmd == "get":
        get(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "blend")
