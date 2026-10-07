Run_id: 20260917T170524Z_e73f5c11d6f8. Statement: # A complete-circle spherical-contact exclusion for the original plane

This is a scoped contact theorem, not full original-class injectivity. Fix the original k>0 and d in S^2 and the coefficient-one plane p(x)=exp(ik d dot x).

(A) For K>0 and an integer m, put M=1-4m^2. Consider formal complex Taylor series v(x,y) at (0,0), w=x+iy, satisfying

  (Delta_w+V)v=0,
  V=K/((1-w)^2(1-wbar)^2)+M/(1-wwbar)^2,

and having identically zero formal traces on the two real lines y=+x/sqrt(3) and y=-x/sqrt(3). Every nonzero such series has least degree n in 3N_{>0} and necessarily

  K=3m^2+6n^2+36n+165/4.                         (R)

For fixed K,m this space of formal series has complex dimension at most one and is spanned, if nonzero, by a series real in the real variables x,y. No convergence or existence of a nonzero formal series is asserted. The signed sixth-increment resonance is the exact rational-function identity

  nK(4K+3M-24n^2-144n-168)/[16(n+1)(n+2)(n+4)(n+5)].

(B) Let two equal spheres of radius R>0 have centers o +/- (sqrt(3)R/2)a, with |a|=1, and intersection circle Gamma. In cylindrical coordinates (rho,z,phi) about the oriented line through o in direction a, Gamma is rho=R/2,z=0. Let T be a sufficiently small full rotation-invariant tubular neighborhood of Gamma. Choose either one-sided region Omega_j in T bounded by sphere j. Let U_j be complex Helmholtz solutions smooth up to their respective spherical bands, zero on those bands, with all their one-sided ambient jets agreeing at every point of Gamma. Define their full azimuthal Fourier coefficients f_{j,m}(rho,z) on Omega_j. Each coefficient with m outside the finite set

  F_K={m in Z: there exists n in 3N_{>0} satisfying (R)}, K=(kR)^2,

vanishes on its connected meridian neighborhood. Each nonzero f_{j,m} is a constant complex multiple of a real function there. Thus each U_j is an actual finite Fourier sum on its own one-sided tube. This does not assume that the fields or their domains are globally rotation-invariant.

(C) Let D1,D2 be original admissible bounded open one-sided C-infinity obstacles, with connected exteriors and their actual outgoing sound-soft solutions U_j=p+s_j. Suppose there are spheres and a full tubular neighborhood T as in (B) such that

  boundary(D_j) intersect T = sphere_j intersect T,

with the usual one-sided obstacle property there. Suppose also that every point of Gamma lies in the closure of the unbounded component E of R^3 minus closure(D1 union D2). Then the two complete complex far fields cannot be equal. This holds for every original k,d, every R>0, either consistent local side of either sphere, and arbitrary admissible geometry and components outside T.

The full-circle spherical-band and accessibility conditions in (C) are genuine hypotheses. No assertion is made for merely a small spherical arc, arbitrary nonspherical contact circles, inaccessible cavities, or separated nested walls. No original admissible counterpair or full-class uniqueness theorem is asserted.
. Proof:
# Complete standalone dependency closure for S(A)-(C)

## Carrying finite-boundary-order lemma and its full proof

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.



# Complete proof and dependency boundary

All statements below concern the actual fixed k and the original coefficient-one plane when an incident field is used. The only previous carrying lemma is the finite boundary vanishing-order lemma B, included with its complete direct proof before this text in the submitted P. The code and exact rational output used in the signed identity are also included in P. No earlier verdict, conditional continuation theorem, physical fiber theorem, or numerical cutoff is a premise.

## 1. Actual local Fourier reduction

Write the circle radius as r0=R/2. Use cylindrical coordinates about the line through the sphere centers, with origin o at their midpoint. In a small tubular set T one has rho>0. The sphere meridians are the two intersecting circles

  rho^2+(z +/- sqrt(3)R/2)^2=R^2.

For definiteness the meridian tube can be a small disk about (r0,0), times the complete phi circle. Each choice of one side of one meridian is connected after shrinking the disk. Its three-dimensional rotation is the one-sided domain Omega_j. Nothing here requires the obstacle or field outside T to have this symmetry.

For a smooth Helmholtz solution on Omega_j, define

  f_{j,m}(rho,z)=(2pi)^(-1) integral_0^(2pi) U_j(rho,z,phi) exp(-im phi) dphi.

This is legitimate on the whole fixed meridian side, since the local domain is rotation-invariant. Differentiation under the integral and periodic integration by parts give the EXACT modal equation

  f_rhorho+rho^(-1)f_rho+f_zz+(k^2-m^2/rho^2)f=0.       (1)

The functions are smooth to their sphere meridians and have zero trace there. Equality of all the two fields' one-sided ambient jets on Gamma implies equality of every meridian derivative of these modal fields at (r0,0). Denote the shared formal meridian Taylor jet by J_m. Both zero trace identities hold for J_m, one from each field. The equation also holds to every Taylor order at that point. This use of jets does not extend a physical field into a missing quadrant or assume convergence of a smooth boundary Taylor series.

Conjugate by g=sqrt(rho)f. Direct differentiation of f=rho^(-1/2)g changes (1) into

  g_rhorho+g_zz+[k^2+(1/4-m^2)/rho^2]g=0.             (2)

Set zeta=(rho+iz)/r0 and w=(zeta-1)/(zeta+1). Then

  rho+iz=r0(1+w)/(1-w),
  |d(rho+iz)/dw|^2=R^2/|1-w|^4,
  rho=r0(1-|w|^2)/|1-w|^2.

These are real analytic nonsingular changes near (r0,0), whose image is w=0. The meridian circles |zeta +/- i sqrt(3)|^2=4 become the two real lines y=+/-x/sqrt(3). Indeed their equations become 4 Re(w) +/- 4 sqrt(3) Im(w)=0. The two-dimensional conformal Laplace rule applied to (2) gives exactly the equation in S(A), with K=(kR)^2 and M=1-4m^2. In particular the term containing m^2 is retained; no replacement by a planar Helmholtz equation is made. The full physical axes rho=0 are outside this local tube, so there is no axis singularity being ignored in the local reduction.

## 2. Formal parity and the first same-parity resonance for arbitrary n

Temporarily take K,M as formal real parameters. The potential is real analytic at 0 and even in y. In independent variables w,wbar its coefficient of w^p wbar^q is

  V_pq=K(p+1)(q+1)+M(p+1)1_(p=q).                  (3)

The Laplacian is 4 partial_w partial_wbar. A nonzero formal solution with both zero line traces has a least nonzero homogeneous term H_n. It has n>0, is harmonic, and vanishes on both lines. Put theta=pi/6. For H_n=c w^n+d wbar^n the determinant of its two line traces is a nonzero constant times sin(2n theta). Therefore n is a positive multiple of 3. Its one-dimensional leading harmonic space is generated by

  w^n+epsilon wbar^n,
  epsilon=+1 when n=3 mod6, epsilon=-1 when n=0 mod6. (4)

The first choice is real on real (x,y); multiply the second by 1/i to make it real. This normalization never changes a zero compatibility condition.

The whole formal solution splits into its even and odd y-reflection parts. Both separately satisfy the same equation and both zero traces, since reflection interchanges the two lines. Work with a nonzero part, whose leading term is (4) after division by its scalar coefficient. Its fixed reflection parity is epsilon. Only formal jets are reflected; no physical-domain symmetry of the field is asserted.

Put q0=exp(i theta). Since q0^(2n)=-epsilon, the trace at the positive ray of the parity-paired monomial

  w^(n+a) wbar^b+epsilon w^b wbar^(n+a)

divided by 2i q0^n is sin((a-b)theta). This elementary identity is the signed trace rule, valid for both parities. The negative ray trace follows from parity. Values on the opposite rays follow by homogeneity. The representation by these pairs may be redundant for small n; it is an additive representation, so coincident monomials are added with their full multiplicity.

We compute the homogeneous terms of degrees n+1 through n+6. If a term of degree n+a+b has paired coefficient C_ab, multiplication by the potential coefficient (3) and inversion of the Laplacian contributes the following particular term to degree n+a+b+p+q+2:

  -C_ab V_pq/[4(n+a+p+1)(b+q+1)]

times the pair with new indices (a+p+1,b+q+1). Symmetry V_pq=V_qp ensures that adding all p,q gives exactly the reflected companion as well. The denominator is never zero for n>0 and nonnegative indices.

At each increment j=1,...,5 add a homogeneous harmonic correction h_j times

  w^(n+j)+epsilon wbar^(n+j).

Its normalized trace is h_j sin(j theta), nonzero for 1<=j<=5. Thus its coefficient is uniquely minus the particular trace divided by sin(j theta). This accounts for ALL same-parity homogeneous freedom. At increment 3 the harmonic vanishing on both lines has the opposite parity, and belongs to the OTHER reflection part, rather than being a discarded parameter in this computation.

At increment 6 the homogeneous same-parity correction has zero trace. Its particular trace must therefore vanish. Normalize the even-increment sines by sqrt(3)/2. Exact substitution of (3) in the preceding recurrence gives

  R_n(K,M)=nK(4K+3M-24n^2-144n-168)
             /[16(n+1)(n+2)(n+4)(n+5)].             (5)

Here is a fully checkable exact evaluation specification, not an extrapolation from sampled n. Treat n as an indeterminate in Q(n). A dictionary key (a,b,h,j) denotes the paired monomial just defined, coefficient in Q(n), multiplied by K^h M^j. Start with key (0,0,0,0), coefficient1. At each increment apply exactly the displayed Laplace inverse to every lower term and every potential coefficient of the needed degree, then add the unique harmonic correction except at increment6. The included alg.py implements addition/multiplication/division in Q(n) by Fraction polynomial arithmetic, Euclidean polynomial gcd and exact division. Its run() is precisely this six-stage recurrence. The included check.py compares the resulting rational functions identically with (5), not by values of n; all assertions hold in the actual output check.json. After cancellation the common denominator is

  (n+1)(n+2)(n+4)(n+5)=n^4+12n^3+49n^2+78n+40.

The three nonzero coefficient numerators for K, KM, K^2 respectively are

  -(3/2)n^3-9n^2-(21/2)n, (3/16)n, (1/4)n.

These display every term of (5), including its sign, and are independent of epsilon by the exact trace identity. This is a finite symbolic proof for arbitrary n; no order cutoff on the full field has been imposed. The certificate source, output and arithmetic routines are appended in full for independent reproduction with standard-library Python. All its divisions are legitimate for positive n; normalized sine denominators are 1/2 or1 or the common nonzero sqrt(3)/2 which is canceled before arithmetic.

When K>0 and the original nonzero leading coefficient is restored, (5) must be zero. Substituting M=1-4m^2 yields exactly (R).

## 3. The formal solution space is at most a real line

For fixed real K>0 and integer m, the right side of (R) strictly increases with positive n. Hence at most one positive n can occur. If both reflection parts of a compatible formal jet were nonzero, each would have a leading degree satisfying (R). The leading harmonics for the two parities cannot have the same degree, by (4), which is a contradiction. Thus each nonzero jet has only the parity determined by its unique n.

If two compatible jets have the same leading coefficient, subtract them. A nonzero difference would have a larger least degree and would still satisfy the same equation and traces, contradicting uniqueness of n. Their difference is therefore the zero formal series. The complex dimension of the formal solution space is at most one. All coefficients of the equation and both traces are real in (x,y). After scaling a nonzero jet to have a real leading harmonic coefficient (using the real normalization of (4)), its imaginary part is another compatible jet with no leading term of that degree. The same argument makes that imaginary part identically zero as a formal series. This proves S(A) completely. No formal existence, convergence or actual singularity has been inferred from these necessary conditions.

## 4. From shared jets to actual full modes

The set F_K in S(B) is finite, since both 3m^2 and 6n^2 on the right side of (R) are nonnegative and n>=3. For m outside this set, J_m must be zero to all orders by the preceding argument and the real nonsingular gauge/map. Then the local three-dimensional lift

  H_m(rho,z,phi)=f_{j,m}(rho,z) exp(im phi)

is a Helmholtz solution on Omega_j, smooth to its sphere, with zero boundary trace and all ambient derivatives zero at any point of Gamma. This follows from the vanishing of every meridian derivative and from phi differentiation only multiplying by im. If it were nonzero, a nonzero real or imaginary component contradicts the full finite boundary-order lemma B supplied above. Hence f_{j,m} is actually zero on the connected meridian side. This holds for each integer m, not just for a finite truncation.

For an allowed m, if the common jet is flat the same reasoning applies. Otherwise section3 gives a constant complex phase beta such that the complete jet of exp(-i beta) f_{j,m} is real. The positive real gauge and the real analytic coordinate transformation preserve this assertion. Put h=Im(exp(-i beta) f_{j,m}); it is a real solution of (1), flat at (r0,0), zero on its sphere. The real Helmholtz lift h(rho,z) cos(m phi) on Omega_j is flat at a point of Gamma and has zero boundary trace. If h is nonzero, this lift is nonzero; lemma B rules that out. Thus f_{j,m} has constant phase on the actual local meridian side. Completeness of the Fourier basis, or uniqueness of Fourier coefficients in L2(S1), now gives the actual finite Fourier expansion of U_j at every meridian point. Smoothness permits differentiation. This proves S(B); it did not require reflecting a field through the sphere or summing formal series.

## 5. Physical equality supplies exactly the needed jets

Suppose for contradiction that the hypotheses in S(C) hold and the full far fields agree. The difference s1-s2 is outgoing outside an enclosing ball and has zero far field. To recall the precise elementary outgoing uniqueness fact used here: projecting an outgoing Helmholtz solution on a large sphere into all spherical harmonics gives radial factors a_lm h_l^(1)(kr); the independent angular far-field coefficients are nonzero constants times a_lm. Zero far field makes every a_lm zero. Completeness of spherical harmonics gives zero on the exterior of the ball. Interior unique continuation for the constant-coefficient Helmholtz equation then gives zero on the connected unbounded common exterior E. Thus U1=U2 there. These facts follow from separation of the radial Helmholtz ODE and analyticity of its solutions and do not identify fields in other common-exterior components.

Each physical U_j is smooth up to its C-infinity Dirichlet boundary. Locally this is the usual elliptic boundary regularity: flatten the smooth boundary, lift the smooth zero trace, and tangential difference quotients plus the equation successively control all normal derivatives; iteration gives H^s on smaller charts for every s and hence C-infinity. We use only this local regularity, not analyticity of the entire obstacle.

The hypotheses on T and one-sidedness make the local exterior side of each spherical band consistent around the connected circle. The intersection of these two sides is a single connected quadrant in the meridian disk, times S1, after the disk is sufficiently reduced. Both meridian circles are transverse at (r0,0). No other obstacle boundary is present in T. Consequently this local common exterior is a connected subset of G1 intersect G2. Accessibility Gamma subset closure(E) implies that it meets E, so it is wholly contained in E. Derivatives of U1,U2 agree at its interior points and, by one-sided smoothness, at their limiting points on Gamma to every order. Each full spherical band is zero for its own field. We may therefore apply the proved local statement (B).

This is the only use of the second actual physical wall. It supplies a complete independent trace constraint on the shared jet along the whole circle. A single critical circle, such as the one in phase034, supplies no such second line trace and is not covered by the conclusion.

## 6. Differential continuation of the local finite angular support

Let L=[a cross (x-o)] dot grad_x, the infinitesimal Euclidean rotation about the axis of centers. On T it is partial_phi. Its coefficients are globally polynomial and it commutes with Delta+k^2, because rotations are Euclidean isometries. This remains true on any open set: applying L differentiates a field locally, and does NOT require that the whole domain be preserved by rotations.

If F_K is empty, (B) makes U1 zero on an open subset of G1. Helmholtz unique continuation makes it zero throughout connected G1, contrary to U1=p+outgoing. Otherwise set

  P(s)=product_(m in F_K)(s-im).

The symmetric set F_K makes this a real monic polynomial. The actual local finite Fourier expansion shows P(L)U1=0 on Omega1. The expression P(L)U1 solves Helmholtz on all of connected G1, so it is zero throughout G1 by interior unique continuation. No rotational averaging of a field across a global obstacle is used.

We will need the following precise exterior estimate. If s is an outgoing smooth Helmholtz solution outside a ball, then for every fixed integer j>=0,

  L^j s(x)=O(1/|x-o|), uniformly in direction.        (6)

One direct proof uses the exterior Green representation on a sphere centered at o enclosing the obstacles. Its two fixed smooth Cauchy densities multiply Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its normal derivative in y. The outgoing radiation condition eliminates the outer-sphere term, by the standard radial outgoing expansion just described. All finitely many angular L_x derivatives of these kernels are O(1/r), uniformly for bounded y and r=|x-o| tending to infinity. To see the bound without a loss from the coefficients of L, write x=o+r omega and |x-y|=r|omega-(y-o)/r|. Any positive angular derivative of this distance is O(1), while the distance itself is comparable to r; the same holds after any fixed number of angular or bounded y derivatives. The product/chain rules give the asserted kernel bound, and differentiation under the fixed-sphere integral proves (6). This also proves the ordinary O(1/r) decay used below. Only decay, not any global boundary trace of a differentiated field, is required.

Write U1=p+s1 in the identity P(L)U1=0. By (6), P(L)p=O(1/r) at infinity. But

  Lp=ik b(x)p, b(x)=[a cross (x-o)] dot d.

For a monic polynomial of degree N>=1, P(L)p is p times a polynomial in x-o of degree at most N, with leading term (ik b(x))^N. This follows by induction: differentiating a polynomial by L preserves its degree, whereas multiplication by the nonzero linear b raises it by one. If d is not parallel to a, then b is a nonzero real linear form. Along a ray where b is nonzero, the leading term grows as r^N. Since |p|=1 for real x, this contradicts the O(1/r) bound. Thus d must be parallel to a.

In that case Lp=0 and P(L)p=P(0)p. The same bound forces P(0)=0, hence 0 in F_K. The remaining nonzero modes can be eliminated by the real polynomial

  Q(s)=product_(m>0, m in F_K)(s^2+m^2)/m^2,

with empty product1. It satisfies Q(0)=1 and Q(im)=0 for every nonzero m in F_K. Define the global differentiated field V=Q(L)U1 on G1. It is Helmholtz there and equals p+O(1/r) at infinity by (6). On Omega1 it is exactly the zeroth local Fourier coefficient f_10.

If f_10 vanishes, unique continuation makes V vanish everywhere, impossible for p+O(1/r). If it does not vanish, the actual constant-phase conclusion in (B) implies Im(exp(-i beta)V)=0 on Omega1 for some constant beta. This real Helmholtz solution must then vanish everywhere in connected G1. Along the ray x=o+r d outside an enclosing ball, however,

  Im(exp(-i beta)V(x))=sin(kr+k o dot d-beta)+O(1/r).

Choose a sequence of positive r tending to infinity on which the sine is1. This is a contradiction. We have used the exact incoming coefficient one; multiplying by the nonzero constant exp(ik o dot d) only shifts this displayed phase. There is no change of incidence and no assumption of global axial symmetry or a new physical boundary condition on V.

## 7. Main physical conclusion and limitation

The contradictions in section6 prove exactly S(C). All original geometric freedom outside the specified full-circle spherical bands is retained, as are outgoing radiation and both whole obstacle Dirichlet traces. No field has been equated in a bounded inaccessible cavity. There is no arbitrary prescribed load, finite-mode substitute for the outgoing field, or source deletion in this proof: finite local support is a derived consequence of the two actual wall constraints and the all-n identity.

This does not establish the complete original alternative. The first unsupported transfer would be to assert that an arbitrary exposed contact of a same-data pair supplies these full spherical bands. Neither the structural theorem from phase033 nor the critical-circle countertest from phase034 does that. Separated nested ambiguity is also unaffected. No existence or impossibility for those remaining configurations is asserted.

## 8. Primary-source grounding, exact relation to antecedents, reproduction

Cao, Diao, Liu and Zou, On nodal and generalized singular structures of Laplacian eigenfunctions and applications in R3, arXiv:1909.10174, Definition1.1 and Theorem2.7/proof, was read in complete relevant context from the full extracted primary PDF preserved in downloads/CDLZ.pdf and CDLZ.txt. Their nodal cells are interior flat planar cells extended inside the equation domain; their theorem assumes the angle alpha*pi avoids q*pi/p for every p<=N-1 and forces vanishing to order at least N, using determinants -2i sin(m alpha*pi). It is context only, NOT an imported theorem here: our angle is resonant, the physical fields initially lie on one-sided exterior domains, and the conformal equation has the nonconstant potential retained in (3). Its flat-constant-coefficient theorem cannot replace sections1--6. The complete finite-boundary-order proof B is included, rather than importing an unavailable theorem or old verdict.

Phase014's author EX calculated four leading orders at the exceptional equal-radius plus-distance contact and retained tangential amplitude derivatives. Those finite calculations are not premises of (5). The exact symbolic identity here covers arbitrary least n, and the complete-circle integer Fourier condition is then used in an actual global incoming-plane contradiction. The added full-circle band hypothesis must not be silently removed when comparing conclusions. Phase034's critical-circle example has only one actual wall locally and does not contradict the two-wall result.

Reproduce the sole new computational claim by putting the appended alg.py and check.py in one directory and running the installed standard-library Python on check.py. It uses exact Fraction rational functions; no installation, floating point, packages, cutoff limit, root finder or extrapolation is needed. The output must equal the included check.json mathematical fields. The procedure overwrites only its own check.json in a reproduction directory; all original submitted source/output bytes remain preserved. No Lean/Horizon formalization or original-goal final audit is claimed.


## Complete certificate alg.py

```python
from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).resolve().parent

def trim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return tuple(a)
def pa(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def pn(a):return tuple(-x for x in a)
def pm(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return trim(c)
def divmodp(a,b):
 a=list(trim(a));b=trim(b);q=[F(0)]*max(1,len(a)-len(b)+1)
 while len(a)>=len(b) and any(a):
  j=len(a)-len(b);v=a[-1]/b[-1];q[j]+=v
  for i,x in enumerate(b):a[i+j]-=v*x
  a=list(trim(a))
 return trim(q),trim(a)
def gcd(a,b):
 while any(b):a,b=b,divmodp(a,b)[1]
 return tuple(x/a[-1] for x in a)
class R:
 def __init__(self,a=0,b=1):
  a=trim(tuple(map(F,a)) if isinstance(a,(list,tuple)) else (F(a),))
  b=trim(tuple(map(F,b)) if isinstance(b,(list,tuple)) else (F(b),))
  assert any(b)
  g=gcd(a,b);a,ra=divmodp(a,g);b,rb=divmodp(b,g);assert not any(ra) and not any(rb)
  lead=b[-1];self.a=tuple(x/lead for x in a);self.b=tuple(x/lead for x in b)
 def __bool__(self):return any(self.a)
 def __add__(a,b):
  if not isinstance(b,R):b=R(b)
  return R(pa(pm(a.a,b.b),pm(b.a,a.b)),pm(a.b,b.b))
 __radd__=__add__
 def __neg__(a):return R(pn(a.a),a.b)
 def __sub__(a,b):return a+-b
 def __mul__(a,b):
  if not isinstance(b,R):b=R(b)
  return R(pm(a.a,b.a),pm(a.b,b.b))
 __rmul__=__mul__
 def __truediv__(a,b):
  if not isinstance(b,R):b=R(b)
  return R(pm(a.a,b.b),pm(a.b,b.a))
 def out(a):return {'num':[str(x) for x in a.a],'den':[str(x) for x in a.b]}
 def eval(a,n):
  return sum(x*F(n)**j for j,x in enumerate(a.a))/sum(x*F(n)**j for j,x in enumerate(a.b))
def add(d,key,v):
 if v:
  d[key]=d.get(key,R())+v
  if not d[key]:del d[key]
def sin_norm(delta,stage):
 # sin(delta*pi/6), dividing by sqrt(3)/2 for even stage.
 assert (delta-stage)%2==0
 delta%=12
 if stage%2:return {1:F(1,2),3:F(1),5:F(1,2),7:F(-1,2),9:F(-1),11:F(-1,2)}[delta]
 return {0:F(0),2:F(1),4:F(1),6:F(0),8:F(-1),10:F(-1)}[delta]

def run():
 # Branch monomials z^(n+a) zbar^b plus epsilon times the reflected monomial.
 # key(a,b,h,j) carries K^h M^j with coefficient rational in symbolic n.
 Q={0:{(0,0,0,0):R(1)}}; stages=[]
 for degree in range(1,7):
  part={}
  for prev,terms in Q.items():
   vd=degree-2-prev
   if vd<0:continue
   for a0 in range(vd+1):
    b0=vd-a0
    vs=[(1,0,F((a0+1)*(b0+1)))]
    if a0==b0:vs.append((0,1,F(a0+1)))
    for (a,b,h,j),v in terms.items():
     aa=a+a0+1;bb=b+b0+1
     for dh,dj,f in vs:add(part,(aa,bb,h+dh,j+dj),-v*f/R([4*bb*aa,4*bb]))
  trace={}
  for (a,b,h,j),v in part.items():add(trace,(h,j),v*sin_norm(a-b,degree))
  stages.append({'increment':degree,'trace':{str(k):v.out() for k,v in sorted(trace.items())}})
  if degree<6:
   sn=sin_norm(degree,degree)
   for (h,j),v in trace.items():add(part,(degree,0,h,j),-v/sn)
   Q[degree]=part
  else:
   return trace,stages

```

## Complete certificate check.py

```python
import sys
sys.dont_write_bytecode=True
from alg import *
trace,stages=run()
den=R([40,78,49,12,1]); fac=R([0,1])/(16*den)
expected={(1,0):fac*R([-168,-144,-24]),(1,1):3*fac,(2,0):4*fac}
assert set(trace)==set(expected)
for key in trace:assert not (trace[key]-expected[key])
factors=R([1,1])*R([2,1])*R([4,1])*R([5,1])
assert not (den-factors)
out={'status':'EXACT_RATIONAL_FUNCTION_IDENTITIES_VERIFIED','formal_variables':['n','K','M'],'all_n_not_interpolation':True,'trace':'n*K*(4*K+3*M-24*n^2-144*n-168)/(16*(n+1)*(n+2)*(n+4)*(n+5))','n_domain':'positive multiples of3','K_domain':'K>0','mode_M':'1-4*m^2, m integer','necessary_relation':'K=3*m^2+6*n^2+36*n+165/4','equivalence':'nonzero leading coefficient times trace is zero','coefficient_identities':{str(k):v.out() for k,v in sorted(trace.items())},'finite_stages':'increments1 through6, with arbitrary symbolic n; no discarded same-parity free coefficient before n+6'}
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode());print(json.dumps(out,indent=2))

```

## Complete certificate check.json

```json
{
  "status": "EXACT_RATIONAL_FUNCTION_IDENTITIES_VERIFIED",
  "formal_variables": [
    "n",
    "K",
    "M"
  ],
  "all_n_not_interpolation": true,
  "trace": "n*K*(4*K+3*M-24*n^2-144*n-168)/(16*(n+1)*(n+2)*(n+4)*(n+5))",
  "n_domain": "positive multiples of3",
  "K_domain": "K>0",
  "mode_M": "1-4*m^2, m integer",
  "necessary_relation": "K=3*m^2+6*n^2+36*n+165/4",
  "equivalence": "nonzero leading coefficient times trace is zero",
  "coefficient_identities": {
    "(1, 0)": {
      "num": [
        "0",
        "-21/2",
        "-9",
        "-3/2"
      ],
      "den": [
        "40",
        "78",
        "49",
        "12",
        "1"
      ]
    },
    "(1, 1)": {
      "num": [
        "0",
        "3/16"
      ],
      "den": [
        "40",
        "78",
        "49",
        "12",
        "1"
      ]
    },
    "(2, 0)": {
      "num": [
        "0",
        "1/4"
      ],
      "den": [
        "40",
        "78",
        "49",
        "12",
        "1"
      ]
    }
  },
  "finite_stages": "increments1 through6, with arbitrary symbolic n; no discarded same-parity free coefficient before n+6"
}
```



Use AGENTS.md to verify the above proof for the statement.