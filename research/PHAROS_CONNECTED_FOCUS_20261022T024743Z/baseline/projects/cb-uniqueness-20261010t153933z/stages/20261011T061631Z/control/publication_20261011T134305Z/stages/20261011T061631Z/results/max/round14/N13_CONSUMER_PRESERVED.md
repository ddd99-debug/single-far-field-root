# Original-pair phase consumer, distinct from the source layer

Worker max, controlled round13, stage20261011T061631Z.
AUTHOR / UNVERIFIED. No fact_submit is authorized or called.
This is a check of MAIN24 and the newly exposed root argument
OPERATOR_HEARTBEAT_1222_NODAL_COMPONENT_PERIOD.md
(finding639c83813e0f3042), not an independent novelty claim or an
accepted extension of the control facts.

## 1. Exact actual-field scope

Use the original strict nested equal-data pair from accepted
ccec61f8b1a236b2, with the fixed k>0, d and coefficient-one plane.
The actual total field U is smooth on the closure of the bounded
shell Omega, satisfies (Delta+k²)U=0 there, and vanishes on BOTH
complete original walls. It extends analytically through the outer
wall into the connected actual inner exterior G_-, with

 U(x)=exp(ik d.x)+O(1/|x|) at infinity.                   (1.1)

No additional physical illumination, Cauchy datum or free shell
eigenfunction is used. Put S=|U|² and J=Im(bar U grad U).
Direct differentiation gives div J=0.

The claim checked here is a NECESSARY condition for that hypothetical
actual pair:

For EVERY connected component C of {x in Omega: U(x)!=0}, there is
a closed piecewise smooth curve gamma contained in C with

 integral_gamma Im(dU/U)=2pi m, m a nonzero integer.      (1.2)

Thus no such component admits a single continuous real argument of U.
It is not a statement that every loop has nonzero winding, a
classification of nodal strata, or a proof of uniqueness.

## 2. Why a zero-period component supplies an admissible phase test

On C the smooth real one-form alpha=Im(dU/U) is closed: locally U
has a smooth argument and alpha is its differential. Suppose every
closed piecewise smooth curve in C had zero alpha period.
An open connected subset of Euclidean space is piecewise-smooth
path connected: the points reachable by finite polygonal paths
form a nonempty relatively open and relatively closed subset.
Fix a base point and integrate alpha along such paths. Zero
periods make the integral independent of path. Local primitives
show that the resulting function theta is smooth, and its
additive constant can be chosen so that

 U/|U|=exp(i theta), J=S grad theta on C.                (2.1)

Theta need not be bounded as zeros or either wall are approached.

Choose smooth chi on [0,infinity), zero on [0,1] and one on [4,infinity),
with 0<=chi<=1 and bounded derivative. For epsilon>0 define on the
WHOLE shell

 phi_epsilon=chi(S/epsilon²) arctan(theta) on C,
 phi_epsilon=0 off C.                                  (2.2)

This extension is admissible without a smooth boundary for C.
Every relative boundary point of C inside Omega has U=0: at a
nonzero point a sufficiently small ball is in {U!=0}, is connected,
and lies in exactly one component. Near any boundary point with
U=0 the cutoff in (2.2) is identically zero for fixed epsilon.
Furthermore U vanishes on the compact entire physical boundary,
so the cutoff is zero on a full neighborhood of BOTH original
walls. Its support is compact in Omega.

On its remaining support |U|>=epsilon,
|grad theta|=|J|/S<=|grad U|/epsilon. Arctan(theta) is bounded,
and its derivative is at most |grad theta|. Hence phi_epsilon
has finite H¹ norm, with no estimate on theta itself required.
It belongs to H_0¹(Omega) and can be used in the divergence test;
locally the zero extension is also smooth wherever it meets
the boundary of C. No capacity or nodal measure assumption
is involved in this admissibility argument.

## 3. Full zero-set and wall cutoff error

Testing the WHOLE-SHELL equation div J=0 by (2.2) gives

 integral_C chi(S/epsilon²) S|grad theta|²/(1+theta²)
   =-integral_C arctan(theta) J.grad[chi(S/epsilon²)].   (3.1)

The right integrand is supported in
A_epsilon={epsilon<=|U|<=2epsilon}. On this set,

 |J|<=|U||grad U|, |grad S|<=2|U||grad U|,
 |J.grad chi(S/epsilon²)|
     <=8||chi'||_infinity |grad U|².                    (3.2)

Thus the right side in absolute value is at most

 4pi||chi'||_infinity
                integral_(C intersect A_epsilon)|grad U|² ->0.    (3.3)

This limit uses dominated convergence on the bounded original
shell. The integrable dominating function is |grad U|², because
U is smooth up to both complete walls. For every fixed x, the
annulus indicator tends to zero; at U(x)=0 it is already zero
for every epsilon>0. In particular this proof does NOT need
the nodal set to have measure zero, finite capacity, a
stratification or a rank-two regular part.

The left side of (3.1) is nonnegative and its cutoff tends to
one at each point of C. Fatou's lemma gives

 integral_C S|grad theta|²/(1+theta²)=0.                 (3.4)

Since its integrand is continuous and S>0 on C, grad theta=0
on C. Its connectedness makes theta a constant theta_*.

## 4. The connected actual exterior and the unit plane

The real Helmholtz field Im(exp(-i theta_*)U) now vanishes on the
nonempty OPEN set C. The inherited interior analyticity on the
CONNECTED ACTUAL G_- makes it zero everywhere in G_-.
No equality in a disconnected hidden fluid component and no
simple-connectedness of the shell has been inserted.

For sufficiently large t_j>0 with
k t_j-theta_*=pi/2 modulo 2pi, the points t_j d belong to G_-:
the original inner obstacle is bounded. Equation (1.1) gives

 Im(exp(-i theta_*)U(t_j d))=1+O(1/t_j),

contradicting its identical vanishing. Hence a nonzero period
exists on each C.

Every closed-loop period of alpha is in 2pi Z. Subdivide the
loop into finitely many local-argument neighborhoods and add
the argument increments. Initial and final U/|U| agree, so
the total change is an integer multiple of 2pi. This proves
the full integer assertion in (1.2).

## 5. Comparison with MAIN24's two-wall test

The weaker MAIN24 premise was one smooth real theta on the entire
open shell such that J=S grad theta. It too is prohibited, and
its sharper wall error checks as stated.

At either complete wall use the inward coordinate n. Smooth
Dirichlet/Helmholtz data give
U=n a-(H_in/2)n²a+O(n³), uniformly even where a=0.
The n² coefficient is a REAL multiple of a, hence
J.normal_in=O(n³). Choose a distance cutoff chi_sigma which
vanishes within sigma of both walls and equals one beyond
2sigma. The test chi_sigma arctan(theta) has error bounded by

 C sigma³ * sigma^(-1) * sigma=C sigma³

after integrating each collar. The bounded arctangent controls
a phase that diverges near a wall. Fatou again forces J=0,
followed by the connected-G_- contradiction in Section4.
There is no suppressed second-wall flux.

The |U| cutoff in Sections2--3 is stronger: it works with a
phase on only one component and simultaneously controls all
physical walls and all intervening interior zeros. This stronger
argument is the exposed ROOT contribution, read and checked
within the existing N13 assignment. Neither version is a
verified fact in this round.

## 6. The exact topology/source premise still missing

If U were nowhere zero in the shell, zero periods of Im(dU/U)
would supply the prohibited global phase by path integration.
If U=f V with a GLOBAL smooth real f and GLOBAL nonvanishing
complex V, then

 J=f² Im(bar V grad V)=S Im(dV/V).

Zero periods of Im(dV/V) would again supply a prohibited phase,
including through zeros of f. The same applies if that phase
one-form extends smoothly and exactly over the complete shell.

These are additional premises. Accepted9777 supplies LOCAL
primitive factors of the outer normal derivative and local
actual-source divisibility criteria. It gives neither a global
real factorization of U nor zero periods, a simply connected
shell, or control of the phase map on every nodal component.
A nonzero period may arise from an original shell handle,
from zeros, or from another global loop arrangement not
classified here. No small-meridian or rank-two-stratum
conclusion is inferred.

In the critical patch of the round13 source calculation,
gamma!=0 pushes the transverse root off the real n>0 slice.
The field is consequently nonzero in that LOCAL collar and
has a local smooth argument on a small contractible chart.
This does not contradict (1.2): the chart is not an entire
component of the nodal complement, and testing only its
divergence would leave its artificial side-boundary flux.

Finally (1.2) concerns U alone. It sets no additional actual
control moment c_h(s,0) equal to zero. The source calculation
has the positive quantity

 Q_psi(h)=K_* integral psi_0² j_0 g_0^{tt}
           |e r_0|^(7/3)|gamma|^(-2/3)[c_h(s,0)/e]² ds

on BOTH sides of its leading signed identity.
Its first unpaid step is M_0(s,.) perpendicular to Hcal_0,
plus all other factor and stratum conditions from accepted9777.
There is no identified correlation between the forced global
period and that real moment which makes it vanish.

There is a direct test of the suggested phase/source connection.
On any fixed closed loop with U!=0, the field-direction differential
of the one-form in the ACTUAL v_h direction is

 delta[Im(dU/U)]=Im[(U dv_h-v_h dU)/U²]=d Im(v_h/U).

Its period is zero for every actual h, without using Ah=0.
No equal-data path is assumed; this is a pointwise differential
formula for the field and its actual derivative. It shows why
preservation of the integer winding on existing loops adds no
linear divisor-moment equation. It makes no assertion about
creation, motion or topology changes of zeros.

Route assessment: no for obtaining source annihilation from
the leading imaginary energy identity alone; uncertain for a
new estimate that uses the actual complete source and the
global phase periods together. The consumer remains a necessary
condition compatible with unexcluded original pairs.
General N/X/CB/SC remain OPEN. No extra task, actor, native
submission or automatic next round is initiated.
