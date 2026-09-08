Run_id: 20260908T201909Z_a46c7ae89167. Statement: # A curved, non-axisymmetric complex Dirichlet cell with exact phase circulation

Status: complete auxiliary analytic candidate; not yet independently native verified. This statement is not an exterior scattering construction.

For every fixed k>0 and every fixed unit vector d in R^3, there are a number epsilon_0>0 and, for every 0<epsilon<epsilon_0, a bounded connected domain Omega_epsilon and a complex function W_epsilon with the following properties.

1. Omega_epsilon has a connected real-analytic boundary, is diffeomorphic to a solid torus, and has connected exterior. It is invariant under a rotation of order three, but is not invariant under all rotations about any line.
2. W_epsilon is smooth on the closed domain, analytic in the interior, solves (Delta+k^2)W_epsilon=0 there, is zero on the whole boundary, and is nowhere zero in the interior. Its normal derivative is nowhere zero on the whole boundary.
3. k^2 is an isolated Dirichlet eigenvalue of exact real multiplicity two. It is the second and third eigenvalue, with multiplicity counted, and its real eigenspace is spanned by Re W_epsilon and Im W_epsilon. Under the indicated order-three rotation R_epsilon, W_epsilon(R_epsilon x)=exp(2 pi i/3) W_epsilon(x).
4. There is a smooth core loop gamma_epsilon in Omega_epsilon with integral_gamma Im(dW_epsilon/W_epsilon)=2 pi. The entire phase-period group is 2 pi Z. Along a longitudinal boundary loop, the nowhere-zero normal derivative also has winding number one. In particular the phase cannot have a continuous real lift.
5. With J_epsilon=Im(conjugate(W_epsilon) grad W_epsilon), its zero extension is a continuous, compactly supported distributionally divergence-free vector field. It has zero integral and zero total signed flux through every affine plane. J_epsilon dot d takes both strict signs on nonempty open subsets. For all but at most countably many transverse levels in the projection of Omega_epsilon onto d, both signs occur on that planar slice.
6. Let X be the infinitesimal generator of rotation about any line, with a unit angular-speed convention. For no complex constant c does XW_epsilon=cW_epsilon hold on a nonempty open subset of Omega_epsilon. No assertion of infinitely many azimuthal Fourier modes is made.

An explicit unscaled family used in the proof is

    T_epsilon = {(r cos phi,r sin phi,z):
                  (r-R-epsilon cos(3 phi))^2+z^2<1},

where R is fixed by a positive spectral gap of the unit planar disk, and epsilon is sufficiently small and positive. Rotation and uniform scaling put its eigenvalue at the prescribed k^2 and its current reversal along d.

This is an exact countertest to deriving impossibility from the bounded-cell Helmholtz equation, whole smooth zero boundary, nonzero normal derivative, phase circulation, current conservation, and lack of continuous rotational symmetry alone. It does not realize W_epsilon as exp(ik x dot d) plus an outgoing field on a connected physical exterior. No global continuation, complete coefficient-one incident normalization, or equal-far-field pair is asserted. The original Goal remains unresolved.
. Proof:
# Complete proof of the C3 auxiliary cell construction

The statement is STATEMENT.md in this directory. All symbols in this proof refer to the auxiliary interior Dirichlet problem until the final scope paragraph. No previous native verdict is a premise.

## 1. Functional-analytic inputs and conventions

We use the Dirichlet Laplacian on a bounded smooth domain as the self-adjoint operator associated with the energy form on H_0^1. Its inverse after adding 1 is compact on L^2: existence and the H^1 bound follow from the coercive form argument, and compactness follows from the compact embedding of H_0^1 into L^2. The spectral theorem for compact self-adjoint operators therefore gives a complete eigenbasis and the usual min-max characterization, including multiplicities. A connected domain has a simple positive ground eigenfunction. One direct justification is to minimize the Rayleigh quotient, replace a real minimizer by its absolute value, apply interior regularity and the strong minimum principle to obtain strict positivity, and then observe that the absolute value of every ground eigenfunction is also a minimizer. If a real ground eigenfunction changed sign, continuity would give an interior zero of its absolute value, contradicting that strict positivity. Two independent real ground eigenfunctions would have a nonzero real combination L^2-orthogonal to the positive one; such a combination must change sign. This proves simplicity. The same argument applies to the smooth bounded real potentials used below.

The standard scalar maximum principle and Hopf boundary lemma are used only for a real positive ground state, not for a complex function. For a positive eigenfunction v of -Delta+V, choose M>=max{0,sup(V-lambda)}. It satisfies (Delta-M)v=(V-lambda-M)v<=0. The strong minimum principle for this operator and the interior tangent-ball Hopf lemma apply. Thus its outward normal derivative at a smooth zero boundary is strictly negative. The Hopf lemma here can be proved by comparing v in an interior tangent annulus with a small multiple of exp(-A|x-x_c|^2)-exp(-A a^2): for A sufficiently large its (Delta-M) image is positive in the annulus; the weak minimum principle gives the comparison and differentiation at the tangent point gives the strictly negative outward derivative.

We also use ordinary smooth Dirichlet elliptic regularity. On a fixed bounded smooth domain Q and for the Laplacian it gives, for each integer s>=0,

    ||v||_{H^{s+2}(Q)} <= C_s (||Delta v||_{H^s(Q)}+||v||_{L^2(Q)}),   (1.1)

for v in H_0^1 with the displayed right side finite. The same smoothness conclusion applies to smooth strongly elliptic operators with smooth lower-order terms. These are the usual boundary estimates, not interior estimates substituted at a moving boundary. A primary-source localization is Showalter, Hilbert Space Methods for Partial Differential Equations, Chapter III, Theorems 6.4 and 6.5, printed pp. 82–83; the source-access record and exact application boundary are in SOURCE_AUDIT.md. Uniform estimates for the particular perturbation below are additionally obtained by absorbing a small coefficient perturbation into (1.1), rather than being assumed from an unspecified varying-domain theorem.

The interior analyticity of all Helmholtz eigenfunctions follows by lifting W(x) to exp(s sqrt(lambda))W(x), which is harmonic in four variables, and applying the local harmonic power-series theorem. We do not require analytic continuation across the boundary for any assertion of this candidate.

## 2. An explicitly isolated double eigenvalue on the undeformed torus

Let B be the unit disk in R^2. Let mu_1<mu_2 be its first and second Dirichlet eigenvalues, with multiplicity counted, and put gamma=mu_2-mu_1>0. Positivity of gamma follows from the ground-state simplicity in section 1. Set

    R=1+max{3,2/sqrt(gamma)}.

Thus R>=4 and (R-1)^(-2)<=gamma/4. Define

    Q={(r,z):(r-R)^2+z^2<1},
    T_0={(r cos phi,r sin phi,z):(r,z) in Q}.

The variable r is bounded below by R-1>0. Angular Fourier decomposition of H_0^1(T_0) and L^2(T_0) is exact because T_0 is invariant under all z-axis rotations. On the mode q(r,z) exp(i m phi), the negative Laplacian is

    A_m q=-q_rr-r^(-1)q_r-q_zz+m^2 r^(-2)q

on L^2(Q,r dr dz), with zero Dirichlet boundary. The unitary transformation v=sqrt(r)q changes it to

    H_m v=-v_rr-v_zz+(m^2-1/4)r^(-2)v                         (2.1)

on ordinary L^2(Q). This identity follows by differentiating q=r^(-1/2)v twice, and it applies at the form level by density. In particular H_m=H_{-m}. Let lambda_{m,n} be its n-th eigenvalue, using |m| if needed.

Pointwise comparison of the potentials and the min-max principle give

    lambda_{1,1}-lambda_{0,1} >= (R+1)^(-2)>0,                 (2.2)
    lambda_{m,1} >= lambda_{1,1}+(m^2-1)/(R+1)^2  (|m|>=2),   (2.3)
    lambda_{0,2} >= mu_2-1/[4(R-1)^2],                       (2.4)
    lambda_{1,1} <= mu_1+3/[4(R-1)^2].                       (2.5)

Consequently

    lambda_{0,2}-lambda_{1,1} >= gamma-(R-1)^(-2)
                                         >=3 gamma/4>0.      (2.6)

For n>=2, lambda_{m,n}>=lambda_{0,2} when m is arbitrary, since H_m>=H_0 as forms. Each H_m has a simple positive ground state. Equations (2.2)–(2.6) therefore prove that the full Dirichlet spectrum of T_0 has exactly one eigenvalue below

    lambda_* = lambda_{1,1},

and lambda_* has exact real multiplicity two, furnished only by the m=1 and m=-1 ground modes. All remaining eigenvalues are strictly above it. This explicitly excludes a collision with an excited m=0 state or any higher angular mode. For example, a positive lower bound on both neighboring gaps is

    g=min{(R+1)^(-2),3(R+1)^(-2),3 gamma/4}.

Let q>0 be the smooth ground eigenfunction of A_1, normalized so that

    u_0(r,phi,z)=q(r,z) exp(i phi)

has L^2(T_0) norm one. Smooth regularity and the real Hopf lemma applied to v=sqrt(r)q imply q=0 on partial Q and partial_nu q<0 there. The multiplication by r^(-1/2) changes its zero-boundary normal derivative by a strictly positive factor. Compactness and positivity give a constant c_0>0 such that

    q(r,z) >= c_0 dist((r,z),partial Q)  on Q.                (2.7)

Indeed Hopf and Taylor expansion give this in a fixed collar, and the remaining compact interior has a positive minimum. On T_0 the three-dimensional distance to its boundary equals dist((r,z),partial Q): when minimizing Euclidean distance over a boundary point, the azimuthal angles may first be chosen equal, which minimizes the radial planar distance. Thus (2.7) is also a lower bound by c_0 dist(x,partial T_0) for |u_0|.

## 3. The moving curved domains and all-axis loss of rotational symmetry

For 0<epsilon<1/4 define

    F_epsilon(r,phi,z)=(r+epsilon cos(3phi),phi,z),
    T_epsilon=F_epsilon(T_0).

Cylindrical notation here denotes actual Cartesian points. Since r>=R-1 on the closed reference domain, F_epsilon and its inverse are real-analytic diffeomorphisms on fixed neighborhoods of the relevant closures. Its Cartesian Jacobian determinant is

    J_epsilon=(r+epsilon cos(3phi))/r>0.

The defining inequality is exactly the one in STATEMENT.md. Its boundary is regular: the derivatives with respect to r and z cannot both vanish on the level (r-R-epsilon cos(3phi))^2+z^2=1. It is therefore a connected real-analytic torus and bounds a connected solid torus. The map commutes with phi->phi+2pi/3. It also preserves the reflection z->-z.

The exterior is connected, as can be checked without relying on a general knot theorem. A point outside the closed domain with |z|<=1 has, along its fixed (phi,z) ray, r below or above the single forbidden closed radial interval

    [R+epsilon cos(3phi)-sqrt(1-z^2),
     R+epsilon cos(3phi)+sqrt(1-z^2)].

Below that interval it can move radially to the z-axis and then to |z|>1. Above it, it can move radially to infinity. Points with |z|>1 have no forbidden radial interval. These paths remain in the exterior; at |z|=1 use a small further vertical displacement if required. Thus all exterior points connect to the same far region.

The domain is not invariant under all z-axis rotations: at z=0 its largest radial boundary value at angle phi is R+1+epsilon cos(3phi), which is not constant. In fact it has no axis of full rotational symmetry. Its centroid is the origin because of the order-three rotation and z-reflection. Its unnormalized second-moment matrix is diag(A,A,C) by these symmetries. Moreover

    A=(1/2) integral_{T_epsilon} r^2
       >=(1/2)(R-1-epsilon)^2 |T_epsilon|
       > |T_epsilon| >= integral_{T_epsilon} z^2=C.

If a bounded domain is invariant under all rotations about a line, its centroid lies on that line, so the present line would pass through the origin. Its second-moment matrix would commute with all rotations about that line and have equal eigenvalues on the perpendicular plane. For diag(A,A,C) with A!=C the only such axis is the z-axis, already excluded. This proves the all-axis assertion.

## 4. Why a single exact double eigenvalue survives the perturbation

Here all spaces are complexified unless real multiplicity is mentioned. Transport L^2(T_epsilon) unitarily to L^2(T_0) by

    (V_epsilon f)(x)=sqrt(J_epsilon(x)) f(F_epsilon(x)).

Denote the transported Dirichlet Laplacian by B_epsilon and its compact resolvent by S_epsilon=(B_epsilon+1)^(-1). Its form domain is the same H_0^1(T_0) for every epsilon. The transported form is obtained by substituting f(F_epsilon x)=v(x)/sqrt(J_epsilon(x)) in integral |grad f|^2. All principal coefficients and lower-order coefficients converge in every fixed C^s norm to those of the ordinary Dirichlet Laplacian. Uniform ellipticity and boundedness hold for sufficiently small epsilon. Adding the L^2 norm gives a uniformly coercive form on H_0^1(T_0), because the transported gradient and mass norm are uniformly equivalent to the reference H^1 norm.

More explicitly, if b_epsilon is the transported energy form, then

    |(b_epsilon-b_0)(v,w)| <= C epsilon ||v||_{H^1}||w||_{H^1}.

For f in L^2, subtract the two variational equations for S_epsilon f and S_0 f and test with their difference. Uniform coercivity gives

    ||(S_epsilon-S_0)f||_{H^1} <= C' epsilon ||f||_{L^2}.     (4.1)

Thus S_epsilon converges in operator norm on L^2. Choose a circle in the complex resolvent plane isolating s_*=(lambda_*+1)^(-1) from the rest of the spectrum of S_0. For sufficiently small epsilon the resolvent identity and Neumann series make that same circle valid for S_epsilon. The corresponding contour spectral projections P_epsilon converge in operator norm to P_0. Their rank is exactly two: if two orthogonal projections have norm difference less than one, the restriction of either projection to the range of the other is injective; the two injections imply equality of their finite ranks.

Let T be the fixed unitary action (Tf)(r,phi,z)=f(r,phi+2pi/3,z). The maps F_epsilon, J_epsilon, forms, and resolvents commute with T and with complex conjugation. Consequently so do their spectral subspaces. On E_0=range P_0, the two characters of T are zeta=exp(2pi i/3) and conjugate(zeta), each with complex dimension one. The invertible map P_epsilon:E_0->E_epsilon intertwines T. Hence E_epsilon has the same one-dimensional character spaces. The restriction of S_epsilon to each is a scalar, real because S_epsilon is self-adjoint. Complex conjugation interchanges the two character spaces and commutes with S_epsilon, so these two scalars are equal. Denote the resulting common Dirichlet eigenvalue by lambda_epsilon.

It follows that lambda_epsilon is one exact eigenvalue of real multiplicity two, not two merely close eigenvalues. There are no additional eigenvalues in the isolated spectral neighborhood. The count of eigenvalues below the neighborhood remains one: apply the same norm-resolvent argument to the isolated simple ground eigenvalue and to a spectral threshold in either of the open gaps in section 2, or equivalently the min-max form comparison. Thus lambda_epsilon occupies positions two and three. In particular this conclusion has not assumed absence of accidental m=0 or other-mode coincidences after perturbation; the isolation argument rules them out.

## 5. Smooth convergence of the eigenfunction on the fixed closed domain

Choose v_epsilon=P_epsilon u_0/||P_epsilon u_0||_{L^2(T_0)}. It belongs to the zeta-character eigenspace and tends in L^2 to u_0. Set

    u_epsilon=V_epsilon^(-1)v_epsilon,
    w_epsilon=u_epsilon composed with F_epsilon
             =v_epsilon/sqrt(J_epsilon).

Then u_epsilon is an actual eigenfunction on T_epsilon, not a quasimode, and u_epsilon(phi+2pi/3)=zeta u_epsilon(phi). The functions w_epsilon have zero boundary trace on T_0 and tend to u_0 in L^2. Their pulled-back equations are L_epsilon w_epsilon=lambda_epsilon w_epsilon, with L_0=-Delta and smooth strongly elliptic coefficients converging in every C^s norm. Smooth Dirichlet regularity gives w_epsilon in C^infinity of the closed reference domain for each sufficiently small epsilon.

For clarity, the uniform boundary estimate needed for nonvanishing is derived as follows. For each fixed s, (L_epsilon-L_0) has norm at most C_s epsilon from H^{s+2} to H^s. Apply (1.1) and use L_0w_epsilon=lambda_epsilon w_epsilon+(L_0-L_epsilon)w_epsilon. For small enough epsilon the highest-order error is absorbed, leaving

    ||w_epsilon||_{H^{s+2}} <= C_s' (||w_epsilon||_{H^s}
                                             +||w_epsilon||_{L^2}),

since lambda_epsilon is bounded. Starting at s=0 and iterating a finite number of times gives a uniform H^m bound for any prescribed finite m. Interpolation between L^2 convergence and a sufficiently high such bound, followed by the Sobolev embedding theorem in dimension three, proves

    w_epsilon -> u_0 in C^1(closed T_0).                       (5.1)

The same argument gives convergence in any fixed C^j norm if needed, with a potentially smaller threshold for that estimate. Only the finite C^1 threshold is used to select the one epsilon_0 in the theorem.

## 6. Uniform absence of interior zeros and of critical normal data

Let e_epsilon=w_epsilon-u_0, which is zero on the entire reference boundary. In a fixed tubular collar of partial T_0, integrate e_epsilon along the inward unit normal from its nearest boundary point. This gives

    |e_epsilon(x)| <= ||grad e_epsilon||_infinity
                                        dist(x,partial T_0).

On the compact remaining interior, distance to the boundary is bounded below, so the same inequality with a fixed geometric multiplier follows from the C^0 norm. Consequently, for one fixed C_T,

    |e_epsilon(x)| <= C_T ||e_epsilon||_{C^1}
                                        dist(x,partial T_0).

Together with (2.7) and (5.1), this yields, for all sufficiently small epsilon,

    |w_epsilon-u_0| <= |u_0|/2   throughout T_0.               (6.1)

Thus w_epsilon, and hence u_epsilon, is nowhere zero in its whole open domain. This estimate includes the arbitrarily thin moving boundary region; compact-interior convergence alone would not suffice.

On the reference boundary grad u_0=(partial_nu u_0)nu, and

    |partial_nu u_0|=|partial_nu q|>0

has a positive minimum. The chain rule grad u_epsilon(F_epsilon x)=DF_epsilon(x)^(-T)grad w_epsilon(x), the smooth convergence of the unit normals, and (5.1) imply uniform convergence of the pulled-back normal derivatives to partial_nu u_0. Their moduli are therefore bounded below by a positive constant. This proves nonvanishing of the normal derivative on every point of the moved boundary. No complex Hopf lemma was invoked.

## 7. Phase periods in the interior and in the normal derivative

The reference core is gamma_0(phi)=(R cos phi,R sin phi,0). On this loop, u_0=q(R,0) exp(i phi). By (6.1), the straight homotopy (1-t)u_0+t w_epsilon is nowhere zero on all of T_0, including gamma_0. Its phase maps have the same degree on the core, namely one. Thus gamma_epsilon=F_epsilon gamma_0 satisfies

    integral_{gamma_epsilon} Im(du_epsilon/u_epsilon)=2 pi.    (7.1)

T_0 deformation retracts onto its core by (r,z)->(R+s(r-R),s z), 0<=s<=1, with phi fixed. Transport this retraction by F_epsilon. It follows that every closed loop has an integer core winding. Since Im(du/u) is locally the differential of an argument, its integral is homotopy invariant, and (7.1) shows that the full group of its periods is exactly 2 pi Z. In particular a global continuous real phase is impossible.

For the boundary loop alpha_0(phi)=((R+1) cos phi,(R+1) sin phi,0), the outward normal derivative of u_0 equals q_r(R+1,0) exp(i phi), with q_r(R+1,0)<0. It has degree one. Section 6 gives a uniformly nonvanishing homotopy to the pulled-back normal derivative of u_epsilon. Thus on alpha_epsilon=F_epsilon alpha_0 its degree is also one. The boundary statement concerns this normal derivative, not the undefined phase of the zero Dirichlet trace.

The characters zeta and conjugate(zeta) are distinct. Hence u_epsilon and its conjugate are linearly independent and span the two-dimensional complex eigenspace. Equivalently Re u_epsilon and Im u_epsilon span the two-dimensional real eigenspace. Their independence on every nonempty interior open set also follows: a dependence there analytically continues through connected T_epsilon and would contradict these distinct characters.

## 8. Current identities and reversal in a selected direction

Set j_epsilon=Im(conjugate(u_epsilon) grad u_epsilon). The eigenvalue lambda_epsilon is real, so direct differentiation gives div j_epsilon=0. The field and its derivatives are smooth up to the boundary and u_epsilon=0 there, so j_epsilon=0 on the whole boundary. Its zero extension is therefore continuous and compactly supported. For any smooth real phi on R^3, the ordinary divergence theorem on the smooth domain gives

    integral_{T_epsilon} j_epsilon dot grad phi=0.             (8.1)

This proves distributional divergence zero after extension and, by taking the coordinate functions, integral j_epsilon=0. For an arbitrary unit e, define f_e(t) to be the integral of the extended j_epsilon dot e on the plane x dot e=t. Continuity and compact support make f_e continuous and compactly supported. Substitution phi(x)=eta(x dot e) in (8.1) shows its distributional derivative is zero. Hence f_e is zero for every t, proving the every-plane flux assertion.

At epsilon=0 the current is exactly q(r,z)^2 e_phi/r. On the core at phi=pi/2 its x-component is strictly negative, and at phi=3pi/2 it is strictly positive. The two values persist under the C^1 convergence of the fields and the diffeomorphisms. For a smaller positive epsilon_0, j_epsilon dot e_x therefore has both strict signs on interior open neighborhoods.

For completeness, the countable exceptional-slice statement follows from analyticity rather than a generic assertion. The scalar h=j_epsilon dot e_x is analytic and nonzero on the connected domain. Cover the domain by countably many open product boxes V_n times I_n with the longitudinal variable x dot e_x. On every box choose y_n in V_n such that t->h(y_n,t) is not identically zero; otherwise h would vanish on the entire box and hence everywhere. The zero set of that one-variable nonzero analytic function is discrete, hence countable. The levels at which h vanishes on an entire domain slice lie in the union of these countable sets. At every other level the slice contains a nonzero value, while its total signed flux is zero; continuity forces both signs on open subsets of the slice.

## 9. No local single angular character about any line

This assertion has a short argument which avoids claiming infinite Fourier support. Suppose X is the generator of rotation about a fixed line and (X-c)u_epsilon=0 on a nonempty open subset. Since X has affine smooth coefficients and u_epsilon is analytic, the same identity holds on the connected domain T_epsilon by the analytic identity principle.

Let x be any interior point and let t->R_t x be its rotational orbit. On the maximal connected interval containing zero for which the orbit stays inside the domain, the differential equation implies

    u_epsilon(R_t x)=exp(c t)u_epsilon(x).

The right side has a nonzero finite limit at any finite endpoint, because u_epsilon(x)!=0. If such an endpoint existed, continuity of the orbit and bounded smooth closure would put its endpoint on the boundary, where u_epsilon is zero, a contradiction. Thus the whole orbit lies inside the domain for every real t. This holds for every interior x; applying the negative rotations gives equality of the rotated domains. It contradicts the absence of any full rotational axis proved in section 3. The local first-order identity is therefore impossible for every line and every complex c. The argument does not exclude a higher-order polynomial in X, and no such assertion is needed.

## 10. Fixing the requested k and direction d

Choose an orthogonal rotation Q_0 of determinant one with Q_0 e_x=d. Put a_epsilon=sqrt(lambda_epsilon)/k>0 and define

    Omega_epsilon=a_epsilon Q_0 T_epsilon,
    W_epsilon(x)=u_epsilon(Q_0^(-1)x/a_epsilon).

The equation becomes (Delta+k^2)W_epsilon=0. Dirichlet eigenvalues scale by a_epsilon^(-2), so the exact double second/third eigenvalue becomes k^2 and remains isolated. All smoothness, topology, zero-freeness, normal-data nonvanishing, degree, and rotational assertions are unchanged by this scaling and rotation. The transformed current is a_epsilon^(-1)Q_0 j_epsilon, so its projection onto d has exactly the two signs exhibited in section 8. Flux and zero-mean properties follow either by change of variables or the same proof. The order-three symmetry is conjugated by Q_0.

Take epsilon_0 smaller than 1/4 and the finitely many thresholds in sections 4, 5, 6, and 8. Those thresholds are all positive, as proved there. This supplies one quantified interval of exact constructions, not a sequence of unbounded-error approximations. Every assertion of STATEMENT.md now follows.

## 11. Scope of the countertest and the first unproved physical step

The undeformed pure-angular torus eigenmode was already preserved in continuation_006/research/native/current_helper/DIAGNOSTICS.md. The new content is its rigorous order-three deformation with a verified-in-the-proof full spectral gap, an exactly surviving double eigenvalue, a uniform whole-domain absence of complex zeros, nonvanishing moving normal data, and the absence of every continuous rotational axis and every local single angular character. This is not a new name for the undeformed separable example.

The candidate defeats only implications from the stated local interior and closed-domain conditions. It does not prescribe a Helmholtz solution outside the closed torus. No use is made of an assumed analytic extension across its analytic boundary; that standard strengthening could be considered separately, but is not a carrying premise here. In particular we have not constructed a connected exterior G_D, a coefficient-one incident plane exp(ik x dot d), or an outgoing scattered remainder whose complete Cauchy data match this eigenfunction. Equality of the Dirichlet value zero alone cannot provide that matching.

Even if a suitable local continuation or approximation were separately obtained, promotion to the exact global plane-plus-outgoing solution would remain unproved. No physical obstacle pair or uniqueness result follows. This is an exact auxiliary countertest relevant to the current/circulation route, ready for full independent checking, and the original Goal remains unresolved.


# Complete accompanying file: SOURCE_AUDIT.md

```text
# Source and dependency audit

The complete c006 circulation statement and proof were read before selecting this route. Their physical hypotheses are not replaced by the auxiliary eigenproblem. The old pure-angular torus diagnostic was found and read, and is explicitly credited in PROOF.md section 11. Input hashes are in INPUT_MANIFEST.json.

The primary regularity source actually accessed is [R. E. Showalter, Hilbert Space Methods for Partial Differential Equations, Chapter III](https://www.maths.tcd.ie/EMIS/journals/EJDE/Monographs/01/chpt3.pdf). Theorem 6.4, printed p. 82, gives H^2 Dirichlet regularity; Theorem 6.5, printed p. 83, gives higher regularity for smooth boundary and coefficients. Only this smooth-boundary regularity input is imported. The uniform perturbation estimate is proved by absorption in PROOF.md section 5.

Web access initially returned the PDF, but subsequent source find/open calls failed or timed out. Direct urllib access with the existing bundled Python then succeeded: 213481 bytes, 35 pages, SHA256 5b0fe8c4e1307e66436d802687bce6378c549919cb33642edd20f1c9341c463d. The relevant theorem pages were read in memory. The PDF and full extracted paper text are not published. SOURCE_ACCESS.json records the actual successful access.

The first local extraction used the Rethlas Python and failed because pypdf was absent there. SOURCE_ACCESS_FAILURE.txt preserves that real failure. No package was installed. The successful executable was C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -X utf8. Its existing pypdf was used by the unchanged read_source.py.

The proof also states the exact standard uses of the compact self-adjoint spectral theorem, min-max, compact Sobolev embedding, smooth elliptic regularity, and the real strong minimum/Hopf principles. The spectral isolation, perturbation projection, preservation of the double eigenvalue, whole-collar zero exclusion, winding, and symmetry arguments are given in full. There is no citation to a prior PASS, finite numerical spectrum, numerical Hopf bound, or complex Hopf principle.

A narrow exploratory search also returned the publisher entry for [Morrey–Nirenberg (1957)](https://doi.org/10.1002/cpa.3160100204). Its full analytic-boundary theorem was not read in this subtask and is not imported. No extension of the eigenfunction across its boundary is asserted in STATEMENT.md. Interior analyticity is proved by the harmonic lift.

No numerical computation or finite-mode truncation supports the new theorem. No native verification or Lean run was performed by this subagent.

```


# Fresh complete verification boundary

Independently verify every assertion of this complete auxiliary C3 cell theorem. Check the full isolated multiplicity-two spectrum BEFORE perturbation, sqrt(r) unitary potential and every angular/excited-mode bound from the disk gap; norm-resolvent and rank stability; exact conjugate-character degeneracy AFTER perturbation; smooth moving-domain pullbacks and strong boundary convergence; uniform distance lower bounds preventing all interior zeros; normal derivative nonvanishing, full period group, current zero extension and every-plane flux plus countable exceptional slices; centroid/second-moment argument excluding ANY continuous axis; local first-order angular identity implies global rotational invariance; and exact scaling/rotation to prescribed k,d. The introductory general-potential Hopf barrier now chooses M>=max(0,sup(V-lambda)); the prior draft and single-line correction remain preserved separately. All carrying spectral and regularity inputs are stated; no previous verdict or numerical quasimode is a premise. The candidate is an exact INTERIOR auxiliary cell, not an exterior scattering field, no plane-plus-outgoing continuation, no physical same-data obstacle pair, no original uniqueness, and no infinite Fourier-support claim. Read the whole proof and report every substantive or textual mathematical error. Do not repair by silently imposing an extra obstacle restriction on the original Goal. No install/upgrade/reset/purchase/paid fallback/B or Goal mutation.


Use AGENTS.md to verify the above proof for the statement.