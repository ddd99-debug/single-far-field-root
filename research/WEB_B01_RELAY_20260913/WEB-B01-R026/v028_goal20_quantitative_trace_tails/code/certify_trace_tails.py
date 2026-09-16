#!/usr/bin/env python3
"""Quantitative tails of the ACTUAL two primitive outgoing trace operators.

These are NOT the real two-wall derivative or its high Schur block.  We use
normalized outgoing multipoles at a, cancel the phase exponent before estimating,
and retain the entire even and odd (radiating) Hankel power series.  All accepting
comparisons use 512-bit outward dyadic integer intervals.  No old solver is run.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = 'v028_goal20_quantitative_trace_tails'


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    locked = json.loads((ROOT / 'INPUT_FILES.json').read_text())
    for name, record in locked.items():
        data = (ROOT / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != record['sha256']:
            raise ValueError('Input SHA-256 mismatch: ' + name)
    spec = importlib.util.spec_from_file_location(
        'locked_interval_helper', ROOT / 'inputs/interval_helpers_original.py')
    ar = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(ar)  # imports arithmetic only; no old main/run call
    I, exp = ar.I, ar.expi

    def iv(record):
        if record['binary_scale'] != 512:
            raise ValueError('Unrecognized interval denominator')
        return I(int(record['lo_integer']), int(record['hi_integer']), raw=True)

    def up(x):
        return I(x).upper()

    gates = {}

    def lt(name, x, y):
        x, y = I(x), I(y)
        passed = x.hi < y.lo
        gates[name] = {'lhs': x.dump(), 'rhs': y.dump(), 'passed': passed}
        if not passed:
            raise ArithmeticError(name)

    p = json.loads((ROOT / 'inputs/same_phase_certificate_original.json').read_text())
    endpoint = json.loads((ROOT / 'inputs/true_endpoint_original.json').read_text())
    a, b = iv(p['source']['a']), iv(p['source']['b'])
    A = I('1.0003')
    d_inner = up(iv(p['normal_correction']['d0']))
    d_outer = up(iv(endpoint['endpoint_actual_root_norm']))
    pi = ar.pi_interval()
    sqrtpi, sqrt2 = pi.sqrt(), I(2).sqrt()
    lt('a_positive', 0, a)
    lt('b_larger_than_a', a, b)
    lt('A_larger_than_one', 1, A)
    idcheck = iv(p['phase']['K']) - A / a
    if not idcheck.lo <= 0 <= idcheck.hi:
        raise ValueError('Phase level is not the locked current level')

    # This inequality controls the ENTIRE odd/radiating part for all n>=64.
    base_n = 64
    odd_df = math.prod(range(1, 2 * base_n, 2)) * math.prod(range(1, 2 * base_n + 2, 2))
    trials = [64, 128, 256, 1024, 4096, 16384, 32768, 65536, 131072, 262144]
    selected = 65536
    central = [I(1)]
    for j in range(selected):
        # Positive scalar recurrence, not an oscillating polynomial recurrence.
        central.append(central[-1] * (2*j+1) / (2*j+2))
    print("Built complete positive central-binomial bounds", selected+1, flush=True)
    walls = {}
    for name, ref, dr, M in [
        ('inner', a, d_inner, I('.706')),
        ('outer', b, d_outer, I(7)),
    ]:
        eps = up(dr / ref)
        Aref = A * ref / a
        Rmin, Rmax = ref - dr, ref + dr
        wmin = Aref * (1 - eps)
        t = up(1 / (wmin * wmin))
        gap = 1 - t
        lt(name + '_positive_Rmin', 0, Rmin)
        lt(name + '_actual_contour_outside_unit', 1, wmin)
        lt(name + '_radial_majorant_is_valid', Rmax, M)
        lt(name + '_M_covers_normalizing_a', a, M)
        lt(name + '_strict_Laurent_ratio', t, 1)
        lt(name + '_full_even_power_ratio_at_64', M * M / (2 * base_n), 1)

        # Principal trace symbol a_R = (a/R)/(sqrt(pi)*sqrt(1-w^-2)).
        # a_ref is coanalytic and has a coanalytic inverse.  The relative factor
        # is (ref/R)*sqrt((1-Aref^-2*zeta^-2)/(1-w^-2)).
        zarg = up((2 * eps + eps * eps) /
                  ((1 - eps) ** 2 * (Aref * Aref - 1)))
        lt(name + '_relative_sqrt_disk', zarg, 1)
        nu = up(1 / ((1 - eps) * (1 - zarg).sqrt()) - 1)
        lt(name + '_actual_principal_relative_gate', nu, 1)
        inv_coanalytic = up((ref / a) * sqrtpi * (1 + 1 / (Aref * Aref)).sqrt())
        inv_principal = up(inv_coanalytic / (1 - nu))

        odd64 = up((M ** (2 * base_n + 1) / odd_df) *
                   exp(M * M / (2 * (2 * base_n + 3))))
        odd_weighted_ratio = up(((I(base_n) + I('1.5')) /
                                 (I(base_n) + I('.5'))).sqrt() *
                                M * M / ((2 * base_n + 1) * (2 * base_n + 3)))
        lt(name + '_odd_weighted_ratio_below_half', odd_weighted_ratio, I('1/2'))
        odd_seed = up(2 * (I(base_n) + I('.5')).sqrt() * odd64 /
                      (1 - I('1/4')).sqrt())
        records = {}
        for N in trials:
            # All j<=floor(N/2), all n>=N: the scalar diagonal coefficient
            # error is bounded uniformly, THEN its multiplication operators
            # are summed.  This is not an inference from individual columns.
            leg_near = up(exp(I(1) / (4 * (N + 1))) /
                          (sqrtpi * (N + 1)) *
                          (t / (2 * gap * gap.sqrt()) + 1 / (4 * gap.sqrt())))
            # All remaining positive AND negative Laurent frequencies.
            leg_far = up((1 / sqrt2 + 1 / sqrtpi) *
                         (t ** (N // 2 + 1)) / gap)
            radial_even = up(M * M /
                             (sqrt2 * gap * (2 * N - 1) *
                              (1 - M * M / (2 * N))))
            # A dyadic underflow yields [0,2^-512], never an assumed zero tail.
            radial_odd = up(odd_seed * (I('1/2') ** (N - base_n)))
            tail = up((a / Rmin) * (leg_near + leg_far + radial_even + radial_odd))
            theta = up(inv_principal * tail)
            success = theta.hi < ar.SCALE
            rec = {
                'N': N,
                'legendre_low_j_complete_sum': leg_near.dump(),
                'legendre_remaining_j_complete_tail': leg_far.dump(),
                'complete_even_radial_series': radial_even.dump(),
                'complete_odd_radiating_series': radial_odd.dump(),
                'primitive_trace_compact_tail_norm_upper': tail.dump(),
                'preconditioned_error_upper': theta.dump(),
                'sufficient_primitive_trace_high_gate_passed': success,
                'failed_sufficient_gate_does_not_mean_singular': True,
                'full_high_inverse_bound': up(inv_principal / (1 - theta)).dump() if success else None,
            }
            if success:
                inv = up(inv_principal / (1 - theta))
                rec['neumann_inverse_truncation_bounds'] = {
                    str(J): up(inv * theta ** (J + 1)).dump() for J in [0, 8, 32, 64, 128]
                }
            records[str(N)] = rec
        # Sharper, still COMPLETE, diagonal-operator bound. For j<=N the
        # maximum over n>=N of sqrt(n+1/2)*a_(n-j)-1/sqrt(pi)
        # is attained at n=N. For j>N use the uniform coefficient bound.
        # No finite field or Fourier matrix is being inverted here.
        NN = selected
        rootN = (I(NN) + I('.5')).sqrt()
        invsqrtpi = 1/sqrtpi
        total_near = I(0)
        block = I(0)
        power = I(1)
        blocks = []
        for j in range(NN+1):
            bracket = rootN * central[NN-j] - invsqrtpi
            if bracket.lo < 0:
                raise ArithmeticError('Loss of a proved positive Legendre coefficient')
            term = central[j] * bracket * power
            total_near = total_near + term
            block = block + term
            if (j+1) % 1024 == 0 or j == NN:
                blocks.append({'last_j': j, 'partial_block_sum': block.dump()})
                block = I(0)
            power = power * t
        far = up(power / (sqrt2 * gap))  # exponent NN+1
        radial = iv(records[str(NN)]['complete_even_radial_series'])
        odd = iv(records[str(NN)]['complete_odd_radiating_series'])
        sharp_tail = up((a/Rmin) * (total_near + far + radial + odd))
        sharp_theta = up(inv_principal * sharp_tail)
        lt(name + '_selected_sharp_high_gate', sharp_theta, 1)
        sharp_inv = up(inv_principal/(1-sharp_theta))
        chosen = {
            'N': NN, 'legendre_positive_sum': total_near.dump(),
            'legendre_complete_remaining_tail': far.dump(),
            'legendre_sum_blocks': blocks,
            'complete_even_radial_series': radial.dump(),
            'complete_odd_radiating_series': odd.dump(),
            'primitive_trace_compact_tail_norm_upper': sharp_tail.dump(),
            'preconditioned_error_upper': sharp_theta.dump(),
            'sufficient_primitive_trace_high_gate_passed': True,
            'full_high_inverse_bound': sharp_inv.dump(),
            'neumann_inverse_truncation_bounds': {
                str(J): up(sharp_inv * sharp_theta**(J+1)).dump() for J in [0,8,32,64,128]
            }
        }
        if not chosen['sufficient_primitive_trace_high_gate_passed']:
            raise ArithmeticError('Selected primitive cutoff failed: ' + name)
        bound = iv(chosen['full_high_inverse_bound'])
        lt(name + '_selected_inverse_report_bound', bound, 5 if name == 'inner' else 18)
        lt(name + '_selected_trace_tail_report_bound',
           iv(chosen['primitive_trace_compact_tail_norm_upper']),
           I('.175210') if name == 'inner' else I('2.710e-5'))
        walls[name] = {
            'reference_radius': ref.dump(), 'radial_deviation': dr.dump(),
            'actual_radius_lower': Rmin.dump(), 'actual_radius_upper': Rmax.dump(),
            'radial_power_majorant_M': M.dump(), 'reference_phase_radius': Aref.dump(),
            'actual_phase_radius_lower': wmin.dump(), 'Laurent_decay_ratio': t.dump(),
            'relative_square_root_argument_deviation': zarg.dump(),
            'actual_principal_relative_error': nu.dump(),
            'coanalytic_principal_inverse_bound': inv_coanalytic.dump(),
            'complete_principal_toeplitz_inverse_bound': inv_principal.dump(),
            'odd_series_base_majorant': odd64.dump(),
            'odd_series_weighted_successive_ratio_bound': odd_weighted_ratio.dump(),
            'trial_cutoffs_coarse_bound': records,
            'selected_sharp_certificate': chosen,
        }
    result = {
        'campaign_id': 'WEB-B01-GOAL20-20260915', 'campaign_round': 15, 'version': VERSION,
        'arithmetic': '512-bit outward dyadic integer intervals',
        'physical_object': 'Unchanged round09 operator-defined endpoint; original source and amplitude unchanged',
        'input_sha256': {n: r['sha256'] for n, r in locked.items()},
        'space': 'Normalized multipole l2 to nonnegative Fourier L2 at the same actual K phase circle',
        'operators_certified': 'Primitive outgoing Dirichlet traces A_minus,A_plus, NOT L or D_K',
        'selected_common_primitive_trace_cutoff': selected,
        'all_larger_cutoffs_follow_from_monotone_proved_bounds': True,
        'phase_identity_interval': idcheck.dump(),
        'walls': walls,
        'strict_gates': gates,
        'full_real_two_wall_compact_remainder_bound': None,
        'full_real_two_wall_high_cutoff_certified': False,
        'full_current_Schur_certified': False,
        'new_physical_F_zero': False, 'all_c_fin_zero': False,
        'independent_audit': 'NOT_RUN', 'local_RH_action': 'NONE',
        'original_plane_wave_terminal': 'UNRESOLVED',
    }
    (args.out / 'trace_tail_certificate.json').write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    for name, rec in walls.items():
        z = rec['selected_sharp_certificate']
        print(name, 'trace_tail', z['primitive_trace_compact_tail_norm_upper']['decimal_preview'],
              'high_inverse', z['full_high_inverse_bound']['decimal_preview'])
    print('STRICT_GATES', len(gates), 'PASSED')
    print('PRIMITIVE_TRACE_CUTOFF', selected)
    print('REAL_TWO_WALL_D_HH_CUTOFF = NOT_CERTIFIED')
    print('NEW_F_ZERO = NOT_CONSTRUCTED')


if __name__ == '__main__':
    main()
