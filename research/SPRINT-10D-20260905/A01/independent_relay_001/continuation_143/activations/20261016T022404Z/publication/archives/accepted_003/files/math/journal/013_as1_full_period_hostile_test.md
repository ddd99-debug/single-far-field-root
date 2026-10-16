# Actual AS1 does not select the regular period component

AUTHOR_RESEARCH. This preserves a concrete failed implication, not a
counterexample to T_Q1. Packet003 is in coordinator-owned native review
run20261016T040047Z_4234a75b9021, request SHA256
47a196e18b84e742c618a74c7992b622d95f68f8b08dc5bd12d5965458185f11.
No verdict is inferred and no frozen bytes are changed.

## Tested implication

The proposed shortcut was: the actual sound-soft identity

    S_+ gamma_D = p throughout real D                         (AS1)

forces every full two-kernel period paired with this density to use the
regular radial combination Phi_+-Phi_-, or makes its interior germ eligible
for the outgoing fixed-source far bound. Both conclusions are false.

## Actual-density test, at every fixed positive frequency

Fix ANY task-admissible D and its actual gamma_D. Choose a real closed ball
B contained in D, a target y in B, and the outward oriented C=boundary B.
Every original real source a in Gamma_D lies outside B. On C both physical
kernel roots are strictly positive and both kernel gaps are uniform for all
a in Gamma_D and y in a sufficiently small full neighborhood of its chosen
real position. The bilinear Green convention is

    alpha_y[f] = i_(f grad_v Phi_+(y-v)-Phi_+(y-v) grad_v f) Omega_v,
    (Delta+kappa^2)Phi_+ = -delta.

Green identity on B, removing a small sphere about y, gives the FULL period

    integral_C alpha_y[Phi_+(v-a)] = -Phi_+(y-a).              (AS2)

Its local radial coefficients are A=-1, B=0, so their singular coefficient
A+B does not vanish. These are the same physical kernels and actual
original source wall, not freely chosen density data. Pairing with gamma_D
is justified by the uniform gaps and gives

    integral_C alpha_y[S_+ gamma_D] = -S_+gamma_D(y)=-p(y).    (AS3)

The same result follows by inserting AS1 and both of its source traces
directly on C. The double layer must be retained. This works at interior
resonances as well: gamma_D is the actual trace, not an arbitrary solution
of only the first boundary row.

## Where the apparent continuation fails

The period is holomorphic on its present full parameter neighborhood.
It is not holomorphic through q_y(a)=0 on a common fixed-cycle domain with
both gaps. Formula (AS2) itself diagnoses that failure: a continuation to
such a neighborhood would contradict its nonzero square-root singularity.
At least one cycle incidence, lift, or common domain must change first.
Local coefficient constancy does not bridge that change.

AS1 identifies the REAL INTERIOR evaluation with an entire plane. Its
analytic germ continues as p, whereas the physical EXTERIOR evaluation
has S_+gamma_D=p-u_D. Those are different germs, despite the same written
single-layer symbol. The normal jump records the difference. Consequently
the exterior O(1/z) source formula cannot be assigned to the interior
continuation simply by continuing the symbol S_+gamma_D.

The plane test is even more direct: for a real sphere enclosing y,
integral alpha_y[p]=-p(y). Moving such a sphere along a real ray preserves
this formula, and |p|=1 there. A fixed compact-cycle tail bound cannot be
made uniform for that moving cycle by discarding its plane trace. This is
a representation obstruction, not a physical singularity or nonuniqueness.

## Impact on the current route

AS1 alone does not supply a regular-period condition. The promising regular
condition requires an ACTUAL target-original-source incidence q_y(a0)=0
and full joint holomorphy there for the same cycle and both kernel lifts.
That premise fails in (AS2); it must be paid separately. Journal014 supplies
a direct proof under an explicit physical source domain, then tests its
consequence for the original two zero-wall germs.

First open arrow remains the actual zero wall/AS1 information -> controlled
source transport through a required incidence. No automatic additional
necessary condition on every equal-data pair has been established here.
