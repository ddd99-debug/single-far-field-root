# B004 — a universal first-order transport cannot supply new wall physics

AUTHOR_RESEARCH route test, not a CB uniqueness theorem. Extra route hypothesis: one fixed first-order operator A=V(x).grad+b(x), with V real smooth and b complex smooth, must map EVERY local solution of L=Delta+k^2 to a solution, and must annihilate the original p=exp(ik d.x). This universality is not inferred from J031. It tests an automatic transport repair of A001's common field.

## Exact classification

On a connected open subset of R3, the only such operators are

    A=(a+Omega x).grad-i k(a.d),

where a is a constant real vector, Omega is a constant real skew matrix, and Omega d=0. They generate translations and rotations about the incident direction, with the required incident phase compensation.

## Direct proof

The commutator is

    [L,A]u=2 partial_i V_j partial_ij u
             +(Delta V+2 grad b).grad u+(Delta b)u.

At a point, local analytic Helmholtz solutions have arbitrary value, arbitrary first derivatives, and arbitrary traceless part of their symmetric Hessian; the trace is -k^2 times the value. This jet statement follows directly by solving the analytic Cauchy problem on a plane, or by the polynomial recursion in the normal variable with arbitrary analytic value and normal data. Therefore the universal property gives

    sym grad V=sigma I,
    Delta V+2 grad b=0,
    Delta b-2 k^2 sigma=0,
    sigma=(div V)/3.

Diverging the first equation yields Delta V=-grad sigma. Taking divergence again gives 3 Delta sigma=-Delta sigma, hence Delta sigma=0. The second equation gives b=sigma/2+c, c constant, so Delta b=0. Since k>0 the third equation forces sigma=0. Thus sym grad V=0 and b=c. Differentiating the Killing equation and permuting its three indices yields every second derivative of V zero. Hence V=a+Omega x with Omega skew. Finally Ap=0 gives i k V.d+c=0 everywhere, so Omega d=0 and c=-i k a.d.

No named external symmetry theorem is imported. All coefficient equations and their solution are displayed.

## Connection to complete actual sources

For ANY complete actual U=p+s, K=AU is outgoing because Ap=0; constant translations and angular rotations preserve the complete Sommerfeld expansion. On an entire zero wall, grad U=q nu, so K=(V.nu)q. This is exactly M001's real-normal trace with h=V.nu. Its finite transformation is the actual Euclidean motion of the WHOLE material and field, with phase chosen to retain coefficient-one p. It preserves every wall, source, tail, zero and phase period.

A common invertible Euclidean motion cannot change D1=D2 into D1!=D2 or create a new nodal-wall component. Thus this automatic universal transport is not a realization of A001 from a one-wall object. It only transports an already attained configuration.

## First unsupported extension and limits

The step from "one operator works for this actual U" to "it works for all Helmholtz solutions" is NOT valid. Solution-dependent V,b satisfy only the single complete equation [L,A]U=0 together with every real-wall/source condition; the displayed coefficientwise conclusion no longer follows. For example a smooth real V=eta*(grad Re U cross grad Im U) annihilates this particular U wherever defined, although it need not be Killing. It vanishes on its smooth zero walls and supplies no nontrivial wall displacement. This diagnostic preserves the actual local field and shows why the universality hypothesis cannot be silently removed.

This is a scoped classification of one proposed automatic mechanism, not an impossibility result for nonlocal, nonlinear, solution-dependent or higher-order constructions. It does not close J031 or yield a new state or geometric range. Entire boundary connectedness is not used by this classification.

Reproduce by expanding the commutator, matching local solution jets, then evaluating AU on the complete zero wall. Independent review and fresh service: not performed.
