# Complete standalone proof

## Definitions, scope and dependency boundary

The original incident coefficient is exactly one throughout. A zero-surface patch means an embedded C1 two-dimensional submanifold without boundary locally, on which the complex total field is identically zero. No analytic or algebraic regularity of that surface is assumed. The finite-multipole restriction is imposed on a candidate scattered field, not substituted for the original obstacle class.

We use elementary polynomial algebra, the real and complex implicit function theorems, uniqueness for an ordinary differential equation, spherical-harmonic orthogonality and completeness, and the elementary identity theorem. Every specialized algebraic, radial, continuation and physical consequence needed here is proved below. There is no carrying theorem from a frozen phase and no numerical certificate in the proof.

Primary normalization check: NIST DLMF section10.49, equations10.49.1 and10.49.6, paper_id=NIST_DLMF_10.49, theorem_id=10.49.6, no arXiv id, https://dlmf.nist.gov/10.49. Its exact formula for an integer l>=0 and z!=0 is
 h_l^(1)(z)=exp(iz) sum_(j=0)^l i^(j-l-1) [(l+j)!/(2^j j!(l-j)!)] z^(-j-1).
We prove this formula by the radial recurrence below, so no uninspected asymptotic theorem is imported. Native theorem search was used and returned unrelated results, none used. The Hazard--Ramdani time-reversal paper was inspected for a different attempted route; its operator normality proof delegates to older sources and is NOT a premise here. Literature comparison and exact retrieval records are separate.

## Lemma1: an elementary exponential obstruction

There is no nonzero polynomial Q(C,E) with complex coefficients such that Q(c,exp(-ic))=0 on a nonempty real interval. Indeed, write Q=sum_(j=0)^n q_j(C)E^j, q_n nonzero. The entire function sum q_j(c)exp(-ijc) would vanish identically by the identity theorem. Put c=iR with R real tending to positive infinity, and divide by exp(nR). All terms with j<n tend to zero, since polynomials grow at most as powers of R. But the nonzero polynomial q_n(iR) is bounded away from zero for all sufficiently large R (and grows if it has positive degree). This is impossible. The case n=0 is just the fact that a nonzero polynomial cannot vanish on an interval.

We will use the following precise consequence. Suppose x(c) is a continuous real function on an interval, satisfies a nonzero polynomial equation P(c,x(c))=0 there, and R(X,C) is a rational function whose denominator does not vanish along the graph. Then R(x(c),c) cannot equal exp(-ic) or its negative on that interval.

Here is the reduction, including possible multiple roots. A polynomial independent of X cannot vanish for all c in an interval. Otherwise factor P over C(C), discard its repeated irreducible factors and clear denominators. The resulting square-free polynomial in X has nonzero leading coefficient and nonzero discriminant in C(C): in characteristic zero each irreducible factor is relatively prime to its X derivative, and distinct irreducible factors are relatively prime; the Euclidean algorithm proves the asserted nonzero discriminant. There are only finitely many exceptional c in a bounded subinterval after clearing the rational denominators, leading coefficient and discriminant. Away from them, every root is simple. The complex implicit function theorem and continuity identify x(c) with one analytic root branch on a smaller interval. That root generates a finite algebraic extension of C(C): division by its irreducible polynomial expresses every power in a finite-dimensional vector space. Every element of a finite extension is algebraic, because its successive powers are linearly dependent over the base field. Apply this to R(x(c),c), clear denominators, and use the first paragraph. This proves the consequence without assuming the original wall or x(c) was analytic.

## Lemma2: no smooth zero patch for a decaying rational spherical amplitude

Write X=(x,y,z), r=|X|. Suppose A(X,r) is a complex rational function of x,y,z,r, evaluated on r^2=x^2+y^2+z^2 and r>0. Assume its chosen formula has no denominator zeros on real R^3 minus {0}, and A=O(1/r) uniformly as r tends to infinity. Then
 V(X)=exp(iz)+exp(ir)A(X,r)
has no nonempty embedded C1 two-dimensional zero patch away from 0.

Proof. On a zero patch,
 A=-exp(i(z-r)), and A A#=1,                         (2.1)
where A# means conjugating the coefficients of the rational expression; all coordinates are real, so its value is the complex conjugate of A. The rational function B=A A#-1 is NOT identically zero on the real positive radial sheet, since A tends uniformly to zero at infinity.

Off the nonnegative z-axis introduce the positive parabolic coordinate c=r-z. The map
 (x,y,c) -> (x,y,z=(x^2+y^2-c^2)/(2c)),
 r=(x^2+y^2+c^2)/(2c), c>0,                         (2.2)
is a smooth bijective coordinate map onto that region, with smooth inverse. It is rational. Its image contains an open subset of every possible two-dimensional patch after restricting that patch: a two-dimensional embedded manifold cannot lie in an axis. Substitute (2.2) in B and clear denominators. This gives a NONZERO polynomial P(x,y,c), zero on the patch. It is nonzero because the coordinate image is an open three-dimensional region and B is a nonzero rational function there. The denominators of the substituted A are nonzero for all real c>0.

If the restriction of dc to the patch is nonzero at some point, then on its two-dimensional tangent plane at least one of dx,dy is independent of dc. Otherwise dx,dy,dc would span at most one cotangent direction, contradicting the two-dimensional embedding and the fact that they form ambient coordinates. Suppose it is dy; the other case interchanges x,y. The C1 inverse function theorem parametrizes a smaller patch as x=x(y,c) on an open rectangle. For all but finitely many choices y0 in that rectangle, P(X,y0,C) is a nonzero polynomial in X,C: at least one of its polynomial coefficients in y is nonzero, and that coefficient has finitely many roots. Fix such a y0. The resulting C1 graph x(c) satisfies that polynomial and, by (2.1),
 A(x(c),y0,c)=-exp(-ic).
This contradicts Lemma1. Thus dc vanishes on every tangent plane of a connected sufficiently small patch.

It follows that c is constant, say c0>0, there. For example join points by piecewise C1 paths in a small coordinate disk and integrate its zero differential. Its tangent planes are now the tangent planes of the level surface c=c0. Hence (x,y) are local coordinates on the patch, which is relatively open in the paraboloid
 z=(x^2+y^2-c0^2)/(2c0).
The rational function A after substitution of this fixed c0 equals the nonzero constant -exp(-ic0) on an open set of real (x,y). Clearing its denominator gives a polynomial identity, so the same equality holds everywhere on that paraboloid. The denominators remain nonzero since r>=c0/2>0. Taking x to infinity on the paraboloid makes r tend to infinity, contradicting A=O(1/r). Both alternatives are impossible. Notice that the argument treated C1 walls directly and never assumed convergence of a wall's Taylor series or divided by its normal derivative.

## Lemma3: the finite outgoing form and exact coordinate normalization

Set D_l=(2l-1)!! with D_0=1, and
 b_lj=(l+j)!/(2^j j!(l-j)!), 0<=j<=l.
The outgoing radial solution is
 h_l(z)=exp(iz) sum_(j=0)^l i^(j-l-1)b_lj z^(-j-1).  (3.1)
For l=0 this is -i exp(iz)/z. For l=1 it is -exp(iz)(1+i/z)/z. They solve the radial equations directly. Substitution in
 h_(l+1)=(2l+1)h_l/z-h_(l-1)
checks (3.1) at all subsequent degrees: collect each power of z^-1 and use the displayed factorial expression (with coefficients outside their degree ranges zero). Alternatively substitution directly in
 z^2 h_l''+2z h_l'+[z^2-l(l+1)]h_l=0
gives the coefficient recursion b_l,j+1=[(l-j)(l+j+1)/(2(j+1))]b_lj, which the factorials satisfy, with termination at j=l and b_l0=1. The leading exp(iz)/z coefficient is (-i)^(l+1), so this is the outgoing solution with the stated normalization. Its most singular term at zero is -i D_l z^(-l-1).

A spherical harmonic Y_lm is the restriction of a homogeneous harmonic polynomial H_lm of degree l. Thus Y_lm(X/r)=H_lm(X)/r^l. Formula (3.1) shows that any finite sum of outgoing multipoles has the form exp(ir)A(X,r) in normalized coordinates, with a rational A whose denominator is a power of r and which is uniformly O(1/r) at real infinity. Lemma2 applies for every finite degree and every coefficient, including zero coefficients.

For the originally fixed k,d and an arbitrary source center c0, choose an orthogonal rotation R with R e3=d and set X=k R^T(x-c0). Multiplying the total field by exp(-ik c0 dot d) changes its incident term EXACTLY to exp(iX3), preserves its zero set, and merely changes the finite multipole coefficients and rotates their harmonics. The inverse map returns the SAME original k,d and coefficient-one incidence; no physical incidence is rescaled in the conclusion. This proves assertion(1).

## Lemma4: physical continuation, finite far fields and finite-order singularities

Here are the elementary scattering facts needed for the applications. On a sphere outside a bounded set, expansion in a complete orthonormal spherical-harmonic basis gives a radial ODE for each coefficient of a smooth Helmholtz solution. Its two solutions are h_l^(1),h_l^(2); the outgoing condition eliminates h_l^(2). For a fixed l,m the far-field coefficient of a_lm h_l^(1)(kr) is a_lm(-i)^(l+1)/k. Smooth outgoing fields have the usual far-field expansion and its radial derivative: Green representation on a fixed enclosing sphere uses the kernel exp(ik|x-y|)/(4pi|x-y|); its uniform large-|x| expansion can be differentiated while y stays on that fixed sphere. Thus a zero far field forces every fixed radial coefficient to vanish. No infinite-degree/large-radius limit is interchanged. This proves Rellich uniqueness outside the sphere.

Helmholtz solutions are real analytic on their open domains. One local proof uses Green representation on a ball strictly larger than a small neighborhood of its center: boundary source and evaluation points are separated, so the fundamental solution has a uniformly convergent real analytic Taylor expansion in that neighborhood, and the boundary integral is analytic. Covering by such balls gives analyticity, and overlapping Taylor expansions give continuation on any connected domain. In particular zero far field implies zero on a connected exterior.

For completeness, two outgoing solutions with the same incidence and zero whole boundary differ by an outgoing homogeneous Dirichlet solution v. Green's identity on the exterior truncated by a large sphere gives zero imaginary flux there. Its far-field expansion gives k integral |v_infinity|^2=0. Rellich and continuation give v=0. The argument uses the WHOLE Dirichlet trace to remove the physical boundary flux. The same argument without an inner boundary shows that an entire outgoing solution is zero.

At center c, the far field of a finite multipole sum is
 F(hat_x)=exp(-ik hat_x dot c)/k sum a_lm(-i)^(l+1)Y_lm(hat_x).  (4.1)
Translation contributes precisely the displayed phase, from |x-c|=|x|-hat_x dot c+O(1/|x|). Suppose the physical F of a nonempty admissible D became a finite spherical polynomial after multiplication by exp(ik hat_x dot c). Select the finite multipole coefficients from (4.1). That sum and the actual s have identical far fields, so they agree outside a large sphere. They agree throughout G_D minus {c} by continuation. This domain is connected: any polygonal path in a connected open subset of R^3 can be perturbed in a small ball to avoid one point. At a boundary point different from c choose a smooth boundary patch away from c. The finite sum is analytic across it, and equality on its exterior side plus the physical whole trace makes p plus that sum zero on the patch. Lemma3 is a contradiction. A nonempty bounded smooth open set has a nonempty two-dimensional boundary patch; deleting one point does not remove them. This proves the first part of assertion(2), including disconnected obstacles. It also proves F!=0.

Now suppose s genuinely continues to an outgoing Helmholtz solution on all R^3 minus {c}. The harmonic ODE and continuation identify each coefficient with its same outgoing a_lm h_l^(1)(kr) for every r>0. If |s(c+r theta)|<=C r^-M uniformly in theta for small r, Cauchy--Schwarz bounds each harmonic coefficient by C sqrt(4pi)r^-M. But for a fixed l with l+1>M its radial expression has the nonzero leading term -i a_lm D_l (kr)^(-l-1) unless a_lm=0. Therefore all degrees l+1>M vanish. Completeness then makes s a finite multipole sum, contradicting the preceding paragraph. The argument fixes each degree before r tends to zero and does not presume a maximal continuation domain. This proves the remaining part of assertion(2).

## Lemma5: an actual original-plane infinite tail that escapes Lemma2

We work at k=1 and d=e3 first; the exact inverse rotation and scaling from Lemma3 restores the statement. Let a>0. Write j_l=(h_l^(1)+h_l^(2))/2 on the real axis. The regular radial solution has the power series
 j_l(z)= z^l/(2l+1)!! times
 sum_(n>=0) (-1)^n z^(2n) / [2^n n! product_(s=1)^n(2l+2s+1)]. (5.1)
It follows by inserting z^l times a power series in the radial ODE; its initial coefficient is the one obtained from (3.1) and its incoming conjugate. The latter can also be checked at l=0,1 and then by the same radial recurrence. Thus no asymptotic matching is assumed. In particular, uniformly on |z|<=R,
 |j_l(z)(2l+1)!!/z^l-1| <= exp(R^2/[2(2l+3)])-1.   (5.2)
The removable values in this formula have their power-series meaning. For real a>0 every sufficiently large l has j_l(a)>0.

The reverse coefficients of (3.1) obey
 b_(l,l-m)/D_l = (1/m!) product_(h=0)^(m-1) [2(l-h)/(2l-h)] <=1/m!, 0<=m<=l.
For fixed m they tend to 1/m! as l tends to infinity. Hence
 h_l(z)=-i D_l z^(-l-1) exp(iz) B_l(z),
 B_l(z)=sum_(m=0)^l [b_(l,l-m)/D_l](-iz)^m,
 |B_l(z)|<=exp(|z|), and B_l(z)->exp(-iz) uniformly on every complex compact set. (5.3)
Uniform convergence follows by first bounding the common tail by sum_(m>N) R^m/m!, then taking the finite-head limit. This retains all signed terms. Consequently, for all sufficiently large l,
 |h_l(a)| >= (1/2)D_l a^(-l-1).                    (5.4)
For the remaining finitely many l, h_l(a) is also nonzero: the real j_l,y_l have Wronskian j_l y_l'-j_l' y_l=1/a^2. Its constancy times a^2 follows from the ODE, and its value1 follows from their leading sine/cosine terms in (3.1) at infinity. They cannot both vanish at a.

The elementary plane-wave expansion is
 exp(ir mu)=sum_(l>=0) (2l+1)i^l j_l(r)P_l(mu), -1<=mu<=1. (5.5)
To check constants, Rodrigues' formula for P_l, integration by parts l times, and then expansion of exp(ir mu) give
 integral_-1^1 exp(ir mu)P_l(mu)dmu=2i^l j_l(r)
with (5.1). Legendre orthogonality has norm 2/(2l+1); completeness gives (5.5), and the bound (5.2) plus |P_l(mu)|<=1 gives its uniform convergence on real compact r intervals. The latter Legendre bound follows, for example, by expanding its integral formula P_l(cos theta)=(1/pi)integral_0^pi(cos theta+i sin theta cos v)^l dv; coefficient expansion verifies that formula and the integrand has modulus at most1.

Define s_a by the series in assertion(3). Bounds (5.2)--(5.4) give, for all l after increasing a fixed constant to include the finite head,
 |j_l(a)/h_l(a)| <= C_a a^(2l+1)/[(2l+1)!! D_l].    (5.6)
For epsilon<=r<=R, (5.3) bounds |h_l(r)| by exp(2R)D_l r^(-l-1). The absolute value of the l-th summand of s_a is therefore at most
 C_(a,epsilon,R) (2l+1) (a^2/epsilon)^l/(2l+1)!!.   (5.7)
The series converges, since the ratio of consecutive majorants tends to zero. This is an all-degree estimate at EVERY fixed epsilon>0, not a parameter/radius interchange.

The convergence includes all local derivatives. One explicit justification avoids differentiating a barely convergent trace. Around a compact real set avoiding 0 choose finitely many fixed small complex neighborhoods on which r=sqrt(X dot X) has its positive real branch and |r| is bounded below. Formula (5.3) still applies with bounded complex r. The polynomial coefficient formula for P_l gives a bound C^l on bounded complex arguments, with an additional harmless factor exponential in l from the lower bound for r. These factors are absorbed by the double factorial in (5.7). The series is uniformly holomorphic on each such neighborhood. Cauchy's formula on smaller neighborhoods proves uniform convergence of each derivative. Thus the sum solves Helmholtz and is smooth on all punctured real space.

It is outgoing in the actual Sommerfeld sense. Fix R0>0. The finite formula (3.1) gives for r>=R0
 |r h_l(r)| <=sum_(j=0)^l b_lj R0^(-j) <= D_l R0^(-l) exp(R0),
 |r(partial_r-i)h_l(r)| <= (l+1)D_l R0^(-l)exp(R0)/r.  (5.8)
Multiplication by (2l+1)|j_l(a)/h_l(a)| and (5.6) makes both majorant series summable. Summing the second proves the radiation condition uniformly in angle. The first permits the fixed-degree far-field limits to be summed by dominated convergence and gives the actual far-field expansion. At r=a the boundary series cancels (5.5) identically, on the WHOLE sphere. The sphere is a bounded one-sided analytic admissible obstacle with connected exterior; exterior uniqueness from Lemma4 makes this candidate its actual scattered field. It is not zero, since the nonzero plane cannot itself have zero whole spherical trace.

Every sufficiently large coefficient is nonzero by (5.2) and the absence of zeros of h_l(a). The finite-growth argument in Lemma4 now shows directly that s_a has no finite power bound at0. Thus it is a genuine outgoing physical field with a point continuation but not a finite pole. The limit of finite outgoing partial sums can have a whole zero wall although EVERY finite partial sum, when added to the same plane, has no two-dimensional zero patch. In fact their boundary residuals tend to zero uniformly with all derivatives by the displayed estimates. This is an exact repair test, not a small-residual proof of a counterpair. Only the one ball is constructed.

## Main scoped theorem and original limit of use

Assertions(1)--(3) follow from Lemmas1--5, with the exact original k,d normalization retained. This excludes the finite one-center outgoing-source attempt before a first smooth zero wall exists. It also proves that any actual point-continuable fixed-plane response must retain an infinite, non-finite-order tail. The explicit original-plane ball shows that such tails are physically possible and that the algebraic modulus proof has no uniform limit extension to them. No old PASS, finite truncation, numerical agreement or assumed analytic path is used.

The first unproved original physical implication remains existence or exclusion of a distinct admissible pair for the SAME coefficient-one plane with its full outgoing field. In the older continuation route this still requires an actual coefficient-free endpoint-approaching sequence with the stated geometric bounds; nothing here supplies or refutes it. Several distinct source centers, globally infinite outgoing tails, and the old auxiliary physical families are not excluded by this theorem.

Reproducibility: all displayed identities and bounds are exact and apply to all degrees. The accompanying check.py performs only finite algebraic diagnostics of the radial coefficient recursion and the separated-source elimination; it is not evidence for any infinite assertion. No installed package or formalization is required. The submitted request contains this entire proof and the complete scoped statement.
