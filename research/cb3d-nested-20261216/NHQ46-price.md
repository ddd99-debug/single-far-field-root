# NHQ46-05. The isolated high graph at a power peak either pays the physical travel scale or carries one exact exponential germ

Use the pressure peaks of NHQ46-02, retaining a high root $q$. One may center at the actual peak angle (depending on the peak), or on any radius within angular distance $O(e^{-s})$, for example a fixed atom in NHQ46-03. In the latter notation the peak has parameter $w_s=1+i b_s$, with $b_s$ bounded; take $w_s\to w_*$. Put
\[
 x(v)=\psi(\xi e^{-e^{-v}}),\qquad
 p(v)=|dx(v)/dv|,\qquad
 D_s=\int_{s_0}^s \frac{p(v)}{(1+s-v)^2}\,dv .
\]
Use the shifted normalization $f$ of NHQ46-02, $\|f(w_*)\|=1$. Along any subsequence with
\[
                           |q(w_s)|D_s\to0,                          \tag{1}
\]
one has $T D_s\to0$, and exactly one limiting component of $f$ is nonzero. On a further subsequence with fixed surviving sign $h=\pm k/2$, on every compact subset of $\Re w>0$,
\[
 \begin{split}
      f_{-h}&\equiv0,\qquad f_h(w)\ne0,\\
      h\Re q(w_s)&=\log U-\tfrac12\log|q(w_s)|+O(1),\\
      q(w)-q(w_s)&\longrightarrow
          h^{-1}\log\frac{f_h(w)}{f_h(w_*)},                        \tag{2}
 \end{split}
\]
where the holomorphic logarithm vanishes at $w_*$. In particular the last difference is bounded on such windows even at a very large imaginary height.

## Proof

The density $p(v)$ is comparable to the physical distance to $L$ by the uniform radial Koebe bounds. It varies by bounded factors on every bounded interval of levels. Thus $D_s\ge c(1+s)^{-2}$ using the first fixed interval, and for every bounded window in $w$ away from the parameter boundary, the radial path to $x_t(w)=\psi(\xi e^{-e^{-s}w})$ satisfies up to its endpoint $s'=s-\log\Re w$
\[
 p_w(v)\le C D_s(1+|s-v|)^2,\qquad
 \int_v^{s'}p_w(u)du\le C D_s(1+|s-v|)^2.                             \tag{3}
\]
Indeed the angular change of the ray is $O(e^{-s})$, so at each level through $s+O(1)$ the centers are at bounded chart hyperbolic distance. The first bound follows by comparing unit intervals, the second directly from the weights in $D_s$, extending to the slightly later levels by distortion.

Use (2) of NHQ46-01 with actual speed $p_w$ in place of $C L$. For $R=1+|q(w)|$ and $R D_s=o(1)$, the initial term is $e^{o(T)}=o(U)$, since $D_s\gtrsim T^{-2}$. The relative integral costs at most
\[
 C R D_s\int_{s_0}^{s'}(1+|s-v|)^2
       \exp\big(C\sqrt{R D_s}(1+|s-v|)-\alpha(s-v)\big)\,dv=o(1)
\]
by (1),(4) of NHQ46-02. Initially apply this at $w_s$. The prescribed sine also costs $e^{o(T)}$. Since one anchored component has normalized modulus tending to one, NNT42 (1) forces the second line of (2), after taking a subsequence in the sign. In particular $|q(w_s)|\gtrsim T$, hence $T D_s\to0$.

On each fixed compact window the oscillation of the analytic sum of all roots is $O(T)$ by NHQ46-01. All other members are low by NHQ46-02, so (1) holds there uniformly and both estimates above apply. Thus the squares of
\[
        U^{-1}\sqrt{q(w)-x_t(w)}\exp\big(\pm h(q(w)+x_t(w))\big)
\]
tend locally uniformly to the respective squares of the two components of $f$. Squaring removes the common choice of sign, and the cosine on the remote circle was used on coherent determinations before this comparison. The product of the two squared quantities tends to zero since $|q|\le C T^2$ and $U$ grows exponentially in $T$. The surviving limit is nowhere zero by Hurwitz, the other is zero. The logarithmic derivative of the surviving square now gives
\[
    \big(2h+(q-x_t)^{-1}\big)q'
       +\big(2h-(q-x_t)^{-1}\big)x_t'
                           \longrightarrow 2f_h'/f_h .
\]
Here $|q|\to\infty$ locally uniformly and $x_t'=o(1)$ by Koebe. Integration in the simply connected half-plane proves (2).

## Consequences on the physical axis

At a fixed axial direction $\xi$ the high label at positive real $w$ is purely imaginary in the signed convention of NNT42. Indeed the genuine pair and the retained components are invariant under axial conjugation, so $q\mapsto-\bar q$ preserves the active list there. Only one label is unbounded. Thus (2) is impossible by its last two lines. On every such sequence of peaks within $O(e^{-s})$ of this radius which retain a high graph one necessarily has, for some fixed $c>0$,
\[
                    c/D_s\le |q(w_s)|\le C T^2 .                    \tag{4}
\]
This gives a quadratic lower bound as well if the physical axial ray has straight clearance in the sense of N327. Indeed $p(v)$ is then comparable to the remaining physical distance on that ray, so the latter decays exponentially by its differential inequality. Consequently $D_s\asymp s^{-2}$.

Even without clearance, on a fixed axial radius $p$ is integrable at infinity by monotonicity and finite axial length. Thus the sum of the unit-interval maxima of $D_s$ is finite, by (3) or by summing the tails of its weights. On $[c_0T,T]$ all but $o(T)$ unit intervals therefore have $T D_s=o(1)$ in the usual selection sense (choose a threshold tending sufficiently slowly to zero). At pressure peaks in those intervals within $O(e^{-s})$ of this radius, every high graph has $|q(w_s)|/T\to\infty$ by (4). This conclusion applies to a positive fraction of intervals **if** such axial peaks carrying a high graph occupy a positive fraction in the first place. Comparable angular approach to the axis and such frequency of approach have not been deduced from mere physical coalescence.

The argument explicitly uses the two prescribed exponents and the sublinear true sine cost. A second incident wave with linear exponential type need not isolate one reciprocal pair of leading terms. Neither case of (1) versus (4) has been promoted to an exclusion of ordinary large heights.
