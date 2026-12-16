# N315. Large logarithmic physical depths at a high pair are impossible

Use N313 and its norm, with $d=2$. There is no sequence of ordinary points satisfying
\[
 \begin{gathered}
       S\to\infty,\quad 1/S\le\eta\to0,\qquad
       \log(2+{\cal N}_\eta)\le h S,\qquad b/\log S\to\infty ,\\
       c S\le |q_j|\le C S,\quad |\Re q_j|\le S,\qquad
                             |q_1-q_2|=o(S),                       \tag{1}
 \end{gathered}
\]
for fixed $c,C>0$. Here $a$ is the low physical position, $b=-\log\mathrm{dist}(a,L_{\rm miss})$. The argument uses successive **choices of ordinary points** from stopped laws, not stationarity, an infinite conditioning, or an assumption of a path of equal real scatterers. It is useful that the whole fixed experiment is unchanged under every choice.

## 1. Differential at a physical point

On the ordered pair, primes in this note are in $a$. Use $\Delta=q_1-q_2$, and the linear expressions
\[
       T_\sigma=\Delta\left[\Delta'+
           \frac{1}{2\sigma h}\left(
                    \frac{q_1'-1}{q_1-a}-\frac{q_2'-1}{q_2-a}\right)\right],
            \qquad u_\sigma=\log^+|T_\sigma| .
                                                                    \tag{2}
\]
These are the two-root linear expressions of NCY43-14 in a physical coordinate. They are symmetric and holomorphic through branching wherever the two values stay high, since $\Delta\Delta'$ is a derivative of the discriminant divided by two and the other term has a symmetric polynomial numerator in the two roots and their first derivatives after clearing denominators. Explicitly, with $M=(q_1+q_2)/2$ its numerator equals $(M-a)\Delta\Delta'-(M'-1)\Delta^2$ and denominator is $(q_1-a)(q_2-a)$. Thus $u_\sigma$ is subharmonic. On any fixed scaled high band
\[
                             u_\sigma\le b+C'\log S.                \tag{3}
\]
Indeed $a$ is in a shrinking physical collar. The half-distance disk is inside that collar with buffer (use a slightly larger fixed collar for this). The harmonic sum of the two nonnegative heights of the opposite disk values is $2\log S+O(1)$ at the center and at most three times this on the half disk. Both physical heights therefore have moduli bounded by a fixed power of $S$ there, by the pole of the inverse disk map. Cauchy on the symmetric coefficients gives (3), with the center denominators bounded below. If the separation is at least a fixed constant at the point then $|q_j'|\le S^{C'} e^b$ as well, by differentiating the quadratic. The argument also shows (3) with a constant depending only on band constants when $b$ varies along a path. The complete degree two is used to control the symmetric coefficients by that harmonic sum.

Suppose a motion starts at depth $b_0$ with $b_0/\log S\to\infty$ and $b_0=o(S)$. At a successful signed cap as in N313, with fixed margin over the starting log price and with $b\le 1.30 b_0$, one has
\[
                         u_\sigma\le .40 b_0                       \tag{4}
\]
for large $S$, outside events of probability tending to zero. To verify, the cap positions have fixed separation by (5) of N313, and all along the segment between them the actual $Z=Z_{\sigma h}$ has magnitude comparable with the winning plane times $\sqrt S$. There $|L|=|Z_t/Z|\le e^{-.94 b_0}$ by (3) of N313. This is a segment in the signed half-plane with distance $\gtrsim S$ to the low region. Put $D=Z_a/Z$, with partials at fixed test. Then $D_t=V-LD$ exactly. At a root the derivative of (5) of N303 gives
\[
 D(q_j)+L(q_j)q_j'=\sigma h(q_j'+1)+
       \frac{q_j'-1}{2(q_j-a)}+
                         O(e^{-c' S}(1+|q_j'|)).
\]
Indeed the sine correction and its first derivatives are subexponential by the true entire bounds and Cauchy. Thus on the segment $|D|\le C S^{C'}e^{1.30 b_0}$ by the linear equation and $|q_j'|\le S^{C'}e^b$. Consequently
\[
        |D(q_1)-D(q_2)|+\sum |L(q_j)q_j'|
                       \le S^{C''}(1+e^{.36 b_0}).
\]
Subtracting the two displayed root identities and multiplying by $\Delta$ proves (4). The moving correction terms are retained here even though only a logarithmic bound is required.

## 2. Produce an interior probe

For iteration allow fixed constants $c_*,C_*$ in (1), to be specified shortly, and relax the last condition to $|\Delta|\le 10^{-3}S$. The same norm and real bounds are kept. Consider any sequence of these starts with $b/\log S\to\infty$. By N313 we may take $b=o(S)$. We show that ordinary probe points can be chosen with
\[
 \begin{split}
 b_0&\ge .97 b,\quad b_0=o(S),\qquad
 \log(2+{\cal N}_\eta)\le 1.025 h S,\\
 |\Re q_j|&\le .01S,\quad S\le|q_j|\le2S,\qquad
                  \max_\sigma u_\sigma\ge .96 b_0 .                 \tag{5}
 \end{split}
\]
During this construction we also retain
\[
       |\Im(\Delta-\Delta_{\rm initial})|=o(S),\qquad
                              |\Re\Delta|=o(S).                     \tag{6}
\]
All probabilistic $o(1)$ controls below can be imposed on the selected outcomes by choosing tolerances decreasing sufficiently slowly. We give the argument on convergent subsequences of the scaled initial positions. These suffice since a failure subsequence could also be so restricted.

First reach a real line at $\pm 1.01 S$ with both roots in fixed enlarged bands, on a successful outcome of N313. This is possible with probability bounded below by the strip argument. Use (2),(3),(5) there and (5) of N311, giving fixed separation, norm log $\le1.011 h S$, (6) and $b_1\ge .99 b-o(1)$. The selected new depth is again $o(S)$ by N313 after enlarging scale by a fixed factor. One may take ordinary starts off critical and multiple-root points throughout.

From that point, in the first high clock divided by $S^2$, send $q_1/S$ to a small disk about $1.5i$ and keep it there on a fixed positive time interval, say $[1,2]$. Use an ordinary Brownian tube, with a curve keeping $|\Re q_1|<1.015S$ and avoiding both 0 and the negative of the limiting imaginary offset of the second root. This is possible in the open strip since only two points are excluded and the starts have margins for large $S$. Choose the disk and tube small enough for the two modulus and real conditions in (5) on the final interval. The tube has strictly positive limiting lower probability. By N311 (5), after enlarging the radial band and using margins, the pair can be followed throughout with (6), $|\Re q_j|<1.016 S$ and no radial exit. Formula (3) of N313 then gives the norm bound in (5). Apply (2) of N313 on this segment, so $|a-a_1|\le e^{-.99 b_1}$ and $b_0\ge .99b_1-o(1)$ at the probe.

Pick the observation time uniformly in $[1,2]$ in the indicated clock. Except on a set of probability tending to zero,
\[
                        |\Delta|\ge e^{-.002 b_1},
               \qquad |dq_1/da|\ge S e^{.98 b_1}.                   \tag{7}
\]
For the separation, stop $\log|\Delta|$ at the small threshold or earlier band and time limits. Its initial value is bounded below by fixed separation, the upper bound is $O(\log S)$, so the hitting probability is $O(\log S/b_1)$ by subharmonicity. For the derivative bound in fact we can use $b_0$ at observation in place of $b_1$ in the second estimate, at cost tending to zero on $b_0\le S$. Indeed write $r(a)=\mathrm{dist}(a,L_{\rm miss})$. For each large integer $m$ the expected physical planar clock spent in $e^{-m-1}<r(a)\le e^{-m}$ before killing is $\le C e^{-2m}$. After first entry run until death or leaving a ball of radius $10 e^{-m}$ centered at entry. The mean cost is at most the disk exit cost and the chance of death is uniformly positive by the connected set crossing and circular loop test. After any subsequent re-entry repeat this argument. The mean number of passages is thus uniformly bounded. Earlier stopping only lowers costs. These statements hold for the physical Brownian low projection by conformal change of time. At the times of the failed derivative test with $b(u)$ in this range,
\[
    S^{-2}d\langle q_1\rangle
              \le e^{1.96(m+1)}d\langle a\rangle .
\]
Summing gives a bound tending to zero on total expected rescaled high time at failures for $b(u)\ge .98 b_1$. One can even sum to infinity. By the randomized observation this proves the required bound at the present depth. Any prescribed fixed loss could replace $.02$ here. Finally $b_0=o(S)$ at the selected probe by N313 as above.

To infer the lower bound in (5), either $|\Delta'|$ is at least a sufficiently small fixed multiple of $|(q_1'-1)\Delta|/S$, or the logarithmic derivative difference has modulus $\gtrsim |(q_1'-1)\Delta|/S^2$ by writing it as $\Delta'/(q_2-a)-(q_1'-1)\Delta/[(q_1-a)(q_2-a)]$. Thus the larger $|T_\sigma|$ is at least $c |\Delta|^2 |q_1'-1|/S^2$. By (7) with the improved derivative this gives (5). All quantities in (7) at the chosen point are ordinary. No area assertion over a fixed exceptional limiting angle was used.

## 3. The depth increases faster than the required height scale

Start at the selected probe. Stop at first hit by either coordinate of the two real lines $\pm 1.05 S$, at first time $b(u)=1.30 b_0$, or at the two auxiliary radial exits. Choose the radial bounds $l S,L S$ to make the radial error at most $.01$ for this new motion. The constants depend only on the fixed central ranges in (5), **not** on $c_*,C_*$. Without the depth stop, each signed outcome has probability at least $.47$ for $S$ large by the real strip exit formula and N311 (5). For this statement one can use auxiliary real barriers in N311 larger than $1.05 S$. The small difference of the two real parts is controlled even when the initial imaginary displacement is nonzero. The line estimates (4) apply with these margins.

Take $\sigma$ for which $u_\sigma$ initially is at least $.96b_0$. If the depth stop has probability below $.03$, the successful $\sigma$ exit has probability at least $.42$ for large $S$. On it $u_\sigma\le .40 b_0$, and on the whole stopped domain $u_\sigma\le 1.30 b_0+O(\log S)$ by (3). Subharmonic sampling in that case would imply
\[
                .96\le .42\cdot .40+.58\cdot1.30+o(1)=.922+o(1).
\]
This is impossible. The stop therefore has probability at least $.03$ for large $S$. The sampled function is bounded above on the domain at the finite scale in question, so compact-prefix sampling and bounded convergence are sufficient. In particular select a point of this depth stop also satisfying the norm bound from (3) of N313 and (6) with the original start. The latter follows by taking the finitely many stages successively and using the estimates in probability at each, restricting to events with positive limiting lower probability. The position may be taken off exceptional analytic loci, or moved arbitrarily little for strict margins.

Set $S'=1.10 S$, preserving $\eta$. The selected state has
\[
  b'\ge 1.23 b,\qquad |\Re q_j^{\rm new}|\le S',\quad
  l S\le |q_j^{\rm new}|\le L S,\quad
  |q_1^{\rm new}-q_2^{\rm new}|\le10^{-3} S',\qquad
  \log(2+{\cal N}_\eta')\le h S' ,
\]
where the superscript denotes the new positions, not derivatives. The separation upper bound uses the factor $1.10$ and (6). Take $c_*<l/1.10,\ C_*>L$ also containing the original ranges. The earlier auxiliary bands in §2 and those used for N311 (5) can be enlarged independently. This avoids a deterioration of the permitted starting band during iteration.

## 4. Quantifiers of the iteration

If (1) held, the argument proves existence of the stated step for every sufficiently late member of **any** sequence with the relaxed conditions of §2. This follows by applying the argument to a supposed infinite failure subsequence, after further subselection for convergences in §2. For each original member consider all finite descendants satisfying the displayed step bounds with these same $c_*,C_*$. Uniformly over descendants, $S$ is no smaller than originally, $\eta$ is unchanged, $\eta\ge 1/S$ persists, and $b/\log S$ stays at least its original value for large $S$. Thus if infinitely many original members had any descendant without a step, picking one for each would contradict the just-proved sequential property. Consequently from sufficiently late original members steps can be repeated up to the first time $b\ge S$, which occurs in finitely many steps since $1.23>1.10$. The resulting sequence contradicts N313 (the last conclusion of that note does not need a small initial imaginary difference). This proves the assertion.

In particular no positive lower bound on the probability of an infinite sequence of choices is used. The unresolved question for this method is forcing the large logarithmic depth in (1) from a positive-order record when the initial physical position may be much farther from the continuum.
