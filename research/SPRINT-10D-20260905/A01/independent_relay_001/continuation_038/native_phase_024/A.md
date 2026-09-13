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
