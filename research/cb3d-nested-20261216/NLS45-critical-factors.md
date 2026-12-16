# NLS45-06. Clearing the critical factors of an arbitrary selected pair

Use the genuine no-low-tie finite alternative NNT42 over a nondegenerate full continuum, now of any fixed degree $d\ge2$. The active curve is reduced, so its $d$ opposite coordinates are generically distinct. N301's first paragraph placing the continuum in the material does not use $d=2$. Keep $a$, $b=-\log\operatorname{dist}(a,L_{\rm miss})$, $\eta$, $S$, the norm $\mathcal N_\eta$ of N313 and the physical arguments $q_i$. Take any two distinct active labels $1,2$ on their ordered normalization. N313, the impossibility in N315 (1), and the universal coefficient conclusion N321 (2) hold with those labels, without bounds on the remaining initial labels. Symmetry in a selected pair alone does not remove ramification with a third label. We give the change.

## 1. A bounded holomorphic factor

Write $Y_\ell=\phi(q_\ell)$ for the disk outputs. The monic polynomial
\[
             P(a,w)=\prod_{\ell=1}^d(w-Y_\ell(a))
\]
has single-valued bounded holomorphic coefficients in the input collar, including the critical values, by finite properness. On the ordered pair put
\[
               \delta_i=P_w(a,Y_i),\qquad
               E=\frac{\delta_1\delta_2}{2^{2(d-1)}} .
\]
Then $|E|\le1$ and this function is holomorphic, not identically zero. On the bands $l S\le |q_i|\le L S$ for $i=1,2$ and fixed $0<l<L$, we have
\[
 |\delta_i\,dq_i/da|\le C e^b S^2,\qquad
 |\delta_i^3\,d^2 q_i/da^2|\le C e^{2b} S^3.                         \tag{1}
\]
The products extend holomorphically through every interior critical point on the bands. On a half-distance physical disk the polynomial coefficients have first and second derivatives bounded by $C e^b,C e^{2b}$ by Cauchy. A large root forces $a$ into a shrinking collar and the full disk is inside a fixed larger collar. Implicit differentiation gives $\delta_i Y_i'=-P_a$ and
\[
        \delta_i^3 Y_i''=-\delta_i^2 P_{aa}
                       +2\delta_i P_{aw}P_a-P_{ww}P_a^2 .
\]
Use the simple pole of $\psi=\phi^{-1}$ at zero and $|Y_i|\asymp1/S$. These formulas give analytic expressions in $a,Y_i$ independent of how the other labels move.

When each selected root is separated from every other label by a fixed positive physical distance, then
\[
                         |E|\ge c S^{-4(d-1)} .                     \tag{2}
\]
Indeed disk distance $<c_0 S^{-2}$ from any other output places it at physical distance $<C c_0$ by the inverse derivative estimate at $Y_i$. The same lower bound holds at the good signed contacts of N313 (5). The scalar uniqueness argument there on a fixed small physical disk excludes any additional true root there. The growing plane dominates the sine correction and the cosine is essentially constant in the disk relative to this plane. The actual scalar determination has exactly one simple root by comparison on its circle with $1-\exp(\sigma h(t-q_i))$, and the other determination has none. Reduction excludes duplicate labels of that simple graph.

## 2. The large physical depth test

N311 already applies to a selected pair. N313 uses continuation of that pair until the high bands, with no two simultaneous ordinary limits by N311 §1, the mixed estimates of the genuine exterior derivatives in both signs and two scalar exponential comparisons. Its high clock and low clock estimates, both signed budgets, and the holomorphic functions for the two-sign test on the actual ordered normalization use only the two chosen zeros and their determinations. They do not require a quadratic polynomial for the two positions. Thus N313, including the exclusion of initial $b$ a positive fraction of $S$, holds unchanged.

In N315 (2) take
\[
                \widehat T_\sigma=E T_\sigma,\qquad
                \widehat u_\sigma=\log^+|\widehat T_\sigma|.
\]
The first estimate of (1) gives holomorphy and the upper bound $b+C_d\log S$ on each fixed band. At a good signed contact the unmodified individual derivatives are $\le e^b S^{C_d}$ by (1),(2). Thus the segment calculation $D_t=V-LD$ of N315 §1 still gives $\widehat u_\sigma\le .40 b_0$ under its stated conditions: the unmodified bound there tolerates any fixed power loss since $b_0/\log S\to\infty$, and $|E|\le1$.

At the interior probe of N315 §2 include the extra test $|E|\ge e^{-.002 b_1}$. At the preceding signed contact (2) gives $-\log |E|\le C_d\log S$, so the probability of hitting this smaller cutoff before the end of the probe motion is at most $C_d\log S/(.002 b_1)$ by nonnegative superharmonic sampling of $-\log|E|$. This tends to zero. This is in addition to $|\Delta|\ge e^{-.002 b_1}$ and $|q_1'|\ge S e^{.98 b_0}$ there. Since $b_0\ge .99 b_1-o(1)$, the lower bound
\[
       \max_\sigma |\widehat T_\sigma|
                    \ge c |E|\,|\Delta|^2 |q_1'-1|/S^2
\]
still gives the required $.96 b_0$ in log. No separation of unselected labels from one another is used.

The estimates in N315 §3 now have the same numerical constants. The upper bound $1.30 b_0+O_d(\log S)$ on the stopped interval, the winning upper bound $.40 b_0$ and the initial lower bound $.96 b_0$ give $.42\cdot .40+.58\cdot 1.30=.922<.96$. Thus the same positive-probability depth advance, with factor at least $1.23$ versus scale factor $1.10$, and the iteration in §4 hold. A new ordinary choice may be made at each stage. All interior critical and collision values are polar. This proves the N315 exclusion.

Finally the auxiliary motion in N321 §1 uses just N313, the two projected planar annulus and strip bounds, and the small gap obtained from their terminal real-part comparison. The same enlarged scale $R=(1+1/h)j S\log S$ on a supposed sequence violating every uniform coefficient bound gives the N315 exclusion at $3R$. The area norm and exponent restrictions are unchanged. Thus the single physical-depth coefficient $K$ in N321 (2) exists for selected pairs in any degree.

The cubic expression in N319 is not being declared holomorphic unmodified on the selected pair. Its clearing and the separate issue of a whole physical disk around a randomized gate are addressed next.