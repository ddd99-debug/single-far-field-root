# Phase rigidity by an amplitude cutoff

Status: PROVED-IN-DRAFT; not yet submitted or verified. This is a public incremental mathematical draft, not an accepted fact.

## Precise carrying statement

Let Omega be a bounded open subset of R^n, n >= 2. Let k > 0 and let u belong to C^2(Omega) intersect C(cl(Omega)) intersect H^1(Omega;C), satisfy Delta u + k^2 u = 0 in Omega, and vanish at every point of boundary(Omega). No regularity or connectedness of boundary(Omega) is assumed. Let W be a connected component of {x in Omega : u(x) != 0}.

If there exists a continuous real function theta on W with u/|u| = exp(i theta), then theta is constant. Equivalently, u has a constant argument on W. If u is real analytic on a connected Omega, constancy of argument on one such W implies that exp(-i c)u is real on all of Omega, for some real c.

Consequently, for a nonconstant-phase real analytic Dirichlet Helmholtz field on connected Omega, every nonzero component W contains a piecewise C^1 closed curve gamma with

    (1/(2 pi)) integral_gamma Im(du/u) in Z \ {0}.

Here H^1 means square integrability of the function and all its first weak derivatives. Constant-phase on all of Omega means that a single multiplication by exp(-i c) makes the field real; the real field can change sign. A phase lift is stronger: it chooses a continuous real argument on the nonzero component.

## Full cutoff derivation

Write a = |u| on W. Any continuous phase lift theta is C^2: on a sufficiently small ball in W there is a smooth local argument of u, and its difference from theta is a continuous function taking values in 2 pi Z, hence is constant. Thus

    J = Im(conj(u) grad u) = a^2 grad theta,
    div J = Im(conj(u) Delta u) = 0,
    |grad u|^2 = |grad a|^2 + a^2 |grad theta|^2.

In particular E = integral_W a^2 |grad theta|^2 is finite, bounded by integral_Omega |grad u|^2.

Choose a smooth function h on [0,infinity) with 0 <= h <= 1, h(t)=0 for t <= 1, h(t)=1 for t >= 2, and |h'| <= 2. For epsilon > 0 put chi_epsilon = h(a/epsilon) on W. Its support is compact in W. Indeed, every limit point x of {x in W : a(x) >= epsilon} lies in cl(Omega), has |u(x)| >= epsilon by continuity, and therefore lies in Omega because u=0 on its entire boundary. A small ball about x lies in {u != 0}. Since it meets W, it belongs to the same component W. This proves the compact-support claim even for an irregular chamber boundary.

The weighted cutoff cost satisfies

    C_epsilon := integral_W a^2 |grad chi_epsilon|^2
       <= 16 integral_{W intersect {epsilon < a < 2 epsilon}} |grad a|^2
       -> 0 as epsilon -> 0.

The inequality follows from a <= 2 epsilon and |h'| <= 2 on the support of grad chi_epsilon. The limit follows by dominated convergence: a>0 at every point of W, and |grad a| <= |grad u| is square integrable. This is the boundary/nodal-set step that must not be replaced by an unjustified integration over the whole phase domain.

Test div J=0 against the compactly supported real C^1 function chi_epsilon^2 arctan(theta). Integration by parts, entirely inside W, gives

    integral_W chi_epsilon^2 a^2 |grad theta|^2/(1+theta^2)
       = -2 integral_W chi_epsilon arctan(theta) a^2 grad theta . grad chi_epsilon.

By Cauchy-Schwarz and |arctan(theta)| <= pi/2, the absolute value of the right side is at most pi sqrt(E) sqrt(C_epsilon), and tends to zero. Dominated convergence on the left yields

    integral_W a^2 |grad theta|^2/(1+theta^2) = 0.

Every factor except |grad theta|^2 is strictly positive in W. Continuity gives grad theta=0 everywhere in W. Connectedness makes theta constant.

For the real analytic continuation assertion, v=Im(exp(-i c)u) is real analytic and zero on the nonempty open set W. The real analytic identity principle on a connected open set makes v zero on Omega. One direct proof is to take the set of points where all derivatives of v vanish. It is closed by continuity of derivatives and open by convergent Taylor series. It contains W, so it equals Omega.

For the loop assertion, set alpha=Im(du/u). Local smooth arguments show that alpha is locally a gradient. For any piecewise C^1 closed loop, choose consecutive local arguments along the loop. Their endpoint difference is 2 pi times an integer, so the period integral belongs to 2 pi Z. If every closed-loop period vanished, fix a base point, integrate alpha along piecewise C^1 paths, and add an initial argument of u at that base point. Vanishing periods make the result path independent. Local arguments show that it is a smooth phase lift of u. The cutoff proof would then force constant phase on W, and real analytic continuation would force constant phase throughout Omega. This contradiction proves existence of a nonzero period in each W.

## Immediate original-problem connection, still to be closed

Equal far fields are expected to give a common field in the unbounded common exterior. A bounded chamber exposed by the difference of two obstacles should inherit zero values on its whole boundary. Such a chamber need not have a smooth or Lipschitz boundary, which is why the cutoff lemma was formulated without boundary regularity. The coefficient-one plane-wave asymptotics prevent the exterior total field from being constant-phase on any open set. Therefore a genuine comparison chamber must carry nonzero phase periods.

The geometric chamber construction and the precise scattering dependencies are NOT yet verified in this draft. Even if all those implications are proved, this is only a necessary obstruction to nonuniqueness: the first unresolved arrow toward the original full theorem is an exclusion of the required phase periods for actual sound-soft scattering comparison chambers. Radiation by itself has not been shown to give that exclusion.

## Adverse-test obligation

The claim that a simply connected chamber alone gives a phase lift is not part of the theorem: it is the nonzero component W, after removing the zero set, that must admit a lift. Smooth-ball eigenfields with vortex axes will be examined explicitly. A coefficient-one plane wave plus an outgoing point-source field will also test whether radiation alone can forbid circulation.
