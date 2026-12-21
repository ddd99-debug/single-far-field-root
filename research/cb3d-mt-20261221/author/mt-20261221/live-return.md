# Joint physical interpolation of whole mirror circles and real jets

## 1. The two sharp summability conditions

Fix the physical model $b$, $D$, the finite initial observation prefix and any fixed supplementary finite orders in the chosen version of the sharp real return. A **list** here consists of distinct real numbers $0<s_i\le s_*$ and positive integer multiplicities $m_i$, finite or countable. We can prescribe
$$
    \partial_t^j \partial_x\Re U(0,s_i,\theta)=0
           \quad (0\le j<m_i,\ \text{all }\theta),               \tag{LV1}
$$
with the same phase one, on every circle of the list simultaneously. These are actual traces in the unbounded common fluid. The new statement concerns real observation circles outside the seam, in addition to the all-order real seam jet itself. Put
$$
       \mathscr S=\sum_i m_i s_i^2,\qquad
       I_\infty=\sum_{j\ge1}
                \frac{1}{j(\inf_{l\ge 2^j} B_l)^2}.               \tag{LV2}
$$
For a nonmatching example with the all-order real seam jet and $C_l^{\rm av}=O(B_l)$ the two sums must be finite. Conversely these two finite sums suffice, with $C_l^{\rm circ}=o(B_l)$ and the other properties of the real construction. We use the convention that $s_*$ is chosen sufficiently small **before** specifying the list, and that the physical aperture in this class contains the entire indicated interval with a margin. For each finite upper bound on $\mathscr S$ there is **one common smoothly precompact family** for all the lists obeying this bound and all the allowed budgets, with legal limits and a strictly positive far-field gap. No separation condition is imposed on the $s_i$, or on the two endpoints in an observation pair. The minimax order $\sqrt{I_N}$ in the budget assertion also holds in this version for each prescribed list, with constants independent of the list under the same upper bound.

Necessity of the second summability condition is (TC11) with the running costs: their monotonicity allows taking the tail infimum. Necessity of the first follows from the physical mirror derivative and the one-variable critical sector estimate below. Indeed, if the sum diverges, at every fixed angle there is a non-Blaschke list with multiplicities or there is interior accumulation. Both give the zero mirror derivative on an exposed patch. The true mirror argument then gives equality in all directions. It is enough that the actual circles at all sufficiently small positive distances be in the indicated aperture.

## 2. What is changed in the real physical solve

Choose $s_*$ within the positive diagonal of the inner observation tube, with all fixed margins small compared to the chosen source radius $r$. Hold that radius fixed. In the dual correction at **every** angular number use all finite linear combinations of the old odd jets, the fixed finite even block, and
$$
              \partial_t^j\partial_x|_{x=0,t=s_i}
                        \quad(0\le j<m_i).
$$
They are additional odd point tests. The enlarged odd estimate proved for the moving poles below incurs at most a fixed constant for bounded $\mathscr S$ and keeps the exponential decay in the angular number. All even low-jet arguments are unchanged, with the same finite enlargement as used in (PC11). In particular the argument with $B_-$ for (RG7) uses the sum of the responses at a point and its mirror and cancels every additional odd pole. In (RG8) replace the input functional by the indicated combination evaluated on $B$ at its own locations. Green's identity is still taken on $d=R$ enclosing all these locations. Hence (EB5) holds at once on this enlarged space with a common constant. The angular solutions are conjugate-paired as before. Division by $\sqrt\rho$ does not change the zero conditions, by the ordinary triangular product rule at each ring.

In the resulting return, the contribution $B+\mathcal P X$ obeys (LV1) in conjugated units for every $\theta$: all its Fourier coefficients satisfy these equations and differentiating is valid locally by the kernel bounds. Any real analytic even comparison and any added free even function $J$ also satisfy (LV1). The conditions therefore hold on the actual field since at these positions the physical fluid contains the positive diagonal, the local identity for $B$ holds and the graph is the returned root. This uses equations solved in the **entire exterior**, with the same outer radiation coupling as before. No extra amplitude is inserted on a ring. These tests stand in addition to the complex finite prefix enforced by the separate finite controls.

The compactness argument with **varying lists** deserves attention. As in §6 of the budget chapter, use the common ambient source space and (EB5) to take a closure in the local response operator norms. Each limit still has the baseline moment equations, including the fixed finite even tests and all odd jets at zero, by the same fixed-test weak convergence proof. It need not retain any particular nonconstant list. Neither the Fredholm proof nor the finite-dimensional completion at that limit uses extra list equations. All controls and open margins persist on an operator neighborhood, hence on finitely many such neighborhoods covering the closure. For a specified list choose its actual response inside the neighborhood and solve the full regular problem with **that** response. This enforces its exact additional equations and does not pass a moving individual observation through an unjustified limit. For any one fixed list the equations persist on smooth limits of those actual materials by ordinary local convergence. The uniform derivative and Taylor bounds are precisely the earlier ones since the source norm and the fixed low and even equations are the only data used in them. The uniform lower estimates use the same positive gap. This proves the joint cost and physical assertions once the analytic inequalities of the accompanying chapters are applied.

In particular, after a finite initial prefix one may impose both real endpoints of every pair in **any fixed subset** $\mathcal J$ of sufficiently large indices with $\sum_{j\in\mathcal J} j^{-2/3}<\infty$. Use
$$
 r_{jv}=(D+(2j+v)^{1/3})^{-1},\qquad
 s_{jv}=\sqrt{b^2+2b r_{jv}\cos\lambda_m+r_{jv}^2}-b ,
               \quad j=2^m(2i-1),\quad v=0,1.                  \tag{LV3}
$$
These are exactly the sampled radii and are uniformly comparable to $j^{-1/3}$ for large $j$. Merge coincident values. This also sets to zero the readings at all other longitudes of these radii. For example one can round indices of size $l^{3/2}\log^{3/2+\delta}(e+l)$, $\delta>0$, to the appropriate arithmetic progression for any one fixed direction. They are eventually strictly increasing and their required mass converges. Countably many directions can each be given such a tail by making its mass less than $2^{-m}$ after a finite start. This consequence imposes a stronger observation on each accepted index than the mere sign test. It does not pay the harmonic weight on any one of the original rays.
