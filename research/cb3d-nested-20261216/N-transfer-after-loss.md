# N215. After loss the moving coordinate can carry a different physical high label

We use the **same** actual marked incidence and normalized high-start law as in N213, and fix $L>1$, $m=Ln$ on that selection. The calculations are on the single axial puncture alternative. Write $v=\log m$, $d=\operatorname{cap} K_m$, $s=-\log d=D_m+O(1)$, $\ell=\ell_m$, $g=g_m$, $\alpha=\alpha_m$. In particular $s/v=o(\alpha)$, $\alpha_n\sim\alpha$, $\ell\to0$. Angular laws are those of the fixed short physical test including both signs and both radial determinations.

At $X_n=X_{\tau_n}$ take the actual large neighbor $Y_n$ as in N213. Starting then on their marked edge, stop when **either** coordinate first hits $K_m$; call the two values $(X_*,Y_*)$. Let $D$ be the event $|Y_*|\le1$. If necessary for defining auxiliary exit angles, continue the projected $Y$ alone from $Y_*$ to $K_m$ by ordinary planar Brownian motion, writing $\zeta$ for its terminal conformal angle. If $Y_*$ has already contacted, take that angle. This completion does not define any physical field. The conclusions about physical incidences below hold already at the joint stop.

Then
\[
 \mathbb P_*(D)=(\log L+o(1))/v,\qquad
 \mathbb E_*\left|v\mathbb P_*(D\mid\mathcal F)-G_S(Y_n/m,0)\right|=o(1) .     \tag{1}
\]
The cutoffs of N213 apply. There is a stronger angular assertion: jointly with the initial history under $D$, the completed angle is uniform up to total variation $O(m^{-c})$ for some $c>0$. The initial history retains its **conditional** law given $D$. No uniform statement at individual histories of small probability is used.

Fix any compact nondegenerate horizontal interval on one of the limiting banks, indexed by the sign $\sigma$ with $-\sigma\Im z=2/k$. Let $w>0$ be its mass for the two-bank law $\nu$ of NHJ27. Then with probability at least
\[
                       (w\log L+o(1))\alpha/v                          \tag{2}
\]
under the normalized earlier high law, one has $D$, both $X_*,Y_*$ small with
\[
 \begin{gathered}
  |X_*-Y_*|\ge\ell m^{-1/2000},\qquad
  g(X_*),g(Y_*)\le C m^{-1/2},\qquad J(X_*),J(Y_*)=(1+O(m^{-c}))e^m,
 \end{gathered}
\]
and a different genuine marked high neighbor $C$ **over $Y_*$ at the joint stop**, with $C/m$ within $o(1)$ of that bank interval, satisfying
\[
 \frac{k|\Im C|}2=m-\tfrac12\log|C|+o(1),\qquad
 (C-Y_*)e^{\sigma i k(C+Y_*)}
  =C_\sigma(Y_*)^2+o(e^{2m})=-C_\sigma(X_*)^2+o(e^{2m}).              \tag{3}
\]
Here $C_\sigma$ on the right is the true fixed scattered anchor of NDT28-phase, with either compatible mark. Its modulus is $(1+o(1))e^m$ at both vertices. The other sign's anchor is $o(e^m)$ at both. The new high edge does not retrace the original one: the coordinate $X_*$ on that original edge is small.

One can also require $Y_n/n$ in any fixed earlier open bank window. Replace $\log L$ in the lower bound by the integral of $G_S(z/L,0)$ against $\nu$ over that window (take a window with null boundary and use a compact exhaustion). Both sign choices of the old and new windows are possible. Before normalization of the original count there is of course another factor $\alpha_n$. We prove the statements carefully because errors just of order $o(\alpha)$ would not suffice in (2).

## 1. Stop both coordinates and keep logarithmic accuracy

All motion and continuation assertions follow on the normalization as in N213. Up to the joint stop, $g(Y)$ is a positive harmonic martingale with the true terminal expectation. Its positive parts are uniformly integrable by the very same $C_m+H(X)$ majorant in N213 §2, conditionally for each starting mark. On the $X$ projection it suffices to use nonnegative optional sampling:
\[
 \mathbb E_*[g(Y_*)\mid\mathcal F]=g(Y_n),\qquad
 \mathbb E_*[g(X_*)\mid\mathcal F]\le g(X_n).                         \tag{4}
\]
The initial depth has the useful stronger mean bound
\[
                    \mathbb E_*g(X_n)=O(D_m/v)=o(\alpha).           \tag{5}
\]
Indeed NFA28-gap discards $1<|Y_n|\le n^{1/2}$ at power-small cost, and the remaining estimate follows from the logarithmic bound of NIB29-inverse (1), using it also at the unscaled radius $n^{1/2}$. We spell out the needed version for clarity.

The annular interpolation of that proof gives
\[
 g(X_n)\le m^{-2}+\frac{D_m+C}{2\log m-C}
                        \log(1+\Lambda^2m^2/|Y_n|^2)
\]
as soon as $|Y_n|\ge n^{1/2}$, since the only inner circle omitted in that argument has uniformly bounded labels by escape. This is an **averaged** use, not a uniform $O(D_m/v)$ bound at the smaller cutoff. Apply the logarithmic integrability of N213 §1. The discarded part costs at most $O(D_m)$ pointwise by the elementary Green bound on the small disk.

Where $|Y_*|>1$, necessarily $X$ contacts first, and these terminal marks are a sublist of the high labels at $X_m$. Where $|Y_*|\le1$, either it has contacted and $g(Y_*)=0$, or the low-price bound N209 with N187 applies to this sublist at $X_m$. Thus
\[
                       \mathbb E_*[\mathbf1_D g(Y_*)]=O(m^{-c}).
\]
Use (4) and $g(y)=s+\log|y|+O(\ell/|y|)$ for $|y|>1$. This gives the argument of N213 (3), with $D,Y_*$ replacing the earlier terminal loss and value. In particular $\mathbb P_*(D)=O(1/v)$. On $D^c$, $Y_*=Y_m$. The event $D$ has vanishing probability, so the logarithmic uniform integrability on the full high list and N213 §3 still give the same conditional log limit in $L^1$. This proves (1).

## 2. Uniform angular restart even though the loss is rare

For any bounded measurable angular test $b$ of norm at most one, its Poisson extension from infinity has constant term $\langle b\rangle$, and differs from that constant by $O(\ell/|y|)$ when $|y|\ge1$. Apply the bounded harmonic martingale to $Y$ through the joint stop and the auxiliary completion. Thus, in total variation, the law of the angle from $Y_n$ differs from uniform by $O(\ell/|Y_n|)$. On $D^c$ subtract the completed **subprobability** law at $Y_*$, with error bounded by the conditional mean of $C\ell/|Y_*|$ there. After averaging, both errors are $O(m^{-c})$ by NFA28-gap through the square-root height and domination of the later surviving list. This gives
\[
 \mathbb E_*\left\|
    \mathbb P_*(D,\zeta\in\cdot\mid\mathcal F)
                       -\mathbb P_*(D\mid\mathcal F)\,d\theta/(2\pi)
             \right\|_{\rm TV}=O(m^{-c}).                            \tag{6}
\]
It is uniform even for tests selected by the past. Division by $\mathbb P_*(D)$ still gives a power error. This argument does not assert independence of $\zeta$ from the other coordinate at the joint stop.

## 3. Separation at the price of the new high event

The probability that $|X_*|\ge m^{1/100}/2$ is $o(\alpha/v)$ by (4),(5) and $g(x)\ge\log^+(|x|/\ell)$. We also show
\[
          \mathbb P_*(|X_*-Y_*|<\ell m^{-1/2000})=o(\alpha/v).         \tag{7}
\]
Use the subharmonic function on the edge
\[
                  Q(X,Y)=s+\log|Y-X|-g(X)-g(Y).
\]
It has the universal upper bound $s+\log(2\ell)=O(1)$ since $|x|\le\ell e^{g(x)}$. Both Green terms are harmonic up to first contact. Localization and reverse Fatou (with lower truncation first) give $\mathbb E_* Q(X_*,Y_*)\ge\mathbb E_* Q(X_n,Y_n)$. The latter is $\ge-o(\alpha)$ by (5), the expansion at $Y_n$ and the power-small expected error from $|Y_n|^{-1}$. On $D^c$ the expected positive part at the stop is power-small by the expansion at $Y_*$, the fact $|X_*|\le\ell$ there and the later high-list bound. On $D$ the upper bound costs $O(1/v)=o(\alpha)$. Thus the expected negative part is $o(\alpha)$, and on the event in (7) the negative part is at least $v/2000-O(1)$. This proves (7) without estimating unbounded excursions of $\log^+|X|$ in expectation.

## 4. Bring the new label back to the actual pair

Use the fixed-test version of N183 in NHJ27-synced. The power-small angular errors stay power-small here. For $Y$ use the bounded angular density from $|Y_n|>1$ in the later disk. For $X$ extend the motion from the original start to its own $m$ contact. The high count at $n$ is the density before normalization. The excess over one has power-small expectation by NFA28-gap, so the $X$ bad cells and the martingale maximal bounds still cost a power after division by $\alpha_n$. The bent paths and rectangle estimates depend on the two endpoint parameters, not on a prescribed start. For a visited interior bad box use the maximal bound for the conditional probability of exiting in the indicated angular set, as in N183. On $D$ both large-end alternatives and near-coincidence cost $o(\alpha/v)$ by §3. We get the depth, $J$ and squared-anchor estimates on the actual edge.

By (6), (1) and NDT28-phase, $D$ with a new good high in the stated bank window at the **completed** $Y$-contact has probability $(w\log L+o(1))\alpha/v$. Use the high law after its $o(\alpha)$ deletions and the power-small excess count. The earlier window variant follows by inserting its indicator in (6) and using (1). Any $o(1)$-probability error of the earlier normalized high law can be discarded too: it costs $o(1/v)$ intersected with $D$ by (1), hence $o(\alpha/v)$ after requiring the later angular window by (6).

To recover the later label at the joint stop the required error is $o(\alpha/v)$, not just $o(\alpha)$. On the histories in $D$ outside the above exclusions, $Y$ if not already terminal has a weighted short-test total of modulus $\ge(1-O(m^{-c}))e^m$ with the test point, sign and mark chosen at that stop. Normalize by $e^m$ and continue the bounded analytic martingale to contact or return to disk radius $1/2$. Its mean square displacement is $O(m^{-c})$ by the unit bound. Except at power-small cost, it stays within $o(1)$ of the starting value with a power error, and cannot return to that radius by NDT28-area (1). Its log deficit stays below 1.

For (3) of NDT28-area along this **last** $Y$ motion use the same bad angular set of measure $o(D_m/v)$ as there. Any required box in §4 there without a good angle has a fixed lower bound on the conditional exit probability into the bad set. Apply the martingale maximal inequality **from the joint stop on $D$**. The cost intersected with $D$ is at most a constant times $\mathbb P_*(D,\zeta\text{ bad})=o(\alpha/v)$ by (6), including the terminal deletion. There is no dependence on future data in the selection of $D$ at that stop.

Apply the Rouché argument of NDT28-phase (4) from the contact back along this segment. On both marks the scalar square difference, divided by the square of the large terminal anchor, is $e^{\sigma ik(t-C_{\rm end})}-1+o(1)$ in a fixed disk about the high terminal height $C_{\rm end}$. The sign is the sign of the window as the opposite anchor is small at contact. Its simple root continues on the actual marked joint curve with displacement $o(1)$. At the joint stop the opposite scattered anchor is $o(e^m)$ too, by the two-sign profile estimate compared to the actual opposite plane at the recovered high height. Comparison of both squares along the original edge gives (3) and the assertions at $X_*$. If $Y$ contacts first no last motion is needed. The new height is comparable with $m$, while $|X_*|\le (1+o(1))\ell$.

Thus growth can pass from a height over one endpoint to a height over the other on the same evolving edge. The first height itself has become the small middle vertex. We have neither a simultaneous high at $X_*$ nor a low chain between two high ends at one parameter value. The actual prescribed plane enters the inverse-depth estimate and the Rouché calculation. A mixed-wall input changes both.
