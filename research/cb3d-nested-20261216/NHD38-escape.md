# NHD38-04. A high instantaneous charge requires a preceding low escape

This result concerns the one-axial-puncture case only, in the normalization and actual two-sign coupling of N245. It applies to $H_N$ there on the further selected blocks of NHD38-depth. Use the absolute finite laws of the two physical starts. Write $j=\log_2 N$, $D=D_{2N}$, $q=u_\sigma$, $p=p_\sigma$ and take the orientation in which $X$ reaches its short test of this sign at $S$. Use $g=g_q^\sigma$ for the single-sign exterior Green function. Write
\[
       \widetilde p(Y)=p(Y)+\tfrac12\log(2+|Y|/N).
\]
We can restrict to $|Y_S|\ge N^{1/3}$ and $p(Y)<q$ throughout by N245. All $o(1)$ charges below use the **unscaled instantaneous** weight $(q-p(Y_S))_+$ and the same square average as in N245.

Use the price $P=P_M$ of NHD38-depth with shift $c_M=\log j$, for one of the following choices. Here $c_0$ is a sufficiently large fixed number and $C_0$ a sufficiently large fixed strip-tail constant.
\[
 \begin{array}{lll}
 {\rm large\ cone}:& M=C_0Nj, & h_0=c_0,\\
 {\rm smaller\ cone}:& M=C_0N\log j,& h_0=j^{3/4}.
 \end{array}
\]
Use a spatial cutoff as in NHD38-depth, with $P=0$ at the fixed starts. For $t\le S$ put
\[
       f(t)=(q-\min_{s\in[t,S]}P(X_s))_+,\quad b(t)=\max(h_0,f(t)).
\]
Take the last time $t_0\le S$ at which one of the following holds:
\[
 \widetilde p(Y)\ge q-64 b(t),\qquad
           |Y|\le1\quad\text{and}\quad a_\sigma(X)\ge q-64 b(t).       \tag{1}
\]
At the start the first inequality holds, and the selected set is closed by continuity. Use $h$ for the largest member of $h_0\,2^{\mathbb Z_{\ge0}}$ not exceeding $b(t_0)$. These retrospective choices are never used directly as stopping times.

**Claim.** Up to $o(1)$ in the full instantaneous charge we may impose the following necessary conditions, for at least one of the indicated cones:
\[
 \begin{split}
   & |Y_{t_0}|\le1,\quad a_\sigma(X_{t_0})\ge q-128h,\quad
                     g(Y_{t_0})>h/N,\\
   & h\le \sqrt N\, j^{11},\quad
         P(X_s)\ge q-2h\quad(t_0\le s\le S).                          \tag{2}
 \end{split}
\]
In fact we can replace $h/N$ in (2) by $j^{1/8}h/N$. For $D>j^{1/10}$ only the large cone is used. When $D\le j^{1/10}$ a large-cone residual at $h<j^{40}$ may remain a low escape of type (2) in that cone, or the smaller cone applies. Thus there is no conclusion that $H_N=o(1)$ without also excluding these low histories.

## 1. The paid ascent

Work initially on $|Y_t|<M$ throughout. At a short terminal $X$ the prescribed plane gives
\[
 |G_\sigma(Y,X)|\le C e^{\widetilde p(Y)}
              \quad\text{for }1/2\le |Y|\le M
\]
at the actual joint root. For $|Y|\ge1$, comparison with the maximizing short anchor by cone integration gives $P_M(X_S)\ge q-C$ when $\widetilde p(Y_S)\le q-32h_0$. Indeed NHA37-clocks §1 gives the relative factor $C\sqrt{M/N}$ in front of the unshifted derivative norm after integrating $|t|^{-1/2}$. This is absorbed by the shift. When a distant test in (1) occurs with $b(t)\le 2h_0$, its contribution for $D>j^{1/10}$ on the large cone or $D\le j^{1/10}$ on the smaller cone is $o(1)$. Stop at the first $\widetilde p(Y)\ge q-128h_0$, and again at $S$ or first $p(Y)=q$. The nonnegative killed martingale $q-p(Y)$ charges at most $128h_0$ times the hitting probability, plus a constant times the expectation of $\log(2+\sup|Y|/N)$ there. The hitting probability is $O(D/j)$ by N245, and the logarithm has uniformly bounded moments by the strip tail. Likewise an occurrence with $|Y|\le1$ and $g(Y)\le 2j^{1/8}h_0/N$ can cost at most $C j^{1/8}h_0/j=o(1)$ for the later $|Y_S|\ge N^{1/3}$, by stopping the nonnegative Green function at that radius or the short contact. This applies on the first entry of the specified set regardless of prior history. Hitting conditions can throughout be enlarged by fixed factors, using open tests and compact scanning as in NHA37-displacement.

We may therefore assume $f(t_0)\ge h_0$ and $P(X_S)\ge q-C$, with the small cases already covered or in (2). There is a subinterval after $t_0$ on which the price moves from $q-T/4$ to $q-T/30$ while staying in that band, $T=\min(h,N/16)$. Indeed the minimum in $[t_0,S]$ is at most $q-h$, whereas $h_0$ can be chosen much larger than $30C$. Throughout the ascent $f(t)\ge T/30$. At every point of the ascent,
\[
  |G_\sigma(Y,X)|< e^{q-T}\quad (|Y|\ge1),\qquad
  \max_{\rm marks}|G_\sigma(1,X)|< e^{q-T}\quad (|Y|<1),               \tag{3}
\]
by strict failure of (1) after its last occurrence and the actual plane. This remains valid at either transition using the applicable alternative. The gradient bound
$|\nabla P_M|\le C N j^2$ holds at these projected points, by the unweighted cone primitive estimate: the norm derivative divided by its norm is at most
$C(M+\sqrt{MN}\,j\,e^{-3T/4})$ using (3). The two-sided cutoff argument after (1) of NHD38-depth lets us retain an ascent of at least $T/6$ in that band before the first $g(X)\le e^{-N}$. We can keep specified intermediate price levels to avoid moving endpoints.

For $h\ge j^{40}$ apply the local estimate NHA37-displacement as in NHD38-01 §1 to the ascent. It uses the $W$ inequalities supplied by (3), and the O$(\log j)$ price shift is absorbed in the anchor gap, equivalently translate its price level by $-\log j$. In the smaller cone the same proof works after restricting to $|Y|<M$, with $M$ no larger than before. Here and below we discard the global bad event for the two-sign price $\lambda$ as in NHD38-01, costing $o(1)$ with the full terminal weight. We obtain a displacement
\[
              \rho_h=c T\min(T,\sqrt N)/(N j^{10}).
\]
The physical small disk bounds this displacement, so $T=N/16$ is impossible and $h\le\sqrt N\,j^{11}$. Its entire price interval can be retained before the tiny Green cutoff, reducing constants if needed. At lower $h$ the same upper bound for $h$ holds automatically. Thus $T=h$ from now on.

## 2. The charged angular boxes

For given $q,h$ use in the physical disk
\[
    E_{q,h}=\{q-h/4\le P_M\le q-h/30,\ X\text{ exterior to }K_q^\sigma,
                                   \quad g(X)\ge e^{-N}\}.
\]
All physical areas here are on the $X$ base only. From NHD38-depth and integration over the fixed physical price at block $N$,
\[
            N^{-1}\int_N^{2N}|E_{q,h}|\,dq\le C(h/N) A_j.             \tag{4}
\]
Write $z$ for the single-sign disk parameter and $\Gamma=\Gamma_j$. Put
$L_M=1+(M/N)^{16}+\log j$ and $\delta_0=C_2\Gamma(h+L_M)/N$ with a sufficiently large constant. On the whole interval $[t_0,S]$, not just the ascent, the price is $\ge q-2h$, so
\[
              1-|z|\le C\Gamma(h+L_M+U_q)/N .                        \tag{5}
\]
NHD38-depth gives this up to contact, using the interior approach. The maximum depth on this interval is $o(1)$ by the stronger $g<2\Gamma$ statement there. Outside probability $O(N^{-8})$ the angular range of any subinterval in a disk strip of dyadic depth $\delta\ge c N^{-3}$ is at most $C\delta j$, as proved in NHD38-01 §2. One uses only polynomially many scales and the lower cutoff is smaller than $\delta_0$.

At any dyadic maximum depth $\delta>\delta_0$ (increasing $C_2$ by a factor two for rounding), the interval includes a point of depth between $\delta/2$ and $\delta$ with $U_q\ge c N\delta/\Gamma$. As in NHD38-01 the union of angular $\delta$-cells admitting this witness has length at most $C B_q (\Gamma/(N\delta))^p$, $p=21/20$. Enlarge these cells by $C\delta j$ to cover every possible earlier angle. The probability of a visit to that union at depth $\le\delta$ is bounded by $Cj$ times the previous length, by completing to the Poisson exit of the projection. The resulting sum of visit probabilities weighted by $h$, summed over dyadic depths and $h$, is $\le Cj B_q \sum_h h^{1-p}$. Its block average tends to zero by NHD38-depth. The weight rule is justified below.

At depths $\le C\delta_0$ partition the circle into cells of width comparable with $\delta_0 j$. Each earlier angle and the entire subsequent ascent lie together in a fixed enlargement of the earlier cell. Define $E$ in that enlargement by intersecting $E_{q,h}$ with the enlarged angular interval. The sets $E$ have bounded overlap at fixed $h$. A visit to any prescribed collection of $m$ such cells at depth $\le C\delta_0$ costs $O(m\delta_0 j)$ in probability by the same Poisson argument. Consequently the total $h$-weighted charge for cells having $|E|\ge a_*$ is bounded in block average by
\[
                 C h\delta_0 j (h/N) A_j/a_* .                        \tag{6}
\]

Here is the precise weight rule for both counts. At the first visit meeting a cell and one of the tests
\[
              \widetilde p(Y)\ge q-128h,\qquad
         \text{or}\qquad |Y|\le1,\quad g(Y)\le j^{1/8} h/N,           \tag{7}
\]
the true terminal charge on the paths under consideration is bounded by $C h$ times the visit probability plus the expectation of $C\log(2+\sup |Y|/N)$ on the first type, by the two stopping arguments of §1. For all cells used just for (6) and the larger-depth test, take the **first** such hit over all those choices, so that the logarithm appears once, on an event of probability $O(D/j)$, and has negligible charge. Restricting which sign wins, terminal radius, path maximum and previous highs can only decrease the nonnegative bounds. A stop can be made at $S$ or the first ordinary signed height $p(Y)=q$ for this argument. The true contacts counted here did not hit that latter height. For the second test the lower bound for the Green function on the target radius is $c j$, which gives $C j^{1/8} h/j\le C h$. This rule uses only earlier tests, not knowledge of future extrema.

For $h\ge j^{40}$ either cone permits $a_*=c\rho_h^2/j^2$ in (6), with the smaller cells impossible outside $O(N^{-7})$ by NHD38-01 (7) and its strip-grid proof. Then (6) is bounded by $C \Gamma A_j j^{23} h/\min(h,\sqrt N)^2$ and its dyadic sum tends to zero. For $h<j^{40}$ and $D>j^{1/10}$ use only the large cone and $a_*=c h^2/(N^2 j^5)$. Smaller cells are impossible by the crude gradient bound in (3) and NHD38-02 §1 applied to the subset of $E$ where that bound holds, allowing any intermediate ascent of a fixed fraction of $h$ in the prescribed band. There are only polynomially many deterministic cells. All losses in (6) are powers of $j$, absorbed by $e^{-\alpha D}$ in $A_j$.

## 3. Reduction to the smaller cone when $D\le j^{1/10}$

In this regime first use the large cone. Its horizontal cutoff fails only with negligible charge by the safety strip. If its $h<j^{40}$ and (2) with the enhanced Green requirement fails, some earlier time has either
$\widetilde p(Y)\ge q-Cj^{40}$ or $|Y|\le1$, $g(Y)\le Cj^{41}/N$. This includes the possibilities at $h=h_0$. In these events we may further require $|Y|<C_0N\log j$ on the **whole** path up to $S$, except on negligible charge.

Indeed stop at the first corresponding test for each type. A previous excess of this cutoff divided by four has probability $O(j^{-K})$ by strip survival for arbitrarily large fixed $K$ after taking $C_0$ large. Stop the height or Green martingale as above, with the indicator of that earlier excess. The bound is polynomial in $j$ times that probability (using the large-cone cutoff on the past at the stop). For future excess after the low test, the chance to reach $|Y|=1$ first is at most $Cj^{41}/N$ by Green comparison at that radius. The strong Markov property then gives a further $O(j^{-K})$ strip tail. After the distant test and before reaching $p=q$, use the strip $0<q-p(Y)<C N$, with starting height $r\le Cj^{40}$ from its absorbing edge. Reaching a horizontal distance $c C_0 N\log j$ before either edge has probability at most
$C(r/N) j^{-K}$. To see this, the harmonic solution for exit on the two vertical sides of a rectangle of half-width $L$ and height $H$ starting on its middle vertical line at height $r$ is the sine series of the constant one on the sides, with factors $1/\cosh(m\pi L/H)$. Its absolute sum is bounded by $C(r/H)e^{-\pi L/H}$ for $L\ge H$ by $|\sin(m\pi r/H)|\le m\pi r/H$. Take $H=CN$ containing the safety range and $L=c C_0N\log j$. The $C N$ terminal weight is now affordable. This proves the whole-path cutoff. Recompute the price and (1) with the smaller cone. The large $h$ analysis applies again. There is no comparison assumed between the two last times.

## 4. The small and intermediate charges in the smaller cone

It remains to consider $D\le j^{1/10}$, $j^{3/4}\le h<j^{40}$ and $M=C_0N\log j$. Use
\[
                       a_*=\frac{c h^4}{N^2 j(\log j)^2}.              \tag{8}
\]
Here $\delta_0\le C\Gamma h/N$ since $L_M=O((\log j)^{16})$. Formula (6) is at most
\[
                    C\Gamma A_j j^2(\log j)^2/h .
\]
The sum over these $h$ is $o(1)$ by the simultaneous rates (1) in NHD38-depth. Thus consider a fixed cell with $|E|<a_*$ containing an earlier test (7) at $t_0$. The actual ascent is inside its enlargement, so the set $E$ is prescribed already at an earlier visit to this cell. Start at the **first** such test in this cell, denoted $\tau$, with $|Y_\tau|\le M$. Do this for each type separately, not using future knowledge to choose $\tau$. The probabilities of these initial visits sum to $O(1)$ over cells of this $h$ by the Poisson estimate after (5). All paths to be charged have the ascent later than the relevant $\tau$, even if $\tau<t_0$.

### Early increments

For the distant test let $r=N/h^3$. Initially $0<q-p(Y_\tau)\le C h$ on eligible paths. Stop this early stage at the first $q-p(Y)=r$, at $p(Y)=q$, or at $S$, whichever comes first. The horizontal displacement until then is at most $N/h$ except with probability $C e^{-c h^2}$ conditionally on the start, by the rectangle estimate for this narrow strip. This error is negligible even with the full $C N$ weight because $h\ge j^{3/4}$. The vertical displacement is at most $Cr$. For the low test stop the early stage at $|Y|=1$ or $S$. Thus during the early stage the label stays within $C N/h$ of a fixed center, taken to be zero on the low test. In the distant case take a lattice of mesh $N/h$ at the start, using the nearer point on the appropriate turn. There are polynomially many such centers, the initial modulus is $\ge cN$, and continuation does not change turns on this small disk.

Use the weighted log price $F$ of NHA37-displacement §2 with that **fixed** center, the same shift as $P$, and
$\eta=\epsilon_0 h/M$. On the ascent it differs from $P$ by at most $C\eta M\le h/500$ for sufficiently small fixed $\epsilon_0$. At the points of the ascent lying in the early stage,
\[
                      |\nabla_X F|\le C/\eta .
\]
Indeed a bounded displacement in units of $1/\eta$ changes the weight by a bounded factor by the cone distance estimates there. The correct short or joint anchor in (3) absorbs the normalization and $O(\log j)$ price shift. For the low case the center zero and the entire short portion use the same primitive estimate. The high case is entirely above the smoothing threshold. Only the fixed-center derivative is used here.

If this early stage contains a portion of the ascent with net increase at least $h/13$ then it contains a crossing of size $c h$ in $F$. Its price range is in a band of width $O(h)$, so a fixed finite grid of intermediate levels suffices. Apply NHD38-02 §1 to the part of $E$ with this gradient bound for the given center. It requires area at least $c' h^2\eta^2/j$, contrary to (8) when $c$ there is sufficiently small. All errors here are $O(N^{-7})$ including the union over the deterministic cells and lattice points. This argument does not require the path to stay in $E$ from the earlier time $\tau$.

### Later increments

If the required rise was not made early, the portion after the intermediate stop has net increase at least $h/13$, since a rise $\ge h/6$ was retained. This applies also when the entire ascent occurs later. On the actual paths the intermediate stop must be at $q-p(Y)=r$ in the first case or $|Y|=1$ in the second. Their probabilities conditional on the initial visit are at most
\[
                   C h/r,\qquad Cj^{1/8}h/N
\]
respectively, by the nonnegative stopped height or Green martingale. The second bound uses that $g$ on the unit circle is eventually at least one. At that intermediate stop the later motion from the genuine state is eligible for NHD38-02 §2, with $c_0$ there replaced by $1/13$. Indeed the portion lies in $W$ with the actual anchor bounds (3), and $a_*$ is smaller than (3) of that note for late blocks since $\log h=O(\log j)$. Its conditional probability is $O_K(h^{-K})$. All global price and cone conditions used here are restrictions on the event, so the conditional estimate does not require them to hold surely after restarting. Multiplying by the full $C N$ weight gives an upper bound $C_K(h^4+j^{1/8}h)h^{-K}$ times the initial visit probability. Sum over the cells, then the scales, with a fixed large $K$ to get $o(1)$. This finishes (2).

The important asymmetry is that a genuine first near-bank visit only pays the small gap there. A later large height variance can be charged from a stopping level still carrying a small probability of attainment, after which the localized price estimate needs only polynomial accuracy in $h$. The surviving alternative concerns a low predecessor with a large Green discrepancy. There is no inference that all such predecessors are themselves first short contacts. The argument used the real plane at the complete marked anchors and the both-sign high-sheet estimate. No transfer of those facts to a mixed incidence is made, and the reduction gives neither a general uniqueness proof nor a counterexample.
