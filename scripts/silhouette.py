"""Camera-independent ray sampler for rigid GLBs in matching coordinates.

Run in a disposable background Blender instance with --factory-startup.
Distances are in the original model's coordinate system.
"""
import math
from pathlib import Path
import json
import sys
import argparse
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def load(path):
    # Only imported objects enter the BVH. Existing scene objects are never read.
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path.resolve()), merge_vertices=False)
    imported = set(bpy.data.objects) - before
    vertices, faces = [], []
    for ob in sorted(imported, key=lambda obj: obj.name):
        if ob.type != 'MESH':
            continue
        mesh = ob.data
        offset = len(vertices)
        vertices.extend(ob.matrix_world @ v.co for v in mesh.vertices)
        mesh.calc_loop_triangles()
        faces.extend(tuple(index + offset for index in t.vertices) for t in mesh.loop_triangles)
    if not faces:
        raise ValueError(f"{path.name} contains no triangles")
    low, high = [Vector([func(v[axis] for v in vertices) for axis in range(3)])
                 for func in (min, max)]
    span = max(high - low)
    if not math.isfinite(span) or span <= 0:
        raise ValueError("Bad model bounds")
    area = sum((vertices[j] - vertices[i]).cross(vertices[k] - vertices[i]).length
               for i, j, k in faces) * .5
    tree = BVHTree.FromPolygons(vertices, faces, all_triangles=True)
    for ob in imported:
        bpy.data.objects.remove(ob, do_unlink=True)
    return tree, low, high, len(faces), area


def project(model, basis, axes, size, shift=0):
    """Orthographic parallel rays on a shared, padded square grid."""
    _, low, high, _, _ = basis
    u, v, w = axes
    span = max(high - low)
    centre = (low + high) * .5
    half = span * .58
    direction = Vector((0, 0, 0))
    direction[w] = -1
    origin = centre.copy()
    origin[w] += 2 * span
    mask = bytearray(size * size)
    for y in range(size):
        origin[v] = centre[v] + half * (1 - (2 * y + 1) / size)
        for x in range(size):
            origin[u] = centre[u] + half * ((2 * x + 1) / size - 1) + shift * span
            mask[y * size + x] = model[0].ray_cast(origin, direction, 4 * span)[0] is not None
    if not any(mask):
        raise ValueError("Model missed every ray. Check axes and units.")
    return mask


def overlap(a, b):
    both = sum(x & y for x, y in zip(a, b))
    return both / (sum(a) + sum(b) - both)


def draw(masks, size):
    """Build an SVG directly from computed masks. Orange = lost, cyan = added."""
    rows = len(masks)
    cols = len(masks[0])
    w, h = size * cols, size * rows
    output = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
              f'width="{w}" height="{h}" shape-rendering="crispEdges">',
              f'<rect width="{w}" height="{h}" fill="#112336"/>']
    for j, row in enumerate(masks):
        source = row[0]
        for i, mask in enumerate(row):
            paths = {1: [], 2: [], 3: []}
            for y in range(size):
                prev = start = 0
                for x in range(size + 1):
                    at = size * y + x
                    label = (source[at] * 2 + mask[at]) if x < size else 0
                    if label != prev:
                        if prev:
                            paths[prev].append(f'M{start},{y}h{x-start}v1H{start}Z')
                        start, prev = x, label
            output.append(f'<g transform="translate({i*size},{j*size})">')
            for ident in (3, 2, 1):
                color = {3: '#dbebf6', 2: '#ff7a48', 1: '#28d6c1'}[ident]
                if paths[ident]:
                    output.append(f'<path fill="{color}" d="{"".join(paths[ident])}"/>')
            output.append('</g>')
    output.append('</svg>')
    return '\n'.join(output)


def available(model, basis):
    _, lo, hi, _, _ = basis
    centre = (lo + hi) * .5
    margin = max(hi - lo) * .58
    return all(abs(pt[axis] - centre[axis]) < margin for pt in model[1:3] for axis in range(3))


def basics(path, model, basis):
    return {"file": path.name, "triangles": model[3], "area": round(model[4], 6),
            "area_change_pct": round((model[4] / basis[4] - 1) * 100, 3),
            "in_frame": available(model, basis)}


VIEWS = {"front": (0, 2, 1), "side": (1, 2, 0), "top": (0, 1, 2)}


def compare(paths, models, size, args):
    if not (0 < args.minimum <= 1):
        raise ValueError("--minimum must be in (0, 1]")
    masks = [[project(model, models[0], axes, size) for model in models]
             for axes in VIEWS.values()]
    rows = []
    for i, (path, model) in enumerate(zip(paths, models)):
        row = basics(path, model, models[0])
        views = {name: overlap(row_masks[0], row_masks[i])
                 for name, row_masks in zip(VIEWS, masks)}
        worst = min(views, key=views.get)
        row.update(iou={key: round(n, 6) for key, n in views.items()},
                   worst_view=worst, passed=views[worst] >= args.minimum and row["in_frame"])
        rows.append(row)
    moved = project(models[0], models[0], VIEWS["front"], size, shift=.10)
    moved_iou = overlap(masks[0][0], moved)
    if moved_iou >= .99:
        raise AssertionError("Shifted reference did not fail the default 99% gate")
    return rows, masks, {"minimum": args.minimum, "shifted_control_iou": round(moved_iou, 6),
                         "shifted_control_rejected_at_0_99": True}


def options(parser):
    parser.add_argument("--minimum", type=float, default=.99, help="Minimum IoU in every view")


def main():
    if not bpy.app.background:
        raise RuntimeError("Run this check in background Blender.")
    parser = argparse.ArgumentParser(description=__doc__)
    options(parser)
    parser.add_argument("source", type=Path)
    parser.add_argument("candidates", nargs="+", type=Path)
    parser.add_argument("--grid", type=int, default=512)
    parser.add_argument("--out", type=Path, default=Path("out"))
    parser.add_argument("--require-pass", action="store_true", help="Fail if no candidate qualifies")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if not 64 <= args.grid <= 2048:
        raise ValueError("Choose grid size 64–2048")
    paths = [args.source] + args.candidates
    if len(set(p.name for p in paths)) < len(paths):
        raise ValueError("Use distinct file names for the comparison")
    models = [load(path) for path in paths]
    rows, masks, notes = compare(paths, models, args.grid, args)
    def eligible(row):
        return row["passed"] and row["triangles"] < rows[0]["triangles"]
    choice = min((r for r in rows[1:] if eligible(r)), default=None,
                 key=lambda row: row["triangles"])
    report = {"grid": args.grid, **notes, "measurements": rows,
              "recommended": choice["file"] if choice else None}
    args.out.mkdir(exist_ok=True, parents=True)
    (args.out / "comparison.svg").write_text(draw(masks, args.grid), encoding="utf8")
    (args.out / "report.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf8")
    for row in rows:
        print(row["file"], row["triangles"], "pass" if row["passed"] else "review")
    print("Recommended:", report["recommended"] or "keep source")
    if not choice and args.require_pass:
        raise ValueError("No lighter candidate passed. Keep the original.")


if __name__ == "__main__":
    main()
