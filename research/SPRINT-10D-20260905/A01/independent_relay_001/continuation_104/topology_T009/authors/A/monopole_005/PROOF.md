# Late addendum 005: actual selected budgets and normalized monopole trace

AUTHOR A, same resumed C104 context. AUTHOR_RESEARCH / NOT_SUBMITTED. This is a scoped proof reconstruction, not an inherited acceptance, a new selected state or a continuation theorem. The complete old-section premises remain explicit dependencies.

## 1. Statement, actual state origin and quantifiers

Normalize k=1 and d=e3. Use spherical j_l,y_l,H_l=j_l+i y_l and P_l(1)=1. Let

 T=(-15+sqrt(160pi^2-375))/4,
 a=-pi+sqrt(pi^2+T), b=a+2pi, Qbar=a/b,
 phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
 h_l(y)=-i H_l(a)j_l(|y|)P_l(y3/|y|), l=0,3.

P0=1; the regular solid series defines each incident at the origin. Put
h_l,z(y)=exp(-iz)h_l(y+z e3) and D=partial_3-i. The physical source is

 g=(1-t)exp(i chi)(h_0,z+zeta h_3,z)+t p,
 p=exp(iy3), zeta=u+i/10, u in [2/25,9/100], chi in S1.

Fix ONCE the complete corrected C095 local-section data: the uniform twelve-derivative meridian neighborhood, compact modulus interval I containing Qbar, positive widths

 H_infinity=H_initial-8 delta0 > max_(Q in I)log(1/Q)+sigma_*, sigma_*>0,

the sufficiently large local-input radius L with its strict complex-embedding margin, the full real projected inverse and its Hilbert completion, the actual flux/normal reciprocal margins, and its corrected r=0,4 rotated estimates. All constants below may depend on these fixed old data. The required source files and exact theorem assumptions are listed in DEPENDENCY_SCOPE.md. No old verdict is a premise.

For each sufficiently small t>0, take ANY actual zero of the two coefficients of that SAME selected section applied to (1-t)q0(u,chi)+tp. Such zeros exist by the section's control-loop argument. The section first produces uncentered materials Ahat,Bhat. Let z be the actual third coordinate of the barycenter of Ahat, translate both materials by -z e3, and multiply the translated total field by exp(-iz). Denote the resulting centered exact state by S=(A,B,t,u,chi,z). It has the source displayed above, c1=c2=0, two complete zero walls, strict nesting, ball-like materials and connected exteriors. No continuous, differentiable or simple-root choice of (u,chi) as t varies is assumed.

For any such pair and entire incident f define the COMPLETE actual trace

 M_S f(theta)=[f+P_A(-f|boundary A)]((b+rho_B(theta))theta),

where rho_B is the real radial graph established below and P_A is the unique actual outgoing exterior Dirichlet solution. The norm in the statement is the full complex L2(S2,domega) norm. Uniformly equivalent physical L2(boundary B,dS) norms give the same conclusion. M_S is the A-response value trace on the outer wall; it is not a substitute definition of the task's outer-material normal residual. At an exact two-wall state its total field equals the outer-material total field outside B by outgoing uniqueness.

Claim. There are c>0 and t1>0, depending only on the fixed complete old budgets, such that every such selected state with 0<t<t1 obeys

                 ||M_S(h_0,z/zeta)||_L2 / t >= c.               (5.1)

This is an existential old-local source-specific lower bound. It does not supply a numerical c, a new attained region, a lower bound on the two compatibility coordinates alone, an inverse for legal-source correction, a signed crossing or either target t=1/2,1.

We prove also the requested kinematic facts: the centered walls have common-origin radial graphs with fixed positive analytic width, ||rho_A||_Cm+||rho_B||_Cm<=C_m t for every fixed m, and |z|<=Ct. Thus rho/t is precompact in C2. The complete axial spectral matrix of each actual state is I2, and every normalized graph limit is tangent to that full condition.

## 2. Reconstructing the actual O(t) budget from the selected iteration

C095 an:iteration starts at Phi^(0)=bw, Q^(0)=Qbar and the chosen entire g. The compact source cylinder bounds ||p-q0(u,chi)||_L by one constant, so its INITIAL complete residual satisfies e0<=Ct. This holds for every source parameter in the cylinder, before selecting the c=0 fiber.

In the notation of that proof, delta_n=delta0 2^(-n-1),
H_(n+1)=H_n-8delta_n, and

 e_n <= A_*^(-1)2^(-40n)(A_*e0)^(2^n),
 ||Phi_(n+1)-Phi_n||_(12,H_(n+1)) <= C delta_n^(-15)e_n,
 |Q_(n+1)-Q_n|+|d_n| <= C e_n.

A_* and delta0 are fixed before e0, uniformly on the source cylinder. Take A_*e0<1/2. Since
e_n<=e0 2^(-40n)(A_*e0)^(2^n-1), one directly obtains

 sum_n e_n <= e0/(1-2^(-40)),
 sum_n delta_n^(-15)e_n
       <= [2^15 delta0^(-15)/(1-2^(-25))] e0.           (5.2)

Restriction to the common final closed annulus decreases the sup norms. Sum the actual increments, not just a formal first step:

 ||Phi-bw||_(12,H_infinity)+|Q-Qbar| <= C t.           (5.3)

The retained annulus has fixed positive margins at BOTH |w|=1 and |w|=Q because H_infinity-max_I log(1/Q)>sigma_*. No analytic width is rescaled by t; no future steps consume it in this argument. The old iteration keeps all maps inside its fixed geometry and normal-multiplier neighborhoods. The outgoing field is the actual converged exterior solution. At a selected zero the FINAL control sum is exactly zero; intermediate added Q1,Q2 controls do not remain in the source.

These are estimates for this particular section's selected states, not an estimate for every arbitrary nearby exact solution. The sums (5.2) prove the asserted rate without any derivative of the selected section.

## 3. Meridian-to-sphere conversion, actual centering and a fixed analytic domain

For r=Q or 1 use the exact revolved embedding from C095:

 w_+=r exp(i theta), w_-=r exp(-i theta), mu=cos theta,
 M_r(mu)=[Phi(w_+)-Phi(w_-)]/(w_+-w_-),
 Z_r(mu)=[Phi(w_+)+Phi(w_-)]/2,
 X_r(omega)=(r M_r(mu)omega1,r M_r(mu)omega2,Z_r(mu)).    (5.4)

The diagonal divided difference uses Phi'. At Phi=bw this is br omega. The real symmetry of Phi makes the physical X_r real.

Choose fixed smaller complex angular neighborhoods using less than the fixed sigma_* margin. The symmetric expressions in (5.4) are holomorphic functions of mu through both poles. This can be seen directly by inserting the Laurent series of Phi: the symmetric sum of w^n and w^(-n) becomes a Chebyshev polynomial, and the divided difference becomes the corresponding polynomial of the second kind, for positive or negative n with their correct r powers. Their convergence is uniform on a smaller ellipse because both evaluation circles have a fixed annular margin. Equivalently the local divided difference is its convergent Taylor series in the two variables. Thus no division by sin theta at a pole is being assumed bounded.

From (5.3), evaluation on these fixed smaller domains and Cauchy estimates yield

 ||X_1-b id||_Cm + ||X_Q-a id||_Cm <= C_m t            (5.5)

for every fixed m. The inner term includes b(Q-Qbar) id. The same O(t) estimate holds in a fixed smaller holomorphic sphere neighborhood, with all finitely needed derivatives. The twelve-derivative norm already controls more than the real C3 derivatives needed here; positive remaining width gives any additional fixed derivative.

For completeness the conversion to radial graphs is geometric, not a change in the physical wall. For X close to R id, R=a or b, put
s(omega)=sqrt(X(omega).X(omega)), using the branch near R,
and F(omega)=X(omega)/s(omega).
For real omega, F maps S2 to S2 and is C1-close to the identity. In each fixed sphere chart its local inverse is obtained by solving xi=eta-[F(xi)-xi]; the derivative of the correction is uniformly <1/2 after reducing t0. These local inverses agree where they overlap by uniqueness. On the real sphere F is a local diffeomorphism, has degree one by the near-identity homotopy, and is therefore globally one-to-one: a local diffeomorphism on compact S2 is a covering, with one sheet here. Hence F is a diffeomorphism. The same contraction on finitely many smaller complex sphere charts supplies a holomorphic inverse on one fixed complex neighborhood. Constants are uniform for all selected states.

The actual radial graph is
rho(eta)=s(F^(-1)(eta))-R.
Equations (5.5), the chain rule and the inverse bound prove ||rho||_Cm<=C_m t and the fixed positive-width analytic O(t) bound. All radial lines meet each wall once, and the bounded enclosed materials are exactly their radial interiors. Axisymmetry, reality, positive radii and nesting are preserved.

First apply this to the uncentered inner wall a+rhohat_A. Its third volume moment and volume are

 moment3(Ahat)=(1/4) integral_S2 mu(a+rhohat_A)^4 domega,
 volume(Ahat)=(1/3) integral_S2 (a+rhohat_A)^3 domega.

The spherical zeroth-order moment is zero. The volume stays bounded below; rhohat_A=O(t) implies |z|=|moment3/volume|<=Ct. Axisymmetry sets the other barycenter coordinates to zero. Translate BOTH embeddings by -z e3 and repeat the SAME radial conversion. This changes (5.5) by O(t) and retains all its fixed margins. We have proved for the actual centered common-origin graphs

 ||rho_A||_Cm+||rho_B||_Cm<=C_m t, |z|<=Ct.           (5.6)

The synchronized source is exactly exp(-iz)q0(y+z e3); the plane remains p because exp(-iz)p(y+z e3)=p(y). There is no approximation in this source recovery.

The exact centered moment is integral mu(a+rho_A)^4 domega=0. Expanding its polynomial gives
integral mu rho_A domega=O(t^2).
Consequently, for a C2 normalized limit rho_A/t -> h_A,

                       integral mu h_A domega=0.              (5.7)

This is the true barycenter condition, not deletion of degree1 by a coordinate convention.

## 4. Compactness and source parameter convergence

Bound (5.6) with m=3 gives uniformly bounded C3 norms of rho_i/t on the compact sphere. The functions and derivatives through order2 are equicontinuous and bounded on a finite chart cover. Arzela--Ascoli and the compatibility of the chart derivatives give a subsequence converging in C2 to real axisymmetric h_A,h_B. The bound on z/t gives a convergent subsequence z/t -> Z in R. Passing further,

 u_n -> u_* in [2/25,9/100],
 zeta_n -> zeta_*=u_*+i/10 !=0,
 exp(i chi_n) -> exp(i chi_*) in S1.                         (5.8)

There is no need to choose bounded real representatives of the phases or to bound (u_n-u_*)/t_n or (chi_n-chi_*)/t_n. The exact identity M0 h_l=0 for l=0,3 will eliminate parameter-only seed variations before division by t. This is essential: replacing compact parameter convergence by a falsely assumed O(t) parameter rate is not allowed.

## 5. Complete actual forward Taylor map, with all geometry factors

Write X_A(omega)=(a+rho_A(omega))omega and X_B(theta)=(b+rho_B(theta))theta. Let
T_A=1/2 I+K_A-i V_A on the complete L2(S2) space, and let K_(B,A) be the separated combined potential D_A-iS_A evaluated at X_B. Its pulled source factors are exactly

 N_A=r_A^2 omega-r_A grad_S r_A,
 J_A=sqrt(N_A.N_A),
 G(x,y)=exp(i sqrt((x-y).(x-y)))/(4pi sqrt((x-y).(x-y))).

The single-layer kernel uses G J_A and the double-layer kernel uses N_A.grad_y G. Thus normals, area and actual observation points have not been frozen. The full physical value trace is

 M_rho f=f o X_B-K_(B,A)(rho) T_A(rho_A)^(-1)(f o X_A).    (5.9)

For the complex C2 graph neighborhood of the inner sphere, the exact kernel estimates of C095 an:cfie give
||T_A-T_a||_(L2->L2)<=C||rho_A||_C2.
Indeed squared chord distances stay in one fixed square-root branch, and the normal numerator has the second-order cancellation N(omega).dX_omega=0. The remaining kernels are bounded by C/dist; their two integrals are finite. Cutting off a strip at distance eta incurs O(eta) operator error uniformly on the smaller complex graph ball. The cut-off kernels are holomorphic, and hence the full operator is norm-holomorphic.

At the seed its eigenvalues on ALL spherical harmonics are
tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)].
They are nonzero by the real radial Wronskian and ODE uniqueness; the complete large-order expansions give tau_l->1/2. Thus T_a has a bounded inverse on the whole L2 space. Its Neumann perturbation gives a uniformly bounded holomorphic inverse on a fixed graph ball. This is an exterior inverse, so the shell resonance does not obstruct it.

The source and observation walls have a fixed positive separation. Every kernel in K_(B,A), and its graph derivatives, is then bounded and holomorphic, including the source N_A,J_A. The entire incidents h_l,z and p have uniformly bounded derivatives on the required fixed complex spatial compact for small complex z. Their composition with X_A,X_B is holomorphic in the graph variables. Therefore (5.9) is a bounded holomorphic map into the WHOLE complex L2(S2) space, uniformly for these incidents and for the compact source coefficients (5.8).

A fixed complex parameter ball gives a quadratic Taylor remainder. One elementary derivation restricts to the complex line in the normalized direction (rho,z), applies the Cauchy coefficient estimate on a fixed-radius disk, and sums terms of degree>=2. Hence, for l=0,3,

 M_rho h_l,z
   = M0 h_l + L_l[rho] + z M0 D h_l + R_l,
 ||R_l||_L2 <= C (||rho_A||_C2+||rho_B||_C2+|z|)^2.   (5.10)

The same formula for p gives M_rho p=M0p+O(||rho||_C2).
All constants use one fixed neighborhood. With (5.6), the remainder divided by t is O(t). No angular cutoff or old factorial tail constants are used in (5.9)--(5.10).

To identify the derivative L_l, the actual seed total field for incident h_l is phi_l P_l. Its inner normal is alpha_l=-a^(-2)P_l and its outer normal is beta_l=phi_l'(b)P_l. Differentiating the true pulled inner zero trace gives Eulerian outgoing boundary value -alpha_l rho_A. The outer evaluation contributes beta_l rho_B. Thus

 L_l[k]=-E(alpha_l k_A)+beta_l k_B,
 E(P_n)=E_n P_n, E_n=H_n(b)/H_n(a).                    (5.11)

This is the complete outgoing transfer. The derivation differentiates the exterior solution in fluid collars using (5.9); it does not evaluate a perturbed scattered field inside its material. At a seed zero, tangential reparametrization contributes the tangential derivative of the zero trace and hence vanishes. If one uses unitary physical-surface L2 pullback, the extra derivative of sqrt(J_B) also multiplies M0h_l=0. Neither observation alters (5.10).

## 6. The synchronized translation identity and real all-degree restriction

Material translation by +s e3 combined with the field exp(is)phi_0(y-s e3) preserves both zero walls. Its incident is h_0,-s, whose derivative is -D h0. Differentiating the complete trace gives

                    L_0[(mu,mu)] = M0 D h0.             (5.12)

Thus the sign is PLUS, agreeing with the corrected full-wall convention L=-E(alpha h_A)+beta h_B. The -i h0 term in D is retained; its M0 trace happens to vanish.

Suppose (5.1) fails along actual selected states with t_n->0, so
||M_(rho_n)(h_0,z_n/zeta_n)||/t_n ->0.
The factors zeta_n are bounded and bounded away from zero. Complex linearity of M and (5.10), followed by (5.6)--(5.8), give

 0=L_0[h]+Z M0D h0=L_0[k], k=h+Z(mu,mu).             (5.13)

All k_i are real. Since alpha0=-a^(-2), beta0=-(ab)^(-1), the imaginary part of each Legendre coefficient of (5.13) says
-alpha0 Im(E_n)(k_A)_n=0.

The complete seed statement proved in C103 PROOF, Lemma1, is phi_n(b)=0 exactly for n=0,3; no other angular degrees occur in the axial kernel. Moreover
Im(E_n)=-phi_n(b)/|H_n(a)|^2.
The finite degrees 1,2,4,5,6 are excluded by the exact reduced recurrence polynomials printed in that proof; ALL n>=7 are excluded by
integral_a^b [r^2|f'|^2+(n(n+1)-r^2)|f|^2]dr>0
for a nonzero radial Dirichlet solution, using b<7. These are full-source proof statements, not a finite-mode assertion or inherited verdict.

It follows coefficientwise in the complete real L2 expansion that k_A has support ONLY 0,3. Equation (5.13) then gives k_B=(b/a)E k_A, so

 k_A=x0+x3 P3, k_B=x0+(b E3/a)x3 P3.                 (5.14)

Here E0=a/b and E3 is real and nonzero. No original wall was assumed to have finite harmonic support: the support of its normalized subsequential LIMIT is a consequence of the hypothesized vanishing physical response.

By (5.7), h_A has zero degree1 coefficient; k_A=h_A+Z P1 has degree1 coefficient Z. Equation (5.14) forces Z=0. Hence k=h and (5.14) holds for h itself.

## 7. Actual complete spectral restriction, with true mass and frame

For every positive-t selected state the total field is axisymmetric by outgoing uniqueness. Its real and imaginary parts are real shell eigenfunctions at eigenvalue1. They are linearly independent. Otherwise a fixed phase rotation of U is real on the shell. Its imaginary part solves the real Helmholtz equation and vanishes on an open set, so unique continuation makes it vanish throughout the connected exterior of A. But there
U(y)=t exp(iy3)+O(1/|y|).
The translated finite regular modes and the outgoing field each have the stated decay for the fixed state. Along (R,0,s) with R->infinity, choose s=0 and s=pi/2; the two limits cannot have one real phase when t>0. No estimate uniform after division by t is being used.

At the seed the COMPLETE axial eigenspace has dimension two, with real basis phi0 and phi3P3. A radial shell diffeomorphism
Psi_rho(r omega)=[r+eta_A(r)rho_A(omega)+eta_B(r)rho_B(omega)]omega
uses fixed smooth interpolation cutoffs taking the appropriate values at a,b. It is C2-close to the identity. On the fixed axial H0^1 shell space the actual forms are

 a_rho(v,w)=integral grad v . [J D(Psi)^(-1)D(Psi)^(-T)] grad w,
 b_rho(v,w)=integral J v w, J=det D(Psi).

Their coefficients are analytic in the small graph and uniformly elliptic. The compact generalized operator a_rho^(-1)b_rho is analytic by a Neumann inverse; compactness follows from the fixed-shell H0^1 to L2 embedding. A contour around the isolated complete seed eigenvalue1 gives a rank-two axial projection. Project a fixed real basis, then apply the positive inverse square root of its ACTUAL b_rho Gram matrix. This constructs a real mass-orthonormal frame; its energy matrix is H(rho). Because the two independent real fields already give two eigenvectors at1, the entire nearby axial cluster is exactly H(rho)=I2. No assertion pins the six nonaxial seed directions at1.

Differentiating at the seed, frame derivatives cancel between a' and b' because the seed equation is a=b on its eigenspace. Integration by parts with the actual shell normals gives, in the unnormalized real seed basis,

 D_ij[h]=integral_(r=a) h_A alpha_i alpha_j dS
                  -integral_(r=b) h_B beta_i beta_j dS.     (5.15)

The inner shell normal is minus the material-outward normal. The unnormalized matrix is a fixed positive-Gram congruence of H'(0); hence its vanishing is equivalent to H'(0)=0. No mass or normalization derivative is omitted. Analytic dependence gives
H(rho_n)=I+H'(0)[rho_n]+O(||rho_n||_C2^2).
Since H(rho_n)=I exactly, division by t_n proves D[h]=0, even though the selected parameter roots need not form a differentiable curve.

The outer normals are beta0=-(ab)^(-1) and beta3=-(b^2 E3)^(-1)P3. Substitute (5.14) with Z=0 into (5.15). Oddness gives integral P3^3=0; the full diagonal33 equation is

 0=D33[h]=(4pi/7)[1/a^2-1/(b^2 E3^2)]x0.           (5.16)

The factor is nonzero. In exact seed notation
E3=(a/b)^4(15-6b^2)/(15-6a^2).
The bounds 0<a<5/6 and 6<b<7 yield

 |E3|/(a/b) < (5/36)^3 (279*6/65)=775/11232<1.

Thus x0=0. The mixed03 condition vanishes for the paired P3 displacement because its two terms are
(4pi/7)x3/a^2 and (4pi/7)(bE3/a)x3/(abE3).
The 00 condition vanishes as well. The requested full spectral restriction therefore leaves precisely the paired P3 direction at this stage.

## 8. Actual source equation and the nonzero degree-7 functional

The exact zero-control equation for each member of the sequence is

 (1-t_n)exp(i chi_n)
    [M_(rho_n)h_0,z_n+zeta_n M_(rho_n)h_3,z_n]
       +t_n M_(rho_n)p=0.                            (5.17)

The round map M0 annihilates h0 and h3 separately. Divide (5.17) by t_n exp(i chi_n), apply (5.10), and use (5.13), Z=0 and compact parameter convergence:

                zeta_* L_3[h]+exp(-i chi_*) M0p=0.     (5.18)

There are no omitted derivatives of source parameters: the undivided seed traces were exactly zero for every n. All source evaluations, including synchronized translation, were already expanded in (5.10).

For h_A=x3P3 and h_B=(bE3/a)x3P3, both products in (5.11) for l=3 are multiples of P3^2. Their degree is at most6, and the COMPLETE round outgoing transfer E preserves each degree. Thus L_3[h] has degree at most6. In fact even a retained constant x0 would only add degree3, so the spectral removal of x0 is a checked necessary restriction, not an indispensable premise of the final degree-7 contradiction.

The complete plane expansion has the degree-n coefficient
(2n+1)i^n[j_n(b)-E_n j_n(a)]
 =(2n+1)i^(n+1)phi_n(b)/H_n(a)
in M0p. In particular the degree7 coefficient is

                       15 i^8 phi7(b)/H7(a) !=0.       (5.19)

H7(a) is nonzero by the real Wronskian. If phi7(b)=0, its nonzero radial solution, with phi7'(a)=-a^(-2), would obey
0=integral_a^b [r^2|phi7'|^2+(56-r^2)|phi7|^2]dr>0,
because b<7. This is impossible. The degree7 coefficient is a continuous linear functional on the full L2 trace. Applying just that necessary functional to the COMPLETE equality (5.18) contradicts (5.19). No ignored higher coefficients or finite forward solve are involved.

The contradiction proves (5.1). Formally, if no uniform positive c and sufficiently small t1 existed, choose selected states with 0<t_n<1/n and ratio<1/n. The compactness and the argument above apply, which is impossible.

## 9. Scope, comparison, first open arrow and reproducibility

The previous 004 test correctly left the scaled actual monopole response undetermined. The root's new proposed test plus this budget/geometry/Taylor reconstruction determine that its COMPLETE physical value trace is not o(t) on the old selected set. This new lower bound is not the earlier source-rigidity statement and does not infer a post-high bound merely from finite-column independence.

In the notation of 004, H0=exp(i chi)h_0,z. Its particular legal real source rates produced f=g/t-(u^2+v^2)H0/(t u zeta). Since M_S g=0 and M_S is complex linear, the actual fixed-geometry source trace of this combination obeys
 ||M_S f|| = [(u^2+v^2)/u] ||M_S(h_0,z/zeta)||/t
            >= [(u^2+v^2)/u]c.
The compact old positive-u interval makes the last factor uniformly positive. This is a consequence about the specific permitted combination's full physical source trace; it does not assign an independently adjustable monopole load or already bound its response after the complete high solve.

This proof by itself does not identify which of the two complete compatibility rows survives, or give a lower bound on either row or their norm. Passing from the physical trace to the centered augmented wall/core response requires the separate complete response-to-trace estimate, with recovered center rate and weighted constant row; that step is assigned to B and is not silently imported here. The trace lower bound alone does not decide cancellation by every other legal source combination.

Within the explicitly scoped trace statement, no further unproved step is identified in this author reconstruction. Its old-section existence/inverse/certificate hypotheses remain carrying dependencies, not newly certified claims. No independent reviewer or verification service has been called.

For the original joint target the first open arrow remains: construct a legal-source correction satisfying both complete compatibility rows, with effective nonlinear analytic and geometry control on an attained region beyond the old section. Nonvanishing of one determined physical remainder is not that construction and is not an impossibility theorem for the target.

Reproduce this argument by reading the exact sources and extents in READ_INDEX.json; check (5.2), the explicit graph maps (5.4), the full CFIE formula (5.9), the corrected plus sign (5.12), the complete seed spectrum and energy identity, and the true mass-form calculation (5.15). No numerical computation or new mathematical executable is used. All old and new drafts are preserved, with new records and checksums confined to this late-addendum directory.
