# It is Soft Info - 2D FEM: Elasticity, video 3
# Hooke's law in 2D: stress = D strain, with D for plane stress (thin plates, sz = 0) or plane strain (long bodies,
# ez = 0). Our example: a strain gauge rosette (0, 45 and 90 degrees) glued to an aluminium bracket. The rosette gives
# ex, ey and gxy; D turns them into stresses. Then what happens to D as Poisson's ratio approaches 0.5.
# Licence: MIT. Free to use, change and share.

import numpy as np

E, NU = 70e3, 0.33                       # aluminium: MPa, Poisson's ratio
GAUGES = (600e-6, 200e-6, -100e-6)       # rosette readings at 0, 45 and 90 degrees


def D_plane_stress(E, nu):
    return E / (1 - nu ** 2) * np.array([[1, nu, 0], [nu, 1, 0], [0, 0, (1 - nu) / 2]])


def D_plane_strain(E, nu):
    return E / ((1 + nu) * (1 - 2 * nu)) * np.array([[1 - nu, nu, 0], [nu, 1 - nu, 0], [0, 0, (1 - 2 * nu) / 2]])


def rosette(e0, e45, e90):
    """A 0-45-90 rosette: ex = e0, ey = e90 and, from the 45 degree gauge, gxy = 2 e45 - e0 - e90."""
    return np.array([e0, e90, 2 * e45 - e0 - e90])


def hooke_3d(sx, sy, sz, E, nu):
    """The direct strains from the 3D law: ex = (sx - nu (sy + sz)) / E, and so on."""
    return np.array([sx - nu * (sy + sz), sy - nu * (sx + sz), sz - nu * (sx + sy)]) / E


if __name__ == "__main__":
    eps = rosette(*GAUGES)
    print("strains from the rosette (micro):", np.round(eps * 1e6, 1))
    s = D_plane_stress(E, NU) @ eps
    print("plane stress D (MPa):\n", np.round(D_plane_stress(E, NU), 0))
    print(f"stresses: sx = {s[0]:.2f}, sy = {s[1]:.2f}, txy = {s[2]:.2f} MPa")
    print("check with the 3D law (sz = 0): strains back (micro):", np.round(hooke_3d(s[0], s[1], 0, E, NU)[:2] * 1e6, 1),
          f"; ez = {hooke_3d(s[0], s[1], 0, E, NU)[2] * 1e6:.1f} micro (the plate gets thinner)")
    p = D_plane_strain(E, NU) @ eps
    print(f"if it were plane strain: sx = {p[0]:.2f}, sy = {p[1]:.2f} MPa, sz = {NU * (p[0] + p[1]):.2f} MPa")
    print("D11 as nu grows (plane stress, plane strain), MPa:")
    for nu in (0.0, 0.25, 0.33, 0.45, 0.49, 0.499):
        print(f"  nu = {nu:5.3f}: {D_plane_stress(E, nu)[0, 0]:9.0f}  {D_plane_strain(E, nu)[0, 0]:11.0f}")
    q = rosette(-300e-6, 150e-6, 400e-6)
    qs = D_plane_stress(210e3, 0.3) @ q
    print("quiz, steel, readings -300, 150, 400 micro: strains", np.round(q * 1e6, 1), "stresses", np.round(qs, 2))
