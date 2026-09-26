"""Exact auxiliary all-eigenspace affine test. Not a physical obstacle pair."""
from fractions import Fraction as Q
import json

indices = [(a,b,c) for a in range(1,3) for b in range(1,3)
           for c in range(1,3) if a*a+b*b+c*c == 6]
assert indices == [(1,1,2),(1,2,1),(2,1,1)]
strain = (Q(1),Q(1),Q(-5))
selected = [(2,1,1),(1,2,1)]
source_coefficients = [-sum(strain[i]*n[i]*n[i] for i in range(3))
                       for n in selected]
assert source_coefficients == [0,0]
samples = []
for a in [Q(99,100),Q(1),Q(101,100),Q(11,10)]:
    c2 = 1/(6-5/(a*a))
    assert c2 > 0
    eigenvalue = 5/(a*a)+1/c2
    assert eigenvalue == 6
    samples.append({'a':str(a),'c_squared':str(c2),'eigenvalue':str(eigenvalue)})
derivative_c_at_one = -Q(10,2)
assert derivative_c_at_one == strain[2]
report = {
    'scope':'AUXILIARY_INTERIOR_ONLY_NOT_ORIGINAL_PHYSICAL_PAIR',
    'full_cube_eigenvalue_6_indices':indices,
    'strain':list(map(str,strain)),
    'selected_fields_source_coefficients':list(map(str,source_coefficients)),
    'all_eigenspace_orthogonality_reason':'The differential source is identically zero for both selected fields.',
    'exact_branch_samples':samples,
    'c_prime_at_one':str(derivative_c_at_one),
    'failed_original_assumptions':['smooth physical obstacle/exterior pair absent','original unit-plane plus outgoing realization absent'],
    'floating_point_used':False,
}
print(json.dumps(report,indent=2))
