# A004: actual-source rotation on the specified predictor tube

## Outcome and exact scope

The separated-kernel/L2 shortcut in A002 can be repaired locally by carrying the actual analytic inner geometry through complex rotations and then the complete outgoing source expansion to B. This record derives a full-tail, source-specific bound from those PDE inputs; it does not assume an analytic output bound. It constructs a positive predictor disk only insofar as the unchanged anchor lies strictly inside the stated old forward neighborhood. It does not prove that this disk reaches past tau_old, or that its remainder is affordable for a complete real correction. The first extra test for that claim is displayed in section 7.

The exact current source/frame is unchanged. Lead 001_FINITE_THREE_RESPONSE_RETURN.md was read fully after receipt of root steering001. Its (1)-(3) follow by the same incident linearity used here, and its (4)-(6) agree with A003(3.10)-(3.12). Those agreements are independent algebra checks, not acceptance or a new state.

## 1. Actual constants and an explicit domain guard

Use a fixed retained geometry width h strictly below H_infty, with no reset of earlier width costs. In this file use the C105 logarithmic-derivative norm: E_h has max_(0<=j<=12) sup |(w partial_w)^j Phi| on exp(-h)<=|w|<=exp(h). It is equivalent to the ordinary-derivative norm in A003 on this fixed annulus, with its actual finite h-dependent constants; their numerical values are not set to one.

The predictor is Phi_z=Phi_*+z psi, Q_z=Q_*+z q for COMPLEX z, with u_z=u_*+z alpha, chi_z=chi_*+z omega and t_z=t0+z. No complex z is a physical obstacle. Its real slice is the actual predictor. Let

    eps_*=max_(j<=12) sup |D_w^j((Phi_*-bw)/(bw))|,
    eps_v=max_(j<=12) sup |D_w^j(psi/(bw))|,
    eps(r)=eps_*+r eps_v,
    Qmin(r)=Q_*-r|q|, Qmax(r)=Q_*+r|q|.

The complete Laurent coefficients occur in these norms. These are not a finite-mode approximation or an assumed source-response norm. Take r>0 with Qmin>0,Qmax<1 and choose widths

    0<eta<L1<L0,     H<H_e<h,
    Qmin exp(-L0)>exp(-h), Qmax exp(L0)<exp(h).       (4.1)

All inequalities are strict and refer to one common disk |z|<=r. Their min/max versions also control every intervening real parameter and complex parameter used by Cauchy. Fix eps_bar<1/4 such that

    eps(r)<=eps_bar,
    2[-log(1-eps_bar)]<L0-L1.                       (4.2)

These are direct guards on the unchanged old jet, not permission to replace t0 or tau_old. Additional guards below concern the true radial chart, the complex forward inverse, the outer chart and material clearances.

## 2. Quantitative radialization, both poles, and rotated C2 control

For the inner wall set A_z(w)=Phi_z(Q_z w)/(b Q_z w). By (4.1), both w and 1/w at |log|w||<=L0 evaluate inside the controlled geometry annulus. Thus |A_z-1|<=eps(r), |D_w A_z|<=eps(r). The logarithms and square roots are their branches near one. Define

    epsilon_z(v)=(1/2)[log A_z(exp v)-log A_z(exp(-v))].

It obeys |epsilon_z|<=ell_eps=-log(1-eps_bar) and |epsilon_z'|<=eps_bar/(1-eps_bar)<1/3. For |Re v0|<=L1, the map v -> v0-epsilon_z(v) is a contraction of the disk |v-v0|<=2ell_eps into itself; (4.2) keeps this disk in the annulus strip. It therefore has a unique inverse v(v0,z), holomorphic in both variables (the uniform differentiated contraction or inverse equation proves this on a slightly smaller disk). This is a finite radial-chart inverse, not an iteration producing an unproved zero state.

The actual inner radial graph is

    rho_z(J(exp v0))=b Q_z sqrt(A_z(exp v)A_z(exp(-v))),
    J(w)=(w+w^-1)/2.                                 (4.3)

Oddness of epsilon_z gives v(-v0,z)=-v(v0,z). The radial right side is even and periodic and hence descends through J at BOTH poles: near v0=0 or i pi its even power series is a convergent series in mu-1 or mu+1. No independent polar regularity assumption is being substituted for the formula.

Put gamma_eps=2eps_bar+eps_bar^2<1 and

    qrad=gamma_eps/(1+sqrt(1-gamma_eps)),
    B_rho(r)=b(|Q_*-a/b|+r|q|)+b Qmax(r) qrad.        (4.4)

Then sup_E(L1)|rho_z-a|<=B_rho(r). To retain dependence on r one can replace eps_bar by eps(r) in qrad after (4.2) has been checked. The square-root bound follows by multiplying the two A factors and rationalizing sqrt(1+w)-1; its positive-real branch has denominator modulus at least 1+sqrt(1-|w|).

Let d=dist(E_eta, boundary E_L1)>0. For rotations R_beta about the second axis with |Im beta|<=eta, mu=(R_beta omega)_3 for real omega lies in E_eta. Cauchy's ordinary complex-variable derivative bounds give

    |rho-a|<=B_rho,
    |partial_mu rho|<=B_rho/d,
    |partial_mu^2 rho|<=2B_rho/d^2.

The norm of R_beta on C3 is at most exp(eta). Differentiating mu on the real reference sphere therefore gives a concrete sufficient bound

    ||rho_z((R_beta .)_3)-a||_C2(S2)
       <= Crot B_rho(r),
    Crot=1+2exp(eta)/d+2exp(2eta)/d^2,               (4.5)

where C2 means the maximum of the value, intrinsic gradient and intrinsic Hessian norms; the displayed sum bounds each. This pays the ACTUAL rotated geometry, not merely the real-wall graph. Bounds on further fixed derivatives follow on a smaller ellipse, but are not needed for the L2 combined-field inverse.

## 3. The actual complex exterior inverse

For an inner radial graph rho, let T_rho=1/2+K_rho-i S_rho on L2(S2), with vector area N=rho^2 omega-rho grad_S rho and J=sqrt(N.N), as in C095 an:cfie. The exact spherical eigenvalues are

    tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)],
    L_a=sup_(l>=0)|tau_l|^-1<infinity.              (4.6)

The finite low values are nonzero by the real radial Wronskian/ODE; the exact all-degree radial series gives tau_l ->1/2. Thus (4.6) is a genuine full inverse norm, not a finite matrix.

Choose a fixed C2 radius eps_cfie small enough that the squared-distance branches and nonzero area branches in the C095 kernel proof are valid. That proof bounds the difference kernel by C eps/|omega-omega'| and its two integral suprema by C_cfie eps. In particular one may define C_cfie as the supremum of the two Schur integrals of the FIRST geometry derivative of the two kernels over this fixed C2 ball. The proof's Taylor cancellation N dot dX=0 makes that derivative integrable and uniformly bounded. This constant is fixed from the explicit Helmholtz kernels and the spherical radius, independently of Rpred or any desired Q3 bound; it is not assumed output analyticity.

The concrete guard is

    Crot B_rho(r)<=eps_cfie,
    L_a C_cfie Crot B_rho(r)<=1/2.                  (4.7)

It proves ||T_(rho_z,beta)^-1||<=2 L_a for all |z|<=r, |Im beta|<=eta. Norm holomorphy follows from the integrable cut-off kernel argument and the full Neumann series, exactly as in an:cfie. This is a complex operator estimate; real exterior uniqueness alone would not imply it. If (4.7) is not established for the frozen anchor, it is an unpaid guard, not a reason to silently choose a smaller tau_old. An alternative uses the already paid C105 variational inverse and its complex C2 neighborhood; the corresponding perturbation guard must likewise be checked. We do not equate its unknown constants with the CFIE constants.

With (4.7), the density for the ACTUAL normalized input is phi_z,beta=-T^-1(f_z composed with R_beta X_rho). It includes the exact current source, normal, area, and every harmonic. The scattered potential is the complete outgoing one on the real slice by its inner trace and exterior uniqueness. The formal rotations are used only as analytic estimates of that same field.

## 4. Source-specific bounds and the whole outgoing tail

The precise templates are m=-i H0(a) J0 and h=-i H3(a) J3, J_l(x)=j_l(|x|)P_l(x3/|x|), with p=exp(i x3). The plane-integral identity for these entire regular solid modes gives |J_l(x)|<=exp(R) for |x|<=R in the complex Euclidean norm: integrate exp(i x.omega)P_l(omega3)/(4pi i^l) over the real sphere and use |P_l|<=1. The same bound holds for p. This is a full entire-field bound, including its polar values.

Take A>a strictly larger than the complex source radius needed for the solid coefficient estimate in the rotated graph neighborhood, and take a source ball radius Rsrc containing both the rotated inner arguments and every complex outer argument used below. It suffices for the former to take Rsrc>=2A exp(eta); enlarge it for the latter if needed. The exact normalized input on |z|<=r has the concrete bound

    Msrc(r)= exp(Rsrc)/|zeta_*| *
      [(1-t0+r)(|H0(a)|+(|zeta_*|+r|alpha|)|H3(a)|)
                       +(t0+r)exp(r|omega|)].             (4.8)

Thus source size has been reduced to its actual coefficients, original t, real tangent rates and fixed entire templates. No guessed positive state or numerical tau enters. This is an upper bound, with no assertion of favorable size or sign.

Reconstruct the proof of C095 an:source on this domain. The density norm is bounded by 2L_a sqrt(4pi) Msrc; the actual N,J and their derivatives are uniformly bounded by (4.5). Expanding the complete potential into normalized spherical harmonics gives the actual outgoing coefficient vectors. At fixed degree their regular solid-mode integrals are bounded by Csolid Msrc(l+1)^3 A^l/(2l+1)!!. For REAL rotations covariance follows from uniqueness. Holomorphy extends that finite-degree vector identity to complex rotations. At beta=i eta, the vector norm multiplier is sqrt(P_l(cosh(2eta))). The Laplace integral lower bound

    P_l(cosh(2eta))>=exp(2eta l)/(2pi sqrt(l+1))

then yields, after an explicit harmless enlargement of the polynomial exponent,

    |c_l(z)|<=Csrc Msrc(r)(l+1)^4
                          (A exp(-eta))^l/(2l+1)!!.       (4.9)

Csrc is the product of the actual density inverse, normal/area and regular-solid integral constants just specified. It is independent of z and l on the guarded domain. This step uses the entire actual inner analyticity, which was missing from the failed collar inference. It does not assume an analytic density norm or a bounded map from arbitrary L2 data into the strong output space. All outgoing angular degrees remain.

## 5. Current outer chart and strong output width

The outer meridian is still Phi_z(exp(plus/minus i theta)); it is not frozen to a sphere. Apply the radial inversion of section 2 at r=1 on a larger annulus than E_H_e. This supplies its actual radial/angular coordinates on that complex ellipse with removable poles. Equivalently define on the actual complex outer image

    R_B(x)=sqrt(x.x) on the branch near b,
    mu_B=x3/R_B,
    Theta_B=log max{|mu_B+sqrt(mu_B^2-1)|,
                    |mu_B-sqrt(mu_B^2-1)|}.

Theta_B is a bound, not a chosen holomorphic coordinate or a branch at the poles. Its two-root maximum is continuous and unambiguous. Record actual bounds b_-<=|R_B|, Theta_B<=Theta_max on |z|<=r and mu in E_H_e. The local outer radial inverse pays them from Phi_*+z psi and the same analytic margin; they are NOT deduced from real b-radii alone. The needed strict inequality is

    nu=eta+log(b_-/A)-Theta_max>0.                 (4.10)

The fixed compact of R_B is separated from zero. The full radial series read in an:radial-asymptotics gives

    |H_l(R_B)|<=C_H (2l-1)!! |R_B|^(-l-1),

with one C_H for all degrees (the finite low degrees are included). Also |Y_l0(mu_B)|<=sqrt((2l+1)/(4pi)) exp(Theta_max l). Combining these with (4.9) bounds the ACTUAL scattered field on the entire complex outer ellipse by

    Bsc=(Csrc C_H Msrc(r)/b_-)
          sum_(l>=0) (l+1)^4 exp(-nu l)/sqrt(4pi(2l+1)). (4.11)

The double-factorial ratio equals 1/(2l+1); the formula includes l=0 with (-1)!!=1. This sum converges precisely with the paid strict exponential margin. The resulting source expansion is a representation of the actual A-exterior field wherever used physically, because it agrees at large radius and unique continuation identifies it; B remains in that exterior. No opposing-solid evaluation has been used. Its analytic continuation for estimating a trace is not asserted to be an independent physical field inside a material.

The incident contribution is at most Msrc(r), so Bsup=Msrc(r)+Bsc. A bounded analytic function on E_H_e has normalized zonal coefficient bound

    |g_l|<=sqrt(4pi) [2/(1-exp(-H_e))] Bsup exp(-H_e l).

Proof: subtract the degree-(l-1) Chebyshev partial sum before pairing with Y_l0, and bound the full tail by a geometric series; for l=0 the same enlarged bound applies. Hence the actual full residual is holomorphic into Y_H and satisfies

    ||Rpred(z)||_YH<= B_Y,
    B_Y= sqrt(4pi) [2/(1-exp(-H_e))]
          [sum_(l>=0)(l+1)^(1/2)exp(-2(H_e-H)l)]^(1/2) Bsup.
                                                               (4.12)

This proves a complete norm estimate from the rotated PDE and current geometry. It does not infer spatial analyticity from H1 parameter analyticity. No angular cutoff or ordinary L2 replacement appears.

## 6. Actual finite Q3 estimate on the paid disk

Assuming the concrete guards (4.1),(4.2),(4.7),(4.10) and the real material margins hold on the chosen closed disk, every construction is holomorphic on a neighborhood after a strict inward choice of r. Cauchy's coefficient formula gives, for any real 0<=S<r,

    sup_(0<=s<=S)||Rpred'''(s)||_YH <=6 B_Y/(r-S)^3,
    sup_(0<=s<=S)||Q3(s)||_YH <=B_Y/(r-S)^3.         (4.13)

The derivative is exactly A003(3.9); no derivative of analytic iterates is being substituted for it. The source-specific Msrc and complete tail in (4.8)-(4.12) pay this bound whenever the guards are paid. At the old anchor R=R'=0, so the exact finite residual bound is

    ||Rpred(S)||_YH<=S^2||Q2||_YH+S^3 B_Y/(r-S)^3.  (4.14)

For the fixed real old K, ||K Q3||<=||K|| B_Y/(r-S)^3 is only an unsigned bound. The sharper signed base identities in A003 and the lead file are retained. They cannot be applied as if each term in (4.11) independently had a t0 factor. In particular (4.13) alone gives neither a real correction nor a useful bound after division by t0.

This pays a LOCAL bound on any disk already fitting the forward guards. The old C105 small complex neighborhood provides such bounds on its stated smaller widths. It is legitimate to take the distance from the unchanged actual anchor to the boundary of that known OPEN neighborhood, and divide by twice the predictor's full input norm, to obtain a positive disk lying in that neighborhood. This uses the proven domain and constant existence there; it neither produces numerical constants nor proves a disk outside its old sufficient scope. If the CFIE-specific guard has not been checked, use the precise old variational/propagation bound instead and do not report (4.7) as observed.

## 7. Attempted transfer past the frozen old coverage: first exact unpaid test

The old endpoint is tau_old=4t0. To reach beyond it the current linear predictor must be estimated at some S>3t0 and its complex derivative disk must satisfy r>S. Shrinking a convenience local disk or choosing a new earlier anchor cannot meet this comparison.

Here is an exact geometry/inverse test of this proposed ROTATION route that can be evaluated on the unchanged data, before any claim of useful output. Pick r>3t0 and fixed L0,L1,eta,H_e,H,A. Insert

    eps(r)=eps_*+r eps_v,
    Qmin=Q_*-r|q|, Qmax=Q_*+r|q|,
    B_rho(r)=b(|Q_*-a/b|+r|q|)
                 +b(Q_*+r|q|) qrad(eps_*+r eps_v)

into (4.1),(4.2) and specifically require

    L_a C_cfie Crot B_rho(r) <=1/2,               (4.15)

together with the outer exponential margin (4.10), the fixed source compact, and the actual real embedding/nesting margins. At minimum the inner bound must be checked with r just larger than 3t0; it cannot be replaced by the old graph bound for Phi(t0+r). Phi_*+r psi is a different actual geometry. The old graph's exact factorization only gives

    Phi_*+s psi-bw=(t0+s)W_Phi(t0)+s t0 W_Phi'(t0),
    Q_*+s q-qbar=(t0+s)W_Q(t0)+s t0 W_Q'(t0).       (4.16)

The second terms are genuine predictor curvature costs. Bounds for W and W' exist on the old compact but the read old statements provide no inequality comparing their combination at s>3t0 with the rotated inverse and outer margin in (4.15),(4.10). We have not found or evaluated such a bound and cannot declare those guards satisfied. The additional old parameter rates in (4.8) also carry no supplied favorable numerical value.

Even if (4.15) and (4.10) were paid beyond the old endpoint, a USEFUL full cubic source correction would still need, with its actual available source/geometry allowance B_allow,

    (S^3/t0) ||G^-1|| ||K Q3(S)|| < B_allow

jointly with the signed quadratic term, whole real high/low correction, actual flux and nonlinear reconstruction. A003(3.11) shows why the old second-order cancellation alone does not pay it. This record does not assert this isolated inequality is necessary for every successful continuation; it is an obligation of the present sufficient-bound attempt.

Thus the first unpaid arrow of THIS forward transfer is the actual frozen jet satisfying the guarded rotated predictor tube beyond 3t0, concretely (4.15) WITH the specified same-domain guards. No unknown full inverse is borrowed. The field bound is derived if those inequalities hold; their new-domain applicability has not been proved. Missing evidence is not a physical obstruction or nonexistence theorem.

## Prior comparison and reproducibility

Nearest priors are C095 an:cfie/an:source/an:trial and C105 Part III, plus the C111 collar lemma. The mechanism of rotation/covariance and the old local field bounds are OLD. The current contribution is the exact substitution of the frozen affine predictor, its fully specified third PDE derivative and source polynomial into those guards, and the identification of the unpaid new-domain inequality. There is no claim of firstness, a new carrying theorem, a new protected interval or a positive state increment.

Reproduce the radial inverse using its contraction and both symmetries, verify the explicit C2 composition bound, insert it into the full kernel perturbation inequality, and follow the coefficient-vector covariance and every term of (4.11)-(4.13). All constants are fixed or explicitly defined from physical input/operator geometry; none is a measured success or an invented anchor. No floating computation, public search, memory service, verifier, model descendant or formal build was used.
