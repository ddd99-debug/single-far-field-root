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
