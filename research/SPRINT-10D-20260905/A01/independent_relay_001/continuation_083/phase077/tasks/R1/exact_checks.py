"""Exact diagnostics only; no physical inverse-scattering computation.

Run with the already installed permitted Python interpreter. Standard library only.
"""
from fractions import Fraction
from itertools import product
import json


def components(vertices, edges):
    unseen = set(vertices)
    out = []
    while unseen:
        todo = [min(unseen)]
        comp = set(todo)
        unseen.difference_update(comp)
        while todo:
            x = todo.pop()
            for a, b in edges:
                y = b if a == x else a if b == x else None
                if y in unseen:
                    unseen.remove(y)
                    comp.add(y)
                    todo.append(y)
        out.append(comp)
    return out


def exact_cover_test(n):
    """Cycle covers with a common seed and an edgewise true-domain cover.

    Edgewise coverage is essential: a 1-only to 2-only edge would not model
    an open cover of the underlying continuous edge.
    """
    edges = [(i, (i + 1) % n) for i in range(n)]
    checked = 0
    nonforced_seen = 0
    for rest in product((1, 2, 3), repeat=n - 1):
        masks = (3,) + rest
        if any((masks[a] & masks[b]) == 0 for a, b in edges):
            continue
        all_comps = []
        forced_comps = []
        for bit in (1, 2):
            verts = {i for i, m in enumerate(masks) if m & bit}
            comps = components(verts, edges)
            forced = [c for c in comps if 0 in c or any(masks[i] == bit for i in c)]
            all_comps.append(comps)
            forced_comps.append(forced)
        forced_union = set().union(*(c for side in forced_comps for c in side))
        assert forced_union == set(range(n))
        for j in (0, 1):
            for c in all_comps[j]:
                if c in forced_comps[j]:
                    continue
                nonforced_seen += 1
                neighbors = [d for d in all_comps[1-j] if c & d]
                assert len(neighbors) == 1
                assert c <= neighbors[0]
                assert neighbors[0] in forced_comps[1-j]
        checked += 1
    return {"n": n, "admissible_cover_assignments": checked,
            "nonforced_components_checked": nonforced_seen,
            "forced_cover_and_leaf_assertions": "all passed"}


def sin_half_pi_integer(m):
    return (0, 1, 0, -1)[m % 4]


def cos_half_pi_integer(m):
    return (1, 0, -1, 0)[m % 4]


nu = Fraction(9, 2)
# r derivatives and theta derivative coefficients for r^nu cos(nu theta).
radial = nu * (nu - 1) + nu
angular = -nu * nu
assert radial + angular == 0
wall_lifts = {"D1": {"low": 9, "high": -7},
              "D2": {"low": 17, "high": 1},
              "A": {"low": 13, "high": -3}}
walls = {}
for label, faces in wall_lifts.items():
    walls[label] = {}
    for face, t in faces.items():
        value = cos_half_pi_integer(t)
        # Outward material normal is -e_theta at low and +e_theta at high.
        sign = 1 if face == "low" else -1
        density_coefficient = sign * nu * sin_half_pi_integer(t)
        assert value == 0
        assert density_coefficient != 0
        walls[label][face] = {"lifted_t": t, "value_cos": value,
                              "q_coefficient": str(density_coefficient),
                              "q_remaining_factor": "r^(7/2) exp(ikz)"}
# Shift by 18 units gives phase shift 9pi, hence a sign reversal.
assert all(cos_half_pi_integer(t - 18) == -cos_half_pi_integer(t)
           for t in range(-30, 31))

report = {
    "scope": "exact auxiliary topology and algebra diagnostics; not physical scattering evidence",
    "finite_cover_checks": [exact_cover_test(n) for n in range(3, 10)],
    "helmholtz_radial_coefficient": str(radial),
    "helmholtz_angular_coefficient": str(angular),
    "radial_plus_angular_exact": str(radial + angular),
    "z_plus_k_squared_exact": "-k^2+k^2=0",
    "relative_material_wall_checks": walls,
    "branch_shift_18_units": "exact sign reversal",
    "missing_physical_conditions": ["compact smooth whole R3 walls", "zero cap traces",
                                    "coefficient-one plane wave plus outgoing field"],
}
print(json.dumps(report, indent=2))
