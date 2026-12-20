# Moving the test center in the second branch of (338)

Author countercheck only. The section examined is [directed-limit.md](directed-limit.md) §5 from “For the remaining case” onward. Write D for [tilted-integrated.md](tilted-integrated.md) and F for [directed-tail.md](directed-tail.md). I checked transfer of F's proof to this center, taking its fixed-center pressure and projection calculations as inputs. I found no need for a second maximizer. F(316) as **stated** is restricted to a winning point. The transfer uses its proof. The opening assertion about not needing (316) in the limit manuscript should be qualified as applying to (334) in §§1–4.

## Keep the original support plane

Let $x_*=Se$, $P_*=P(x_*)$ be the original winner of D(19). In the notation of the limit manuscript $H=\max_i\|\rho U_i\|_\infty$ has no additive one. Assume a room point $q=x_j$ obeys
\[
  \rho(q)|w(q)|\ge\eta H,\qquad P(q)\ge P_*-R^{.475},
 \qquad \eta>0\text{ fixed}.
\]
The bound $N\le CS^3$ in [directed.md](directed.md) §2 uses the backward cap and $P_*\le 2S$ at the original winner, without (304). D §10 and D(42) thus give
\[
 e^{cR^{.01}\log R}\le H\le\max_i\|U_i\|_\infty\le CS^3,\qquad
 |q-x_*|\le C_\eta R^2(\log S)^{20/3}=o(S^{.1}).
\]
Hence $s=|q|\sim S$ and $u=q/s=e+o(1)$. If $|\operatorname{proj}_{u^\perp}n|<1/2$, then $|n\cdot u|>\sqrt3/2$. Since $n\cdot e>0$, only the positive sign is possible for large indices. So $P(u)>\sqrt{15}/4>\gamma=R^{-.10}$. This supplies the local direction inequality. The translated window can be very far from the original window on their own scales.

Form F's weights afresh in $Y=x-q=y+zu$ with $y\perp u$. Write $V_q$ for this weight and put
\[
 H_q=1+\max_i\sup_x e^{-(|x-q|/R^2)^{.15}}|U_i(x)|,\qquad
 M_q=\|\sqrt{V_q(Y)}\,w(q+Y)\|_2 .
\]
Subadditivity yields $H_q\le1+H/\rho(q)$. No comparability of the two $V$ weights is invoked.

## Recheck the only local use of maximality

In F(318) the high-side argument has $d=|Y|\ge c_1 D_0$, $D_0=R^{.70}$, $P(Y)\ge\gamma d/2$, for fixed $c_1>0$. Then
\[
 P(q+Y)-P_*\ge\tfrac12\gamma d-R^{.475}\ge\tfrac14\gamma d
\]
because $\gamma D_0=R^{.60}$. Throughout a ball of radius $a\gamma d$ about $q+Y$, with $a$ sufficiently small, the excess stays at least $\gamma d/8$. Every center there has radius at least $c_0R$ by $P_*\ge5c_0R$ and $|P|_{\rm op}<2$. Every such center is ineligible by the **original** maximum. Neither $q$ nor the new polar axis needs an eligibility witness.

Use the proof of D(22) with the actual initial bound $H_q$ in place of its conditional growth bound. At each radius the angular products of the spatially cut room field with disk cutoffs have support in $\{b_*\ge r\}$. Disk centers are taken on the cut support. The $O(R^{-.98})$ partition cost and $R^{-1}$ deficit are absorbed by the angular lower bound $cR^{-.94}$ in D(13). The radial difference stays nonnegative. With $m=\lfloor d^{.16}\rfloor$ nested cutoffs, the contraction per step is at most
\[
    C R^{.47}m/(\gamma d)\le C R^{.57}d^{-.84}
       \le C_{c_1} d^{-(.84-.57/.70)}.
\]
The positive exponent gives total gain $\exp(-c d^{.16}\log d)$, dominating the initial volume factor and $\exp(C(d/R^2)^{.15})$ with all fixed polynomial losses. Local energy and D(2) give the corresponding gradient and pressure bounds.

On the other side, $z>0$ implies $\gamma z-2|y|\le \gamma d/2$, hence $z\le 5|y|/\gamma$. For $z\le0$ use the weight directly. Thus F's $h\ge c d/L$ there, $L=R^{.64}$. For $d\ge c_1 D_0$ the decay starts with $\exp(-c R^{.015})$. At smaller distances large positive $h$ gives the same weight gain and $h<-c_2 R^{.06}$ forces $z>c_2D_0$ on the high side. This proves portability of the purely exponential part of (318), including fixed changes of window constants. There is no need for the separate polynomial-weight (308) argument near $q$.

## Coordinates, sampling and normalization

F(317), (319)–(324) use Euclidean convolution in this rotated frame, the above tails and the local radial chart. The incident is still $p(q+Y)=e^{i e_3\cdot q}e^{i e_3\cdot Y}$ in physical vectors. The carrier of $J$ is a filter and need not coincide with its direction. The normalization of the limit manuscript can be applied after the physical estimates.

The radial origin stays fixed. For $\omega(y)=u\sqrt{1-|y|^2/s^2}+y/s$, the chart is
\[
 q+\Theta_q(y,z)=(s+z)\omega(y).
\]
The displacement and derivative errors in the translated chart are $O(D_0^2/s)$ and $O(D_0/s)$. The radial metric is still orthogonal to the angular directions. For $v=\psi w(q+\Theta_q)$ every vertical support is in one radial interval. Where $f_0=-(2i/\pi)Jv$ is nonzero, $z\le b_*(\omega(y))-s+T$. Every subsequent sample with $|t|\le T$, $\ell=5T$, therefore satisfies
\[
  0<s+z-\ell-t\le b_*(\omega(y))-3T.
\]
This places the chart sample in the zero extension of $Z$. The Cartesian sample is compared by the same integrated gradient bound with $s$ in place of $S$ and local amplitude $H_q$. No boundary slope comparison enters.

Consequently the transferred bound is
\[
 M_q\le C R^2+C(s^{-1/2}+e^{-cR^{.012}})H_q .
\]
On every fixed ball about $q$, $h=10+o(1)$. Multiplying by $\rho(q)/H$ gives a normalized local room norm bounded by $C R^2/H+C(s^{-1/2}+e^{-cR^{.012}})(1+1/H)=o(1)$, incompatible with the submean lower bound at $q$. This remains true if $\rho(q)$ tends to zero. A nonzero room limit at a general peak with score at least $P_*-R^{.475}/2$ would give a fixed-fraction room point within bounded distance, losing only $O(1)$ score and a factor $1+o(1)$ in weight. This explains the slack in the last inference of §5 once both branches of (338) are available. The transverse branch and the existence of a peak at this score were outside this check.
