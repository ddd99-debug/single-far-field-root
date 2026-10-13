# R2: tubular jet and physical-region interface

Status: independent helper calculation, not a native accepted fact. First formula saved 2026-10-13T03:13Z. No sibling author draft has yet been read.

Let a smooth curve gamma(s) be parametrized by arclength. Choose an oriented normal frame with
`t'=kappa_1 n_1+kappa_2 n_2`, `n_1'=-kappa_1 t+omega n_2`, `n_2'=-kappa_2 t-omega n_1`.
For `X(s,y)=gamma(s)+y_1 n_1(s)+y_2 n_2(s)`, set

\[
h=1-\kappa\cdot y,\qquad L=y_1\partial_{y_2}-y_2\partial_{y_1},\qquad D=\partial_s-\omega L.
\]

The exact Euclidean Laplacian on a sufficiently small tube is

\[
\boxed{\Delta_X=\Delta_y-\frac{\kappa\cdot\nabla_y}{h}
       +\frac1hD\left(\frac1hD\right).}\tag{R2.1}
\]

Indeed the coordinate metric is `h^2 ds^2+|dy+omega Jy ds|^2`, its volume element is `h ds dy`, and the divergence of `D` with respect to `ds dy` is zero. This gives (R2.1) directly from the divergence formula. This formula requires a smooth curve and frame, not analytic walls or nonzero curvature.

Suppose a single smooth Helmholtz solution actually exists on the whole tube, vanishes to transverse order at least m along an open curve interval, and has homogeneous transverse Taylor terms `u_j(s,y)` with `u_j=0` for `j<m`. Then

\[
\Delta_yu_m=0,\qquad
\Delta_yu_{m+1}=\kappa\cdot\nabla_yu_m,\tag{R2.2}
\]
\[
\Delta_yu_{m+2}=\kappa\cdot\nabla_yu_{m+1}
 +(\kappa\cdot y)\kappa\cdot\nabla_yu_m
 -(D^2+k^2)u_m.\tag{R2.3}
\]

The longitudinal/normal-connection term in (R2.3) is retained. In particular, it cannot be replaced by a scalar curvature condition before the wall Taylor coefficients and both real phases are included.

## Original-physical jet entrance: full-tube solvability is unnecessary for finite jets

The whole-tube hypothesis in the first calculation can be weakened for (R2.2)--(R2.3). At an exposed transverse point of an actual same-far-field pair, use local exterior defining functions `a,b` and an intersection parameter `s`. The common-fluid quadrant `a>0,b>0` is connected and meets the unbounded common exterior E; after shrinking the chart it is contained in E. Consequently `U_1=U_2` there. Each physical solution is smooth up to its own smooth wall. For every multi-index beta, approaching the edge inside the common quadrant gives

\[
\partial^\beta U_1|_\gamma=\partial^\beta U_2|_\gamma.\tag{R2.4}
\]

Choose separate smooth extensions of each field through its own wall solely to represent these common boundary jets. The extensions need not satisfy Helmholtz in material. Differentiating the original PDE on its true side and taking boundary limits proves the complete PDE jet identities for the shared jet. Substitution into each original full zero trace proves both wall-composition identities. Thus (R2.2)--(R2.3) hold for the actual physical common jet on an interval where all lower transverse coefficient functions vanish, WITHOUT a full-tube physical or analytic extension.

This reasoning is independently consistent with the actual finite-jet entrance in C044's embedded exposed-contact proof (Lemma E). In particular, absence of analytic wall regularity is not by itself a gap in a finite-jet calculation.

The unpaid interface begins only if one upgrades these finite smooth jets to a convergent whole-tube germ, or uses a relation involving points outside the actual field domain. Smooth extensions cannot authorize either upgrade.
