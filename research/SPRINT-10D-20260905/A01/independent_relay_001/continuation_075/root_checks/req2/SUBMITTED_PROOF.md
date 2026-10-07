# Complete proof of full finite-order twisting-zero matching and ninth-wall obstruction

This is a new standalone extension. The entire earlier selected statement and complete proof, including C033 and the exact orthogonal algebra, are appended as carrying mathematical texts. No verifier verdict is used as a premise. Parts A-C here are new; the old original-scope limitation remains.

# Dependent full-jet matching after the first amplitude

Complete new selected proof; exact req1 remains frozen as a separate historical request.

The all-rational recursion permits a stronger orthogonal specialization than its first homogeneous equation. At each even degree j>=2 write P_j=Q_j+A_j H_j, with Q_j the particular polynomial fixed by lower degrees and A_j the still free harmonic amplitude. Odd degrees have no harmonic freedom. The compatibility at degree j+2 is an INHOMOGENEOUS equation

 L_j A_j=F_j,
 L_j=tau partial_s+tau'/2-(j+1)delta.

Here F_j is completely determined by the lower amplitudes and actual geometry. It is not a freely supplied load. Define it explicitly by setting A_j=0 in the polynomial recursion, computing P_(j+1), and taking the resonant angular Green residual R_lower at degree j+2 (boundary term minus integral of the PDE forcing against sin((j+2)phi) over0..pi/2). Then

 F_j=(j+1) R_lower/[j(j+2)].

The coefficient multiplying A_j follows from the full old curvature calculation: the additional Green residual caused by A_j H_j is -j(j+2)L_j A_j/(j+1). This is valid because both the PDE and all wall trace substitutions are LINEAR in field coefficients; geometry is fixed. In particular A_j'' cancels only after that exact projection, and no lower forcing is omitted. F_j uses all required wall coefficients through at most j+1 and their tangential derivatives, as supplied by the finite recursion. A_(j+2) is free at this stage, but faces the next equation.

## Complete smooth local matching at a simple twist zero

Put x=s-s0, tau=x t(x), t0!=0, beta=((j+1)delta-tau'/2)/t=lambda+x h, H(x)=integral_0^x h. With A_j=exp(H) B and G=exp(-H)F_j/t the exact equation is

 x B'-lambda B=G(x), lambda=(j+1)delta(s0)/tau'(s0)-1/2.

Its smooth coefficient equations are (r-lambda) B_r=G_r. If lambda is NOT a nonnegative integer, there is one and only one smooth germ B. If lambda=m>=0 is an integer, a smooth germ exists exactly when G_m=0; then it has one free complex coefficient B_m, with every other coefficient and its full smooth remainder fixed. The homogeneous freedom is one common x^m term, not independent constants on two sides.

Proof of actual smooth existence, not only formal jets: choose N>max(lambda,0), subtract the Taylor polynomial of G through N (and, at integer lambda, use G_m=0). Divide each remaining polynomial coefficient by r-lambda, leaving the free integer coefficient as specified. For the remainder R vanishing through order N set

 B_rem(x)=integral_0^1 t^(-lambda-1) R(tx) dt.

All x derivatives converge locally uniformly: through order N+1 Taylor remainder supplies t^(N+1), and above it the t^r differentiation factor suffices. Integration of the t derivative gives (x partial_x-lambda)B_rem=R. This works on BOTH signs of x with the same smooth expression. A difference of two solutions is C_±|x|^lambda; the simple-zero classification gives the stated uniqueness/free term.

## Closed-curve matching at every degree

If tau has only simple zeros, there are finitely many. At each such point the preceding construction gives either no germ, one fixed germ, or an affine one-parameter family. Choose disjoint small zero neighborhoods; on each intervening regular interval use the exact integrating-factor solution of L_j A_j=F_j. Equality at one point in each overlap is equivalent to equality throughout it by ODE uniqueness. Hence global smooth periodic solvability is exactly a finite affine linear matching system in the zero-germ parameters (or the usual one-period affine condition if there are no zeros). This is a constructive criterion from the WHOLE functions F_j and geometry, not a principal-value prescription.

Iterating these tests over even j is equivalent to a complete smooth periodic FORMAL normal jet. It does not assert convergence in transverse variables, an actual PDE solution, or global outgoing realization. An arbitrary higher-order zero without the physical geometry order law can retain flat homogeneous pieces. FINITE_ORDER_ZERO_MATCHING.md supplies the stronger reduction for ALL finite-order zeros after the actual physical order law is imposed. Truly flat zeros remain outside that complete matching classification.

## Exact failure of a first-amplitude-only test

If a leading degree n=2 has simple-zero order m=0, the first relation allows delta(s0)/tau'(s0)=1/6. The later amplitude j=8 has lambda=1, so its actual forcing must satisfy [exp(-H)F_8/t]_1=0. This is an additional condition not present in the first homogeneous transport. The scalar forcing G=x has no smooth solution (the forced term is x log|x|); it is only a scalar diagnostic unless G is actually generated by the complete wall/PDE recursion. No independent physical forcing is presumed.


# Physical order law turns every finite twist zero into a regular-singular matching problem

Complete new selected proof, outside req1. This follows through the physical order law, rather than accepting the earlier scalar irregular examples as a final boundary.

At a twist zero of order ell, req1's formal physical argument forces delta to have order ell-1. Let x=s-s0, tau=x^ell t, t0!=0. For EVERY even degree j, define b_j=(j+1)delta-tau'/2. Then

 beta_j=b_j/(x^(ell-1)t)=lambda_j+x h_j,
 lambda_j=(j+1)[delta]_(ell-1)/[tau]_ell-ell/2,

is smooth. In particular b_j/tau has only a SIMPLE pole even when tau itself has a higher-order zero. The incompatible scalar example tau=x^3,delta(0)!=0 cannot be used to infer irregular behavior after actual physical compatibility has been imposed.

For the actual inhomogeneous equation tau A_j'-b_j A_j=F_j, smoothness first requires F_j to vanish through order ell-2. Conversely, if this divisibility holds, the exact gauge A_j=exp(H_j)B, H_j'=h_j, gives

 x B'-lambda_j B=G_j,
 G_j=exp(-H_j)F_j/(x^(ell-1)t),

with G_j smooth. The full smooth remainder integral proved for simple zeros now applies VERBATIM to this genuinely derived equation. Thus there is a unique smooth germ for noninteger/nonnegative lambda, and for lambda=m in N0 there is a smooth germ exactly when [G_j]_m=0, with one common complex free coefficient across both sides. Together with the divisibility of F_j, these conditions are necessary and sufficient for smooth local scalar matching at every FINITE-order zero under the stated physical geometry order law.

If all twist zeros on a closed contact curve have finite order, they form a finite set: each is isolated, and an infinite compact zero set would have a nonisolated zero. The finite affine interval-gluing criterion therefore applies at every degree exactly as in the simple-zero proof, now retaining the extra divisibility tests.

For the globally first amplitude A, F=0. A nonzero solution propagates across every finite zero by this regular-singular classification; its exponent must be a nonnegative integer, and it cannot be flat. Hence the same global n works at all zeros, with

 (n+1)[delta]_(ell_i-1)/[tau]_(ell_i)=m_i+ell_i/2.

The closed leading-amplitude criterion is still M=sum m_i even and integral h=0, using R=product[2sin(pi(s-s_i)/L)]^m_i and h=((n+1)delta-tau'/2)/tau-R'/R. This h is genuinely smooth after the local order cancellations. No principal value is introduced.

Flat twist zeros are NOT included in this reduction. Physical flatness of delta there is necessary, but a quotient of two flat functions need not have a regular pole or even controlled growth. The scalar flat examples remain relevant at that boundary. Further actual PDE information is required for complete flat-set matching; no all-route impossibility is inferred.


# A later resonant forcing generated by an actual wall jet

Complete new selected proof, separate from req1. This is a dependent test of full twist-zero matching, not an arbitrary scalar forcing.

Consider the following actual local orthogonal wall germs about a straight contact segment gamma(s)=(0,0,s). Choose a rotating orthonormal normal frame with rotation angle s^2/2, so kappa1=kappa2=0 and tau=s. In its genuine Euclidean tube put

 wall1: X=Y^3/6+eta s Y^9,
 wall2: Y=0.

These are real analytic embedded transverse wall germs, with fluid quadrant chosen by X-Y^3/6-eta sY^9>0,Y>0. Their whole first/second/cubic jets at the contact segment are retained, delta=1/6, tau'(0)=1, and the parameter eta affects ONLY the ninth transverse wall coefficient derivative. The curve/frame/twist and all wall jets through order8 are unchanged. The statement below is an obstruction to any original physical pair possessing this exposed germ, not a construction of bounded obstacles or freely prescribed loads.

At s=0 take the first nonzero formal tangential-series transverse degree n, as in req1's physical finite-jet argument. Its amplitude has order m, and the first equation forces n=6m+2 and A_n=c s^m exactly as a formal series, c!=0. Lower transverse series vanish. The later scalar operators are

 L_j=s partial_s-(j-2)/6.

For j=n+2 and n+4 their exponents are m+1/3 and m+2/3, respectively; every formal coefficient is therefore uniquely determined by the actual lower geometry/field coefficients. There is no free complex control at those stages. After fixing c, all their coefficients lie in c Q(K), K=k^2, because every operation in the polynomial recursion is addition, multiplication, differentiation and division by a nonzero rational number, with geometry coefficients rational and K fixed. Up to degree n+7, eta has not entered.

At j=n+6 the exponent is m+1, so the coefficient of s^(m+1) in its actual source F_j MUST vanish. The ninth-wall term first enters the degree n+8 trace, and enters only through the leading P_n. At X=0,

 partial_X H_n=-n epsilon_n Y^(n-1), epsilon_n=(-1)^(n/2).

Thus the change in the required P_(n+8) axis value is n epsilon_n c eta s^(m+1). The angular Green boundary term at degree n+8 multiplies this by -(n+8)epsilon_n. Therefore

 delta R_lower=-n(n+8)c eta s^(m+1),
 delta F_(n+6)=-n(n+7)/(n+6) c eta s^(m+1).

The coefficient is nonzero. No earlier field coefficient or metric term changes with eta; higher substitutions involving the cubic graph have strictly greater transverse degree.

There is an additional exact parity calculation. At eta=0 the entire transverse recursion preserves tangential parity: D=partial_s-sJ changes parity, so D^2=partial_s^2-J-2sJ partial_s+s^2J^2 preserves it; the fixed k^2 term and the constant cubic wall substitution preserve it too. The initial amplitude c s^m has parity m. At the intervening even degrees n+2,n+4 the formal inhomogeneous operators s partial_s-lambda preserve parity and have no zero diagonal coefficient, so their uniquely solved amplitudes have that same parity. All intervening odd transverse degrees also retain it by polynomial inversion. Therefore the base source F_(n+6) at eta=0 has parity m, and its coefficient of s^(m+1) is EXACTLY zero for every m, independently of k.

The later resonant condition thus reads -n(n+7)c eta/(n+6)=0. Since c!=0, EVERY eta!=0 is excluded. The first simple-zero ratio alone allows n=6m+2 for every m and does not detect this obstruction. This is an actual wall-source calculation using all intervening degrees, not a freely specified scalar forcing. The bounded exact standard-library checks at m=0,1,2 are sanity only; the parity proof covers every m.

No existence claim is made for eta=0. Later resonances, convergence and actual global unit-plane outgoing realization remain distinct obligations. The earlier weaker countable-exception conclusion is preserved in NINTH_JET_PHYSICAL_TEST_v1_preserved.md as an unsubmitted author derivation, not a rejection or frozen request repair.

The same effect can be interpreted as an actual smooth high-order graph perturbation eta s Y^9 near the germ. This does not assert a global path through a hypothetical equal-data pair. The local obstruction alone is enough for its stated physical implication.


# Complete carried earlier statement

# Rational-angle contact compatibility, physical twisting-zero restrictions, and a two-phase circular exclusion

Fix the original k>0,d in S^2 and the SAME coefficient-one incident p(x)=exp(ik x dot d). Let D1,D2 be bounded open one-sided C-infinity obstacles in R3, with connected exteriors; their components and boundary components need not be connected. Let U_j=p+u_j^s be their actual sound-soft fields, zero on WHOLE boundaries, with only u_j^s outgoing. Suppose their complete complex far fields agree. Let E be the unbounded common exterior. Every contact below is exposed to E; equality in inaccessible components or inside solids is never assumed.

## A. Complete formal normal compatibility at any fixed rational angle

Let gamma be an entire smooth closed transverse contact curve, with periodic arclength s, and constant common-fluid sector angle alpha=p0*pi/q in (0,pi), gcd(p0,q)=1. If theta is the angle between outward normals n1,n2, alpha=pi-theta. Choose the genuinely orthonormal frame e2=n1, e1=(n2+cos(alpha)n1)/sin(alpha), and t=gamma'. Define kappa_i,tau by t'=kappa1 e1+kappa2 e2, e1'=-kappa1 t+tau e2, e2'=-kappa2 t-tau e1. Put a=1-kappa1 X-kappa2 Y, J=-Y partial_X+X partial_Y, D=partial_s-tau J.

Let v1=(1,0), w1=(0,1), v2=(cos alpha,sin alpha), w2=(-sin alpha,cos alpha). Write the actual wall graphs in the normal tube as r v_i+f_i(s,r)w_i, where f_i has zero constant/linear terms. Write P_j for the homogeneous degree-j transverse Taylor coefficient of the common actual field jet. Then P0=P1=0, a finite first nonidentically zero degree n exists, q divides n, and P_n=A(s) Im(X+iY)^n with smooth periodic A not identically zero.

Every subsequent degree is determined by the following exact finite recursion, which retains all actual wall jets, curvature, twist and tangential derivatives. Given lower P_l, set

 F_(j-2)=[degree j-2]{(kappa dot grad)/a-a^-1 D(a^-1D)-k^2} sum_(l<j)P_l,
 b_ij=-[r^j]sum_(l<j)P_l(s,r v_i+f_i(s,r)w_i).

For F=sum_(l=0)^(j-2)F_l X^(j-2-l)Y^l define R_jF=sum_(l=0)^j c_l X^(j-l)Y^l by c0=c1=0 and

 c_(l+2)=[F_l-(j-l)(j-l-1)c_l]/[(l+2)(l+1)].

Then P_j=R_jF+b_1j Re(X+iY)^j+d_j Im(X+iY)^j. If q does not divide j, d_j=[b_2j-R_jF(v2)-b_1j cos(j alpha)]/sin(j alpha). If q divides j, solvability is exactly

 b_2j-R_jF(v2)-b_1j cos(j alpha)=0;                       (R_j)

d_j is free at that degree, subject to all later conditions. All coefficients must be smooth periodic functions. The same algebra is valid for their formal tangential Taylor series at any fixed point.

At the first subsequent resonance j=n+q, (R_j) is a real linear differential equation in A of order at most 2 floor(q/2). Its dependence on the new highest wall jets is exactly

 L_lower[A]+n cos(n alpha)[(-1)^p0 f_1,q+1-f_2,q+1]A=0,

where L_lower is specified by the preceding finite recursion using only wall orders2 through q and the curvature/twist and their derivatives. No n+2 orthogonal formula is transplanted to another angle.

This is necessary and sufficient for a specified sequence of coefficient functions to be a FORMAL normal jet satisfying all PDE and wall Taylor identities. It does not assert convergence, local PDE realization or global outgoing realization of an arbitrary compatible jet.

## B. Actual orthogonal contact at all types of twist zero

For this part use the orthogonal OUTWARD normal frame (n1,n2) and tau=<n1',n2>, with actual wall graphs

 X=a2 Y^2+a3 Y^3+O(Y^4), Y=b2 X^2+b3 X^3+O(X^4), delta=a3-b3.

No nonzero-twist assumption is made. The globally first nonidentically zero transverse coefficient is A(s) Im(X+iY)^n for an even n>=2, and the exact undivided identity holds at every point:

 tau A'+tau' A/2=(n+1)delta A.                           (B1)

At EACH point s0, choose instead the least transverse coefficient whose full tangential Taylor series is nonzero. Such a coefficient exists by actual finite boundary order. Its degree n0 is even>=2 and its scalar series has a finite order m>=0. If tau has finite zero order ell>=1 at s0, then delta has EXACT order ell-1, and, denoting leading Taylor coefficients by brackets,

 [delta]_(ell-1)/[tau]_ell=(m+ell/2)/(n0+1)>0.             (B2)

If tau is flat at s0, delta is flat there. These are actual same-data necessary conditions; no finite order of the globally first smooth A at higher-order/flat zeros is assumed. In particular a wrong order, wrong sign or ratio outside the displayed integer possibilities excludes the original same-data antecedent for a pair having this exposed contact germ.

If ALL zeros of tau on the closed curve are simple (including the case of no zeros), the globally first A has finite order m_i at each zero s_i, is nonzero elsewhere, and has genuine two-sided smooth matching. The same even n works at every zero and (n+1)delta(s_i)=(m_i+1/2)tau'(s_i). Put L=length(gamma), M=sum_i m_i and on the real arclength lift

 R(s)=product_i[2 sin(pi(s-s_i)/L)]^m_i,
 h=((n+1)delta-tau'/2)/tau-R'/R away from the zeros.

Then h extends smoothly and periodically. Necessarily M is even and integral_0^L h(s) ds=0. Conversely these two conditions and the local integer relations are sufficient ONLY for a nontrivial smooth periodic solution of scalar equation(B1), namely A=c R exp(integral h). They are not sufficient for the complete jet or physical pair.

For arbitrary zero sets, including identically zero twist, the global A obeys

 (tau |A|^2)'=2(n+1)delta |A|^2,
 integral_gamma delta |A|^2 ds=0.                        (B3)

Thus a one-signed delta whose zero set has empty interior excludes the actual same-data pair on this specified curve. If tau is identically zero on an open interval, delta is identically zero there by the pointwise flatness conclusion. No zero set is deleted and no principal value is used.

## C. A genuinely nonorthogonal two-phase physical exclusion

There is no actual original same-data pair possessing an entire exposed contact CIRCLE of radius R with the following jets. Let s mod 2pi R be arclength, e1 the inward radial vector, and e2 a fixed axial unit vector, with the actual common-fluid sector 0<phi<alpha, alpha=p0*pi/3, p0=1 or2. In the graph convention of A suppose

 f_i,2=f_i,3=0 for i=1,2,
 D4(s):=f_2,4(s)-(-1)^p0 f_1,4(s)>=0 everywhere.

Every higher wall jet and the geometry away from the circle is unrestricted; no whole-obstacle rotational symmetry is required. Write kappa=1/R. For any nonzero real physical linear combination of Re U and Im U, its first transverse degree n is divisible by3, and its leading amplitude necessarily solves

 A''+kappa^2 A/4=c_n D4 A,
 c_n=8(n+1)(n+2)/(kappa sin alpha).                       (C1)

If D4=0 there is no nontrivial periodic amplitude. If D4>=0 is not identically zero, across ALL possible n there is at most one degree admitting a nontrivial real periodic amplitude, and that periodic kernel is one dimensional. Cancelling the leading profile of Re U and Im U would then force a prohibited higher degree. The actual unit plane guarantees their real linear independence. This proves the stated physical exclusion, rather than inferring whole-field phase locking from a single leading coefficient.

## D. A full local hostile test at negative quartic defect

For every k>0,R>0 there is an explicitly specified ENTIRE Cartesian Helmholtz field U_*=(x+i y)W(x^2+y^2,z), given by the finite formula in the proof, whose real and imaginary parts are independent on a full circular tube. It vanishes on two complete local analytic sheets meeting along the whole circle rho=R,z=0 with common sector angle pi/3, f_1=0, f_2,2=f_2,3=0 and f_2,4=-3 kappa^3 sin(pi/3)/640<0. Thus its complete convergent local jet and genuine two-phase matching survive the general recursion outside C's sign hypothesis. It is not an actual unit-plane scattering field: agreement on an open exterior set with such a field would propagate to the entire connected exterior and contradict its zero trace on the far part of the plane z=0. This excludes realization of this specified entire field only, not every field sharing finite contact jets.

## Exact scope

These are restrictions on actual pairs with the stated exposed contact geometry, a complete formal compatibility method, and a specified new nonorthogonal exclusion. There is no reduction of arbitrary competitors to these geometries. No original full-class uniqueness or admissible same-plane counterpair is claimed. The original problem remains UNRESOLVED. Finite exact arithmetic diagnostics, author follow-through and later applications are outside this statement.


# Complete carried earlier proof and dependencies

# Complete new proof of selected A-D

# Complete proof preface and algebraic closure

The selected statement is S.md, parts A-D. This proof uses the complete C033 text appended at the end for true-side regularity, finite boundary order, Rellich equality on E only, and the exposed transverse-curve geometry. The old orthogonal calculation is carried as exact text, not as a verdict. Its nowherezero-twist conclusion is not used to justify the new degenerate scope. All new assertions are proved below. No numerical calculation is a premise.

## Actual common jets and exact operator

At a transverse exposed point, the two exterior defining functions and a coordinate along their intersection give a smooth local coordinate box. The intersection of the two exterior sides is its connected positive quadrant. Because the point is on boundary E, that whole quadrant lies in E. The actual fields agree there. Smooth extensions of each field through its own wall are permitted only to define their jets; taking limits of every derivative from the quadrant shows that their jets coincide at the curve. All PDE derivatives are true-side limits. Differentiating the whole wall traces gives the actual wall Taylor identities. No solution on the solid side has been introduced.

The frame defined in A is real, smooth, orthonormal and periodic because the outward normals are, and sin(alpha)>0. The common-fluid wedge has inequalities Y>0 and sin(alpha)X-cos(alpha)Y>0, hence 0<phi<alpha. The frame equations in A follow by differentiating its orthonormality. In the tube Phi=gamma+X e1+Y e2 the metric is

 (dX-tau Y ds)^2+(dY+tau X ds)^2+a^2 ds^2.

Its volume density is a>0 on a small tube. The inverse-metric energy form is a(|partial_X u|^2+|partial_Y u|^2)+a^-1|D u|^2. D has zero coordinate divergence, so integration by parts gives precisely Delta_perp-(kappa dot grad)/a+a^-1D(a^-1D). This proves the operator used in A, including all derivatives of its coefficients.

P0=0 from either trace. P1 vanishes because its two distinct normal-plane rays are zeros and the value is zero along the entire curve. Some P_j is not identically zero: if all vanished as functions of s then their tangential derivatives would all vanish, making the whole physical jet flat at every point, contrary to C033. At the least n the transverse harmonic equation and the two ray traces imply P_n=A Im(X+iY)^n and sin(n alpha)=0. Thus q divides n. This also proves n>=2. This uses no constant pointwise vanishing order.

The recursion in GENERAL_RECURRENCE is obtained by equating each finite homogeneous normal degree in the exact operator and the full graph substitutions. Its polynomial inversion is checked coefficient by coefficient: the X^(j-2-l)Y^l coefficient of Delta P_j is (j-l)(j-l-1)c_l+(l+2)(l+1)c_(l+2). The kernel is exactly span{Re z^j,Im z^j}; this follows either from the same recursion with two initial coefficients or the homogeneous polar harmonic equation. Therefore the solvability conditions and one free coefficient at every resonant degree are necessary AND sufficient at the level of formal series. No convergence is asserted. A coefficient receives at most two extra tangential derivatives from a transverse degree at least two lower, while the normal first-order term costs at least one transverse degree. Induction gives the claimed bound2 floor(q/2) on the first resonant differential equation. The new top wall coefficient contribution is proved in GENERAL_RECURRENCE; every lower-degree field coefficient uses only the stated lower wall orders.

## Why the old orthogonal calculation extends algebraically but not by verdict

In the orthogonal outward-normal frame, the common physical jets just constructed exist without assuming tau nonzero. The complete old calculation carried below derives the undivided equation using only polynomial coefficient operations, tangential derivatives, division by positive integer degrees, and elementary trigonometric integrals. It does not divide by tau until its separately labeled final closed-curve step. Thus equations(1.1)-(2.8), with their full cubic boundary substitutions and curvature cancellation, apply to the globally least nonidentically zero transverse degree for arbitrary smooth tau. This establishes(B1) in the NEW scope.

For the pointwise formal version, take the Taylor homomorphism at s0 into C[[x]], x=s-s0. It commutes with differentiation, addition and multiplication. At least one transverse coefficient has nonzero image by C033 finite full boundary order. Choose the least such degree n0. Lower coefficients and every tangential derivative have zero image. The same full polynomial identities(1.1)-(2.8) therefore hold in this differential ring. A nonzero formal series is x^m times a unit for a UNIQUE finite m>=0. The derivation in FORMAL_ZERO_REPAIR now proves(B2), including the flat-twist implication. This is the extra physical input absent from a scalar flat-amplitude example.

## Elementary analytic and ODE facts used in the remaining proof

For smooth real b,t with t(0)!=0, b/t=lambda+x h is an exact smooth decomposition. On each side of zero, the equation x A'=(lambda+x h)A integrates explicitly to C_± |x|^lambda exp(integral_0^x h). If C is nonzero, smoothness at zero forces lambda to be a nonnegative integer: negative lambda diverges; a positive noninteger has a finite derivative order with a nonzero negative power, while exponent0 is included as integer. The exponential is a smooth nonzero real factor, so it cannot cancel this defect. Matching that integer derivative forces the two constants to agree with the sign factor stated below. This proves genuine two-sided smoothness and excludes nonzero flat matching at simple zeros.

For a real smooth second-order linear ODE, uniqueness with specified value and derivative follows by writing its first-order integral system and the elementary Gronwall inequality on a short compact interval, then covering longer intervals. A nonzero solution therefore has simple isolated zeros. If zeros accumulate on a compact interval, the difference quotient and continuity make both value and derivative zero at a limit point, a contradiction. A periodic real solution with zeros has at least two, since every simple zero changes sign.

The Dirichlet interval inequality used in C is elementary: for f(0)=f(ell)=0, let v=f/sin(pi x/ell). Integration of the differentiated cross term gives

 integral_0^ell [f'^2-(pi/ell)^2 f^2] dx
 = integral_0^ell sin^2(pi x/ell) v'^2 dx >=0.

The boundary term vanishes; f is smooth and f/sin is smooth at each endpoint. Approximation gives the same for H1_0 if needed, although only smooth ODE solutions are used here.

The analytic implicit-function fact used in D can be seen directly: if G(0,v0)=0 and G_v(0,v0)!=0, the map z -> z-G(X,v0+z)/G_v(0,v0) is a contraction in a sufficiently small complex polydisc with X fixed small. Its iterates converge uniformly on a smaller polydisc to a holomorphic z(X), real for real X when G is real. It gives the asserted analytic zero branch. No C-infinity Taylor series is assumed convergent; this fact is applied only to the explicit entire field and its analytic quotient in D.

## Physical two-phase nontriviality

For any real constants a,b not both zero, a Re U_1+b Im U_1 is a real Helmholtz field, smooth up to the WHOLE boundary of D1 with zero trace. It is not zero on any nonempty fluid open set: otherwise analytic unique continuation on connected G1 would make it zero throughout G1, contradicting a cos(kx dot d)+b sin(kx dot d)+O(1/|x|) along a sequence on the incident ray where the sinusoid has its nonzero maximum. C033 finite boundary order applies to every such combination. This is the original coefficient-one plane input in C's cancellation argument, not an auxiliary incidence or an assumption of independent closed and outgoing data.


---

# All rational angles: complete normal-jet compatibility — complete proof

Let alpha=p*pi/q in (0,pi), gcd(p,q)=1, be the ACTUAL common-fluid sector angle. If theta is the angle between outward normals, alpha=pi-theta. Choose e2=n1 and e1=(n2+cos(alpha)n1)/sin(alpha). These are orthonormal, and n2=sin(alpha)e1-cos(alpha)e2. The common-fluid sector is 0<phi<alpha. Along arclength s use t'=kappa1 e1+kappa2 e2, e1'=-kappa1 t+tau e2, e2'=-kappa2 t-tau e1. Put a=1-kappa1 X-kappa2 Y, J=-Y dX+X dY, D=ds-tau J. The exact Laplacian is Delta_perp-(kappa dot grad)/a+a^-1 D(a^-1 D).

Set v1=(1,0), w1=(0,1), v2=(cos alpha,sin alpha), w2=(-sin alpha,cos alpha). The ACTUAL wall graphs at fixed s are r vi+fi(s,r)wi, fi=sum_(ell>=2) f_i,ell(s) r^ell at the level of jets. No convergence is assumed. Write the common actual field jet sum P_j, P_j homogeneous of transverse degree j.

Given all lower P_l, define

 F_(j-2)=[degree j-2] { (kappa dot grad)/a - a^-1 D(a^-1D)-k^2 } sum_(l<j) P_l,
 b_ij=-[r^j] sum_(l<j) P_l(s,r vi+fi(s,r)wi).

Every coefficient here is a FINITE sum. Thus every intermediate degree, curvature derivative, twist derivative, graph coefficient and tangential derivative is retained. F uses only P_l with l<j; b uses graph coefficients through j-n+1 if n is the first nonzero transverse degree.

Define a particular polynomial R_j F by writing F=sum_(l=0)^(j-2) f_l X^(j-2-l)Y^l, setting c0=c1=0 and

 c_(l+2)=[f_l-(j-l)(j-l-1)c_l]/[(l+2)(l+1)], l=0,...,j-2.

Then R_j F=sum c_l X^(j-l)Y^l and Delta_perp R_j F=F. All solutions are R_jF+c Re(X+iY)^j+d Im(X+iY)^j. Take c=b_1j (R_jF(v1)=0). If q does not divide j, the unique d is

 d=[b_2j-R_jF(v2)-c cos(j alpha)]/sin(j alpha).

If q divides j, the EXACT solvability condition is

 b_2j-R_jF(v2)-b_1j cos(j alpha)=0,                       (R_j)

and d is a new free smooth complex coefficient at THIS degree. It may be constrained by later resonances. There is one such condition at every multiple of q; intervening coefficients are uniquely determined. P0=P1=0. The first nonidentically zero degree is n divisible by q, with P_n=A Im(X+iY)^n. A finite n exists by physical finite boundary order.

This is also an exact algorithm over C[[s-s0]] at a fixed point, allowing lower smooth coefficients to be flat but not identically zero. A compatible full sequence of periodic coefficient functions is exactly a formal normal jet satisfying every PDE and whole-wall Taylor identity. It does NOT imply any convergent solution or outgoing physical field.

At the first subsequent resonance j=n+q there are no intermediate free coefficients. Its expression is a real linear differential operator in A of order at most 2 floor(q/2). The dependence on the TOP graph coefficients is explicit:

 Rcondition = L_lower[A]+n cos(n alpha) [(-1)^p f_1,q+1-f_2,q+1] A.

L_lower uses only the curvature/twist and wall coefficients of orders2,...,q and their finitely many tangential derivatives. Proof of the top term: grad H_n dot wi at vi equals n cos(n phi_i), so the new wall graph contributes -n A f_i,q+1 cos(n phi_i) to b_ij; F and previous coefficients do not use these top graph coefficients. Each two s derivatives cost at least two transverse degrees in the recursion, proving the differential-order bound. On a closed curve all coefficient functions must be smooth and periodic, including through every twist zero. No division by tau occurs anywhere in this algorithm.


---

# Undivided equation and zero matching — complete proof

The phase068 calculation through transverse degree n+2 did not divide by tau. Reconstruct its common jets from the actual exposed fluid wedge: true-side smooth extensions have all jets equal by limits from the unbounded common exterior; their PDE jets hold by boundary limits, with no PDE extension into solids. On any connected parameter interval choose the least n whose transverse coefficient is not identically zero. Such n exists by the carried finite boundary-order argument. Lower coefficients and all their s derivatives vanish identically. Orthogonality makes n even and P_n=A Im(X+iY)^n. The exact old algebra, including curvature and cubic wall terms, therefore gives at EVERY parameter, including tau=0,

    tau A' = b A,   b=(n+1)(a3-b3)-tau'/2.

It is this newly checked scope, not the old nowherezero theorem, that is used below.

## Simple zeros

At an isolated simple zero s0, write x=s-s0 and tau=x t(x), t(0)!=0. Then b/t is smooth, and

    b/t = lambda + x h(x), lambda=b(0)/tau'(s0).

On either punctured side A=C_± |x|^lambda exp(integral_0^x h). If A is nonzero on one side and is smooth through zero, lambda must be an integer m>=0: a negative exponent is unbounded, while a noninteger nonnegative exponent has a derivative that is unbounded or discontinuous. Flat nonzero matching cannot occur, since the explicit power law is not flat. Smoothness forces C_+=(-1)^m C_- in this |x| convention, hence nonzero continuation to both sides and

    A=x^m a(x), a smooth and nowhere zero,
    (n+1)(a3-b3)(s0)=(m+1/2)tau'(s0).

If all zeros of tau on a closed curve are simple, they are finite by compactness and isolation. A nontrivial A cannot vanish identically on one interval: regular ODE uniqueness and the just-proved matching propagate nontriviality across every zero. The same argument on a sufficiently small interval around one simple zero uses its own least n and gives a LOCAL quantization obstruction even if other distant zeros are higher-order/flat.

## Closed matching without principal values

For length L and simple zeros s_i, let m_i be the nonnegative integers forced above, M=sum m_i, and on the real lift define R(s)=product_i [2 sin(pi(s-s_i)/L)]^m_i. The logarithmic derivative R'/R is periodic away from the zeros. Define h=b/tau-R'/R there. Residue equality makes h extend smoothly and periodically across all zeros. Nonzero smooth periodic A exists for this SCALAR equation exactly when M is even and integral_0^L h ds=0. Indeed A=c R exp(integral h), and R(s+L)=(-1)^M R(s). Since the exponential multiplier is positive real, periodicity requires both conditions. No divergent integral or principal-value prescription occurs. This criterion is necessary for an actual pair, not sufficient for its PDE jets or physical realization.

## A condition that retains arbitrary zero sets

For the globally least n, multiply the undivided equation by conjugate(A), take twice the real part, and get

    (tau |A|^2)'=2(n+1)(a3-b3)|A|^2.

Thus the exact closed-curve weighted integral is zero, with no assumption on tau's zero set. If a3-b3 has one sign and its zero set has empty interior, no nonzero continuous A can obey it. This excludes the actual same-data antecedent at this specified orthogonal curve even for higher-order, flat, or identically zero twist. If tau identically zero on an interval, the equation is simply (a3-b3)A=0 there; it supplies no transport on intervals where both coefficients vanish.

## Higher-order and flat zeros: what the scalar equation cannot supply

Let tau=x^ell t(x), ell>=2, t0!=0. If A=x^m a with finite m and a0!=0, exact division by the smooth nonzero a gives b/tau=m/x+a'/a. Necessarily b has zero derivatives through ell-2, b_(ell-1)=m t0, and after that cancellation b/tau-m/x extends smoothly. Conversely these conditions produce finite-order smooth local scalar solutions, with a unique common multiplicative constant across zero. In terms of d=a3-b3, the leading necessary coefficient is (n+1)d_(ell-1)=(m+ell/2)t0, and d has no lower terms.

But finite order is NOT forced by the scalar equation at these zeros. For tau=x^3 and A=exp(-1/x^2) on x>0, A=0 on x<=0, take b=2 and d=(2+3x^2/2)/(n+1). This is a smooth scalar solution, flat and one-sided. Distinct complex multiples on the two sides are also smooth. This is a scalar countertest, not a Helmholtz or original scattering pair. The actual PDE may impose further conditions through higher transverse coefficients; no permission to discard them follows.

For a flat twist tau=exp(-1/x^2), extended by zero, choosing A=x^m gives b=m tau/x, smooth, and d=(b+tau'/2)/(n+1), also smooth. Choosing A=exp(-1/x^2) gives b=tau*2/x^3, again smooth. Hence no universal finite-order matching rule follows from this scalar equation at flat zeros. Actual physical realization is not asserted.

The already saved exact two-phase helicoid solution forbids turning constant phase of A into proportionality of the complete real/imaginary field.


---

# Physical finite-jet repair of the scalar flat-amplitude loophole

New proof; no inherited verdict.

At a fixed contact parameter s0, let x=s-s0 and take the entire Taylor series in x of each actual transverse coefficient P_j(s,X,Y). This takes values in C[[x]][X,Y]. The map from smooth germs to formal series commutes with differentiation and products; a zero series means flat at s0, not zero on a neighborhood.

C033 finite full boundary order ensures at least one of these coefficient series is nonzero. Select the least transverse degree n for which it is nonzero. All lower series vanish, although their smooth functions need NOT vanish near s0. In this formal ring the same lowest-degree PDE and whole-wall substitutions give P_hat_n=A_hat H_n with even n>=2 and A_hat!=0. The complete curvature calculation at degrees n+1,n+2 is valid in this differential ring, and gives

    tau_hat A_hat' + tau_hat'/2 A_hat = (n+1)d_hat A_hat,
    d=a3-b3.

Write A_hat=x^m a_hat, m>=0, a_hat(0)!=0. This finite m is FORCED by selection of a nonzero formal series, not by an assumption about the globally first smooth amplitude.

If tau has finite zero order ell>=1, write tau_hat=x^ell t_hat, t0!=0. Since a_hat is a unit,

    (n+1)d_hat = (m+ell/2)x^(ell-1)t_hat
                  + x^ell(t_hat a_hat'/a_hat+t_hat'/2).

Consequently d has EXACT order ell-1, and its leading coefficient divided by that of tau is (m+ell/2)/(n+1)>0. Both n and m are integers, n even>=2. If tau is flat at s0, formal integral-domain cancellation instead forces d to be flat there. This covers flat zero sets pointwise without deleting them.

This is an ACTUAL same-data restriction because the formal series were obtained from the common true-side physical jet and C033 nonflatness. It does not supply convergence or classify all smooth amplitudes. It also explains why the scalar example tau=x^3, d=(2+3x^2/2)/(n+1), A=exp(-1/x^2) cannot be completed to a common nonflat Helmholtz jet on both walls: whatever higher transverse coefficient first has a nonflat tangential jet would face the same incompatible d order0 rather than required order2. It is not merely the first amplitude's failure.

For simple twist zeros this agrees with the smooth local matching calculation. For higher-order zeros it is a necessary formal condition, while actual smooth gluing of all coefficient functions remains a separate obligation. The index n here may differ from the global first nonidentically zero smooth transverse degree if that global coefficient is flat at s0; no constant-order assertion is made.

Immediate geometric exclusions: a finite twist zero of order ell with d order different from ell-1; a nonpositive or non-admissible rational leading ratio; or a flat twist zero with nonflat d. These exclude the actual same-data antecedent for a pair having the specified exposed orthogonal contact germ. They do not prove arbitrary original uniqueness.


---

# A new complete periodic obstruction from the same recurrence

Complete selected proof. This is one nonorthogonal application of the unified contact mechanism, not a new construction route.

Suppose an actual exposed whole contact circle has radius R, arclength s mod 2pi R, inward radial e1 and fixed axial e2. Then kappa=1/R, kappa1=kappa, kappa2=tau=0. Assume the actual common-fluid angle is alpha=p*pi/3, p=1 or2, and both normal-plane wall graphs have f_i,2=f_i,3=0. Let a4=f_1,4, b4=f_2,4 and D4=b4-(-1)^p a4. All higher jets and all geometry away from this circle are unrestricted. This does not assert rotational symmetry of whole obstacles.

Use a=1-kappa X and V=a^(1/2) U, a real positive local multiplier. An exact product-rule calculation, not a surrogate PDE, gives

 (Delta+k^2)U=a^-1/2 [Delta_perp V+k^2 V+a^-2 L V],
 L=partial_s^2+kappa^2/4.

Let n be the first nonidentically zero transverse degree of V; 3 divides n. Write V_n=A H_n. The whole-wall traces through degree n+2 are zero on the two rays because graph coefficients2,3 vanish. The complete intermediate equations give

 V_(n+1)=0,
 V_(n+2)=-[(k^2+L)A]/[4(n+1)] * (X^2+Y^2) H_n.

There is no hidden harmonic freedom at these nonresonant degrees. At degree n+1 of the PDE,

 Delta_perp V_(n+3)=-2 kappa (L A) X H_n.

Write H_j=Im(X+iY)^j and r^2=X^2+Y^2. Since X H_n=(H_(n+1)+r^2 H_(n-1))/2, a particular solution is

 W=-kappa (L A)[r^2 H_(n+1)/(4(n+2))+r^4 H_(n-1)/(8(n+1))].

Its value at ray1 is0 and at ray2 is

 W(v2)=-kappa (L A) cos(n alpha) sin(alpha) n/[8(n+1)(n+2)].

The actual degree n+3 wall values are -n a4 A and -n cos(n alpha)b4 A. Adding the two harmonic terms of degree n+3, and using sin((n+3)alpha)=0, yields EXACTLY

 L A = c_n D4 A, c_n=8(n+1)(n+2)/(kappa sin alpha)>0.       (C)

Thus (-partial_s^2+c_n D4-kappa^2/4)A=0 periodically. Every k^2 term was retained; it cancels from this first resonant condition because the preceding radial term already has zero ray traces.

## Two-phase consequence for D4>=0

If D4 is identically zero, C gives A''+kappa^2 A/4=0. Its nonzero solutions are antiperiodic over2pi/kappa, hence none is periodic.

If D4>=0 and not identically zero, every nontrivial REAL periodic solution of C is nowhere zero. Otherwise its simple zeros divide the circle into at least two nodal intervals. One has length ell<=pi/kappa. On it integration by parts gives integral |A'|^2 <=kappa^2 integral A^2/4, whereas the Dirichlet interval inequality gives integral |A'|^2 >=pi^2/ell^2 integral A^2 >=kappa^2 integral A^2, a contradiction. Zeros are simple by elementary ODE uniqueness, and cannot accumulate without a zero Cauchy datum. The interval inequality follows by the sine expansion or the elementary ground-state identity for sin(pi x/ell).

The real periodic kernel for each n is at most one dimensional: two independent solutions would have a nontrivial linear combination zero at a chosen point. For different degrees n,m, choose positive periodic solutions A_n,A_m if they exist. Subtract their equations after cross-multiplication and integrate. It gives (c_n-c_m) integral D4 A_n A_m=0, impossible because c_n is strictly increasing and D4 is nonzero nonnegative. Hence across ALL multiples n of3 there is at most ONE degree with a nontrivial periodic kernel, and it has real dimension1.

For an actual unit-plane field, Re U and Im U are linearly independent over R on its connected true exterior: a nontrivial real combination has a nonzero sinusoidal incident part at infinity and an O(1/r) scattered remainder. It cannot vanish on an open set by unique continuation. Each combination is a nonzero real Helmholtz field with whole old-wall zero trace, hence has finite boundary order by C033.

Apply the preceding first-degree argument to each real component. If they have different first degrees, the at-most-one-degree conclusion is contradicted. If they have the same degree, their leading periodic profiles are real proportional. Subtract that multiple of one real component from the other. This is still a nonzero physical real combination, has finite boundary order, and has a strictly higher first nonidentically zero transverse degree. That again contradicts the at-most-one-degree conclusion. Full flatness along the circle is excluded by finite boundary order. Therefore NO actual original same-data pair can have this entire exposed contact circle and D4>=0.

This does not infer whole-field phase locking merely from one leading coefficient. It excludes every possible higher leading degree needed after cancellation. The old two-phase helicoid counterexample retains such higher degrees and is not contradicted. No whole obstacle symmetry, analytic wall, connected boundary, fixed vanishing order, or extension into solids is assumed.


---

# Exact convergent two-phase hostile test and its physical limit

Complete selected proof. This is not an original scattering pair.

The sign restriction in the circular result cannot be dropped using leading-mode counting: for constant D4=-3 kappa^3 sin(alpha)/640, n=3 equation(C1) has the two independent periodic real solutions cos(kappa s), sin(kappa s). The following finite formula realizes this at the FULL local PDE and whole-sheet level, not just finite formal order.

Fix R>0,k>0, put t=x^2+y^2, K=k^2, kappa=1/R, mu=-3/(4R^2), and h(X)=3X^2-3(K+mu)X^4/16. Define g(t) as the Taylor polynomial through degree4 at t=R^2 of the real analytic function

 h(R-sqrt(t)) / [R (sqrt(t)/R)^(3/2)].

Only this finite Taylor polynomial is used; g is a real polynomial. Let L_t=4t partial_t^2+8 partial_t. For j=0,...,4 set

 f_j(z)=(-1)^j/j! * partial_K^j [sin(sqrt(K)z)/sqrt(K)],
 W(t,z)=sum_(j=0)^4 (-1)^j (L_t^j g)(t) f_j(z),
 U_*(x,y,z)=(x+i y) W(x^2+y^2,z).

The K derivatives in f_j act only on the displayed sine expression, not on g. Every f_j is entire in z, real for real z, odd, and satisfies (partial_z^2+K)f_0=0, (partial_z^2+K)f_j=f_(j-1) for j>=1; f0'(0)=1 and f_j'(0)=0 for j>=1. Since L_t lowers polynomial degree, L_t^5g=0. Direct telescoping proves

 (Delta+K)U_*=(x+i y)[L_t W+W_zz+K W]=0

on all R3. It is an entire Cartesian Helmholtz field with U_*=0 on the WHOLE plane z=0. No convergence theorem or numerical fit is needed.

Near the circle rho=R,z=0, use X=R-rho,Y=z, theta=s/R,a=1-X/R. Then

 V_*=a^(1/2)U_*=exp(i theta) F(X,Y),
 F=R a^(3/2) W(R^2a^2,Y).

F is real analytic, zero at Y=0, and F_Y(X,0)=h(X)+O(X^5). Its exact reduced equation is

 Delta_perp F+[K+mu/a^2]F=0.

Consequently F_0=F_1=F_2=0, F_3=H3, F_4=0, and F_5=-(K+mu)r^2 H3/16. This follows directly by the polynomial Cauchy recursion, or by differentiating the displayed exact equation and the exact initial Taylor coefficients. In particular no uncontrolled remainder is used to infer a zero sheet.

For X near0 write F(X,Xv)=X^3 G(X,v). The analytic quotient exists by the Taylor degree bound, and G(0,v)=3v-v^3. Its simple root v=sqrt(3) supplies a real analytic branch v=v(X) by the usual implicit function theorem. Reparametrizing by signed projection on v_alpha, alpha=pi/3, gives a whole analytic sheet r v_alpha+f_2(r)w_alpha through the circle, with f_2,2=f_2,3=0. The sheet is independent of theta and smooth around the ENTIRE circle. Its quartic coefficient is fixed by the complete n=3 equation already derived:

 f_2,4=mu/c3=-3 kappa^3 sin(pi/3)/640<0.

The first sheet is Y=0, so f_1=0. Both full sheets are exact zeros of U_*. Re U_* and Im U_* are independent on every full circular tube because W is real and nonzero and the factors are cos(theta),sin(theta). Their real Gram matrix on any rotational tube fluid sector has two strictly positive equal diagonal entries and zero off-diagonal entry. This is an exact local two-phase realization with a closed rational-angle contact curve and a compatible convergent full jet. It refutes extending the nonnegative-defect exclusion to all signs using the same mode argument.

It is NOT a physical original pair. If this entire U_* agreed on a fluid open set with an actual unit-plane field for a bounded obstacle, unique continuation on its connected exterior would make them equal throughout that exterior. On the far part of z=0 the entire U_* is zero, whereas the actual field has modulus at least1-O(1/r), a contradiction. This blocks exact realization of THIS field, not every other field sharing some finite wall jets or a different global continuation. No free closed/radiative data are identified.


# Exact carried orthogonal algebra (historical theorem assumes nowherezero twist)

## 1. Actual common jets and an arbitrary closed normal frame

Use the physical hypotheses in the new statement. The full C033 proof carried below gives Rellich equality on E only, smoothness to each wall, and finite order of the nontrivial real component at every wall point. The complete first proof explains how exposed transversality makes a whole local fluid quadrant belong to E and gives common smooth jets along the periodic curve without continuing either solution through a solid. The same argument applies to the present arbitrary smooth closed curve.

Choose its arclength orientation, put t=gamma', and let the actual outward normals n1,n2 be the normal frame. Orthogonality gives smooth real functions kappa1,kappa2,tau with

t'=kappa1 n1+kappa2 n2,
n1'=-kappa1 t+tau n2,
n2'=-kappa2 t-tau n1.

The sign of the ambient orientation of (t,n1,n2) is immaterial. A sufficiently small whole normal tube exists because the curve is smooth, embedded and compact. With a=1-kappa1 X-kappa2 Y and J=-Y partial_X+X partial_Y its metric is

(dX-tau Y ds)^2+(dY+tau X ds)^2+a^2 ds^2.

Write D=partial_s-tau J. Its coordinate divergence is zero. The volume element is a, and the Dirichlet energy in these coordinates has normal coefficient a and tangential expression a^-1|D u|^2. Integration by parts therefore yields the exact operator

Delta=Delta_perp-(kappa1 partial_X+kappa2 partial_Y)/a+a^-1 D(a^-1 D).          (1.1)

Here a>0 on a sufficiently small tube. In particular D acts on its coefficients as well as on u; those derivatives have not been discarded.

Let P_j(s,X,Y) be the homogeneous transverse Taylor coefficients of the common actual jet. As in the complete first proof, a finite least n with P_n not identically zero exists. If every coefficient vanished identically around the curve, all its tangential derivatives would vanish too, contradicting finite boundary order for Re U_D1. All lower coefficients and their s derivatives vanish identically. The lowest normal degree of (1.1) and the two zero axes give

P_n=A(s)H_n, H_n=Im(X+iY)^n, n even, n>=2,                                  (1.2)

with smooth periodic complex A not identically zero. No nonvanishing of A at every point is assumed at this step.

## 2. General next coefficients and the cancellation of curvature

Put zeta=X+iY and kappa dot x=kappa1 X+kappa2 Y. At the next degree, (1.1) gives

Delta_perp P_(n+1)=A(kappa dot grad)H_n.

The two quadratic graph terms determine its two axis values. The unique solution is

P_(n+1)=A[Q_c+(kappa dot x)H_n/2],
Q_c=-n b2 Re zeta^(n+1)+n a2 Im zeta^(n+1).                                 (2.1)

Indeed Delta_perp((kappa dot x)H_n)=2(kappa dot grad)H_n. At Y=0 the required value is -n b2 A X^(n+1), and at X=0 it is n a2 epsilon_n A Y^(n+1), epsilon_n=(-1)^(n/2), exactly those of Q_c. A difference would be a harmonic polynomial of odd degree n+1 vanishing on both axes, hence zero. The s dependence of kappa,a2,b2 causes no missing terms at this degree, since tangential derivatives preserve normal degree.

At degree n the equation becomes

Delta_perp P_(n+2)=A F_n-A''H_n+n(2tau A'+tau' A)Re zeta^n
                       +(tau^2 n^2-k^2)A H_n,                              (2.2)
F_n=(kappa dot grad)Q_c+|kappa|^2H_n/2
                       +3(kappa dot x)(kappa dot grad)H_n/2.                 (2.3)

To check the variable coefficients carefully, expand a^-1=1+kappa dot x+O(r^2). Its normal first-order term acting on P_(n+1) and the next normal coefficient acting on P_n give precisely (2.3). At degree n the tangential term in (1.1) is D^2(AH_n). Since D a is O(r), the derivative of a^-1 contributes only degree n+1 or higher. Since tau may vary,

D^2(AH_n)=A''H_n-n(2tau A'+tau' A)Re zeta^n-tau^2 n^2 A H_n.

This includes the tau' term absent in the earlier constant-rate example.

Write p(phi)=P_(n+2)(s,cos phi,sin phi) and m=n+2. The boundary substitutions, with all cubic terms retained, give

p(0)=-n A[b3+(n+1)a2 b2+b2 kappa1/2],
p(pi/2)=n epsilon_n A[a3+(n+1)a2 b2+a2 kappa2/2].                             (2.4)

For verification, partial_Y H_n=nX^(n-1) on Y=0 and partial_X H_n=-n epsilon_n Y^(n-1) on X=0. The second pure normal derivatives there vanish. The corresponding derivatives of the bracket in (2.1) are n[(n+1)a2+kappa1/2]X^n and -n epsilon_n[(n+1)b2+kappa2/2]Y^n. Inserting the graph displacement proves (2.4). Quartic wall terms first enter the next degree.

Projection onto psi=sin((n+2)phi) on [0,pi/2], integrating twice by parts, yields the endpoint expression

integral psi Delta_perp P_(n+2)
 =n(n+2)A[a3-b3+(a2 kappa2-b2 kappa1)/2].                                   (2.5)

The elementary integrals of psi against sin(n phi) and cos(n phi) are respectively 0 and (n+2)/(2(n+1)). Also

(kappa dot x)(kappa dot grad)H_n on r=1
 =n[|kappa|^2 sin(n phi)/2
       +(kappa1^2-kappa2^2)sin((n-2)phi)/2
       +kappa1 kappa2 cos((n-2)phi)].                                       (2.6)

Every term in (2.6) has zero psi projection. The sine terms are orthogonal even modes; for the cosine term the product-to-sum frequencies are 2n and 4, both multiples of four, whose sine integrals on [0,pi/2] vanish. For n=2 the zero sine mode is identically zero and the same cosine calculation remains valid.

Finally the coefficient of Re zeta^n in (kappa dot grad)Q_c is n(n+1)(a2 kappa2-b2 kappa1). Thus

integral psi F_n=n(n+2)(a2 kappa2-b2 kappa1)/2.                               (2.7)

This EXACTLY cancels the curvature term in (2.5). Projecting (2.2) and dividing by n(n+2) proves the full equation

tau A'+(tau'/2)A=(n+1)(a3-b3)A.                                             (2.8)

It uses every necessary physical PDE and wall term. In particular the curvature terms were computed before cancellation, not omitted by a flat-space substitution.

## 3. The closed-curve consequence

By hypothesis tau is nowhere zero, so (2.8) is a regular real-coefficient first-order ODE. Its nontrivial smooth solution A is nowhere zero and has the exact multiplier

exp integral[(n+1)(a3-b3)/tau-tau'/(2tau)]ds.

The derivative integral of log|tau| is zero over the closed curve because tau has a constant sign and is periodic. Since A is periodic, and the displayed exponent is real, the other integral must be zero. This proves new statement A, including its exact leading-order and transport assertions. It imposes no restriction on other components and does not cover zeros of tau, nonorthogonal contact, or competitors lacking the specified whole exposed curve.



# Complete carrying C033 statement and proof

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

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


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.

