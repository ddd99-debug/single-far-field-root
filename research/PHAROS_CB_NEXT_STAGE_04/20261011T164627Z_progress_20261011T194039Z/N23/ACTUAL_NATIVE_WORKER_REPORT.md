# max round23 — whole-shell positive-part source audit

Recorded 2026-10-11 19:34:44 UTC; execution_backend: PHAROS.
Same original project, main/thread/Goal and human-authorized stage04.
This is the natural completion of the assigned bounded proof probe.

## Frozen body and actual evidence

The complete author derivation is
[FULL_POSITIVE_PART_SOURCE.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T164627Z/results/max/round23/FULL_POSITIVE_PART_SOURCE.md),
724 lines / 32,575 bytes, SHA256
f6de4a28320c79191f74a4230d66576a223023d56e1d0991fcc8dd835876ff8a.

It is preserved in full as global-memory **b4b6744fec797c79**.
[Native write response](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T164627Z/results/max/round23/WHOLE_FINDING_NATIVE_RESPONSE.json)
and [exact proof-string readback](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T164627Z/results/max/round23/GLOBAL_MEMORY_READBACK_BINDING.json)
record actual storage. The finding status is **unverified**, with no fact_id.
This is not a native verifier verdict or an independent proof review.

The [source/reading ledger](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T164627Z/results/max/round23/SOURCE_READING_LEDGER.md)
and [author audit](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T164627Z/results/max/round23/AUTHOR_AUDIT_AND_SCOPE.md)
record sources, exact reading limits, signs and failed estimates.
No remote publication is claimed; Git/publication remains outside this worker task.

## Answer to the assignment

**Outcome (b): complete as an UNVERIFIED author derivation.**
The proposed distribution is valid in the derivation, including both
physical walls and degenerate levels. No original-source cancellation
or incompatible physical sign was proved.

For the SAME original q,r, put f=Re(L_-/p)-1, b=Im(L_-/p),
E={f>0}, T=f_+ extended by zero. The complete positive measure is

    mu = |grad f| H^2 on {f=0, grad f!=0} inside Omega
       + (-Re(q/p))_+ dS on Gamma_-
       + ( Re(r/p))_+ dS on Gamma_+.

It has no mass on critical interior or wall-critical parts of f=0.
One-sided convex regularization proves this without a regular-level or
finite-perimeter assumption. In particular the boundary masses arise
from the limiting positive volume measures; neither wall is discarded.

The full identities are

    Delta T = 2k 1_E Db + mu,
    (Delta+k^2)(pT)=p[mu+2k 1_E Db+2ik DT].

The compact current also has an exact identity

    div[1_E(grad f-2k b d)] = mu-2k b D1_E.

Here b D1_E is retained as a distribution with its full actual-q test
kernel. No unjustified assertion erases its degenerate-level part.

## What the characteristic and source calculations resolve

With eta=xi-kd, the complete source transform factors as

    (k^2-|xi|^2) That(eta).

Its vanishing on |xi|=k is therefore the same distributional identity,
with the full actual drift still present. All complex Fourier weights
retain the conjugate-q term; Im is not incorrectly pulled through
the Fourier exponential.

The entire source remainder is explicit. For real w,

    K_(E,w)(y)=integral_E w(x)p(x)^-1
                   [D_x Phi_k(x-y)-ik Phi_k(x-y)]dx,
    integral w dmu = integral T Delta w
                    -2k Im integral_Gamma- q K_(E,w).

The actual E depends on q; no auxiliary probe is substituted for that
physical density. The derivative-kernel singularities are integrable
in three volume dimensions even at the inner wall. The full absolute
bound is Q1(k ell_0^2+ell_0), with Q1=integral|q| and ell_0 the actual
maximum shell-to-inner-wall distance.

The first remaining scalar mass load is Im integral q K_(E,1).
A directly consumable weighted version is

    integral_E [Db(z)/(4pi|x-z|)]dz
      = -[T(x)+integral dmu(z)/(4pi|x-z|)]/(2k).

It is strictly negative wherever T(x)>0. No independent nonnegative
physical lower bound for this SAME actual-q quantity was obtained.

## Direct estimates and their exact failures

The positive Dirichlet Laplace inverse was used to eliminate the
actual b. With A=-Delta_D and B=-D A^-1 D, one gets

    b=2k A^-1 Df,    Af=4k^2 Bf,
    mu(total)=4k^2 <Bf,1_E>,
    ||grad T||^2=4k^2 <Bf,T>.

B is a positive self-adjoint contraction, but both displayed right
sides are mixed pairings. Its full spectral sum, original-q kernels,
and quantitative bounds are in Section 5. Every shell mode remains;
no Helmholtz resonance is inverted away. The local dipole kernel has
positive transverse and negative axial cross pairings. Mathematical
test bumps in the existing shell refute automatic operator sign
transfer only; they do not satisfy or replace the physical q equations.
That limited check is finding **1c51d33f544c6b6e**, also unverified.

The complete outgoing insertion gives

    integral_E Db
      = Im integral q K_E^C
        + k/(16pi^2) Re integral_S2 Q(theta) A_E(-theta),

where Q=-F_far is the ORIGINAL full far-source column and
A_E(theta)=-ik(1+d.theta) integral_E exp[-ik(theta+d).x].
This mathematical probe has a zero at -d and nonzero full radiation.
The cosine pairing and cross-radiation pairing remain; neither is the
nonnegative radiation norm. The two actual wall fluxes equal the same
outgoing norm and cancel with the shell orientation.

Spatial positivity does not supply the hypotheses or source
realization of accepted conditional-positive fact4438cebb4584682f.
In particular pT cannot be a nonzero homogeneous shell eigenfield:
its real envelope would force Delta T=0, and the zero wall trace would
give T=0. The original-q load prevents the direct substitution.
Accepted fact2abf707933a28273 still prevents importing strict
coercivity while preserving the prescribed plane.

These linked failures are recorded as **d96e5ad74eeca57e**.
No inference that all physical source methods fail is made.

## Reading, scope, and correctness limits

The complete current TASK, fixed PROBLEM, current GUIDANCE, own N17
chain/screen and both N21/N22 natural reports were read. The relevant
accepted source proof and native fact statements were checked; exact
limits are in the ledger. The old N17 T-weighted energy identity and
C006/C081 period mechanism are credited, not presented as new signs.

A targeted native theorem search led to Caffarelli–Patrizi–Quitalo,
arXiv1505.05433v3, Lemma 8.5. Its surrounding definitions and complete
proof were read from the exact downloaded PDF. Its finite-perimeter
hypothesis was not silently imported. The new measure proof is
self-contained and uses no external positive-part theorem as a
black-box dependency. The paper is an applicability check.

All results in this round remain UNVERIFIED. No fact_submit was
allocated or called, and no verifier turn is held or pending.
No physical counterpair, new obstacle/mode/donor/root, free physical
density, added measurement, equal-data path, helper, mathematical
computation, protected directory change, Git action, external message,
model/account/Goal/project change or automatic next round occurred.

The full smooth shell is used throughout. No rough component extension
is asserted, no clipped cap replaces a component, and the U-nodal
regular set R may be empty.

## Route assessment and recommendation

Route worth continuing: **uncertain** for a further original-source
inequality; **no** for repeating the automatic positivity,
nonradiation, or positive-inverse sign transfer just screened.

The next useful step must supply independent physical control of the
same q-dependent weighted load above, or choose a distinct original-pair
constraint. Merely knowing mu(total)=0 would still need an argument
to eliminate the signed volume load. Main can assess the complete
body for a later authorized whole review; no review is requested or
started automatically by this return.

General **N, X, CB and SC remain OPEN**. The task's outcome (b), not
a uniqueness theorem, is delivered. Current TASK was reread unchanged.
Original reserve20:47:15.982444UTC and absolute stop20:50:15.982444UTC
remain binding. This report returns control at the natural boundary;
no additional round or stage is started.

