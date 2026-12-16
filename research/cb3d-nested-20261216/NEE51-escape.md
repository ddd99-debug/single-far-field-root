# NEE51-8. Screening a regular two-access point by the second true output

Use N424, N426, NEE51-7. Suppose a sequence of steep records $X_j$ of N424 in the angularly separated case has $\psi(X_j)\to a$ on the omitted continuum. Call $a$ regular with two accesses here if there are two distinct disk boundary angles $\alpha,\beta$ at which $\psi$ extends holomorphically with nonzero derivative, both boundary arcs map to the same real-analytic arc about $a$ from its opposite sides, and every approach to $a$ from the physical exterior tends in disk distance to this pair of angles. Then a second near encounter at this same access point is impossible in the precise sense of §2, and the first near edge must be followed by a separated escape with a stronger expansion bound. This is a necessary restriction on the unknown continuation geometry. No such regularity or number of accesses has been assumed for the physical problem.

## 1. Opposite orientation and the first two windows

Pass to the subsequence with $X_j\to\alpha$. Use any of the genuine small outputs in N424 §1, for which $t_{Y_j}/r_j$ is bounded. By N426 the angular ratio $|X_j-Y_j|/r_j$ must tend to infinity passing to a subsequence, and by the last part of N424 the physical separation may be taken to satisfy
\[
 |\psi(X_j)-\psi(Y_j)|\le C\max(\operatorname{dist}(\psi(X_j),L),
                                     \operatorname{dist}(\psi(Y_j),L)).
\]
Indeed if this ratio were unbounded one could pass to a subsequence contradicting N424. The distances tend to zero; hence $\psi(Y_j)\to a$ and its disk angle is $\beta$ or $\alpha$. The local charts show the distances to $L$ are at most $C r_j$. At the same angle the inverse function theorem would imply $|X_j-Y_j|=O(r_j)$, so $Y_j\to\beta$.

To get nontangentiality, take the local map
\[
                    \chi=(\psi|_{\beta})^{-1}\circ(\psi|_\alpha)
\]
between extended charts. It takes the unit circle to itself with negative angular derivative and maps the input disk side to the exterior disk side. Thus $\chi(\alpha)=\beta$, $|\chi(X)|\ge1$ on a small disk-side neighborhood and $|Y_j-\chi(X_j)|\le C r_j$. The sum
\[
                  \sum_{\rm active}\Re\frac{\chi(X)+Y}{\chi(X)-Y}
\]
is positive harmonic there, by symmetry at branch points, and is $\ge c/r_j$ at $X_j$. A local Poisson representation forces $|X_j-\alpha|=O(r_j)$. Explicitly take a simply connected subneighborhood bounded by a short circle arc containing $\alpha$ in its relative interior and an interior crosscut. A conformal coordinate to the disk has a regular extension there by reflection; one may also take a half-disk in a logarithmic coordinate. In this coordinate boundary distances are comparable near $\alpha$. The positive harmonic function is a Poisson integral of a finite measure; multiplying the kernel by boundary distance gives a bounded function tending to zero away from the limiting boundary point, and also at that point on any tangential subsequence. Dominated convergence rules out such a subsequence. Hence $|Y_j-\beta|=O(r_j)$ too.

The dilation assertion N422 applies to **any** pair of fixed input and output angles by multiplying the output by their constant angular ratio, which preserves the entire finite degree and expansion inequality. Thus the selected incoming window $\alpha e^{-r_j z}$ has an output toward $\beta e^{-r_j w}$ with $w\to\Lambda z$, $\Lambda\ge\lambda$, present on every compact right half-plane test, even with ramified choices. Write $z_j\to z_*$ for the scaled inputs at the records, $\Re z_*=1$.

Choose common subsequential normalized remote profiles $F_\alpha,F_\beta$ of the winning entry on $H_0=\{\Re z>1\}$. These have bounds $(\Re z)^{-p}$ and persistence for the fixed remote turns by N426 §1. Here **both** profiles are nonzero. To check the second one, if $F_\beta$ vanishes, its terminal and bounded backward-leg data at the actual selected pair tend to zero after normalization since $\Re w_j\to\Lambda>1$. The tail is arbitrarily small from N420 at exponent four. The first terminal term has magnitude tending to one and its integral costs at most $.17$, impossible at the actual bounded low zero. For the first profile, if $F_\alpha=0$ the limiting $Z_*(z,w)$ still has a nonzero second trace and hence is nonzero by NEE51-7 §3 applied in the exchanged order. We can also rule out vanishing $F_\alpha$ directly, as follows. At the pair $z,w=\Lambda z$ with $z\in H_0$, the first contribution, including its integral, is zero in the limit if $F_\alpha=0$. The second integral is bounded by $.17(\Re w)^{-p}A_\beta$ with $A_\beta=\sup_{H_0}(\Re u)^p|F_\beta(u)|$, more precisely by the same expression with supremum **restricted to $\Re u>\Lambda$**, because every finite backward parameter on the second leg has real part at least $\Re w>\Lambda$. The equality $Z_*(z,\Lambda z)=0$ forces $|F_\beta(w)|$ no larger than that bound for every $\Re w>\Lambda$. Taking that restricted supremum gives zero. This contradicts $F_\beta\ne0$ by analytic continuation.

## 2. The forced escape

The first comparison in §1 also gives quantitatively
\[
                    A_\beta\ge(.83/1.17)\Lambda^p .                \tag{1}
\]
Indeed the first kernel integral costs at most $.17$ in units of $U_j$, the second endpoint and its kernel integral together cost at most $1.17\Lambda^{-p} A_\beta$ with $w_*=\Lambda z_*$ strictly inside $H_0$. Thus choose $w\in H_0$ with $(\Re w)^p|F_\beta(w)|>.9 A_\beta$; later the factor $.9$ can be sent to one. Use as new input the actual point $Y=\beta e^{-r_j w}$ at every index. All but at most one of its active outputs have bounded depth ratio and tend to the rim. Here is a check, since these inputs need not be the selected maxima of N424.

By NLS45-09 the named smaller outputs have physical moduli at most $C_1\sqrt{1+T_j}$ with the notation of N424. In the mixed-equation estimate of N424 §1 on the radial segment up to $Y$, the full anchor ceiling at that depth is $U_j(\Re w)^{-p}$ in place of $U_j$, with the same penalty factor in the backwards direction. The compact-data errors are $o(U_j)$ at this fixed $w$. The winning entry has limiting size at least $.9(.83/1.17)U_j(\Re w)^{-p}$ in the sense of liminf. Thus the same exclusion of compact and large exterior outputs applies, taking the fixed penalty $M$ in N424 large enough at the outset that $C/(M-C)<.2$. This choice is independent of $w$. If the depth ratio to $r_j$ tended to infinity, apply the unbounded-ratio Riemann comparison in N424 §2 with the first leg at this fixed $w$: its cost normalized by $U_j$ is at most $.17(\Re w)^{-p}$, the other endpoint and integral vanish and the true low value is bounded. This contradicts the same lower bound at $Y$. This proves comparability.

None of these small outputs $V_j$ can satisfy $\psi(V_j)\to a$ and $|\psi(V_j)-\psi(Y)|=O(r_j)$. Otherwise $V_j$ is at disk distance $O(r_j)$ from $\alpha$ or $\beta$ by the local extended charts. If it is $\beta$, N422 gives a dilation in that window and the same-window wave argument of N426 applies since its first profile $F_\beta$ is nonzero. Indeed the proof from N426 (3) onward needs only that nonzero profile, the global bounds from N424, and availability of the limiting dilation, not attainment of the selected maximum there. If it is $\alpha$, N422 rotated as in §1 supplies the reverse dilation to $\alpha$, excluded by NEE51-7 §3.

In fact every such smaller output therefore satisfies
\[
 \frac{|V_j-Y|}{r_j}\to\infty,\qquad
 \frac{\operatorname{dist}(\psi(Y),L)+\operatorname{dist}(\psi(V_j),L)}
             {|\psi(Y)-\psi(V_j)|}\to0 .                            \tag{2}
\]
If its physical position does not approach $a$, pass to a separated physical subsequence, where the assertion follows by the two depths tending to zero and regularity at $\beta$. If it does, both physical distances are $O(r_j)$ by regularity at both accesses and the separation divided by $r_j$ tends to infinity by the preceding exclusion. A bounded angular ratio would give physical distance $O(r_j)$ in the same chart. These sequential arguments prove (2).

The N420 kernel costs now vanish on both legs at this fixed $w$. Thus the genuine short value transfers without loss in the limit. In particular
\[
 |F_\beta(w)|\le\liminf_j(r_j/t_{V_j})^p
                      \le \lambda^{-p}(\Re w)^{-p}.
\]
This holds for every near-supremum choice above. Take their supremum, then use (1), to get
\[
              \lambda^{2p}\le(\lambda\Lambda)^p\le1.17/.83 .
\]
The secondary output in (2) cannot be discarded. Even at a regular slit the output may go to a different physical part of $L$, or approach $a$ with physical separation much larger than $r_j$. Either would still have to carry the transferred profile. The one-edge model of NEE51-7 does not supply this successor. No regularity at a general omitted prime end follows from the original smoothness of the two physical walls.
