"""Reproducible diagnostics; the winding certificate is the exact proof.

Uses only Python's standard library. No physical obstacle realization is asserted.
"""
from __future__ import annotations

import cmath
import json
import math
from fractions import Fraction
from pathlib import Path


def main() -> None:
    # Dimensionless R=kr, Z=kz preserves every prescribed positive k.
    jacobian = [[Fraction(1), Fraction(0)], [Fraction(-1), Fraction(1)]]
    determinant = jacobian[0][0] * jacobian[1][1] - jacobian[0][1] * jacobian[1][0]
    eta = Fraction(1, 4)
    lower_r = 1 - eta
    upper_abs_z = eta
    lower_square_root_argument = lower_r**2 - upper_abs_z**2

    samples = 4096
    values = []
    for j in range(samples):
        theta = 2 * math.pi * j / samples
        radial = 1 + float(eta) * math.cos(theta)
        axial = float(eta) * math.sin(theta)
        values.append(cmath.exp(1j * axial) - cmath.exp(1j * (radial - 1)) / radial)
    phase_increments = [
        cmath.phase(values[(j + 1) % samples] / values[j])
        for j in range(samples)
    ]
    diagnostic_turns = math.fsum(phase_increments) / (2 * math.pi)
    result = {
        "status": "DIAGNOSTIC_NOT_INTERVAL_CERTIFICATE",
        "exact_proof": "AUXILIARY_VORTEX.md",
        "normalization": "same arbitrary k>0,d; coefficient-one exp(ik x dot d)",
        "dimensionless_jacobian": [[str(x) for x in row] for row in jacobian],
        "exact_jacobian_determinant": str(determinant),
        "eta": str(eta),
        "exact_lower_bound_R_squared_minus_Z_squared": str(lower_square_root_argument),
        "samples": samples,
        "sampled_minimum_absolute_value": min(map(abs, values)),
        "sampled_maximum_absolute_phase_increment": max(map(abs, phase_increments)),
        "sampled_winding_turns": diagnostic_turns,
        "physical_obstacle_counterexample": False,
        "native_verifier_run": False,
    }
    assert determinant == 1
    assert lower_square_root_argument == Fraction(1, 2)
    assert abs(diagnostic_turns - 1) < 1e-12
    output = Path(__file__).with_name("diagnostic_output.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
