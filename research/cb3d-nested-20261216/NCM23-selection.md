# NCM23-5. Toroidal selection at an isolated pair without an initial growth bound

Use the physical isolated-pair alternative of NTG-7 and NMQ. Fix any finite list of components $V_j$ as in NPH-1,2, with the same focus $e$. Their unsigned intersections $m_j$ are fixed nonzero integers. In the large-height section of each use its actual logarithm $\eta=-\log(c-e)$ as in NPH-5. Components with different intersections exist in arbitrarily large finite lists at one common focus. The two entries and the unmodified unit planes $\exp(h(a+c))$, $h=\pm k/2$, are used together.

This proof uses the inverse-width selection of N173 and the shrinking-width idea of N175. There are two differences from a radial two-sheet cover. The periods have an additive change about $e$, and distinct lifts of the same $c$ can have arbitrarily different shear integers. Both issues must be handled before packing on a cylinder.

## Claim

There are scales $s\to\infty$, $b_*\to0$, real widths $w>0$, a phase $|\gamma|=1$ after passage to a subsequence, and numbers $L_s\to\infty$, $M_s\to\infty$ with $\log L_s=O(\log s)$ and $M_s=o(L_s)$, such that
\[
 \begin{gathered}
             w\longrightarrow0,\qquad
       \log^+(1/w)=o(\log s),\qquad \log(1/|b_*|)=o(\log s),\\
                   c(u)=e+b_*e^{-wu}.
 \end{gathered}                                                       \tag{1}
\]
On every fixed $u$ disk all large-height roots in the list with $|\eta|\le L_s$ satisfy
\[
                             |a|\le (1+o(1))s e^{\Re u}.                \tag{2}
\]
At the center there is an actual root of height $s(\gamma+o(1))$ with $|\eta|\le L_s-M_s$. For each fixed $\alpha>0$, over every compact $u$ disk every root in the list with $|\eta|\le L_s-M_s/2$ and $|a|\ge s^\alpha$ has the same unsigned intersection as the center, and
\[
                               a/(s\gamma e^u)\longrightarrow 1         \tag{3}
\]
uniformly there. There is at least one high graph in the chosen center logarithm chart on these disks. The single-intersection conclusion is about components actually having high roots here. It does not place every component in the window.

## 1. A single-valued price and initial points

Choose a fixed lower geometric cutoff $R_1$ as in NPH-5 and an inner test radius $R<R_1-4$ sufficiently large. Use the homogeneous weighted complement $P_h$ and the weighted short column $D_h$ of NCM23-1. With $b=c-e$ put
\[
  Y_h=P_h-\alpha_0\log b\, D_h,\qquad H_h=\partial_qY_h,\qquad
                 \alpha_0=d_0/(2\pi i)
\]
where $d_0$ is the fixed cusp increment. These are single valued on the product of the large $q$ annulus with the small punctured $b$ disk, in the conventions of N158. In particular
\[
      \partial_b H_h= \left(h^2+\frac1{4(q-c)^2}\right)Y_h
                                  -\frac{\alpha_0}{b}\partial_qD_h.    \tag{4}
\]
The short column and its derivative are bounded by $C\exp(C\sqrt{|q|})$ on a smaller product. For fixed $b$ on a compact ordinary subannulus the same type of bound holds for $H_h$ by NPH-4 with a constant depending on that subannulus.

Use NCT23-01 with $\alpha=3/4$, $L>e^{12}+R_1$, $K>kL+10$:
\[
 W_T(r)=KT\max(1,(r/(LT))^{3/4}),\qquad
 \lambda(b)=\inf\{T\ge1:\log |H_h(q,b)|\le W_T(|q|)
                                \text{ for both }h,\ |q|\ge R\}.
\]
The inverse formula in NCT23-01 gives a continuous finite price, locally Lipschitz away from the puncture. Its fixed superlevels are unions of superlevels of the log moduli of fixed holomorphic tests. All of this uses the single-valued fields of (4).

A root is called available if $|a|\ge\lambda(b)$, with $|a|\ge R_1$ and $0<|b|\le e^{-v_*}$ for a sufficiently large fixed $v_*$. In each fixed component **every sufficiently large height modulus $s$ has an available root with $|\eta|\le(\log s)^3$**. We give the extra tail argument needed beyond NCM23-4 to ensure the price over the whole annulus.

Run from a fixed large start as in NCM23-4 to $s^{2/3}$ before $R_1$, and then to $s$ before $s^{1/4}$. The first probability has order $1/\log s$, the second is bounded below by a positive constant conditional on a first success. The logarithm cutoff $(\log s)^3$ costs $O((\log s)^{-3})$. On $R_0<|q|<10s^{5/4}$ with a slightly smaller inner radius $R_0<R$, take the N135 weight first with $\mu=s^{-1/3}$, then $\mu^2=\max(\delta_s,s^{-1/2})/s$ where $\delta_s\to0$ is the supremum of $|b|$ on the last band by N152. The early drift and bracket bounds have expectation $O(s^{2/3})$, the last ones $o(s)$. Weight removal at the early stage costs $O(s^{11/12})$, and the last stage costs $O(s^{3/4})$. The ordinary initial and regular-column costs are $O(s^{5/8}+\log s)$. Thus as in NCM23-4 the two homogeneous derivative norms have log bounded by $(k/2+o(1))s$ at the final hit except for negligible probability relative to the two successes. The same holds after converting to $H_h$ by the cutoff and regular estimate. Interior area mean gives the supremum bound through $|q|\le s^{5/4}$.

For every dyadic $r=2^n s^{5/4}$, $n\ge0$, use the annulus to $10r$ and weight $\mu=r^{-1/3}$ throughout the stopped path. The total expected drift and bracket bounds are $O(s^2r^{-2/3}+r^{2/3})$ by boundedness of both coordinates. The moving forcing log is at most $(k/2)s+O(\sqrt s+\log s)$, the initial and short conversion costs are $O(\sqrt r+\log r+\log s)$ and removing the weight costs $O(r^{2/3})$. Relative to $s^{1/4}r^{3/4}$ the sum over $n$ of the drift and bracket ratios is
\[
 O\big(s^{7/4}(s^{5/4})^{-17/12}
             +s^{-1/4}(s^{5/4})^{-1/12}\big)=O(s^{-1/48}).
\]
Use N135 (5) with any sufficiently small fixed fraction of $s^{1/4}r^{3/4}$ for the tolerance and sum the Markov and martingale estimates. This loses $o(1/\log s)$ on the original law. All deterministic costs are $o(s^{1/4}r^{3/4})$ uniformly here. Interior mean on $r\le |q|\le2r$ proves the required tail price bound at $T=s$. The primitive estimates are uniform on these enlargements as checked in NCM23-2. Thus a successful point with the claimed properties exists. In particular $-\log|b|\le(\log s)^3$. No angular-order upper bound on the puncture is used.

## 2. A uniform clipped estimate where the marks are admitted

Fix a mesh $0<d<1/8$ and write $t_i=id$. Use dyadic integer blocks $B\le i<2B$, $B=2^n$. Statements in fixed-mesh arguments hold for sufficiently large $B$ depending on $d$. Write $z=-\log b$ for projected logarithmic coordinates, modulo $2\pi i$ for the cylinder. Allow $v_*/2<\Re z\le C B^3$, and lifts with $|\eta|\le3e^B$. Whenever one such actual lift has
\[
                      R_1<|a|<e^{t_i+2}+1 ,
\]
the single projected function
\[
                       F_i(b)=\max(\log\lambda(b),t_i-5)
\]
has a locally uniform Lipschitz bound independent of $i$ and the lift, on the indicated open ranges. One can enlarge the numerical constants in the ranges to keep strict margins.

In fact an active price $T\ge e^{t_i-5}$ has $|a|<LT$. The root identities give
\[
       |Y_h(a,b)|\le C\sqrt T\,e^{kLT/2+C}
                          +\exp(O(B+\log(2+|\eta|))+C\sqrt T).
\]
Here the short coefficient has modulus $O(1+|\eta|)$, the sine layer satisfies the ordinary compact bound, and the $m_j$ belong to a fixed finite list of nonzero integers. The second term times $e^{-KT}$ is negligible. Integration in $q$ from $a$ as in NCT23-01 (3) gives
\[
    e^{-W_T(r)}|Y_h(q,b)|
               \le C\big(T+\mathbf1_{r>LT}(r/(LT))^{1/4}\big).
\]
The last term in (4) multiplied by $e^{-W_T(r)}$ is bounded by
$\exp(O(B^3)+C\sqrt r-W_T(r))=o(1)$ uniformly in $r$, since $e^{t_i-5}$ dominates every power of $B$ and the radial exponent exceeds $1/2$. The inverse formula of NCT23-01 therefore proves the claimed bound. In particular the Green oscillation estimate there applies on any projected open set of these lifts, with tail $2\exp(-c q/\delta)$ for oscillation $>q$ inside a disk of radius $\delta$. No choice of lift enters the function $F_i$.

## 3. Selecting a common cutoff on each block

For a cutoff $L'$ let $v_i(L')$ be the smallest $\Re z$ at an available point of the finite list with $|a|\ge e^{t_i}$ and $|\eta|\le L'$. The properness and local normalization in NMQ, N152 and the absence of lateral exits of NPH-1 justify attainment whenever the set is nonempty. In particular within $e^{\sqrt B}/2\le L'\le3e^{\sqrt B}$ it is finite and $\le C B^3$ by §1. It is nonincreasing in $L'$. By averaging, choose one $L_B\in[e^{\sqrt B},2e^{\sqrt B}]$ for the whole block so that for all its indices
\[
         0\le v_i(L_B-10B^{20})-v_i(L_B)\le e^{-\sqrt B/2}.                 \tag{5}
\]
Indeed the integral of each difference over this interval is at most $10B^{20} C B^3$ by monotonicity. Sum over at most $B$ indices and divide by $e^{\sqrt B}$. This is an ordinary deterministic cutoff selection.

Let $B(i)$ denote the block of $i$ and put
\[
      v_i=\inf_{j\ge i}v_j(L_{B(j)}),\qquad p_i=v_{i+1}-v_i.
\]
This restores monotonicity across block boundaries. The sequence tends to infinity by N152 and has $v_i\le C B^3$ on the block. If $p_i>0$, then $v_i=v_i(L_B)$. Ignore as tiny all $p_i\le e^{-\sqrt B/4}$, which have finite total sum. For every other positive step choose the minimizing point of the smaller cutoff in (5). Its actual projected real part $\widehat v_i$ lies in $[v_i,v_i+e^{-\sqrt B/2}]$, its lift is buffered by $10B^{20}$, and its height satisfies
\[
                          e^{t_i}\le |a_i|<e^{t_i+d}.
\]
Indeed $\widehat v_i<v_{i+1}$ and the next gate is at least $L_B$. Choose one such minimizer; call the index exceptional if its price is $\ge e^{t_i-4}$. None of the estimates will require exact equality of the starting height to $e^{t_i}$.

In motions from these points we stop additionally if the displacement in $z$ reaches $B^{10}$. This also bounds the displacement of the lift logarithm, which differs by a fixed $2\pi i$ multiple along the lifted path. Before the right line at $v_{i+1}$ the unrestricted probability of this extra stop is $O(p_i/B^{10})$ by half-plane harmonic measure. Use the actual start $\widehat v_i$ at distance $p_i+O(e^{-\sqrt B/2})$ from that line. In particular the extra loss is $o(p_i/(p_i+v_i))$ and is negligible for every smaller strip used below. The height stops $R_1,e^{t_i+2}$, as in N173 §1, give lower loss $O(1/t_i)$ by optional stopping of the bounded logarithm. Before the right line the upper stop requires an oscillation of at least $1/4$ of the clipped price, by availability with the next gate. Brownian lifting on these bounded ranges is justified as in NPH-2, with center starts at projection-critical values allowed by starting on the normalization as in N173.

## 4. The width of a step and exceptional packing

For each nontiny step one has
\[
                             p_i\le C v_i/t_i.                          \tag{6}
\]
Here we need the estimate also for arbitrarily small widths. In the strip from $v_*$ to $v_{i+1}$ the unrestricted chance of reaching the left line first is $P_i\asymp p_i/(p_i+v_i-v_*)$. Hitting the left line on the lift without a height stop, or first taking the lower cut, has probability $O(1/t_i)$ by bounded logarithmic stopping and the uniform N152 bound on the left line. On the successive portions starting after hitting $\widehat v_i-n$ for $n\ge1$ the expected sum of oscillations is bounded by
\[
       C\sum_{1\le n\le\widehat v_i-v_*}
              e^{-\widehat v_i+n+1}\,\frac{p_i}{p_i+n}
                              \le C' e^{-v_*}P_i .
\]
This is the splitting and geometric sum of N173 §2. Only the first portion, down to $\widehat v_i-1$, requires a sharper argument.

If $p_i<1$, use dyadic radii $r=2^{-j}$ down to arbitrarily small values about the start. The probability of reaching radius $r$ before the right line is at most $C\min(1,p_i/r)$ by the half-disk test. From that first hit up to first radius $2r$ or a stop, the image lies in a $b$ disk of radius $C r e^{-v_i}$. Allocate oscillation tolerance $c_0\sqrt r$ for each such segment with sum below $1/16$. By §2 and the strong Markov property the sum of failure probabilities is at most
\[
            \sum_r C(p_i/r)\exp(-c e^{v_i}/\sqrt r)
                                     \le C' p_i \exp(-c'e^{v_i}).
\]
One may begin with a finite list and let its smallest radius decrease to zero by continuity at the start. After reaching radius $1$, the remaining first portion lies in a disk of radius $C e^{-v_i}$ at the origin in the $b$ plane, and reaching it had probability $O(p_i)$. Use the same exponential estimate with fixed tolerance there. For $p_i\ge1$ the whole first portion uses the latter disk without the hitting factor. The resulting large-oscillation probability is $o(P_i)$ for all widths. Taking $v_*$ large absorbs the later portions. Including the logarithm displacement stop gives $P_i=O(1/t_i)$, proving (6).

We claim the sum of exceptional widths up to $N$ is $o(v_N)$. Apply the cylinder packing of N173 §3 using
\[
                 r_i=\epsilon\min(t_i p_i,\sqrt{p_i e^{v_i/2}})
\]
for small fixed $\epsilon$. By (6), $r_i\le v_i/100$ and $p_i/r_i\to0$. The start displacement $\widehat v_i-v_i=o(p_i)$ changes none of the uniform Poisson density lower bounds in N173 (7). In particular on the line $v_i-\ell$, $r_i\le\ell\le4r_i$, the density before hitting the right line on a vertical interval of length $8r_i$ centered at the original imaginary part is at least $c p_i/r_i^2$. The price-oscillation failure bound in N173 (8) is valid here by §2 with the additional $O(p_i/B^{10})=o(p_i/r_i)$; its other terms are $O(1/t_i)$ and $O(e^{-v_i+4r_i})$ for $r_i\ge1$, or $O_M(e^{-v_i}r_i)+O(p_i/(M r_i))$ for $r_i<1$. Choose $M$ large, then $\epsilon$ small. Thus on the cylinder the part of $v_i-4r_i\le\Re z\le v_i-r_i$ with
\[
                          t_i-5\le\log\lambda(b)\le t_i+1
\]
has area $\gtrsim r_i\min(1,r_i)$. This uses the common single-valued price despite the gates. These regions have bounded overlap depending only on $d$. Ordinary area summation and area summation weighted by $(1+\Re z)e^{-\Re z/2}$ give
\[
 \sum_{i<N,\ {\rm exc}}r_i\min(1,r_i)\le C_d v_N,\qquad
             \sum_{i\ {\rm exc}} e^{-v_i/2}r_i^2<\infty.
\]
As in N173, the inequality $p_i\le r_i/(\epsilon t_i)+r_i^2e^{-v_i/2}/\epsilon^2$ gives the claim by Cauchy–Schwarz on $r_i\le1$ and the factor $1/t_i\to0$ on $r_i>1$.

## 5. Mesh selection and deterministic windows

For a nonexceptional nontiny step not at the beginning of its block, the local inequality
\[
                            p_i\le (1+o(1))p_{i-1}                     \tag{7}
\]
holds. In N173 §4 use left line $v_{i-1}-e^{-\sqrt B/3}$ and right line $v_{i+1}$. Stop also at heights $e^{t_i-2d},e^{t_i+2d}$ and when the clipped price reaches $t_i-2$ in logarithm. Its oscillation to this last stop has probability $o(1)$ by §2 as $v_{i-1}\to\infty$. The displacement stop has probability $o(1)$. Prior to these stops all heights in the band are available. At the left line they must be below $e^{t_i-d}$ since the preceding gate is the same and that line lies strictly below $v_{i-1}$. At a right exit they are at most $e^{t_i+d}$ by continuity from the left. The upper stop cannot occur first. The bounded log martingale starts at least at $t_i$. Its expectation therefore gives
\[
     0\le -d+2d\,
       \frac{p_{i-1}+e^{-\sqrt B/3}+O(e^{-\sqrt B/2})}
            {p_i+p_{i-1}+e^{-\sqrt B/3}}+o(d).
\]
This proves (7) since $e^{-\sqrt B/3}=o(p_i)$. In particular no assumption on the derivative at a gate boundary is involved.

The steps lying within any fixed number of indices of the dyadic interfaces contribute $o(v_N)$ in total, by (6), monotonicity of $v_i$, and summability of the reciprocal dyadic indices. Tiny steps are summable and exceptional steps were estimated in §4. Summing positive and then negative differences as in N173 gives $\sum_{i<N}|p_i-p_{i-1}|=o(v_N)$. Thus for every fixed mesh, number of neighbors $m$ and tolerance $\xi>0$, there are arbitrarily late nontiny nonexceptional steps with all $|j|\le m$ in the same block and $|p_{i+j}/p_i-1|<\xi$. Indeed the failed indices have total width $o(v_N)$ by bounded overlap of their local variation sums. We can discard $p_i<d\exp(-\sqrt{t_i})$ as well since these are summable for the fixed mesh.

Choose successively smaller meshes $d\to0$, $md\to\infty$, $md\xi\to0$, selecting steps sufficiently far out each time. Let $s_0=e^{t_i}$, $w=p_i/d$, $z_0$ the chosen center with real part $\widehat v_i$. On each fixed compact set of $u$ with $z=z_0+wu$, $b=e^{-z}$ tends uniformly to zero because $v_{i-m}\to\infty$. The mesh lines satisfy $v_{i+j}=\widehat v_i+w(jd+o(1))$ uniformly in the specified range. Choosing the next mesh line to the right as in N173 gives
\[
                |a|\le(1+o(1))s_0 e^{\Re u}                           \tag{8}
\]
for all available roots with $|\eta|\le L_B$. At the center there is a point of height $(1+o(1))s_0$, $\lambda\le s_0e^{-4}$ and $|\eta|\le L_B-10B^{20}$.

On every compact subset of $\Re u>-1$ we have in fact
\[
                        \lambda(b)\le s_0 e^{\Re u}/2.                 \tag{9}
\]
The argument of N173 §5 applies. For a proposed failure at $u_*$ put $q=\max(0,\Re u_*)+1/2$, and run Brownian motion in a sufficiently large fixed disk from $0$ until the line $\Re u=q$ or disk exit. Lift the initial root up to the first of the cuts $R_1,2s_0e^q$ and price $s_0e^{\Re u_*}/2$. The logarithm remains buffered as $w\le C B^3$ after choosing the indices sufficiently large at each fixed mesh. The upper stop would violate (8) while available, the lower cut costs $O(1/t_i)$, and the clipped price oscillation is $o_{\Pr}(1)$ by §2 on the shrinking $b$ disk. For this application use clipping at $\log(s_0e^{\Re u_*}/4)$, with $8e^{q-\Re u_*}<L$; the proof of §2 uses only this strict margin and $T\gtrsim s_0$. Yet the violated fixed holomorphic test for the price extends as an open superlevel from the proposed point to a fixed distance by subharmonicity. The projected path hits it with uniformly positive probability by the tube and winding test of N169 §4. This contradicts the stopped estimates. This proves (9), whence (8) holds for every root in the gate on these compacts.

## 6. The widths shrink even with the angular gate

We detail the step replacing N175. Suppose $w\ge c_0>0$ on a subsequence. Put $v=\Re z_0$. The projected full annulus
\[
                     v\le -\log|b|\le v+c_0
\]
is then covered by a compact $u$ set in $\Re u>-1$, so $\lambda(b)\le C s_0$ throughout by (9). At a fixed sufficiently large anchor $q_*$ the two $H_h(q_*,b)$ satisfy $\log^+|H_h|\le C s_0$ there. On the central half of that annulus Cauchy in $b$ gives $\log^+|\partial_bH_h|\le C s_0+v+C$. Use (4), with $q_*$ chosen so $h^2+1/(4(q_*-c)^2)$ stays bounded away from zero. The extra term is $O(e^{v+C})$. Thus on a circle there the same log bound up to constants holds for $Y_h(q_*,b)$. The single-valued $Y_h$ obeys the maximum bound outwards on the punctured-disk annulus to a fixed ordinary circle. Adding back the logarithmic correction in bounded-sector charts and the regular component therefore gives, for both signs,
\[
       V_h(v+c_0/2):=\log\log M_h(e^{-v-c_0/2})
                                         \le t_i+O(1).                \tag{10}
\]
Here $v=O(B^3)$ and $B\le i=t_i/d$. Choose the indices so far out on each mesh that $v=o(s_0)$ and $\log B=O(\log t_i)$. Changing the fixed anchor is allowed by NPH-4.

Pass to a subsequence with the selected component fixed. Its NTA-6 lower bound $V_h(T)\ge\exp(b_1T)$ for some $b_1>0$ now gives $v=O(\log t_i)$. Use the weakly penalized envelope $G_B$ of N156 for this component (the subscript here denotes the function $1+\log\eta$, not the dyadic block). At the initial actual root $|\eta|\le 2e^B$ gives
\[
                           G_B(v)\ge t_i-O(\log t_i).
\]
Convexity and comparison with any fixed left point make the slope to the right at least $c t_i/\log t_i$. At any $v+c_0/8\le t'\le v+c_0/4$ we therefore have $G_B(t')\ge t_i+c' t_i/\log t_i$. Choose a normal radius there as in NPH-5 and N156 §1, possible since the discarded set has finite length. The local submean argument there supplies a point within $o(1)$ of $t'$ in the real log coordinate with $\Re a\ge c|a|$ and
\[
             |a|\ge c R_1 |1+\log\eta|\,\exp(G_B(t')) .
\]
Indeed the unbounded slope makes the scaled disk covering the chosen phase interval have real width $o(1)$. The true plane and the fixed-anchor rectangle inequality of NPH-4 give
\[
          c'' |a|\le \log M_+(e^{-v-c_0/2})
                                    +O(\sqrt{|a|}+\log(2+|\eta|)).
\]
The terms after the first are $o(|a|)$ by the weak penalty. The first is $O(e^{t_i})$ by (10), whereas $|a|/e^{t_i}\to\infty$. This proves $w\to0$. The use of the lower growth here is on a selected fixed cusp component, with no supposition of a finite-order ideal source.

As in N175, the chosen unshifted centers may be taken with $v=o(t_i)$. For detail, for any fixed fine mesh consider endpoints $N$ where $v_N\ge c t_N$ with a fixed $c>0$. If such endpoints occur arbitrarily late on arbitrarily fine meshes, the increments $p_i/d<c/4$ cost at most a quarter of the total up to such an endpoint. All discarded steps and failed local variation tests have negligible cost along that mesh. Choosing successively later steps on those meshes would yield the forbidden $w\ge c/4$. Thus on sufficiently fine meshes one may take arbitrarily late successful steps with $v/t_i$ arbitrarily small. Alternatively choose the steps to balance the two ratios explicitly: on each mesh where $v_N/t_N$ has limsup below the desired small threshold this is immediate, and any fixed positive lower threshold on infinitely many meshes was just excluded. The gate averaging in §3 is performed separately on each mesh. We also have $\log^+(1/w)\le\sqrt{t_i}$ from the discarded tiny widths. Choose the mesh indices so late that $B=O(t_i^2)$ and $B^{20}$ exceeds the radii and displacements needed in any prescribed finite collection of windows.

## 7. Recentering and comparison of different intersections

As in N173 §6, from the initial point follow the normalized near-maximal martingale in a fixed disk cut by $\Re u>-1/2$. The good upper bound (8) now holds without an availability restriction on every compact subset there. The original logarithm has buffer $10B^{20}$, so it does not meet its gate on bounded projected paths. The lower geometric stop has probability tending to zero by bounded logarithmic stopping. For each fixed $j$ there is positive probability to enter $|u-j|<1/j$ before exiting a disk of radius $2j+5$ cut by that line. At some such hit $u_j$ the height is $(1+o(1))s_0 e^{\Re u_j}$ by the bounded martingale argument. Choose $j\to\infty$ sufficiently slowly that all compact bounds needed here, the gate margins and $j=o(t_i)$ persist. Set $s=s_0 e^{\Re u_j}$ and $b_*=\exp(-z_0-wu_j)$. This establishes (1), (2) and the stated near-maximal center.

Take $L_s=L_B$ and $M_s=B^{20}$. In §3 the cutoff interval is $[\exp(\sqrt B),2\exp(\sqrt B)]$. Hence $\log L_s\le\sqrt B+\log2\le t_i+\log2$ on the selected meshes, and $M_s=o(L_s)$.

By (9) the new center has $\lambda(b_*)\le s/2$. At fixed annulus multiples $C s$ the derivative cost in (1) of NCM23-1 is therefore bounded after division by $s$ by $C_1(1+C^{3/4})$, with $C_1$ independent of $C$; the bounded-sector change from $Y_h$ adds only a regular derivative times a logarithm and has negligible cost. NCT23-02 permits this sublinear dependence. Its proof uses the linear enlargement factor of the cone in (4) of N169, the first record line at $q$ with cost $o(e^q)$, and the same strict initial margin for the growing rectangles. These arguments apply to NCM23-1 by (2),(3) there with the regular corrections of logarithmic cost $o(s)$. All marked paths used from the center, or from a proposed violating root with $|\eta|\le L_s-M_s/2$, remain within the gates on fixed scaled disks. Since $w\to0$, the actual parameter in the NCM23-1 comparison is $\beta=1/w\to\infty$.

For any proposed high root at a bounded $u$ value, use its logarithm chart and the center chart as the two families of NCM23-1. Their lifts over the whole disk have logarithms varying by the common $wu$ and initial values differing by an integer multiple of $2\pi i$. The full cap and short-cost hypotheses hold for all these lifts. The concentration argument in that proof, also when the intersections agree, gives (3). Its opposite real logarithmic constants exclude different intersections. Compactness of the fixed finite list justifies taking subsequences with the two components fixed. In the center chart the high divisor is finite proper and nonempty throughout every fixed disk, by the gap and compact normalization. Within that one logarithm chart the shear coefficient relative to the complementary one is fixed by the cusp logarithm up to an overall sign: in the reference scaled angular family the short cycle has fixed direction and a continuous logarithm lifts the cusp turns, while scale winding contributes only a common sign. The scalar equations thus differ at most by the sign of the weighted plane and its sine layer. N171 §§1–3 applies in this single chart with the following detail. For the growing sign the regular corrections are exponentially small relative to the plane; for two roots on the same local sign use the **same** exact profile including its short and sine terms in the logarithmic derivative step to exclude a zero integer for distinct roots. For opposite signs the integer is odd. The derivative of the exact local profile differs from the common homogeneous logarithmic derivative by exponentially small terms on each growing disk. The estimates (6)–(8) of NCM23-1, followed by the symmetric-square comparison N171 (5), give degree one. Thus the center logarithm does have a high graph. This last argument does not identify sheets from different logarithm translates.

## Limits

For a finite family this selects a window belonging to at least one of its components. The other components need not have high roots in that window. The construction gives **no upper bound** on heights from arbitrarily large logarithmic determinations outside the selected gate and no count across different translations with identical intersection. Even choosing an arbitrarily large finite list does not make the selected windows of different components overlap.

The comparison retains the actual plane exponents with opposite signs, the regular sine term, the angular short period and the entire $1/(q-c)^2$ part of the mixed equation. The angular and rank input to the isolated-pair model already used the original prescribed-incidence exterior. Mixed double walls are not subject to the asserted growth bounds without new estimates for the added illumination. Neither this note nor its dependencies decide the isolated-pair alternative or general strict nesting. Status **INCOMPLETE — OPEN**.
