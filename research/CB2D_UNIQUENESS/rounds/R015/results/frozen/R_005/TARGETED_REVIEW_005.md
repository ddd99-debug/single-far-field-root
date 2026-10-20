# R_005: late-source reconciliation and targeted MAIN003 reconstruction

Verdict: CHECKPOINT. Date: 2026-10-20 UTC. Same R identity, activation CB2D-R015-20261020T191423Z-96ce6c64, original problem cb2d/CB2D-R001-20261016 and hard end 2026-10-21T01:14:23Z. This is one participating nonauthor review of the NEW MAIN003 mathematics. R authored the predecessor R_001 interface; that shared dependency is not independently certified here. This is not a fresh terminal review, whole-general-branch acceptance or a round-ending action.

The complete MAIN003 proof is PERSONAL_CONFLUENCE_003.md, 27168 bytes, SHA256 1e9ddfab5eea34a88bc79ebca9c216ba2e36f8e866b940c2f6d64390464462e7. FIRST_REPORT_005 was frozen and observed by 2026-10-20T20:51:33Z, SHA256 eb2bfed636ac6f1d28dd2dc88c17346cd0e481888bd98c278e8c39b204d2e57d, before later feedback or any MAIN004 material. No MAIN004 proof, C003 numerical chain or R004 replay retry was used.

## 1. Exact delivery history and present source scope

The supplied R_004_REFERENCE_SUPPLY.json records delivery at 2026-10-20T20:28:59.866419Z. The two source identities are:

| File | Bytes | SHA256 |
|---|---:|---|
| R001_BOUNDARY_ORDER.md | 6134 | d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e |
| R001_ACTIVE_CELLS.md | 9601 | a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990 |

Both entries match the already fixed manifest, including ref ce7d35d53c1c7ead4963a728ad03423a3107dbb8, original paths and blob identities, and match the actual current local bytes. The receipt's already_present=false is consistent with the initial R004 lookup. The supplied ERRATA has already_present=true and also matches its fixed identity. INPUT_VERIFICATION_005.json records these machine checks. No external source path was read: paths in metadata identify historical sources and are not permission to access them.

The receipt says explicitly that delivery is not a reviewer read or new model message. FIRST_REPORT_004 was frozen at 20:28:52.6718025Z, before delivery. R004's later preservation guard detected the new files, stopped, and was followed by actual full reads recorded by 20:43:12Z. Those old artifacts remain unchanged. This stage read both actual proofs completely again. The current finding is prospective; it does not backdate a read or erase the initial absence. The receipt fixes the delivery time more precisely than R004's later detection time.

R001_GEOMETRY, FULL_SOURCE and ERRATA remain previously fully read dependencies at their recorded scopes. FULL_SOURCE supplies original source/radiation conventions; its separate radiation-Gram conclusions are not imported. ERRATA distinguishes historical missing-proof language from the current proof contents. Its tags do not establish correctness. The boundary-order proof is self-contained at the carrying level, so no unperformed read of its historical C033 source is claimed.

## 2. Dependency check: only P002 comparison-geometry coverage

For the boundary-order proof, put Y=x-y and w=s^2-|Y|^2. With H=int v^2 w, I=int |grad v|^2 w^2 and J=int (Y.grad v)^2 w, integration on the actual fluid side gives

\[
 I=4\int v(Y\cdot\nabla v)w,
 \qquad sH'=(n+2)H+I/2.
\]

The Rellich vector |grad v|^2 Y-2(Y.grad v)grad v has graph flux -(Y.nu)|grad v|^2. Multiplying by w^2 retains the bulk terms -4|Y|^2|grad v|^2w+8(Y.grad v)^2w. Thus

\[
 sI'=(n+2)I+8J+B,\qquad
 B=\int_{\partial O}(Y\cdot\nu)|\nabla v|^2w^2.
\]

The sign is positive after moving the graph flux. Since I^2<=16HJ, I/H is increasing when Y.nu>=0. The center y=A r^2 e_n has that property for the stated smooth graph and small r. The explicit displaced-radius comparison transfers the three-radius logarithmic convexity to successive centered radii with factor 1+CAr. Its dyadic product is finite. Hence the weighted mass has a finite-power lower bound, incompatible with an infinitely flat nonzero harmonic solution. The harmonic lift exp(kt)h in three dimensions preserves the smooth graph and its zero trace and proves the planar Helmholtz finite-order claim. No material-side solution was introduced.

The already reconstructed geometry argument uses this finite order only at actual accessible contacts. Its tangential-gap function has zero derivatives of every order along an accumulating open set; the leading harmonic polynomial would then have zero Cauchy data on its tangent line, impossible. An exposed common arc propagates along the connected original wall. A distinct same-data pair consequently has only transverse accessible intersections. Compactness and their local isolation make that set finite, without asserting finitely many hidden intersections or nonzero normals. The exposed arc graph gives the filled comparison hull; disjoint materials would glue the actual fields into a global incident plane plus an entire outgoing difference and force the nonzero plane to vanish on a wall. This proves the connected hull needed by the complete-cell argument.

The newly reread complete-cell proof then supplies precisely the required alternative. With no accessible vertices, the hull wall is a full original wall and the other material is strictly inside it. Otherwise Q_j=Omega intersect G_j contains every actual fluid piece inside the hull. Its own hidden wall is boundary; the other hidden wall is an interior curve, with no imposed zero. At an accessible transverse vertex the cell angle is pi-alpha in (0,pi). The complement of Q_j is connected because the original material meets the hull on an exposed arc. Jordan separation fills every simple polygon in each component, giving simple connectivity; the finite boundary graph gives finitely many Lipschitz Jordan components.

Each hidden common-fluid component is contained in both complete Q_j sets with its separate actual U_j. The restrictions have full zero trace, are H1_0, and solve the actual weak eigenproblem. Their two real phases are independent: a real linear dependence extends in the connected original fluid by unique continuation and contradicts the coefficient-one plane along distant transverse lines. All resonant kernels are retained. The hull source is the actual outer conormal on each exposed arc, with its vertex zeros; it is an intermediate Lipschitz hull, not a new admissible smooth material.

Finding: the supplied chain covers hypothetical distinct original same-data pairs by P002's two stated geometry classes. No proof gap was found at this carrying scope and no repair was supplied. It does not classify every arbitrary pair without the same-data hypothesis, identify hidden fields, or prove N2/X2 uniqueness. This dependency finding is separate from the new MAIN003 nested calculation below.

## 3. Full-kernel compatibility and reduced annular solution

Fix an arbitrary legal smooth strict nested pair closure(D) inside Omega. Let A=Omega minus closure(D), Gamma=boundary D, Sigma=boundary Omega, L=Delta+k^2. The annular outward normal is nu_Sigma on Sigma and -nu_D on Gamma. Let K be the full complex Dirichlet kernel and N psi=partial_nuSigma psi. For the actual t=U_D|Sigma, Green's identity with any psi in K gives

\[
 \int_\Sigma t\,\overline{N\psi}=0.
\tag{R5.1}
\]

Both functions vanish on Gamma, and psi vanishes on Sigma; no inner term is suppressed without its zero factor. Thus t lies in exactly X, the annihilator of all kernel conormals. X is not an arbitrary nonresonant trace space.

For f in X take a bounded H1 lift ell with zero inner trace and outer trace f. The form a(ell,psi) equals int_Sigma f conjugate(N psi), hence vanishes on all K. Solve a(u,phi)=-a(ell,phi) on the complete kernel complement with u having zero trace. The spectral construction is legitimate also for H^-1 forcing: in Dirichlet eigenvectors e_l with eigenvalues lambda_l, its H^-1-to-H1 bound is controlled by

\[
 C_A=\sup_{\lambda_l\ne k^2}
        {1+\lambda_l\over|\lambda_l-k^2|}<\infty.
\tag{R5.2}
\]

This follows from discreteness, the fixed nonzero complementary gap and the ratio tending to one at high frequency. The exact Poisson solution is ell+u-Pi_K ell. It has the prescribed two traces, satisfies L=0, and is perpendicular to K. A difference between two such solutions lies in K and is perpendicular to it, so uniqueness holds. This expands MAIN's stated spectral construction; it does not assert any bound uniform across geometry or invert the resonant kernel.

The weak outer conormal N_A f belongs to H^-1/2(Sigma). For f,g in X,

\[
 \int_\Sigma\bar f N_Ag=a(P_Ag,P_Af)
 =\int_\Sigma\overline{N_Af}\,g.
\tag{R5.3}
\]

Only this restricted Hermitian identity is needed. No extension of N_A to an unconstrained trace at resonance is assumed. All actual traces and the separated volume-test traces used below are smooth, so their displayed integrals also have their classical meaning.

## 4. Reconstructing the actual source and radiation balance

Let w_K=Pi_K(U_D|A). The exact decomposition is U_D|A=w_K+P_A t. Its outer derivative is Nw_K+N_A t. In the exterior of Omega, U_D-U_Omega is outgoing because the same original plane cancels; its trace is t and its normal derivative is Lambda_out t. Therefore

\[
 q_\Omega=Nw_K+D_A t,\qquad D_A=N_A-\Lambda_{out}.
\tag{R5.4}
\]

The zero extension of the actual U_Omega has source +q_Omega delta_Sigma, whereas L S q=-q delta_Sigma. Thus S_Sigma q_Omega=p inside Omega, including the chosen protected probe B. Consequently

\[
 p=Hw_K+S_\Sigma D_A t,
 \qquad
 \delta=\|(I-\Pi_H)S_\Sigma D_A t\|_{L^2(B)}^2.
\tag{R5.5}
\]

Here H=S_Sigma N, and Pi_H projects onto its complete finite-dimensional image. H injectivity follows from interior unique continuation, exterior outgoing zero-Dirichlet uniqueness, the layer jump and zero Cauchy data on the outer annular wall. A nonradiating kernel mode can have nonzero interior layer; it is retained rather than quotiented out. Finite-dimensional projection is justified at each fixed pair, not smoothly across a dimension change.

The Hermitian N_A term has real quadratic form. The complete outgoing flux is positive with the original two-dimensional normalization: for outgoing difference W, its far asymptotic has squared amplitude |R|^2/(8 pi k r), and Im(conjugate(W) partial_r W) integrates to ||R||^2/(8 pi). Hence

\[
 \Im\int_\Sigma\bar t D_A t
 =-\|F_D-F_\Omega\|_{L^2(S^1)}^2/(8\pi).
\tag{R5.6}
\]

This verifies the k cancellation and sign. It is a radiation balance and provides no contradiction when the difference is nonzero. Dropping the outgoing DtN drops the entire measured term. The source in (R5.4) is the actual q_Omega, not a finite representation coefficient.

## 5. Adjoint, volume forcing, and both original wall moments

Use a real complete kernel basis, h_j=H psi_j, and the orthogonal regular-mode projection P_N on B. Even if its finite-row matrix is singular, an all-column least-squares minimizer exists. For r_N=P_N(p-Ha_N), its normal equations and self-adjoint projection give

\[
 \langle h_j,r_N\rangle=0,\qquad
 \langle p,r_N\rangle=\|r_N\|^2=\delta_N,
 \quad \langle f,g\rangle=\int_B\bar f g.
\tag{R5.7}
\]

The incoming potential v_N=int_B conjugate(Phi(x,y)) r_N(x) dx satisfies

\[
 Lv_N=-1_Br_N.
\tag{R5.8}
\]

It is homogeneous and smooth only outside the source body, in particular near the two walls and on A because B lies strictly inside D. Fubini with the real conormals gives int_Sigma N psi_j v_N=0, so v_N|Sigma belongs to X. Complex linearity extends this to the entire kernel; neither real phase is discarded.

To verify the adjoint rather than assume a real DtN, let u be outgoing with boundary f and z incoming with boundary g. Green's Hermitian concomitant is conjugate(z) partial_nu u-u partial_nu conjugate(z). At a large circle, conjugate(z) and u are both outgoing, so their leading oscillatory derivatives cancel and the integrated remainder tends to zero. The inner orientation then yields Lambda_out^*=Lambda_in. Combined with (R5.3),

\[
 \delta_N=\int_\Sigma\overline{D_A t}\,v_N
 =\int_\Sigma\bar t\,\chi_N,
 \quad \chi_N=(N_A-\Lambda_{in})(v_N|_\Sigma).
\tag{R5.9}
\]

The first equality removes the full kernel term of (R5.4), and no other source term. Define z_N=P_A(v_N|Sigma), e_N=v_N|A-z_N. Incoming exterior uniqueness identifies the actual derivative of v_N on Sigma with Lambda_in(v_N|Sigma). Hence

\[
 Le_N=0\text{ on }A,\quad e_N|_\Sigma=0,\quad
 e_N|_\Gamma=v_N|_\Gamma,\quad
 \chi_N=-\partial_{\nu_\Sigma}e_N.
\tag{R5.10}
\]

The selected z_N is perpendicular to the full K, but e_N need not be; its kernel content has not been set to zero. Applying Green to conjugate(U_D),e_N gives the outer term int_Sigma conjugate(t) partial_nuSigma e_N. The inner term is +int_Gamma v_N conjugate(q_D), because the annular normal is -nu_D and U_D=0 there. Their sum is zero. Therefore the decisive exact identity is

\[
 \boxed{\delta_N
 =-\int_\Sigma\bar t\,\partial_{\nu_\Sigma}e_N
 =\int_\Gamma\overline{q_D}v_N
 =\int_\Sigma\overline{q_\Omega}v_N
 =\int_B\bar p\,r_N.}
\tag{R5.11}
\]

The last two equalities also follow separately from the two actual layer identities S_Gamma q_D=p and S_Sigma q_Omega=p on B. Thus their equality requires no common far field. For positive delta_N it implies a nonzero inner datum, not a vanishing inner term. All forcing remains in the volume potential; the annular Green identity is homogeneous only because its domain excludes B. No original field is continued physically through its material.

The only direct bound is a fixed-geometry trace functional bound, such as delta_N<=||t||_(H1/2)||chi_N||_(H^-1/2). Turning it into a measured far-field lower bound would require an actual controlled representation chi_N=B_Sigma^*g or other suitable estimate. MAIN does not claim or provide that representation. Its failed opposite-sign inference is correctly diagnosed.

## 6. Complete resonant mode diagnostic

For concentric disks with fixed physical k, set

\[
 f_m(r)=J_m(kr)Y_m(ka)-Y_m(kr)J_m(ka).
\]

The Wronskian J_mY_m'-J_m'Y_m=2/(pi x) gives f_m'(a)=-2/(pi a), including when J_m(ka)=0. Fourier projection of an arbitrary weak annular kernel member gives this radial function times a coefficient for each signed n, m=|n|. The boundary condition at b permits precisely Z={n:f_|n|(b)=0}. For |n|>kb the angular part alone exceeds k^2 times the mass; therefore no such kernel mode exists. Z is finite and contains every accidental angular resonance. For each n its radial eigenspace is one-dimensional by the inner boundary condition and ODE uniqueness; the signed n pair retains the two real sine/cosine modes.

The full outer conormal layer on the protected disk is

\[
 H[f_m e^{in\theta}]
 ={i\pi b\over2}H_m^{(1)}(kb)f_m'(b)J_m(kr)e^{in\theta}.
\tag{R5.12}
\]

The multiplier is nonzero: real positive arguments cannot be simultaneous zeros of J_m,Y_m, and f_m'(b) cannot vanish at a zero of f_m. If J_m(kb)=0 the outer source is nonradiating, but this interior coefficient is still nonzero. Thus the complete image consists of exactly the regular modes indexed by Z.

The coefficient-one original plane has c_n=i^|n| exp(-in alpha), every modulus one. With gamma_n=2 pi int_0^rho J_|n|(kr)^2 r dr, angular orthogonality and full Parseval give

\[
 \delta(a,b;\rho)=\sum_{n\notin Z}\gamma_n
 =\pi\rho^2-\sum_{n\in Z}\gamma_n>0.
\tag{R5.13}
\]

Each gamma_n is strictly positive and the complement of finite Z is infinite. There is no unweighted l2 incoming-atom claim. This is a standard disk calculation used to test the defect, not a new general exclusion.

Choose exact a=j_(1,1)/k and b0=j_(1,2)/k. Then +/-1 belong to Z. In a compact short interval around b0, only finitely many orders can resonate. For every one, f_m is nontrivial analytic and its zeros are isolated and simple. Shrinking the interval simultaneously avoids all zeros away from b0, including any accidental modes at b0. Therefore

\[
 \delta(a,b_0+t;\rho)=\pi\rho^2\quad(0<|t|<t_0),
 \qquad
 0<\delta(a,b_0;\rho)\le\pi\rho^2-2\gamma_1.
\tag{R5.14}
\]

The probe, original k,d, inner disk and positive geometric separations are fixed. The outer radius changes smoothly with bounded support and positive reach. The discontinuity is in the exact-kernel projection, not caused by degenerating geometry or a changing incident field.

## 7. Full physical response and all J/Y tails

From the actual zero Dirichlet value at R and the complete incoming plane,

\[
 U_R=\sum_n c_n\left[J_m(kr)-{J_m(kR)\over H_m^{(1)}(kR)}H_m^{(1)}(kr)\right]e^{in\theta},
 \quad q_{R,n}=-{2ic_n\over\pi R H_m^{(1)}(kR)}.
\tag{R5.15}
\]

The sign follows from J_mH_m'-J_m'H_m=2i/(pi x). Comparing the outgoing Hankel asymptotic with the original prefactor gives the complete far-field difference coefficients

\[
 R_n(a,b)=4i e^{-in\alpha}
 \left[{J_m(ka)\over H_m^{(1)}(ka)}-{J_m(kb)\over H_m^{(1)}(kb)}\right].
\tag{R5.16}
\]

Here is the tail reconstruction behind continuity. Fix 0<x_min<=x<=x_max and m>=1. The full J series gives

\[
 |J_m(x)|\le e^{x_{max}^2/4}(x/2)^m/m!.
\]

The exact integer Y series separates as

\[
 Y_m(x)={2\over\pi}\log(x/2)J_m(x)
 -{1\over\pi}\sum_{j=0}^{m-1}{(m-j-1)!\over j!}(x/2)^{2j-m}
 -{1\over\pi}\sum_{j=0}^\infty
 {(-1)^j[\psi(j+1)+\psi(m+j+1)]\over j!(m+j)!}(x/2)^{m+2j},
\]

where psi(l+1)=H_l-EulerGamma. Every term of the finite negative-power sum has the same sign. Its leading magnitude is A_m=(m-1)!(2/x)^m/pi. The other two complete terms have magnitude at most C(1+log(m+1))(x/2)^m/m!: use (m+j)!>=m!, H_(m+j)<=H_m+H_j, H_j<=j, and the convergent exponential sums in j. Their ratio to A_m tends uniformly to zero. Thus for all sufficiently large m,

\[
 |H_m^{(1)}(x)|\ge|Y_m(x)|\ge A_m/2,
 \quad
 |J_m(x)/H_m^{(1)}(x)|
 \le {C(x_{max}/2)^{2m}\over m!(m-1)!}.
\tag{R5.17}
\]

Finite orders have no real Hankel zero. The displayed majorant is summable, as is its square, and all signed modes are retained. Dominated convergence proves continuity of the entire actual L2 far-field response through b0. The actual source formula is also consistent with factorially decaying angular coefficients on compact positive radius intervals; no free source loading was substituted.

The response difference is nonzero for every b>a. If it vanished, actual exterior equality would make the inner obstacle field zero at r=b as well as r=a. For an integer |n|>kb its radial coefficient would be zero throughout the annulus by the energy inequality, then everywhere r>a by ODE uniqueness. This contradicts its fixed nonzero incoming coefficient c_n/2. This check uses the full plane and high modes, not a two-mode spectral assumption.

For MAIN's additional high-order mathematical volume datum r=c_nJ_n(kr)e^(in theta), n>kb, the complete incoming addition formula gives v(R,theta)=-(i/4)c_n gamma_n H_n^(2)(kR)e^(in theta). Its boundary pairing with the actual source is

\[
 2\pi R\,{2i\bar c_n\over\pi R H_n^{(2)}(kR)}
          {-ic_n\gamma_n H_n^{(2)}(kR)\over4}
 =\gamma_n>0.
\tag{R5.18}
\]

All other actual source modes vanish only in this integral by exact angular orthogonality. The body force Lv=-1_Br remains. This explicitly demonstrates the same nonzero moment on two walls with different actual data. The diagnostic refutes continuity of this exact-kernel objective and an opposite-sign moment argument; it does not refute a smooth augmented system or prove generic uniqueness.

## 8. Bounded allocation challenge and first unpaid arrow

The new MAIN equations merit one joint calculation only if it supplies information beyond their smoothness. In fixed ambient variables, a concrete object would be

    F(V,a)=(M(V)a, H_V a-p)

on a specified admissible geometry neighborhood with a fixed protected probe, complete near-resonant cluster and exact complement. Its linear action on a real shape control h and two-real-phase coefficient variation eta is

    D F[h,eta]=(DM[h]a+M eta, DH[h]a+H eta).

These are the elementary derivatives of the proposed joint equations, not a new reviewer existence theorem or an independently accepted extension of R_001. A coefficient-annihilating dual pair obeys M^*lambda+H^*v=0 in the real pairing. A joint step must then pay the actual shape contribution

    Re <lambda,DM[h]a> + Re <v,DH[h]a>

against the paired current residual. MAIN's inner-wall calculation says that DH and its adjoint cannot omit e_N or its original inner source. All complementary-field, metric, mass and both-phase terms must remain. Merely being differentiable supplies no range coverage, nonzero pairing, controlled inverse or nonlinear step. Nor does vanishing of finitely many such pairings suffice for an infinite-dimensional range conclusion.

The bounded challenge is therefore: provide a concrete joint range/cokernel computation with original-source content at a legitimate base, yielding either a real obstruction or a simultaneous step with a remainder in the same declared full output norms. Conditional GO for that new input; NO-GO for relabeling smoothness as solvability or asking again for universal positivity of a pairing already equal to delta_N. This is a non-leading allocation challenge, not an instruction to redirect P into a seed audit or a claim about the concurrently running MAIN004 calculation.

The first mathematical terminal arrow remains strict full-kernel separation for every distinct legal original pair, or one exact physically closed zero with all matching conditions and protected differentness. No U/B/N/P or general N2/X2/X0/M completion follows. The old radial exclusion and finite descent are neither repeated nor sharpened.

## 9. Evidence and reproducibility limits

No proof repair was needed for the supported MAIN003 identities and diagnostic. The computations above reconstruct supplied proof steps; no separate reviewer theorem is promoted. R004's probe-radius addendum remains author-only and is not used to prove any finding here. The optional future augmented formulation still depends on the shared R_001 author work and the required additional joint-source analysis.

The first combined display of MAIN003 was truncated; it was followed by a complete untruncated read before FIRST_REPORT_005. This was an output-size issue, not a mathematical or permission failure. MAIN003's own READ_FAILURE_003 is preserved author evidence about a missing radial-source path in its workspace; that path is not a premise of its new sections 3--5. R004's failed replay and input-change guard remain unchanged. No new mathematical numerical execution, replay, service action or whole-target verification is claimed. The only R005 code performs local source/hash checks and output freezing.

Reproduction requires the displayed annular Green identities, full spectral complement construction, complete integer Bessel series and Wronskians, plus the supplied geometry proofs at the exact scopes recorded above. READ_LEDGER_005 distinguishes complete reads, selected metadata and inherited same-identity context. The preservation check covers every one of the 70 preexisting result files, not only selected first reports. All new writes are *_005 artifacts under results/R015_R, and this stage leaves R015 active.
