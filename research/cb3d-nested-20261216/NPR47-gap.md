# NPR47-02. Quantitative restriction on every step from a component containing two marks

In N371 call a joint edge comparable if its two Green prices are positive. Equivalently its ratio has a finite positive limit. Use the connected components in the *undirected* subgraph of comparable joint edges, identifying the two colors for this purpose as in N369. Ordinary marks refer to genuine terminal marks, not restarts. Along almost every projected terminal path, on every directed joint step from a vertex $a$ in a component with at least two distinct marked vertices to any $c$,
\[
      \liminf\frac{\log(S/r)}{D(n)}<\infty,\qquad
       r=s_a,\quad S=s_c,\quad n=\log(1/r),                         \tag{1}
\]
with $s_a=-\log|\phi(a)|$. Here $D$ is defined below. This is a subsequential conclusion with a constant allowed to depend on the diagram. In particular no such step can have persistently polynomially separated depths, even if its inverse is unpriced. There is no shortest-path condition. We allow genuine early deaths with shorter nearby returns.

## 1. A metric estimate for ordinary projections

Here are details of the slight sharpening of N365 (1) used below. Write $D(N)=\sqrt{N\log\log(N+10)}$. Along a projected terminal disk path with physical position $z=\psi(X)$ and depth $t=-\log|X|$, almost surely for all late times,
\[
 \begin{split}
 t\,e^{-C D(\log(1/t))}&\le {\rm dist}(z,L)
                  \le |z-z_*|\le t\,e^{C D(\log(1/t))},\\
           T_{\rm rem}^{z}&\le t^2 e^{C D(\log(1/t))}.              \tag{2}
 \end{split}
\]
Use ordinary disk Brownian motion with generator $\tfrac12\Delta$; constant clock factors are immaterial. The function $f=\log|X^2\psi'(X)|$ extends harmonically at zero and satisfies $(1-|X|)|\nabla f|\le C$ by univalence and distortion. Along the path the bracket of $f$ is bounded by a constant times $A=\int(1-|X|^2)^{-2}\,dt_{\rm BM}$. We have $A=O(\log(1/t))$ near death, in fact with two-sided comparability. Apply Itô to $-\log(1-|X|^2)$, whose drift is exactly $2\,dA$ and whose martingale bracket is at most $4A$. The clock must diverge by circle exit and the martingale is $o(A)$ by the elementary exponential maximal bound, or Brownian time change. Thus $|f|\le C D(\log(1/t))$ a.s. For this last bound use bracket cutoffs $2^j$ and threshold $C\sqrt{2^j\log(j+2)}$ in the exponential maximal inequality and sum over $j$.

The Koebe comparison gives the distance bounds. The full remaining disk time at depth $t$ is $O(t^2\log^8(1/t))$ a.s. by first dyadic hits and the survival bound in the tangent half-plane, $C t/\sqrt T$ at time $T$, applied to each first hit. The largest remaining depth is $O(t\log^4(1/t))$ by the analogous half-disk crossing estimate. To get the physical time upper bound, sum the disk occupations over the remaining dyadic bands of depth comparable to $2^{-l}$. The time on each is bounded by $C 2^{-2l}(1+l)^8$ from its own first hit. Multiply by the derivative upper bound $e^{C D(l)}$, then sum starting at $l\ge\log_2(1/t)-O(\log\log(1/t))$. The result is the last inequality of (2). The physical displacement follows by the Brownian modulus of continuity on bounded clock intervals, or the same dyadic exponential estimate with an additional polynomial factor in $l$. These are all projected assertions invariant under shortening, so they apply to all finite simultaneous projected choices by N361.

## 2. Using other actual histories despite early loss

Only $S/r\to\infty$ needs attention. If (1) fails on a positive event, impose on the incoming candidates to the projected $c$ path the tests
\[
              \frac{\log(S/r)}{D(\log(1/r))}\longrightarrow+\infty
\]
and membership of $a$ in a comparable component with at least two distinct marks. Both are shortening-invariant and can be tested on the actual final germs by N361. The ratio limits exist by NLT43-1. Thus every eligible edge has zero price over $c$. On almost every projected $c$ path the eligible inverse list is infinite when nonempty, by the finite-list and projected-null argument of N371 and NBS46-6. Select two distinct eligible edges and finite marked supports in their respective comparable components. The common vertex cannot be in those components: along an actual finite comparable walk between given projected germs the ratio is bounded at the same late times. Use simultaneous physical representatives as in N371. Distinct opposite germs at a common $c$ have distinct terminal limits by polarity.

Observe what (1) of NPR47-01 gives at **every** sufficiently late time:
\[
 S e^{-C D(\log(1/S))}
     \le |c-c_*|
     \le C\sum_{i=1}^2 r_i\, e^{C D(\log(1/r_i))},                  \tag{3}
\]
where $r_i$ are the two input depths. Indeed all positions on support $i$ have depth comparable to $r_i$ by the finite paths. The remaining clock of $c$ is bounded by a constant times the sum of their remaining physical clocks by the differential system NPR47-01 and the bracket inequality for a finite sum. The constants are chosen on the buffered actual tail. Apply (2) and the Brownian modulus to this clock. This requires no control of fresh trials after an earlier death.

## 3. Concluding and the restriction to a lower limit

For a given projected $c$ tail let $N=\log(1/S)$ and assign to each eligible lift its scaled gap $g_i=\log(S/r_i)/D(N)$ along the path. Since $D$ is increasing, the eligibility test forces $g_i\to+\infty$. By (3), for each **pair** of eligible lifts
\[
                       \limsup \min(g_1,g_2)<\infty .                \tag{4}
\]
Indeed a larger $r_i$ controls the sum in (3), and if $h=\log(S/\max r_i)$ we get $h\le C D(N+h)+C D(N)$, hence $h\le C' D(N)$ by sublinearity followed by comparability.

This contradicts the test and proves (1). In particular the argument rules out $S\gtrsim r^{1-\epsilon}$ at all late times for any fixed $\epsilon>0$. More precisely (3) and (4) hold independently of the eligibility test for any pair with the indicated supports, whenever $r_i\le S$. A single-lift upper bound at **every** sufficiently late time has not been obtained from (4). Two lifts might have disjoint large excursions, and the finite-list theorem cannot be applied separately at an unbounded selection of changing times.