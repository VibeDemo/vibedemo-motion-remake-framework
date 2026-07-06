#!/usr/bin/env python3
"""
audit-motion.py - Quantify how much each scene moves in a rendered remake.
Usage: python3 tools/audit_motion.py recipes/video004

Reads the PNG frame sequence and motion-plan.json, then reports per-scene
average/max frame difference and the percentage of pixels that changed
between consecutive frames. Scenes with near-zero motion are flagged as
possibly static.
"""
import sys
import json
import os
from pathlib import Path
import numpy as np
from PIL import Image


def load_frame(path, thumb=(320, 180)):
    img = Image.open(path).convert("RGB")
    if thumb:
        img = img.resize(thumb, Image.Resampling.LANCZOS)
    return np.array(img, dtype=np.int16)


def audit_scene(frames_dir, start, end, threshold=3):
    prev = None
    first = last = None
    consec_diffs = []
    consec_changed = []
    start_diffs = []
    start_changed = []

    for f in range(start, end):
        path = os.path.join(frames_dir, f"frame_{f:05d}.png")
        img = load_frame(path)
        if f == start:
            first = img
        if f == end - 1:
            last = img

        if prev is not None:
            d = np.abs(img - prev)
            consec_diffs.append(float(d.mean()))
            consec_changed.append(float((d > threshold).sum() / d.size * 100.0))

        d_from_start = np.abs(img - first)
        start_diffs.append(float(d_from_start.mean()))
        start_changed.append(float((d_from_start > threshold).sum() / d_from_start.size * 100.0))

        prev = img

    if not consec_diffs:
        return {
            "frames": end - start,
            "mean_diff": 0.0,
            "max_diff": 0.0,
            "motion_percent": 0.0,
            "peak_motion_percent": 0.0,
            "first_last_change_percent": 0.0,
        }

    first_last = float((np.abs(first - last) > threshold).sum() / first.size * 100.0)
    return {
        "frames": end - start,
        "mean_diff": round(float(np.mean(consec_diffs)), 2),
        "max_diff": round(float(np.max(consec_diffs)), 2),
        "motion_percent": round(float(np.mean(consec_changed)), 2),
        "peak_motion_percent": round(float(np.max(start_changed)), 2),
        "first_last_change_percent": round(first_last, 2),
    }


def main():
    recipe_dir = sys.argv[1] if len(sys.argv) > 1 else "recipes/video004"
    plan_path = os.path.join(recipe_dir, "motion-plan.json")
    frames_dir = os.path.join(recipe_dir, "out", "frames")

    if not os.path.exists(plan_path):
        print(f"motion-plan.json not found: {plan_path}")
        sys.exit(1)
    if not os.path.isdir(frames_dir):
        print(f"Frames dir not found: {frames_dir}; run render first.")
        sys.exit(1)

    with open(plan_path, "r", encoding="utf-8") as f:
        plan = json.load(f)

    rows = []
    for i, scene in enumerate(plan.get("scenes", [])):
        start = scene.get("startFrame", 0)
        duration = scene.get("durationFrames", 1)
        end = start + duration
        stats = audit_scene(frames_dir, start, end)
        stats["index"] = i
        stats["type"] = scene.get("type", "unknown")
        stats["start_frame"] = start
        stats["end_frame"] = end - 1
        rows.append(stats)

    out_dir = os.path.join(recipe_dir, "out")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "motion-audit.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)

    print(f"{'#':>3} {'scene type':<22} {'frames':>7} {'meanΔ':>7} {'maxΔ':>7} {'mot%':>6} {'peak%':>6} {'s→e%':>6} status")
    print("-" * 88)
    for r in rows:
        peak = r["peak_motion_percent"]
        motion = r["motion_percent"]
        if peak < 2.0:
            status = "STATIC?"
        elif peak < 10.0:
            status = "weak"
        else:
            status = "ok"
        print(
            f"{r['index']:>3} {r['type']:<22} {r['frames']:>7} "
            f"{r['mean_diff']:>7.2f} {r['max_diff']:>7.2f} {r['motion_percent']:>5.1f}% "
            f"{r['peak_motion_percent']:>5.1f}% {r['first_last_change_percent']:>5.1f}% {status}"
        )
    print(f"\nWrote {out_path}")


if __name__ == "__main__":
    main()
