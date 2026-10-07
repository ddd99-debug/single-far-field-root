# Complete proof of the phase014 curvature obstruction

## Scope, conventions and dependencies

The selected exact statement is S.md. The proof is local only after the original physical solutions and their exact common unbounded exterior have been identified. We do not identify fields in a disconnected bounded common-exterior component, remove a surface source, assume convergence of smooth boundary Taylor series, or replace the plane by an auxiliary incidence.

All new algebra below is exact. The only carrying result reused from a frozen phase is the qualitative smooth-boundary finite-order lemma. Its COMPLETE proof is included immediately below, deterministically extracted from phase009/N.md between the Lemma 1 and Lemma 2 headings into B.md. The source and extracted bytes are recorded in dep.json. We inspected the proof, including the signed boundary term, displaced centers and harmonic lift. Neither a prior verdict nor the phase009 fiber-finiteness theorem is a premise. No phase013 theorem or certificate is required.

Basic physical PDE facts used here have the following precise scope. A smooth homogeneous Dirichlet Helmholtz solution on one side of a smooth boundary is smooth up to every relatively compact boundary patch. One can obtain this by flattening the graph, tangential difference quotients for the uniformly elliptic equation, using the equation to solve for the second normal derivative, and iterating the argument with differentiated smooth coefficients; local Sobolev embedding gives all finite derivatives. Real Helmholtz solutions are analytic in the open domain: the harmonic lift exp(kt)u(x) is harmonic in four dimensions and its local Poisson formula gives a convergent interior power series. Thus a real component zero on an interior open set is zero on the connected domain, by overlapping analytic balls. The same statements apply separately to real and imaginary parts.

Equal outgoing far fields imply equality of scattered fields outside a ball: expand the outgoing solution there in spherical harmonics times h_l^(1)(kr); its far-field coefficients are nonzero fixed multiples of the same expansion coefficients. A zero far field makes every coefficient zero. Interior analytic continuation then gives equality on E, the unbounded connected common exterior, and only there. Outgoing fields from a bounded smooth obstacle satisfy s=O(1/|x|) uniformly on large real spheres. Hence Re U is not identically zero: on x=t e with e perpendicular to d it tends to one as t tends to infinity. These facts retain the exact plane amplitude and imply the nonzero hypothesis of the boundary lemma on every physical boundary chart.

## Primary grounding and exact applicability

The following sources ground the method; their more general theorems are not substituted for the proofs below.

1. paper_id BG1605.02363: A. Banerjee and N. Garofalo, Quantitative uniqueness for elliptic equations at the boundary of C^{1,Dini} domains, arXiv:1605.02363, Theorem 1.1. In the paper a bounded connected C^{1,Dini} domain has boundary-normal modulus with finite integral against dr/r. For a bounded real weak W^{1,2} solution of div(A Du)=V u, uniformly elliptic Lipschitz A with fixed ellipticity/Lipschitz constants, V in W^{1,infinity} with norm at most M, continuous zero data on a boundary portion containing boundary(Omega) intersect B_2(x0), and sup_(Omega intersect B_1(x0)) |u|>=1, the theorem gives sup_(Omega intersect B_r(x0)) |u|>=B r^{C(1+sqrt(M))} for small r; constants depend on the stated geometry, ellipticity and solution upper bound. The constant-coefficient smooth-boundary qualitative specialization is the fully proved lemma below. The local graph, not a possibly nonsmooth mismatch chamber, is where it is applied. The source PDF/text are frozen in phase009; its theorem, shifted-center first variations and dyadic iteration were inspected. No uniform bound over obstacles or eigenvalue simplicity is used.

2. paper_id CDLZ1909.10174: X. Cao, H. Diao, H. Liu and J. Zou, On nodal and generalized singular structures of Laplacian eigenfunctions and applications in R^3, arXiv:1909.10174, Definition 1.1 and Theorem 2.7 with its complete proof. Their generalized eigenfunction means an interior solution of -Delta u=lambda u, lambda>0, on an open set; a nodal plane means a relatively open flat cell with zero trace, continued within that open set. For two such nodal planes making angle alpha*pi, if alpha is different from q/p for every 1<=p<=N-1 and 1<=q<=p-1, N>=3, their theorem forces the stated vanishing order to be at least N. Its proof uses spherical expansion and determinants -2i sin(m alpha pi). Right angles are excluded by that theorem's nonresonance assumption. It is a flat, constant-potential theorem; it cannot be applied to our Kelvin potential by retaining only the transformed planes. We instead prove the variable-potential compatibility below. CDLZ.pdf/CDLZ.txt and dl.json preserve the newly retrieved primary paper and exact download. This comparison is diagnostic, not an imported spectral black box.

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


## Lemma 2: all-order perpendicular-plane jet compatibility

Use coordinates (X,Y,Z). Write normalized shared edge coefficients as

 c_ij(Z)=(partial_X^i partial_Y^j v)(0,0,Z)/(i! j!),
 P_m(X,Y;Z)=sum_(i+j=m) c_ij(Z) X^i Y^j.

They are smooth functions of Z. It is enough that these coefficients are shared by the two smooth one-sided solutions; no solution on a full three-dimensional neighborhood or convergent Taylor series is needed. The boundary traces imply P_m(0,Y;Z)=P_m(X,0;Z)=0 for every m. Differentiate the PDE to the edge from either side. If V_l is the degree-l transverse Taylor polynomial of V, the resulting polynomial identities, for every m>=0, are

 Delta_XY P_(m+2) + partial_Z^2 P_m + sum_(l=0)^m V_l P_(m-l)=0.       (10)

These are identities of finite jets. Products use normalized Taylor coefficients, so there are no missing binomial factors. Their Z derivatives are legitimate because the edge coefficients come from smooth traces on an interval.

Suppose that some P_m is not identically zero as a coefficient family on I, and choose the least such degree n. Necessarily n>=2. Equation (10) at degree n-2 says Delta_XY P_n=0, since all smaller families and their Z derivatives vanish identically. A homogeneous harmonic polynomial in two variables of degree n has the form r^n[A(Z) sin(n theta)+B(Z) cos(n theta)]: substitute r^n h(theta) into the polar Laplacian to obtain h''+n^2 h=0. The two zero axes force B=0 and sin(n*pi/2) A=0. Hence n is even and

 P_n=A(Z) Im(X+iY)^n,                                      (11)

with A not identically zero. This polynomial is odd in X and odd in Y. The same homogeneous argument at degree n+1 gives P_(n+1)=0, since a homogeneous harmonic polynomial of odd degree cannot vanish on both perpendicular axes.

We need the next coefficient, rather than discarding it. At degree n the recurrence is

 Delta_XY P_(n+2)=-(partial_Z^2+V_0)P_n.

The right side is odd in each transverse variable. Decompose the polynomial P_(n+2) into its four parities under X->-X and Y->-Y. Each part still vanishes on both axes, because the original polynomial does. The Laplacian preserves both parities. Every part except the odd-odd one is therefore harmonic and vanishes on both axes. Since n+2 is even, the homogeneous harmonic polynomials with those traces are multiples of Im(X+iY)^(n+2), which are odd-odd. All other parity parts are zero. Consequently P_(n+2) is odd-odd. This conclusion allows its complete free homogeneous part and all tangential derivatives.

Now set W equal to the even-even part of P_(n+4). Take the even-even part of (10) with m=n+2. The term partial_Z^2 P_(n+2) and V_0 P_(n+2) are odd-odd. The term V_1 P_(n+1) is zero. Terms with l>=3 multiply a family of degree below n and are zero. In V_2 P_n, the pure X^2 and pure Y^2 terms preserve odd-odd parity, while the XY term switches it to even-even. Therefore the COMPLETE remaining equation is

 Delta_XY W=-V_XY(0,0,Z) A(Z) X Y Im(X+iY)^n.               (12)

The mixed coefficient in V_2 is V_XY, with no factor 1/2. W is homogeneous of degree N=n+4 and vanishes on both axes. Fix Z and write W=r^N w(theta). Equation (12) gives

 w''+N^2 w = -V_XY A cos(theta) sin(theta) sin(n theta),
 w(0)=w(pi/2)=0.                                          (13)

Because n and N are even, sin(N theta) also vanishes at both endpoints. Multiply (13) by sin(N theta) and integrate from 0 to pi/2. Twice integrating by parts gives zero on the left: the endpoint expression w' sin(N theta)-N w cos(N theta) vanishes. Thus

 0=V_XY A I_n,
 I_n=integral_0^(pi/2) sin((n+4)theta) cos(theta) sin(theta) sin(n theta) dtheta.

For EVERY even n>=2, product-to-sum gives exactly

 I_n=(1/4){1/(2n+2)+1/6-1/(2n+6)-1/2}
    =-n(n+4)/[12(n+1)(n+3)] <0.                            (14)

For clarity, cos(theta) sin(theta) sin(n theta) equals [cos((n-2)theta)-cos((n+2)theta)]/4. The two integrals against sin((n+4)theta) are respectively 1/(2n+2)+1/6 and 1/(2n+6)+1/2; each follows by integrating the two resulting sines of even frequency. This proves the formula for arbitrary n and is independent of a truncation or any code output.

If V_XY is nowhere zero on I, equations (13)--(14) imply A=0 everywhere on I, a contradiction. Thus every P_m is identically zero. All mixed derivatives including Z derivatives then vanish at each point of the edge. This proves the local jet assertion in S.md, for real or complex coefficients.

## Lemma 3: Kelvin transformation and two orthogonal spheres

Translate a point o of the circle Sigma_1 intersect Sigma_2 to the spatial origin. Choose o different from the contact point where the local field will be used. Write c_j for the translated centers. Since both spheres pass through the origin, |c_j|=R_j. Orthogonality is equivalent to c_1 dot c_2=0: at the origin their sphere normals are -c_j/R_j, and the given distance identity also gives the same dot product.

For x!=0 use the real inversion x=y/|y|^2, and for a Helmholtz field u define

 v(y)=|y|^(-1) u(y/|y|^2).

Direct differentiation gives Delta_y v=|y|^(-5)(Delta_x u)(y/|y|^2). To check covariance explicitly, D_y x=|y|^(-2)Q with Q=I-2 y y^T/|y|^2 and Q^T Q=I. Also Delta_y x_i=-2y_i/|y|^4, grad |y|^(-1)=-y/|y|^3, Delta |y|^(-1)=0. In the product Laplacian the two terms involving first derivatives of u cancel because Qy=-y; the remaining second-derivative term is |y|^(-5)Delta_x u. Therefore

 Delta_y v + k^2 |y|^(-4) v=0.                            (15)

This is a local real change of variables. It neither asserts an outgoing condition for v at a new infinity nor changes the physical incidence of u.

The sphere |x|^2-2 c_j dot x=0 becomes the plane c_j dot y=1/2. Take orthonormal axes e_1=c_1/R_1 and e_2=c_2/R_2 and complete them with e_3. The transformed planes are y_1=a, y_2=b, where a=1/(2R_1)>0 and b=1/(2R_2)>0. Set X=y_1-a, Y=y_2-b, Z=y_3. Their intersection is the line X=Y=0 and the potential in (15) is

 V(X,Y,Z)=k^2/[(X+a)^2+(Y+b)^2+Z^2]^2.

It is smooth near every finite part of that line, which is disjoint from the inversion singularity. Differentiation gives

 V_XY(0,0,Z)=24 k^2 a b/(a^2+b^2+Z^2)^4 !=0.               (16)

Thus the hypothesis of Lemma 2 holds on every sufficiently small edge interval. Smooth multiplication by |y|^(-1) and the local diffeomorphism preserve the property of vanishing to infinite order in either direction.

## Physical application: compatible jets come from the actual fields

Assume, for contradiction, all hypotheses of S.md and equality of the full complex far fields. By the physical facts above, U_1=U_2 on E. The two carrier spheres meet transversely at q. In a sufficiently small chart around q the two signed defining functions of the spheres, together with a coordinate along their intersection, form smooth coordinates. Each local exterior is one of the two signs of its own defining function. Their local common exterior is a single connected quadrant times an interval. Since q lies in closure(E), this quadrant meets E, and all of this sufficiently small connected local common exterior lies in E. This argument requires no equality on a different bounded common-exterior component.

The actual fields are smooth up to their respective complete spherical patches. In the common quadrant every derivative agrees. Taking limits to the intersection curve shows that ALL one-sided ambient derivatives agree on that curve. Each side's edge traces are smooth functions of the curve parameter, and their tangential derivatives agree as well. On its own full boundary patch U_j=0, including the part which may lie inside the other obstacle.

Apply the real inversion of Lemma 3 about a different point o of the carrier intersection circle. It is a smooth diffeomorphism near q. The transformed local boundary patches are perpendicular planes, and transformed real fields v_j=|y|^(-1) Re U_j(x(y)) are smooth up to their respective half-neighborhoods. The actual interior/exterior choices may select any quadrant; no sign choice affects the polynomial jet identities. Equality and smoothness on the common quadrant give the shared coefficients c_ij(Z). The X=0 trace of v_1 makes every c_0j zero; the Y=0 trace of v_2 makes every c_i0 zero. The transformed PDE gives exactly (10). We do not construct or assume a solution across the missing quadrant.

Equation (16) and Lemma 2 now make every edge jet of both transformed fields zero. By the smooth invertible transformation the same is true of Re U_1 at q. But Re U_1 is a nonzero real Helmholtz solution on its connected physical exterior, smooth up to its own smooth boundary and zero there. Its nonzero property follows from the exact original plane at infinity. Lemma 1, applied only to this genuine one-sided boundary chart, forbids infinite-order vanishing at q. This contradiction proves that the far fields are unequal.

## Exact computational cross-check and scope of evidence

check.py uses only integer arithmetic and Fraction. For n=2,4,...,40 it builds the full two-dimensional homogeneous-polynomial Laplacian from degree n+4 polynomials vanishing on both axes to degree n+2 polynomials, and checks that the forcing X Y Im(X+iY)^n increases its rank by one. It separately checks (14) by exact product-to-sum integration. check.json and checklog.json preserve actual outputs. These finite tests are diagnostics; equations (10)--(16), proved for every possible n, carry the theorem. No numerical lower bound or finite matrix replaces an infinite-order argument.

## Scope limitations and the first original implication not proved

The result excludes an exposed crossing of TWO orthogonal spherical boundary patches for an actual original same-plane pair. It allows arbitrary geometry away from those patches, disconnected obstacles and boundaries, and arbitrary vanishing order at the edge. A spherical carrier need not be the whole obstacle. It uses k>0 essentially through (16). It does not exclude a separated nested pair, a non-right rational angle, a hidden contact not in closure(E), or arbitrary nonspherical crossing patches. A rational angle alone is not excluded: the new contradiction uses a specific nonzero mixed potential coefficient induced by BOTH curvatures.

First unproved ORIGINAL physical arrow: exclude or exactly realize a distinct admissible same-plane pair whose exposed wall geometry avoids the proved local curvature obstruction. In particular, separated whole zero walls are unaffected. Neither a scoped correct verdict nor this statement supplies original alternative A or B.

Reproduction: run check.py with the already installed interpreter C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe, after copying it into a new allowed output directory if this phase is frozen. p.py deterministically extracts the exact B.md source closure and writes S.md, P.md and req1.json with write_bytes. No environment or model changes are involved.
