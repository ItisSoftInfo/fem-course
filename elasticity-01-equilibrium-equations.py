# It is Soft Info - 2D FEM: Elasticity, video 1
# Equilibrium inside a solid. Every small piece of a loaded body is in balance:
#   d(sx)/dx + d(txy)/dy + bx = 0   and   d(txy)/dx + d(sy)/dy + by = 0   (b: body force per volume, e.g. weight).
# 1. A 2 m concrete column standing under its own weight. 2. A stress field a colleague proposes for a 1 m steel
# plate: is it in equilibrium, and what body force would it need? Checked by sympy and by the forces on a small square.
# Licence: MIT. Free to use, change and share.

import numpy as np
import sympy as sp

x, y = sp.symbols("x y")

# 1. The column: concrete, 2 m tall, standing on its base (y up, y = 0 at the base)
RHO, G, H = 2400.0, 9.81, 2.0                   # kg/m3, m/s2, m
by_column = -RHO * G                            # N/m3: the weight pulls down
sy_column = -RHO * G * (H - y)                  # Pa: compression grows towards the base

# 2. The proposed plate field (MPa, with x and y in meters; 0 to 1 m)
FIELD = dict(sx=200 * x * y, sy=100 * y ** 2, txy=-100 * y ** 2)


def body_force_needed(sx, sy, txy):
    """The body force (bx, by) that would put the field in equilibrium: minus the divergence of the stresses."""
    bx = -(sp.diff(sx, x) + sp.diff(txy, y))
    by = -(sp.diff(txy, x) + sp.diff(sy, y))
    return sp.simplify(bx), sp.simplify(by)


def square(sx, sy, txy, x0, y0, d):
    """The free-body way: the net force on a small d x d square centred at (x0, y0), from the stresses at the middle
    of its four faces, divided by its volume (per meter of thickness). It should equal minus the body force."""
    f = {k: sp.lambdify((x, y), v) for k, v in dict(sx=sx, sy=sy, txy=txy).items()}
    fx = (f["sx"](x0 + d / 2, y0) - f["sx"](x0 - d / 2, y0)) * d + (f["txy"](x0, y0 + d / 2) - f["txy"](x0, y0 - d / 2)) * d
    fy = (f["txy"](x0 + d / 2, y0) - f["txy"](x0 - d / 2, y0)) * d + (f["sy"](x0, y0 + d / 2) - f["sy"](x0, y0 - d / 2)) * d
    return fx / d ** 2, fy / d ** 2


if __name__ == "__main__":
    print(f"column: sy = {sp.simplify(sy_column)} Pa;  at the base {float(sy_column.subs(y, 0)) / 1e3:.2f} kPa")
    print(f"  d(sy)/dy + by = {sp.simplify(sp.diff(sy_column, y) + by_column)}  (in equilibrium)")
    bx, by = body_force_needed(**FIELD)
    print(f"plate field: body force needed bx = {bx}, by = {by}  (MN/m3)")
    for pt in [(0.5, 0.5), (0.2, 0.8), (0.9, 0.3)]:
        fx, fy = (round(v, 6) + 0.0 for v in square(**FIELD, x0=pt[0], y0=pt[1], d=0.01))
        print(f"  square at {pt}: net force {fx:+.3f}, {fy:+.3f} MN/m3;  by needed {float(by.subs({x: pt[0], y: pt[1]})):+.1f}")
    print(f"  steel's own weight is only {7850 * 9.81 / 1e6:.3f} MN/m3: the proposed field is wrong")
    fixed = dict(FIELD, sy=100 * x ** 2)
    print("corrected field, sy = 100 x^2: body force needed", body_force_needed(**fixed))
    q = dict(sx=60 * x * y, sy=20 * y ** 3, txy=-30 * y ** 2)
    print("quiz field: body force needed", body_force_needed(**q))
