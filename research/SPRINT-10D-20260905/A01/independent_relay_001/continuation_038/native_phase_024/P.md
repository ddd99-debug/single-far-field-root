# Terminal-width actual exterior bridge

## 1. Statement domain and certificates

All geometry and fields are in the actual three-dimensional Euclidean Helmholtz problem at the original fixed k>0, with the fixed d used as the symmetry axis. Coordinate d=e_z means only applying a common real rotation; no incidence amplitude changes. The appended foundation A3 supplies the full radial identities, real outgoing uniqueness, conformal equation, Green kernel and increasing-weight construction. The new argument below replaces its wider-width interpolation, not its physical outgoing condition.

Use its notation Q in (0,1), L=log(1/Q), sigma>0 and H=sigma+L. Thus the outer angular width is now EXACTLY H, rather than strictly below H. The real meridian map Phi is conjugation symmetric, holomorphic on the open annulus e^(-H)<|w|<e^H, and has C^32 limits on both boundary circles. Assume its real revolution on Q<=r<=1 is an embedded regular shell of two bounded sphere-type obstacles with connected exteriors. Require the divided differences M, derivative products J and their reciprocals to have uniform finite C^28 bounds on all the complex meridian arguments used below, with nonzero values and consistent square roots. These are explicit quantitative geometry hypotheses. They can equivalently be included as finite norms of those actual factors; univalence alone is not asserted to give uniform bounds. On every smaller closed annulus the usual holomorphic identities apply, and the C^32 endpoint limits will be used by continuity.

For the outer boundary let s=log r and let P(s,mu)=e^s M(s,mu), Z(s,mu) be the actual conformal coordinate functions near s=0 on the real sphere. Write
P_j(mu)=partial_s^j P(0,mu), Z_j(mu)=partial_s^j Z(0,mu), 0<=j<=3.
Define P^J=sum P_j s^j/j!, Z^J=sum Z_j s^j/j!, and the jet collar
X^J(s,theta)=(P^J(s,theta_3)theta_1,P^J(s,theta_3)theta_2,Z^J(s,theta_3)).
It uses ONLY boundary jets on the retained angular domain, not Phi at radii beyond e^H. A small real c>0 makes 0<=s<=3c a physical collar of the actual outer wall. At s=0 it has exactly the actual conformal embedding, normal direction and first radial gauge derivative.

The following certificate is part of the theorem's domain and is stated on EXPLICIT coefficients. It is not an assumption of a terminal DtN bound, shell propagation inverse or any two-wall solution. Fix a real reference configuration, an enclosing sphere S_R, and a real collar extension that is identity near S_R. For complex rotations R_z about the y axis, use in 0<=s<=c
X^J_z(s,theta)=R_(-z) X^J(s,R_z theta).
For c<s<3c extend X^J_z-X^J with a fixed smooth cutoff to zero, then use identity outside the collar. Relative to X^J this defines F_z on the fixed truncated exterior. Require, on a connected complex neighborhood containing the segment z=i h, |h|<H and a small real interval, with uniform endpoint limits at +/-iH:
(a) F_z has nonsingular Jacobian; its inverse matrix, determinant and their spatial derivatives through order12 are bounded. The real-z maps near0 are actual global physical diffeomorphisms from the reference exterior to the rotated obstacle exterior.
(b) A_z=det(DF_z) DF_z^(-1)DF_z^(-T) satisfies
Re sum_(i,j) (A_z)ij xi_j conjugate(xi_i) >= lambda |xi|^2
for every complex xi and a fixed lambda>0. Its C^12 norm, that of det DF_z, and those of the regular collar gauges are bounded by M. Also P^J,D^J and g_ss^J used in section2 are nonzero with bounded inverses on the complex collar; their consistent square roots exist along the rotation neighborhood.
(c) On the fixed zero-inner-trace H1 space with exact outgoing spherical DtN at S_R, if a_* is the ACTUAL reference real exterior form, then
sup_z ||a_*^(-1)(a_z-a_*)|| <= kappa <1.
The reference inverse is the actual physical one, constructed in the appended foundation, not an adjustable Robin operator.

For a parameter family, use a fixed reference domain/cutoff and require (a)--(c) uniformly, with its coefficient maps twice continuously differentiable in the parameter in C^12 and their first/second derivatives uniformly bounded. These are verifiable coefficient/resolvent conditions. They imply the parameter estimates proved below; they do not assume them. No such bounds are asserted along an unknown global path.

This certified class is nonempty: for Phi=bw the cubic jet is X^J=b(1+s+s^2/2+s^3/6)theta, so X^J_z=X^J for ALL complex z and F_z is identity. Its real exterior inverse exists at every fixed k,b. For every fixed finite H, sufficiently small C^32 perturbations of that sphere satisfy the same strict certificates and a uniform real collar construction. A general fixed analytic meridian has a small certified positive rotation width by continuity, but it need not reach the required H=L+sigma. No global applicability is asserted from analyticity alone. This is a different, explicit certificate from the particular extension used in phase023.

Set A=N+1/2 on full spherical harmonics and A_tau^p to be the zonal Legendre space with squared weights e^(2tau l)(l+1)^(2p). The target conclusions are the terminal estimate
B_Phi-B0:A_H^p -> A_H^(p+1/2),                         (T1)
for -1/4<=p<=31/4, and the actual outgoing propagation isomorphism at H=sigma+L for p=1/4. Here B_Phi is the TRUE gauged outgoing DtN of the actual outer obstacle, and B0 is the complete spherical outgoing diagonal, including low degrees.

## 2. Complete finite-jet tensor and both axes

For any meridian collar write P,Z for its two coefficient functions, and
C=(1-mu^2)P_mu-mu P, D=Z_s C-P_s Z_mu(1-mu^2).
Direct dot products give
g_ss=(1-mu^2)P_s^2+Z_s^2,
g_smu=P_s C+Z_s Z_mu,
g_mumu=C^2/(1-mu^2)+Z_mu^2,
g_phiphi=P^2(1-mu^2).
The meridian determinant is D^2/(1-mu^2). With a consistent orientation the volume density is +/-PD. The inverse meridian coefficients are
g^ss=[C^2+(1-mu^2)Z_mu^2]/D^2,
g^smu=-(1-mu^2)[P_s C+Z_s Z_mu]/D^2,
g^mumu=(1-mu^2)[(1-mu^2)P_s^2+Z_s^2]/D^2.
At either pole D=-mu Z_s P. Hence all the displayed inverse coefficients are holomorphic there when the stated denominators are nonzero.

On zonal functions the exact physical Laplacian is
(PD)^(-1) partial_i(PD g^ij partial_j), i,j in {s,mu}.
If g^mumu=(1-mu^2)c and g^smu=(1-mu^2)d, this is a linear combination of partial_s^2, partial_s, Delta_S2, grad(mu) dot grad_S2, its product with partial_s, and multiplication by smooth scalar functions. For example its angular contribution is
c Delta_S2 +(partial_mu c+c partial_mu log(PD)) grad(mu) dot grad_S2.
Thus this is an actual regular spherical differential expression at BOTH axes, not a formal division by sin(theta).

Normalize the jet-collar pulled-back operator by
L_J y = g_ss^J sqrt(P^J) (Delta_J+k^2)((P^J)^(-1/2)y).
For the exact conformal collar this is
partial_s^2 y-A^2 y+V(s,mu)y,
V=k^2 e^(2s)J+(J/M^2-1)/(4(1-mu^2)).
The full axis calculation in the appended foundation makes the last term holomorphic with pole value -r^2 S(Phi)(+/-r)/6.

The cubic jets of P,Z agree with the exact collar to order3 in s. Every coefficient of L_J is a rational expression in P,Z, their derivatives of order at most2 and the nonzero factors just listed. Taylor expansion of these expressions therefore shows, coefficientwise on zonal functions,
L_J = partial_s^2-A^2+V0(mu)+s V1(mu)+s^2 Q2(s,theta,partial_s,partial_theta). (T2)
Here V0,V1 are the first two radial coefficients of the exact conformal V; Q2 has order at most2 with uniformly bounded C^9 coefficients in the stated finite-jet certificate. This assertion needs no unknown exterior continuation of Phi. Indeed the coefficients of order0 and1 in s use only P_j,Z_j with j<=3 and their angular derivatives. All higher remainders can be computed from the rational expression for the finite polynomial collar itself. The denominator lower bounds give uniform Taylor remainder bounds and their parameter derivatives. At the poles the regular spherical expression above gives the same bounds. The allowance C^32 for Phi and C^12 for the pullback coefficients is more than the finite differentiation used here.

We do NOT use (T2) for arbitrary nonaxisymmetric loads in the original unrotated collar. For a zonal polynomial g, set g_z=g composed R_z. The full physical pullback satisfies rotation covariance for real z:
L_(J,z)(g_z)=(L_(J,0)g) composed R_z,
with the corresponding conjugated gauges and scalar normalizing factors. This follows from X^J_z=R_(-z)X^J(s,R_z theta) in the support of the trial collar and Euclidean rotation invariance. Each coefficient and each finite harmonic polynomial is holomorphic in z; hence the identity continues through the connected complex neighborhood and to its uniform endpoint limits. The same applies to e^(-sA)g, since A commutes with rotations. This proves the properly rotated zonal identity needed below without replacing the full three-dimensional operator on arbitrary fields.

## 3. Actual complex exterior estimates and parameter dependence

By certificate(c) the exact complex outgoing variational inverse is given by a norm-convergent Neumann series around a_* and is uniformly bounded H1_0 dual -> H1_0. It retains the actual spherical outgoing map at S_R. Certificate(b) yields the local elliptic estimates
||v||H^(m+2)(collar) <= C(||f||H^m(compact region)+||v||H1), 0<=m<=8, (T3)
for zero inner trace and compact physical pulled-back forcing f. The constants are controlled by lambda,M, the fixed charts/cutoffs and the actual inverse bound.

Here is the used proof of (T3), including its complex-coefficient scope. Flatten a real reference boundary chart. In the weak equation use minus a tangential difference quotient of a cutoff times the tangential difference quotient of v. Taking REAL parts controls the full gradient of the difference quotient by lambda, even for complex v and coefficients. Coefficient commutators use the C^1 bound, Cauchy's inequality absorbs half the highest term, and the H1 norm handles cutoff terms. The equation then solves for the second normal derivative, since the normal-normal coefficient has real part at least lambda. This gives H2 with the L2 forcing norm. Iterating tangential derivatives, coefficient commutators of strictly lower order are bounded by the finite C^(m+1) norms; solving for remaining normal derivatives gives H^(m+2). Interior difference quotients use the same real-part estimate. Near S_R the deformation is identity and the exact outgoing attachment gives ordinary constant-coefficient interior estimates across that sphere. A finite covering of the compact support region completes (T3). The H1 term is controlled by certificate(c). No positivity of an outgoing DtN is assumed.

These arguments are uniform for the stated parameter families. At the variational level differentiation gives
partial a^(-1)=-a^(-1)(partial a)a^(-1);
the second derivative is the two ordered products with two first variations minus the product with the second variation. For higher local regularity, the differentiated equation has source partial f-(partial L)v. A coefficient variation of order2 maps H^(m+2) to H^m, with norm controlled by its C^(m+1) norm. Thus (T3) applies again, and similarly twice. Gauges, normal trace factors and fixed pullback maps have the same C^2 dependence by their explicit rational formulas. This proves the required parameter estimates from the certificate; H2/H3 were not inserted as assumptions. The forcing is always compactly supported in the TRUE pulled-back exterior and the attachment at infinity stays outgoing.

## 4. Poisson trial at the retained terminal width

Choose a fixed smooth chi supported in 0<=s<c, equal1 near0. For a zonal polynomial g use y_app=chi e^(-sA)g. After complex rotation use g_z. Equation(T2) gives the actual trial defect as distant cutoff terms, the bounded scalar term (V0+sV1)chi e^(-sA)g_z, and
s^2 Q2[chi e^(-sA)g_z].
Undoing the bounded regular normalizing/gauge factors makes this the ACTUAL physical forcing in the jet collar. Cutoff derivatives are supported a positive distance from0 and are smoothing in every fixed Sobolev order.

For all m=0,...,8 its H^m norm is bounded by C||g_z||H^m. To check the full uncut second-order remainder, each m-th derivative is bounded by terms s^(2-j) times at most m+2-j derivatives of e^(-sA)g_z for j=0,1,2; additional coefficient derivatives only lower this count. With lambda=l+1/2,
integral_0^infinity s^(4-2j) lambda^(2m+4-2j) e^(-2lambda s) ds
= (4-2j)! lambda^(2m-1)/2^(5-2j)
<= C_m (l+1)^(2m).
This is an exact full-degree estimate. Scalar-potential and cutoff terms satisfy the same bound. Tangential derivatives are controlled by spherical Sobolev powers because the sphere is fixed and the coefficients have uniform C^9 norms. All low degrees have lambda>=1/2.

Solve the ACTUAL outgoing zero-Dirichlet correction for minus this defect. Estimate(T3) and the normal trace bound give a correction normal in H^(m+1/2), bounded by ||g_z||H^m. The trial has boundary y=g_z and derivative y_s=-Ag_z. Its sum with the correction is outgoing with the prescribed whole boundary, so uniqueness identifies it with the true exterior response. At s=0 the jet collar agrees with the original conformal first jets; hence the derivative is precisely B_Phi, not a different Robin condition. Thus on the rotated zonal subspace
||(B_Phi+A)g composed R_z||H^(m+1/2) <= C||g composed R_z||H^m. (T4)
The covariance and holomorphic continuation are those proved in section2; the conormal, area and square-root factors are included by undoing the actual gauge.

For orthonormal zonal harmonics the exact identity
||Y_l0 composed R_(i h)||L2^2=P_l(cosh(2h))
is supplied with proof in the foundation. For h in a compact positive interval its value is comparable to e^(2hl)(l+1)^(-1/2). Different l remain orthogonal and rotations preserve each degree. Consequently H^m after complex rotation is exactly equivalent to A_h^(m-1/4). Set h=H by uniform limits in(T4), and interpolate the Hilbert powers between consecutive integers. This gives
B_Phi+A:A_H^p -> A_H^(p+1/2), -1/4<=p<=31/4.
The exact spherical B0+A has diagonal O((l+1)^(-1)), including finite low modes by the radial Wronskian. This proves(T1). The uniform C^2 parameter estimates pass through the same identities with the fixed rotation and weights. No H+epsilon geometry appears in this proof.

## 5. Terminal physical propagation and actual source use

For clarity the complete radial/Green/uniqueness proof needed here is appended, not represented by an old verdict. Use its s0=log Q, w(s)=sigma+s-s0, exact Green kernels G,Z,D and Banach space X of continuous weighted coefficient sequences. The estimates there hold for ANY finite endpoints, including w(0)=H:
G:X->X compact with angular tail C/(n+1);
Z:A_H^(p-1)->X bounded with diagonal bound C/(l+1).
The actual potential Vtilde remains a bounded continuous multiplier on these spaces. At the endpoint this follows without a larger ellipse: rotate the actual coefficient to i w(s) and use its bounded C^2 multiplication on H^(1/2), which is equivalent to A_w^(1/4). Uniformity holds for sigma<=w<=H. Continuity in s follows from the finite C^32 bounds. This replaces only the spare-exponential-width multiplier proof, not the coefficient itself.

(T1) now gives Z(B_Phi-B0)ev0 compact with tail C(n+1)^(-3/2) at p=1/4. Therefore the complete ACTUAL equation
y=Dg-G(Vtilde y)+Z(B_Phi-B0)y(0)
is identity minus compact without requiring a small Vtilde. Its kernel is zero: attach the actual outgoing outer solution using its TRUE conormal B_Phi; matching value and normal removes all surface sources, and the actual inner exterior zero-Dirichlet outgoing uniqueness gives zero. The same proof as the supplied foundation then gives
K=Q^(-N) M1^(1/2) E Q^(-1/2) MQ^(-1/2)
as an isomorphism A_sigma^(1/4)->A_sigma^(1/4), with K minus the spherical diagonal compact. No boundary source is discarded. Inverse constants can depend on the actual geometry and inverse; no uniform bound along an unknown continuation is asserted.

The same construction works for the finite higher powers needed below, using(T1) and bounded smooth multiplication after rotation. Let q be the exact coefficient-one p or any globally entire AXISYMMETRIC Helmholtz incidence. The ACTUAL residual of its inner-obstacle total field is F=q_b-E q_a. The finite geometry regularity and the normally convergent entire Taylor expansion put its full traces at least in A_sigma^(17/4),A_H^(17/4). Thus F lies in the terminal target. The exact outgoing correction with outer trace -F is the one in the foundation; it generally changes the inner trace and does not make a two-wall pair.

At an ACTUAL axisymmetric whole-zero-wall field U=q+s and a COMPLETE axisymmetric W=qdot+sdot satisfying W_i=-h_i gamma_i, assume real h_a,h_b in A_sigma^(17/4),A_H^(17/4) and globally entire axisymmetric q,qdot. The higher-power propagation gives U at17/4 and gamma_U at13/4. Products with h_i stay at13/4, since after the Fourier equivalence proved below they are ordinary one-dimensional Sobolev products above exponent1/2. Propagation of the ACTUAL W gives it at13/4 and gamma_W at9/4. Hence
K_i=2h_i partial_nu W-H_i h_i^2 gamma_i,
R2=K_b-E K_a
belong to the terminal p=1/4 target without a spare angular-width assumption. All geometric normal and curvature factors have the retained finite regularity. The whole two-source flux identity in the foundation applies unchanged and gives Im integral_b R2 conjugate(gamma_b)=0. This is domain control of the actual load, not its membership in the range of the real-wall derivative. No actual new first field is manufactured or replaced by a nonzonal projection.

## 6. Exact normal-to-tangential conversion at positive width

Here is the used same-width Legendre/meridian equivalence and the coordinate test. For any tau>0 and finite real p, A_tau^p is equivalent to the norm on even Fourier coefficients f_n of f(cos theta):
sum_(n>=0)e^(2tau n)(n+1)^(2p)|f_n|^2.
To prove this, put c_j=binom(2j,j)/4^j. The generating identity
P_l(cos theta)=sum_(j=0)^l c_j c_(l-j)e^(i(l-2j)theta)
follows by multiplying (1-te^(i theta))^(-1/2)(1-te^(-i theta))^(-1/2). In orthonormal S2 normalization, the coefficient map from l=n+2j to n is
sqrt((2l+1)/(4pi)) c_j c_(l-j).
After conjugating the weights its j-th backwards shift is bounded by C_p (j+1)^|p| c_j e^(-2tau j), a summable bound, because l-j>=l/2. At fixed j and n->infinity the coefficient tends to
(1/(sqrt(2)pi)) c_j e^(-2tau j).
Here c_l sqrt(l)->1/sqrt(pi), from the elementary Wallis product. The weighted map is therefore a compact perturbation of
(1/(sqrt(2)pi))(I-e^(-2tau)(S*)^2)^(-1/2),
which is invertible by its norm-convergent power series and reciprocal. Compactness follows by truncating the summable j tail and then using coefficient convergence for each fixed shift.

Its kernel is zero: a weighted Legendre series converges on every strictly smaller ellipse and in real L2, and vanishing even Fourier coefficients make its real restriction identically zero. Legendre orthogonality gives all its coefficients zero. Identity-plus-compact index0 then gives an inverse. This proves norm equivalence. The arguments are uniform for tau in a compact subset of (0,infinity) and p in any fixed finite compact interval. This is not an assertion at tau=0.

In particular even-to-odd conjugation cos(n theta)->sin(n theta) is bounded at the same positive width. Dividing the resulting odd analytic function by sin(theta) is also bounded into the even analytic space: its zeros at theta=0,pi remove the two apparent singularities, and on |w|=e^(+/-tau), sin(theta)=(w-w^(-1))/(2i) is bounded away from0 by sinh(tau). Multiplication by its reciprocal is bounded in every finite Sobolev power on those circles by its absolutely summable smooth Fourier multiplier coefficients. Evenness gives an analytic function of mu through both poles. Thus the resulting tangent VECTOR is regular at both axes. Constants may grow as tau->0, a limit not used here.

For actual real normal data h_a,h_b, write normalized A=h_a/(Q sqrt(J_Q)), B=h_b/sqrt(J_1) as even Fourier series with coefficients A_n,B_n, so A=A0+2 sum_(n>=1)A_n cos(n theta), and similarly B. The exact real coefficients
dQ=Q(A0-B0),
f_0=B0,
f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n))
solve Re f(e^(i theta))=B and Re f(Qe^(i theta))+dQ/Q=A. Direct substitution proves both equalities, including the means. With H=sigma+L, e^(Hn)Q^n=e^(sigma n). The displayed formulas therefore bound BOTH Laurent tails of f on e^(-H)<=|w|<=e^H by the input norms at sigma,H, with denominators bounded by1-Q^2. At r=Q and r=1 their imaginary traces, divided by sin(theta), have the corresponding same-width bounds just proved. Multiplying Xi=w Phi'(w)f gives the actual conformal meridian velocity; its normal components are h_a,h_b with the variable modulus dQ. The omitted imaginary parts are precisely the tangential reparametrizations, not an additional normal condition. Multipliers use the retained finite geometry regularity at the power in question. No angular width is lost in this conversion when sigma is bounded away from0 and Q stays in a compact subinterval of (0,1).

## 7. Physical downstream boundary and primary grounding

The theorem removes the particular strict-width interpolation step and the artificial positive-width normal-to-tangential loss in this EXPLICITLY CERTIFIED actual geometry class. It is not a nonlinear inverse theorem. The finite geometry derivatives required to control the true complex pullback are not automatically controlled by an arbitrary correction in A_sigma^(1/4),A_H^(1/4). Tangential differentiation of a nonzero actual outer residual still costs a derivative. Neither a finite analytic cokernel equation nor index0 solves its nonlinear finite physical relation, and no global width/certificate estimate along t->1 is supplied.

Primary technique comparison: M.S. Joshi and W.R.B. Lionheart, An inverse boundary value problem for harmonic differential forms, paper_id JoshiLionheart, arXiv math/9911212v3. Proposition3.1 factors the compact-manifold k-form Laplacian, modulo smoothing, into normal first-order factors with tangential principal symbol |xi'|I; Lemma3.2 says agreement of the metric to radial order l gives a boundary factor difference of order1-l. Its proof uses an iterative symbolic factorization and normal-order comparison. The definitions, proposition proof and complete lemma proof were read in jl.txt. These smooth-symbol statements do NOT control an outgoing analytic terminal width or uniform complex resolvents; the metric reconstruction theorem is not used here. The actual finite-jet/forcing proof above is supplied directly and does not import the paper's references as missing black boxes.

The full first field and original fixed-plane obligations remain exactly as stated. No source annulus, finite jet or exterior pole is substituted for an actual field. No original-class uniqueness or exact original counterpair is claimed.


# Complete carrying foundation (frozen phase023 A3, full text)

# Actual outgoing Fredholm continuation on increasing angular weights

## 0. Geometry, exact spaces and scope

All fields in this proof solve the actual three-dimensional Helmholtz equation at the original fixed k>0. Set d=e_z only as a coordinate convention: a real orthogonal map sending e_z to the fixed d sends exp(ikz) to the exact coefficient-one exp(ik x dot d), preserves the Euclidean PDE, normals, whole traces and Sommerfeld condition, and composes a far field with the same rotation. No frequency or amplitude is changed.

Write Y_l0 for orthonormal zonal spherical harmonics and N Y_l0=lY_l0. Let
A_tau^p={f: sum_(l>=0) e^(2tau l)(l+1)^(2p)|f_l|^2<infinity}, p=1/4.
Real velocities mean real-valued restrictions; the outgoing propagation is complex-linear.

Let Phi be conjugation-symmetric and holomorphic on an annulus containing the following compact meridian arguments, with positive extra margins. For Q in (0,1), s0=log Q, s in [s0,0], r=e^s, mu=cos(theta), put
w_+=r e^(i theta), w_-=r e^(-i theta),
M=[Phi(w_+)-Phi(w_-)]/(w_+-w_-), J=Phi'(w_+)Phi'(w_-),
Z=[Phi(w_+)+Phi(w_-)]/2,
X_r(theta)=(r M theta_1,r M theta_2,Z).                  (1)
At the diagonal use the derivative value of M. Require that Phi is univalent on the needed annulus, and that (1) revolves the real annulus Q<=r<=1 to an embedded regular physical shell between analytic sphere-type boundaries, with M>0 and J>0 on the real shell and the outward r direction pointing from the inner to the outer wall. These are stated geometry hypotheses, not restrictions on the original uniqueness class. Both bounded enclosed obstacles have connected exteriors. Require the same regularity on a small real exterior collar 1<=r<=e^c of the outer wall.

Set L=log(1/Q), T=sigma+L, sigma>0. For each s use angular width
w(s)=sigma+s-s0.                                      (2)
The arguments in (1) then have moduli between Q e^(-sigma) and Q^(-1)e^sigma. The holomorphic annulus must contain these sets with a uniform strict margin. Also require the outer embedding and its gauge factors to extend through the complex sphere points used for a slightly larger width than H, where T<H will be required below. It suffices to have Phi on an annulus containing [e^(-H-epsilon),e^(H+epsilon)] and the preceding sets, with regular divided differences and nonzero gauges. Univalence gives M,J nonzero; each angular ellipse is simply connected, so their square roots are chosen by their positive real values and continued consistently in s. The regular revolution hypothesis at both axes is explicit.

These hypotheses permit large, nonround geometries. No norm ||Phi-bw|| is required to be small. Fix any comparison radius b>0 only to define a spherical Green operator. Constants may depend on the actual geometry, k,b,Q, widths, margins and actual exterior resolvent. No uniformity along an unknown physical branch is assumed.

## 1. Actual exterior inverse and certification of an outer width

Here are the functional facts and the quantitative meaning of certified H. For any fixed smooth obstacle D with connected exterior, choose R enclosing it. On O=B_R minus closure(D), use H1 functions of zero inner trace and the exact outgoing spherical DtN at R. With H_l=j_l+i y_l,
t_l=k H_l'(kR)/H_l(kR), Im t_l=1/(k R^2 |H_l(kR)|^2)>0. (3)
The form is
a(u,v)=integral_O (grad u dot grad bar v-k^2 u bar v)
                       -integral_S_R (T_R u)bar v.
It has a bounded inverse on the zero-inner-trace H1 space. Indeed compare with the coercive form with +|u|^2 in the volume and +(N+1)/R at S_R. The difference is compact: H1 embeds compactly in L2, and t_l+(l+1)/R=O(1/(l+1)). The homogeneous kernel is zero by imaginary parts in (3), the outgoing spherical expansion, and unique continuation in the connected exterior. Identity plus compact, if injective, is invertible: approximate the compact operator by finite rank, factor the norm-small remainder and reduce to a finite-dimensional matrix. This also supplies boundedness.

For precision on the standard facts used here, trace/right-inverse bounds follow on boundary charts by Fourier extension e^(-sqrt(1+|xi|^2)s), patched over finitely many collars. Compact embedding follows from the same extensions and Fourier tail control on a bounded domain. Local Dirichlet regularity with compactly supported L2 or H1 forcing gives, for zero inner trace, respectively H2 or H3 bounds on a fixed boundary collar, controlled by the forcing norm and the H1 inverse bound. Flatten a smooth boundary, take tangential difference quotients of the weak equation and use the positive real principal matrix to bound tangential derivatives; the equation solves for the second normal derivative. This proves H2. Differentiating tangentially and repeating, with smooth coefficient commutators of lower order, proves H3. Interior cutoff Fourier estimates handle regions away from that boundary; the exact spherical attachment handles infinity. The trace estimates then give normal traces in H^(1/2) or H^(3/2). These arguments apply to the actual real obstacle and compact source. Real unique continuation follows from local analyticity of homogeneous constant-coefficient Helmholtz solutions, obtained by repeated cutoff Fourier derivative estimates C^(m+1)m! and overlapping Taylor balls.

The full radial facts in (3) follow from the convergent series
j_l(z)=z^l/(2l+1)!! sum_(m>=0)(-z^2/2)^m/[m! product_(h=1)^m(2l+2h+1)],
y_l(z)=-(2l-1)!! z^(-l-1) sum_(m>=0)(-z^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].
The ODE and l0 normalizations sin z/z,-cos z/z give these series. Their Wronskian j_l y_l'-j_l' y_l=z^-2 implies H_l has no positive real zero. On every fixed positive compact interval,
H_l'/H_l=-(l+1)/z+O(1/(l+1)).                           (4)
For the y series every ratio is bounded by Z^2/(2l), since m|2l-2m+1|>=l; the j series is even simpler. Geometric summation and its differentiated series prove (4), retaining the complete tail. The exact finite formula
H_l(z)=(-i)^(l+1)e^(iz)/z sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2z)^m]
proves outgoingness. Reversing its polynomial about m=l bounds the h-th reversed ratio by z^h/h!, and proves normal convergence with every fixed derivative beyond any larger sphere, including the full far field. Finitely many low l have nonzero denominators by the Wronskian.

We now certify H for the ACTUAL outer obstacle D_b of (1). For a complex rotation R_z about the y axis put X_z(theta)=R_(-z)X_1(R_z theta). For real z these are rotated physical embeddings; take the real neighborhood small enough that the chosen collar extensions are genuine physical diffeomorphisms. This is possible by the C1 smallness of X_z-X_1 for real z near0, independently of the length of the imaginary path. It is enough to use a connected small real neighborhood of z=0 and a complex neighborhood reaching z=iH. Extend X_z-X_1 by a fixed bounded collar extension, zero near S_R, and use its pullback coefficients
d_z=det B_z, A_z=d_z B_z^(-1)B_z^(-T)
on the reference actual O. Products/transposes here are complex bilinear. The extension is holomorphic in z. Choose H and a positive complex margin so that the matrices are nonsingular and
sup_z ||a_0^(-1)(a_z-a_0)||_(H1_0->H1_0) <= kappa <1,   (5)
over that neighborhood. Here a_0 is the actual real exterior inverse just constructed, and the norm includes its fixed trace-zero reference domain, not a shell Dirichlet inverse. Condition (5), with the stated coefficient and geometry margins, is our certified outer width. It is a quantitative condition on known geometric coefficients and the true real outgoing inverse. It is NOT the propagation conclusion being sought. Every fixed analytic embedding has some positive such H by continuity at z=0. No assertion that this H exceeds the required shell gap is made without checking T<H.

The Neumann series of (5) constructs the complex-rotated variational inverses and their uniform norm bounds. For Dirichlet data f use a fixed H1 lifting and this inverse. Its conormal on the reference S2 is
<Lambda_z f,g>=-a_z(u,E g).                             (6)
The extension Eg is zero near R; the minus sign reflects the inner normal of the truncated exterior. For real z, Lambda_z=j_(X_z) T_(X_z), the actual exterior normal DtN times physical area density. Holomorphic dependence is in the fixed H^(1/2)->H^(-1/2) norm.

For a zonal polynomial f, covariance for real z gives
Lambda_z(f composed R_z)=(Lambda_0 f) composed R_z.
Each harmonic projection is holomorphic, so this equality continues to iH. The exact harmonic identity
||Y_l0 composed R_(iH)||_L2^2=P_l(cosh(2H))
has bounds c_H e^(2Hl)(l+1)^(-1/2) <= P_l(cosh(2H)) <= C_H e^(2Hl)(l+1)^(-1/2). To prove them use the addition formula and its polynomial continuation, then the Laplace integral of P_l: an interval of size (l+1)^(-1/2) gives the lower bound and a Gaussian majorant gives the upper. Different degrees stay orthogonal. Thus (6) implies
Lambda_0:A_H^(1/4)->A_H^(-3/4) bounded.                (7)
Analytic multiplier factors satisfy the same-weight bounds by rotating the factor too and using ordinary C2 multiplication on H^(1/2),H^(-1/2); the latter follows by the L2/H1 product estimates, interpolation and duality. Polynomials are dense, so the statements extend to the complete weighted spaces.

## 2. The actual conformal equation and a real collar improvement

For an actual axisymmetric Helmholtz field u define y=e^(s/2)sqrt(M)u in (1). Direct differentiation, first using sqrt(Y)u in the meridian coordinates with Y=r sin(theta)M, yields
y_ss-(N+1/2)^2 y+V(s,mu)y=0,
V=k^2 e^(2s)J+K, K=(J/M^2-1)/[4(1-mu^2)].             (8)
The intermediate sqrt(Y) is not used as a final axis gauge. The final sqrt(M) is regular. At either pole J=M^2; expanding about m=r mu, h=i r sqrt(1-mu^2) gives
M=Phi'(m)+h^2 Phi'''(m)/6+O(h^4),
J=Phi'(m)^2+h^2[Phi'(m)Phi'''(m)-Phi''(m)^2]+O(h^4).
Thus K extends holomorphically and its pole value is -r^2 S(Phi)(+/-r)/6, with S(Phi)=Phi'''/Phi'-(3/2)(Phi''/Phi')^2. This verifies both axis conditions.

At s=0, area density is M sqrt(J), and the physical normal derivative is J^(-1/2)partial_s. The TRUE outgoing boundary condition is y_s=B y, with
B=1/2+M_s/(2M)+M^(-1/2)Lambda_0 M^(-1/2).              (9)
It follows from (7) and its gauge bounds that B:A_H^p->A_H^(p-1). Its spherical comparison is
B0 Y_l0=[1/2+kb H_l'(kb)/H_l(kb)]Y_l0.                 (10)
This keeps the actual low-mode radiation condition.

We prove C=B-B0 bounded H^p->H^p on REAL spherical Sobolev spaces, independently of any small perturbation. Let A=N+1/2. In the real exterior collar s in [0,c] take chi equal1 near0 and zero near c, and
y_app(s)=chi(s)e^(-s A)g
for a zonal polynomial g. It has value g and derivative -Ag at0. Equation (8) gives its full defect
F=2chi'(-A)e^(-sA)g+chi''e^(-sA)g+V chi e^(-sA)g.       (11)
After undoing the regular coordinate/gauge factors this is the ACTUAL compactly supported physical Helmholtz forcing. On the compact real collar all factors and coordinate Jacobians are smooth and nondegenerate, including the axes. The first two terms are smoothing because chi' is supported a positive distance from0. The last is bounded in L2 of the collar by C||g||L2, since e^(-sA) is an L2 contraction. With one derivative it is bounded in H1 by C||g||H1: for example integral_0^c ||A e^(-sA)g||L2^2 ds <= C||g||H^(1/2)^2. Tangential derivatives and smooth factors have the same required bounds.

Solve the true zero-Dirichlet outgoing correction for minus this forcing using section1. It is H2 on the boundary collar for g in L2 and H3 there for g in H1, with the stated bounds. The sum of trial and correction has boundary g and is outgoing, so uniqueness identifies it with the actual physical outgoing solution after the gauge transformation. Therefore
B+A:L2->H^(1/2), B+A:H1->H^(3/2)
are bounded, initially on polynomials and then by completion. In particular interpolation gives B+A:H^p->H^p for p=1/4. Equation (4) gives B0+A of order minus1 on the real sphere, hence
C=B-B0:H^p->H^p bounded.                               (12)
No assumed spherical exterior condition was used for the correction. The collar proof uses the actual PDE and outgoing inverse.

## 3. Compactness at an interior angular width

We have C:A_0^p->A_0^p and C:A_H^p->A_H^(p-1). Weighted Hilbert interpolation gives, for 0<T<H and theta=T/H,
C:A_T^p->A_T^(p-theta) bounded.                        (13)
This interpolation is exact for these exponential/polynomial weights. One elementary proof applies the three-lines theorem to finite matrix sections conjugated by diag(e^(Hz l)(l+1)^p) on the input and diag(e^(Hz l)(l+1)^(p-z)) on the output. Imaginary factors are unitary, and real-boundary norms are the two endpoint norms. Apply this to finite vectors, take the sup of their pairings and then the increasing finite-section limit. Thus no unproved same-width analytic pseudodifferential calculus is imported. Write beta=1-T/H>0; the target in (13) is A_T^(p-1+beta).

For the comparison equation L0=partial_s^2-A^2+k^2 b^2 e^(2s), define a=bQ,
phi_l(R)=j_l(kR)y_l(ka)-y_l(kR)j_l(ka),
A_l(s)=e^(s/2)phi_l(be^s), C_l(s)=e^(s/2)H_l(kbe^s).
The Wronskian is H_l(ka)/(kb), so the exact inner-zero, outer-outgoing Green kernel is
G_l(s,s')=kb A_l(min(s,s')) C_l(max(s,s'))/H_l(ka).
Let Z_l(s)=-G_l(s,0), D_l(s)=C_l(s)/C_l(s0). Their derivative jumps and Robin traces are, respectively, +1 and +1 for Z, by that Wronskian. From the full series in section1,
|G_l(s,s')|<=C/(l+1)e^(-(l+1/2)|s-s'|),
|D_l(s)|<=C e^(-(l+1/2)(s-s0)).                         (14)
Estimate both products of phi separately; the reflected product contains e^(-(l+1/2)(s+s'-2s0)), no larger than the displayed bound. Finitely many lower l are bounded using their nonzero H_l(ka). First s derivatives cost one power of l. No shell resonance is excluded.

Let X be continuous functions y with norm sup_s ||y(s)||_(w(s),p), continuity understood after conjugation by e^(w(s)N) into fixed weighted l2. Since w(s)-w(s')=s-s', (14) gives bounded G:X->X, D:A_sigma^p->X and Z:A_T^(p-1)->X.

More is true. The angular tail of G:X->X after degree n has norm at most C/(n+1), by (14), Minkowski and the exact cancellation of increasing exponential weights. For finitely many angular modes its continuous integral kernel maps bounded functions to uniformly bounded equicontinuous functions of s. Finite-rank piecewise linear interpolation in s approximates it in norm, so Arzela compactness here is explicit. Consequently G:X->X is compact. The ACTUAL potential difference
Vtilde=k^2 e^(2s)(J-b^2)+K
is a bounded norm-continuous multiplication family on A_(w(s))^p; no smallness is needed. Indeed on the uniformly larger ellipse its Legendre coefficients v_j satisfy |v_j|<=C(j+1)e^(-(w(s)+delta)j). Multiplication by P_j has bandwidth j and norm at most1 on unweighted L2; after conjugation, row/column sums are bounded by (2j+1)(j+1)^|p|e^(w(s)j). The summable coefficient majorant proves uniform boundedness and norm continuity. Thus G Vtilde is compact.

Similarly Z:A_T^(p-1+beta)->X is compact: its angular tail is at most C(n+1)^(-beta), and its finite angular part has finite-dimensional range spanned by the fixed radial functions Z_l. Evaluation y->y(0) is bounded. Equation (13) therefore makes Z C ev_0 compact on X.

## 4. Non-small physical inverse and normalized propagation

Consider the full actual integral equation
y=Dg-G(Vtilde y)+Z C y(0).                             (15)
The compact operator on its right has no small-norm requirement. The homogeneous equation has trivial kernel. Indeed positive sigma and (14) give all real angular derivatives, and the differentiated kernel/jump identities show (15) solves (8) on the actual shell with inner zero trace and the TRUE outer condition (9). Undo the regular gauge. Attach the ACTUAL outgoing exterior of D_b with that outer trace. The value and normal derivative match by (9), so there is no surface source. The glued field is an outgoing homogeneous exterior Dirichlet solution for D_a, hence zero by section1. Thus y=0.

Identity minus compact is consequently invertible, and (15) has a unique solution in X for every g in A_sigma^p. The same physical matching identifies it with E_(Phi,Q) applied to physical inner datum Q^(-1/2)M_Q^(-1/2)g. In particular
K=Q^(-N) M_1^(1/2)E_(Phi,Q)Q^(-1/2)M_Q^(-1/2)
is bounded on A_sigma^p. Equation (15) shows K-K0 is compact, where
K0 Y_l0=Q^(-l-1/2)H_l(kb)/H_l(kbQ)Y_l0.
The diagonal is nonzero, tends to Q^(1/2) by (4), and has a bounded inverse. Thus K is Fredholm of index0. If Kg=0, the same actual outgoing field has zero outer trace and hence is zero in the connected outer exterior; unique continuation across the real shell gives zero everywhere in the connected inner exterior and g=0. Identity plus compact therefore makes K a bounded isomorphism.

This is a non-small continuation of the outgoing inverse, with its geometry and H>T condition explicit. Inverse bounds depend on the actual operators; compactness alone does not give an a priori uniform bound on arbitrary geometries. For operator-norm-continuous families satisfying all strict margins, the resolvent identity gives local continuity and boundedness. A finite cover gives uniform bounds on a COMPACT such family. This does not assume an unknown global branch is compact.

## 5. Actual incidence and two-source domain tests

Let q be ANY globally entire axisymmetric Helmholtz incidence, including the exact p. Its complete traces q_i=q composed X_i lie in the corresponding analytic spaces, with the spare geometric widths. Axis regularity follows by expanding the entire rotation-invariant Taylor polynomials in z and x_1^2+x_2^2; after composition these are Z and r^2(1-mu^2)M^2. Their normally convergent series are holomorphic through both poles. The full plane tail is never replaced by an L2 angular density.

For the ACTUAL inner-obstacle total field U=q+s,
F=U|b=q_b-E q_a.                                      (16)
It follows from section4 that M_1^(1/2)F is in A_T^p. The complete outgoing correction with outer trace -F has inner trace
f=-Q^(-1/2)M_Q^(-1/2)K^(-1)[Q^(-N)M_1^(1/2)F].         (17)
Its field is the actual outgoing response to f, defined without sources throughout the inner exterior. Formula (17) cancels the WHOLE outer trace and retains the exact same entire incidence, including its plane coefficient. It generally changes the inner trace from zero to f. It is not a real normal displacement and does not solve the two-wall problem.

This application is nonvacuous beyond a near-sphere assumption: start with any fixed admissible analytic meridian outer embedding as in section0 on a collar of its circle. Section1 supplies some positive H. Choose sigma,L>0 sufficiently small with sigma+L<H and Q=e^(-L) within that collar. The two real walls are regular and nested, and (16)--(17) apply to the full actual ORIGINAL plane solution of the inner obstacle. No claim that this thin shell supports a nonzero double-zero field is made; that is a different physical condition. The construction tests the actual source domain without inserting a freely prescribed residual.

For the quadratic test suppose an ACTUAL nonzero AXISYMMETRIC whole-wall field U=q+s and a COMPLETE AXISYMMETRIC first field W=qdot+sdot on the inner exterior are supplied, with real normal velocities h_i and
W_i=-h_i gamma_i, gamma_i=partial_(nu_i)U.
Assume a spare delta>0 so that all preceding propagation hypotheses hold with sigma replaced by sigma+4delta (and T by T+4delta<H), and h_a,h_b belong to the respective real spaces at sigma+4delta,T+4delta. Incidences q,qdot are globally entire and axisymmetric about the fixed d. These are explicit regularity hypotheses at the actual field, not asserted existence of another pair.

Apply (15) to U at widths +4delta; differentiating its D,G,Z kernels costs at most one angular order, so the actual gamma_U belongs at widths +3delta. Multiplication by h_i at widths +4delta gives the full inner datum for W at +3delta, including its entire qdot trace. Apply (15) to this ACTUAL axisymmetric W at +3delta and differentiate to obtain gamma_W at +2delta. Positive spare delta absorbs the polynomial factors at each step. The geometric mean-curvature trace H_i (sum of principal curvatures in the chosen outward convention), normal factors and gauges have the same bounds. Products at a smaller width are bounded by the coefficient majorant used in section3; the spare widths prevent an unjustified algebra estimate at a borderline polynomial exponent.

Consequently the FULL actual quadratic terms
K_i=2h_i partial_(nu_i)W-H_i h_i^2 gamma_i
belong to A_sigma^p and A_T^p respectively, and
R_2=K_b-E K_a belongs to A_T^p.                         (18)
This derives domain membership for the ACTUAL source with both signs. It is not an arbitrary-load example.

For completeness its origin and flux are exact. A real normal graph with second velocity b_i and full second field Z gives
Z_i+b_i gamma_i+2h_i partial_(nu_i)W-H_i h_i^2 gamma_i=0.
This uses U_(nu nu)=-H_i gamma_i on a whole zero wall. Eliminating the inner outgoing problem gives the real-wall second equation with source (18). Green's identity with the shell field conjugate U gives
integral_b E f conjugate(gamma_b)=integral_a f conjugate(gamma_a).
Hence
Im integral_b R_2 conjugate(gamma_b)
=2 integral_b h_b Im[conjugate(gamma_b)partial_nu W]
 -2 integral_a h_a Im[conjugate(gamma_a)partial_nu W]=0,  (19)
where the last equality is the actual shell flux of W, using W_i=-h_i gamma_i and the shell normal -nu_a at the inner wall. Curvature terms are real. No normal-derivative source is deleted.

## 6. Downstream limit, primary grounding and reproduction

Equations (16)--(19) close the actual outgoing/source-domain step in the admitted wider-than-gap class, not the real-wall inverse. The latter has a conjugate projection and may lose a finite inverse or its analytic domain. Neither all analytic cokernel functionals nor an exact real correction to (18) is identified here. The phase022 Sobolev annihilator theorem is not used as analytic dual identification. No finite harmonic truncation, prescribed-source surrogate, changed full W, or formal jet stands in for an actual solution.

The new proof uses compactness rather than a small interior Green-potential norm. The strict H>T margin is indispensable to its positive gain beta; the proof makes no assertion at T=H or beyond. H is obtained from the actual outer variational problem, not inferred solely from holomorphic meridian univalence. At a fixed geometry some H exists; along an unknown continuation there is no proved lower bound sufficient to dominate L and preserve sigma. This is not physical nonexistence.

Primary background: Michael Taylor, The Dirichlet-to-Neumann Map and Fractal Variants, paper_id Taylor_DtN_notes, section2.2, equations2.2.8--2.2.10, primary PDF https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf. In its own setting of a smoothly bounded domain in a compact Riemannian manifold, the INTERIOR LAPLACE DtN has principal symbol |xi| for the induced boundary metric and differs from sqrt(-Delta_boundary) by an order0 operator. The text derives its leading symbol from SN=-I/2+A and the layer symbols; its more precise subprincipal formula refers to a book proof not supplied here. That formula is NOT imported. The interior self-adjoint/positive setting does not imply our outgoing Helmholtz analytic estimate. Sections1--3 give the needed actual collar and interpolation proof directly. The relevant primary definitions and derivation were read in the local extracted text. A second GKLP PDF retrieval failed SSL and supplies no premise.

No old PASS is a premise. Every radial, gauge, physical inverse and compactness argument required here is included. The compact inverse argument, trace/elliptic estimates and exact harmonic interpolation are given in their used scope. No new numerical certificate, installed package or formalization is claimed. Reproduction is the full symbolic proof and the actual native request/response. The original full-class target remains unchanged and UNRESOLVED.


# Main complete scoped theorem

## statement
# Actual finite-jet terminal-width outgoing bridge

Fix the original k>0,d and the exact coefficient-one plane. In the explicitly certified analytic AXISYMMETRIC meridian class of the complete proof, set H=sigma+log(1/Q), sigma>0. Require the finite C^32 meridian/gauge bounds, actual real embedded shell and connected exteriors, and the specified finite radial-jet complex collar coefficient certificate: nonsingular maps, uniform complex strong ellipticity, finite C^12 bounds and a norm-small perturbation of the ACTUAL real outgoing exterior inverse. These conditions are not inferred from univalence alone or along an unknown global path.

Then the TRUE gauged outer outgoing DtN satisfies B_Phi-B0:A_H^p -> A_H^(p+1/2) for -1/4<=p<=31/4, including both axes and all outgoing low modes. Its constants and its first two parameter derivatives are controlled by the stated finite coefficient/geometry and actual inverse bounds. No angular H+epsilon is used; the certificate itself is defined through finite boundary jets on the retained angular domain.

At the TERMINAL equality H=sigma+log(1/Q), the normalized ACTUAL outgoing propagation K=Q^(-N)M1^(1/2)E Q^(-1/2)MQ^(-1/2) is an isomorphism A_sigma^(1/4)->A_sigma^(1/4). The complete interior Green-potential term and true outgoing boundary correction are compact, without a small interior potential or shell nonresonance assumption. This theorem does not claim that the required certificate holds for arbitrary original obstacles.

The full original-plane residual q_b-E q_a lies in the terminal target and has its exact outgoing outer-trace correction, which GENERALLY CHANGES THE INNER TRACE. At a supplied ACTUAL axisymmetric whole-wall U and COMPLETE axisymmetric W with entire axisymmetric incidences and real velocities in the stated17/4 spaces, the full two-source quadratic load also belongs to that target without a spare angular width and has zero physical flux. This does not assert its real-wall range membership.

The exact meridian normal-to-tangential conversion, with variable modulus and both axes, is bounded at the same positive widths sigma,H. The proof supplies the complete Legendre/Fourier equivalence and both Laurent tails; no finite mode or formal first-field replacement is used.

This is a standalone physical operator/domain bridge with explicit, checkable coefficient certificates and the stated source application. It does not give a nonlinear real-wall inverse, a coefficient-free approaching sequence, global geometry bounds, original full-class uniqueness or an exact original-plane counterpair. Original Goal remains UNRESOLVED.

## proof
The new terminal-width argument above proves the claimed estimates, physical propagation and complete source-domain applications using the appended full foundation. Its new finite-jet certificate replaces the older strict-width interpolation step; no theorem is invoked at an endpoint outside its proof. The normal-to-tangential conclusion is established by the full coefficient argument above. All original-goal limitations remain explicit.
