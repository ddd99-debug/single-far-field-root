# R005 B M003: finite chart reconstruction of the actual joint small-value interface

Status: AUTHOR_RESEARCH. This reconstructs a sufficient interface and its constants; it is not a new estimate for the actual source distribution and does not close C.

## Statement and hypotheses

Use the same actual normalized component S, log R, disk cover, angular probability measure mu, and integer N of the read R002/R003 construction. Suppose the actual finite arrivals are corner-only. Let

`Phi(b,c)=|H(b,conj(c))|+|H#(b,conj(c))|+|K(b,conj(c))|`.

Here K is the fixed signed source primitive from R004; its additive constant is not altered. Then there are finite constants C>0 and s0, depending on the fixed original source and its actual primitive normalization, such that for s>=s0,

`mu{|N|>s} <= mu{Phi<C/s}`.                                      (1)

Both events are events in the SAME actual arrival space. In particular, the sufficient estimate `mu{Phi<epsilon}=o(epsilon)` would contradict the strictly positive harmonic defect. No area measure or product of marginal measures appears in (1).

## Dependencies

The complete bodies read are R004 `LOCAL_SOURCE_CHART_003.md`; R003 `M_ACTION_DECK_COCYCLE_002.md`, `SOURCE_ACTION_002.md`, `M_ANGULAR_ARRIVALS_001.md`, and the exact frozen `M_HARMONIC_DEFECT_006.md`. These pay the local one-sided source regularity, primitive traces with fixed constants, deck signs, actual finite arrivals and the critical-tail lower bound. Their historical review statuses are not extended to this author statement.

## Proof with a finite cover and the original constants

For each point of the compact source torus `Gamma x Gamma*`, choose nested product tubular charts `Q'_alpha` compactly contained in `Q_alpha`. On `Q_alpha` choose a holomorphic logarithm `L_alpha` of `(z-a0)(w-conj(a0))`, possible because both factors stay nonzero. The local product fluid domain is a product of smooth half-rectangles after flattening. Any two points in the smaller fluid chart can be joined in the larger one by a path of length bounded by a chart constant times their Euclidean distance.

On the reference lift with log `L_alpha`, set

`u_alpha=V-H L_alpha/(4pi)`, `v_alpha=V#-H# L_alpha/(4pi)`.

The full source formulas give continuous bounded first derivative traces on this one-sided product closure. The actual primitives restrict to `psi_alpha` and `j_alpha` on this reference lift. Their differentials have bounded coefficients there. Integrating along the stated product paths bounds the primitive differences. One fixed interior reference value fixes their absolute constants. This uses the actual global primitives, rather than choosing a new constant on each sheet. Hence there are finite bounds on the smaller closures for `|u_alpha|+|v_alpha|`, `|psi_alpha|`, and `|j_alpha|`.

Choose finitely many of the smaller charts to cover the source torus. Let their maxima be B1,B2,B3, respectively; let `M=max_alpha (sup |Im L_alpha|+pi)/(2pi)`. All these constants are finite. There is no demand that they be uniform over different legal obstacles.

An actual angular arrival belongs to at least one smaller chart. Its radial tail eventually lies in the corresponding larger chart. On a sufficiently late connected tail the integer

`n_alpha=(R-L_alpha)/(2pi i)`

is constant. The defining principal-log convention of N gives `|n_alpha-N|<=M` after passage to the finite boundary value. The exact original source and action equations on that tail, and hence at the endpoint, are

`u_alpha-i n_alpha H/2=0`, `v_alpha-i n_alpha H#/2=0`,

`psi_alpha-i n_alpha j_alpha/2-n_alpha^2 K/4=0`.

If `|N|>s>=2M+2`, then `|n_alpha|>s/2`, so

`|H|+|H#| <=4B1/s`,

`|K| <=16B2/s^2+4B3/s`.

Taking `s0=max(1,2M+2)` and any `C>4B1+16B2+4B3` proves the pointwise event inclusion underlying (1). A deterministic first-chart choice on the finite cover, if desired, is Borel and changes neither estimate nor the actual measure. The arriving integer has not been optimized or reselected.

## Exact consequence of the forced critical tail

The paid defect identity gives

`D=2g_G(z0)>0`, `limsup_{s->infinity} s mu{|N|>s}>=D/pi^2`.

Consequently the preceding fixed C also gives the necessary condition

`limsup_{epsilon->0} mu{Phi<epsilon}/epsilon >= D/(pi^2 C)>0`.     (2)

This is only a reformulation of the unresolved actual-source concentration. It is compatible with curved common zero components, with K vanishing on such a component, and with infinite first sheet moment. Marginal harmonic-measure domination cannot replace the joint probability on either side of (1).

## First unpaid line and reproduction

The first unpaid line is `mu{Phi<epsilon}=o(epsilon)` or another actual-source bound incompatible with (2). Neither nullity of `{Phi=0}`, analyticity of H,H#, nor finite chart coverage proves this rate. Reproduce the local bounded primitives with the original constants, take the finite maxima, compare the two actual integers, and substitute into the exact quadratic deck equation. There are no computational claims or external theorem imports.
