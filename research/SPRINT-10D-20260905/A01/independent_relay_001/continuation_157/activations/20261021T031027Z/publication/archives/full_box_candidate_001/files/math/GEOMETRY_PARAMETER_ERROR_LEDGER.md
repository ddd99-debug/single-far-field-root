# C157 continuous error ledger — completed author candidate

All statuses below describe author proof and computation, not independent
acceptance. The target remains the exact quartic, original unit plane,
d=e1 and the original rho-k box. A direct star-combined Galerkin residual
has NOT been computed. The authorized exact-PDE finite-source variant
pays the entire physical error through a continuous boundary H1 residual.
The table below retains the original anchor estimates. The subsequent
full-frequency section states the executed full-box assembly separately.

| Obligation | Explicit treatment | Evidence/status |
|---|---|---|
| Exact geometry | Six quartic charts; exact algebraic s; physical normal, Jacobian and inverse metric | SURFACE_CERTIFICATE_PROOF §§1-2 |
| Physical measure | r_* area <= 3 volume <=4 pi Rmax^3, sqrt(area)<17/5 | Analytic divergence bound; no quadrature |
| Tangential metric | sigma_min(J)>=Rmax/3, 3/Rmax<17/5 | Analytic, all six closed faces |
| Interior sources | Exact float.hex rationals; z_j in (750001/1000000)K | Fraction check in frozen input and surface checker |
| Boundary/source separation | Convex Minkowski inclusion gives distance>.196 | Continuous geometric bound |
| Coefficients | Exact dyadics; sum|c|<1640, sum(|Re c|+|Im c|)<2320 | Exact integer sqrt/Fraction bounds |
| Complex chart | ONE complex coordinate at a time, tau=1/20; Rouche root bound .07 | Exact rational strict inequalities; no unproved polydisc |
| Complex distance | Re Q >=D^2/2-epsilon^2>.09^2 by completing square | Full derivation; epsilon=.105 |
| Analytic suprema | M0=7000; M1=2100000 on each slice | Exact kernel and derivative estimates |
| Infinite/inter-node remainder | 16-node Chebyshev on halfwidth1/64; tensor telescope | Exact E0,E1; Lebesgue<3, no sample-max inference |
| Trigonometry | Range-reduced Taylor; Machin pi; explicit remainder | No numpy exp/sin/cos contract in certificate |
| Arithmetic | Actual weighted-first real graph; all2500 coefficients; gamma_N sum bound | audit_ieee_002.py; IEEE basic operations/sqrt with gradual underflow, absolute2^-1074 per operation |
| Stored maxima | Exact float.hex values plus rational forward-error allowance | All384 anchor stripes completed in SURFACE_ENCLOSURE_004.json |
| Whole H1 boundary norm | G<=(17/5)C0, T<=(17/5)^2 sqrt(Cu^2+Cv^2) | Original looser bound retained |
| Sharper whole H1 norm | G<=6.1m0+3.4E0; T<=3.4[6.1 sqrt(mu^2+mv^2)+3.4 sqrt(2)E1] | Exact weighted-node quadrature and physical Jacobian, WEIGHTED_SURFACE_AND_KERNEL_PROOF_003; anchor combiner003 actually executed |
| Exterior PDE stability | Full Morawetz-Ludwig identity, inner normal -nu, outer radiation limit | PHYSICAL_PREPARATION §6; r_*X^2<=2BX+Rmax T^2 |
| Observation physical error | Both Green terms Dg-Sq; throughout B0, error<60G+5T | Fully explicit source-space continuous point observation |
| Sharper observation error | Full Green kernel L2 norms: I2<19,I4<210; error<17.5G+1.25T | Same observation and full original box; exact Fraction checks in WEIGHTED_KERNEL_CHECK_003; earlier bound preserved |
| Centre finite point | Re u_h>9/10, exact Fraction interval | FINITE_POINT_CERTIFICATE_002.json; finite field only |
| Kappa variation | G<=G0+470 Delta_kappa, T<=T0+6100 Delta_kappa | Exact cancellation partial_kappa grad Phi=-kappa e^(ikappa r) grad r/(4pi) |
| Observation variation | loss<=137 Delta_kappa+7500 dr; Delta_kappa<=k0 dr+rho0 dk+dr dk | Valid throughout B0 with frozen coefficients |
| Anchor physical subbox | Strict author margin469/1000 | ANCHOR_SUBBOX_CERTIFICATE_003.json; separately retained, not full A157 |

There is no angular cutoff in the true field, no removed resonance, no
finite eigenspace substitute, and no unknown tail constant hidden in the
PDE error bound. The finite approximation is only a device for bounding
the actual outgoing solution. Primal/dual strong PV residuals r+,s+ remain
uncomputed and are not relabelled as paid by a finite matrix residual.

## Executed full-frequency original-box assembly

The changed exact2564-source J5 family is bound by
FREQUENCY_FIELD_EXACT_INPUT_005.json. Its complete192-stripe run covers
3538944 spatial nodes, with all source/code/log hashes checked. It uses
32 patches and24 Chebyshev nodes per coordinate, the exact Lambda24 bound,
Q8 exponential residual tails, and power-to-Chebyshev conversion before
absolute frequency bounds. FREQUENCY_ANALYTIC_001.json stores the exact
spatial and frequency remainders; FREQUENCY_IEEE_AUDIT_001.json pays the
actual arithmetic graph. Adopted rational node allowances are1/1000000
for value and1/10000 for each chart derivative.

The independently evaluated8192 parameter-point nodes and corrected audit003
yield FREQUENCY_POINT_CERTIFICATE_002.json for this SAME changed family:
Re u_h>4/5 over the entire rho-kappa rectangle. No anchor point value is
substituted for that calculation.

The executed FULL_BOX_CERTIFICATE_001.json gives the exact rational bounds,
and in particular G<2967/1000000 and T<582/15625. Full exterior stability
and both Green terms give the actual physical observation error bounded by
(35/2)G+(5/4)T. The exact resulting margin is strictly greater than701/1000
throughout the original closed rho-k box. This is the complete author
candidate; the first open arrow is separate actual nonauthor review and
root acceptance. All mathematical scope exclusions above remain in force.
