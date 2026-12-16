# NUP52-07. Full jet uniqueness on shortest directed returns of any finite length

Use NUP52-06. For every shortest forward return and every slot $w_j$ on it, take the actual angular germ over $u=w_0$ on the caps of N392–394. For fixed $C_0,L>0$ there are real-symmetric holomorphic $T_r$ on $|u|<4C_0r$, $|T_r|\le C r$, such that
\[
  |w_j(u)-T_r(u)|\le\delta_L(r)
       \quad(|u|\le C_0 r,\ \Im u\ge r^4),\qquad
         \delta_L(r)=\exp\{-L/(r\log(1/r))\}.                       \tag{1}
\]
The corresponding real Taylor jets determine the actual holomorphic determination. The conclusion includes arbitrary shortest length and does not require a priori isolation over the **last** slot. There is also a deterministic estimate for the occurrence of the whole marked tuple: the missing length conclusion of NUP52-05 holds now over the **first** slot too.

## 1. A trial from the input

Fix a large constant $D$ and start on the canonical graph at $u=i r$ (also at any prescribed canonical $z$, $|z|\le C_0 r$, $\Im z\ge r^4$). Stop at $|u|=D r$, simultaneous true death, fixed small state departure, or any angular modulus reaching $Kr$. Use fixed enlarged initial graphs of N392 and N394 first, with $K$ chosen larger than four times the maximum of $|w_i|/r$ on $|u|\le Dr$, $\Im u\ge r^5$. This maximum is bounded independently of $r$ by the real jets there. Include a starting strict margin at each angle. Take the regular state neighborhood and $\kappa$ of NUP52-06 for the chosen $K$ and $B=1$, further shrinking for N369. Throughout the trial, until the actual stops,
\[
                       s_i\le s_m\le \kappa^{-1}s_0+\delta_1(r).
                                                                    \tag{2}
\]
All states are accessible by the continuation used. The fixed state departure costs at most $\delta_A(r)$ for every fixed $A$ eventually, by NUP52-04 and the $o(r)$ area of each of the angular caps. The marks and independent evaluations are included here.

An angular departure cannot occur while $\Im u\ge r^5$. In that region the **entire sibling tree** in N392 at the initial input specifies separated roots. At an ordinary point still in the angular and state buffers, each successive slot must be the canonical one by the disjoint sibling limits and the physical active equations. Indeed the first root is in its own prescribed terminal neighborhood and the complete degree list has exactly one root there. Iterate with this known root as input. This remains true upon returning to this region after any excursion below it, without assuming trivial monodromy below it. If necessary take the caps of N392 with increased fixed width so that the closed upper trial region is inside them.

Put $b=r^5$. Consider the successive excursions starting when $\Im u$ first reaches $b$ and ending when it reaches $2b$ or the motion stops; after a return to $2b$ restart at the next hit of $b$. The expected number of excursions so defined is at most 2 by the one-dimensional upper half-plane gambler's ruin probability from $b$ to $2b$ before zero. Any angular departure must occur in such an excursion. At its start $|w_i|\le Kr/4$ by the preceding paragraph. Throughout the excursion $\Im w_i\le C b$ by (2). Thus the conditional cost of a departure there is at most $C e^{-c r/b}$ by the strip crossing estimate for the individual angular clocks. This argument only counts excursions from the first $b$ level, not all visits to one line. We conclude that all exceptions other than the input side $|u|=D r$ have probability $\le\delta_A(r)$ for every fixed $A$ eventually. At true death all slots die by N369.

From $ir$, the real exit density before the input side on $[-2r,2r]$ is at least $c/r$ for large fixed $D$. Therefore the claimed missing length bound over $u$ follows by the same completion and shortening-invariant tests as in NUP52-05. This step requires the genuine pre-existing marks at both ends, not arbitrary new labels.

## 2. Real analytic approximation

Increase $C_0$ to at least 2 if necessary. At this typical input, N382 §1 gives a fixed set $E$ of density one at zero on which the terminal tuple in the chosen rational neighborhoods is unique over its input angle. Shrink the fixed angular and state buffers accordingly. Use the stopping formula of N382 §2 from each of the starts in §1 with $v=w_j$, $f=1,v$. Thus at a start $u=z=a+is$ the real-symmetric analytic functions
\[
  A_{f,z}(t)=s\Re f(z)+(t-a)\Im f(z)
              +(t-z)(t-\bar z)\,S_{f,z}^{\#}(t)
\]
satisfy $A_{1,z}(z)=s$, $A_{v,z}(z)=s v(z)$, and, on $E\cap[-r,r]$ outside a real set of length $O(\delta_A(r)^{1/4})$,
\[
           |A_{v,z}(t)-V(t) A_{1,z}(t)|\le C\sqrt{\delta_A(r)}.    \tag{3}
\]
Here $V$ is the true terminal $v$ on $E$, bounded on its chosen angular arc. Formula (3) is the stopped Cauchy transform identity of N382, including the exceptional measure estimate there. The null comparisons allow its use for each fixed start. The real exceptional set need not be uniform in $z$. The regular side contributions have $|S_{1,z}^\#|\le C/(Dr)$ and $|S_{v,z}^\#|\le CK/D$ on $|t|<Dr/2$. Bounds hold with constants independent of large fixed $D$ apart from the displayed $K$.

At the reference start $i r$ the side probability is $\le C/D$ by half-plane comparison, so its two side bounds gain another factor $C/D$. For $D$ sufficiently large relative to $C_0$, $|A_{1,ir}-r|\le r/2$ on $|t|<Dr/100$ (reduce $1/100$ by an absolute factor if necessary). Consequently
\[
                         T_r=A_{v,ir}/A_{1,ir}
\]
is real symmetric and $O_D(r)$ there. By (3), $T_r$ differs from $V$ by $O(r^{-1}\sqrt{\delta_A})$ on the reference good real set. For any other specified start, the holomorphic $A_{v,z}-T_r A_{1,z}$ is thus at most $C_D r^{-1}\sqrt{\delta_A}$ on a common subset of $[-r,r]$ of length at least $r$, and is bounded uniformly on $|t|<Dr/200$.

Here the interpolation cost at proportional radii must retain a constant fraction of the exponent. Choose $p$ points of mutual separation $r/(4p)$ on that set by successive deletion, ordering them increasingly. The Lagrange sum for $|t|\le 4C_0 r$ costs at most $(C C_0)^p$ times the error, since the $l$-th denominator is at least $(r/(4p))^{p-1}(l-1)!(p-l)!$. The Cauchy remainder on a circle of radius $Dr/300$ costs at most $C_D (C C_0/D)^p$. Choose $D$ large first, $p$ comparable to a sufficiently small constant times $A/(r\log(1/r))$, then $A$ large in terms of $L,C_0$. Each error is at most $\delta_{2L}(r)$ after increasing constants. Evaluate at $z$ and divide by $s\ge r^4$ to obtain (1).

## 3. Angular uniqueness

At dyadic $r_n=2^{-n}$ the approximants at consecutive scales differ by at most $C\delta_{cL}(r_n)$ throughout $|u|\le c_1 r_n$ for fixed small $c_1>0$, by comparison on a fixed scaled disk in the upper half and three circles as in NUP52-03. Fixed-order coefficient convergence follows by Cauchy and telescoping, and the limiting coefficients are the genuine jets by (1) along the vertical radius. For completeness, if two such germs have equal jets, their difference $F$ satisfies
\[
               |F(u)|\le C e^{-c/(|u|\log(1/|u|))}
                   \quad(\Im u\ge |u|^3,\ |u|\text{ small}).        \tag{4}
\]
To check this, use their difference approximants and telescope to $r_{n_*}$ a sufficiently large fixed multiple of $|u|$ as in NUP52-03. The scale ratios to $|u|$ can be kept in a fixed dyadic interval and $\Im u\ge |u|^3$ ensures (1) at the last scale. The initial analytic term contributes at most $C(C'|u|)^N$ to an $N$-term Taylor remainder. Differences through the telescope and their remaining formal jet tails have total bound
\[
            C\sum_{n\ge n_0} e^{-c2^n/n}
                                   (C' 2^n |u|)^N
\]
by the same geometric estimates as NUP52-03 §2. The residual approximation error has the required exponential size separately. Choose $N=\lfloor c_2 2^{n_*}/n_*\rfloor$ with small fixed $c_2>0$. For $n\le n_*-C_3$ the parenthesis is $\le1/2$ with $C_3$ fixed large. For $n\ge n_*-C_3$ its positive log is at most $C_4(1+(n-n_*)_+)$, and $2^n/n$ divided by $2^{n_*}/n_*$ dominates this factor up to a fixed constant. Hence half the exponential absorbs all growth in this range, proving (4) when the jets cancel.

The germs in (4) are actual holomorphic functions on the region used, by agreement of the N392–394 charts. Substitute $z=-1/u$ on $\Im z>T$ for sufficiently large $T$. There $|F(-1/z)|\le C\exp(-c |z|/\log|z|)$. The negative log on any horizontal line in this half-plane has infinite Poisson integral from every point above it since $\int^\infty dt/(t\log t)=\infty$. Disk Jensen and Fatou as in NUP52-03 force vanishing. Thus an equality to infinite order along the marked angular determinations would be a true germ identity.

This estimate proves neither that different returns have equal jets nor that an arbitrary additional unmarked step has comparable height. For the latter, an actual earlier dying block can remove the tilted mass needed in NUP52-06.
