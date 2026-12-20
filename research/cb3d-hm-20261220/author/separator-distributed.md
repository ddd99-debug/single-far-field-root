# Distributed aperture control for a true spectral window

HM author theorem. The cost of a small aperture can be localized. Here the aperture need not have small total capacity, the opening and material need not fit into finitely many balls of vanishing radii, and the housing diameter is unrestricted. We improve the spectral window on the planar cuts of separator-window.md using only small **distributed** capacity of $S$. The proof uses the actual complex wave, so a positive and negative phase are never independently prescribed.

## 1. Statement and notation

Use $k=1$, the labeling in separator.md, $K=\bar A\cap\bar B$, $S=K\cup Z$, $Z$ compact in $\bar H\cap\Pi$, $\Pi=\{x=0\}$. The omitted regions $D_j$ avoid $\Pi$. In particular $H\cap\Pi\subset Z$. Assume distinct bodies match for the given unit plane, and the distributed parameter $\alpha=\alpha(S)$ in separator.md is sufficiently small. Define
$$
 d_i=\operatorname{cap}_N(Z\cap\bar B(i,2)),\quad
 d_*=\max_{i\in\mathbb Z^3}d_i,\quad
 \alpha_Z=\sup_Y\sum_i\frac{d_i}{1+|Y-i|},\quad
 \tau_Z=\left(\sum_i d_i^2\right)^{1/2}.
$$
Below write $d=d_*$ as a scalar, distinct from any incident direction. Then $0<d\le\alpha_Z\le\alpha$. Define
$$
  \delta_\infty=d^3+d^2\alpha\tau_Z,\qquad
  \delta_0=(d^5\alpha^2\alpha_Z)^{1/3},\qquad
  \delta=\min(\delta_\infty,\delta_0)\le\alpha^{8/3}.             \tag{DW1}
$$

**Conclusion.** The maximum true amplitude $M$ satisfies $M\ge c/(\alpha d)$. At least one $D_j$ carries a normalized cutoff $F$ of its actual field such that for every open $D_j\subseteq O\subseteq H$,
$$
 \|\mathbf1_{[0,2]}(L_O)(L_O-1)F\|_2\le C\delta,\qquad
 \|\mathbf1_{(2,\infty)}(L_O) F\|_2\le C\delta/d.               \tag{DW2}
$$
Here $L_O$ is the full Dirichlet Laplacian and the cutoff is extended by zero. Since $\delta/d\le d^{2/3}\alpha^{2/3}\alpha_Z^{1/3}$, at least half the squared mass lies in $[1-C'\delta,1+C'\delta]$ after enlarging an absolute $C'$. The same normalized function works for all listed regions. In the mirror case of separator-window.md this holds on each $D_j$ and the window on $H$ has a mode of each parity. The additional $J$-even condition can be retained as there.

The finite-ball two-sign result of separator-cubic.md is a separate second-level statement. No claim of such a doubled count on one omitted side is made here.

## 2. Local potentials and one global cutoff

If $d=0$, compactness and finite subadditivity give $\operatorname{cap}_N Z=0$, excluded by separator-window.md §2. Henceforth $d>0$. Use centered cubes $Q_i=i+[-1/2,1/2]^3$. All fixed radii, enlargement sizes and absolute constants below are independent of the cut. To handle zero local capacities choose a positive error $e_i$ at each of the finitely many sites meeting $Z$ in $\bar B(i,2)$ so that $\sum_i e_i\le d$, taking zero elsewhere. Put $a_i=d_i+e_i$, and use
$$
                     A_i=\sum_{|l-i|\le 20} a_l .
$$
Thus $\|A\|_\infty\le C d$, $\|A\|_{\ell^2}\le C\tau_Z$, and the distributed parameter of $A$ is bounded by $C\alpha_Z$.

We use twice the construction (C4),(C5) of separator-cubic.md. For a compact set of capacity below $a$ it gives a smooth Newtonian potential $v$ with $0\le v\le1$, $v=1$ near that set, $-\Delta v=\mu$ smooth with nonnegative compactly supported density of mass at most $a$, and
$$
 \int|\nabla v|^2\le a,\quad
 \int v^4\le C a^3,\quad
             \|v\|_{L^2(B_R(Y))}\le C a R^{1/2}.                \tag{DW3}
$$
One may replace its Newton kernel by $\cos r/(4\pi r)$ and add $C a\sin|X-Y|/|X-Y|$ to get a local Helmholtz supersolution between $v$ and $v+C a$ on $B_1(Y)$. This follows from boundedness of $(1-\cos r)/r$. For any fixed $i$ apply this construction to $Z\cap\bar B(i,12)$ with budget $C d$, using finite local subadditivity. Call this potential $v_i$. It is used for comparison, and may be zero for an empty local set.

For the cutoff, instead apply the construction with budget $a_l$ to $Z\cap\bar B(l,2)$, obtaining $w_l$, zero for an empty set. Let $\zeta_l$ be smooth supported in $B(l,4)$ and one on $\bar B(l,2)$, with fixed derivative bounds. Let $\psi$ be smooth even supported on $(-1,1)$, equal to one near zero. Both types of cutoffs take values in $[0,1]$. Set
$$
      \chi_l=w_l^4\psi(x/d)^2\zeta_l^2,\qquad
                    \chi=1-\prod_l(1-\chi_l).
$$
This is compactly supported in the slab $|x|<d$, equal to one near $Z$. It obeys
$$
 \int_{B(i,6)}\chi\le C d^2 A_i,\qquad
 \int_{B(i,6)}\left(|\Delta\chi|+
                  |\nabla\chi|^2/\chi\right)\le C A_i .          \tag{DW4}
$$
Take zero quotient where the cutoff vanishes. At a single site $\int w_l^4\le C a_l^3\le C d^2 a_l$. Differentiating $\psi^2\zeta_l^2$ twice costs $C/d^2$, and the mixed integral costs at most
$C d^{-1}(\int w_l^6)^{1/2}(\int|\nabla w_l|^2)^{1/2}\le C a_l^2/d\le C a_l$.
Also $\Delta(w_l^4)=12w_l^2|\nabla w_l|^2-4w_l^3\mu_l$, using the corresponding density. The gradient quotient follows by the energy of the square root. The product cutoff has bounded overlap with $\chi\ge\chi_l$, so Cauchy–Schwarz handles the gradient and the cross terms. This proves (DW4). For the indicated symmetries the cutoff can be averaged under the finite group preserving the coordinate lattice, enlarging the corresponding $A_i$ by the finite sum of their reflected values if needed. The bounds persist by convexity of the gradient quotient. We use this convention in the symmetry case.

## 3. Selection and global physical bounds

Normalize by the actual $M$ and write $u_j=\widetilde U_j/M$ on all of space with true zero extensions, $W_0=W/M$, $m_s=\sup_{\mathbb R^3\setminus S}|W_0|$ and $T=\max_j\sup_Z|u_j|$. From (CW3) in separator-window.md, which requires only $\alpha$ small,
$$
  M m_s\alpha\ge c,\qquad
                 \sup_Y\|W_0\|_{L^2(B_1(Y))}\le C\alpha m_s .
$$
For any $i$ let $T_i=\max_j \sup_{Z\cap\bar B(i,12)}|u_j|$, with empty supremum zero. The proof of (CW4) there, now at points of $B(i,10)$ with $v_i$, gives
$$
       |W_0|\le C\alpha m_s+T_i(v_i+C d)
                             \quad\text{off }S\text{ in }B(i,10).
                                                                    \tag{DW5}
$$
Indeed subtract $T_i$ times the local Helmholtz supersolution on a unit ball, and apply the mean-value bound to the positive projected excess. One can first subtract a positive arbitrarily small multiple of the radial positive Helmholtz solution. The excess then vanishes locally near $S$ since the two extensions are zero on $K$ and bounded by $T_i$ on the remaining cut. The inequality also bounds $|u_j|$ on $B(i,10)\setminus D_j$, including $K,Z$. Taking the supremum in (DW5) gives $m_s\le C T$.

A convenient local estimate on $D_j$ for $X\in B(i,4)$, $|x|<1/2$, is
$$
 |u_j(X)|\le C H_i |x|+T_i v_i(X),\qquad
                 H_i=\max_j\sup_{B(i,7)}|u_j|.                 \tag{DW6}
$$
At the projection $Y$ of $X$ onto $\Pi$, work on the positive unit half-ball or its reflection. In positive coordinates $(x,h)$ about $Y$ use
$$
                    B(x,h)=4x+|h|^2-3x^2 .
$$
It is nonnegative there, at least one on the hemisphere, has $-\Delta B=2$, and at $h=0$ is at most $4x$. Each projection of $u_j$ has its negative Laplacian bounded above by $H_i$ on the appropriate omitted region. Compare with $H_i B+T_i v_i$ by the maximum principle. The internal boundary of that region is on the true zero wall or on $Z$ or $K$, and its plane contacts belong to this boundary. This verifies (DW6).

At $Y\in Z$ use the true mean estimate (CW5) on $B_R(Y)$ with $R=L d<1/4$ and a cube containing $Y$. On the omitted part use (DW6) with $H_i\le1$, elsewhere use (DW5). By (DW3) we obtain
$$
             T\le C L d + C \alpha m_s+C T(1/L+d).
$$
Choosing $L$ large and $d,\alpha$ small gives $T\le C d$. This proves the claimed bound on $M$. In particular (DW5) gives
$$
        \sup_Y\|u_j\|_{L^2(B_1(Y)\setminus D_j)}
                                    \le C\alpha d .             \tag{DW7}
$$
All arguments so far are for the complete complex total by taking the supremum of its real projections.

## 4. A local norm bound on the physical slab

Let $f_j=(1-\chi)u_j\mathbf1_{D_j}$. Write
$$
 X_i=\sum_j\|f_j\|_{L^2(B(i,10))},\qquad
        m_i=\max_j\sup_{Q_i\cap\{|x|\le d\}}|u_j|
$$
with zeros on empty pieces. Then
$$
 H_i\le C(X_i+\alpha),\qquad
 m_i\le C d\big((E*X)_i+\alpha\big),
                      \qquad E_i=e^{-\kappa|i|}                \tag{DW8}
$$
for some absolute $\kappa>0$. For the first bound use the unit mean estimate, (DW7) and the cutoff loss in local $L^2$ of at most $C d^{3/2}$ by (DW4) and a finite cover. For the second bound, center the same mean estimate at any point in the indicated slab cube and take $R=Ld$. Within that ball $|x|\le(L+1)d$. Use (DW6) on the omitted part and (DW5) on the rest, keeping the local $T_i$. Thus
$$
        m_i\le C(L+1)d H_i+C\alpha d+C(1/L+d)T_i .
$$
Since $T_i\le\max_{|l-i|\le14}m_l$, take $L$ larger if necessary so the last term is at most half this maximum. Iteration on the bounded sequence gives (DW8). Indeed paths of $n$ steps reach only distance $14n$, and summing $2^{-n}$ over allowable path lengths gives an exponential convolution bound without counting the paths separately. Constants and thresholds thus remain absolute.

We have $f_j\in H^1_0(D_j)$ by the zero condition on its boundary and positive level truncation. On any $D_j\subseteq O\subseteq H$ open, the zero extension satisfies
$$
 \begin{split}
  (L_O-1)f_j &= r_j=
      \mathbf1_{D_j}\big(2\nabla\chi\cdot\nabla u_j+(\Delta\chi)u_j\big),\\
  \|r_j\|_{L^1(Q_i)}&\le C A_i p_i,\qquad
      p_i=\max_{|l-i|\le6}m_l\le C d\big((E*X)_i+\alpha\big).  \tag{DW9}
 \end{split}
$$
The support is in $|x|\le d$. The internal boundary of the extension lies in $Z$, where the cutoff kills the function on a neighborhood. To see the integral estimate, test on the whole true fluid using a smooth cutoff $\zeta$ supported in $B(i,3)$, nonnegative and one on $Q_i$. Then
$$
 \int \zeta\chi |\nabla u_j|^2
       =\int(\zeta\chi+\tfrac12\Delta(\zeta\chi))|u_j|^2
       \le C A_i p_i^2 .
$$
The real-part identity uses the true Dirichlet wall. Each right-hand term is supported in the thin slab and (DW4) controls the derivatives including the mixed term by Cauchy–Schwarz. The same inequality with the gradient quotient of (DW4) gives (DW9). Each fixed geometry has $L^2$ residuals, without a uniform bound in that norm.

## 5. The low spectral test also has a small slab norm

For $\phi\in\operatorname{Ran}\mathbf1_{[0,2]}(L_O)$ with $\|\phi\|_2=1$, let
$$
             n_i=\sup_{Q_i\cap O\cap\{|x|\le d\}}|\phi|.
$$
We claim
$$
                        \|n\|_{\ell^2}\le C d .                 \tag{DW10}
$$
This estimate is uniform for **all** the open regions $O$ just described, including the entire $H$.

Put $g=(L_O+1)\phi$, and let $G_i$ be the sum of the suprema of $|\phi|$ and $|g|$ in $O\cap B(i,7)$. Both are smooth in the interior by the finite spectral expansion. We have $\|G\|_{\ell^2}\le C$. Indeed use the positive full-space Yukawa kernel bound for $(L_O+1)^{-1}$ as proved in separator-window.md §4, once with load $g$ and once with load $(L_O+1)^2\phi$. The two loads have norms at most $3$ and $9$. From $Q_l$ to $B(i,7)$ the convolution costs $C e^{-c|i-l|}$ from $L^2$ to sup by the local square-integrable singularity and exponential decay. Discrete convolution proves the bound.

For $X\in O\cap B(i,4)$ with $0<|x|<1/2$ we have
$$
                |\phi(X)|\le C G_i|x|+ T'_i v_i(X),\qquad
       T'_i=\sup_{O\cap\Pi\cap B(i,12)}|\phi|
                     \le \max_{|l-i|\le14} n_l.                \tag{DW11}
$$
In detail, each nonnegative part $q$ of a real projection of $\phi$ extended by zero satisfies $(-\Delta+1)q\le |g|\mathbf1_O$ on all space by convex approximation as in separator-window.md §4. Its plane trace vanishes a.e. outside $O$ by $H^1_0(O)$ approximation. Hence compare on the unit half-ball at the projection of $X$ with $G_i B+T'_i v_i$ using the polynomial of (DW6). On the plane $O\cap\Pi$ is covered locally by the set where $v_i=1$. The hemisphere trace is bounded by $G_i$, since the whole local extended function is bounded by $G_i$. The positive difference is an admissible zero-trace test on the half-ball. This proves (DW11) without imposing continuity up to any irregular boundary of $O$.

For an interior point of $O$ in the thin cube, the inequality $-\Delta q\le G_i$ on its $R=L d$ ball gives an average bound with extra $C R^2 G_i$ by adding a suitable squared distance. Use (DW11) under that average, recalling that the complement of $O$ contributes zero. Then
$$
             n_i\le C(L+1)d G_i + (C/L)\max_{|l-i|\le14} n_l .
$$
Choose $L$ so large that the last coefficient is at most one half. The same iteration as for (DW8) gives $n_i\le C d(E*G)_i$. This proves (DW10). The extra $d$ in the low spectral test would be lost by using only a global $L^1$-to-$L^2$ resolvent estimate.

## 6. Weighted mass and commutators

Choose $X_*$ with one actual normalized amplitude at least $1/2$. For $R\ge1$ take
$$
 \eta(X)=e^{-\sqrt{1+|X-X_*|^2}/R},\qquad
 X_R^2=\sum_j\|\eta f_j\|_2^2 .
$$
Use $\eta=1$ for $R=\infty$. When imposing the finite symmetries on the weighted functions, sum the reflected weights on the orbit of $X_*$ and retain the same notation. Let $\eta_i=\eta(i)$. The following bounds apply to these choices:
$$
  X_R\ge c,\quad
  \left(\sum_i\eta_i^2 ((E*X)_i)^2\right)^{1/2}\le C X_R,\quad
 |\nabla\eta|+|\Delta\eta|\le C\eta/R .                         \tag{DW12}
$$
The convolution estimate here and below is for $R$ larger than a fixed constant, as needed for our final choice. The lower mass bound follows by (CW5) at $X_*$, subtracting the errors in (DW7) and the local $C d^{3/2}$ loss in the cutoff. For the weighted convolution use
$\eta_i/\eta_l\le\exp(|i-l|/R)$, which holds also for a sum of weights. Take $1/R<\kappa/2$, apply the discrete $\ell^1*\ell^2$ inequality and use fixed overlap of the balls defining $X_i$. The derivative bounds are immediate.

For finite $R$ write
$$
 B_R=\left(\sum_i\eta_i^2 A_i^2\right)^{1/2}
            \le C\min\{\tau_Z,\sqrt{d\alpha_Z R}\},\qquad
 T_R=\sum_i\eta_i^2 A_i\le C\alpha_Z R .
$$
Indeed the weight squared is bounded by $C R/(1+|i-X_*|)$, with a finite sum of such bounds for the symmetric case. Use the distributed estimate on $A_i$ and $\sup A_i\le C d$. Also $B_\infty\le C\tau_Z$. By (DW9),(DW12)
$$
 Y_R=\left(\sum_i\eta_i^2 A_i^2 p_i^2\right)^{1/2}
              \le C d\big(d X_R+\alpha B_R\big).              \tag{DW13}
$$
This controls the $\ell^2$ norm of the local $L^1$ costs of $\eta r_j$. It follows that
$$
 \|\mathbf1_{[0,2]}(L_O)\eta r_j\|_2\le C d Y_R,\qquad
 \|(L_O+1)^{-1}(\eta r_j)\|_2\le C Y_R .                       \tag{DW14}
$$
For the first estimate test against unit vectors in the low spectral subspace and apply (DW10) to the support slab. For the second, convolution with the full-space Yukawa kernel maps $L^1(Q_l)$ to $L^2(Q_i)$ with norm at most $C e^{-c|i-l|}$ by Minkowski. Sum in $\ell^2$.

For finite $R$, the energy identity on $f_j$ tested with $\eta^2 f_j$ gives
$$
 \begin{split}
  \|\eta\nabla f_j\|_2^2
  &\le C X_R^2+C\sum_i\eta_i^2 A_i p_i^2\\
  &\le C X_R^2+C d^2\big(d X_R^2+\alpha^2 \alpha_Z R\big).
 \end{split}                                                    \tag{DW15}
$$
Indeed on the residual slab $|f_j|$ is at most $p_i$ on $Q_i$, so (DW9) gives the first line after absorbing the cutoff gradient term. For the second use (DW9), boundedness of $A_i$ and $T_R$. For $R=\delta_0^{-1}$ the last additive term is
$$
                      d^{1/3}\alpha^{4/3}\alpha_Z^{2/3},
$$
up to an absolute factor, so $\|\eta\nabla f_j\|_2\le C X_R$ by the lower bound in (DW12). The commutator in
$$
     (L_O-1)(\eta f_j)=\eta r_j-2\nabla\eta\cdot\nabla f_j-(\Delta\eta)f_j
$$
then costs at most $C X_R/R$ in $L^2$. For $R=\infty$ no commutator is present and (DW15) is unnecessary.

## 7. Choice of scale and spectral conclusion

Use $R=\infty$ if $\delta_\infty\le\delta_0$. Otherwise use $R=\delta_0^{-1}$, which is sufficiently large under the stated smallness. In both cases
$$
              d Y_R+X_R/R\le C\delta X_R .                     \tag{DW16}
$$
For the unweighted choice this is (DW13) and $X_R\ge c$. In the weighted case note that $d^3\le\delta_0$ and
$$
           d^2\alpha\sqrt{d\alpha_Z/\delta_0}=\delta_0.
$$
Choose a $j$ with $\|\eta f_j\|_2\ge X_R/\sqrt2$ and normalize it to $F$. For (DW2) use (DW14) with the commutator just estimated. The low estimate is (DW16). On $\lambda>2$ the multiplier $(\lambda-1)/(\lambda+1)$ is at least $1/3$, giving the second estimate by the resolvent bound of (DW14). Both estimates hold for every allowed $O$ since the cutoff removed the entire internal interface before any spectral calculation. The window assertion follows by taking $C'$ large and using the high estimate and (DW1).

In a mirror pair the symmetric weights and cutoff give equal masses on the two sides. The two normalized copies on $H$ are disjoint and exchanged. Their sum and difference divided by $\sqrt2$ inherit (DW2) with at most an extra $\sqrt2$ in the constants, and give the two parity windows. For $J$ the chosen functions are invariant from the outset when the stated symmetries hold. The result is uniform over the multiplicities and the number and sizes of components.

## 8. Comparison of the costs and limitations

When only finitely many unit sites contribute and all local budgets are comparable to $\alpha$, the unweighted estimate gives a cubic window. When the number of sites and the diameter are arbitrary the weighted choice gives at worst $C\alpha^{8/3}$. The proof does not require a low multiplicity, a fixed bounded hidden volume or bounded derivatives of the opening. If the whole aperture has small capacity, the independent estimate in separator-window.md can also be used. The double-sign statement in separator-cubic.md requires its own amplification input. No concentration estimate here asserts that any one such narrow window is impossible, or that a resonant configuration achieves a match.
