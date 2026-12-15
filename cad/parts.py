"""
Big Loader v2 - printed parts for the LEGO DUPLO 10428 train.

Every part is built from the numbers below, the same numbers the v2 sim uses.
Change a number, run `python parts.py`, and the STLs in ../stl are rebuilt.

    pip install manifold3d numpy
    python parts.py            # writes ../stl/*.stl

Units are millimetres. Parts are modelled in the sim's frame
(x = direction of travel, y = up, z = across the track) and turned
Z-up when exported, so they open the right way up in a slicer.

Fan-made. LEGO and DUPLO are trademarks of the LEGO Group, which does not
sponsor or endorse this project.
"""
import math
import os
import struct
import sys

import numpy as np
import manifold3d as m3d

M, CS = m3d.Manifold, m3d.CrossSection
SEG = 72                      # facets on a full circle

# ---------------------------------------------------------------- fit and DUPLO geometry
STUD = 16.0                   # DUPLO stud pitch
FIT = 0.10                    # clearance per side where printed parts meet LEGO studs (tune with the stud coupon)
PLATE_H = 9.6                 # DUPLO plate height
STUD_D, STUD_H = 9.6, 4.4     # stud diameter and height
WALL = 1.6                    # outer wall and top skin
TUBE_OD, TUBE_ID = 12.8, 10.4 # underside tubes, centred between four studs
RIB_W = 1.2                   # wall ribs at each stud position

# ---------------------------------------------------------------- the real DUPLO hinge (from LDraw 16686s01 / 13355s03)
HINGE_R = 7.6                 # barrel radius
HINGE_LEN = 16.8              # barrel length; the hinge plate's knuckles leave an 18.0 mm gap
PIN_R = 2.4                   # domed pins that snap into the plate's conical sockets
PIN_BASE = 8.0                # where the dome's centre sits along the axis (tip reaches PIN_BASE + PIN_R)

# ---------------------------------------------------------------- train and sim numbers
WAGON_DECK = 22.4             # wagon stud surface above the rail tops (estimate: measure yours)
HINGE_UP = WAGON_DECK + PLATE_H + 2.0   # hinge axis of a 65084 plate on the wagon, above the rail tops
PAD_Z, PAD_Y, PAD_AHEAD = 73.6, -29.6, 19.2   # follower pad from the hinge axis: across, down, forward
SKIP_TIP = 0.87               # radians the ramp tips the skip (about 50 degrees)
SKIP_L = 63.6                 # skip length along the train (4 studs)
SKIP_W = 64.0                 # skip depth, hinge to back wall
LIP_H = 9.6                   # low lip on the pouring side
BACK_H = 38.4                 # tall back wall

LUG_TOP = 49.9                # trip lug top above the rail tops (sim footH(CHUTE_MAX))
LUG_X0, LUG_X1 = 3.2, 28.0    # lug along the wagon, measured ahead of the front spot centre
LUG_Z0, LUG_Z1 = 36.8, 44.0   # lug across, measured out from the wagon centreline

HOOK_DROP = 81.6              # chute hook: from the chute floor down to the foot
HOOK_REACH = 23.2             # from the hanging bar out to the chute side wall
CHUTE_WALL_T = 4.8            # chute side wall (estimate: measure yours)

RAMP_BED = 4.8                # ramp base below the bridge rail tops
RAMP_E0, RAMP_E1 = -6.2 * STUD, 3.0 * STUD   # pad positions where the ramp starts and ends
DECK_T = 12.8                 # bridge deck edge thickness the funnel clamps on (estimate: use the gauge)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stl")


# ---------------------------------------------------------------- helpers
def box(x0, x1, y0, y1, z0, z1):
    return M.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def cyl_y(r, y0, y1, x=0.0, z=0.0, r2=None, seg=SEG):
    """Cylinder along +y."""
    c = M.cylinder(y1 - y0, r, r if r2 is None else r2, seg)
    return c.rotate([-90, 0, 0]).translate([x, y0, z])


def cyl_x(r, x0, x1, y=0.0, z=0.0, seg=SEG):
    """Cylinder along +x."""
    return M.cylinder(x1 - x0, r, r, seg).rotate([0, 90, 0]).translate([x0, y, z])


def sphere(r, x, y, z, seg=SEG):
    return M.sphere(r, seg).translate([x, y, z])


def ccw(pts):
    """Counter-clockwise copy of a polygon (CrossSection fills CCW contours)."""
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))
    return list(pts) if a > 0 else list(reversed(pts))


def prism_xy(pts, z0, z1):
    """Polygon in the (x, y) plane, extruded along z."""
    return CS([ccw(pts)]).extrude(z1 - z0).translate([0, 0, z0])


def prism_zy(pts, x0, x1):
    """Polygon in the (z, y) plane, extruded along x."""
    s = CS([ccw(pts)]).extrude(x1 - x0)           # (z, y, x)
    return s.transform([[0, 0, 1, x0], [0, 1, 0, 0], [1, 0, 0, 0]])


def union(parts):
    return M.batch_boolean(parts, m3d.OpType.Add)


def zip_slot(cx, cz, y0, y1, along_x=True, w=4.5, l=2.5):
    """A slot a 4 mm zip tie passes through (vertical, through y)."""
    return box(cx - w / 2, cx + w / 2, y0, y1, cz - l / 2, cz + l / 2) if along_x else \
        box(cx - l / 2, cx + l / 2, y0, y1, cz - w / 2, cz + w / 2)


def duplo_plate(nx, nz, fit=FIT, studs=True):
    """A DUPLO plate nx by nz studs, centred on x/z, bottom at y = 0. Hollow underside with tubes and ribs."""
    lx, lz = nx * STUD - 0.2, nz * STUD - 0.2
    body = box(-lx / 2, lx / 2, 0, PLATE_H, -lz / 2, lz / 2)
    cav = box(-lx / 2 + WALL, lx / 2 - WALL, -1, PLATE_H - WALL, -lz / 2 + WALL, lz / 2 - WALL)
    keep = []
    sx = [(i - (nx - 1) / 2) * STUD for i in range(nx)]
    sz = [(j - (nz - 1) / 2) * STUD for j in range(nz)]
    for i in range(nx - 1):                                   # tubes between four studs
        for j in range(nz - 1):
            x, z = (sx[i] + sx[i + 1]) / 2, (sz[j] + sz[j + 1]) / 2
            od = TUBE_OD / 2 - fit
            keep.append(cyl_y(od, 0, PLATE_H - WALL + 0.1, x, z) - cyl_y(TUBE_ID / 2, -1, PLATE_H, x, z))
    inner_x, inner_z = lx / 2 - WALL, lz / 2 - WALL
    for x in sx:                                               # ribs that touch the studs at the walls
        for s in (-1, 1):
            face = s * (STUD * nz / 2 - STUD / 2 + STUD_D / 2 + fit)
            keep.append(box(x - RIB_W / 2, x + RIB_W / 2, 0, PLATE_H - WALL + 0.1,
                            min(face, s * inner_z), max(face, s * inner_z)))
    for z in sz:
        for s in (-1, 1):
            face = s * (STUD * nx / 2 - STUD / 2 + STUD_D / 2 + fit)
            keep.append(box(min(face, s * inner_x), max(face, s * inner_x), 0, PLATE_H - WALL + 0.1,
                            z - RIB_W / 2, z + RIB_W / 2))
    plate = (body - cav) + union(keep)
    if studs:
        st = []
        for x in sx:
            for z in sz:
                st.append(cyl_y(STUD_D / 2, PLATE_H - 0.01, PLATE_H + STUD_H, x, z)
                          - cyl_y(3.6, PLATE_H + 1.2, PLATE_H + STUD_H + 1, x, z))
        plate = plate + union(st)
    return plate


# ---------------------------------------------------------------- parts
def hinge_half(pin_r=PIN_R):
    """The DUPLO hinge half (barrel + domed pins) on the x axis, like the tipper box 35960 has."""
    h = cyl_x(HINGE_R, -HINGE_LEN / 2, HINGE_LEN / 2)
    for s in (-1, 1):
        h = h + cyl_x(pin_r, min(s * 6.6, s * PIN_BASE), max(s * 6.6, s * PIN_BASE)) \
              + sphere(pin_r, s * PIN_BASE, 0, 0)
    return h


def skip():
    """Tipping skip. Hinge axis at the origin along x; the box runs inward along +z.
    It sits on a real 65084 (or 13355) DUPLO hinge plate in place of the tipper box."""
    fy0 = 2.4 + 0.4                      # floor underside: just above the hinge plate's studs
    fy1 = fy0 + 3.0                      # floor top
    z0 = HINGE_R + 1.6                   # clear of the plate's knuckles (radius 7.6) as it turns
    hl = SKIP_L / 2
    t = 3.0
    floor = box(-hl, hl, fy0, fy1, z0, SKIP_W)
    lip = box(-hl, hl, fy0, fy1 + LIP_H, z0, z0 + t)
    back = box(-hl, hl, fy0, fy0 + BACK_H, SKIP_W - t, SKIP_W)
    end_pts = [(z0, fy0), (SKIP_W, fy0), (SKIP_W, fy0 + BACK_H), (z0 + 6, fy1 + LIP_H), (z0, fy1 + LIP_H)]
    ends = prism_zy(end_pts, -hl, -hl + t) + prism_zy(end_pts, hl - t, hl)
    # web from the barrel into the floor, only between the plate's knuckles (|x| < 8.4)
    web = prism_zy([(0, -HINGE_R + 1.5), (z0 + 12, fy0), (z0 + 12, fy1), (0, HINGE_R - 1.0)],
                   -HINGE_LEN / 2, HINGE_LEN / 2)
    # follower arm: out of the back wall, down outside the wagon to a pad that rides the ramp
    ax, aw, at = PAD_AHEAD, 7.0, 6.0
    stub = box(ax - aw / 2, ax + aw / 2, fy0 + 4, fy0 + 12, SKIP_W - 1, PAD_Z + at / 2)
    leg = box(ax - aw / 2, ax + aw / 2, PAD_Y + 3, fy0 + 12, PAD_Z - at / 2, PAD_Z + at / 2)
    gusset = prism_zy([(SKIP_W - 1, fy0 + 4), (PAD_Z - at / 2, fy0 + 4), (PAD_Z - at / 2, fy0 - 10)],
                      ax - aw / 2, ax + aw / 2)
    pad = M.hull_points(np.array([[ax + sx * 5, PAD_Y + 3, PAD_Z + sz * 3.5]
                                  for sx in (-1, 1) for sz in (-1, 1)] +
                                 [[ax + sx * (5 - 3 * (1 - math.cos(a))), PAD_Y + 3 - 3 * math.sin(a), PAD_Z + sz * 3.5]
                                  for sx in (-1, 1) for sz in (-1, 1) for a in np.linspace(0, math.pi / 2, 9)]))
    body = union([floor, lip, back, ends, web, stub, leg, gusset, pad])
    body = body - cyl_x(HINGE_R + 1.0, -16.5, -HINGE_LEN / 2 - 0.3) - cyl_x(HINGE_R + 1.0, HINGE_LEN / 2 + 0.3, 16.5)
    return body + hinge_half()


def lug_plate():
    """4x4 DUPLO plate for the wagon's front spot, with the trip lug out past its left side."""
    p = duplo_plate(4, 4)
    top = LUG_TOP - WAGON_DECK           # lug top above the plate bottom
    zo = -32.0                           # the wagon's left edge = the plate edge
    arm = box(LUG_X0, LUG_X1, 0, PLATE_H, -LUG_Z1, zo + WALL)
    post = box(LUG_X0, LUG_X1, 0, top, -LUG_Z1, -LUG_Z0)
    brace = prism_xy([(LUG_X0, PLATE_H), (LUG_X1, PLATE_H), (LUG_X1, top - 4)], -LUG_Z1, -LUG_Z0)
    return p + arm + post + brace


def chute_hook():
    """Hangs from the bottom of the orange chute (4775); its foot is what the trip lug catches.
    Strap it on with two zip ties through the slots, the upright against the chute's outer side wall."""
    w = 12.0                              # width along the chute
    bar = box(0, 8, -HOOK_DROP, 6, -w / 2, w / 2)
    foot = box(-1, 9.6, -HOOK_DROP, -HOOK_DROP + 5.2, -6.4, 6.4)
    arm = box(0, HOOK_REACH + CHUTE_WALL_T + 0.4 + 4, 0, 6, -w / 2, w / 2)
    up_x = HOOK_REACH + CHUTE_WALL_T + 0.4
    upright = box(up_x, up_x + 4, 0, 28, -w / 2, w / 2)
    part = union([bar, foot, arm, upright])
    for y in (11, 22):                    # zip-tie slots through the upright
        part = part - box(up_x - 1, up_x + 5, y - 1.25, y + 1.25, -2.25, 2.25)
    part = part - zip_slot(14, 0, -1, 7, along_x=False)
    return part


def ramp_profile():
    """(x, height-above-bed) points of the ramp top, from the sim's rampU/rampH."""
    def smooth(t):
        t = min(1, max(0, t)); return t * t * (3 - 2 * t)

    def u_of(e):
        e = e / STUD
        if e < -6 or e > 3: return 0.0
        return smooth((e + 6) / 5.5) if e < -0.5 else 1.0

    def h(u):
        a = SKIP_TIP * u
        return HINGE_UP + PAD_Y * math.cos(a) + PAD_Z * math.sin(a)

    pts = []
    for e in np.arange(RAMP_E0, RAMP_E1 + 0.01, 2.0):
        pts.append((e - RAMP_E0, h(u_of(e)) - 1.9 + RAMP_BED))
    return pts


def ramp():
    """Lifts the skip's follower pad on the bridge, holds it, then drops it off a sheer end.
    The bridge is the travel direction; mount it so the pad runs along its top."""
    prof = ramp_profile()
    L = prof[-1][0]
    top_w, foot_w, foot_t = 10.0, 30.0, 4.0
    fin = prism_xy([(0, 0)] + prof + [(L, 0)], -top_w / 2, top_w / 2)
    foot = box(-6, L + 6, 0, foot_t, -foot_w / 2, foot_w / 2)
    ribs = []
    for x in np.arange(18, L - 10, 24):
        hgt = min(30.0, max(p[1] for p in prof if abs(p[0] - x) < 2) - 2)
        ribs.append(prism_zy([(-foot_w / 2, 0), (foot_w / 2, 0), (0, hgt)], x - 1.5, x + 1.5))
    part = union([fin, foot] + ribs)
    for x in (2, L / 2, L - 2):
        for s in (-1, 1):
            part = part - zip_slot(x, s * 11.5, -1, foot_t + 1)
    return part


def funnel():
    """Slide from the bridge deck's south edge down into the chute's catch end, clamped on the deck edge."""
    W = 6.4 * STUD
    top, bot = (2.9 * STUD, 9.3 * STUD), (4.4 * STUD, 7.75 * STUD)        # (z, y) in the sim
    dz, dy = bot[0] - top[0], bot[1] - top[1]
    L = math.hypot(dz, dy)
    nz, ny = -dy / L, dz / L                                                # normal, pointing up
    t = 3.5
    tray = [(top[0], top[1]), (bot[0], bot[1]), (bot[0] - nz * t, bot[1] - ny * t), (top[0] - nz * t, top[1] - ny * t)]
    tray = [(z - top[0], y - top[1]) for z, y in tray]
    part = prism_zy(tray, -W / 2, W / 2)
    wall = [(0, 0), (dz, dy), (dz, dy + 16), (0, 16)]
    part = part + prism_zy(wall, -W / 2, -W / 2 + 3) + prism_zy(wall, W / 2 - 3, W / 2)
    # C-clamp over the deck edge: the tray's top edge sits on the deck, a jaw reaches under it
    gap = DECK_T + 0.4
    jaw = [(-12, 0), (3, 0), (3, -gap - 4), (-8, -gap - 4), (-8, -gap), (0, -gap), (0, -t), (-12, -t)]
    for x0 in (-W / 2 + 4, W / 2 - 20):
        part = part + prism_zy(jaw, x0, x0 + 16)
    return part


# ---------------------------------------------------------------- test pieces
def coupon_studs():
    """Three 2x2 plates at FIT 0.0 / 0.1 / 0.2 (one, two, three notches). Keep the one that grips like LEGO."""
    out = []
    for i, f in enumerate((0.0, 0.1, 0.2)):
        p = duplo_plate(2, 2, fit=f)
        for n in range(i + 1):
            p = p - box(-14 + n * 4, -12 + n * 4, PLATE_H - 1.2, PLATE_H + 0.1, -16, -14.6)
        out.append(p.translate([i * 40, 0, 0]))
    return union(out)


def coupon_hinge():
    """The hinge half on a tab, with pins of radius 2.2 / 2.4 (one, two notches). Snap each into a 65084 plate."""
    out = []
    for i, r in enumerate((2.2, 2.4)):
        p = hinge_half(r) + box(-HINGE_LEN / 2, HINGE_LEN / 2, -3, 3, 0, 30)
        for n in range(i + 1):
            p = p - box(-6 + n * 4, -4.5 + n * 4, 2, 4, 24, 28)
        out.append(p.translate([i * 40, 0, 0]))
    return union(out)


def gauge():
    """Two flat combs: slots 10-16 mm for the bridge deck edge, 3-6 mm for the chute side wall.
    Slide them over the edge and read the size that fits snugly; set DECK_T and CHUTE_WALL_T."""
    out, z0 = [], 0.0
    for sizes in ([10, 11, 12, 12.8, 13.5, 14, 15, 16], [3, 4, 4.8, 5.5, 6]):
        x, cuts = 6.0, []
        for s in sizes:
            cuts.append(box(x, x + s, -1, 5, z0 + 8, z0 + 30))
            x += s + 6
        body = box(0, x, 0, 4, z0, z0 + 28)
        for c in cuts:
            body = body - c
        out.append(body)
        z0 += 36
    return union(out)


PARTS = {
    "skip": (skip, "Tipping skip with the DUPLO hinge half. Snaps into a 65084 or 13355 hinge plate."),
    "lug_plate": (lug_plate, "4x4 plate with the trip lug, on the wagon's front spot."),
    "chute_hook": (chute_hook, "Hangs under the orange chute; the lug catches its foot."),
    "ramp": (ramp, "Tipping ramp for the bridge top."),
    "funnel": (funnel, "Slide from the bridge deck into the chute."),
    "test_stud_fit": (coupon_studs, "Stud-fit test: three 2x2 plates."),
    "test_hinge_fit": (coupon_hinge, "Hinge-fit test: two pin sizes."),
    "test_gauge": (gauge, "Gauge for the bridge deck and chute wall."),
}


# ---------------------------------------------------------------- export
def to_zup(part):
    """Sim frame (y up) to print frame (z up): (x, y, z) -> (x, -z, y), then onto the bed."""
    p = part.transform([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0]])
    lo, _ = np.array(p.bounding_box()[:3]), None
    return p.translate([-lo[0], -lo[1], -lo[2]])


def write_stl(part, path, name):
    mesh = part.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]
    f = np.asarray(mesh.tri_verts)
    tri = v[f]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    with open(path, "wb") as fh:
        fh.write(("Big Loader v2 " + name).encode()[:80].ljust(80, b" "))
        fh.write(struct.pack("<I", len(f)))
        rec = np.zeros(len(f), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
        rec["n"], rec["v"] = n, tri
        fh.write(rec.tobytes())
    return len(f)


def main(names=None):
    os.makedirs(OUT, exist_ok=True)
    report = []
    for name, (fn, desc) in PARTS.items():
        if names and name not in names:
            continue
        part = fn()
        if part.status() != m3d.Error.NoError or part.is_empty():
            raise SystemExit(f"{name}: bad solid ({part.status()})")
        part = to_zup(part)
        bb = part.bounding_box()
        size = [bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2]]
        tris = write_stl(part, os.path.join(OUT, name + ".stl"), name)
        pieces = len(part.decompose())
        report.append((name, size, part.volume() / 1000, tris, pieces, part.genus()))
        print(f"{name:15s} {size[0]:6.1f} x {size[1]:6.1f} x {size[2]:6.1f} mm  "
              f"{part.volume() / 1000:6.1f} cm3  {tris:6d} tris  pieces={pieces}  genus={part.genus()}")
    return report


if __name__ == "__main__":
    main(sys.argv[1:])
