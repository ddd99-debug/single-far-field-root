# Actual endpoint compactness and the two modulus-collapse tests

This is a new complete physical bridge. It does NOT assert the existence of the approaching sequence in its hypotheses. In its intended application that sequence must consist of actual solutions of the nonlinear two-wall problem, not arbitrary loads, prescribed eigenfields or approximate zero walls.

## 1. Exact geometric and physical hypotheses

Fix k>0 and d=e_z (a real rotation gives any prescribed d). Let p(x)=exp(ik x_3). Suppose Q_n in (0,1) and Phi_n are holomorphic and real-conjugation symmetric on

        Q_n exp(-eta)<|w|<exp(eta),                    (G1)

for one eta>0. On G1 assume |Phi_n|, |Phi_n'| and |Phi_n''| are bounded by one M, independent of n. On the closed PHYSICAL meridian annulus Q_n<=|w|<=1 assume

m|z-w|<=|Phi_n(z)-Phi_n(w)|<=M|z-w|                   (G2)

for all its z,w, with m>0 independent of n. Assume Im Phi_n(w)>0 for Im w>0 in this physical annulus. Real conjugation supplies the lower half. Define the actual surfaces of revolution

X_n(r,theta,phi)=(Im Phi_n(r e^(i theta))cos phi,
                  Im Phi_n(r e^(i theta))sin phi,
                  Re Phi_n(r e^(i theta))), 0<=theta<=pi,     (G3)

at r=Q_n and1. Assume these are the two nested whole boundaries of bounded open one-sided smooth obstacles D_a,n compactly contained in D_b,n, with connected exteriors; their intervening shell is exactly the image of the physical annulus under G3. These are properties required of a candidate sequence, not restrictions replacing the original uniqueness question. In fact G1--G2 and the stated orientation ensure analytic regularity of these revolutions, including their poles, as shown below.

Let q_n be globally entire Helmholtz incidences with q_n->p in C-infinity on every real compact set. Suppose U_n=q_n+s_n is the ACTUAL outgoing inner-obstacle total field and vanishes on BOTH WHOLE walls. The same s_n is consequently the scattered field for the outer obstacle. No normalization of U_n, its normal derivatives or its source is assumed. We may discard finitely many n so that U_n is nonzero: if U_n were identically zero in the inner exterior, q_n would be an entire outgoing field, hence zero, contrary to q_n->p on compact sets. To justify the entire-outgoing fact directly, a global regular harmonic expansion is a sum of j_l(kr)Y_lm, and each nonzero regular mode has an incoming part. Orthogonality in the Sommerfeld condition forces every coefficient zero. Equivalently apply the imaginary flux identity on arbitrarily large balls and the outgoing expansion, then unique continuation.

The conclusion will be that no subsequence has Q_n->0 or Q_n->1, and some subsequence converges to an EXACT distinct admissible coefficient-one-plane same-data pair with a nonzero common outgoing field. It remains conditional on an ACTUAL approaching sequence and the uniform geometric estimates G1--G2.

## 2. Actual three-dimensional geometry, not a flat meridian replacement

The meridian bound G2 implies m<=|Phi_n'|<=M by taking limits within the physical annulus. For conjugate points it gives
m r sin theta<=Im Phi_n(r e^(i theta))<=M r sin theta.
For two physical points, write their cylindrical radii R,S, axial coordinates Z,W and azimuthal difference alpha. Their squared distance is
(Z-W)^2+(R-S)^2+2RS(1-cos alpha).
Apply G2 to the two upper-half meridian points for the first two terms, and the preceding radius bounds to the last. The resulting three-dimensional map X_n from Q_n<=|x|<=1 to the actual shell is bi-Lipschitz with constants m,M. Its differential singular values lie in [m,M], and its volume Jacobian in [m^3,M^3]. Both axes are included by smooth limits. Holomorphic real-conjugation symmetry makes the axial coordinate even in theta and the cylindrical radius odd, with a nonzero first odd derivative at each pole. The standard Cartesian form uses the quotient Im Phi(r e^(i theta))/(r sin theta), whose diagonal value is the corresponding real derivative. This is a symmetric divided difference and is holomorphic in mu=cos theta, including +/-1. Thus the revolutions are regular analytic surfaces; no cone or axis source is present.

## 3. Q approaching1 is impossible for the actual shell field

Let v_n=U_n composed with X_n on the reference annular shell A_Q={Q<|x|<1}. It is a nonzero H1_0 function because BOTH value traces vanish. Green's identity in the actual shell gives
integral |grad U_n|^2 = k^2 integral |U_n|^2.
Pulling back with the preceding singular-value bounds gives

k^2 >= (m^3/M^5) [integral_(A_Q)|grad v_n|^2 /
                              integral_(A_Q)|v_n|^2].        (G4)

For each fixed direction, the one-dimensional Dirichlet inequality on [Q,1] is
integral_Q^1 |v'|^2 dr >= pi^2/(1-Q)^2 integral_Q^1 |v|^2 dr.
For example expand in the complete sine basis after affine rescaling; the first eigenvalue is pi^2. Multiplying the left side by Q^2 and using Q^2<=r^2<=1 yields, after integration in direction,
integral_(A_Q)|grad v|^2 >= Q^2 pi^2/(1-Q)^2 integral_(A_Q)|v|^2.
The nonnegative angular energy was retained or dropped only in the lower-bound direction. Therefore

       k^2 >= m^3 Q_n^2 pi^2/[M^5(1-Q_n)^2].           (G5)

This excludes Q_n->1. The estimate applies to the ACTUAL unnormalized field; its possibly large normal-derivative sources have not been deleted or bounded by assumption.

## 4. The actual small-inner-obstacle estimate when Q approaches0

Suppose along a subsequence Q=Q_n->0. Put lambda_n=Phi_n'(Q), c_n=Phi_n(Q)-Q lambda_n. Both numbers are real. The orientation at the positive axis implies lambda_n>0, and G2 gives m<=lambda_n<=M. Set epsilon_n=Q lambda_n, so epsilon_n is comparable to Q and tends0.

We claim that the whole inner surface, translated by c_n e_z and divided by epsilon_n, is a C2-small perturbation of the unit sphere, with error O(Q). Here is the analytic argument at the axes as well. On a fixed relative subannulus Q exp(-eta/2)<|w|<Q exp(eta/2), paths from Q to w can be chosen of length at most C_eta Q and remain in G1. Integrating the bound |Phi_n''|<=M first for Phi_n' and then for Phi_n gives

Phi_n(w)=c_n+lambda_n w+O(Q^2)                         (G6)

uniformly there. The error is holomorphic. Set w=Q z; it is O(Q^2) on a FIXED annulus in z. Symmetric evaluation at z=mu+/-sqrt(mu^2-1) makes the axial error and the cylindrical-radius divided difference holomorphic on a fixed smaller mu ellipse, including its two poles. Cauchy's formula there bounds all the real spherical derivatives needed for a C2 embedding by O(Q^2). Dividing by epsilon_n>=m Q proves the asserted O(Q) C2 closeness. This does not use a shrinking-radius Cauchy estimate without retaining its scaling. The centers c_n are bounded by |Phi_n(Q)|+Q|lambda_n|<=2M.

We now solve and bound the ACTUAL exterior source at this shrinking obstacle. In the scaled coordinate xi=(x-c_n e_z)/epsilon_n the wavenumber is kappa=k epsilon_n->0 and the scaled surface Gamma_n is C2-close to S2. Use the fundamental solution G_kappa(x,y)=exp(i kappa|x-y|)/(4pi|x-y|) and the combined potential D_kappa-i S_kappa with coupling1 in these SCALED variables. Its exterior Dirichlet trace on the pulled-back unit sphere is

             T_(Gamma,kappa)=1/2 I+K_(Gamma,kappa)-i V_(Gamma,kappa). (G7)

At (S2,0) the full harmonic eigenvalues are
             tau_l=(l-i)/(2l+1), l>=0,                (G8)
so |tau_l|>=1/3 and the operator is boundedly invertible on L2(S2), with inverse norm at most3. To prove G8, expand the Laplace kernel for source radius a and observation r>a:
G_0(r theta,a omega)=sum_(l,m) a^l/[(2l+1)r^(l+1)]
                          Y_lm(theta) conjugate(Y_lm(omega)).
This follows by its harmonic radial ODE, continuity and unit jump, or by the Legendre generating function. Integrating the single layer at a=1 gives eigenvalue1/(2l+1); differentiating the source radius before integrating the density gives the exterior double-layer trace l/(2l+1). The l=0 double layer is zero, not1. Thus G8 includes the constant and every higher mode. The elementary inequality 9(l^2+1)>=(2l+1)^2 proves the stated lower bound for all integers l>=0.

For C2-close embeddings, pull back the kernels and surface factors. If h=theta-omega, the complex-free real distance is comparable to |h| and its relative difference from the unit-sphere distance is O(||Gamma-S2||_C1). The outward normal area N satisfies N(omega) dot [X(theta)-X(omega)]=O(|h|^2), with an O(||Gamma-S2||_C2)|h|^2 difference from the sphere. It follows by differentiating exp(i kappa R)/R that both operator kernel differences are bounded by
C (||Gamma-S2||_C2+|kappa|)/|theta-omega|.
For kappa near0 the constants are uniform on the bounded scaled surfaces; the scalar exponential Taylor remainder is uniform. Schur's estimate applies because integral_S2 |theta-omega|^-1 dOmega is finite uniformly in theta. Therefore
||T_(Gamma_n,k epsilon_n)-T_(S2,0)||_(L2->L2)<=C(Q_n+epsilon_n).
The Neumann series around G8 gives a uniform full L2 inverse for large n. This is an ALL-MODE bound, not a low-mode approximation.

The scaled incident trace is q_n(c_n e_z+epsilon_n X(theta)). It is uniformly bounded in L2 because q_n->p on the fixed real compact ball containing all these points. Solve G7 with its negative trace; the actual density has norm at most C. The usual trace sign can be checked directly: the local planar normal derivative kernel integrates to +1/2 from the exterior, the remainder is K, and the single layer is continuous. The error of replacing a C2 chart by its tangent plane is weakly singular, controlled by the same estimate just used; density extends the identity from smooth functions to L2. Hence the constructed potential has exactly the prescribed whole Dirichlet trace and is outgoing. Exterior uniqueness (imaginary far-field flux followed by unique continuation) identifies it with the ACTUAL scattered field s_n. Smooth boundary/data then give its usual smooth exterior regularity; for the estimate below the L2 source bound already suffices.

On any fixed compact observation set at distance at least delta>0 from c_n e_z, the scaling of the kernels is EXACT:
G_(k epsilon_n)(xi,y)=epsilon_n G_k(x,c_n e_z+epsilon_n y),
partial_(nu_y)G_(k epsilon_n)(xi,y)
                 =epsilon_n^2 partial_(nu_Y)G_k(x,Y), Y=c_n e_z+epsilon_n y.
The source area in the scaled potential is uniformly bounded. The bounded L2 density therefore gives

        |s_n(x)|<=C_delta epsilon_n=O(Q_n),             (G9)

and the same estimate for each fixed observation derivative away from the center. All signs and the real physical surface source are kept. No assumption on the original normal-derivative normalization is used. In physical variables the scaled coupling corresponds to1/epsilon_n, so replacing it by a fixed physical coupling in this calculation would be incorrect.

Apply G9 to the ACTUAL positive-axis outer-wall point x_n=Phi_n(1)e_z. By G2,
|Phi_n(1)-c_n|>=m(1-Q_n)-M Q_n>=m/2
for sufficiently large n. The point and all centers stay in a fixed compact ball. Whole outer zero trace gives
0=U_n(x_n)=p(x_n)+(q_n-p)(x_n)+s_n(x_n).
The second and third terms tend to0 whereas |p(x_n)|=1. Contradiction. Thus Q_n->0 is impossible for an actual plane-approaching sequence under G1--G2. This conclusion uses the actual two-wall source and the prescribed traveling plane. It is not inferred from a norm failure or an arbitrary load.

## 5. Compact moduli give an actual original pair at the limit

The preceding exclusions imply Q_n stay in some compact subinterval of (0,1) after discarding finitely many terms. Otherwise a subsequence would tend to one of the two endpoints. Pass to Q_n->Q_* in (0,1). On every fixed compact subannulus of
Q_* exp(-eta)<|w|<exp(eta)
the maps are defined for all sufficiently large n and uniformly bounded. Cauchy's integral formula gives uniform bounds on all derivatives on a smaller compact subannulus. Arzela-Ascoli on an exhaustion and a diagonal subsequence give locally uniform holomorphic convergence Phi_n->Phi_* with all derivatives. This is a direct normal-family proof. The real symmetry, orientation and the inequalities G2 pass to the limit on the physical annulus. The two limit revolutions are therefore distinct analytic embedded spheres, with positive separation at least m(1-Q_*). They bound nested admissible obstacles with connected exteriors; the three-dimensional bi-Lipschitz annular map from section2 identifies their shell. Analytic embedding and the Jordan property also follow by the limiting simple meridian curves and the positive-radius revolution. There is no boundary collision, axis cusp or loss of whole components at this limit.

We give the actual field-continuity argument to avoid assuming global source convergence. Let D_* be the limiting inner obstacle and choose a fixed sphere S_R enclosing all obstacles. On Omega_*=B_R minus closure(D_*), use the exact outgoing spherical DtN T_R and the variational form
a(U,V)=integral_(Omega_*)[grad U dot grad bar V-k^2 U bar V]
                         -integral_(S_R)(T_R U)bar V.
The homogeneous inner Dirichlet operator is invertible. Here are the complete ingredients. The positive comparison form adds integral |U|^2 and the positive boundary operator (N+1)/R, giving a coercive H1 form on the inner-zero trace space. The difference is compact: the volume embedding H1->L2 is compact on a bounded smooth domain, as follows from a finite chart cover, bounded local H1 extension by reflection, and Fourier cutoff approximation; and T_R+(N+1)/R has harmonic diagonal O((l+1)^-1), hence is a norm limit of finite-rank maps between H1/2 and H-1/2. The diagonal estimate follows from the complete Bessel series, or the radial formulas in the carrying N proof. The trace H1->H1/2 and its bounded right inverse follow on each flattened boundary chart by Fourier decomposition tangentially and exp(-sqrt(1+|xi|^2)s) extension, patched by a finite smooth partition.

The kernel is zero: its imaginary flux and Im[k H_l'(kR)/H_l(kR)]=1/[kR^2|H_l(kR)|^2]>0 force every outer value coefficient to vanish; the exact DtN gives zero normal trace. The outgoing solution outside S_R is zero, and continuation for the constant-coefficient Helmholtz equation makes it zero throughout the connected exterior. One may prove this last continuation by real analyticity of Helmholtz solutions: local interior Fourier estimates imply derivative bounds C^(j+1)j!, hence convergent Taylor series, and overlapping balls propagate a zero open set. Thus the identity-plus-compact argument gives a bounded inverse. It is elementary here: approximate the compact part by finite rank, factor the small norm remainder, and apply finite-dimensional invertibility on the finite range.

The inner limit embeddings converge in C-infinity. A fixed tubular collar of the smooth limit wall and a cutoff therefore provide diffeomorphisms Psi_n from Omega_* to B_R minus closure(D_a,n), equal to the identity near S_R, converging to the identity in C2. Their pulled-back coefficient matrices det(DPsi_n) DPsi_n^-1 DPsi_n^-T and volume factors converge in sup norm. The actual variational operators consequently converge in H1 operator norm to the invertible limit operator. Their inverses converge by the resolvent identity. The incident data q_n composed with the inner embeddings converge in H1/2 to p on the limit wall. Hence the actual scattered fields, after pullback, converge in H1 to the outgoing Dirichlet scattered field s_* for incident p and obstacle D_*.

The whole inner trace of p+s_* is zero. Because the outer limit wall has positive distance from every inner wall, local Helmholtz estimates promote the above convergence to every fixed C^j norm in a neighborhood of that outer wall. To see this without a source assumption, work on a fixed neighborhood where the pullbacks are the identity; the differences of scattered fields solve the homogeneous Helmholtz equation. Repeated cutoff Fourier estimates ||v||_(H^(r+2))<=C(||Delta v||_(H^r)+||v||_L2) and Sobolev embedding give the asserted convergence. The converging whole outer zero traces therefore give p+s_*=0 on the ENTIRE outer limit boundary. The exact outgoing condition is retained by the variational sphere DtN, so restricting this one scattered field to the two exteriors gives identical full complex far fields. If s_* were zero, then p would vanish on the inner boundary, impossible because |p|=1 there. Thus the common outgoing field is NONZERO without any assumed uniform lower bound on ||s_n||.

This establishes a fully admissible original pair IF the hypothesized sequence and uniform geometric bounds exist. It does not construct that sequence. A scoped verification of this implication cannot substitute for their proof or for the required final nonauthor original-goal audit.

## 6. Executed application to the actual coefficient route

For a control-free physical pair with 0<t<1 and incidence (1-t)q0(u,chi)+t p, divide its ACTUAL total and scattered fields by t. This is allowed by linearity and leaves both whole zero walls unchanged. The incident field becomes
p+lambda^-1 q0(u,chi), lambda=t/(1-t).                  (G10)
It still has coefficient exactly one at the plane and a separate auxiliary finite regular term. The original target is reached only when that auxiliary term disappears. Since u,chi range over a compact cylinder, q0 and all its derivatives are bounded on each fixed compact set. Thus an actual control-free sequence with lambda_n->infinity satisfies q_n->p exactly as required in section1. A more general controlled sequence also qualifies if its normalized finite-control coefficients tend0; this is a condition to prove, not assumed from their local O(t^2) estimates.

Sections3--5 show that, if this actual sequence obeys G1--G2, no additional assumption of modulus separation, field normalization, nonzero limiting scattering or whole-boundary PDE convergence is needed. The physics proves them. The all-mode local construction and its winding calculation currently provide only sufficiently small lambda. They do not provide an unbounded-lambda sequence or the uniform constants m,M,eta along one. No global degree is claimed here.

The collision energy argument is related to the older fixed-frequency volume/spectral exclusions and is not counted as a new general eigenvalue principle. The small-inner-wall argument is an actual plane-approaching source test, and the final compactness argument combines these with the exact normalized incidence. Its purpose is to make the remaining global requirement geometric and parameter-theoretic, rather than hiding another outgoing/source hypothesis in an endpoint assertion.
