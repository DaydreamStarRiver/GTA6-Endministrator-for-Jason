"""Pure-Python Endministrator mesh preparation for VicePeds Importer 1.0.4.

Preserves finger grip weights during LOD reduction, locks the 7 facial meshes
(with lip-margin sculpt and cheek/lower-lip normal softening), and appends the
undecimated toggleable mask mesh on every LOD. Uses only the Python stdlib.
"""
import math


def _smooth(v):
    v = 0.0 if v < 0.0 else (1.0 if v > 1.0 else v)
    return v * v * (3.0 - 2.0 * v)


def sculpt_face(ch, is_skin=False):
    """Apply subtle lip-margin contour refinement and softer face-skin shading."""
    adjusted = 0
    shaded = 0
    for i, (p, n) in enumerate(zip(ch.positions, ch.normals)):
        x, y, z = p[0] * 1000.0, p[1] * 1000.0, p[2] * 1000.0
        u = z - 585.73
        w = _smooth((24.0 - abs(x)) / 10.0) * _smooth((-y - 12.0) / 9.0) * math.exp(-((u / 7.6) ** 2))
        if w > 1e-6:
            dz = -0.29 * u * w
            dy = (0.63 * math.exp(-(((u + 4.0) / 2.2) ** 2)) + 0.46 * math.exp(-(((u - 3.0) / 2.0) ** 2))) * w
            ch.positions[i] = (p[0], p[1] + dy / 1000.0, p[2] + dz / 1000.0)
            adjusted += 1
        if is_skin:
            mask = (
                _smooth((-y - 5.0) / 11.0)
                * _smooth((z - 556.0) / 15.0)
                * _smooth((676.0 - z) / 24.0)
                * _smooth((65.0 - abs(x)) / 19.0)
            )
            eyes = (
                _smooth((abs(x) - 9.0) / 9.0)
                * _smooth((57.0 - abs(x)) / 12.0)
                * math.exp(-(((z - 643.0) / 12.0) ** 4))
            )
            lip = math.exp(-(((z - 584.0) / 7.4) ** 2) - ((x / 21.0) ** 4))
            nose = math.exp(-(((z - 607.0) / 11.0) ** 2) - ((x / 12.0) ** 2))
            wt = min(0.75, max(0.0, 0.29 + 0.42 * lip + 0.07 * nose)) * mask * (1.0 - 0.90 * eyes) * _smooth((0.12 - n[1]) / 0.45)
            if wt > 0.001:
                tx, ty, tz = x / 91.0, -1.0, (z - 629.0) / 148.0
                tl = math.sqrt(tx * tx + ty * ty + tz * tz)
                tx, ty, tz = tx / tl, ty / tl, tz / tl
                nx = n[0] + (tx - n[0]) * wt
                ny = n[1] + (ty - n[1]) * wt
                nz = n[2] + (tz - n[2]) * wt
                nl = math.sqrt(nx * nx + ny * ny + nz * nz)
                ch.normals[i] = (nx / nl, ny / nl, nz / nl)
                shaded += 1
    return adjusted, shaded


def build_levels(load, reduce_mod, writer_mod, move_weights, skip, own_skeleton, lent, into, triangles):
    """Build +hi, base, and +lo meshes with locked face, locked mask, and finger protection."""
    body = load(skip=skip + ("endmin_face_", "endmin_mask"))
    face_skin = load(only="endmin_face_0_skin", skip=skip)
    face_rest = load(only="endmin_face_", skip=skip + ("endmin_face_0_skin",))
    mask = load(only="endmin_mask", skip=skip)
    for part in (body, face_skin, face_rest, mask):
        if own_skeleton:
            move_weights(part, lent)
        move_weights(part, into)

    adj1, shaded = sculpt_face(face_skin, is_skin=True)
    adj2, _ = sculpt_face(face_rest, is_skin=False)
    face = reduce_mod.join([face_skin, face_rest], writer_mod.Character)

    def has_finger(weights):
        return any("Finger" in b and s > 0.045 for b, s in weights)

    finger_pts = {tuple(p) for p, w in zip(body.positions, body.influences) if has_finger(w)}

    def score(p):
        if tuple(p) in finger_pts:
            return 180000.0
        return 3.0 if p[2] > 0.58 else 1.0

    levels = {}
    for level, most in zip(("+hi", "", "+lo"), triangles):
        total_budget = max(most, 18500)
        body_budget = max(1000, total_budget - len(face.triangles))
        reduced_body = reduce_mod.reduce(body, body_budget, writer_mod.Character, score)
        levels[level] = reduce_mod.join([reduced_body, face, mask], writer_mod.Character)
    print(
        f"Endmin: locked face ({len(face.positions)} pts, {len(face.triangles)} tris, "
        f"{adj1 + adj2} lip verts, {shaded} softened normals) + mask ({len(mask.positions)} pts, {len(mask.triangles)} tris)"
    )
    return levels
