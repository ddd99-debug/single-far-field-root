# R2 independent nonauthor first report — frozen review_packet001

Terminal verdict: **AUDIT_FAILED**.

This verdict concerns one unsupported ancillary assertion in the literal proof text. I independently obtain the three declared limited conclusions under their stated hypotheses: the conormal upper estimates, the complete frozen-row transport identities and bounds, and the constrained five-response/fixed-t identities and conditional inverse test. I found no carrying gap in those conclusions. I do **not** certify every assertion in the supplied proof: PROOF.md lines 512–514 assert that the actual operator V_P is nonzero without establishing this. Nonvanishing is not needed for (86)–(90). This distinction is explicit, not a repair or an assertion that V_P is zero. No packet bytes were changed and no repaired packet is accepted here.

## Identity, authority, and review scope

Role: R2, independent NONAUTHOR. RH_MODE: AUDIT_RH, restricted to this closeout review. Requested model: gpt-6-astra; requested reasoning effort: ultra; requested fork_context: false. Backend: UNKNOWN. The permitted interface does not expose an independent runtime model/effort attestation; these are requested metadata, not an attested backend claim. No descendant, fork, memory request, verification request, public retrieval, numerical scattering computation, or external action was performed.

The object is the actual frozen packet in `results/c018_topology/T018/review_packet001`, not the older C097 task instructions or a new discovery problem. I read its full STATEMENT.md, DEFINITIONS.md and all 585 lines of PROOF.md, plus the dependency mathematics identified in SOURCE_READ_REGISTRY.json. No peer review, current author result, B006/C006 check, or service return was consulted. Historical labels necessarily encountered inside allowed proof sources are disclosed in EXPOSURE.md and were not used as premises.

Actual SHA256 bindings, all matching the specified values:

| Object | SHA256 |
| --- | --- |
| BINDING.json | `de90fa7e4e955493d8c5868d91a1f4aada6d4356fb3cf4dfeffcdb2aa414f1c5` |
| STATEMENT.md | `5baafc4348c9bd9bf4d42cca9587d0e08d54fb668e9a435ead71e03c868318b1` |
| PROOF.md | `52e8a653ea3ed17a7914f43e058c403746de5cf06087f5e690b94bcf017213d6` |
| DEFINITIONS.md | `482812a09e276b67a30f60ca37097533171bd6adc592822d623293172aa4d96f` |
| DEPENDENCIES.md | `241fbdb8558567c417174176a785ae3b23f721c03bcad21e3082754b16879328` |

The hashes are also recorded in SOURCE_HASH_RECORDS.json. All 12 payload lengths and hashes match BINDING.json. The seven copied historical sources also match the corresponding hashes in SOURCE_EXTRACTION_BINDINGS.json. The three original current-author extraction files are not included as raw inputs and were not opened: their original-file hash and extraction-lineage assertions have not been independently reproduced. This does not obscure the fully bound current proof, whose entire mathematical text is present and was reviewed.

## Exact hypotheses used

The physical field is the actual whole-exterior Dirichlet response

    U = I + P_A[-I|A],    E = Tr_B P_A,    Msrc f = f|B - E(f|A).

Here A and B are the complete strictly nested real analytic common-meridian materials. Every evaluation on B is in A's fluid. Only the scattered part is outgoing. At an enclosing sphere the total field obeys `(partial_r - Lambda_out)U = (partial_r - Lambda_out)I`, not a homogeneous outgoing condition. The normalized plane is `p=exp(i y3)` and the original data are recovered by `x=Oy/k`. The positive anchor is the existing C111 state at t0 in the old domain, with c*=0 and both walls zero; it is not a pair of positive-t seed spheres.

The conormal argument assumes the actual real global pullback, the identical cutoff and truncated exterior norm, holomorphic complex-rotation family and its old-anchor constants, the geometric reserve, q<1, and Mstar*d_form<1. No real-uniqueness argument is substituted for complex-strip invertibility. The transport argument assumes the specified actual multiplier/transfer bounds at the stated widths, the nonzero real projection on the complex chart, and an actual inverse of O whenever it is used. In Part III the geometry and source center are fixed for the five-response reduction; t, u, chi and controls have their stated real constraints. The inverse tests additionally assume a legitimate full anchor inverse in the actual product spaces. None of these conditional inputs is replaced by an old outcome label or a newly invented numerical value.

## I. Independent derivation of the outgoing conormal estimates

### V1: complete Laurent geometry and the complex strip

For a Laurent monomial w^n at r=1, the revolved embedding is `(sign(n) U_(|n|-1)(mu) omega1, sign(n) U_(|n|-1)(mu) omega2, T_|n|(mu))` for n nonzero, and `(0,0,1)` for n=0. This follows directly by subtracting the two values at exp(plus/minus i theta). It includes negative n and the removable values at both poles.

Cauchy's Laurent coefficient bound on the closed controlled annulus is `|delta phi_n| <= rho exp(-Hg |n|)`. The point `(R_z omega)_3` lies in the filled ellipse of width |Im z|. The two exact polynomial bounds used in V1, followed by Cauchy differentiation on the d_mu disks, give a convergent sum with gap `d=Hg-tau_c-e_mu>0`. Multiplication by R_z and R_-z and one tangent derivative cost at most the three displayed exponential rotation factors. The stated C_X is a conservative upper bound for both signs of n and the degree-zero displacement. No finite angular tail or pole is excluded.

The construction is a physical rotation for real z and a holomorphic coefficient construction for complex z. The small pointwise matrix test is not by itself a global geometric proof; the final qualification in Part I explicitly assumes the real global map or its stated global Lipschitz perturbation check. A compactly supported perturbation of identity with Lipschitz norm below one has inverse by contraction. The fixed collar extension, reference inverse and cutoff constants must cover that check. This hypothesis is not silently discharged by V1.

### V2–V4: ordered matrix bounds and the whole outgoing inverse

Writing `F=(I+H)Fstar`, `||H||<=q`, gives `det F=det Fstar det(I+H)` and `F^-1=Fstar^-1 (I+H)^-1`. The determinant expansion yields `(1+q)^3-1`. With `K=(I+H)^-1`,

    ||K|| <= (1-q)^-1,
    ||KK^T-I|| <= (1-q)^-2-1.

Subtracting `det(I+H) KK^T` from I in this ordered factorization gives exactly the displayed d_A; the mass difference gives d_d. The transpose is bilinear, while operator norms are Hermitian. The unchanged full spherical DtN term cancels in the form difference, giving `||delta a|| <= d_A+k^2 d_d` on the fixed truncated H1 space.

The old V inverse and the Neumann argument give `||a^-1|| <= Mstar/(1-theta)`. The lifted old Dirichlet solve is `Sstar=E-a_star^-1 a_star E` with the equation restricted to V, hence its bound Cstar. Subtracting the two zero-boundary equations gives `S-Sstar=-a^-1 delta a Sstar`. Consequently `||S||<=Cstar/(1-theta)`. This is the actual whole outgoing inverse with all l,m; it is neither a shell Dirichlet inverse nor ordinary unweighted H1 on the unbounded exterior.

### V5–V6: sign, symmetry, and physical area

The normal of the reference fluid annulus on its inner boundary is opposite to the material-outward normal. Green's identity therefore gives

    <Lambda f,h> = -a(Sf,Eh).

Because the pulled coefficients are symmetric for the bilinear pairing and the outgoing spherical DtN is diagonal in real orthonormal harmonics, the form is bilinearly symmetric. Replacing Eh by Sstar h and using the equations and symmetry eliminates the zero-inner-trace difference. The result is

    <(Lambda-Lambda_star)f,h> = -delta a(Sf,Sstar h).

The minus sign is correct. No outgoing solution is complex conjugated into an incoming solution. The estimate is `Cstar^2 d_form/(1-theta)` from H^(1/2) to H^(-1/2). Pullback changes the boundary measure: Lambda is j_X times the physical DtN. Thus this derivation includes the surface-area Jacobian, rather than estimating an unweighted physical-normal trace.

### V7–V9: constants and the corrected input orders

Put `a_tau=(1-exp(-4tau))/2`. Dividing the Laplace integrand by exp(2tau l) leaves `[1-a_tau(1-cos theta)]^l`. On `0<=theta<=1/sqrt(l+1)`, Bernoulli's inequality bounds this below by 3/4, proving the coefficient `3/(4pi)`. On the whole interval the inequalities `1-x<=exp(-x)` and `1-cos theta>=2theta^2/pi^2` give the Gaussian upper bound. For l>=1, converting l^(-1/2) to (l+1)^(-1/2) gives precisely the stated conservative C_tau; l=0 is covered by the maximum with one.

The full degreewise rotation identity is `||Y_l0 composed R_(i tau)||_2^2=P_l(cosh 2tau)`. Combining it with spherical weights (l+1)^(plus/minus 1) gives input 1/4 and output -3/4, with constant sqrt(C_tau/c_tau) in V8. Physical covariance is continued first in finite degree; finite output projections and Fatou avoid assuming analytic output in advance.

For r=4 the fixed r_rot margin permits the Cauchy bounds `j! r_rot^-j Ldiff`. Every term in the fourth Leibniz sum differentiates either the operator or its input; no differentiated-input term is dropped. The extreme generator mass is `q_l=binom(2l,l)/4^l >=1/(2sqrt(l))` for l>=1. Hence the squared fourth moment is at least `2^-9(l+1)^(15/2) exp(2tau l)`. After the H^(-1/2) weight this is exactly output order 13/4. The input moments through order four are controlled by input 17/4. Degree zero uses the undifferentiated bound. Combining them gives the stated safe V9 constant `sqrt(C_tau)[1+sqrt(512) S4(r_rot)] Ldiff`. It does not imply a bound with undifferentiated input for four differentiated outputs.

### V10: the actual gauge

The meridian metric gives `dS=r^2 M_r sqrt(J_r) dOmega` and `partial_n=(r sqrt(J_r))^-1 partial_s`. Differentiating the regular gauge `y=e^(s/2) sqrt(M) U` at the outer wall gives `B_Phi=alpha_g+U_g Lambda_Phi U_g`, in the displayed order. Telescoping the two products proves V10 exactly. The right multipliers act on order p and the left on p-1. The inverse-root difference uses `sup |Mstar|^(-1/2)`, or `inf |Mstar|` in its denominator; the packet's final qualification has the correct convention. The displayed alpha_g difference also follows by one quotient subtraction.

These are outer-X_1 estimates. They do not by themselves supply the extra radial resampling needed to compare different Q or the remaining joint inverse. A numerical value for the conditional constants is not needed for this upper estimate.

## II. Independent derivation of the full transport and norm 67

### 57–58: both means, all modes, and the poles

The full Laurent solution is

    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)),
    f0=B0, Qdot=Q(A0-B0), Xi=w Phi' f.

Taking `f_n-f_-n` gives the exact sine coefficient in (57), including the factor 4Q^n multiplying A_n. The means contribute to Qdot and f0 even though the angular Hilbert transform annihilates them. Since `partial_theta F=-sin(theta) F_mu`, multiplication by the remaining sine factor gives (58) with the displayed minus sign. The product extends across both poles. The derivative lies on the current residual, not the unknown wall speed. Inner tangential motion contributes nothing to the trace equation because U is identically zero on the entire inner wall.

### 59–61: actual same-width input and output spaces

The generating function factors into `(1-tz)^(-1/2)(1-t/z)^(-1/2)`, giving the displayed Legendre-to-Laurent coefficients c_j c_(n-j). Passing to Chebyshev coefficients and multiplying by the normalized Y_n0 factor gives a uniform bound no larger than the stated 2/sqrt(pi). Conversely each coefficient of T_n in the normalized spherical basis is its L2 pairing with Y_l0 and is at most sqrt(4pi); polynomial degree makes both change-of-basis matrices triangular. For p>=0 the polynomial weight ratio is at most one, and each Schur sum is bounded by the geometric sum `1/(1-exp(-tau))`. This proves both constants in (59) and invertibility by polynomial density at the same width.

The identity `sin theta sin(n theta)=(T_(n-1)-T_(n+1))/2` gives the two weighted shift norms in (60), including the n=1 return to the constant. The circular Hilbert transform is isometric on the nonconstant coefficient sequence. For the inner multiplier, `exp((H-sigma)n) Q^n=1`, so its full sigma-to-H norm is at most `2/(1-Q^2)`. The outer coth multiplier has bound `(1+Q^2)/(1-Q^2)`. Composing the actual multiplier, basis changes and sine shift in their written order proves (61). The same argument works separately at p+1. No input-tail gain or removal of leading Hilbert transport is inferred.

### 62–66: complete physical shape and source equation

Differentiate the inner Dirichlet condition in a real normal velocity. The Eulerian scattered derivative has the whole boundary datum `-partial_nA U H_A - delta I|A`. After actual outgoing reconstruction, evaluation on B gives `-E(a H_A)+b H_B+exp(-i chi)Msrc(delta I)`. Differentiating the diagnostic phase adds `-i dchi F`. The common-meridian tangential displacement adds (58). Thus (62) includes all control coefficients, both parameter columns, the c_j DQ_j terms, and the diagnostic phase term.

Applying the frozen R equation and dividing only by b_R gives (63). Substitution into `w=D_B H_B-D_A H_A` yields the ordered operator `O=I-D_B M_(r_mu/b_R)` and exactly the right side of (64). An actual inverse is necessary; (65) is only a sufficient Neumann test. Applying minus J to the derivative gives the sign convention in (66): `J E(aH_A)-J L+j_mu w`. This also explains why the expression is a row operation after differentiating the physical problem, not D(J_b F). For a correction right side the current F is inserted as an actual inhomogeneous load, not represented by two invented source coefficients.

### 67: complete product-space estimate

On the actual width-H space, `||R||<=r=1+|u|/v`, `||J||<=J0`, and therefore `||M_(R F_mu)||<=rG`, `||M_(J F_mu)||<=J0 G`. This gives `kappa<=dB B0 rG`. For a unit input in the product Hilbert norm (one real inner function and the four finite coordinates), each component has norm at most one. The right side in (64) has norm at most

    dB B0 r(E0 A0+C_L)+dA.

Multiplication by j_mu, the inverse bound 1/(1-kappa), c0 and the actual full normalization norm N0 proves (67). No extra product-space factor is missing: the stated sum is a conservative bound. N0 must be the norm between the actual raw weighted row space and the fixed sequence space, including physical rows 1 and 2 and row n+3 divided by the stated D_n(Q,u). The old seed value is not a new-geometry value. The lower dc/t rows have zero transport defect. The weighted constant is a separate retained obligation; this argument does not solve it by dropping degree zero.

## III. Independent derivation of the constrained source and signed tests

### 71–75: original t and the linked five responses

Differentiating c/t gives `dc/t-c dt/t^2`. Left multiplication by R_t gives (71) on dt=0 and (72) for variable t. Differentiating the nonlinear composition R_t G instead adds `(DR_t)G`. Thus the residual remains c/t, a fixed-t correction still has dc=-c, and no joint-t Newton equation has been silently changed.

In (73), matching the coefficient of the seed h fixes kappa; matching p fixes C_p. The remaining coefficient of m is `(1-t)e^(i chi)(1-zeta/zeta*)`, exactly the displayed C_m. Real forward linearity is in fact complex linear in the prescribed incidence, but that does not make the actual parameter coefficients free: the formula retains the same real t,u,chi,c. Dividing the complete field identity by the diagnostic phase and zeta gives (74); taking both normals and the B trace gives (75). The normals of the anchor term remain even though its B trace vanishes. These arguments use all five actual complete responses, not their boundary values alone.

If geometry changes, apply W_current to the same source identity. Its first term is W_current[I*] and generally has a nonzero B trace. The packet explicitly preserves this term. The zero-anchor-trace simplification is confined to the fixed anchor walls and fixed source center.

### 76–79: actual real projection and signed paired normals

For w=x+iy and zeta=u+iv, direct calculation gives `R(zeta w)=-(|zeta|^2/v)y` and `S(zeta w)=x+(u/v)y`. Substituting b=zeta bbar gives precisely (76). Reflection of coefficients extends these real-wall identities holomorphically; there is no pointwise conjugation of complex coordinates.

Subtracting `Re(b0+eb)/Im(b0+eb)` and `Re b0/Im b0` gives `q/(1+r)`. As beta is real, projection through beta is exact, proving (77). Subtracting its signed first-order term gives (78). In the actual multiplier algebra a Neumann bound for `1/(1+r)` gives (79). The order of propagation and outer multiplication is retained: this is not a replacement of the paired operator by independently adjustable normal changes.

### 80–84: all finite source columns and the real domain identification

At fixed geometry the diagnostic trace itself is

    F=(1-t)Msrc m+(1-t)zeta Msrc h
      +t exp(-i chi)Msrc p+zeta sum c_j Msrc r_j.

Its literal u, chi and c_j derivatives, then division by frozen zeta, give all columns in (80). In particular the phase derivative reduces to the plane term only after including both the incident phase derivative and -iF. The u derivative includes every c_j derivative of Q_j. Differentiating the alternative nonlinear F/zeta adds `-Fbar/zeta` to the u column; the packet correctly does not transfer (82) to that alternative operator.

On the specified t slice, `beta lambda=(t-t0)/(1-t0)`, so (81) follows from (74) with the actual plane response multiplied by the fixed diagnostic factor. The source columns scale by beta, t/t0, and one, respectively, proving (82). D_t is real diagonal on the function-plus-four-coordinate product space. Across the entire interval beta>=1/2 and t/t0>=1/2, so `||D_t^-1||<=2`. This is a bound for the stated input identification, not for outer-wall recovery, center recovery, the full physical inverse, or R_t. In original output coordinates R_t remains explicit and can have norm greater than two. The transformed lower rows are exactly dc/t0. Substituting D_t^-1 into all four source columns yields C_* in (84) without omitting a finite coordinate.

### 85–88: signed defect and feedback signs

Subtract the anchor normal-only upper row from the current row. Its function part is

    T_lambda E(a_lambda h)-T0 E(a0 h),

and its source part is `-(T_lambda-T0)C_*z=+nu_lambda Im(C_*z)`. Multiplying the first part by `1+lambda rP` gives exactly `lambda(W_P+lambda V_P)h`. This reconstructs (86), including the positive finite-source sign.

For the actual outer recovery set `w_hat=beta(D_B H_B-D_A H_A)` and `H_A=h/beta`. Since `R(zeta w)=-(|zeta|^2/v)Im w`, the R equation divided by that common factor becomes

    beta B_lambda H_B
      = Im E(a_lambda h)-Im(C_*z)+lambda Im(fP_mu) w_hat.

This proves (88). Substitute it back into w_hat to obtain `O_lambda w_hat=Z_lambda`, with exactly the order `D_B M_(lambda Im(fP_mu)/B_lambda)`. The upper transport is `beta lambda T_lambda fP_mu` times `w_hat/beta`, which gives (87) with the displayed positive sign and no missing beta. At the anchor lambda=0 this transport vanishes because the whole anchor residual is zero. All low rows, all high-to-low multiplication returns and all four source coordinates are still present. The recovered actual speeds, not the rescaled h alone, determine both means and Qdot.

### 89–90: what the conditional inverse test actually proves

The two tests in (89) are sufficient operator/multiplier-algebra conditions for the reciprocal and feedback inverse; neither is asserted at every t. The complete difference of the identified joint operators has zero lower rows and the upper difference (86)+(87). Its product-space norm is bounded by

    ||calN|| |c0| (|lambda| S_lambda+Q_lambda+Tcost_lambda).

If a full bounded anchor inverse exists on these exact spaces and its norm times this bound is below one, the usual complete-operator Neumann series gives the identified inverse. This proves (90) as a conditional test, not a claim of favorable values. A 2x2 source core alone cannot substitute for the assumed full inverse. The D_t input recovery bound is at most two, while outer speed, source center and original output norms retain their own displayed factors and costs.

At the upper endpoint lambda=1 and beta=1/2, so Fbar=fP/2. Shrinking unrelated geometry or parameter radii cannot make this coefficient vanish. The four source columns do not remove the infinite h-to-h signed operator or the Hilbert transport. The later principal formula (70) is expressly outside the submitted conclusions and was not imported.

## First unsupported assertion, and its exact significance

The first unsupported assertion I identify in the submitted proof text is PROOF.md lines 512–514:

> In particular V_P is not zero because E(aP h) need not equal bP times a real function for an arbitrary real inner velocity h.

The definitions give the exact simplification, for real h,

    V_P h = [Im(bP) Re E(aP h)-Re(bP) Im E(aP h)] / B
          = -Im(bP^sharp E(aP h))/B.

Nonvanishing of V_P for this fixed actual geometry and actual plane response therefore requires establishing that the last numerator is nonzero for at least one allowed real h. Saying that it “need not” vanish is not such an establishment. The packet supplies neither this witness nor a theorem forcing it for the fixed anchor. I have not proved the assertion false. This is missing mathematical support, not a counterexample or a numerical failure.

This unsupported claim is ancillary: (85) defines V_P whether it vanishes or not; (86) is an algebraic identity in either case; (87)–(90) and all declared conditional upper bounds do not require its nonvanishing. Thus there is **no first unsupported carrying implication in the three declared limited conclusions**. The literal proof still contains an unproved mathematical assertion, which is why the terminal verdict above is not unqualified acceptance of every byte of the proof. I have not edited it, supplied an author-side replacement, or self-accepted a modified claim.

## Physical constant, center, and original-plane limits

The physical shell flux follows by integrating the real-coefficient Helmholtz equation against conjugate U between the two actual walls. The whole inner value is zero, giving `Im integral_B conjugate(F) b dS=0` with actual surface measure. Recovering a remaining scalar constant after a nonlinear re-solve needs the actual nonzero flux coefficient. It is not an automatic extra row inverse at an arbitrary off-zero state, and no such claim is submitted.

For barycenter M/V, differentiation gives `V^-1 integral (x3-barycenter) H_A dS`. In centered coordinates this is `s=V^-1 integral x3 H_A dS`. Translating both bodies by -z e3 and applying `exp(-iz)` preserves the original plane exactly. It changes the incident by the once-only recovered term `s(partial3-i)I`. At a full zero the translation identity in CENTER_FRAME_REPAIR_007 is valid; at an off-zero outer wall, the trace of `(partial3-i)U` also contains the tangential derivative and -i times the nonzero trace. C111 and the current definitions explicitly retain this restriction. Nothing in the fixed-center five-response test licenses dropping these terms on a moving centered path.

The source templates may be used in the uncentered solve specified in DEFINITIONS, then translated together, or compared after one common fixed source-center transformation. They cannot be mixed between these frames. The coefficients (73)–(84) respect that common transformation because the plane is invariant and response linearity holds at the same actual geometry. This review does not turn the fixed-center inverse-identification bound into a centered nonlinear step estimate.

At t<1 the actual source still includes the auxiliary entire incidence. An upper estimate, a source identity, or a successful conditional algebraic test is not an original-p return, a new protected region, or a general CB/SC theorem. The first open carrying arrow toward that larger target remains: **actual full response data -> a useful favorable complete signed feedback bound on a demonstrably new protected region**. The scale, flux, source and geometry budgets would still be needed afterward. This target arrow is separate from the ancillary proof-text defect above.

## Reproduction and evidence boundary

Run VERIFY_BINDINGS.ps1 from this R2 directory to recompute the packet and payload hashes without altering the packet. SOURCE_HASH_RECORDS.json and BINDING_CHECK.log record the actual checks; CHECKSUMS.sha256 binds these review artifacts. Symbolic reproduction of this review follows the displayed ordered factorizations, degreewise rotation calculation, complete Fourier reconstruction, and direct substitution into the physical real projection. No floating-point scattering, finite-head replay, public theorem search, or mathematical verification service was invoked.

The full relevant conormal/rotation/gauge/propagation sections of C105 were read, not just its synopsis. C095 sources were read in full. C111 statement/proof and the center repair were read in full as historical mathematical inputs; their old numerical enclosures were not rerun or promoted. Whole-file hashing is not evidence of reading or independently recertifying every historical claim. The exact FULL/PARTIAL/UNREAD distinctions, including the unread sections and original extraction sources, are recorded separately.

This is the first report. It is frozen at its emitted hash and will not be revised after return. Owned descendants: 0. Owned mathematical services: 0. Pending requests: none. No stage FINAL_READY or canonical state was written.
