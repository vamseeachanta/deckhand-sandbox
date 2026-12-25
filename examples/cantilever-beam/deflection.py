"""Tip deflection of a cantilever beam: free-end point load and uniform load.

Euler-Bernoulli, linear-elastic, small-deflection assumptions:

    delta = P * L**3 / (3 * E * I)     point load P at the free end
    delta = w * L**4 / (8 * E * I)     uniformly distributed load w on the span

Dependency-free. Run with:  python3 deflection.py
"""


def tip_deflection_point_load(load, length, youngs_modulus, second_moment):
    """Return cantilever tip deflection (m) for a free-end point load.

    Args:
        load:           Point load P at the free end (N).
        length:         Beam length L (m).
        youngs_modulus: Young's modulus E (Pa).
        second_moment:  Second moment of area I (m**4).
    """
    return load * length**3 / (3.0 * youngs_modulus * second_moment)


def tip_deflection_udl(w, length, youngs_modulus, second_moment):
    """Return cantilever tip deflection (m) for a uniformly distributed load.

    Args:
        w:              Distributed load along the whole beam (N/m).
        length:         Beam length L (m).
        youngs_modulus: Young's modulus E (Pa).
        second_moment:  Second moment of area I (m**4).
    """
    return w * length**4 / (8.0 * youngs_modulus * second_moment)


if __name__ == "__main__":
    # Structural-steel cantilever worked example.
    P = 5000.0      # N
    L = 2.0         # m
    E = 200.0e9     # Pa (200 GPa)
    I = 8.0e-6      # m**4

    delta = tip_deflection_point_load(P, L, E, I)
    print("Cantilever tip deflection under a free-end point load")
    print(f"  P = {P:.0f} N, L = {L:.1f} m, E = {E:.3g} Pa, I = {I:.3g} m^4")
    print(f"  delta = {delta:.6e} m = {delta * 1000.0:.3f} mm")

    w = 2500.0      # N/m, the same 5000 N total spread along the beam
    delta_udl = tip_deflection_udl(w, L, E, I)
    print("Cantilever tip deflection under a uniformly distributed load")
    print(f"  w = {w:.0f} N/m, L = {L:.1f} m, E = {E:.3g} Pa, I = {I:.3g} m^4")
    print(f"  delta = {delta_udl:.6e} m = {delta_udl * 1000.0:.3f} mm")
