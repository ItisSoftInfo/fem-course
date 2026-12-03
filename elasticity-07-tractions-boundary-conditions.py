# It is Soft Info - 2D FEM: Elasticity, video 7
# Tractions and boundary conditions, one component at a time. On an edge with outward normal n, the stresses give the
# traction t = (sx nx + txy ny, txy nx + sy ny), the force per area the edge passes on. At every edge point, in each
# direction, we give either the displacement or the traction, never both and never neither.
# 1. Water on the sloping upstream face of a concrete dam, 20 m deep. 2. The corrected stress field of video 1 on its
# 1 m square plate: what loads must its edges carry? Their forces must balance.
# Licence: MIT. Free to use, change and share.

import numpy as np

RHO_W, G, DEPTH, SLOPE = 1000.0, 9.81, 20.0, 10.0        # water, depth (m), face leaning 1 in 10 from vertical


def traction(sx, sy, txy, n):
    n = np.asarray(n, float) / np.linalg.norm(n)
    return np.array([sx * n[0] + txy * n[1], txy * n[0] + sy * n[1]])


def dam_face(y):
    """Water pressure (kPa) at height y and the traction it puts on the face; the outward normal points into the
    water, up and to the left, so the water pushes the dam right and down."""
    p = RHO_W * G * (DEPTH - y) / 1000
    beta = np.arctan(1 / SLOPE)
    n = np.array([-np.cos(beta), np.sin(beta)])
    return p, -p * n + 0.0


def field(x, y):
    """The corrected field of video 1 (MPa, x and y in m)."""
    return 200 * x * y, 100 * x ** 2, -100 * y ** 2


EDGES = {"left x = 0": ((-1, 0), lambda s: (0.0, s)), "right x = 1": ((1, 0), lambda s: (1.0, s)),
         "bottom y = 0": ((0, -1), lambda s: (s, 0.0)), "top y = 1": ((0, 1), lambda s: (s, 1.0))}


def edge_forces(n_pts=2001):
    """The total force (MN per m of thickness) each edge of the plate must carry, by the trapezium rule."""
    s = np.linspace(0, 1, n_pts)
    out = {}
    for name, (n, pt) in EDGES.items():
        t = np.array([traction(*field(*pt(v)), n) for v in s])
        out[name] = np.trapezoid(t, s, axis=0)
    return out


if __name__ == "__main__":
    for y in (0.0, 10.0, 20.0):
        p, t = dam_face(y)
        print(f"dam face at y = {y:4.1f} m: p = {p:6.2f} kPa, traction tx = {t[0]:7.2f}, ty = {t[1]:6.2f} kPa")
    forces = edge_forces()
    for name, f in forces.items():
        print(f"plate edge {name:12s}: force {f[0]:+8.3f}, {f[1]:+8.3f} MN per m")
    tot = sum(forces.values())
    print("sum of the edge forces:", np.round(tot, 6) + 0.0, "(balanced, as there is no body force)")
    for name, rule in (("fixed", "u = 0, v = 0"), ("roller on the floor", "v = 0, tx = 0"), ("free edge", "tx = 0, ty = 0"),
                       ("pressure p", "t = -p n"), ("line of symmetry", "normal displacement 0, tangential traction 0")):
        print(f"  {name:20s} {rule}")
    tq = traction(44.54, 7.70, -2.63, (np.cos(np.radians(30)), np.sin(np.radians(30))))
    nq = np.array([np.cos(np.radians(30)), np.sin(np.radians(30))])
    print(f"quiz: edge normal at 30 deg: t = {tq.round(2)} MPa; normal part {tq @ nq:.2f}, shear part"
          f" {tq @ np.array([-nq[1], nq[0]]):.2f} MPa")
