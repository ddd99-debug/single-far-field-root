# An actual nonzero phase period on every complex nodal component

Root exposed derivation, same authorized stage, heartbeat1222.
COMPLETE AUTHOR ARGUMENT / UNVERIFIED. This strengthens the precise
phase-exactness test in MAIN24 section1 using a cutoff at |U|=0.
It requires no global phase through zeros, zero-free shell, nodal
stratification, capacity hypothesis or new topology assumption.
It does not exclude the original pair. Existing N13 can check it
within its already assigned original-pair consumer; no extra task
or fact call is created.

## Proposition at its exact physical scope

Let U be the ACTUAL total field of the original inner obstacle in
a strict nested equal-data pair. On the bounded original shell
Omega=D_+ minus closure(D_-), LU=0, U is smooth on the closed
shell and vanishes on BOTH complete walls. Its own exterior G_-
is connected and carries the fixed coefficient-one incident plane,

 U(x)=exp(ik d.x)+O(1/|x|), k>0.

These are inherited ccec61f8b1a236b2 original-field conclusions,
not an additional incident wave or a newly constructed solution.
Let C be ANY connected component of {x in Omega: U(x)!=0}. Put

 alpha=Im(dU/U) on C.

Then there is a closed piecewise smooth curve gamma contained in C
such that

 integral_gamma alpha=2pi m, m a NONZERO integer.          (1)

Thus the actual phase map U/|U| has no continuous real argument on
any such component. This does not say every loop has nonzero winding,
classify any nodal set, locate a rank-two curve, or assert that the
period comes from a small meridian rather than an original shell
handle. General connected-boundary geometry may support these periods.
They are a necessary condition, not a uniqueness contradiction.

## Proof with all zero-set errors controlled

Write S=|U|^2 and J=Im(conjugate(U)grad U), smooth on the complete
closed shell. Direct Helmholtz algebra gives div J=0. On C,

 alpha=J/S, |J|<=|U||grad U|.

Local nonvanishing of U gives a smooth local argument, so alpha is
closed. Suppose all of its closed-curve periods on C vanish.
Fix a point x0 and integrate alpha along piecewise smooth paths
from x0. An open connected subset of Euclidean space is path
connected by such paths. Zero periods make the integral independent
of path. Adjusting its additive constant at x0 yields a smooth
real theta on C such that

 U/|U|=exp(i theta), J=S grad theta.                      (2)

No bound for theta near zeros or walls is assumed.

Choose a smooth scalar cutoff chi:[0,infinity)->[0,1], zero on
[0,1], equal to one on [4,infinity), with bounded derivative.
For epsilon>0 define on the whole original Omega

 phi_epsilon =
   chi(S/epsilon^2) arctan(theta) on C,
   0 on Omega minus C.                                  (3)

This is an admissible real H_0^1(Omega) test. To justify the extension:
every relative boundary point of C inside Omega has U=0. Near such
a point the cutoff is identically zero for fixed epsilon.
U also vanishes continuously on the entire compact original boundary,
so this cutoff vanishes on a full boundary neighborhood.
On the remaining support |U|>=epsilon and
|grad theta|=|J|/S<=|grad U|/epsilon. The bounded arctangent and
cutoff therefore give a finite H1 norm and compact interior support.
Smooth approximation legitimizes the divergence test without any
regularity assertion about boundary(C).

Use div J=0 on the WHOLE shell with(3). It gives

 integral_C chi(S/epsilon^2)
                  S|grad theta|^2/(1+theta^2)
   =-integral_C arctan(theta) J.grad[chi(S/epsilon^2)].   (4)

On the cutoff annulus A_epsilon={epsilon<=|U|<=2epsilon},

 |grad S|<=2|U||grad U|,
 |J.grad[chi(S/epsilon^2)]|
       <=2||chi'|| |U|^2 |grad U|^2/epsilon^2
       <=8||chi'|| |grad U|^2.                          (5)

The derivative is zero elsewhere. Since |arctan theta|<=pi/2,

 |right side of(4)|
       <=4pi||chi'|| integral_(C intersect A_epsilon)|grad U|^2
         ->0.                                          (6)

The final limit is dominated convergence: |grad U|^2 is integrable
on the bounded shell, and the annulus indicators tend pointwise to
zero, INCLUDING at U=0. No measure-zero or finite-capacity property
of the zero set is needed for this step.

The left side of(4) is nonnegative and its cutoff tends to one at
every point of C. Fatou's lemma yields

 integral_C S|grad theta|^2/(1+theta^2)=0.                (7)

The integrand is continuous and nonnegative, with S>0 on C, so
grad theta=0 throughout C. Connectedness makes theta a constant
theta0 there. Thus Im(exp(-i theta0)U)=0 on this nonempty open set.

That real phase projection solves the real Helmholtz equation in the
connected ACTUAL exterior G_-. The accepted outgoing foundation gives
interior analyticity and continuation there. Its vanishing on C
therefore propagates throughout G_-. The original asymptotic along
x=t_j d, with t_j>0 and k t_j-theta0=pi/2 modulo2pi, contradicts this:

 Im(exp(-i theta0)U(t_j d))=1+O(1/t_j), yet it is zero.

The points are in G_- for sufficiently large t_j because the original
inner obstacle is bounded. This contradiction proves some period of
alpha on C is nonzero.

For completeness, every closed-loop period lies in2pi Z: partition
the loop into finitely many segments where a local smooth argument
exists, add its argument increments, and use equality of initial and
final U/|U|. Thus the nonzero period has exactly the form(1).
The proof is complete at the stated necessary-condition scope.

## Relation to the ongoing N calculation

MAIN24 tested a smooth phase potential on the entire shell using
the sharper original-wall current bound. The present argument allows
an unbounded phase on only ONE component of the actual nodal complement.
The |U| cutoff controls both walls AND every intervening zero through
(5)--(6); it does not delete their contribution without an estimate.
Thus every component must itself carry nontrivial phase monodromy.

This is distinct from N12's source-dependent defect D_tau and from
MAIN23's imaginary quotient v_h/U. It concerns the original U only.
It places no new restrictions on h, does not prove M_j perpendicular
to H0, and does not identify H0 with the full L2 phase kernel.
The local primitive divisions of accepted9777 do not force these
global periods to vanish. That remains an explicit topology/source
interface. No scalarization of a general missing character is used.

Native overlap search returned the existing control/lifting/regular-
divisor facts, not a separately accepted period statement. This is
not a claim of literature novelty or a new accepted fact. The argument
uses only the inherited physical PDE and elementary current/path/test
calculus. No external theorem beyond the inherited analytic foundation
is imported. N/X/CB/SC remain OPEN.

Original T0, one project/main/Goal, model settings and hardstop
2026-10-11T14:21:05.888300UTC are unchanged. No new stage, actor,
physical seed or counterpair construction is authorized by this note.
