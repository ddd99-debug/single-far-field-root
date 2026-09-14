#!/usr/bin/env python3
"""Exact algebra supporting R015; not a PDE solver or independent audit.

Run in a new output directory.  --check-local-inputs only hashes frozen files.
All theorem-wide analytic estimates and the full physical scope are in RESULT.md.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


def fs(q: F) -> str:
    return str(q)


def check_domains() -> list[dict[str, object]]:
    # Exponents in exp(h), Q and zeta.  They are polynomial identities,
    # so the rational examples below are checks, not a dense-grid argument.
    rows = []
    for v in map(F, [0, F(1, 7), F(1, 2), F(6, 7), 1]):
        radial = (F(0), 1 - v, F(0))
        angular = (F(1), 1 - v, F(1))
        plus = tuple(a + b for a, b in zip(radial, angular))
        minus = tuple(a - b for a, b in zip(radial, angular))
        assert plus == (1, 2 * (1-v), 1)
        assert minus == (-1, 0, -1)
        rows.append({"v": fs(v), "plus_exponents_h_Q_zeta": list(map(fs, plus)),
                     "minus_exponents_h_Q_zeta": list(map(fs, minus))})
    return rows


def check_majorants() -> list[dict[str, object]]:
    rows = []
    # Three safe illustrative sets; none is a measured physical constant.
    for loss, eps, C, theta in [(1, F(1, 2), F(3), F(1, 4)),
                               (2, F(1, 3), F(5), F(1, 8)),
                               (34, F(1, 2), F(2), F(1, 2))]:
        A = C * (4 / eps) ** (2 * loss)
        B = F(2) ** (2 * loss)
        terms = []
        for n in range(6):
            delta = eps / (F(2) ** (n + 2))
            en = theta ** (2 ** n) / (A * B ** (n + 1))
            enext = theta ** (2 ** (n+1)) / (A * B ** (n + 2))
            assert C * delta ** (-2*loss) * en**2 == enext
            term = delta ** (-loss) * en
            bound = (4 / eps)**loss * theta/(A*B) * F(2)**(-loss*n)
            assert term <= bound
            terms.append({"n": n, "delta": fs(delta), "exact_recurrence_equal": True,
                          "log2_denominator_upper_bits": en.denominator.bit_length(),
                          "high_increment_majorant_valid": True})
        # A rigorous geometric upper bound for the *infinite* high-norm sum.
        infinite = (4/eps)**loss * theta/(A*B*(1-F(2)**(-loss)))
        partial = sum((eps/F(2)**(n+2))**(-loss) *
                      theta**(2**n)/(A*B**(n+1)) for n in range(6))
        assert partial < infinite
        for N in (1, 3, 8):
            width_partial = sum(eps / F(2)**(n+2) for n in range(N))
            assert width_partial == eps/2 * (1-F(2)**(-N))
        rows.append({"loss": loss, "epsilon": fs(eps), "C": fs(C),
                     "theta": fs(theta), "A": fs(A), "B": fs(B),
                     "steps": terms, "infinite_high_sum_upper": fs(infinite),
                     "constants_are_actual_PDE_bounds": False})
    return rows


def check_radial_recurrence() -> list[dict[str, object]]:
    rows = []
    # v_l'' - (2l/r)v_l' + v_l=0 is equivalent to
    # (n+2)(n+1-2l)a[n+2]+a[n]=0.  The resonant coefficient
    # n=2l-1 is the free odd outgoing term and is not divided out.
    for ell in (1, 2, 3, 8, 16):
        even = [F(1)]
        for m in range(ell+5):
            denom = 2*(m+1)*(2*m+1-2*ell)
            assert denom != 0
            even.append(-even[-1]/denom)
            assert denom * even[-1] + even[-2] == 0
        odd_den = 1
        for v in range(1, 2*ell, 2):
            odd_den *= v
        for v in range(1, 2*ell+2, 2):
            odd_den *= v
        # Coefficient multiplying i at order 2l+1.
        outgoing_odd_lead = F(1, odd_den)
        assert (2*ell+1)*((2*ell-1)+1-2*ell) == 0
        rows.append({"ell": ell, "even_coefficients_through_m": [fs(x) for x in even],
                     "outgoing_odd_lead_over_i": fs(outgoing_odd_lead),
                     "resonant_odd_equation_not_divided": True})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--check-local-inputs", action="store_true")
    args = ap.parse_args()
    here = Path(__file__).resolve().parent
    args.out.mkdir(parents=True, exist_ok=True)
    out = args.out / "analytic_scale_checks.json"
    if out.exists():
        raise SystemExit(f"Refusing to overwrite existing raw output: {out}")
    input_data = json.loads((here / "INPUT.json").read_text(encoding="utf-8"))
    hashes = []
    if args.check_local_inputs:
        root = here.parent.parent
        for item in input_data["local_frozen_files"]:
            path = root / item["path"]
            raw = path.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            if len(raw) != item["bytes"] or digest != item["sha256"]:
                raise AssertionError(f"Frozen byte mismatch: {item['path']}")
            hashes.append({**item, "executed": False, "matched": True})
    data = {
        "research_id": "WEB-B01-R015/v001",
        "scope": "New exact algebra only; complete PDE/holomorphy proof is in RESULT.md",
        "complex_domain_identities": check_domains(),
        "bad_separate_phase_weight": {
            "theta_j": "pi/j", "unit_vector": "e_j",
            "all_j_norm_difference": 2,
            "operator_norm_continuity_claim": "FALSE",
            "countertest_is_a_physical_path": False},
        "dyadic_scale_majorants": check_majorants(),
        "normalized_radial_recurrence": check_radial_recurrence(),
        "fixed_source_polar_orientation": {
            "source_coordinates": "(u,rho*cos(chi),-rho*sin(chi))",
            "finite_target_contact_at_base": "K=I2",
            "blown_up_Jacobian_determinant": "det[C' v,C Jv]=delta'(u0)",
            "old_delta_recomputed": False},
        "input_hash_checks": hashes,
        "old_solvers_executed": False,
        "PDE_discretization": "NOT_RUN",
        "actual_complex_parameter_radius_numeric": None,
        "new_physical_zero_point": "NOT_CONSTRUCTED",
        "global_matching_certificate": "NOT_PROVED",
        "independent_audit": "NOT_RUN", "local_RH_action": "NONE"
    }
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True)+"\n", encoding="utf-8")
    print("R015 exact checks: completed")
    print("Normalized complex-domain identities: 5 rational instances; general identity proved in RESULT")
    print("Scale recurrence: 3 parameter sets, 6 steps each; infinite tail formula retained")
    print("Normalized radial recurrence: 5 orders; resonance not divided out")
    print(f"Frozen input hashes checked without executing: {len(hashes)}")
    print("PDE solve, physical numerical parameter certification, independent audit, local RH: NOT_RUN")


if __name__ == "__main__":
    main()
