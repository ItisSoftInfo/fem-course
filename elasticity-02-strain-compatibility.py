# It is Soft Info - 2D FEM: Elasticity, video 2
# Strain from displacement: ex = du/dx, ey = dv/dy, gxy = du/dy + dv/dx (small strains).
# 1. A rubber bearing pad under a bridge deck, 50 mm thick: the deck slides 10 mm and presses the pad 0.5 mm.
# 2. A turn without stretching: a small rotation gives no strain; a large one shows where small-strain theory ends.
# 3. Compatibility: d2(ex)/dy2 + d2(ey)/dx2 = d2(gxy)/dx dy, or no displacement can produce the strains.
# Licence: MIT. Free to use, change and share.

import numpy as np
import sympy as sp

x, y, th = sp.symbols("x y theta")
T_PAD, SLIDE, SQUASH = 50.0, 10.0, 0.5            # pad thickness, deck slide and squash (mm)


def strains(u, v):
    """Small strains (ex, ey, gxy) from the displacements u(x, y) and v(x, y)."""
    return sp.simplify(sp.diff(u, x)), sp.simplify(sp.diff(v, y)), sp.simplify(sp.diff(u, y) + sp.diff(v, x))


def compatible(ex, ey, gxy):
    """The compatibility condition, left side minus right side: zero if some displacement can produce the strains."""
    return sp.simplify(sp.diff(ex, y, 2) + sp.diff(ey, x, 2) - sp.diff(gxy, x, y))


def rotation(u, v):
    """The small rotation of the material: (dv/dx - du/dy) / 2; it makes no strain."""
    return sp.simplify((sp.diff(v, x) - sp.diff(u, y)) / 2)


pad_u, pad_v = SLIDE * y / T_PAD, -SQUASH * y / T_PAD          # the bottom (y = 0) is glued to the pier
small_u, small_v = -th * y, th * x                             # a small rotation by theta (radians)
turn_u = x * (sp.cos(th) - 1) - y * sp.sin(th)                 # the exact rotation
turn_v = x * sp.sin(th) + y * (sp.cos(th) - 1)


if __name__ == "__main__":
    ex, ey, g = strains(pad_u, pad_v)
    print(f"pad: ex = {float(ex):.3f}, ey = {float(ey):.3f}, gxy = {float(g):.3f}  (shear angle {np.degrees(float(g)):.1f} degrees)")
    print("small rotation: strains", strains(small_u, small_v))
    ex, ey, g = strains(turn_u, turn_v)
    print("exact rotation: ex = ey =", ex, ", gxy =", g)
    for deg in (1, 5, 10, 30):
        print(f"  {deg:2d} degrees: false strain ex = {float(ex.subs(th, np.radians(deg))):+.6f}")
    print("compatibility of the pad strains:", compatible(*strains(pad_u, pad_v)))
    s = (sp.Rational(1, 1000) * y ** 2, 0, 0)                  # x and y in meters
    print("ex = 0.001 y^2, ey = 0, gxy = 0: compatibility gives", float(compatible(*s)), "(not zero: incompatible)")
    s = (sp.Rational(1, 1000) * y ** 2, sp.Rational(1, 1000) * x ** 2, sp.Rational(4, 1000) * x * y)
    print("ex = 0.001 y^2, ey = 0.001 x^2, gxy = 0.004 x y: compatibility gives", compatible(*s))
    print("  made by u = 0.001 x y^2, v = 0.001 x^2 y:", [sp.simplify(a - b) == 0 for a, b in zip(strains(x * y ** 2 / 1000, x ** 2 * y / 1000), s)])
    q_u, q_v = sp.Rational(4, 1000) * x + sp.Rational(12, 10000) * y, sp.Rational(18, 10000) * x - sp.Rational(35, 10000) * y
    qe = [float(e) for e in strains(q_u, q_v)]
    print(f"quiz: u = 0.004 x + 0.0012 y, v = 0.0018 x - 0.0035 y: ex = {qe[0]}, ey = {qe[1]}, gxy = {qe[2]};",
          f"rotation {float(rotation(q_u, q_v))} rad")
