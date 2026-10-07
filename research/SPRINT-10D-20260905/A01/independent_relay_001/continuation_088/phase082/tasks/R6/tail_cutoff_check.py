"""Exact-integer check of the cutoff selection used in the nodal return proof.

This checks the discrete threshold/overshoot, not scattering numerics.
"""
import json

rows = []
for m in [4, 8, 16, 32, 64, 128, 256, 512, 1024]:
    target = 10 ** m  # eta = 10**(-m), target = eta**(-1)
    n, dn, previous = 1, 1, 1
    while dn * dn < target:
        previous = dn
        n += 1
        dn *= 2*n - 1
    threshold = previous*previous < target <= dn*dn
    overshoot = dn*dn < (2*n-1)**2 * target
    assert threshold and overshoot
    rows.append(dict(eta_power_of_ten=-m, N=n, D_N_digits=len(str(dn)),
                     minimal_threshold_exact=threshold,
                     squared_overshoot_exact=overshoot))
print(json.dumps({'kind':'exact_integer_cutoff_test','rows':rows}, indent=2))
