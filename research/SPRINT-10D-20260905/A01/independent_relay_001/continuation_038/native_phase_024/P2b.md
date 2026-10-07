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


# Complete actual wall/flux foundation (frozen B2 full text)

# Actual analytic real-wall symbol test after the outgoing propagation argument

This is new author work OUTSIDE req1. It uses the COMPLETE outgoing proof P, not its verdict. The purpose is to test the next actual derivative after establishing its source domain. No singular physical pair is assumed to exist.

## 1. Complete physical derivative and analytic domains

Use the actual geometry, certified width and outgoing propagation of P. Suppose the ACTUAL inner-obstacle total field U=q+s for a globally entire axisymmetric incidence q is given. The outer trace need not already vanish for the derivative calculation; the double-zero case is included. Put gamma_a=partial_nu U on the whole inner wall and gamma_b=partial_nu U on the whole outer wall, in their own conformal angular parameters. Assume enough spare widths, as in P section5, so gamma_a and gamma_b are holomorphic multipliers on slightly larger ellipses than sigma and T. These bounds follow for the actual field by applying P at slightly larger admitted widths; they are not independently chosen normal factors.

The complete derivative under independent real normal graphs, for fixed incidence, is
D(h_a,h_b)=-E(gamma_a h_a)+gamma_b h_b,                 (20)
from real A_sigma^p x real A_T^p to complex A_T^p viewed as a real space. To prove (20), pull the actual exterior problem back by a compactly supported real normal deformation of the inner wall. Differentiating its true variational inverse and subtracting the transport gradient gives a Helmholtz outgoing Eulerian field with inner trace -gamma_a h_a. Exterior uniqueness gives -E(gamma_a h_a) on the outer wall. Differentiating the independent outer normal evaluation adds gamma_b h_b. This works also at nonzero outer residual; a tangential reparametrization is not introduced. Real wall smoothness follows from positive angular widths. Entire-incidence variations add their full responses qdot_b-E qdot_a.

Write f^#(mu)=conjugate(f(conjugate(mu))) and f_R=(f+f^#)/2, f_I=(f-f^#)/(2i). These are REAL coefficient functions. At a complex mu, f_R(mu) and f_I(mu) are not the ordinary real and imaginary parts of the complex number f(mu). This distinction will be retained in the symbol.

## 2. Full Legendre multiplier reduction, with no finite tail approximation

Identify A_sigma^p unitarily with l2(N0) by coefficients e^(sigma l)(l+1)^p f_l. In orthonormal Legendre coordinates multiplication by mu has Jacobi entries
a_l=(l+1)/sqrt((2l+1)(2l+3)), a_l->1/2.
If S e_l=e_(l+1), its conjugated matrix therefore differs compactly from
(e^sigma S+e^(-sigma)S*)/2.
The difference is compact because it is a finite sum of weighted shifts whose weights tend to0. Hence, for every polynomial f, multiplication has, modulo compact operators, the Toeplitz symbol
f(x_sigma(z)), x_tau(z)=(e^tau z+e^(-tau)z^(-1))/2, |z|=1. (21)
Products of finite Laurent Toeplitz matrices agree with multiplication of symbols modulo finite rank (only finitely many rows encounter the left endpoint). A holomorphic multiplier on a slightly larger ellipse is approximated in the weighted operator norm by polynomials using the full coefficient majorant in P section3. Its symbols converge uniformly as well. Thus (21) holds for the complete analytic multiplier, not only a finite polynomial.

Let M_f denote multiplication by f. On A_sigma^p,
Q^(-N) M_f Q^N
has exactly the same conjugated entries as M_f acting on A_T^p, T=sigma+L. Its Toeplitz symbol is f(x_T(z)). No width or polynomial half-power is dropped. In particular coefficient conjugation commutes with these real diagonal weights.

P proves K=K0+compact and K0->Q^(1/2) at high degree; thus
K=Q^(1/2)I+compact on A_sigma^p.                        (22)
Use h_b=Q^N v with real v in A_sigma^p, and normalize the output by Q^(-N). The full physical propagation identity is
E=M_1^(-1/2)Q^N K Q^(1/2)M_Q^(1/2).
Equations (21)--(22) show that the complexification of the real operator (20), split into its real/imaginary coefficient components, is a 2x2 block Toeplitz operator modulo compact operators, with symbol
M(z)= [ -Q G(z) a_R(x_sigma(z)) , b_R(x_T(z));
         -Q G(z) a_I(x_sigma(z)) , b_I(x_T(z)) ],        (23)
where a=gamma_a, b=gamma_b, and
G(z)=M_1(x_T(z))^(-1/2) M_Q(x_sigma(z))^(1/2).
All gauge factors here have REAL coefficients and are holomorphically nonzero on their respective ellipses. Thus G never vanishes. Compact complex remainders remain compact after splitting their coefficient real/imaginary parts and complexifying the real Hilbert operator. No normal derivative has been divided out.

The exact determinant criterion is
Delta_sigma(z)=a_R(x_sigma(z)) b_I(x_T(z))
                          -a_I(x_sigma(z)) b_R(x_T(z)). (24)
In particular, replacing coefficient Schwarz conjugation in (24) by pointwise conjugation at complex x_tau would be a different, incorrect test.

## 3. Fredholm criterion and its actual scope

The actual real-wall derivative (20) is Fredholm between these stated analytic spaces if and only if Delta_sigma(z) is nonzero for EVERY |z|=1.

Here is the required Toeplitz argument in full used scope. A continuous matrix symbol C on the circle defines T_C by Fourier multiplication followed by projection onto nonnegative indices. Its norm is at most sup||C||. Approximate continuous symbols uniformly by finite Laurent polynomials. For the latter, T_C T_D-T_(CD) is finite rank; passage to the uniform limit makes it compact for continuous symbols. If det C never vanishes, C^(-1) is continuous and T_(C^-1) is a two-sided inverse modulo compact operators. Such a parametrix gives finite-dimensional kernel and cokernel and closed range: if unit vectors perpendicular to a finite-dimensional exceptional subspace had images tending0, the identity-plus-compact relation would make a subsequence converge to a nonzero kernel vector, a contradiction. Apply the same argument to the adjoint. This proves Fredholmness.

Conversely suppose C(z0)v=0 for a unit vector v. Choose normalized vectors supported on long index intervals far from index0 with coefficients z0^(-n)v. For any fixed Laurent polynomial matrix, away from the finitely many end coordinates its action is exactly multiplication by C(z0); end errors tend0 as interval length grows. Uniform approximation by Laurent polynomials proves ||T_C f_n||->0. These f_n are weakly zero and have unit norm, and compact perturbations send them to0. A Fredholm operator has a lower bound off a finite-dimensional kernel, contradicted by this sequence. Thus no compact perturbation is Fredholm when det C vanishes. The same result for the real operator follows by complexification: finite-dimensional kernel/cokernel and the closed-range estimate are equivalent for a bounded real Hilbert operator and its complexification. Equations (23)--(24) give the stated result.

Any FINITE collection of entire incidence controls adds a finite-dimensional domain with finite-rank response. If Delta_sigma vanishes, this finite extension is still not Fredholm: the preceding weakly-zero wall sequence, with zero control coordinates, contradicts a Fredholm lower bound. If Delta_sigma is nonzero, such a finite extension is Fredholm; it may or may not be onto. To see the latter assertion directly, its range is the old closed finite-codimension range plus a finite-dimensional space, its kernel is a finite-dimensional extension of the old kernel, and both defects remain finite. No assertion that a chosen finite collection removes every cokernel coordinate is made.

This is an ACTUAL analytic derivative criterion; it is not the equal-Sobolev nonclosedness argument from phase022. Its principal symbol involves the actual field normals at two different complex ellipses, and every lower-degree and radiation remainder remains in the compact operator. A zero of an individual normal on the REAL wall was never divided out. Such zeros are allowed; (24) is the exact test in the stated analytic spaces. If (24) is nonzero, the full two-component operator, not a scalar division, handles those points. If (24) vanishes, this is failure of this Fredholm formulation, not physical nonexistence or actual residual nonmembership.

## 4. Executed full physical base calculation

We check (24) on the actual l0/l3 auxiliary base, not on arbitrary normal functions. Define at k=1
T0=(-15+sqrt(160pi^2-375))/4,
a=-pi+sqrt(pi^2+T0), b=a+2pi, Q=a/b,
phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
U=phi0+(u+i v)phi3 P3, v!=0.
The identity phi_l=-i H_l(a)j_l+i j_l(a)H_l gives a globally entire incidence and an outgoing field. The l0 field vanishes at both radii. For l3 use
r^4 j3=(15-6r^2)sin r+(r^3-15r)cos r,
r^4 y3=-(15-6r^2)cos r+(r^3-15r)sin r.
Since b-a=2pi, their determinant vanishes exactly when
15(a^2+b^2)-75ab-225-6a^2b^2=0,
which is 2T0^2+15T0+75-20pi^2=0. Thus both WHOLE physical spheres are zero. Also 0<a<pi: that quadratic is negative at0 and positive at3pi^2, increasing on positive T, so T0<3pi^2. Consequently Q<1/3 and j0(a)>0, making the outgoing l0 coefficient nonzero. The auxiliary incidence is not the original plane.

The actual normals are
gamma_a=gamma(1+(u+iv)P3), gamma=-1/a^2,
gamma_b=alpha+beta(u+iv)P3,
alpha=-1/(ab), beta=-1/(b^2 E3), E3=H3(b)/H3(a).
The outer derivatives follow from the same radial Wronskian. E3 is REAL and nonzero because the real pairs (j3,y3) at a,b are proportional at their common zero determinant and H3 never vanishes. Moreover the exact finite formula gives
|H3(r)|^2=r^(-2)[1+6/r^2+45/r^4+225/r^6].
This strictly decreasing bracket implies |E3|<Q and hence |beta|>|alpha|.

For these actual normals (24) becomes
Delta_sigma(z)=gamma v[beta P3(x_T(z))-alpha P3(x_sigma(z))]. (25)
The u terms cancel EXACTLY; no signed term is dropped. For r=e^tau,
P3(x_tau(z))=(5r^3 z^3+3r z+3r^(-1)z^(-1)+5r^(-3)z^(-3))/16.
In the Laurent polynomial in brackets in (25), the leading z^3 coefficient has modulus at least
(5/16)|beta|e^(3T)(1-1/27).
The sum of moduli of all OTHER coefficients is at most
(5/16)|beta|e^(3T)[(3/5)(1/9+1/81)+1/729+(11/5)/27].
Here T>log3, sigma>=0, |alpha/beta|<1 and e^(-3L)<1/27. The bracket is less than1/5, whereas 1-1/27>9/10. Thus the leading term strictly dominates the entire remaining Laurent sum on |z|=1. Delta_sigma has no circle zero for EVERY sigma>=0 with admitted width T. This is a complete all-mode analytic test and no old finite certificate is rerun.

The same nonvanishing persists under sufficiently small perturbations of the ACTUAL normals and geometry in the respective multiplier norms, by uniform convergence of (23)--(24). This last assertion is continuity, not a newly constructed physical family. The previously established local family is an antecedent; its existence is not re-proved or counted here.

For the already fixed general k and axis d, scale these auxiliary spheres by 1/k and rotate their axis to d. The field U(k R^T x) solves the original-frequency Helmholtz equation; both normal derivatives acquire the SAME positive factor k, so Delta acquires k^2 and its nonvanishing is unchanged. Incidence remains explicitly auxiliary, outgoingness and whole zero traces are preserved, and the far field is transformed by k^(-1) and the common rotation. No original-plane pair is claimed by this normalization.

## 5. Actual nonlinear flux coordinate and the base component index

The criterion handles a whole-wall point without requiring a normal phase to stay in a half-plane. At such a point gamma_b is not identically zero, since zero value and zero normal on the whole outer wall would make U zero by continuation. Set g0=i gamma_b as a FIXED function of the outer reference parameter at that point, and
ell0(f)=Im integral_(Gamma_b,base) f conjugate(gamma_b)dS.
Then ell0(g0)=integral |gamma_b|^2 dS>0. Let pi be the bounded real projection
pi f=f-g0 ell0(f)/ell0(g0)
onto Y0=ker ell0. There is no pointwise normal division.

For nearby ACTUAL inner-zero solutions and nearby whole outer surfaces, pull the outer residual F, its actual normal gamma_b,new and area density back to the fixed parameter. If pi F=0, then F=c g0 for a real c. The actual shell flux is
0=integral Im(conjugate(F)gamma_b,new)dS_new
  =c integral Im(conjugate(g0)gamma_b,new)dS_new.
The last integral tends to -integral |gamma_b|^2 dS, so remains nonzero locally. Hence c=0. Conversely F=0 implies pi F=0. This proves an EXACT nonlinear equivalence of the projected and full whole-boundary equations on a genuine neighborhood of the ACTUAL field, with the usual continuity of the real outgoing solution and its normals. No field with a nonzero discarded trace is accepted as a pair. Critical normal zeros are retained, and no terminal winding or constant-phase assumption is used.

At the base point, ell0 annihilates the full wall derivative and every entire-incidence response. For the inner term use Green's identity with conjugate U on the shell:
integral_b E f conjugate(gamma_b)=integral_a f conjugate(gamma_a).
For real h_i both resulting products gamma_i h_i conjugate(gamma_i) are real. For an entire incidence response, the actual inner-zero Helmholtz field gives zero outer pairing by the same identity. Thus projecting out g0 deletes exactly one genuine cokernel direction whenever the derivative is Fredholm. It raises its real Fredholm index by1.

For completeness the base index can be computed without a finite-core certificate. In (23) the base G=1. The constant row operation row1 minus (u/v)row2 makes the first row (-Q gamma,alpha). Eliminate the lower-left entry by the bounded triangular Toeplitz row operation with multiplier v P3(x_sigma), and then eliminate the constant upper-right entry by a constant column operation. Modulo compact operators this reduces to a nonzero constant and the scalar Toeplitz symbol v[beta P3(x_T)-alpha P3(x_sigma)]. Its leading z^3 term strictly dominates the rest by section4. Homotoping the rest to zero keeps the operator Fredholm and leads to a nonzero multiple of S^3, whose kernel is0 and cokernel has dimension3. The index is therefore -3.

Here is the finite-dimensional reason index is locally constant, if needed instead of importing an index theorem. For a Fredholm operator split domain into its finite kernel and a closed complement, and target into its closed range and finite cokernel. On the complementary block the operator is an isomorphism; small perturbations keep it invertible. Eliminating that block leaves a finite rectangular matrix from the old kernel to old cokernel. Its kernel dimension minus cokernel dimension equals the difference of those fixed finite dimensions. Thus the Fredholm index is unchanged locally, and along a compact continuous path by finitely many neighborhoods. A compact-perturbation path stays Fredholm by its same invertible-modulo-compact parametrix. This proves the claimed index calculation.

Consequently every point in the same operator-norm-continuous admitted elliptic component has unprojected index -3; at a whole-wall point the exact nonlinear flux projection has derivative index -2. Adding two real finite incidence/base parameters, irrespective of their ranks, makes this linearized index0, while possibly leaving a finite kernel and finite cokernel. Their solvability is not asserted by index counting. The already established local inverse with two controls is an antecedent, not a new consequence of a dimension count.

## 6. Concrete downstream use and the first unsupported step

P proved that the actual full plane residual and, at an actual whole-wall solution with a supplied full W, the actual quadratic source belong to the admitted analytic target. Equations (23)--(24) now prove when the actual real-wall operator there has ONLY FINITELY MANY analytic obstructions, without assuming a chosen augmented inverse exists. The base check shows this criterion is satisfied at the true nonconstant-phase base, including its complete source field; it is not an arbitrary-load model.

At any admitted actual point satisfying (24), one can take the orthogonal projections onto the finite kernel/cokernel and restrict D to the kernel complement. The resulting map onto its closed range has a bounded inverse. Therefore the exact second-order source R2 of P, plus finite incidence responses BQ_j, has a real-wall solution if and only if
Pi_coker[R2+sum_j d_j BQ_j]=0.                          (26)
The invertible complement then gives the full real velocities. This is a complete fixed-point LINEAR reduction, not a nonlinear Lyapunov-Schmidt theorem on an unproved common neighborhood. The actual flux functional vanishes on R2 as P proves, but (26) may contain other analytic functionals. Their values have not been computed at a new singular physical point, and no theorem that arbitrary finite entire controls remove them all is asserted.

For nonlinear continuation one still needs a common actual analytic geometry/source domain and parameter estimates, then either a solvable finite-dimensional reduced relation or an alternative physical argument. No physical point outside the established local family is created by (24). No uniform lower bound on Delta or certified H along a path toward t=1 is obtained. Hence this test advances the analytic derivative structure, but not the original endpoint sequence or full-class uniqueness. Original Goal remains UNRESOLVED.


# Actual local nonlinear solution relation through a Fredholm point

## 1. Exact assertion and scope

Assume an ACTUAL real analytic axisymmetric nested two-whole-wall solution U0=q0+s0 with nonzero outgoing s0, at the original fixed k,d, is given. Its meridian geometry (Phi0,Q0) satisfies the finite-jet terminal certificate proved in A, at width H0 with sigma0=H0-log(1/Q0)>0. Require the actual coefficient-Schwarz determinant of the real-wall derivative to be nonzero on its unit circle at that width. No particular finite incidence augmentation is assumed invertible. No additional singular physical pair is assumed to exist.

Let lambda in a finite real-dimensional neighborhood of lambda0 parametrize a specified C2 family q_lambda of globally entire AXISYMMETRIC Helmholtz incidences, with C2 dependence uniformly on every complex compact used here, and q_lambda0=q0. It can be the given finite incidence formula containing the exact coefficient-one p, but no parameter reaching p is presumed to belong to the small neighborhood.

Then there are a positive width H_infty<H0, finitely many real kernel coordinates alpha, and finitely many real mismatch coordinates z, with the following property. For every sufficiently small (lambda-lambda0,alpha) there is a unique sufficiently close augmented geometry (Phi(lambda,alpha),Q(lambda,alpha)) and z(lambda,alpha) on the retained H_infty domain satisfying the actual projected outer-trace equation and the prescribed kernel coordinates defined below. These depend continuously on the finite parameters. The actual original whole-wall solution relation in this neighborhood is EXACTLY z(lambda,alpha)=0. At such zeros the incidence is exactly q_lambda, both complete boundaries vanish, the common scattered field is the true outgoing nonzero field, and the two real admissible obstacles stay distinct.

The coordinates z are components of the actual outer mismatch, NOT freely prescribed incidences or physical fields. No claim that z has a zero for every lambda is made. This theorem supplies a local reduction through failure of a chosen finite augmentation, rather than assuming that failure is physical breakdown. It does not give global roots, compactness or t->1 geometry bounds.

## 2. Complete physical derivative and finite bordering

Let X_h be the real Laurent-coefficient space for meridian increments Xi, with squared norm sum_(n in Z) e^(2h|n|)(|n|+1)^(1/2)|Xi_n|^2, together with the real increment dQ. Real coefficients enforce the fixed axial convention. Let Y_h be complex A_h^(1/4) viewed as a real space. The exact normal-to-meridian equivalence in A identifies X_h with the two real normal spaces at sigma=h-log(1/Q),h, including the variable modulus. The inverse multiplier wPhi' has no zeros in the stated domain. There is no missing imaginary constant: conjugation symmetry makes f0 real.

For every nearby REAL geometry and incidence, let U=q_lambda+s be the TRUE inner-obstacle solution and
F(Phi,Q,lambda)=U|outer=q_lambda,b-E q_lambda,a.
This is the actual full trace, not a separately supplied load. The inner trace is always zero. Differentiating its real variational problem gives the outgoing Eulerian field with inner value -gamma_a h_a and the complete entire-incidence response. In a conformal parameterization the full geometry derivative is
DF[Xi,dQ]=-E(gamma_a h_a)+gamma_b h_b+T_b dot grad_Gamma F. (N1)
Here gamma_i=partial_nu U are the actual normals, and T_b is the actual outer tangential component generated by Xi. The inner transport term vanishes because the entire inner trace is zero. Formula(N1) follows by differentiating U(X_b) and splitting the full vector velocity into its normal and tangential components. All geometric factors and both axes are retained. This is not the derivative with the tangential term silently discarded.

At the base F=0, so the last term is zero. The appended full phase023 B2 proves the exact analytic Fredholm symbol reduction and the physical nonlinear flux projection, with its underlying outgoing compact remainder now supplied at equality-width by A. Its multiplier polynomial approximation at the terminal boundary is also valid here: finite C32 coefficient bounds yield summable weighted coefficient tails with every polynomial power used below; thus the slightly-larger-ellipse approximation used in that historical proof is replaced by its convergent finite-regularity version. The Jacobi entries and Toeplitz products themselves are unchanged.

Let g0=i gamma_b,0 as a FIXED reference-parameter function,
ell0(f)=Im integral_(Gamma_b,0) f conjugate(gamma_b,0)dS,
pi f=f-g0 ell0(f)/ell0(g0), Y_h^0=ker ell0.
The full proof of the exact nonlinear flux equivalence is appended in B2: for actual nearby inner-zero solutions, pi F=0 implies F=c g0 and the actual shell flux is c times an integral near -integral |gamma_b,0|^2, hence c=0. It involves no pointwise normal division, and remains valid when normal derivatives have critical zeros.

Let L0=pi DF0:X_H0 ->Y_H0^0. It is Fredholm by the exact determinant hypothesis. Choose finite coefficient functionals ell=(ell_1,...,ell_nu) that form coordinates on its finite kernel. Such choices exist because finite coefficient projections separate any finite set of linearly independent vectors. Choose finitely many vectors g_j=pi P_j^fin, where P_j^fin are finite complex Legendre polynomials considered over the reals, whose classes form a basis of the cokernel. Polynomial density and finite-dimensionality justify this choice. Their number is mu. Then
B0(x,z)=(L0 x-sum_(j=1)^mu z_j g_j, ell(x))             (N2)
is an isomorphism X_H0 x R^mu ->Y_H0^0 x R^nu.
Indeed the cokernel coordinates first determine z, the closed-range inverse determines x modulo the kernel, and ell determines the remaining kernel component. This proves both surjectivity and bounded injectivity of the BORDERED map. No surjectivity of the physical incidence controls was assumed.

## 3. Actual uniform moving-geometry estimates

We give the required operator estimates rather than assume a nonlinear inverse. Write ||.||h,32 for the sum of the suprema of (w partial_w)^j Phi, 0<=j<=32, on the two circles |w|=e^(+/-h), with the actual finite gauge/extension bounds from A. The reference real embedding has a positive separation and nondegenerate derivative on its compact real shell. Small C1 perturbations remain real embeddings with separated walls: use inverse-coordinate neighborhoods for nearby pairs of points and the positive minimum separation for pairs outside those neighborhoods. The same argument applies to the reference real exterior collar and its cutoff extension. Strict complex coefficient/gauge and resolvent certificates remain valid under sufficiently small h,32 perturbations by the explicit rational formulas and the resolvent identity.

There exist epsilon,rho>0 and constants C such that, for h in I=[H0-epsilon,H0], Q close to Q0, lambda close to lambda0 and ||Phi-Phi0||h,32+|Q-Q0|<rho:
(a) F is C2 as a map of these finite-derivative geometry variables into Y_h, with its second remainder bounded by C times the squared h,32 increment.
(b) Its ACTUAL full derivative(N1), expressed on X_h, is bounded, and after diagonal weight identification it differs from its base version at the same h in operator norm by at most C(||Phi-Phi0||h,32+|Q-Q0|+|lambda-lambda0|).
(c) The bordered full derivative
B(Phi,Q,lambda)(x,z)=(pi DF[x]-sum z_j g_j,ell(x))
is invertible with one uniform bound for all these geometries and widths.

Here is the complete source of these assertions. The finite-jet coefficient maps are rational expressions in finitely many derivatives of Phi and Q with bounded nonzero denominators. They are C2 into the C12 coefficient norms in A. The exterior inverse and B_Phi-B0 are C2 with the proved terminal gain, by A sections2--4. These estimates also hold at the finite higher polynomial powers used to control source normals.

The increasing-weight integral operator may be put on the fixed interval v in [0,1] by s=log Q+v log(1/Q), and conjugated to a fixed coefficient Hilbert space by e^(w(s)N). Its normalized kernels and their first two Q derivatives have the same bounded and compact angular estimates as in A. To verify the potentially dangerous high-degree terms, the full radial series in the carrying foundation are differentiated on the fixed positive radial compact interval. Their normalized dominant products are a bounded scalar times 1/(l+1), multiplied by exponentials of either zero angular rate, -2l L|v-v'|, or -2l L v'; boundary-lift terms have rate -2l L(1-v). Here L=log(1/Q) stays in a compact positive interval. Differentiating twice introduces only factors (l eta)^j e^(-2l L eta), j<=2, eta>=0, and derivatives of bounded scalar coefficients. Their suprema are bounded; their radial integrals have the same bounds. The dominant regular/outgoing propagation ratio has its growing exponential canceled EXACTLY by its prescribed weight and has leading scalar Q^(v/2); differentiating its complete remaining series gives bounded terms, because the full series ratios are O(1/l) with differentiated uniform majorants. Finitely many low degrees have nonzero Hankel denominators on the positive radial compact and are treated directly. No divergent derivative of a separately unnormalized Q^(-N) is used.

Normalized multipliers have the same first two Q derivatives: differentiating the weight conjugation inserts at most two powers of the matrix index difference. A Legendre mode of degree j has bandwidth j. The finite retained angular derivatives yield weighted Legendre coefficient decay sufficient for summing the resulting j^2 factors and the row/column polynomial weights. Concretely, after rotation a coefficient with 20 spherical derivatives has coefficients bounded by C e^(-w j)(j+1)^(-20+1/4); replacing Y_j by P_j costs only (j+1)^(1/2). The row/column bound is C(2j+1)(j+1)^|p|e^(wj), with at most j^2 extra factors. This is summable for every p used here (p<=17/4). The C32 meridian norm supplies those coefficient derivatives after the finitely many gauge differentiations. Width restriction only decreases these bounds. This proves operator C2 dependence of the actual integral equation with respect to geometry and Q in the stated norms.

At the base the identity-minus-compact inverse is bounded. It is uniformly bounded for h in a sufficiently small interval I: normalized multipliers depend continuously on h by their summable finite-mode approximations; normalized Green kernels by their displayed exponentials; the actual boundary remainder has a UNIFORM positive gain from A. For that remainder, finite output-degree projections approximate it uniformly, while each finite output row is continuous in h by dominated convergence of its input coefficients (h is bounded below by a positive number). Hence the complete integral operator and its inverse are norm-continuous in h. A finite cover of I and then a sufficiently small operator-norm perturbation give uniform inverse bounds in the stated geometry neighborhood. The usual identities for the first and second inverse derivatives give the C2 estimates, not just pointwise solvability.

The entire q_lambda traces are C2 in these geometry norms and in higher polynomial target norms, because the complete entire Taylor series converges with derivatives on the compact complex image of the retained geometry. Applying the just-proved propagation estimates gives U at polynomial power17/4 and its full normals at13/4, with local Lipschitz dependence. The normal multipliers in(N1) consequently converge in operator norm on the low spaces. The same-width Fourier equivalence in A implies the elementary Sobolev multiplication bounds at these exponents by convolution and Cauchy-Schwarz: the high factor's weighted Fourier coefficients, and the required finite differentiated factors, are summable. The tangential coefficient map is bounded at the SAME width. At the physical base F=0; its tangential derivative in the needed multiplier norm is O(||Phi-Phi0||h,32+|Q-Q0|+|lambda-lambda0|). This follows from the higher polynomial source estimate and differentiation on a positive-width ellipse; division by sin(theta) is harmless there as proved in A. Thus the actual tangential term in(N1) is small in operator norm. It has not been omitted.

These facts prove(a) and(b). They also show the full base operator in(N2), after diagonal identifications, is norm-continuous as h varies: the normal maps, scalar gauges, exact outgoing operators and finite vectors/functionals all have the continuity just shown. For the projected target there is a small bundle identification to make explicit. Write W_h for diagonal normalization of Y_h, e_h=ell0 W_h^(-1), and v_h=W_h g0; e_h(v_h)=ell0(g0)>0. Both are norm-continuous in h, using the finite high polynomial regularity of g0 and the exponentially decaying physical integral functional. On ker(e_H0), the map J_h=I+v_h(e_H0-e_h)/e_h(v_h) takes values in ker(e_h), equals identity at H0 and is an isomorphism for h close to H0 by a Neumann series. This identifies Y_h^0 with a fixed space. The stated continuity of the bordered operator uses this identification as well as the diagonal weights. Shrink epsilon so it stays uniformly invertible on I. Shrink rho so (b) gives a norm-small perturbation of that bordered inverse. A Neumann series proves(c). This is a local construction from the ACTUAL physical base, not a hypothesis of uniform inverse bounds along a global branch. Critical field normals were not divided out.

## 4. A convergent actual iteration with finite derivative loss

For every 0<delta<min(1,epsilon) and every Laurent increment x in X_h, Cauchy-Schwarz on its COMPLETE coefficients gives
||x||_(h-delta,32) <= C delta^(-34)||x||X_h.           (N3)
For example sum n^j |Xi_n| e^((h-delta)|n|) is bounded by ||Xi||X_h times the square root of sum (|n|+1)^(2j-1/2)e^(-2delta|n|); its integral bound is at most C_j delta^(-j-1/4), and the safe common power34 covers j<=32, the constant mode and dQ. No high-frequency cutoff or derivative-free estimate is substituted.

Fix small finite parameters lambda and alpha. Solve the augmented ACTUAL equation
R(Phi,Q,z;lambda,alpha)
 =(pi F(Phi,Q,lambda)-sum z_j g_j, ell(Phi-Phi0,Q-Q0)-alpha)=0. (N4)
Let h0=H0 and choose delta_n=c/(n+1)^2 with sum delta_n=epsilon/2. Set h_(n+1)=h_n-delta_n and h_infty=H0-epsilon/2>0, also keeping sigma=h-log(1/Q) uniformly positive. Start at Phi0,Q0,z=0. The initial error is at most C(|lambda-lambda0|+|alpha|) in Y_H0 x R^nu.

At stage n, use the ACTUAL full bordered derivative from section3, at width h_n, to solve
B(Phi_n,Q_n,lambda)(x_n,dz_n)=-R_n.
It has ||x_n||X_hn+|dz_n|<=C e_n. Update Phi,Q,z by those increments. At the smaller width h_(n+1), (N3) makes the geometry increment C32-small provided C delta_n^-34 e_n is small. The actual Taylor formula of section3 applies on that smaller domain; its first derivative is precisely the restriction of the operator used at h_n, by the physical formula and polynomial density. Therefore
e_(n+1)<=C delta_n^-68 e_n^2.                         (N5)
The finite coordinate equation is linear and has no additional remainder. Both real normals and the tangential residual are included in this actual derivative.

For an explicit convergence check use logarithms:
b_(n+1)>=2 b_n-log C-68 log(delta_n^-1), b_n=-log e_n.
The series sum_(n>=0)2^(-n-1)[log C+68 log(delta_n^-1)] converges, since log(delta_n^-1)=O(log(n+1)). Choosing b0 above this sum plus a positive eta gives b_n>=eta 2^n. Thus e_n decays doubly exponentially, and sum delta_n^-34 e_n can be made smaller than rho/2 by taking the finite parameters sufficiently small. This proves inductively that every REAL geometry stays in the actual certified neighborhood and each derivative inverse exists.

The sums of increments converge in the retained C32 norm at h_infty, using(N3) and h_n-h_infty>=delta_n. Their limit is real and holomorphic at every strictly interior point of the retained annulus, with C32 endpoint bounds. On the real physical shell it is C-infinity, remains embedded with separate inner/outer walls and Q bounded away from0 and1. The actual solution map is continuous there by section3, so R tends to0 and(N4) holds for the limit. Its scattered field is the TRUE inner outgoing solution for q_lambda. No prescribed exterior load or singular exterior source has been introduced.

Every step depends continuously on the finite parameters, and the above convergence is uniform on a sufficiently small finite parameter ball. Thus the limiting geometry and z are continuous. No unsupported claim of a continuous zero selection of z is made.

## 5. Completeness of the finite relation and physical consequences

Uniqueness of the augmented solution holds in a sufficiently small retained C32 neighborhood. Given two solutions with the same lambda,alpha, the straight segment of their meridian coefficients, Q and z stays in that neighborhood. Integrating the ACTUAL derivative of(N4) along the segment gives a bounded operator uniformly close to the fixed bordered isomorphism at h_infty. It is invertible by a Neumann series, so the difference is zero. This argument uses section3 at the limiting width and does not assume uniqueness of the unaugmented physical relation.

If z(lambda,alpha)=0, equation(N4) gives pi F=0; the exact actual shell-flux argument in the appended full B2 gives F=0 on the WHOLE outer boundary. The inner trace was already zero. Thus the inner and outer obstacles form a genuine same-scattered-field pair for the SPECIFIED globally entire incidence q_lambda. Their boundedness, one-sided analytic boundaries, connected exteriors and distinctness follow from the retained real shell geometry. The common outgoing part stays nonzero, since the true physical far-field map is continuous under these small real deformations and was nonzero at the base. One can fix a sphere enclosing the neighborhood and use the exact outgoing expansion to see that its boundary Cauchy trace and far field depend continuously on the real exterior inverse.

Conversely any actual nearby whole-wall pair in this chart for q_lambda has pi F=0 and defines alpha through the fixed finite kernel coordinates. It solves(N4) with z=0, and uniqueness identifies it with the constructed augmented solution. Therefore the actual physical relation is precisely the finite equation z(lambda,alpha)=0. The vectors g_j merely record mismatch and are never treated as actual incidences.

If a complete compatible first field W and real first velocities are prescribed at the base, choosing the derivative of the finite kernel coordinates to equal ell of that geometry direction makes the augmented first derivative agree with it whenever its finite mismatch derivative is zero. The linear isomorphism(N2) proves this, and exterior uniqueness identifies the COMPLETE first field from its entire qdot and whole inner trace. This observation does not assert that the higher finite mismatch coordinates vanish or construct a new physical path with that first field.

## 6. Downstream test and exact remaining implication

The theorem establishes a common ACTUAL nonlinear relation in a positive-width geometry domain, even if a particular two-incidence-control inverse becomes singular. Its proof uses finite-dimensional bordering and all-mode convergent iteration; it is not the old linear quotient equation renamed. The kernel/cokernel may be nontrivial, and zeros of the finite relation may fail to continue in a chosen parameter direction.

The base l0/l3 example in the appended B2 makes the hypotheses nonvacuous: its finite-jet exterior certificate is spherical and its determinant is nonzero at every admitted positive width. Its existence and prior physical local families are antecedents, not new discoveries. This application does not force a root at a distant plane parameter, nor produce a new physical singular point. No global lower bound on the certificates, geometry or a finite-map degree has been proved.

The actual downstream task is now the finite relation of an ACTUAL physical component, together with geometry control along it. Treating an arbitrary finite polynomial as this relation or assuming a nonzero degree from the base index would be false reasoning. The original first open arrow remains an actual coefficient-free approaching sequence with the required global geometric bounds. No original full-class uniqueness or exact original-plane pair is claimed.


# Main complete local physical relation theorem

## statement
# Actual local nonlinear relation at a certified analytic Fredholm physical point

The complete terminal-width actual exterior theorem in S/P is included in full as a carrying proof, together with the exact physical real-wall determinant and flux foundations. Assume an ACTUAL nonzero-scattered-field, axisymmetric nested two-whole-wall solution (Phi0,Q0,U0=q0+s0) at the original fixed k,d. It satisfies the finite C32, gauge, real geometry and explicit finite-jet complex exterior coefficient/resolvent certificate at width H0 with H0-log(1/Q0)>0. Its ACTUAL real-wall coefficient-Schwarz determinant is nowhere zero at that width. No particular finite entire-incidence augmentation is assumed surjective, and no new singular physical solution is assumed to exist.

For any specified finite real-parameter C2 family of globally entire AXISYMMETRIC Helmholtz incidences q_lambda through q0, there is a positive retained width, a finite set of kernel coordinates alpha and finite mismatch coordinates z, and a unique sufficiently close augmented geometry (Phi(lambda,alpha),Q(lambda,alpha),z(lambda,alpha)) solving the exact augmented ACTUAL inner-scattering/outer-trace equation defined in the complete proof. They depend continuously on the finite parameters.

The nearby ACTUAL whole-wall physical solution relation in that chart is EXACTLY z(lambda,alpha)=0. At these zeros both real analytic entire boundaries vanish, the obstacles stay distinct with connected exteriors, incidence is exactly q_lambda, and the common scattered field is the true outgoing nonzero field. The finite z are residual coordinates, not replacement incident waves. No assertion that z has a zero for each lambda, a continuous selection of such zeros or a global degree is made.

The proof supplies the actual normalized moving-geometry and varying-modulus estimates, finite bordering of the full derivative including the outer tangential residual, a convergent shrinking-width iteration controlling retained finite geometry derivatives, and the nonlinear actual flux equivalence. It does not use an abstract residual in place of the physical map or omit critical normal zeros. A compatible prescribed COMPLETE first field is retained at first order under the precise kernel-coordinate choice stated in the proof; its higher physical integrability is not asserted merely from compatibility.

This is a local physical continuation framework through failure of a chosen augmentation. It does not construct the required coefficient-free sequence approaching the exact coefficient-one plane, prove global geometry bounds, prove full-class original uniqueness or produce an original-plane counterpair. Original Goal remains UNRESOLVED.

## proof
The complete source and terminal-width arguments and the actual wall/flux foundation precede the full nonlinear construction. Sections2--5 of that construction prove the uniform full physical derivative and nonlinear-map bounds, convergent real iteration, and exact finite physical relation in the stated domain. Every limitation is retained; no original endpoint or global sequence is asserted.
