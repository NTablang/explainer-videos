"""Measure two manually marked, matched portrait stills with Pillow and NumPy.

python3 compare_look.py reference.png candidate.png marks.json --out comparison

marks.json has two objects, "reference" and "candidate". Each may contain
"landmarks": {"eye": [x, y]}, "boxes": {"face": [left, top, right, bottom]}
and "patches": {"skin": [left, top, right, bottom]}. Mark each image in its
own native pixels from top left, right and bottom exclusive. Names pair the
annotations. Omit marks you cannot see. No registration or automatic verdict.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image


SIDES = ("reference", "candidate")
GROUPS = ("landmarks", "boxes", "patches")


def measure_color(image):
    """Weighted sRGB luma, HSV saturation and local high-frequency residual."""
    rgb = np.asarray(image, dtype=np.float32) / 255
    y = rgb @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    high = rgb.max(axis=2)
    sat = (high - rgb.min(axis=2)) / np.maximum(high, 1e-6)

    # Separable 1 px Gaussian with reflected edges, within this sample only.
    weights = np.exp(-0.5 * np.arange(-4, 5, dtype=float) ** 2)
    kernel = (weights / weights.sum()).astype(np.float32)
    blur = y
    for axis in (0, 1):
        rows = np.moveaxis(blur, axis, 0)
        padded = np.pad(rows, ((4, 4), (0, 0)), mode="symmetric")
        blurred = sum(w * padded[i:i + len(rows)] for i, w in enumerate(kernel))
        blur = np.moveaxis(blurred, 0, axis)
    return {
        "luma": float(y.mean(dtype=float)),
        "p95": float(np.percentile(y, 95)),
        "saturation": float(sat.mean(dtype=float)),
        "fine_rms_255": float(255 * np.sqrt(np.mean((y - blur) ** 2))),
    }


def measure_mark(image, native, group, coords, label):
    n = 2 if group == "landmarks" else 4
    if (not isinstance(coords, list) or len(coords) != n or
            any(type(v) not in (int, float) or not math.isfinite(v) for v in coords)):
        raise ValueError(f"{label} requires {n} finite numbers")
    w, h = native
    x, y = coords[:2]
    if not (0 <= x < w and 0 <= y < h):
        raise ValueError(f"{label} outside {w}x{h}")
    if group == "landmarks":
        return {"x_px": x * image.width / w, "y_px": y * image.height / h}
    r, b = coords[2:]
    if not (x < r <= w and y < b <= h):
        raise ValueError(f"{label} empty, reversed or outside {w}x{h}")
    if group == "boxes":
        return {"cx_pct": 50 * (x + r) / w, "cy_pct": 50 * (y + b) / h,
                "width_pct": 100 * (r - x) / w, "height_pct": 100 * (b - y) / h}
    rect = tuple(round(v * scale) for v, scale in
                 zip(coords, (image.width / w, image.height / h) * 2))
    if rect[0] == rect[2] or rect[1] == rect[3]:
        raise ValueError(f"{label} too small at reference size")
    return measure_color(image.crop(rect))


def measure_side(image, native, marks, side):
    if not isinstance(marks, dict) or set(marks) - set(GROUPS):
        raise ValueError(f"{side} must be an object with optional {', '.join(GROUPS)}")
    result = {"frame": measure_color(image)}
    for group in GROUPS:
        items = marks.get(group, {})
        if not isinstance(items, dict) or any(not name.strip() for name in items):
            raise ValueError(f"{side}.{group} requires named marks")
        result[group] = {
            name: measure_mark(image, native, group, coords, f"{side}.{group}.{name}")
            for name, coords in items.items()
        }
    return result


def compare(ref, candidate):
    def delta(a, b):
        return {k: b[k] - a[k] for k in a}

    changes = {"frame": delta(ref["frame"], candidate["frame"])}
    missing = []
    for group in GROUPS:
        a, b = ref[group], candidate[group]
        changes[group] = {k: delta(a[k], b[k]) for k in sorted(a.keys() & b.keys())}
        for name in sorted(a.keys() ^ b.keys()):
            side = "candidate" if name in a else "reference"
            missing.append(f"{side}.{group}.{name}")
    if not any(changes[group] for group in GROUPS):
        missing.append("No paired annotations")
    distances = [math.hypot(d["x_px"], d["y_px"]) for d in changes["landmarks"].values()]
    rms = math.sqrt(sum(x**2 for x in distances) / len(distances)) if distances else None
    return {"delta": changes, "missing": missing, "landmark_rms_px": rms}


def run(paths, marks_path, out):
    # Check inode identity too. A hard link has its own resolved path.
    reserved = [*paths, marks_path]
    for output in (out / "report.json", out / "side-by-side.jpg"):
        for other in reserved:
            if output.resolve() == other.resolve() or (
                output.exists() and other.exists() and output.samefile(other)
            ):
                raise ValueError(f"output {output} conflicts with {other}")
        reserved.append(output)

    marks = json.loads(marks_path.read_text())

    if not isinstance(marks, dict) or set(marks) != set(SIDES):
        raise ValueError("marks must contain exactly reference and candidate")
    images = {}
    report = {
        "marks_native_px": marks,
        "method": "Candidate minus reference at reference size (Lanczos). "
                  "Luma, p95 and HSV saturation use 0–1. Fine is luma RMS after "
                  "subtracting a sigma 1 px Gaussian, in 8-bit levels. It includes "
                  "edges, resampling and noise. Box changes are percentage points.",
    }
    for side, path in zip(SIDES, paths):
        with Image.open(path) as source:
            native = source.size
            image = source.convert("RGB")
        if image.width >= image.height:
            raise ValueError(f"{side} must be portrait")
        if side == "candidate":
            ref = images["reference"]
            # Permit integer rounding of a dimension at the smaller resolution.
            if abs(image.width * ref.height - ref.width * image.height) > max(image.height, ref.height):
                raise ValueError("aspect ratios must match")
            image = image.resize(ref.size, Image.Resampling.LANCZOS)
        images[side] = image
        report[side] = measure_side(image, native, marks[side], side)
        report[side]["native_size"] = native
        report[side]["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    report.update(compare(report["reference"], report["candidate"]))
    pair = Image.new("RGB", (2 * image.width, image.height))
    pair.paste(images["reference"], (0, 0))
    pair.paste(images["candidate"], (image.width, 0))
    out.mkdir(parents=True, exist_ok=True)
    pair.save(out / "side-by-side.jpg", quality=95, subsampling=0)
    (out / "report.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for arg in (*SIDES, "marks"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        run((args.reference, args.candidate), args.marks, args.out)
    except (OSError, ValueError, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
