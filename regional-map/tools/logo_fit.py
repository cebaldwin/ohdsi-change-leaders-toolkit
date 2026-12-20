#!/usr/bin/env python3
# Copyright 2026 Chris Baldwin and contributors
#
# This file is part of the OHDSI Change Leaders Toolkit
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Work out hub.logoBox so a logo is as large as the centre circle allows (computed, not guessed).

Usage:
    python3 regional-map/tools/logo_fit.py path/to/region/logo.svg [--radius 44]

It measures how far the drawing reaches from the centre of the logo's viewBox (circles, ellipses, rects, lines,
polygons, polylines and the points of paths) and prints the region.json "logoBox" that puts that furthest point on
a circle of --radius (default 44: inside the orange ring of the centre circle, which has radius 46). Paths are
measured by their end and control points, which can only over-estimate a curve's reach, so the logo never spills
over. Shapes inside a transform are measured without it: the script warns, then check the result by eye.
Python 3.8+ standard library only.
"""
import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET

NUM = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"


def nums(s):
    return [float(x) for x in re.findall(NUM, s or "")]


def path_points(d):
    """End and control points of a path, following relative commands; arcs by their end point plus radius."""
    pts, x, y, sx, sy = [], 0.0, 0.0, 0.0, 0.0
    for cmd, args in re.findall(r"([MmLlHhVvCcSsQqTtAaZz])([^MmLlHhVvCcSsQqTtAaZz]*)", d or ""):
        a, rel = nums(args), cmd.islower()
        c = cmd.upper()
        if c == "Z":
            x, y = sx, sy
            continue
        step = {"M": 2, "L": 2, "T": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "A": 7}[c]
        for i in range(0, len(a) - step + 1, step):
            g = a[i:i + step]
            if c == "H":
                x = x + g[0] if rel else g[0]; pts.append((x, y, 0))
            elif c == "V":
                y = y + g[0] if rel else g[0]; pts.append((x, y, 0))
            elif c == "A":
                nx, ny = (x + g[5], y + g[6]) if rel else (g[5], g[6])
                pts.append((nx, ny, max(g[0], g[1]))); x, y = nx, ny
            else:
                for j in range(0, step, 2):
                    px, py = (x + g[j], y + g[j + 1]) if rel else (g[j], g[j + 1])
                    pts.append((px, py, 0))
                x, y = pts[-1][0], pts[-1][1]
            if c == "M" and i == 0:
                sx, sy = x, y
            if c == "M":
                c = "L"  # further pairs after a moveto are linetos
    return pts


def reach(svg_text):
    root = ET.fromstring(svg_text)
    vb = nums(root.get("viewBox")) or [0, 0, nums(root.get("width") or "100")[0], nums(root.get("height") or "100")[0]]
    cx, cy = vb[0] + vb[2] / 2, vb[1] + vb[3] / 2
    far, transformed = 0.0, False
    for e in root.iter():
        tag = e.tag.split("}")[-1]
        if e.get("transform"):
            transformed = True
        pts = []
        if tag == "circle":
            pts = [(float(e.get("cx", 0)), float(e.get("cy", 0)), float(e.get("r", 0)))]
        elif tag == "ellipse":
            pts = [(float(e.get("cx", 0)), float(e.get("cy", 0)), max(float(e.get("rx", 0)), float(e.get("ry", 0))))]
        elif tag == "rect":
            x, y, w, h = (float(e.get(k, 0)) for k in ("x", "y", "width", "height"))
            pts = [(x, y, 0), (x + w, y, 0), (x, y + h, 0), (x + w, y + h, 0)]
        elif tag == "line":
            pts = [(float(e.get("x1", 0)), float(e.get("y1", 0)), 0), (float(e.get("x2", 0)), float(e.get("y2", 0)), 0)]
        elif tag in ("polygon", "polyline"):
            v = nums(e.get("points"))
            pts = [(v[i], v[i + 1], 0) for i in range(0, len(v) - 1, 2)]
        elif tag == "path":
            pts = path_points(e.get("d"))
        sw = float(nums(e.get("stroke-width") or "0")[0]) / 2 if e.get("stroke") not in (None, "none") and e.get("stroke-width") else 0
        for px, py, r in pts:
            far = max(far, math.hypot(px - cx, py - cy) + r + sw)
    return vb, far, transformed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("logo", help="the logo's SVG file")
    ap.add_argument("--radius", type=float, default=44, help="radius to fill, in map units (default 44)")
    a = ap.parse_args()
    vb, far, transformed = reach(open(a.logo, encoding="utf-8").read())
    if far <= 0:
        sys.exit("no shapes found to measure")
    side = a.radius * max(vb[2], vb[3]) / far
    half = round(side / 2, 1)
    print(f"viewBox {vb[2]:g} x {vb[3]:g}; the drawing reaches {far:.1f} units from its centre.")
    print(f'"logoBox": [{-half}, {-half}, {round(2 * half, 1)}, {round(2 * half, 1)}]')
    if transformed:
        print("Warning: some shapes have a transform, which this script does not apply; check the result by eye.", file=sys.stderr)


if __name__ == "__main__":
    main()
