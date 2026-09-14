#!/usr/bin/env python3
"""R024 exact geometric certificates; no PDE solver and no independent review.
Run: python verify_phase_admissible.py --out NEW_DIRECTORY
The proof in RESULT.md, not finite instances, supplies full contour/Fredholm arguments.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path


def rat(x: Q | int) -> str:
    return str(Q(x))


def dependency_checks(base: Path) -> list[dict]:
    records = []
    for rec in json.loads((base / 'INPUT.json').read_text())['byte_dependencies']:
        data = (base / rec['path']).read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        assert len(data) == rec['bytes'] and sha == rec['sha256'] and blob == rec['git_blob']
        records.append({'path': rec['path'], 'bytes': len(data), 'sha256': sha,
                        'git_blob': blob, 'verified': True, 'old_code_executed': False})
    return records


def geometric_certificate() -> dict:
    # All lengths below use the permitted k^{-1} unit; K has the inverse unit.
    R, low, c, K = Q(3), Q(11, 10), Q(7, 4), Q(3, 5)
    C = (R + 1 / R) / 2
    sh_low = (low - 1 / low) / 2
    assert c * K == Q(21, 20) > 1 and c < 2
    walls = []
    for name, r0, eps in [('inner', Q(2), Q(1, 8)), ('outer', Q(3), Q(1, 10))]:
        # Triangle inequalities and Re(mu^2)>=-sinh(h)^2 establish these over whole circles.
        modulus_lower = 1 - eps * C * C
        Z_upper = eps * (R * R + 1 / (R * R)) / (2 * modulus_lower)
        lambda_lower = 1 - Z_upper
        metric_lower = r0 * r0 * modulus_lower**2 * (1 - Z_upper**2)
        phase_upper_at_unit = 1 / r0
        phase_lower_at_outer = R / (r0 * (1 + eps * C * C))
        phase_upper_at_low = low / (r0 * (1 - eps * sh_low * sh_low))
        assert modulus_lower > 0 and lambda_lower > 0 and metric_lower > 0
        assert phase_upper_at_unit < K < phase_lower_at_outer
        assert phase_upper_at_low < K
        walls.append({
            'wall': name, 'r0_in_k_inverse_units': rat(r0), 'quadratic_coefficient': rat(eps),
            'modulus_lower_for_profile_factor_on_full_ellipse': rat(modulus_lower),
            'Z_modulus_upper_on_full_annulus': rat(Z_upper),
            'Re_Lambda_lower_on_full_annulus': rat(lambda_lower),
            'complex_metric_modulus_lower_in_k_inverse_squared_units': rat(metric_lower),
            'phase_upper_unit_circle_in_k_units': rat(phase_upper_at_unit),
            'phase_lower_outer_circle_in_k_units': rat(phase_lower_at_outer),
            'phase_upper_lower_circle_in_k_units': rat(phase_upper_at_low),
            'all_geometric_gate_inequalities_pass': True,
            'scope': 'Entire circle/annulus via RESULT (28), not finite-angle sampling.'})
    assert walls[0]['Z_modulus_upper_on_full_annulus'] == '41/47'
    assert walls[1]['Z_modulus_upper_on_full_annulus'] == '41/65'
    assert walls[0]['complex_metric_modulus_lower_in_k_inverse_squared_units'] == '11/27'
    assert walls[1]['complex_metric_modulus_lower_in_k_inverse_squared_units'] == '212/75'
    assert walls[0]['phase_upper_lower_circle_in_k_units'] == '212960/386759'
    return {'w_outer_radius': rat(R), 'w_lower_radius': rat(low),
            'auxiliary_radius_in_k_inverse_units': rat(c), 'phase_K_in_k_units': rat(K),
            'exp_tau': rat(c * K), 'wall_gap_polynomial': ['1', '0', '1/20'],
            'minimum_physical_radial_gap_in_k_inverse_units': '1',
            'walls': walls, 'new_exact_original_source_zero_pair': False,
            'PDE_inverse_norm_computed': False}


def algebra_checks() -> dict:
    phase, metric, area = [], [], []
    # Identities arising from Cauchy--Riemann on the constant phase-modulus contour.
    for re in [Q(1, 4), Q(1), Q(7, 3)]:
        for im in [Q(-5, 4), Q(0), Q(9, 5)]:
            ds_dtheta = im / re
            alpha_prime = re + im * ds_dtheta
            assert alpha_prime == (re * re + im * im) / re > 0
            phase.append({'Lambda_real': rat(re), 'Lambda_imag': rat(im),
                          'ds_dtheta': rat(ds_dtheta), 'alpha_prime': rat(alpha_prime)})
    for w in [Q(6, 5), Q(3, 2), Q(2), Q(3)]:
        mu, tangent = (w + 1 / w) / 2, (w - 1 / w) / 2
        assert mu * mu - 1 == tangent * tangent
        for eps in [Q(1, 10), Q(1, 8)]:
            r, dr = 1 + eps * mu**2, 2 * eps * mu
            Z = tangent * dr / r
            g = r * r + (1 - mu * mu) * dr * dr
            assert g == r * r * (1 - Z * Z)
            metric.append({'w': rat(w), 'epsilon': rat(eps),
                           'normal_metric_identity_difference': '0'})
    # These instances only check the Fourier sign used in the general energy proof.
    for coefficients in [[Q(1)], [Q(1), Q(-2)], [Q(1, 3), Q(2, 5), Q(-4, 7)]]:
        energy_over_pi = -sum(Q(n+1) * a * a for n, a in enumerate(coefficients))
        assert energy_over_pi < 0
        area.append({'strict_negative_modes': [rat(a) for a in coefficients],
                     'boundary_energy_over_pi': rat(energy_over_pi),
                     'cannot_equal_nonnegative_holomorphic_area': True})
    return {'phase_derivative_identity_instances': phase,
            'metric_factorization_instances': metric,
            'negative_Fourier_energy_sign_instances': area,
            'general_identity_proofs_in_RESULT': True}


def run(base: Path) -> dict:
    return {'research_id': 'WEB-B01-R024/v001',
            'scope': 'Exact full-domain sufficient geometric bounds and formula consistency. Not a PDE discretization or an independent proof audit.',
            'frozen_dependencies': dependency_checks(base),
            'explicit_geometric_certificate': geometric_certificate(),
            'algebra': algebra_checks(),
            'actual_target_branch_membership_verified': False,
            'actual_Delta_nonzero_verified': False,
            'nonlinear_zero_continuation_certified': False,
            'PDE_discretization': 'NOT_RUN', 'old_solver_execution': 'NOT_RUN',
            'independent_audit': 'NOT_RUN', 'local_rh_action': 'NONE'}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    target = args.out / 'phase_admissible_checks.json'
    if target.exists():
        raise FileExistsError(target)
    result = run(Path(__file__).resolve().parent)
    data = (json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()
    args.out.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    print('R024 full-angle rational geometric gates: PASS (2 walls)')
    print('Phase/metric/energy exact instances: 9 / 8 / 3')
    print('Frozen source hashes: PASS (2 originals; old code NOT_RUN)')
    print('PDE inverse norm / actual symbol / new zero: NOT_COMPUTED / NOT_VERIFIED / NONE')
    print('Independent audit / local RH: NOT_RUN / NONE')
    print('raw_sha256 = ' + hashlib.sha256(data).hexdigest())


if __name__ == '__main__':
    main()
