"""Local arithmetic check of an auxiliary analytic obstruction, not scattering data."""
from pathlib import Path
import cmath
import datetime
import hashlib
import json
import math
import sys

ROOT = Path(__file__).resolve().parent
rows = []
for k0 in (0.7, 1.0, 2.3):
    radius = math.pi / k0
    mass0 = 2 * math.pi * radius / k0**2
    for epsilon in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
        z = complex(k0, epsilon)
        # Exact boundary formulas using k0 * radius = pi avoid sin(pi) roundoff.
        sin_zr = -1j * math.sinh(epsilon * radius)
        cos_zr = -math.cosh(epsilon * radius)
        trace = sin_zr / (z * radius)
        normal = (z * radius * cos_zr - sin_zr) / (z * radius**2)
        mass = math.pi * math.sinh(2 * epsilon * radius) / (epsilon * abs(z)**2)
        flux = 4 * math.pi * radius**2 * trace.conjugate() * normal
        imaginary_volume = -(z*z).imag * mass
        relative_error = abs(flux.imag-imaginary_volume) / max(abs(imaginary_volume), 1e-300)
        assert relative_error < 3e-14
        rows.append({
            'k0': k0, 'epsilon': epsilon, 'radius': radius,
            'mass': mass, 'mass_at_zero': mass0,
            'trace': [trace.real, trace.imag],
            'normal': [normal.real, normal.imag],
            'boundary_flux_imaginary': flux.imag,
            'minus_Im_z_squared_times_mass': imaginary_volume,
            'identity_relative_error': relative_error,
            'trace_over_epsilon_imaginary': trace.imag/epsilon,
            'trace_over_epsilon_expected_limit': -1/k0,
            'boundary_flux_over_epsilon': flux.imag/epsilon,
            'boundary_flux_over_epsilon_expected_limit': -4*math.pi*radius/k0,
            'resolvent_eigenvector_amplification': 1/abs(k0*k0-z*z),
        })
result = {
    'status': 'LOCAL_ARITHMETIC_CHECK_ONLY',
    'not_a_native_verdict': True,
    'not_an_obstacle_pair': True,
    'source': 'Analytic calculations in RESULT.md; no imported measurement data.',
    'finished_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'python': sys.version,
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'rows': rows,
}
(ROOT/'BALL_LIMIT_CHECK.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'status': result['status'], 'cases': len(rows),
    'max_identity_relative_error': max(r['identity_relative_error'] for r in rows),
    'file': str(ROOT/'BALL_LIMIT_CHECK.json')}))
