#!/usr/bin/env python3
"""Find reusable models and check local files against the generated models table."""

import argparse
import json
import re
import struct
from pathlib import Path

LIB = Path(__file__).resolve().parents[1]
LEGACY = {"fuel_dispenser": "fuel_dispenser/dispenser.glb"}


def read_catalog():
    rows = {}
    table = (LIB / "LIBRARY.md").read_text(encoding="utf-8").split("## Generated models", 1)
    if len(table) != 2:
        raise ValueError("Missing '## Generated models' in LIBRARY.md")
    for line in table[1].split("\n## ", 1)[0].splitlines():
        if not line.startswith("|") or line.startswith(("| name |", "|---")):
            continue
        cells = [c.strip().replace(r"\|", "|") for c in re.split(r"(?<!\\)\|", line.strip("|"))]
        if len(cells) != 9 or not re.fullmatch(r"[\w-]+", cells[0]):
            raise ValueError(f"Malformed LIBRARY.md row (expected 9 columns): {line}")
        name = cells[0]
        if name in rows:
            raise ValueError(f"Duplicate LIBRARY.md row: {name}")
        rows[name] = cells
    return rows


def check_glb(path):
    with path.open("rb") as f:
        head = f.read(20)
        if head.startswith(b"version https://git-"):
            rel = path.relative_to(LIB)
            raise ValueError(f'Git LFS pointer. From repo root run git lfs pull --include="assets/library/{rel}"')
        magic, version, size, length, kind = struct.unpack("<4sIII4s", head)
        if (magic, version, size, kind) != (b"glTF", 2, path.stat().st_size, b"JSON") or length > size - 28:
            raise ValueError("invalid or truncated GLB 2 header")
        data = json.loads(f.read(length))
        binary, kind = struct.unpack("<I4s", f.read(8))
        if not data.get("meshes") or kind != b"BIN\0" or not binary or binary + f.tell() != size:
            raise ValueError("expected a mesh and complete embedded GLB binary data")
        return bool(data.get("skins"))


def check_stats(path, model):
    stats = json.loads(path.read_text(encoding="utf-8"))
    dims = stats.get("dims_m")
    if not (stats.get("file") == model.name and isinstance(stats.get("tris"), int) and stats["tris"] > 0
            and isinstance(dims, list) and len(dims) == 3 and min(dims) >= 0 and max(dims) > 0
            and isinstance(stats.get("bones"), int) and stats["bones"] >= 0
            and isinstance(stats.get("actions"), list) and all(isinstance(a, str) for a in stats["actions"])):
        raise ValueError("invalid measurements. Regenerate with tools/lib_preview.py")
    return stats


def model_path(name):
    return LEGACY.get(name, f"generated/{name}/model.glb")


def inspect_model(name, row):
    rel = model_path(name)
    model = LIB / rel
    errors = []
    if row is None:
        errors.append("missing LIBRARY.md row")
    elif row[2].split(" ", 1)[0] != rel:
        errors.append(f"LIBRARY.md path must be {rel}")
    files = [model, model.parent / "stats.json", model.parent / "preview.jpg"]
    if not row or "text-to-3d" not in row[6].lower():
        files.append(model.parent / "source.jpg")
    stats, skinned = {}, None
    for path in files:
        try:
            if path == model:
                skinned = check_glb(path)
            elif path.suffix == ".json":
                stats = check_stats(path, model)
            else:
                with path.open("rb") as f:
                    if f.read(3) != b"\xff\xd8\xff" or f.seek(-2, 2) < 3 or f.read() != b"\xff\xd9":
                        raise ValueError("invalid or truncated JPEG")
        except (OSError, ValueError, TypeError, AttributeError, struct.error) as exc:
            errors.append(f"{path.relative_to(LIB)}: {exc.strerror if isinstance(exc, OSError) else exc}")
    if skinned is not None and stats and skinned != bool(stats["bones"]):
        errors.append("GLB skin and stats.json bone count disagree. Regenerate stats")
    return rel, stats, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search", help="Find models by name, description, rig, clip or first use")
    search.add_argument("--rigged", action="store_true", help="Only show models with measured bones")
    search.add_argument("terms", nargs="*", help="Match every word, ignoring case")
    check = commands.add_parser("check", help="Validate one model or the whole library")
    check.add_argument("name", nargs="?", help="Exact catalog name, e.g. klaus_rig")
    args = parser.parse_args()
    try:
        rows = read_catalog()
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

    folders = {p.name for p in (LIB / "generated").glob("*") if p.is_dir() and not p.name.startswith(".")}
    names = set(rows) | folders | {name for name in LEGACY if (LIB / name).exists()}
    extras = set()
    if args.command == "search":
        terms = re.findall(r"[^\W_]+", " ".join(args.terms).casefold())
    elif args.name:
        if args.name not in names:
            parser.error(f"Unknown model {args.name!r}. Use search to list model names.")
        names = {args.name}
    else:
        extras = set(LIB.rglob("*.glb")) - {LIB / model_path(name) for name in names}
        for path in sorted(extras):
            print(f"ERROR {path.relative_to(LIB)}: uncatalogued GLB. Use generated/<name>/model.glb and add a row.")
    found = failed = 0
    for name in sorted(names):
        row = rows.get(name)
        rel, stats, errors = inspect_model(name, row)
        if args.command == "search":
            fields = [name, *stats.get("actions", [])]
            if row:
                fields.extend([row[1], row[5], row[8]])
            words = re.findall(r"[^\W_]+", " ".join(fields).casefold())
            if args.rigged and not stats.get("bones"):
                continue
            if not all(any(word.startswith(term) for word in words) for term in terms):
                continue
            print(f"{name} | {row[1] if row else 'uncatalogued'} | {row[5] if row else 'unknown rig'}")
            print(f"  {rel}  {Path(rel).with_name('preview.jpg')}")
        found += 1
        failed += bool(errors)
        for error in errors:
            print(f"  ERROR {name}: {error}")
    if args.command == "check":
        print(f"Checked {found} models, {failed} with errors, {len(extras)} unexpected GLBs.")
    elif not found:
        print("No matches. Try fewer terms or run search without filters.")
    return int(bool(failed or extras))


if __name__ == "__main__":
    raise SystemExit(main())
