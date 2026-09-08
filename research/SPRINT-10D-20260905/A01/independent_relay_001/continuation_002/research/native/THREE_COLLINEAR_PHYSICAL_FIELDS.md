# A sharper consequence of the quadratic and cubic trace constraints

RH_MODE=RETHLAS_ONLY; authorized history-aware mathematical attempt.
Dependencies: the geometry, regular-patch and Cauchy lemmas proved in the
native-correct M4 input. No new full-goal claim or native verdict is made.

## Hypotheses and intended use

Suppose three distinct original physical obstacles D_0,D_1,D_t have
zero extensions satisfying

    W_t=(1-t)W_0+tW_1, t in C minus {0,1}.

All use the same original k,d, coefficient-one plane and full far field.
The aim was to improve the M4 affine-space argument into a no-three-on-a-
line result, which might sharpen the count or restrict physical branching.

# lemma lem:third-point-forces-hidden-proportionality

## statement
After exchanging D_0,D_1 if necessary, there is a nonempty smooth patch
Gamma subset boundary(D_0) intersect G_(D_1), and a bounded component C
of G_(D_0) intersect G_(D_1) adjacent to Gamma, on which

    U_1=c U_0, c=(t-1)/t, c!=0,1.

On Gamma the third obstacle locally occupies the exterior side of D_0;
the two first fields have zero trace there and their normal derivatives
satisfy partial_nu U_1=c partial_nu U_0. This is a necessary consequence,
not a proof that such a physical triple exists.

## proof
The M4 separating-patch lemma supplies, after exchange, a relatively open
patch of boundary(D_0) strictly inside G_(D_1). If we exchange labels,
replace t by 1-t; it is still neither zero nor one. Shrink to a patch
where A=partial_nu U_0 is nowhere zero, and use the finite regular-patch
argument on the three boundaries. Choose nu toward the exterior of D_0;
write + for that side and - for its interior. Since U_1 is smooth
through the patch, put C_1=U_1|Gamma and B=partial_nu U_1|Gamma. Then

    w_t=t C_1,
    p_(t,+)=(1-t)A+tB,
    p_(t,-)=tB,
    J_t=(1-t)A.

Because W_t is a physical zero extension, J_t w_t=0. The constants
t,1-t and A are nonzero, so C_1=0 identically on Gamma. Cauchy uniqueness
implies B cannot vanish on a whole nonempty subpatch, since U_1 is a
nonzero physical field on connected G_(D_1). Shrink again so B!=0.

The cubic physical identity J_t p_(t,+) p_(t,-)=0 now forces
p_(t,+)=0, and hence B=((t-1)/t)A=cA. Also J_t!=0, so the patch must
be an actual boundary of D_t: off its boundary both derivatives would
match. The minus-side derivative is tB!=0, while the plus-side derivative
is zero, so the physical zero side of D_t is the plus side. The claimed
local side switch follows.

On the plus half-neighborhood, U_1-cU_0 solves Helmholtz with both zero
value and zero normal derivative on Gamma. The M4 Cauchy lemma makes it
zero there. Analytic continuation then gives U_1=cU_0 on the connected
common-exterior component C containing that half-neighborhood.

If C were unbounded, it would contain the common exterior of a sufficiently
large ball (both obstacles are bounded), where equal far fields and
Rellich continuation give U_1=U_0. Thus (c-1)U_0=0 near infinity. Since
c!=1 and U_0 is nonzero, this is impossible. Hence C is bounded. QED.

## Direct screen and flux tests of the next implication

The tempting next line was that outgoingness fixes the incident amplitude
under all analytic continuations, so c must equal one even on this hidden
component. The complete M5 screen-potential candidate tests the underlying
analytic-continuation assertion and gives exact additive plane-wave
monodromy. That auxiliary construction does not yet impose Dirichlet on
the cut and therefore does not by itself settle scalar proportionality
of physical branches. A further planar Dirichlet screen test is developed
separately, keeping its edge and zero-thickness failure explicit.

Ordinary current conservation alone has no sign obstruction to a constant
c: for J(U)=Im(conjugate(U) grad U), the proportionality gives
J(U_1)=|c|^2 J(U_0). On the zero boundary patch both currents have zero
normal trace already. A zero net flux through a closed surface remains
zero after multiplication by |c|^2. No inference c=1 follows from that
calculation. The helper's separate physical-branch attack investigates
whether stronger whole-domain information supplies the missing step.

## First open arrow and reproducibility

The first open arrow is **the original complete smooth Dirichlet obstacle
structure excludes the bounded proportional branch just derived**.
This note has not proved that assertion. Reproduce the necessary lemma
by substituting the four displayed traces into the two exact polynomial
constraints, then applying the explicitly scoped M4 Cauchy proof.
