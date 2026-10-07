# Complete author proof of the uniform two-translate claim

This proof is for the exact restricted statement in STATEMENT.md. It uses the original k,d and coefficient-one p throughout. The optical/averaging part is OLD; the issue settled here is uniform real-wall closure over all complex weights, including weights tending to a translation as epsilon tends to zero. No prior acceptance is a premise.

## 1. Definitions, complete field and regular source data

Put K=kR=7. The spherical functions are normalized by

j0(t)=sin(t)/t,
j1(t)=sin(t)/t^2-cos(t)/t,
y0(t)=-cos(t)/t,
y1(t)=-cos(t)/t^2-sin(t)/t,

and f_(l+1)=(2l+1)f_l/t-f_(l-1) for f=j,y. Differentiating the recurrence gives the spherical radial equation and the Wronskian

j_l y_l'-j_l' y_l=t^-2.

In particular h_l(t)=j_l(t)+i y_l(t) never vanishes for real t>0. The complete formulas used below are

j_l(t)=t^l sum_(m>=0) (-t^2/2)^m/[m!(2l+2m+1)!!],

h_l(t)=(-i)^(l+1) exp(it)/t
 sum_(m=0)^l (l+m)!/[m!(l-m)!] (i/(2t))^m,

|h_l(t)|^2=sum_(m=0)^l
 [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] t^(-2m-2).          (1.1)

The first two follow by induction from the normalization and recurrence. For the third, multiply the finite polynomial and its conjugate. Equivalently, substitute H=j_l^2+y_l^2 into the third-order equation obtained by differentiating the radial equation; with H=sum s_m t^(-2m-2), its coefficients satisfy

s0=1,
s_(m+1)=[(2m+1)(l-m)(l+m+1)/(2(m+1))]s_m,

giving(1.1). Thus all its coefficients are positive and its last coefficient is[(2l-1)!!]^2.

With D_l=(2l-1)!! and D_0=1 these formulas imply

|j_l(t)|<=t^l exp(t^2/[2(2l+3)])/(2l+1)!!,
D_l t^(-l-1)<=|h_l(t)|<=D_l t^(-l-1)exp(t), t>0.       (1.2)

For the first inequality bound each successive Bessel-series denominator factor below by2l+3. For the upper Hankel bound, reverse its finite polynomial about the leading singular term: its relative degree-j coefficient is at most t^j/j!, and sum those coefficients. The lower bound is the last term of(1.1). These exact positive-real formulas and derivations were read in C098 PROOF sections1/6A; source identifiers there are paper_id DLMF-Ch10, equation identifiers10.53.1,10.49.1/10.49.6,10.49.17/10.49.18, arXiv not applicable. Their statements and conventions actually used are printed here; no numerical part of C098 is imported.

Rodrigues' formula and integration by parts give the Legendre expansion

exp(it mu)=sum_l (2l+1)i^l j_l(t)P_l(mu).

For example its l-th coefficient is(2l+1)(it)^l/[2^(l+1)l!] times integral_(-1)^1 exp(it mu)(1-mu^2)^l dmu; expansion of the exponential and elementary beta integration give exactly the first series above. Bounds(1.2) justify the full expansion.

The U of STATEMENT therefore has exactly the indicated plane term, zero complete trace at r=R, and the outgoing scattered series

s(x)=-sum_l(2l+1)i^l [j_l(K)/h_l(K)]h_l(kr)P_l(t),
r=|x|, t=d.x/r.

On every compact real punctured annulus, its l-th summand is bounded by a fixed constant times

(2l+1)K^(2l+1)/[(2l+1)!!(kr_-)^(l+1)],

where r_->0 is the inner radius. The ratio tends to zero. Differentiation costs polynomial factors in l and positive-radius denominators. Thus every derivative converges on slightly smaller annuli. Local real analyticity also follows directly: near any real x!=0 choose the analytic branch of sqrt(x.x). On a small complex neighborhood its modulus is bounded below, while the finite Hankel polynomial and P_l on bounded complex arguments have at most an additional fixed exponential-in-l majorant. The displayed factorial denominator still dominates, proving locally holomorphic convergence. No singularity is introduced in real space away from0.

The outgoing property of the SUM, not just individual terms, follows from the finite Hankel polynomial: for kr>=t0>0 its polynomial coefficients and fixed derivatives are dominated by their positive coefficient sum at t0, leaving the same summable factorial bound. The uniform farfield and its derivatives can therefore be taken termwise. Write

s(r omega)=exp(ikr)f(omega)/r+O(r^-2).

The full f is smooth and depends only on d.omega. It is nonzero: either j0(K)!=0, or sin(K)=0 and j1(K)=-cos(K)/K!=0, so one complete angular coefficient of f is nonzero. All source coefficients, including the zero sectors forced by exact symmetry, remain as in the full series.

The exterior Dirichlet condition and radiation identify this field as the actual sphere response. No physical value inside the sphere is presumed; the displayed punctured-space formula is the auxiliary continuation used below.

Its actual normal at the sphere is

q(t)=-i/(kR^2) sum_l (2l+1)i^l P_l(t)/h_l(K).           (1.3)

This follows from j_l'h_l-j_l h_l'=-i/K^2. The same factorial bounds show q real analytic in t; its zeroth Legendre coefficient is nonzero. Choose t0 in(-1,1) with q(t0)!=0 and set

nu0=t0 d+sqrt(1-t0^2) a/|a|,
a_n=a.nu0=|a|sqrt(1-t0^2)>0,
q0=q(t0), Q=|q0|, alpha=arg(q0).                       (1.4)

This is a fixed regular ray independent of epsilon and c. The proof needs no numerical selection or minimum-normal assertion over the whole sphere.

## 2. The old optical condition reduces all complex weights to one compact circle

If an entire candidate wall encloses the shifted singularities, W has homogeneous Helmholtz on its own exterior and is the original p plus outgoing scatter. Any such C^2 zero-wall field obeys

Im f_W(d)=k/(4pi) integral_S2 |f_W(omega)|^2 domega.     (2.1)

For normalization, integrate the imaginary part of Green's identity on the full exterior truncated by a large sphere. The complete material wall contributes zero. The incident self flux integrates to zero and scattered self flux tends to k||f_W||_2^2. Angular integration by parts gives

integral_S2 exp(iL d.omega)H(omega)domega
=2pi/(iL)[exp(iL)H(d)-exp(-iL)H(-d)]+O(L^-2)

for the smooth farfield amplitudes used here. In the incident-scattered cross term its leading imaginary part is-4pi Im f_W(d); the backward terms combine into a real number. This proves(2.1). No outgoing assumption is made for the total field. The same identity holds for the seed f.

The translates are exact: p(x+epsilon a)=p(x-epsilon a)=p(x), and their full farfields are exp(ik epsilon omega.a)f(omega) and exp(-ik epsilon omega.a)f(omega). Put w=2c-1 and tau=k epsilon omega.a. Then

f_W(omega)=[cos(tau)+i w sin(tau)]f(omega),
f_W(d)=f(d).                                          (2.2)

Reflection in the plane perpendicular to a reverses tau and preserves d.omega, hence preserves |f|^2. The odd cross term integrates to zero. Consequently

||f_W||_2^2-||f||_2^2
=(|w|^2-1) I_epsilon,
I_epsilon=integral_S2 sin^2(k epsilon omega.a)|f|^2.     (2.3)

For every epsilon!=0, I_epsilon>0: f is nonzero on some open patch; the zeros of the sine factor have empty interior on the sphere. Thus(2.1)-(2.3) force |w|=1. This uses the COMPLETE response and gives no sufficiency for a wall.

This step is explicitly OLD actual-average/optical geometry. C089 USER_ATTACHMENT AppendixA2 gives the average defect and A3 the secant restriction; its convention has f_old=4pi f here. Neither the identity nor the positive-average obstruction is the new content of this candidate. Its purpose is to reduce every potentially physical complex c, including unbounded trial weights, to the compact set w=exp(i phi), phi in R/(2pi Z).

## 3. A jointly analytic real root on a uniform product neighborhood

For |w|=1 define

W_(epsilon,phi)(x)
=[(1+exp(i phi))/2]U(x+epsilon a)
 +[(1-exp(i phi))/2]U(x-epsilon a).

For r near R and epsilon sufficiently small, r nu0 plus or minus epsilon a stays away from0. Section1 therefore makes this expression jointly real analytic in(epsilon,phi,r) and periodic in phi. Set

F(epsilon,phi,r)=Re(exp(-i alpha)W_(epsilon,phi)(r nu0)).

At epsilon=0, F is independent of phi, F(0,phi,R)=0 and F_r(0,phi,R)=Q>0. First choose delta in(0,R/4) so F_r(0,phi,r)>3Q/4 throughout |r-R|<=delta. Compactness of the phase circle and continuity then give a common epsilon interval on which F_r>Q/2 there. At epsilon=0 the values at R-delta and R+delta have opposite strict signs; after shrinking the SAME epsilon interval, those signs persist for every phase.

It follows by monotonicity and the intermediate value theorem that for every parameter pair in this product neighborhood there is a UNIQUE real root

r=r(epsilon,phi) in(R-delta,R+delta).

The real-analytic implicit-function theorem applies at every such pair since F_r>0. Uniqueness makes the resulting local analytic functions agree on overlaps and makes them2pi-periodic. Thus r is a single jointly real-analytic function on an epsilon interval times the entire phase circle. This construction establishes a uniform neighborhood; it is not a separate fixed-phase IFT with uncontrolled constants.

Define the real-analytic periodic imaginary residual

g(epsilon,phi)=Im(exp(-i alpha)W_(epsilon,phi)(r(epsilon,phi)nu0)). (3.1)

Every complex zero of W on this ray within the annulus must occur at this unique real root and must have g=0.

## 4. Exact translation roots and the first epsilon derivative

At epsilon=0, r(0,phi)=R and g(0,phi)=0 for every phi. At phi=0 the field is exactly U(x+epsilon a), and at phi=pi it is exactly U(x-epsilon a). Put |a_t|^2=|a|^2-a_n^2. Their sphere intersections with the chosen positive ray are exactly

r_+(epsilon)=-epsilon a_n+sqrt(R^2-epsilon^2|a_t|^2),
r_-(epsilon)=+epsilon a_n+sqrt(R^2-epsilon^2|a_t|^2).     (4.1)

Shrink the epsilon interval so the square roots are real and both radii lie in the uniform annulus. U vanishes on the ENTIRE original sphere, so these are complex zeros of the corresponding translated fields. By Section3's uniqueness they coincide with r(epsilon,0) and r(epsilon,pi). Therefore

g(epsilon,0)=g(epsilon,pi)=0                            (4.2)

for all small epsilon, EXACTLY, not only to a finite Taylor order.

On the original sphere, grad U=q nu, because its whole trace is zero. Hence(a.grad U)(R nu0)=a_n q0. Differentiating the field at epsilon=0 gives

partial_epsilon W_(0,phi)(R nu0)=exp(i phi)a_n q0.

Differentiating F(epsilon,phi,r(epsilon,phi))=0 now yields

r_epsilon(0,phi)=-a_n cos(phi).

The full complex derivative evaluated at the real root is consequently i q0 a_n sin(phi), and

g_epsilon(0,phi)=Q a_n sin(phi).                        (4.3)

All derivatives are from the complete correlated source. No arbitrary Cauchy loading, removed mode, finite-difference approximation or candidate matched pair appears.

## 5. Analytic factorization and uniform nonvanishing, including moving weights

Since g(0,phi)=0, analytic division in the epsilon coordinate gives

g(epsilon,phi)=epsilon g1(epsilon,phi),

with g1 jointly analytic and periodic. Equivalently g1=integral_0^1 g_epsilon(t epsilon,phi)dt, which is analytic on a slightly smaller product neighborhood. For epsilon!=0, (4.2) gives g1(epsilon,0)=g1(epsilon,pi)=0; continuity gives those identities at epsilon=0 too.

Near phi0=0 or pi (and hence2pi), use a local real coordinate phi-phi0. The identity g1(epsilon,phi0)=0 for ALL epsilon implies, by analytic division,

g1(epsilon,phi)=(phi-phi0)A(epsilon,phi)

with A jointly analytic. Also sin(phi)=(phi-phi0)B(phi), where B is analytic and nonzero at phi0. Thus H=A/B is jointly analytic there. Away from these endpoints put H=g1/sin(phi). The definitions agree on overlaps and preserve periodicity. This proves the GLOBAL factorization on the product with the phase circle:

g(epsilon,phi)=epsilon sin(phi)H(epsilon,phi).           (5.1)

By(4.3), H(0,phi)=Q a_n wherever sin(phi)!=0, and the same equality holds at the endpoints by continuity. Q a_n>0 is independent of phi. Uniform continuity on a compact phase circle therefore supplies one epsilon0>0 such that

H(epsilon,phi)>Q a_n/2>0

for every phase and |epsilon|<epsilon0. Equation(5.1) now implies, for0<|epsilon|<epsilon0,

g(epsilon,phi)=0 if and only if sin(phi)=0.             (5.2)

No fixed-phase lower bound on |sin(phi)| was used. Thus(5.2) remains valid for any epsilon-dependent phase, including one approaching0 or pi faster than every power of epsilon. The proof does not require that such a selected phase path be continuous or differentiable.

## 6. Source enclosure, complete geometry and the ray contradiction

Shrink epsilon0 further so epsilon0|a|<min(R-delta,delta/2), and so all bounds used above hold. The only possible real singularities of W lie at plus or minus epsilon a. If E contains0 and its entire boundary lies in R-delta<|x|<R+delta, then B_(R-delta)(0) is contained in E: an initial segment from0 to any point of that ball cannot first leave E without a boundary point of radius<R-delta. Thus BOTH singularities are inside E, uniformly in c.

If one prefers smooth compact sources, choose once a cutoff source for U-p inside a ball of radius rho<R-delta, with positive spare clearance. Its existence is exact: cut off s to zero near0 and to itself outside rho, then set sigma=-(Delta+k^2)s_cutoff; the outgoing convolution Phi_k*sigma equals s_cutoff. For epsilon0 sufficiently small the two translated supports stay in B_(R-delta). Their c-weighted sum is the exact source of W-p outside that inner ball. No artificial source lies in the true exterior of E. This representation is optional; the punctured-space field already proves the same source-free exterior assertion.

The unit incident p is unchanged by the transverse shifts and by the sum c+(1-c)=1. The scattered part is outgoing with every angular mode. Hence a full zero wall would permit the complete exterior Green identity used in Section2; no field is extended physically through a solid and no hidden fluid equality is imposed.

Now fix any E satisfying the statement. Because it is bounded, contains0 and is open, the chosen ray r nu0 has a first exit radius r_*>0; formally take the supremum of initial radii whose whole segments lie in E. The exit belongs to the boundary. By the ENTIRE-boundary annulus assumption, R-delta<r_*<R+delta. The full wall condition gives W(r_*nu0)=0.

Section2 forces w=exp(i phi). Section3 forces r_*=r(epsilon,phi), and Section5 then forces phi=0 or pi. These give w=1 or-1 and hence c=1 or0. This proves the claimed exclusion UNIFORMLY over all complex c.

For these two exceptions the translated balls centered at-epsilon a or+epsilon a respectively contain0 for the chosen interval, have connected smooth material/boundary/exterior, and their whole boundaries lie in the annulus because |epsilon a|<delta/2. Their fields have complete zero trace by exact translation of U. This proves the converse without claiming uniqueness of all their possible zero surfaces.

## 7. Limits and reproducibility

The proof is a complete restricted source-generator statement: first-wall closure near the current sphere, uniformly over complex two-translate weights. It does not solve the actual A/B gain defect of015, exclude a second wall for U, or establish any full CB/SC terminal conclusion. It supplies no numerical constants, finite-step matching scheme or farfield stability estimate. The old optical average restriction remains old; the additional analysis is the jointly analytic root, exact endpoint zeros and uniform quotient H.

Reproduction is entirely analytic: reconstruct the complete source with(1.1)-(1.3), apply the full Green identity and exact translation multiplier, construct the monotone real root uniformly on the circle, check the exact translated roots(4.1), and perform the two analytic divisions in Section5. No scalar sign certificate, radius scan, finite-mode field, numerical solver, new service, external retrieval or model consensus is used. Independent review and verification are not part of this author proof and have not occurred at its freeze.
