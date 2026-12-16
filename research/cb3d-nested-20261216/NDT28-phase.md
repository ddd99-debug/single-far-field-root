# NDT28. Unit accuracy of the huge root and the pure phase at the common graph stop

Use NDT28-area with the same fixed short tests, $b$ a primary projection. In the axial puncture setting take the entire reduced symmetric joint union used in NMA26-price with the unbounded-slope growth of N119. Write
\[
 C_\sigma(b)=\sqrt{1-b}\,s_\sigma(1,b),\qquad
 G_\sigma(t,b)=\sqrt{t-b}\,s_\sigma(t,b)
\]
on compatible actual determinations, $s_\sigma$ the scattered term of the true total for $\exp(\sigma ik(t+b)/2)$. Quantities at fixed $t=1$ are on either mark; their squares differ by $O(1+e^n)$ wherever $J(b)\le e^n$ in the small disk, by boundedness of the even regular remainder (N171 and NMA26-reciprocal). Denote by $f_n,\alpha_n$ the mean log and count above 1 of NMA26-price.

## 1. All the high mass at selected contacts

Take the levels of NDT28-area and its good angular sets. Then
\[
        \alpha_n\sim f_n/\log n,\qquad \alpha_n\le 1+o(1).
\]
Up to expected count $o(\alpha_n)$ every label $a$ with $|a|>1$ is a **unique** such label over its contact $b$, with the following estimates for a sign $\sigma$:
\[
 \begin{split}
          &|C_\sigma(b)|=(1+o(1))e^n,\qquad
                     C_{-\sigma}(b)=o(e^n),\\
          &\frac{k|\Im a|}2=n-\frac12\log|a|+o(1),
                  \qquad -\sigma\Im a>0,\\
          &(a-b)e^{\sigma ik(a+b)}=C_\sigma(b)^2+o(e^{2n}).
 \end{split}                                                        \tag{1}
\]
Here the exponent and logarithm are unscaled. The distribution of $a/n$ under the normalized counting law above 1 converges to the two strip banks of NHJ27-lines. In particular every fixed open window of either bank occurs with probability at least $c f_n/\log n$ for sufficiently large chosen levels.

We give details of the count transfer since NDT28-area deletes a set in harmonic measure, not in label count. Set $S=\{|b|\text{ at a deleted angle}\}$, understood on the angle space. From (6)–(7) of NPA27-product with fixed $2q<1$, for any fixed $M$,
\[
 \int_S\sum_{1<|a|\le Mn}\log |a|\,d\omega_n
 \le C_M\log n\ \omega_n(S)
       +C_q\left(1+\int\log(1+A_n)\,d\omega_n\right)
 =o(f_n).
\]
The largest label within that range costs at most $\log(Mn)$ if it is also the absolute largest. All others are covered by the product estimate; if the absolute largest is above $Mn$, all the labels tested are already covered. The $A_n$ are the angular radial derivative energies of NPA27, with bounded means. We used $f_n/D_n\to\infty$ from NMA26. The expected count in $1<|a|\le n^{1/4}$ is $o(\alpha_n)$ by NMA26-price, since $\alpha_n\asymp f_n/\log n$. Divide the displayed bound by $\frac14\log n$ for the remaining range. Finally the upper count tail beyond $Mn$ is $\le C\alpha_n/M+o(\alpha_n)$ for each large fixed $M$, by the cone argument of NHJ27-clocks at $Mn/2$ and the difference of the log kernels. Its log excess above $Mn$ is $O(\alpha_n)+o(1)$ by NMA26-price. These bounds work at any sufficiently large level, using the estimates relating $f_n$ and $\alpha_n$ at that level. Let $M$ grow sufficiently slowly after the selection of $n$.

On the retained contacts, the maximizing test sign has $|C_\sigma|=(1+o(1))e^n$ by NDT28-area and boundedness of the plane on the short tests. A root with $1<|a|\le Mn$ has both exact values
\[
          G_\pm(a,b)=-\sqrt{a-b}\exp(\pm ik(a+b)/2).
\]
Applying NDT28-area to the maximizing sign gives (1) for that sign, since $\log M=o(n)$ and $b=o(1)$. Applying it to the other sign gives the small anchor. Also the price of N196 is $O(n)$ on the retained angles by NPA27-product (7) and the final length bound imposed in NDT28-area (one may impose $A_n\le n^2$ as well at a loss $O(n^{-2})$). N201 therefore permits at most one such label, counting multiplicity, and no other label above $Mn$. Every other label above 1 would also have to satisfy (1), proving uniqueness. These bounds prove the count assertions and the mean log equivalent, first at fixed $M$ and then as $M\to\infty$. The compactness, support and strip calculation of NHJ27-lines from its section “Green trace and its support” onward use just the bank support, count tightness, log tail and the physical ratio estimate, all of which hold on these levels. They give the stated bank law. In particular the high event dwarfs errors of probability $O(D_n/\log n)$.

## 2. The earlier joint stop has the **same** height to $o(1)$

Use any fixed finite connected marked diagram in NHJ27-synced with designated vertex $b$. As there, take a fixed ordinary starting chart, follow the same Brownian projection to the diagram's first $K_n$ stop $\tau$, and then continue $b$ alone to its own contact $\tau_b$. Marginals after this continuation have the disk Poisson law with bounded density comparable to 1. On the events in §1 with any fixed compact height window containing an open part of a bank, after discarding probability $o(\alpha_n)$, the designated vertex at $\tau$ already carries a genuine joint height $a_\tau$ with
\[
                      |a_\tau-a_{\tau_b}|=o(1).                    \tag{2}
\]
The sign and (1) apply there. At **every** other vertex $y$ of the diagram the same sign is maximal, its opposite has $C_{-\sigma}(y)=o(e^n)$, and
\[
       C_\sigma(y)^2=(-1)^{d(b,y)} C_\sigma(b)^2+o(e^{2n}).           \tag{3}
\]
Here $d$ denotes any fixed graph path length at the common stop.

Indeed the fixed-diagram estimates in the first part of NHJ27-synced use only the short tests, with angular and close or escape exceptions of probability $O(n^{-c})+O(D_n/\log n)=o(\alpha_n)$. In particular at $\tau$ the designated vertex has $|z|>1/2$, is either already a contact or interior with $h_n(z)\le C n^{-c}$, and a short-test value of weighted modulus at least $(1-Cn^{-c})e^n$ for some sign. If interior, stop its continuation also at disk radius $1/2$. Choose the short test, sign and mark measurably at $\tau$ to within $O(n^{-c})$ relative error, and continue its weighted **total** analytically. Divided by $e^n$ this is a bounded complex martingale of modulus $\le1$ by the definition of $J$, with terminal mean square displacement $\le C n^{-c}$ by its initial modulus. The maximal inequality gives uniform displacement $o(1)$ except on a set of probability $O(n^{-c'})$. In particular the extra inward disk-radius stop cannot occur there by (1) of NDT28-area. The path remains with $h_n\le1$. Subtracting the bounded plane at the short test and applying §4 of NDT28-area, all along the path the selected anchor $C_\sigma/e^n$ is constant to $o(1)$ on the chosen continuation. The sign at the actual high contact must be the same by (1). Squares are independent of the mark to the indicated accuracy. No passage through a diagonal pole is used for this test.

Write $a_*=a_{\tau_b}$ and fix a small $\rho>0$ with $k\rho<\pi$. For all times on this path and $|t-a_*|\le\rho$, (3) of NDT28-area and the preceding anchor control imply
\[
 \frac{(t-b)e^{\sigma ik(t+b)}-G_\sigma(t,b)^2}{C_\sigma(b_{\tau_b})^2}
                           =e^{\sigma ik(t-a_*)}-1+o(1)              \tag{4}
\]
on both determinations, uniformly. Indeed $|a_*|\asymp n$, $|b|=o(1)$ throughout, and the exact relation at $a_*$ normalizes the first term. Every joint zero must make the numerator zero, but we use no converse. The right side of (4) has no zeros on the boundary, and all its zeros in this disk are at distance $o(1)$ from $a_*$. The actual marked joint label at contact continues back along the path inside that disk. To see this, at the contact it is simple by (4) and Rouché on each determination (or N201), hence a local lift exists. Along a continuation, it cannot leave the disk by (4), and the compact normalization over a compact punctured part of the path gives a limiting marked lift at every finite stopping point. The simple zero in (4) on each determination gives the implicit graph there. The genuine joint equations persist on it by analytic continuation of the local incident curve, not merely at zeros of the scalar numerator. This gives (2). The projected path almost surely avoids the puncture. If the designated vertex already contacted first, (2) is immediate.

The anchored square relation at every edge from NHJ27-synced transfers unchanged to $C$ because the anchor plane is bounded and the common reversal from $\sqrt{b-1}$ to $\sqrt{1-b}$ changes both squares by the same sign. This proves (3) and the suppressed sign at every vertex. The same full scattered-profile estimate of §4 of NDT28-area holds at these vertices too by their marginal Brownian motions. In particular, should another such vertex $y$ carry a height $a_y$ with $1<|a_y|\le Mn$ for fixed $M$, the true heights at the common stop must satisfy
\[
              \frac{a_y}{a_\tau}\,
                   e^{\sigma ik(a_y-a_\tau)}
                           =(-1)^{d(b,y)}+o(1).                    \tag{5}
\]
The conclusion is independent of radial sign conventions. In deriving it the actual unit forcing enters (1) and (4). A different incident wave would contribute its own analytic terms at $|t|\asymp n$ and cannot be dropped; no contradiction for an actual mixed double wall follows here. At this point there is no existence assertion for the second height in (5).
