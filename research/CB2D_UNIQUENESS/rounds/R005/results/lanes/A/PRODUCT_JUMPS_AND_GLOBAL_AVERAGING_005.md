# R005 A005: full interior-product jumps and the precise averaging debt

Status: AUTHOR_RESEARCH. This answers the parent's concrete challenge to A004 using the original interior identity, and independently tests the proposed global regularization. It does not assume that T=0 continues across either source wall.

## Hypotheses and notation

Use the exact four branch-qualified fields of R002 N2b, with its fixed source cut, positive unit-speed gamma, full E/E^c kernels and actual logarithms. Write L^{sigma rho}=p-U^{sigma rho}, M^{sigma rho}=p^(-1)-U^{#;sigma rho}, T^{sigma rho}=L^{sigma rho}M^{sigma rho}-1, sigma,rho in {i,e}. These are complete layer integrals, not arbitrary extensions. The ii identity is exactly

L^ii=p, M^ii=p^(-1), T^ii=0 on D x D*.                 (1)

For b=gamma(t), c=gamma(u), put

A=integral_t^T0 J((b-gamma(s))(w-conjugate(gamma(s))))q(s)ds,
B=the same integral with conjugate(q),
C=integral_u^T0 J((z-gamma(s))(conjugate(c)-conjugate(gamma(s))))q(s)ds,
D=the same integral with conjugate(q).

The letters A,B are used on a z-source trace; C,D on a w-source trace. At a corner all four use the SAME point (b,conjugate(c)). They are entire arc potentials in the displayed field variables. They do not replace the nonlocal mixed-domain layer integrals.

## 1. Exact single and double product jumps

N2b gives U^{e rho}-U^{i rho}=-i A/2 and its companion -i B/2. Therefore

L^{e rho}-L^{i rho}=i A/2,
M^{e rho}-M^{i rho}=i B/2,
T^{e rho}-T^{i rho}
 = (i/2)(A M^{i rho}+B L^{i rho})-AB/4.              (2)

Across the w wall the signs reverse:

L^{sigma e}-L^{sigma i}=-i C/2,
M^{sigma e}-M^{sigma i}=-i D/2,
T^{sigma e}-T^{sigma i}
 = -(i/2)(C M^{sigma i}+D L^{sigma i})-CD/4.          (3)

These follow by multiplying the full layers before taking the difference; in particular the mixed M^{ie},L^{ie} in the ee-minus-ie jump remain present. At a corner the two operations commute and give

T^ee-T^ei-T^ie+T^ii=(AD+BC)/4.                        (4)

To check (4), the z-jump formula changes under a w-jump by
(i/2)[A(-iD/2)+B(-iC/2)]. The arc potentials themselves are entire, so they have no source jump. This proves the displayed sign and preserves every cross term.

By (1), the directly available one-face identities are only

T^ei(b,w)=(i/2)(p B+p^(-1)A)-AB/4, w in D*,
T^ie(z,conjugate(c))=-(i/2)(p D+p^(-1)C)-CD/4, z in D. (5)

They are not ee identities in the other coordinate's exterior. Continuing their entire right sides across that other wall misses exactly (2)-(4).

At a corner put Q=C-A=integral_u^t J q and Q#=D-B=integral_u^t J conjugate(q), with the actual extra full source turns when present. The complete ee formula is

T^ee=-(i/2)(p Q#+p^(-1)Q)-QQ#/4.                    (6)

The actual two zero phases require Q=Q#=0. Equation (6) then gives T^ee=0, but T^ee=0 alone does not imply those two equations. No integer is chosen after solving this quadratic condition.

## 2. Substitution at an actual mixed zero: the apparent extra equation cancels

At an actual z-mixed zero, L^ee=p and M^ee=p^(-1). Equation (2) therefore fixes

L^ie=p-i A/2, M^ie=p^(-1)-i B/2,
T^ie=-(i/2)(p B+p^(-1)A)-AB/4.                       (7)

Substituting all of (7), rather than deleting its mixed terms, into (2) gives

T^ee=[-(i/2)(p B+p^(-1)A)-AB/4]
      +(i/2)[A(p^(-1)-iB/2)+B(p-iA/2)]-AB/4=0.       (8)

The two original p terms and the complete AB term cancel exactly. Hence T^ii=0 plus the correct product jump produces no third independent local mixed equation after the two actual phase equations. The new A004 nonidentity of an ENTIRE legal fiber remains valid, but it cannot be turned into a continuation theorem by this algebra.

For a conditional full closed mixed cycle, the same cancellation occurs at every point before integration. Integrating (8) over the whole source circle is zero identically and does not alter A004's surviving nonsymmetric two-source kernel. Transporting the fixed source cut changes A,B by their complete full-wall periods; the mixed layer terms change by the compensating original deck terms in (2). Omitting that transport would incorrectly manufacture an additional circle constraint.

## 3. A real diagonal positivity that cannot be transferred off the diagonal

At the physical diagonal b=c and the same reference cut, C=A and D=B, and J((b-a)(conjugate(b)-conjugate(a))) is real. Consequently B=conjugate(A), and the double jump (4) equals |A|^2/2. This is a valid scalar positivity on that physical diagonal.

At a genuine off-diagonal corner or mixed point, the kernel arguments are complex and this conjugacy is absent. The actual arrival measure is on S's source faces, not on the physical diagonal. No theorem permits replacing the full double jump (AD+BC)/4 there by |A|^2/2 or pushing its actual measure to the diagonal while keeping the equations. A positive diagonal of a two-variable kernel alone is not a positive quadratic form. Thus this real diagonal observation supplies no new sign for the same-S mixed cycle.

## 4. Independent challenge to main M005: polynomial damping and Abel means

The complete body of main M_GLOBAL_ACTION_REGULARIZATION_SCREEN_005.md was read. Its stated obstruction is valid for the proposed term-by-term angular Fubini argument: the presently proved coordinate control is logarithmic, while absolute source-action bounds contain exp(C sqrt(r)) and powers of the actual n. Multiplication by xi^m removes only powers of r. A bounded nonzero exterior holomorphic multiplier cannot uniformly supply exp(-epsilon sqrt(r)) decay, since its expansion at infinity has a first nonzero inverse power. This last argument is independently the removable-singularity/Taylor argument, not an assumed restriction on all bounded functions on S.

An often tempting alternative is to avoid boundary Fubini by working on interior disk circles. For each radius r0<1 the image of that circle in S is compact; the exact full source integral can indeed be interchanged there. A holomorphic source term then has its ordinary circle mean equal to its value at the disk center. However, passing to the actual angular trace still needs uniform integrability, or another justified limit theorem for the separate terms. Interior Abel means alone are not their Lebesgue angular integrals. Treating those means as a replacement arrival probability would change the target measure. The combined action is constant on S, so its limit is harmless, but that constant does not control its individual source pieces.

A cutoff to compact mixed collars also does not solve the problem: all terms are integrable on each such cutoff, but the cutoff is not the boundary value of the required global holomorphic multiplier. The bounded holomorphic mean identity for the original mu cannot be applied to the resulting conditional measure. This repeats neither a moment proof nor a source-small-value estimate.

One executable improvement is to construct controlled characteristic paths uniformly in the finite source endpoint and the distant coordinate, with the actual extra n turns inserted on one fixed exterior loop; on compact endpoint regions this pays a uniform path-length/trace bound. At large r it still leaves the same square-root exponential source majorant, and so does not by itself pay global Fubini. A complete cancellation formula for the COMBINED action, retaining the p terms and mixed product jumps, would have to supply a genuinely better bound or a sign before any global averaging exclusion follows. Equations (2)-(8) show that the simplest such product-jump cancellation supplies only the already imposed phase equations.

## 5. Exact state after this probe

Paid: the four full product jumps, their symmetric double jump, the retained mixed-domain terms, and the exact cancellation at an actual mixed zero. The source-product fiber nonidentity of A004 survives; no conflict with T^ii=0 occurs because the ii and ee domains are separated by the displayed nonzero jumps.

Unpaid: an independent original-source condition that rules out the maximal actual mixed continuation alternatives. Neither diagonal positivity, a full-circle integral of the canceled product jump, nor an interior Abel mean has paid that condition.

Reproduce (2) and (3) by multiplying the two full layer jumps, obtain (4) in both orders, and substitute (7) term by term in (8). Check that every use of Sq=p stays in ii or its original physical trace. No auxiliary field, free source, omitted full turn, analytic-wall assumption, verifier call or nonauthor status is used.

Terminal verdict: CHECKPOINT.
