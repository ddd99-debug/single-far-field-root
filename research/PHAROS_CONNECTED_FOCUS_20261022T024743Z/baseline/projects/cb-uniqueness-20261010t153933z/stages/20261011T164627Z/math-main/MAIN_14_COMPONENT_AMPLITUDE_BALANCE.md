# Main14 — whole-component amplitude measures, with side multiplicities

2026-10-11 19:46UTC. PERSONAL DERIVATION, UNVERIFIED. No submission,
assignment or expansion of the existing N24 whole review. This is a
continuation of MAIN13, with a direct construction independent of its
unverified measure conclusion. Native fact/global-memory overlap search
preceded it. No novelty claim is made.

## The precise question

N23 deliberately asserts its positive-part formulas only on the full smooth
shell. Can the fixed-field amplitude identity be localized to each COMPLETE
connected component of {U!=0}, without imposing smooth component boundary,
finite perimeter, finitely many components, a global phase, or a clipped cap?
The following direct argument appears to do so. It supplies a necessary
component balance, not the opposite physical inequality needed for N.

Use accepted ccec61f8b1a236b2 for the SAME original strictly nested pair,
fixed arbitrary k,d, unit plane p, common U, complete shell Omega and actual
q/r on Gamma_-/Gamma_+. Use only the INTERIOR zero geometry of accepted
184062570f94c998: Z={U=0}=R union E, regular real hypersurface R with
nonzero gradient, and E locally H^2-null. Physical walls are smooth but
need not be analytic. No source-response estimate uniform at a wall is used.
Put rho=|U| and J=Im(bar U grad U). Let C be ANY connected component of
Omega minus Z, and extend rho_C=1_C rho by zero to all of R^3.

## 1. Direct construction on a possibly rough component

Let H be smooth nondecreasing, H=0 on (-infinity,1], H=1 on [2,infinity),
0<=H<=1, and define beta_e(t)=integral_0^t H(s/e)ds for t>=0.
Set T_e=1_C beta_e(rho), zero elsewhere. For each e>0 its support is
separated from Z and from both physical walls. It is smooth and compactly
supported in Omega: at every point of partial C one has rho=0, so it is
identically zero in a neighborhood of that point. At points with rho>0,
component membership is locally constant. There is no boundary jump.
No regular-value choice or Sard theorem is needed.

On C, rho is smooth and

    Delta rho = |J|^2/rho^3 - k^2 rho.

Consequently, on all of R^3,

    Delta T_e = lambda_e - k^2 1_C H(rho/e)rho dx,
    lambda_e = 1_C[H(rho/e)|J|^2/rho^3
                      +e^-1 H'(rho/e)|grad rho|^2]dx >=0.       (1)

A smooth test equal to one near the closed shell gives

    lambda_e(R^3)=k^2 integral_C H(rho/e)rho
                                        <=k^2 integral_C rho.  (2)

The functions T_e converge uniformly to rho_C, with error at most2e.
Their gradient norms are bounded by the same global bound on |grad U|.
Indeed grad T_e=1_C H(rho/e)grad rho. Thus their zero extensions are
uniformly Lipschitz, and their limit rho_C is Lipschitz, with its weak
gradient 1_C grad rho. This also proves that this extension is legitimate
without any trace theorem for the possibly rough component boundary.
The gradients converge in L2 by dominated convergence, so rho_C is in H1.
The second term of (1) converges in L1. Therefore the FULL e limit is

    nu_C=Delta rho_C+k^2rho_C dx >=0,
    nu_C(R^3)=k^2 integral_C rho.                           (3)

Uniform mass and common compact support promote distribution convergence
to convergence against continuous tests by uniform approximation. This
constructs a finite positive measure before any boundary classification.

The bound (2) also shows directly, by monotone convergence in its first
summand for a monotone choice of H, that

    integral_C |J|^2/rho^3 <= k^2 integral_C rho < infinity. (4)

No summation of uncontrolled interior cutoff constants is involved.

## 2. Classification without deleting a sheet side or a critical wall

For a nonnegative cutoff of B_r in B_2r, (3) and the local gradient bound
give

    nu_C(B_r)<=A sup_(B_2r intersect Omega)|grad U| r^2
                         +A k^2 sup_(B_2r)rho_C r^3.       (5)

Constants are independent of C. On a bounded neighborhood this is at most
A0 r^2, so nu_C charges no H^2-null set. The accepted interior E is locally
H^2-null; a countable exhaustion therefore gives nu_C(E)=0. This does not
assume E has a uniform source-ball bound up to a physical wall.

On a connected regular sheet patch choose signed normal coordinate t,
U=t a(s,t), a(s,0)!=0. Each local side belongs to exactly one component;
write iota_C^+,iota_C^- in {0,1} for whether that side belongs to C.
Both may equal1: a regular sheet need not globally separate components.
In this chart

    rho_C=[iota_C^+ t_+ + iota_C^- (-t)_+] |a(s,t)|.

Elementary local integration by parts gives the singular measure

    (iota_C^+ + iota_C^-)|partial_n U| dH^2 on R.           (6)

This is orientation independent, and the indicators are locally constant
on a sufficiently small connected sheet patch. In particular the component
coefficient can be0,1 or2. Replacing it always by1 would be an error.

At a physical wall point with nonzero conormal, an inward collar has
U=t a(s,t), a(s,0)!=0, so its sufficiently small connected inner side
belongs to one component. Let iota_C^-wall and iota_C^+wall indicate that
component on the inner and outer physical wall respectively. The local
wall densities are

    iota_C^-wall |q| on Gamma_-,
    iota_C^+wall |r| on Gamma_+.                           (7)

At a critical wall point grad U=0, (5) and continuity make the local
coefficient of r^2 arbitrarily small. Each compact critical set on a
smooth physical wall can be covered by O(h^-2) balls of radius O(h),
in finitely many fixed charts. Summing (5) gives O(epsilon) total measure
once those balls have sup|grad U|<=epsilon; rho_C vanishes at each center
and is bounded by O(epsilon h). Let epsilon decrease to zero. Hence both
wall-critical sets have zero nu_C mass. This proof is uniform in C and
does not require nonzero conormal almost everywhere as an extra assumption.

No measure can remain outside the closed shell. Off Z inside Omega,
component membership is locally constant; the density is
1_C |J|^2/rho^3. Combining the disjoint pieces gives the proposed full formula

    nu_C = 1_C |J|^2/rho^3 dx
         +(iota_C^+ + iota_C^-)|partial_n U| H^2|R
         +iota_C^-wall |q| dS_Gamma-
         +iota_C^+wall |r| dS_Gamma+.                     (8)

All surface integrals are weighted; no global bound on unweighted component
perimeter is asserted. Components that touch neither physical wall are
allowed, as are infinitely many components and an empty R.

## 3. Balance, strictness and countable reconstruction

Define M_C to be the sum of the three nonnegative surface integrals in(8).
The mass identity(3) becomes

    k^2 integral_C |U| = integral_C |U||grad arg U|^2 + M_C. (9)

The phase expression uses only local arguments, equivalently |J|^2/rho^3.
Accepted e1a550f65eb9c368 supplies a nonzero phase period on every nonzero
component of the ORIGINAL pair. A nonzero period forces J nonzero at some
point of that component, hence on an open set. Its integral in(9) is strictly
positive. Therefore, separately on EVERY complete component,

    M_C < k^2 integral_C |U|.                             (10)

This is not a contradictory estimate. It gives the precise quantity that
an independent physical reverse inequality would have to control. The
actual wall source portions in M_C are induced by U; they are not new
independently chosen sources. Its interior side multiplicities cannot be
dropped or assigned a favorable sign.

There are at most countably many components, because each contains a
rational point. Their amplitudes have disjoint interiors and
sum_C rho_C=rho in L1. By (3), the positive measures have total mass
sum_C nu_C(R^3)=k^2 integral_Omega rho, so their sum is a finite measure.
Testing against a smooth compact function and summing the L1 identities
shows sum_C nu_C=Delta rho+k^2rho. At a regular sheet the sum of the
side indicators is2, whether the two sides belong to the same or to
different components. At each noncritical physical wall it is1.
Thus (8) sums to MAIN13's full amplitude formula with no missing mass.
This argument derives that full formula from the component construction;
it does not presume MAIN13 is accepted.

## 4. Actual-source consumer and limits

One direct quantitative check is obtained from U=p-L_-q:

    integral_C |U| <= |C| + integral_Gamma- |q(y)|
                                 integral_C (4pi|x-y|)^-1 dx dS_y.

The integral kernel is finite even at the actual inner wall. This is an
upper bound for the right side of(10), not a lower bound on M_C. The outgoing
far-field norm is quadratic in q and is not the L1 wall expression in(8).
No identity supplied so far reverses(10). Selecting a favorable C, assuming
it touches a physical wall, or ignoring its internal sheet sides would add
unproved geometry. The full component construction pays a localization
operation for this FIXED amplitude, not any shape-response variation or
source annihilation theorem.

This note remains UNVERIFIED. It does not expand the frozen N24 review,
claim a general N/CB/SC result, or request another worker/call/helper. The
remaining stage and original absolute cutoff are unchanged.
