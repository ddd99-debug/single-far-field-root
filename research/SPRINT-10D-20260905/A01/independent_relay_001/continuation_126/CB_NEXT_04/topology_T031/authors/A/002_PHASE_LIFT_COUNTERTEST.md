# A002 — exact phase-lift countertest of the common-field construction

Status: author derivation, no independent review or service acceptance. The result is a diagnostic of the A001 mechanism, not a solution of J031. All phase/current formulas are classical; targeted prior novelty is unassessed.

## Statement and hypotheses

Let Omega be a bounded connected C-infinity Euclidean domain. Let u be a nonzero complex C-infinity function on its closure satisfying (Delta+k^2)u=0 and u=0 on the entire boundary. Suppose u has no zero in Omega and u/|u| admits a single-valued smooth real phase theta: u=|u| exp(i theta). No bound on theta at the boundary and no pointwise nonzero normal derivative are assumed. Then theta is constant and u is a constant complex multiple of a real solution.

In the A001 strictly nested physical setting, such a chamber field is impossible. Consequently a successful common-field construction cannot have a globally lifted nonvanishing phase in the chamber. In particular, if that chamber is simply connected, it must have an interior zero of the complex field. This is a field-dependent necessary condition, not exclusion of all strictly nested SC or CB geometries.

## Complete calculation

Put a=|u|>0 in Omega, rho=a^2, and j=Im(conjugate(u) grad u)=rho grad theta. Direct differentiation of the Euclidean equation gives div(j)=0. Moreover

    rho |grad theta|^2 <= |grad u|^2,
    |j| <= |u| |grad u|.

Since u is smooth up to its zero Dirichlet boundary, |u(x)| <= C dist(x,boundary Omega), while |grad u| is bounded. Choose a smooth boundary cutoff eta_epsilon, zero when the distance is at most epsilon and one when it is at least 2 epsilon, with |grad eta_epsilon| <= C/epsilon. Its transition layer has volume at most C epsilon. Integrate div(j)=0 against eta_epsilon tanh(theta), whose support is compactly contained in Omega:

    integral eta_epsilon sech(theta)^2 rho |grad theta|^2
      = - integral tanh(theta) j.grad eta_epsilon.             (2.1)

The right side has absolute value at most

    (C/epsilon) integral_{epsilon<dist<2epsilon} dist
      <= C epsilon -> 0.                                     (2.2)

The integrand on the left is dominated by |grad u|^2. Dominated convergence therefore gives

    integral_Omega sech(theta)^2 rho |grad theta|^2 = 0.         (2.3)

At each interior point theta is finite and rho>0, so grad theta=0. Connectedness gives one constant phase. This argument does not assume theta bounded near a boundary zero, a simple eigenvalue, an analytic wall, noncritical normals, or absence of resonances.

## Fixed original plane-wave consequence

In A001, Omega is an open subset of the true connected exterior G1, U is smooth up to both walls from within Omega, and its phase could not be constant on any nonempty open subset of G1. Indeed if Im(exp(-i alpha)U)=0 there, that real Helmholtz solution vanishes throughout G1 by interior analytic continuation. But on the sequence x_n=((alpha+pi/2+2 pi n)/k)d, outside a large ball,

    Im(exp(-i alpha)U(x_n)) = 1+O(1/|x_n|),

because the coefficient-one p is fixed and s is outgoing with its full O(1/r) tail. Contradiction. No mode truncation is used.

If Omega is simply connected and U has no zero there, a global smooth phase lift exists: the locally defined differential Im(dU/U) is closed; its integral along closed curves is zero by null homotopy, so integration from one basepoint gives theta. This proves the advertised necessary interior-zero condition under the stated simple-connectivity hypothesis. Simple connectivity is imposed only on this tested subclass, not silently derived from CB.

## What this does and does not close

It completely rejects the vortex-free, globally lifted phase realization mechanism in a bounded two-wall chamber. It supplies no actual matched geometry, no controlled near-root, and no all-CB exclusion. An interior common zero may support nonzero winding; a multiply connected chamber may support periods even without a zero. Those possibilities remain and are the next countertest, not errors to discard.

The first unpaid arrow for the circulation route is now explicit: realize nontrivial phase periods in the chamber together with the two full nodal walls and the exact original-p exterior Cauchy data. The source identity qj=partial_nu_j U is not replaced by a selected density. M001's real normal/source transport law constrains any proposed deformation repair.

## Dependencies and reproduction

Uses the task's Helmholtz model, elementary differentiation/integration with the fully estimated boundary cutoff, elementary phase lifting on a simply connected domain, and interior analytic continuation plus the stated outgoing asymptotic. No C033/C084/C088/C097 result or verdict is a premise. Reproduce equations (2.1)-(2.3) and the displayed ray sequence; no computation or external software is needed. The entire J031 target remains unproved.
