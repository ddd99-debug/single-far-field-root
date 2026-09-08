# Physical sound-soft-sphere vortex search: bounded diagnostic outcome

This follow-up tests exterior zeros of the physical total field for a sphere. It does not reuse the earlier boundary-normal-derivative scan, and it does not claim an interval certificate.

For dimensionless radius a=kR, dimensionless observation radius s=k|x|>a and mu=x dot d/|x|, the evaluated field is

   U_a(s,mu)=exp(i s mu)
      - sum_n (2n+1)i^n j_n(a) h_n^(1)(s)/h_n^(1)(a) P_n(mu).

The full convergent series is the physical Dirichlet-sphere solution. Here it was truncated for floating-point diagnosis at ceil(a+10 sqrt(a)+30). The j_n were obtained by normalized downward recurrence, the h_n by upward recurrence, and angular factors by Legendre recurrence. No rigorous truncation enclosure was computed in this follow-up. Therefore even a numerical zero would have required an additional exact-tail and interval/topological check.

## Actual searches

- Initial grid: a in {0.5,1,2,3,5,8,12,20,30,50}; 9,801 points each, 98,010 total. The radius always satisfies s>=a+0.1. The angular range was -0.99<=mu<=0.99.
- Targeted forward-shadow grid: a in {20,30,50,100}; 108,781 points each, 435,124 total. The radius satisfies s>=a+0.03, so the exact Dirichlet boundary s=a is excluded. Polar angle ranged from 0.001 to 0.7 radians.
- Both grids inspected the phase increments around each rectangle. Those sampled increments are diagnostic only: rapid winding along an edge can defeat corner-only inference.

The only initial corner candidate occurred at a=30, s in [89.25125,90], mu in [0.9735,0.99]. Its four-corner sampled winding was -1. Newton did not converge: the first residual was approximately 0.18453 and the proposed step failed the preset step-size bound. A 400-point boundary refinement gave sampled winding about -7.6e-18 and sampled minimum amplitude 0.14059. This identifies a concrete coarse-sampling failure, not a certified nonzero-cell theorem. The forward-shadow grids found no candidate cells.

## Evidence boundary and stop

No trustworthy root candidate survived, so there was no meaningful small rectangle to submit to an Arb/analytic-tail winding certificate. The computation was stopped at that point. Neither the scanned values nor the absence of surviving candidates proves that a sound-soft sphere has no exterior vortex rings. No result has been transferred from an auxiliary monopole to the physical sphere.

The stronger physical exclusion of phase circulation remains unproved and unrefuted by this follow-up. The general outgoing monopole attack in AUXILIARY_VORTEX.md remains exact but lacks full Dirichlet obstacle realization.

Reproduce with the existing Python interpreter and -B:

   sphere_vortex_scan.py
   sphere_vortex_refine.py

The scripts use only the standard library. Their corresponding JSON files preserve all scan ranges, candidate cells, Newton values and the refined-boundary diagnostic. No installation, external solver, native verifier, or formal proof run is represented by this computation.
