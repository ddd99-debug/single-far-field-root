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
