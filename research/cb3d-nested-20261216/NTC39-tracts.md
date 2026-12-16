# NTC39. Disjoint projected tracts and the inverse angular-profile scale

Retain the physical hypotheses and notation of NTC39-pair.md. The argument here uses its pointwise pair conclusion. In particular this is an implication for the isolated toroidal pair, not an assumption that all nested matches are in that alternative.

Choose a common focus $e$ carrying arbitrarily many fixed distinct intersections from NPH-1, and the large anchor $q_0$ and the sector maxima $M_h(r)$ of NPH-4 there. For each sign put
\[
        V_h(v)=\log\log M_h(e^{-v}),\qquad
        d_h(n)=\inf\{v\ge v_0:\log M_h(e^{-v})\ge n\}.
\]
We obtain
\[
             d_h(n)=o(\log\log n),\qquad
       \frac{\log V_h(v)}{v}\longrightarrow+\infty.                 \tag{1}
\]
Both assertions concern each sign individually. In particular the positive fixed exponent lower bound of NTA-6 can be replaced by any prescribed fixed exponent. The proof will not depend on finding an intersection of the selected normal windows.

## 1. Very unbalanced pairs

First we extend the pointwise prohibition of NTC39-pair for distinct fixed components to
\[
 s=\min |a_i|\to\infty,\qquad M=\max |a_i|,\qquad
 \lambda_*(b)\le s,\quad |\eta_i|\le |a_i|^{10^{-6}}.                \tag{2}
\]
Constants multiplying either logarithm bound can be absorbed by the slack to $10^{-5}$. The bounded-ratio case is already proved. We detail the required changes to the amplification of N201, since the logarithm of the larger label can initially be far above any fixed power of $s$.

Suppose there is a sequence (2) with unbounded ratio, pass to a subsequence of ratios tending to infinity. Use successive steps with smaller modulus $S$, larger modulus $M'$, ratio $r=M'/S>D$ with $D$ a sufficiently large fixed constant. Let $\epsilon=10^{-6}$. In a step use the common $b$ motion stopped if the smaller height reaches $\sqrt S$ or $2S$, the larger moves by $r^{-1/8} M'$, or the price clipped at $S$ exceeds $3S/2$. Stop also if the displacement of the common logarithm in the half-plane exceeds $C_\epsilon v$ where $v=\Re\eta$ at the start of this step. Take $R_1$ large enough for $v$ to be positive and much larger than the fixed left edge of the working half-plane. By the half-plane Brownian maximum estimate the last stop costs at most $C/C_\epsilon$. The real log coordinate at the stops is a positive harmonic martingale after stopping with the displacement cap. Hence
\[
           \Pr\{v_{\rm end}\le 2^\epsilon v\}\ge 1-2^{-\epsilon}.      \tag{3}
\]
A polar approach to $b=0$ is not involved in these bounded stops.

At every successful step retain the condition in (3), so $v\le S^\epsilon$. The logarithm displacements then sum to at most $C_\epsilon' S^\epsilon$ by the geometric progression of $S$. Also $M'$ stays comparable to its original $M$ with constants independent of the number of steps: the successive ratios decrease by a factor at most $(1+D^{-1/8})/2<3/4$, so the sum of $r^{-1/8}$ over any sequence of completed steps is at most $D^{-1/8}/(1-(3/4)^{1/8})$. The same bounds with fixed larger constants apply up to the stops of the current step. Thus the smaller root always gives the clipped estimate in NTC39-pair §2.1, independently of the size of $M'$. The price exit costs $o(1)$ uniformly by N152 on the shrinking projected disk and the Green oscillation estimate there. The smaller lower stop costs $O(1/\log S)$ by the annular test.

To estimate the larger movement, integrate (2) of NTC39-pair from the smaller anchor to the larger and use both equations (4) there. The regular logarithm terms at the larger cost at most $\exp(C\sqrt{M'}+C_\epsilon'+C\log M')$ since its initial log modulus was bounded by $M^\epsilon$. The larger root therefore stays in the strip
\[
     |\Re a_{\rm large}|\le
              C\{ S+\log(e_{\rm num} S)(M')^{3/4}+\log(e_{\rm num} M')\}.
\]
After division by $M'r^{-1/8}$ this is $O(r^{-7/8})+o(1)$ uniformly for $S\ge s$, because $M'=rS$. The planar strip estimate makes the probability of the large displacement arbitrarily small by first increasing $D$, then $s$. Choose the displacement constant $C_\epsilon$ and the other parameters so the sum of all losses is less than $1-2^{-\epsilon}$. There is a successful step ending at $2S$ with price at most $3S/2$, with all stated bounds and (3). Only existence is used; the stopped probability need not be bounded below over the whole concatenation. Compact stopped continuation is as in NTC39-pair.

At the first ratio $\le D$ the two heights are still in the original order if $D$ was sufficiently large. Their actual log moduli are $O_\epsilon(S^\epsilon)$, since $M\asymp M'$ and $M'\le DS$. The bounded-ratio prohibition contradicts (2).

## 2. Disjoint sets in the common punctured disk

Fix $\delta=10^{-7}$. For each of any finite number $J$ of components with distinct fixed intersections define a projected open set
\[
 U_i=\{b:\ \exists\text{ actual lift in }V_i,\quad
    |a|>R_2,\quad |\eta|<|a|^\delta,\quad
                           \lambda_*(b)<|a|^{4/3}\}.                 \tag{4}
\]
Only the working punctured disk is used. It is open by the projection on the normalization and strict inequalities. If $R_2$ is sufficiently large for this finite list, these sets are pairwise disjoint.

Indeed otherwise there are two components with common points, $s=\min|a_i|\to\infty$, $M=\max |a_i|$, and starting price below $T=s^{4/3}$. Use common Brownian motion in $b$ stopped at
\[
  \min |a_i|=s^{1/10}\text{ or }2T,\qquad
  \max |a_i|=D_1\max(M,T),\qquad \max(T,\lambda_*)=2T .
\]
Here the price stop is first ascent to $2T$. Include the stop at displacement $s^{2\delta}$ of the common logarithm. Its probability is $O(s^{-\delta})$ by the half-plane estimate, since the initial real part is at most $s^\delta$. On the band, even if the originally larger height becomes the smaller one, the clipping bound needs control of its logarithm. To make this explicit, for $M>10T$ include a stop when the original larger height moves by $M/2$. Until then the order cannot change, and the smaller log has the required bound. Otherwise both begin with $|\eta_i|\le(10T)^\delta$ and retain the required bound. Thus the price stop costs $o(1)$ by §2.1 of NTC39-pair. We treat a bounded and an unbounded subsequential ratio $M/T$ separately, **omitting** the $M/2$ stop in the former case and replacing 10 by a fixed bound depending on that subsequence.

For $M/T\to\infty$, the strip argument in §1 with $S$ there replaced by $2T$ bounds the probability of movement by $M/2$ by $o(1)$. The smaller height reaches $2T$ before the lower cut with probability bounded below, by the planar annular formula from $s$. Other losses are $o(1)$. At that hit both actual logs satisfy (2) with its slack, and the price is at most the smaller height. This is impossible.

For bounded $M/T$, let $\Pr_{\rm bad}$ be the probability of the upper large stop and the price and log exits. Both heights have real parts bounded by $C T+o_{D_1}(T)$ by integrating from the smaller root as above, with $C$ independent of the fixed enlargement $D_1$. For sufficiently large fixed $D_1$ the strip test gives $\Pr_{\rm bad}<1/10$ at large scales. At a stop where the minimum reaches $2T$, the pair satisfies (2) with bounded ratio, impossible for late scales. If there were only the lower stop and the bad exits, optional stopping of the bounded harmonic sum of both log heights would give
\[
 2\log s\le \log(s M)
       \le (1-\Pr_{\rm bad})(1/10+4/3)\log s
                  +\Pr_{\rm bad}(8/3)\log s +O_{D_1}(1).
\]
This contradicts the strict gap in the coefficients. This proves (4)'s disjointness. The use of a common *single-valued* price, with its true shear correction, is essential when bounding the larger label. No statement of disjointness for different shears of one component is needed.

## 3. A uniform crossing cost from below

For every one of the fixed components, and each sign $h$, there is a fixed ordinary starting point in $U_i$ from which ordinary $b$-plane Brownian motion has probability at least
\[
              c_i(\log n)^{-C_0}                                    \tag{5}
\]
to reach $|b|=\exp(-d_h(n))$ without leaving $U_i$, for all large $n$. The exponent $C_0$ is independent of the component and of the finite list; $c_i$ and the first allowed scale need not be.

Start with a sufficiently large fixed $S_0$ at a root of height $S_0$ with $\lambda_*\le 2 S_0$ and $|\eta|\le S_0^{\delta/4}$. Such points exist on each component by the actual first-height estimate of NTC39-pair §7, increasing $K$ in the definition of the price if necessary. In fact its main annulus bound is $(k/2+o(1))S_0$ on the successful paths and the tail at $T=S_0$ is absorbed by (2) there. Only a fixed finite enlargement of the initial price would be needed for this step. We can start at regular points by a perturbation with slack, defining $S_0$ as the attained height.

Use levels $S_{j+1}=S_j^{1.1}$. On stage $j$, from the current modulus $S_j$ with price $\le2 S_j$, run the lifted common coordinate until the height reaches $S_{j+1}$ or falls to $S_j^{0.9}$. Stop also at price $2 S_{j+1}$ and at $|\eta|=S_j^{\delta/2}$. As in §1 the price clipped at $S_{j+1}$ has the same local gradient and Green estimates up to all stops: the height is $\le S_{j+1}$ and the log bound is more than adequate. The price stop costs $o(1)$ uniformly as $S_j$ tends to infinity by N152. On an unrestricted planar height motion the probability of the upper exit is $1/2$ by the log martingale. On the final stage we may demand an exit with $\Re(h a)\ge |h|S_{j+1}/2$. The unrestricted probability is at least $1/8$ for sufficiently large $S_0$, uniformly in the starting angle. For example the nonconstant Fourier moments of the upper hit from radius $S_j$ have moduli at most $2(S_j/S_{j+1})^m$, $m\ge1$, by the two harmonic powers on the annulus, while the mass is $1/2$ and the required arc has fraction $1/3$.

Take the last stage to be the first upper level at least $n^2$, and prescribe that direction only on this stage. For each stage the full height motion in its clock can be extended independently if necessary to bound the losses at the other stops. Let $P_j$ be the probability of reaching stage $j$ with no loss. On the *original* motion the cost of reaching the stage-$j$ log cutoff before that stage's height stop is at most $C(1+|\eta_{\rm start}|) S_j^{-\delta/2}$, where $\eta_{\rm start}$ is the single initial log at $S_0$. This is just the maximal estimate on the right half-plane, since $\eta$ is the continued branch and the motion has not left the section. Accordingly, taking $S_0$ sufficiently large,
\[
                P_{j+1}\ \ge\ \tfrac1{16}P_j
                         - C S_0^{\delta/4} S_j^{-\delta/2} .
\]
This estimate holds also for the final directional success. After division by $(1/16)^{j+1}$ the total error is below $1/2$ by further enlargement of $S_0$, because $\log S_j=(1.1)^j\log S_0$. The number of stages is at most $\log\log n/\log(1.1)+O_{S_0}(1)$, giving (5) with an absolute exponent. Every successful projected path stays in (4), since
\[
      2S_j^{1.1}< (S_j^{0.9})^{4/3},\qquad
            S_j^{\delta/2}< (S_j^{0.9})^\delta ,
\]
and the lower cuts are above $R_2$.

At the terminal directional point write $A=|a|\ge n^2$. If $|b|\ge\exp(-d_h(n))$, the sector maximum at the anchor is at most $\exp n$ by continuity and the definition of the first radius. The bounded-sector Goursat rectangle of NPH-4 then costs at most $\exp(n+C\sqrt A+C\log A)$ at the terminal point, including the changes of shear of size $O(1+A^\delta)$, the weight and the physical sine term. But the unit plane has size at least $\exp(|h|A/2-O(1))$. This contradicts the actual root (4) of NTC39-pair. Thus every successful trajectory has crossed the stated radius. The argument is valid for either sign individually. No relation between their angular maxima is assumed.

## 4. The angular area calculation

Write $t=\log(1/|b|)$, and use angle modulo $2\pi$. Fix an integer $l_0$ beyond all the starting log radii of the finite list. For $l_0\le l<\lfloor d_h(n)\rfloor$ let $A_{i,l}$ be the Euclidean cylinder area of the image of $U_i$ in $l\le t\le l+1$. By disjointness
\[
                        \sum_{i=1}^J A_{i,l}\le 2\pi .
\]
For an unrestricted Brownian path on the cylinder first reaching $t=l+1/2$, the conditional probability of subsequently reaching $t=l+1$ without leaving $U_i$ is at most $C\sqrt{A_{i,l}}$, uniformly over that first hit. Indeed it must first move distance $1/4$ without leaving the set. Put $\tau=\sqrt{A_{i,l}}$ for area below one. The chance of this displacement before $\tau$ is at most $C\exp(-c/\tau)$ by a planar Gaussian maximum estimate. If the displacement has not yet occurred and the path is still eligible, it is in the indicated set at time $\tau$, costing at most $C A_{i,l}/\tau$ by the planar density on this embedded disk (or the cylinder heat kernel). Area zero precludes the required path, and for area above one increase the constant. This proof allows arbitrary backward excursions. The projected motion of $b$ uses precisely this Brownian law after conformal time change, with killing on leaving $U_i$.

Apply the strong Markov property in order at those middle lines, multiply the upper bounds for the $J$ separate starting points, and use the arithmetic-geometric mean bound in each strip. No common choice of a random path for different components is imposed. By (5),
\[
  \left(\prod_i c_i\right)(\log n)^{-C_0 J}
    \le \left(C\sqrt{2\pi/J}\right)^{J(\lfloor d_h(n)\rfloor-l_0)} .
\]
For fixed sufficiently large $J$, take logarithms and then the upper limit in $n$. This gives
\[
     \limsup_{n\to\infty}\frac{d_h(n)}{\log\log n}
                  \le \frac{C_0}{\tfrac12\log J-\log(C\sqrt{2\pi})}.
\]
Arbitrarily large finite lists at the **same** focus are available by NPH-1. Letting $J$ increase proves the first limit in (1). For each fixed $K>0$ apply that limit to $n=\exp(\exp(K v))$: eventually $d_h(n)<v$, hence $V_h(v)\ge\exp(Kv)$. This is the second assertion. The use of the same fixed anchor for every list is legitimate since it is in the large exterior chart for the chosen focus, and the lower geometric height cut can be increased in each list. Equivalently the rectangle comparison between two fixed anchors of NPH-4 preserves (1). At the other focus the signed reflection interchanges the two entries with fixed anchor changes.

## Scope and remaining issue

This establishes a stronger necessary growth law via many angular components without assuming overlapping normal windows. It is not a growth upper bound or an impossibility: repeated exponentials in $v$, or faster profiles, are not excluded. The probabilities in (5) start at list-dependent points and go to zero. Passing to a growing list without controlling these starts and the threshold $R_2$ would not prove that two of the disjoint sets must meet. All angular shear and price estimates above concern the physical complement (1)–(4) of NTC39-pair. The step from directional hits to (5), in particular, would require additional complex growth control for a mixed incident field.

**INCOMPLETE — OPEN.** This is conditional research in the isolated toroidal pair, not an independent verification or an answer to general strict nesting.
