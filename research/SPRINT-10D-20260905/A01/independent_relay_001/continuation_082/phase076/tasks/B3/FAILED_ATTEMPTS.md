# Preserved B3 construction attempts and deduplication

These are author-side diagnostic attempts. They are not replacements for the original problem. Terminal scope remains the lane CHECKPOINT in RESULT.md.

## 1. Exact spherical reference, retaining the actual incident plane

Normalize k=1 and d=e3 only for this test; the exact return map is y=kRx with Re3=d. For D=Ba(0), the actual field is

    U(r,t)=Σ(l≥0) (2l+1)i^l [jl(r)−jl(a)hl(r)/hl(a)] Pl(t),

where t=x·d/|x| and hl=hl^(1). Each scattered term is outgoing, all plane-wave modes are present, and the original sphere is its complete zero wall. The j/y Wronskian shows hl(a)≠0 for real a>0. Equivalently U=exp(irt) plus its outgoing series.

If a second CONCENTRIC sphere r=b>a were a zero wall, orthogonality forces every radial bracket to vanish. Define Tl(b)=jl(b)yl(a)−yl(b)jl(a). The l=0 condition gives sin(b−a)=0. Thus b−a=nπ with n≥1. Using j1(x)=sin(x)/x²−cos(x)/x and y1(x)=−cos(x)/x²−sin(x)/x,

    a²b² T1(b)=(b−a)cos(b−a)−(1+ab)sin(b−a).

At b−a=nπ this is (b−a)(−1)^n≠0. Therefore the second concentric shell fails for the SAME actual plane field already in the dipole coefficient. No finite-mode equality is asserted: just two necessary coefficients contradict the putative full equality. The initially saved v1 had a sign error in the cosine coefficient; FAILED_ATTEMPTS_v1_SIGN_ERROR.md preserves it, and this elementary expansion corrects the sign. The nonvanishing conclusion is unchanged.

The lead subsequently identified this mechanism as historical phase049 territory. It is preserved as a performed hostile calibration and is not claimed as new progress or used as the lane's main result.

## 2. Executed nonlinear zero search in the actual spherical response

Source sphere_probe.py uses only the installed standard library. It evaluates the physical infinite-series formula truncated at l=80, and performs damped real two-variable Newton solves of Re U=Im U=0 in the meridian (r,t). It also evaluates a second-shell residual and the best real radial linear correction

    h*=−Re(conjugate(Ur)U)/|Ur|²,
    min(h∈R)|U+h Ur|=|Im(conjugate(Ur)U)|/|Ur|.

The latter is an exact pointwise algebraic formula; the saved numerical evaluations are floating diagnostics. The search starts from 16 radii a+0.5,...,a+8 and 19 cosines −0.9,...,0.9 for a=1,3,5,10, with step damping and exclusion of the old wall. It returned no accepted meridian roots in these runs. This is NOT proof that the fields have no zeros or no second wall: it is a finite Newton search, and all failures/convergence filters are explicit in source. The pi-shell residuals and radial-current values are saved in sphere_probe.json and unedited stdout sphere_probe.log. No full rounding or infinite-tail certificate was made, so no number from the probe is promoted to an exact claim.

The installed interpreter lacked scipy, numpy, sympy and mpmath. The first import attempt failed with ModuleNotFoundError for scipy; the follow-up importlib probe found all four unavailable. No packages were installed, no replacement interpreter was used, and the executed probe uses only math, cmath, json and pathlib. See RUNTIME.md.

## 3. Nonlinear real wall motion and its unresolved phase condition

For a fixed actual field U and a smooth candidate wall Σ, a real normal velocity h changes its trace by h q, q=∂νU. It can cancel only the component of U along q in the complex plane. The residual perpendicular component above is proportional to the normal current Im(conjugate(U)q). Thus simply selecting a complex cancellation −U/q is not a legal real shape motion unless its imaginary part vanishes.

The formal normal descent h=−Re(conjugate(q)U)/|q|², wherever q≠0, obeys

    d|U|²/dt=−2[Re(conjugate(q)U)]²/|q|².

Its stationary condition is U=i c q for a real function c, not automatically U=0. On a closed candidate enclosing all old walls the current flux is zero, so a stationary c must satisfy ∫Σ c|q|²=0 (with the sign chosen from Im(conjugate(U)q)=−c|q|²). This permits sign-changing c at the algebraic level. It does not establish the existence of such a physical stationary surface or convergence of the descent. The failed implication is 'decreasing trace norm forces convergence to a complete zero wall'. No such convergence theorem was obtained.

## 4. Joint original-wall control: exact derivative, deduplicated diagnostic

Let Γ be an actual original wall, ν point into the exterior, q=∂νU, and h be a real smooth shape velocity. At first order the actual shape derivative v is the outgoing solution with whole-wall trace −hq. If Λ is the outgoing exterior Dirichlet-to-Neumann operator in this ν convention and H=divΓν, the material derivative of q is

    δq=−Λ(hq)−Hhq.

Indeed the material normal trace derivative is ∂νv+h∂ννU; the tangential-normal term vanishes since the tangential derivative of U is zero. The boundary PDE gives ∂ννU=−Hq. The radiation identity gives

    −∫Γ h Im(conjugate(q)δq)
       = ∫Γ Im(conjugate(hq)Λ(hq))
       = k ∫S² |v∞|².                                   (A)

This keeps the same incident plane and computes the response from the entire old wall; it does not allow independent complex loading. If the left side is zero, outgoing uniqueness gives hq=0, and the dense nonzero set of q forces h=0. The dense property follows from boundary Cauchy uniqueness: q cannot vanish on an open boundary patch together with U unless U vanishes in the exterior.

However strictness is not uniform coercivity. On an actual ball with its SAME plane wave, q is axisymmetric. A real azimuthal control h_n with angular dependence cos(nφ) makes h_nq contain only azimuthal indices ±n. Normalize ||h_nq||L²(Γ)=1. In k=1 coordinates the outgoing spherical DtN eigenvalue has imaginary part

    Im λ_l=1/(a²|hl(a)|²)>0.

The explicit positive polynomial formula for |hl(a)|² gives |hl(a)|≥(2l−1)!!/a^(l+1). Hence, for n≥a and all l≥n,

    Im λ_l ≤ a^(2l)/((2l−1)!!)^2
            ≤ a^(2n)/((2n−1)!!)^2.

Thus the radiation quadratic form in (A) tends to zero superfactorially along normalized real controls. This is a hostile test to an attempted uniform inverse estimate derived solely from optical positivity. It is not a proof that every norm of the phase-control operator lacks an inverse.

The lead identified close overlap with historical phase056/S2 and phase061 continuation003. No novelty or main physical-bridge claim is made for (A). The first unproved construction step remains solving the complete nonlinear same-plane second-wall compatibility, rather than using a complex load as a free variable.

## 5. Frequency follow-through and what was rejected

A nonzero frequency slope at an equal-data k only makes the crossing isolated in frequency. It is not, by itself, a contradiction with equality at that k. An actual all-field scaling check makes the compatibility precise:

    F_(tD)(ω;κ)=t F_D(ω;tκ).

This follows from U_(tD,κ)(tx)=U_(D,tκ)(x) and the three-dimensional far-field normalization. If a hypothetical pair coincides at k, then the scaled pair (k/κ)D1,(k/κ)D2 coincides at frequency κ. Any frequency separation for fixed shapes is exactly compensated by the allowed geometric scale change. This is a normalization identity for actual fields, not a constructed pair or a replacement of the frozen task.

The root identified a historical complete nested frequency identity and full scalar sphere-crossing test in phase030. I did not read that source because its exact allowed path had not yet been supplied. I therefore stopped presenting a fresh sphere-monopole crossing as main work and derived the new carrying arbitrary-comparison identity in NONNESTED_FREQUENCY_IDENTITY.md. That file explicitly distinguishes the signed global mass from each positive individual defect mass.

## Actual exposure

Read original input and C082 COMMON_INPUT before INITIAL_JUDGMENT. Then read supplied C081_SCOPE, C081_RESULT, and phase075 B4/B2 carrying sources. The large combined output was truncated; CARRYING_FOUNDATIONS was read separately in full. No peer current draft was read. Root messages supplied deduplication facts and the frequency-follow-through assignment; those messages are operational guidance, not proof premises. No descendant, verifier, model session, service, Git or Goal action occurred.
