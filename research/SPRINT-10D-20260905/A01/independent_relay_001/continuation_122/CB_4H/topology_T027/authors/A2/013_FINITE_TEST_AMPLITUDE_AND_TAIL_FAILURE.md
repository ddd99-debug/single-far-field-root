# A2 finite test continued to a substantial endpoint; complete radiation equation

This is the SAME bounded test and SAME torus device begun in 012. The earlier equation and endpoint are preserved. No new role, geometry, numerical solve, inverse assumption or source control is introduced.

## Screening the first endpoint, then keeping the harder finite endpoint

The first trial (a,b)=(2/k,2/(3k)) from (1/k,4/(3k)) admits an elementary shell-width screen, so it should not be presented as a new physical exclusion. In units k=1, its comparison shell in the inner-centerline coordinates has 1<r<R<=8/3 and rho=4+r cos chi. For a radial Dirichlet slice with weight w=r rho, writing v=sqrt(w)u gives

    integral w|u_r|^2 = integral[|v_r|^2-4^2/(4r^2 rho^2)|v|^2].

On this interval r rho>=r(4-r)>=3. The radial Poincare bound therefore gives lambda_1>=9pi^2/25-4/9>1; the other exact mixed-energy terms are nonnegative. Restoring k multiplies this bound by k^2. Thus that first pair cannot match by a standard nonresonant-shell argument. This is only a diagnostic rejection of an easy endpoint, NOT the main A2 contribution or an actual-source range solution. It is recorded to prevent presenting an old width screen as a new gain.

For the substantial finite-response test retain instead

    q_*=(a_*,b_*)=(7/(2k),2/(3k)),                       (F7)

with the same q0=(1/k,4/(3k)), z0=tau=0, k,d,p and Sigma. The lawful real path is

    a(t)=[1+(5/2)t]/k,    b(t)=[4-2t]/(3k), 0<=t<=1.

Its normal speed numerator is 5/2-(2/3)sin chi cos(3phi)>=11/6>0. Its members are strictly nested, with finite positive tube radii and connected material, whole boundary and own exterior. This is finite radius increase plus NEGATIVE corrugation change, not a perturbative sign convention.

The exact compact flow construction in 012 still applies: run the meridian radial flow for time log(7/2), with cutoff one through r=7/(2k) and zero by r=15/(4k). Then use the same beta=-2/(3k) vertical flow, now taking its radial plateau [1/(2k),15/(2k)] and support (1/(4k),31/(4k)), its vertical plateau |z|<=5/k and support |z|<11/(2k). All supports remain strictly inside B_(10/k). The entire moved material stays within the plateau regions during the second flow. No infinitesimal diffeomorphism argument is needed.

The variable shell has a positive radial width, but its maximum r is 25/(6k) and its maximum inner-to-outer radial width is 19/(6k), beyond the simple first-trial width calculation. Although r can exceed L in these INNER-centerline coordinates, the ACTUAL domain always has rho>=L-a_*=1/(2k)>0. The exact mixed operator and Jacobian remain valid. A1/006's special coefficient series assuming r<L is NOT used globally here; it would not furnish a legitimate tail estimate for this finite domain. This is a concrete tail-domain obligation, not a discarded mode.

## Complete actual response for this endpoint

Let Psi_* be that finite composite map and use its actual J,C,chi in (F2). Write B_* for the resulting full gauged forward operator. Then the FULL fixed-sphere change is exactly

    Delta_*=TrSigma B_*^-1(B_0-B_*)s0,
    f_*=f0+f_w,                                        (F8)

where w=B_*^-1(B_0-B_*)s0 and f_w is its complete outgoing far field. This keeps the actual whole response f_* for D(q_*), not f0 retuned to new parameters. In the second-step collar (F5)-(F6) still hold with beta=-2/(3k), but U_old and T0 must now be those of D(7/(2k),4/(3k)). They are not inherited from either the original radius or the first trial. The global cutoff, radius, metric and mass terms remain in B_*.

The exact cancellation (B_0-B_*)p=0 does NOT imply Delta_*=0. The source s0 has unit boundary magnitude on the old wall, and the coupled translation-response field has its own nonzero actual normal datum. Its far field ik(1-mu)f_old is an exact known correlation, but its near-wall gradients are not bounded by that far field without an additional estimate. Applying an unevaluated B_* inverse cannot close this gap.

## Separate physical screw phase from the remaining actual amplitude and tail

Allow a further finite REAL axial translation h and axial rotation tau of D(q_*), preserving the original coefficient-one plane. Rigid covariance gives the EXACT candidate far field

    f_*,h,tau,m(mu)=exp(ik h(1-mu)-im tau) f_*,m(mu).

Thus its full discrepancy from the base field is

    D(h,tau)=2pi sum_(m in 3Z) integral_-1^1
        |f0,m(mu)-exp(ik h(1-mu)-im tau)f_*,m(mu)|^2 dmu

      =||f0||^2+||f_*||^2-2 Re C(h,tau),

    C(h,tau)=2pi sum_(m in 3Z) integral_-1^1
        conj(f0,m(mu)) f_*,m(mu)
                      exp(ik h(1-mu)-im tau) dmu.        (F9)

Every term belongs to the ACTUAL two responses. The sum is absolutely controlled for this identity by Cauchy-Schwarz and their finite full L2 far-field norms. No angular coefficient is set to zero except those forbidden by exact C3 symmetry, and every polar order remains in mu. Any further physical motions would require a fixed larger enclosing sphere for the full selected motion range; (F9) itself is a far-field equality test, not an H^(1/2) inverse estimate.

Physical h,tau can adjust only these linked phases. Necessarily

    D(h,tau)>=2pi sum_m integral (|f0,m|-|f_*,m|)^2.       (F10)

Even vanishing of this amplitude defect is not sufficient: the phase ratio must be the SAME exp(ik h(1-mu)-im tau) for every m,mu. An arbitrary constant complex loading or independent row phases are not allowed. In particular the e^(ikh) factor from translation is inseparable from e^(-ikh mu).

Equations (F8)-(F10) are a concrete complete finite matching test. The actual-source correlation derived in 012 reduces transported-plane bookkeeping but supplies neither a value nor a sign for the amplitude defect or for the full cross-correlation C. Positive normal velocity does not provide a monotonicity law for complex far fields or total scattering power. No such law is assumed.

## Result of the bounded attempt and first open arrow

No useful new quantitative finite gain or full response separation has been obtained for (F7). The first endpoint's elementary width exclusion is explicitly not promoted. The main new work of this attempt is the exact finite same-plane gauge cancellation and its explicit action on the actual translation-response field, tested on the full legal endpoint (F7) with the additional tail-domain issue exposed.

The first unpaid arrow is to bound the actual complete amplitude/cross-correlation in (F9)-(F10), using f_* from (F8), strongly enough to obtain a finite protected gain or a nonzero full mismatch. This requires the true near-wall source, the current forward inverse, ALL angular tails and finite metric/mass/cutoff terms together. The analysis does not produce a near-root, an adjustable source or a inherited real-shape inverse. It also does not supply any uniform far-field-to-near-field stability statement.

This unsuccessful estimate is a substantive finite-response checkpoint for the first convergence, not a full source-range closure or a stage-terminal theorem. The existing lead determines the remaining C122 allocation.
