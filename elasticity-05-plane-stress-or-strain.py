# It is Soft Info - 2D FEM: Elasticity, video 5
# Plane stress or plane strain? The same ring cross-section, two very different bodies:
#   a thin steel ring (a washer, faces free: plane stress) and a long buried steel pipe (ends held: plane strain).
# Inside radius 50 mm, outside 80 mm, inside pressure 20 MPa. The in-plane stresses are the same (Lame's solution);
# the stress along the axis and the displacements are not.
# Licence: MIT. Free to use, change and share.

import numpy as np

A, B, P = 50.0, 80.0, 20.0               # mm, mm, MPa
E, NU = 210e3, 0.3                       # steel


def lame(r):
    """Radial and hoop stress (MPa) in a ring with inside pressure P; the same in plane stress and plane strain."""
    c = P * A ** 2 / (B ** 2 - A ** 2)
    return c * (1 - B ** 2 / r ** 2), c * (1 + B ** 2 / r ** 2)


def radial_move(r, plane):
    """The radial displacement u = r e_theta, with e_theta from Hooke's law: sz = 0 or ez = 0."""
    sr, st = lame(r)
    if plane == "stress":
        return r * (st - NU * sr) / E
    return r * ((1 - NU ** 2) * st - NU * (1 + NU) * sr) / E


def axial(r, plane):
    """The stress along the axis (plane strain) and the strain along it (plane stress)."""
    sr, st = lame(r)
    if plane == "strain":
        return NU * (sr + st)                     # MPa
    return -NU * (sr + st) / E                    # thickness strain


if __name__ == "__main__":
    for r in (A, 65.0, B):
        sr, st = lame(r)
        print(f"r = {r:4.0f} mm: sr = {sr:7.2f}, st = {st:6.2f} MPa;  u {radial_move(r, 'stress') * 1000:.2f} micron"
              f" (plane stress), {radial_move(r, 'strain') * 1000:.2f} micron (plane strain)")
    print(f"plane strain: sz = {axial(A, 'strain'):.2f} MPa everywhere;  plane stress: ez = {axial(A, 'stress') * 1e6:.1f} micro")
    d = (radial_move(A, "stress") - radial_move(A, "strain")) / radial_move(A, "strain")
    print(f"the inside surface moves {100 * d:.1f} % more in plane stress")
    B = 100.0                                     # the quiz: a thicker pipe, outside radius 100 mm
    sr, st = lame(A)
    print(f"quiz, outside radius 100 mm: st at the inside {st:.2f} MPa, sz {axial(A, 'strain'):.2f} MPa,",
          f"u at the inside {radial_move(A, 'stress') * 1000:.2f} and {radial_move(A, 'strain') * 1000:.2f} micron")
