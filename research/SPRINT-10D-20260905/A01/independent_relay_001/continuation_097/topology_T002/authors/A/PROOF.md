# Author A — proof of the scoped confocal/control obstruction

This is an author-side mathematical derivation for STATEMENT.md, not an accepted whole-target blueprint. No verifier was called. All domains below are actual finite domains. Fix the same k,d,p as the task.

## 1. Geometry, topology and source

After an orthogonal coordinate choice z=d.x, use the mapping in GEOMETRY_AND_EQUATIONS.md. D(f,t) is the linear image of the open unit ball by the positive diagonal matrix with entries f sqrt(t^2-1), f sqrt(t^2-1), ft. Thus its closure is a smooth ball, its boundary is connected and one-sided, and its own exterior is connected by radial escape. No topology theorem about an arbitrary comparison region is needed.

For a unit vector e with axial component mu, its support function is

    h_t(e)=f sqrt(t^2-1+mu^2).

Its t derivative is at least f. Hence h_b-h_a>=f(b-a), which says D(f,a) plus the open ball of radius f(b-a) is contained in D(f,b). This follows directly from the description of a compact convex body as the intersection of its supporting half-spaces. Therefore the distance between boundaries is at least f(b-a); the two positive axial poles realize equality. The axial point at f(a+b)/2 lies in D(f,b) and outside closure D(f,a). Both walls are distinct everywhere. In Q the gap is at least 1/k and both bodies are inside B_(10/k).

For each material the total field U=p+s satisfies Helmholtz on its entire connected own exterior, has zero trace on its entire real wall, and only s is outgoing. Here p=exp(ikz)=exp(ic xi eta), c=kf. Uniqueness of this physical problem implies axial symmetry: rotating a solution about d changes neither the material nor p, so the rotated scattered field is the same solution. Thus no actual m!=0 mode is being dropped in the confocal calculation. Section 7 retains them all after deformation.

Strict nesting gives the exact equivalence

    U_a|_(xi=b)=0  iff  f_(D(f,a))=f_(D(f,b)).               (1.1)

For necessity, the outgoing difference has zero full far field, so each outgoing spherical harmonic coefficient vanishes outside a containing ball; connected continuation gives equality on the whole exterior of D(f,b). Its wall trace is zero. For sufficiency, restrict U_a to that exterior: it has the correct source p, an outgoing remainder and the required complete zero wall, so exterior uniqueness identifies it with U_b. There is no assertion of a uniform small-residual equivalence.

## 2. Angular eigenfunctions and the convention check

The metric calculation gives

    h_xi^2=f^2(xi^2-eta^2)/(xi^2-1),
    h_eta^2=f^2(xi^2-eta^2)/(1-eta^2),
    h_phi^2=f^2(xi^2-1)(1-eta^2).

Using div(grad) in these orthogonal coordinates and multiplying Helmholtz by f^2(xi^2-eta^2) gives

    partial_xi[(xi^2-1)partial_xi U]
    + partial_eta[(1-eta^2)partial_eta U]
    + [(xi^2-eta^2)/((xi^2-1)(1-eta^2))] partial_phi^2 U
    + c^2(xi^2-eta^2)U=0.                                 (2.1)

These formulas were checked against the primary public reference NIST DLMF, paper_id=DLMF-Ch30, theorem_id=30.13.1 and 30.13.3–6, arXiv id=not applicable, https://dlmf.nist.gov/30.13. DLMF's focal parameter called c equals our f, and its gamma equals our c. Its separation constant lambda_DLMF equals lambda_here-c^2. In particular, its displayed large-n eigenvalue has a negative c^2/2 correction; our positive-potential operator has the opposite shifted convention. We do not apply its eigenvalue formula without that shift.

Define A_c on the axisymmetric subspace of L2(S^2), identified up to the factor 2pi with L2(-1,1), by

    A_c S = -[(1-eta^2)S']' + c^2 eta^2 S.                  (2.2)

Its domain is the regular spherical domain: no logarithmically singular endpoint solutions are admitted. For c=0 the normalized Legendre polynomials form a complete eigenbasis, eigenvalues n(n+1). Multiplication by c^2 eta^2 is a bounded self-adjoint nonnegative operator of norm at most c^2. The shifted inverse is compact: factor it through the compact inverse of A_0+L and a bounded Neumann inverse for L sufficiently large. The self-adjoint compact-resolvent spectral theorem and min-max therefore give a complete real orthonormal basis S_n and

    n(n+1) <= lambda_n(c) <= n(n+1)+c^2.                  (2.3)

Regularity follows either from the smooth spherical elliptic equation or directly from the regular-singular scalar equation. Near an endpoint the bounded regular solution has a convergent power series, whereas the second solution has a logarithm. In particular S_n and its eta derivatives are finite there.

Here is a direct uniqueness check preventing a hidden vanishing endpoint. If a regular solution S has S(-1)=0, integrate

    [(1-eta^2)S']'=(c^2 eta^2-lambda)S

from -1 to eta. Its left endpoint flux is zero. For eta in [-1,-1+epsilon], division by (1-eta^2) bounds |S'| by C times the supremum of |S| on that interval. Integrating once more and using S(-1)=0 bounds that supremum by C epsilon times itself. For small epsilon it is zero, and ordinary ODE uniqueness then gives S=0 everywhere. A nonzero S_n consequently satisfies S_n(-1)!=0 and S_n(1)!=0.

For two regular eigenfunctions of the same eigenvalue the quantity (1-eta^2)(S T'-S'T) is constant and zero at an endpoint. They are proportional by ordinary ODE uniqueness. Hence each eigenvalue in this axisymmetric angular problem is simple. This simplicity is proved for this particular angular operator; it is NOT an assumption of a simple three-dimensional shell eigenvalue. Choose the sign S_n(1)>0.

Completeness, bounded perturbation and endpoint regularity also imply continuous dependence of this normalized S_n and lambda_n on c>0. One explicit justification is the isolated spectral projection obtained by a resolvent contour, followed by normalization and the nonzero endpoint sign; elliptic regularity gives convergence of endpoint values. Alternatively the eigenvalue min-max bound and normalized ODE solutions give the same conclusion. The above bound, endpoint proof and continuity are reconstructed here; DLMF30.3/30.4 are only independent formula checks.

## 3. Every actual incident angular channel has an incoming component

For n>=0 put

    I_n(xi)=integral_(-1)^1 exp(ic xi eta) S_n(eta) d_eta.

Projection of (2.1) for the actual plane wave, with integration by parts in eta and regular zero endpoint flux, gives

    [P I_n']' + (c^2 xi^2-lambda_n)I_n=0,
    P(xi)=xi^2-1.                                        (3.1)

Two integrations by parts in the integral defining I_n show

    I_n(xi)= [S_n(1) exp(ic xi)-S_n(-1) exp(-ic xi)]/(ic xi)
                  +O(xi^-2).                            (3.2)

The same calculation after differentiating the integral gives the derivative asymptotic. Thus the incoming coefficient is

    B_n=-S_n(-1)/(ic),                                   (3.3)

which is nonzero for EVERY n. It is fixed by the coefficient-one original plane. There is no arbitrary phase, Green load, second incidence or tunable incoming datum in this statement.

This argument avoids relying on an unevaluated plane-wave expansion coefficient. It also explains exactly why an infinite incident tail remains present even at an interior resonance.

## 4. Outgoing radial normalization and the exact Wronskian

There is a unique solution H_n of (3.1) normalized by

    H_n(xi)=exp(ic xi)/xi+O(xi^-2),
    H_n'(xi)=ic exp(ic xi)/xi+O(xi^-2).                    (4.1)

For completeness, set Z=sqrt(P)H. Its equation is

    Z''+[c^2+Q_n(xi)]Z=0,
    Q_n=(c^2-lambda_n)/P+1/P^2.

Q_n is integrable near infinity. The Volterra equation

    Z(xi)=exp(ic xi)-integral_xi^infinity
             [sin(c(t-xi))/c] Q_n(t)Z(t) dt

has a unique solution on a sufficiently far tail by contraction. Its iterates, and their differentiated forms, yield Z=exp(ic xi)+O(xi^-1), Z'=ic exp(ic xi)+O(xi^-1). Continue the ordinary ODE to every xi>1. The conjugate solution has the opposite incoming asymptotic; their nonzero Wronskian proves that these are a basis. It also proves uniqueness of the normalized outgoing solution. The construction is continuous in c in compact positive intervals and at every fixed xi>1.

The real-coefficient equation conserves

    P Im(conj(H_n)H_n')=c>0.                             (4.2)

Consequently H_n(xi) has no zero on the real interval xi>1. This is the justification for every division by H_n(a) below, without nonresonance assumptions. The normalization is consistent with DLMF30.11.6–7, whose radial functions have a different nonzero normalization factor; those formulas are not needed to establish (4.1)–(4.2).

Let v_n be the projection of the actual U_a. The actual outgoing scattered part projected on the same spheroidal surfaces is outgoing in this ODE. To see the geometry explicitly, r=f sqrt(xi^2+eta^2-1)=f xi+O(xi^-1), and the direction's axial component equals eta+O(xi^-2). Substitution into the smooth full far-field expansion of s_a gives an exp(ic xi)/xi projection with no incoming component. Therefore v_n-I_n is a scalar multiple of H_n. The zero wall at a gives

    v_n(xi)=I_n(xi)-I_n(a)H_n(xi)/H_n(a).                 (4.3)

This formula is obtained by projection of the already existing physical field, so convergence of a guessed reconstructed field is not an assumption.

For solutions I_n,H_n, P(I_n H_n'-I_n'H_n) is constant. Equations (3.2)–(4.1) identify it as

    2ic B_n=-2S_n(-1).

Hence

    v_n'(a)=2S_n(-1)/[P(a)H_n(a)] != 0.                  (4.4)

## 5. Real compatibility, the full tail, and a positive obstruction

Let w_n be the REAL solution of

    [P w_n']'=(lambda_n-c^2 xi^2)w_n,
    w_n(a)=0, w_n'(a)=1.

From (4.4) and ODE uniqueness,

    v_n(xi)={2S_n(-1)/[P(a)H_n(a)]} w_n(xi).             (5.1)

Thus exact matching in this confocal family requires the infinite REAL compatibility system

    w_n(b;c,a)=0 for every n>=0.                         (5.2)

The complex multipliers in (5.1) are nonzero and are fixed by the actual source and outgoing response. Treating them as independently chosen phases would change the problem.

If lambda_n>c^2 b^2, w_n remains positive throughout (a,b]. Indeed it is positive initially. As long as it is positive, (P w_n')'>0, so P w_n'>=P(a), and it cannot reach a first later zero. Integration yields

    w_n(b)>=P(a) integral_a^b dt/P(t)>0.

Using (5.1) proves precisely (A1). Equivalently a hypothetical two-zero-wall v_n has the positive energy identity

    integral_a^b [P|v_n'|^2+(lambda_n-c^2 xi^2)|v_n|^2] d_xi=0,

forcing v_n=0 and contradicting (4.4). Both forms retain the actual incoming data. By (2.3) every n with n(n+1)>c^2 b^2 supplies an obstruction; there are infinitely many. No low-mode degeneracy, entire shell eigenspace, or success of any finite spectral tuning removes them.

There are no missing Cauchy data. The actual first-wall normal density is

    q_1(eta)=h_xi(a,eta)^-1 sum_n v_n'(a)S_n(eta).

At the second wall, the legally evaluated density of U_a is

    q_12(eta)=h_xi(b,eta)^-1 sum_n v_n'(b)S_n(eta).

The outward normals of both materials point toward increasing xi; the shell's outward normal at the inner wall points in the opposite direction. The series are the complete projections of a smooth actual field. q_12 is not identified with D(f,b)'s own physical density except under the hypothetical F=0, which has now been excluded. Adding m!=0 shell eigenfunctions would violate the actual exterior field's axial symmetry and its Cauchy data; these are not hidden free controls.

On Q, n=10 works uniformly since lambda_10>=110>100>=c^2 b^2. Its endpoint has a positive minimum m by continuity and nonvanishing; H_10 has a finite positive maximum M_H by continuity. Also

    integral_a^b dt/(t^2-1)>=integral_3^4 dt/(t^2-1)
                              =one-half log(6/5).

Thus |v_10(b)|>=gamma as defined in STATEMENT.md. Orthogonal projection in L2(-1,1), with the full 2pi azimuthal integral, gives (A2).

One can make this positive margin completely elementary, although very conservative. Reflection eta->-eta commutes with A_c; simplicity and continuous dependence from c=0 preserve the parity of the nth Legendre function. Hence S_10 is even. On Q, 110<=lambda_10<=114 and |c^2 eta^2-lambda_10|<=114. Let s=|S_10(-1)| and M(x)=sup_(-1<=eta<=x)|S_10(eta)| for -1<=x<=0. Integrating the angular equation as in Section 2 gives

    M(x)<=s+114 integral_(-1)^x M(t)/(1-t) dt
          <=s+114 integral_(-1)^x M(t)dt.

Gronwall gives M(0)<=s exp(114). Even parity and L2 normalization then give

    1<=sqrt(2) s exp(114),  so m>=exp(-114)/sqrt(2).

For H_10, the Volterra iterates in Section 4 give

    |sqrt(P(a))H_10(c,a)|
        <=exp[(1/c) integral_a^infinity |Q_10(t)|dt].

Indeed the nth ordered integral is bounded by the nth power of that integral divided by n!, and the source has modulus one. Since lambda_10-c^2<=110, c>=1 and P(t)>=3 for t>=2,

    |Q_10(t)| <=110/P(t)+1/P(t)^2 <=(331/3)/P(t),
    integral_2^infinity dt/P(t)=one-half log(3).

Therefore M_H<=3^(331/6)/sqrt(3)=3^(164/3). The two bounds prove (A0). This is an exact analytic inequality; no numerical special-function evaluation or finite angular truncation is involved.

## 6. An explicit finite set of real wall controls and geometry safety

For q=(c,a,b) in Q write X_j:S^2->Gamma_j for the ellipsoid parametrizations in STATEMENT.md. Use the 16 real orthonormal spherical harmonics of degrees 0 through 3 on each parameter sphere. Let t in R^32, with Euclidean norm |t|, and prescribe the stated h_1,h_2.

Take r_0=1/(8k). The principal radii of curvature of a prolate spheroid with semiaxes f sqrt(t^2-1),ft have minimum f(t^2-1)/t. This is at least 3/(2k) on these reference surfaces. The two-sided normal collars of width r_0 are therefore embedded and disjoint; the distance between the two reference walls is at least 1/k. The collar assertions can also be checked directly from the ellipsoid normals. All these constants concern the fixed compact box Q, not arbitrary smooth bodies.

Fix once for all a smooth real cutoff chi supported on (-1,1), equal to one at zero. In the collar of Gamma_j, with x=X_j(omega)+s nu_j(omega), define

    V_(q,t)(x)=chi(s/r_0) h_j(omega) nu_j(omega),

and set V=0 off the two collars. Set T_(q,t)=Id+V_(q,t). The map is the identity near the outer sphere Sigma_R, R=12/k. Define the exact finite geometric constants

    K=max_(q in Q,|t|=1) ||D V_(q,t)||_infinity,
    K_0=max_(q in Q,|t|=1) k||V_(q,t)||_infinity,
    delta_geom=min{1/(2K),1/(16K_0)}.

They are finite and positive, because the reference surfaces and explicit collar maps are smooth over compact Q and only finitely many harmonics are involved. They can be computed from these formulas; no numerical values are being invented. For |t|<=delta_geom, ||DV||<=1/2 and |V|<=r_0/2. T is a global smooth diffeomorphism: |T(x)-T(y)|>=|x-y|/2, and properness plus its identity outside a compact set gives surjectivity. The same is true along Id+sV, 0<=s<=1.

The deformed materials are T(D1),T(D2), and their walls are exactly the prescribed real normal graphs. The diffeomorphism carries strict nesting, topology and own exterior connectivity to the new pair. Their separation is at least 1/(2k). The image under T of the earlier witness remains a non-diagonal witness. Every deformed wall is part of the actual zero boundary condition; no connector, cap or extra material has been inserted.

## 7. A finite nonlinear estimate for the actual fields, with all modes

Let Omega_q=B_R\closure(D1), and X_q={u in H1(Omega_q):trace_(Gamma1)u=0}, with its H1 norm. On Sigma_R let Lambda_out be the exact outgoing DtN. Its spherical harmonic multipliers for every l>=0,-l<=m<=l are

    k h_l^(1)'(kR)/h_l^(1)(kR).

No angular truncation is taken. Put b_p=(partial_r-Lambda_out)p, using the original p on the whole outer sphere. The pulled-back ACTUAL total field u_t=U_(T(D1)) o T solves

    A_t u_t=ell_p,
    A_t(u,v)=integral_(Omega_q) [B_t grad(u).grad(conj(v))
                              -k^2 J_t u conj(v)]
                         -<Lambda_out trace(u),trace(v)>,
    ell_p(v)=<b_p,trace(v)>,
    J_t=det DT,   B_t=J_t DT^-1 DT^-T.                   (7.1)

The forcing is unchanged because T is the identity near Sigma_R. This formulation permits every nonaxisymmetric channel produced by real h_j. The affine b_p is indispensable and has not been dropped.

For clarity the exact fixed-domain inverse used here exists at every real k>0. The large-l multipliers of Lambda_out equal -(l+1)/R+O((l+1)^-1). Subtract the corresponding negative Laplace exterior DtN; their difference is compact from H^(1/2) to H^(-1/2). Adding a sufficiently large positive L2 shift gives a coercive volume form with the nonnegative Laplace boundary term. Compact volume and boundary perturbations therefore make A_0 Fredholm of index zero. A homogeneous kernel element extends as an outgoing Helmholtz field outside Sigma_R. The imaginary Green identity gives zero far field, since its outward flux is k||f||^2/(16pi^2), then the all-mode Rellich argument gives zero throughout the connected exterior. Thus the kernel is zero and the inverse is bounded. This reconstructs the fixed-geometry argument also present in staged C096 P3; it does not borrow C096's shared-wall obstruction.

Denote M_q=||A_0^-1||_(X_q*->X_q), C_(U,q)=||u_0||_(H1). Their suprema M,C_U over Q are finite. To justify this uniformity, smoothly identify these compactly varying ellipsoidal domains with local reference domains by maps equal to the identity near Sigma_R. The pulled-back operators vary in norm, and all are invertible by the previous paragraph. The inverse perturbation identity bounds inverses in a neighborhood of each q; finitely many such neighborhoods cover Q. The norms of the identifications and their inverses are uniformly bounded. The same reasoning, or u_0=A_0^-1 ell_p, bounds C_U. This is a compact-family estimate, not an assumed inverse through topology change or at an unproved off-diagonal zero.

Write epsilon=K|t|<=1/2. Elementary matrix estimates give

    |J_t-1|<=5 epsilon,
    ||B_t-I||<=25 epsilon.

Here is the full constant calculation, also for nonsymmetric DV. The singular values of DT lie in [1-epsilon,1+epsilon], and its determinant is positive by the path Id+sV. Hence

    |J_t-1|<=3epsilon+3epsilon^2+epsilon^3<=4.75epsilon,
    ||C||<=2,  ||C-I||<=2epsilon,  C=DT^-1,
    ||C C^T-I||<=||C-I||||C^T||+||C^T-I||<=6epsilon,
    ||B_t-I||<=|J_t-1|||C C^T||+||C C^T-I||
               <=4.75epsilon*4+6epsilon=25epsilon.

The displayed 5epsilon determinant bound is a harmless upward rounding, but the 25epsilon bound uses 4.75 before rounding. Consequently

    ||A_t-A_0||_(X_q->X_q*) <= C_A |t|,
    C_A=(25+5k^2)K.                                     (7.2)

If M C_A |t|<=1/2, the Neumann inverse identity yields

    ||u_t-u_0||_(H1) <= 2 M C_A C_U |t|.                (7.3)

This is a bound for a finite actual change, with the complete nonlinear coefficients J_t,B_t. It is not a first derivative formula.

Let C_tr be a uniform bound for the interior trace w->w o X_2 from H1(Omega_q) to L2(S^2). Its finiteness follows from the fixed positive collar r_0. An explicit conservative bound is

    C_tr^2 <= (2k^2/15) max{1/r_0,4r_0}.

To check it, the ellipsoid surface Jacobian relative to S^2 is f^2 sqrt((b^2-1)(b^2-eta^2))>=15/k^2. The collar volume Jacobian relative to surface area is at least 1/2 from the curvature bound and r_0. The elementary one-dimensional trace estimate

    |v(0)|^2 <= (1/r_0) integral_(-r_0)^(r_0)|v(s)|^2 ds
                       +4r_0 integral_(-r_0)^(r_0)|v'(s)|^2 ds

then gives the displayed bound after integration on Gamma2. The collar is entirely in the actual reference fluid Omega_q.

Since the same T maps both walls, the deformed matching residual pulled back to S^2 is F_t=u_t o X_2. Thus (7.3) gives

    ||F_t-F_0||_(L2(S^2)) <= 2 C_tr M C_A C_U |t|.       (7.4)

Together with (A2) this proves (A3) for the delta of STATEMENT.md. In particular every coefficient of F_t in a complete real spherical harmonic basis would have to have zero real and imaginary parts at a matched pair, whereas its full L2 norm is bounded away from zero. No finite-mode residual is substituted for F_t. The constants have not been numerically bounded, so this is not a decimal-radius validated numerical certificate.

## 8. Scope, failure point and reproduction

The chosen existence mechanism is refuted within the entire confocal family, and within the explicitly defined small real-control neighborhood of its compact box. Its first false arrow is: satisfying some shell resonances implies compatibility of the actual incoming plane across both walls. The incoming coefficients and the positive high-order equations contradict that arrow. This conclusion does not use shared walls, small objects, or a simple shell eigenvalue.

The first open arrow toward the original target is construction of an actual strictly nested original-plane matched pair outside the excluded family/neighborhood. Loss of separability beyond that neighborhood couples the channels; positivity of an isolated reference channel does not automatically survive an arbitrary deformation. Neither unrestricted SC nor unrestricted CB uniqueness follows.

Reproduction is analytic: check the coordinate metric; apply the angular min-max bound and endpoint integral argument; integrate the actual plane projection twice; compute the conserved Wronskian with the normalized outgoing solution; integrate the positive radial equation; then apply the exact pulled-back operator identity and stated matrix/trace inequalities. No floating scattering search, finite truncation, numerical root, formalization, nonauthor review or verifier request is part of this proof.

## Final scoped theorem

The statement proved here is exactly the finite-family and bounded-real-control theorem in STATEMENT.md, with its fixed original p and quantitative inequalities (A1)–(A3). Sections 1–5 prove the complete confocal exclusion; Sections 6–7 prove its stated nonlinear finite-control extension. The original CB/SC target statement in data/c018_topology/T002.md remains unchanged and unresolved. This role does not submit a whole-target blueprint.
