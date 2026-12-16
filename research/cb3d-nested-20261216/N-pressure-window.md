# N424. Normal windows at critical pressure records

Work in the one-sheet finite expanding alternative, with all the genuine estimates of NLS45-09. Use the disk coordinate and the same fixed remote anchor circle as in N353, and write $t_X=-\log|X|$. Put $p=14/3$. Assume the limsup of the short log pressure divided by $\log(1/t_X)$ at the rim exceeds $p$. The remote-circle price has the same excess in limsup, by the fixed compact transfer in N353 with the two factorials, adding the bounded physical plane and sine on short tests: on a radial leg up to depth parameter $s$ the extra log cost is $O(1+(1+\sqrt s)^{1/2})$, using the running anchor maximum through $s$. A strict excess for that running maximum implies the same excess along a sequence of actual radii.

There are records $X_j\to\mathbb T$, $r_j=t_{X_j}$, with a fixed signed entry of the weighted cosine selected after passage to a subsequence, and remote prices $U_j\to\infty$. The following properties hold:

* The selected entry at $X_j$ has magnitude $(1+o(1))U_j$ at **every** remote anchor. All entries at earlier radii of depth $t\ge r_j$, in the fixed outer collar, have anchor bound $U_j(r_j/t)^p$.
* At any sequence of low positions $X,Y$ tending to the rim with $t_X,t_Y\ge r_j$, use $Z(X,Y)$ below to mean the physical weighted cosine at $(\psi(X),\psi(Y))$. If
\[
              |X-Y|\ge c\max(t_X,t_Y),\quad c>0,                    \tag{1}
\]
then
\[
            |Z(X,Y)|\le C_c U_j[(r_j/t_X)^p+(r_j/t_Y)^p].          \tag{2}
\]
* At $X=X_j$ and $t_Y/r_j\to\infty$, $t_Y\to0$, the selected entry has
\[
                        \liminf |Z(X_j,Y)|/U_j\ge .83 .             \tag{3}
\]
* Every actual active output at $X_j$ except at most one is low and has depth ratio $t_Y/r_j$ bounded independently of $j$. For those with angular distance divided by the larger depth tending to infinity,
\[
        \limsup t_Y/r_j\le(1.17/.83)^{1/p}<1.08 .                  \tag{4}
\]
A sequence of the latter kind cannot also have both terminal physical distances to $L$ negligible compared with $|\psi(X_j)-\psi(Y)|$.

## 1. Selection and the remote positions

Use $s=\log(1/t_X)$, length density $L(s)$ of N353 (distinct from the omitted continuum $L$), and take $T_j\to\infty$ with running remote log price $\ge(p+\epsilon)T_j$. Use the N353 selection, now maximizing
\[
        \log(2+|Z|)-p s-M Q_j\int_{s_0}^s L(v)\,dv,\qquad
                                  Q_j=C_1\sqrt{1+T_j}.
\]
Take all remote anchors, both entries and $s\le T_j$. Here $C_1$ is fixed sufficiently large for the bound on all the actual output moduli except the largest by NLS45-09; $M$ is a sufficiently large fixed number. The integrated penalty is $o(T_j)$ since $\int L^2<\infty$ by splitting off a fixed beginning. Thus $\log U_j\ge\epsilon T_j/2$ for $U_j=2+|Z|$ at this maximum and $s_j=\log(1/r_j)\to\infty$. The record inequality through $s_j$ contains the extra factor $\exp(-M Q_j\int_s^{s_j}L)$ in the first assertion. On fixed remote tests the change of the winning entry divided by $U_j$ is $o(1)$ by the mixed equation, since the initial derivative costs $O(1)$ and $\int_{s_0}^{s_j}L(v)e^{-p(s_j-v)}\,dv\to0$ by square integrability.

Every actual output other than the largest escapes all compact sets in $D$ and cannot run to infinity. Indeed for a large exterior coordinate of modulus at most $Q_j$, N353 §2 bounds the difference of the selected entry from its winning remote value by
\[
     C\exp(C\sqrt{Q_j}+C Q_j(1+\int_{s_0}^{s_j}L))+
                           \frac{C}{M-C}U_j.
\]
Choose $M$ large. The first term is $e^{o(T_j)}$, and the required value at a genuine root is at most $e^{O(1+Q_j)}$ by the true plane and sine. Fixed compact sets are treated by propagation in the test variable on bounded paths, after starting the low leg late enough to give uniform clearance. The same estimate with the bounded path length uses a convolution against $L(v)e^{-p(s_j-v)}$ and bounded-coefficient Gronwall. More explicitly $\exp(C\int_v^{s_j} L)\le \exp(C'\sqrt{s_j-v})$ and the convolution tends to zero. The starting cost is $o(U_j)$. This proves the low assertion before estimating ratios.

## 2. Kernel bounds without angular separation

For ends (1) take the same fixed tiny opposite bends as in N420. Their disk paths are disjoint. In fact the radial gap or the increase of angular separation backwards gives separation $\ge c'\max(1-|Z_1|,1-|Z_2|)$ for moving parameters in a fixed outer collar, by (1). The proof is the N353 §3 separation argument, allowing an initial angular gap in place of the initial radial gap. In detail if the current depths are comparable and the sum of the two backward increments is at least a small fixed fraction of their larger value, their bends give the required angular gap. Otherwise the initial chord gap persists by the triangle inequality after choosing this fraction in terms of $c$. For earlier radii bounded below by the fixed remote radius there is also a positive separation from the opposite start by the bends and compactness. Thus the $|\gamma|$ bound of N420 (5) for either leg is at worst a constant depending on $c$, by (3) there, and the second bound $\Re(\log\theta)'\ge-2.3$ is unchanged in the outer collar.

On that collar $|\gamma|\le2.02$ except possibly when the running depth $1-|Z|$ belongs to $[C_0^{-1}v,C_0v]$, where $v$ is the opposite terminal depth $1-|Y|$ or $1-|X|$ and $C_0$ is a sufficiently large absolute constant. Outside this interval the pseudohyperbolic distance to the opposite endpoint exceeds $.999$ just by the radial ratio. Thus the exceptional interval has bounded length in $\tau$. There is a uniform bound $C_c$ for the integral in (2) of N420 at exponent 4. To check this, on the first good part use (7) there. On the exceptional part apply the integral inequality following (6), multiplying by $e^{-4\tau}$ and bounding the previous contribution by the earlier weighted integral. Ordinary Gronwall on a bounded interval costs a fixed factor. On the second good part repeat (7) including the preceding integral on the right: its convolution kernel in weight 4 has norm $.505(1/4+1/1.7)<1$, so the bound persists. The compact initial part of the forward path and all higher terms use N420 §4 exactly as before. This gives both a uniform weighted integral at 4 and a pointwise bound $C_c e^{4\tau}$ for $\mathcal R$. If $t_Y/t_X\to\infty$, on the first backwards leg from $X$ the exceptional interval recedes to infinity, so the limsup at $p$ on that leg is still $\le .17$ by (7) there and the tail bound at 4.

## 3. Application at all the chosen radii

Use the two-leg Riemann identity NAP36 (3). At a point on the first leg in the fixed collar the record upper bound is $\le U_j(r_j/t_X)^p e^{-p\tau}$ by the ratio of logarithmic to Euclidean depth in N353 §3. The second has the analogous bound with $Y$. This proves (2) for all terms of those legs. The remaining bounded anchor data times the earlier kernel or corner cost at most $C_c(t_X^{-4}+t_Y^{-4})$. These costs are $o(1)$ times the right side of (2), since $U_j r_j^p\ge\exp(\epsilon T_j/2)$ at the maximum, with a decrease of $\epsilon$ if needed. All estimates use the continued weight signs on the actual separated rectangle.

For (3), the first anchor has modulus $(1+o(1))U_j$, its integral costs at most $(.17+o(1))U_j$ by §2, and the entire other leg is $o(U_j)$ by the depth ratio. This excludes unbounded depth ratio for the true small outputs, since their prescribed physical values are bounded. For angularly separated ends use the sharp estimate on both legs to obtain at a root
\[
                        1\le .17+1.17(r_j/t_Y)^p+o(1).
\]
This proves (4). If both physical distances were negligible compared with the terminal gap, the two integral contributions would instead tend to zero after division by $U_j$ by N420. The remaining inequality $1\le\lambda^{-p}$ contradicts expansion. No use is made of a prescribed numerical lower gap in that last argument.
