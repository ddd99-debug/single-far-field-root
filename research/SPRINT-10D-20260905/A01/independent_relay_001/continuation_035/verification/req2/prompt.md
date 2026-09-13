Run_id: 20260913T025932Z_2abca86edc18. Statement: # Physical compactness at a plane-approaching endpoint

Fix the SAME k>0 and d in S2 and p=exp(ik x dot d). Suppose an ACTUAL sequence of nested two-obstacle whole-zero-wall pairs has globally entire Helmholtz incidences q_n converging to p in C-infinity on every real compact set, and common outgoing scattered fields s_n. Both obstacles in every pair are bounded open one-sided C-infinity sets with connected exteriors, and the same total q_n+s_n vanishes on both whole boundaries.

In coordinates with d=e_z assume these two boundaries are precisely the revolutions of Phi_n(Q_n e^(i theta)) and Phi_n(e^(i theta)), 0<Q_n<1, with the intervening shell parametrized as in G3. For fixed constants eta>0, M<infinity and m>0 assume: Phi_n is holomorphic and real-conjugation symmetric on Q_n e^(-eta)<|w|<e^eta; |Phi_n|,|Phi_n'|,|Phi_n''|<=M there; m|z-w|<=|Phi_n(z)-Phi_n(w)|<=M|z-w| for all points of the closed physical meridian annulus Q_n<=|w|<=1; and Im Phi_n is positive on its upper half.

Then Q_n is bounded away from BOTH0 and1. In particular
k^2>=m^3 Q_n^2 pi^2/[M^5(1-Q_n)^2]
whenever the actual shell field is nonzero. If Q_n tended0, the actual inner scattered field would be O(Q_n) on fixed observation sets away from a bounded shrinking center, contradicting the actual outer zero trace and |p|=1.

A subsequence of the two physical obstacles converges with all boundary derivatives to two distinct separated analytic admissible obstacles. Their actual common field converges to p+s_*, with s_* outgoing and nonzero, and p+s_* vanishes on BOTH whole limiting boundaries. Thus the limit is an exact admissible same-coefficient-one-plane same-full-complex-far-field pair.

No separate bound or normalization of the original fields or normal-derivative surface sources, and no assumed nonzero lower bound for the outgoing fields, is needed. The conclusion is conditional on the actual approaching sequence and the stated uniform geometry. It does not assert that the phase020/021 local families supply such a sequence, does not prove full-class uniqueness or original completion, and does not replace the required final nonauthor audit. The extra geometric hypotheses describe a sufficient special counterpair construction route, not a narrowed uniqueness target.
. Proof:
# Exact angular-weight outgoing propagation: complete new argument

This proof is independent of the numerical choice of the auxiliary base. Every field called outgoing below solves the actual exterior Helmholtz problem. A complex boundary embedding is used only to prove operator estimates by analytic continuation, never as a physical obstacle. Complex vector products and transposes in coefficient formulas are bilinear, not Hermitian; norms and sesquilinear test forms use the usual Hermitian convention.

## 1. Spaces, radial formulas and elementary functional facts

Let Y_lm be orthonormal spherical harmonics on S2. For an axisymmetric f=sum f_l Y_l0 put
||f||_(tau,p)^2=sum_(l>=0) exp(2tau l)(l+1)^(2p)|f_l|^2,
and denote this Hilbert space by A_tau^p. N Y_lm=l Y_lm. Spherical H^s is equivalently the norm with weights (l+1)^(2s). All coefficients in this proof use orthonormal harmonics, even when a formula is written using P_l. We use p=1/4 and positive angular widths.

Write H_l=j_l+i y_l. The entire j_l series is
j_l(z)=z^l/(2l+1)!! sum_(m>=0) (-z^2/2)^m/[m! product_(h=1)^m(2l+2h+1)].
The meromorphic y_l series on z!=0 is
y_l(z)=-(2l-1)!! z^(-l-1) sum_(m>=0) (-z^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].
For l=0 use (-1)!!=1. These formulas follow by inserting the leading powers in z^2 f''+2zf'+[z^2-l(l+1)]f=0 and its coefficient recursion; normalization at l=0 gives sin(z)/z and -cos(z)/z, and the recurrence f_(l+1)=(2l+1)f_l/z-f_(l-1) fixes the same solutions. They converge normally on compact sets away from0. The Wronskian is j_l y_l'-j_l' y_l=z^-2, by the ODE and the leading terms at0. In particular H_l(x)!=0 for positive real x.

Uniformly for z in a fixed positive compact interval, as l->infinity,
j_l(z)=z^l/(2l+1)!! [1+O(l^-1)],
y_l(z)=-(2l-1)!! z^(-l-1)[1+O(l^-1)],
H_l'(z)/H_l(z)=-(l+1)/z+O(l^-1).                         (1)
Here are bounds on the complete tails, rather than an appeal to a finite truncation. Successive absolute ratios in the j series are at most C/(l+1). In the y series, for l>=1 and every integer m>=1, m|2l-2m+1|>=l, so every successive absolute ratio is at most Z^2/(2l), where Z bounds |z|. For sufficiently large l the sum after its first term is bounded by r/(1-r), r=Z^2/(2l). Differentiation of the normalized sums gives an error bounded by 2sum m r^m=2r/(1-r)^2. The j/y ratio and its first derivative are smaller than every inverse power of l, by their factorial leading factors on a compact positive interval. These observations prove (1), including the logarithmic derivative. Finitely many lower l are controlled by continuity and the nonzero Wronskian; no low degree is excluded.

The exact finite formula
H_l(z)=(-i)^(l+1) exp(iz)/z sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2z)^m]
follows from the same recurrence. It proves the outgoing condition. It also justifies the usual spherical exterior solution with smooth boundary data and, by density, with H^(1/2) data. For clarity about infinite modes, reverse this finite polynomial about m=l. At fixed z0>0 its h-th reversed coefficient ratio in absolute value is at most z0^h/h!, since product_(j=0)^(h-1)(l-j)/(2l-j)<=2^-h. The absolute sum is at most exp(z0)(2l-1)!! z0^-l. Consequently, outside any larger sphere R1>R, the solution with boundary coefficient f_lm at R has normally convergent harmonic series, all fixed derivatives, and far-field series. The bound for r(partial_r-ik) at r>=R1 has an additional factor C(l+1)/r times a geometric ratio (R/R1)^l. It therefore tends uniformly to zero as r->infinity after summation. This retains the full outgoing condition, not only radial continuation on a bounded shell.

We will use two elementary Sobolev facts on a fixed spherical annulus b<|x|<R. The trace H^1->H^(1/2) is bounded and has a bounded right inverse. One direct proof decomposes in Y_lm and uses the one-dimensional trace inequality on an interval of length min(delta,1/(l+1)); multiplying by l+1 bounds the trace by the radial derivative and angular H^1 energy. For the right inverse use a cutoff times exp(-(l+1)(r-b)/b)f_lm in a collar at b. Integrating its radial and angular energies gives C(l+1)|f_lm|^2. A similar construction works at R. Compactness of H^1 into L2 on this annulus follows by making the high angular tail uniformly small using l(l+1), and applying the elementary one-dimensional H^1 compactness theorem to each of the finitely many remaining radial coefficients. The latter follows, for example, from their uniform 1/2-Holder control and finite-dimensional piecewise-linear approximations. Thus no special boundary regularity theorem is being imported for a moving complex domain.

## 2. Actual variational outgoing DtN near a sphere

An embedding X:S2->C3 is measured near b theta in C^2. Choose a fixed smooth radial cutoff chi equal1 near b and0 near a larger radius R. On the reference annulus define
Psi_X(r theta)=r theta+chi(r)[X(theta)-b theta].
For small C^1 perturbations its derivative B_X is close to I. Set d_X=det B_X and A_X=d_X B_X^-1 B_X^-T. These are holomorphic coefficient maps, close to1 and I; inverse and determinant are given by their convergent small-matrix series. For real embeddings sufficiently close to the sphere, Psi_X is a genuine diffeomorphism onto the physical annulus between X(S2) and the unchanged sphere R. This follows from a uniform Lipschitz perturbation bound, local invertibility, and the identity near the outer boundary. Extend by the identity outside R.

The exact outgoing DtN on the sphere R is diagonal:
T_R Y_lm=t_l Y_lm, t_l=k H_l'(kR)/H_l(kR).
By (1), t_l=-(l+1)/R+O((l+1)^-1), so it is bounded H^(1/2)->H^(-1/2). Moreover
Im t_l=1/[kR^2 |H_l(kR)|^2]>0.                              (2)

On V={v in H^1(b<|x|<R):v|_(r=b)=0} set
a_X(u,v)=integral [A_X grad u dot grad(conjugate v)-k^2 d_X u conjugate v] dx
             -integral_(r=R) (T_R u)conjugate v dS.          (3)
This bounded sesquilinear form depends holomorphically on X as an operator V->V*. It is uniformly close in that operator norm to a_b. The base operator is invertible for EVERY fixed positive k,b,R. To prove this without a shell spectral restriction, compare (3) with the positive form
a_+(u,v)=integral [grad u dot grad(conjugate v)+u conjugate v]dx
             +integral_(r=R) ((N+1)u/R)conjugate v dS.
Its Riesz operator is an isomorphism. The difference is compact: the volume term uses the compact H^1->L2 embedding; the boundary difference has diagonal t_l+(l+1)/R=O((l+1)^-1) between H^(1/2) and H^(-1/2), and is a norm limit of finite angular-rank maps. Thus a_b is an isomorphism times identity plus compact.

Its kernel is zero. For a homogeneous solution, use v=u and imaginary parts of (3). Equation (2) forces every outer boundary coefficient to vanish. The weak natural boundary condition also sets its radial derivative to zero. Each radial harmonic coefficient solves its smooth second-order ODE and has both Cauchy data zero at R, so is identically zero. For completeness, identity plus compact is invertible when injective: approximate the compact part by a finite-rank F so that the remaining operator has norm<1; factor out that invertible remainder. Identity plus the resulting finite-rank operator is invertible precisely when it is injective, by linear algebra on its finite-dimensional range. This also gives a bounded inverse. Therefore a_b^-1 exists, and a_X^-1 is given by a norm-convergent Neumann series for all sufficiently small complex embeddings.

For prescribed inner Dirichlet datum f in H^(1/2), take the fixed right inverse Ef of the trace and solve u=Ef+w with w in V, a_X(w,v)=-a_X(Ef,v). The norm of u in H^1 is at most C||f||_(H^(1/2)); differences from the base solution and holomorphic dependence follow from the same operator inverse. Define the conormal density on the reference sphere by
<Lambda_X f,g>=-a_X(u,Eg),                                  (4)
where Eg may be chosen zero near R. The MINUS sign is necessary: the annulus's inner outward normal is the opposite of the obstacle's exterior normal. The expression is independent of the extension Eg because u solves the equation against all zero-inner-trace tests. For real X,
Lambda_X f= j_X T_X f,
where j_X dOmega is the physical surface measure and T_X is the ACTUAL exterior outward-normal DtN. Indeed integration by parts gives that identity, and the exact condition T_R at R glues u to its outgoing spherical exterior solution with matching Cauchy data. There is no interface source at R. Conversely every actual outgoing solution gives (3). Uniqueness follows from the same variational inverse near the base. In particular this is not a freely chosen boundary operator.

Equations (3)--(4) prove, in the FIXED reference trace spaces,
||Lambda_X-Lambda_b||_(H^(1/2)->H^(-1/2))<=C||X-b theta||_(C^2),   (5)
with holomorphic dependence and a uniform bound. The extra C^2 in (5) is harmless; C^1 coefficient control already suffices. Multiplication by a C^2 function is bounded on H^(1/2) and H^(-1/2): prove H^1 and L2 bounds by the product rule and interpolate, then use duality. This will also handle gauge factors.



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


# Main scoped theorem

# Physical compactness at a plane-approaching endpoint

Fix the SAME k>0 and d in S2 and p=exp(ik x dot d). Suppose an ACTUAL sequence of nested two-obstacle whole-zero-wall pairs has globally entire Helmholtz incidences q_n converging to p in C-infinity on every real compact set, and common outgoing scattered fields s_n. Both obstacles in every pair are bounded open one-sided C-infinity sets with connected exteriors, and the same total q_n+s_n vanishes on both whole boundaries.

In coordinates with d=e_z assume these two boundaries are precisely the revolutions of Phi_n(Q_n e^(i theta)) and Phi_n(e^(i theta)), 0<Q_n<1, with the intervening shell parametrized as in G3. For fixed constants eta>0, M<infinity and m>0 assume: Phi_n is holomorphic and real-conjugation symmetric on Q_n e^(-eta)<|w|<e^eta; |Phi_n|,|Phi_n'|,|Phi_n''|<=M there; m|z-w|<=|Phi_n(z)-Phi_n(w)|<=M|z-w| for all points of the closed physical meridian annulus Q_n<=|w|<=1; and Im Phi_n is positive on its upper half.

Then Q_n is bounded away from BOTH0 and1. In particular
k^2>=m^3 Q_n^2 pi^2/[M^5(1-Q_n)^2]
whenever the actual shell field is nonzero. If Q_n tended0, the actual inner scattered field would be O(Q_n) on fixed observation sets away from a bounded shrinking center, contradicting the actual outer zero trace and |p|=1.

A subsequence of the two physical obstacles converges with all boundary derivatives to two distinct separated analytic admissible obstacles. Their actual common field converges to p+s_*, with s_* outgoing and nonzero, and p+s_* vanishes on BOTH whole limiting boundaries. Thus the limit is an exact admissible same-coefficient-one-plane same-full-complex-far-field pair.

No separate bound or normalization of the original fields or normal-derivative surface sources, and no assumed nonzero lower bound for the outgoing fields, is needed. The conclusion is conditional on the actual approaching sequence and the stated uniform geometry. It does not assert that the phase020/021 local families supply such a sequence, does not prove full-class uniqueness or original completion, and does not replace the required final nonauthor audit. The extra geometric hypotheses describe a sufficient special counterpair construction route, not a narrowed uniqueness target.

## Proof

G sections1--5 prove the complete conditional physical conclusion. Section6 applies its actual-field normalization to the coefficient route and states what remains unproved. The needed radial, trace and variational foundations are proved in B above; no unused canonical-family application is imported.


Use AGENTS.md to verify the above proof for the statement.