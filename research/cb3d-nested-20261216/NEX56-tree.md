# NEX56-06. Persistent signed pressure on the entire angular tree at a power peak

The following consequences use the true finite expanding one-sheet setting. Write $\beta$ for the limsup in NHQ46-02 and $a_*=(1+\sqrt{\pi\sqrt2})/8$. Assume $\beta>\alpha>a_*$. Use the **same** power peaks of NHQ46-02, with winning sign fixed, and take convergent subsequences as necessary. For every fixed generation simultaneously, after a diagonal subsequence, the following hold.

* Each word of low through-positions has angular depths comparable to $t_j$ at all its vertices, constants allowed to depend on the finite word. At each such window the winning signed incoming limit is not identically zero. In every list at least $d-1$ low choices are still available. An exceptional output tends physically to infinity and is not part of the low word.
* If $\alpha\ge 1/2$, no adjacent low windows overlap in angular scale (disk hyperbolic distances tend to infinity). Then the weighted incoming norm $M_i$ of NEX56-05 in the chart $X=\xi_{i,j}\exp(-t_j\lambda^i(1+z))$ at generation $i$ satisfies
\[
                c_\alpha^i M_0\le M_i\le \lambda^{-\alpha i}.
                                                                        \tag{1}
\]
In particular $\lambda^\alpha c_\alpha\le1$ is necessary. This constant depends only on $\alpha$, not on the unknown degree, the obstacle, or the density of ordinary losses.
* For large $\alpha$ one can choose $c_\alpha$ in (1) with
\[
             -\log c_\alpha\le \alpha^{-1}+O(\alpha^{-2}).
                                                                        \tag{2}
\]
Consequently $\alpha^2\log\lambda\le 1+O(1/\alpha)$ whenever such a large exponent occurs. The constants in (2) are absolute. These conclusions do not require that $\lambda$ be bounded away from 1 over all hypothetical examples.

## 1. Persistence on every finite word

Begin with a normalized incoming entry over a centered parameter window of disk depth comparable to $t_j$, having nonzero holomorphic limit. This holds at the root. Select *any* fixed interior parameter with nonzero limit. At that parameter NLS45-09 gives at least $d-1$ positions of physical modulus at most $C\sqrt{T_j}$, using the size parameter $T_j$ of NHQ46-02. None of these can have disk modulus $<2r_*$ in the exterior chart. Indeed use NHQ46-01 (2) and exactly the integral estimate in the last paragraph of NHQ46-02 on the low radial leg for this parameter. The current displacement in depth from the chosen root peak is bounded, so the anchor maximum up to the current depth divided by $U_j$ has the same estimate
\[
            C\exp\left(-K Q_{T_j}\int_v^{s'}L\right),
\]
using the local vanishing cost for bounded depth differences. This also holds for windows at different angles because those bounds on $P$ are global. For a root with $R=1+|q|\le 1+C\sqrt{T_j}$ in the exterior chart, the mixed correction relative to $U_j$ is $O(\sqrt{T_j}/Q_{T_j})=o(1)$ and the compact and prescribed terms vanish there. This contradicts the nonzero limiting entry. The same argument excludes a bounded target away from the rim in the remaining compact part of the disk chart: the disjoint-leg argument N357 with one fixed compact endpoint gives only the first anchor contribution, since the physical displacement of the first leg on bounded intervals tends to zero and the terminal gap is fixed below. The tail has the exponential estimate in NEX56-02. The genuine low value is bounded, impossible. Thus the $d-1$ or more indicated positions are low and approach the rim. Any other nonlow output tends to infinity. The finite-product Schwarz estimate and then Hurwitz for the possible sole nonlow label carry these conclusions to all compact subwindows exactly as in NHQ46-02, including a base point where the incoming function itself vanishes.

For any low output, an unbounded depth ratio or zero incoming entry in a separated child window is impossible by NEX56-04. To be precise, the proof there uses just a nonzero incoming function with a half-ray bound $Ce^{-\alpha r}$, the true finite multiset and a zero opposite incoming limit. The constants in the amplitude bound vanish from the contradiction. If the central anchor is zero, choose the parameter with nonzero incoming value as center. The first half-plane is then a horizontal translation and dilation of the original one. The disk-depth change is a fixed factor, and NEX56-02, including its preliminary scale comparison, holds with the same exponent and finite constants. All disjoint-leg compact and tail estimates follow from the global bound on $P$ as above. If the output window overlaps the input window then the normalized incoming function is a reparametrization of the same nonzero function. This proves the induction. One may extract successively at all finite words, since there are countably many. No uniform convergence at a depth depending on $j$ is asserted.

## 2. No immediate angular self step at exponent $1/2$ or above

Suppose two adjacent low positions have bounded hyperbolic separation on a subsequence. By N422 there is a fixed direction with a finite dilation $\Lambda\ge\lambda>1$ in the common charts. The incoming function is nonzero there by §1. The regular diagonal limit of NHQ46-04 and NEX56-02 §2 is nonzero by the same argument for a shifted incoming anchor. In the energy comparison of N426 with $l=\tfrac12\log\Lambda$ take
\[
             E=\int_0^l u\big(|g_t|^2+|g_u|^2+\tfrac14|g|^2\big)\,du.
\]
Use its exact $B=zwD-\tfrac14(u^{-2}-(\sinh u)^{-2})$ with $|zwD|\le1/4$. On this finite interval, including the limit at zero,
\[
             0<c_l\le u^{-2}-(\sinh u)^{-2}\le1 .
\]
Consequently $|1/4+B|\le 1/2-c_l/4$. The same integration by parts gives $|E'|\le(1-c_l/2)E$. But $E=O_l(e^{-2\alpha t})$ by the normal estimates, with regular boundary at zero and true Dirichlet boundary at $l$. Backward comparison for $\alpha\ge1/2$ forces zero energy identically. This contradicts nontriviality, proving the assertion. The coefficient $1/4$ in the energy is only a choice of comparison norm, not a change of the radial equation.

## 3. Iteration and the large-slope constant

Center each angular window on the polar angle of its position, and parametrize its depths by $\lambda^i t_j(1+\Re z)$ in generation $i$. The corresponding limiting active cluster is present in the translated charts. Indeed before translation it is present over at least one interior point by construction, hence over the whole first half-plane by continuation in the limit, as in NEX56-05. Expansion preserves the translated half-plane. Consecutive windows are separated by §2, so apply NEX56-05 at every step with $a=\lambda^i,b=\lambda^{i+1}$. Its upper bound by the actual earlier global envelope gives (1). Letting $i$ increase is legitimate only **after** passage to the system of limiting functions.

For large slopes one may instead use the two incoming parts of NEX56-05 directly at a divisor position. Uniformly over univalent $\chi$ and omitted $c$, with the convention for infinity, put
\[
 A_\alpha=\sup_{\chi,c}\int_0^\infty
                   e^{-\alpha v}|K_{\chi-c}(0,v)|\,dv .
\]
Then $A_\alpha\le1/(2\alpha)+O(1/\alpha^2)$. At zero the kernel magnitude is at most $1/2$ by $H'(0)=1/4$ and $|\chi'(1)|\le2|\chi(1)-c|$ from Koebe. The argument of $H$ on a fixed small complex neighborhood of $v=0$ stays in a disk of radius below one uniformly by univalent distortion and this same inequality. Hence the first derivative of $K$ there is uniformly bounded by Cauchy estimates. The remaining tail is exponentially small for large $\alpha$ by NEX56-01 (2). This proves the estimate for $A_\alpha$. At any source point $z$ choose a target $v$ of the divisor. Then $\Re v\ge\Re z$, and the two-part vanishing gives
\[
       (\Re z)^\alpha|F(z)|\le A_\alpha M_F+(1+A_\alpha)M_G .
\]
Taking suprema shows $c_\alpha=(1-A_\alpha)/(1+A_\alpha)$ is admissible for large $\alpha$. This proves (2).

The pressure is an incoming angular limit of the full actual signed cosine, not a freely assignable forcing in the shell. Under the mixed incident example R998 the antecedent providing the compact-source growth on the remote leg fails. Nothing here derives positive $\beta$ from N464, or a prescribed expansion gap large enough to violate (1) in the remaining case.
