# NTC39. Fixed angular intersections cannot share a controlled high fiber

This is in the *actual isolated-pair toroidal alternative* of NTG-7, NMQ-1–5, N152 and NPH-1–3. It does not require that the previously selected windows of NCM23-5 for two components meet. The statement is conditional on one common projected **point**, which may depend on scale. The full nested question remains open on this branch.

## 1. Statement and frame

Use $a=r+iz,\ c=-r+iz$, a fixed finite list of the components $V_i$ at the same focus $e$ in NPH-1 with distinct fixed unsigned intersections $m_i>0$. Retain only the large-$a$ section with $|a|\ge R_1$, where $R_1>R+4$ is fixed sufficiently large. Use $b=c-e$ and the actual $\eta=-\log b$ on this section as in NPH-5, including the fixed offset for each component. The unit relating the cusp parameter to $b$ admits a bounded analytic log there. In particular two lifts with the same $b$ move with identical $d\eta$ even if the initial logarithms differ by many turns.

At a common $b$, call a pair admissible for comparison if it consists of

* two points from different listed components, or
* two distinct normalized points (including collision limits with multiplicity) from the same component with **the same value of $\eta$**.

Use the local normalization of the fiber product off its identical-point components, with nonconstant projection in both cases. An admissible pair stays admissible until a height leaves the section. No comparison of two arbitrary different shears of the same angular intersection is asserted.

Let $P_h(q,c)$ be the homogeneous weighted complementary column and $D_h(q,c)$ the regular weighted short column of NCM23-1, $h=\pm k/2$. Put
\[
 Y_h=P_h-\alpha_0\log b\, D_h,\qquad H_h=\partial_qY_h,
 \qquad
 \partial_b H_h=\left(h^2+\frac1{4(q-c)^2}\right)Y_h
                    -\frac{\alpha_0}{b}\partial_qD_h.                 \tag{1}
\]
These are the single-valued tests of NCM23-5 §1, including the actual logarithmic correction. On the once traversed annulus $|q|>R$ and $0<|b|<r_*$ set $\lambda_*(b)$ equal to the least $T\ge1$ for which both signs satisfy
\[
       \log |H_h(q,c)|\le W_T(|q|),\qquad
 W_T(l)=KT+\log(e_{\rm num}T)\,(l^{3/4}-(LT)^{3/4})_+ .              \tag{2}
\]
Here $e_{\rm num}=\exp(1)$, and $L>e_{\rm num}^{15}+R$, $K$ sufficiently large as in N196, are fixed. Use a slightly smaller $r_*$ than the domain of the regular column and all fixed estimates.

**Claim.** There is no sequence of admissible pairs with smaller modulus $s\to\infty$, larger modulus $M$, and
\[
        M\le C s,\qquad \lambda_*(b)\le C s,\qquad
              |\eta_i|\le s^{10^{-5}}\quad(i=1,2)                    \tag{3}
\]
for any fixed $C$. The power in the last test is deliberately small. In particular all fixed powers of $\log s$ are permitted. The condition is on the actual log vector, not a bounded-sector convention.

We spell out how the comparison works, in particular the changes to the pair selection in N195. Allowing every pair of labels in one component would include two different shears, for which N171's nonzero-integer conclusion is unavailable. Barring these pairs while using the original imbalance penalty would invalidate the regrouping in N195 §2. We avoid both problems.

## 2. The moving estimates with the two-period frame

In a bounded-sector frame the two simultaneous equations at a root are
\[
 \sqrt{a-c}\{\exp(h(a+c))+S_h(a,c)\}
                   +\epsilon_i m_i P_h(a,c)+n_iD_h(a,c)=0.            \tag{4}
\]
Here $S_h$ is the entire physical sine contribution, $\epsilon_i=\pm1$ accounts for the determination, and $|n_i|\le C_i(1+|\eta_i|)$. On a continued frame the integer coefficient is constant up to the common signs. The estimate follows from the cusp shear, as in NPH-3 and NCM23-1, not from a bound on the number of previous path segments. For a fixed component and one fixed logarithm chart the actual combination of the two columns is fixed up to the common sign. Indeed the ratio coordinate stays inside one cusp throughout the component, and $\eta$ fixes the net winding there up to the fixed unit. Only the common scale sign may be left. Both $D_h$ and the sine contribution with the weight, and their $q$ derivatives away from the inner edge, are bounded by $\exp(C+C\sqrt{|q|})$.

The following uses (1)–(4).

1. The clipped log-price estimate of N196 holds uniformly at high levels $T$ wherever an actual listed height has modulus between $R_1$ and $LT$ and $|\eta|\le T^{1/2}$, with room to spare in the powers. The fixed-$b$ estimate is that of NPH-4, so the inverse tests of (2) give a locally Lipschitz function with strict superlevels unions of holomorphic modulus tests. Integrate $\partial_qY_h=H_h$ from the anchor (4) on the plateau and then outwards as in N196. The anchor bound after multiplication by $\exp(-KT)$ is bounded, including $(n_i+O(\log b))D_h/m_i$. Beyond the plateau the radial integral divided by the final exponential is bounded by $C(T+l^{1/4})$. In (1) the extra term after the weight is bounded by
\[
                 C\exp(\sqrt T+C\sqrt l-W_T(l))=o(1)
\]
uniformly, by the two powers of $l$ and the plateau. The lower bound on both one-sided derivatives of $W_T$ in $\log T$ in N196 proves the same uniform gradient bound on projected open ranges. Clipping below at a high fixed floor gives this bound wherever the active levels meet the hypotheses. In particular the Green oscillation estimate of NCT23-01, including its exponential tail on a disk, applies on those ranges. Only the clipping and estimates on the open stopped band are needed, as in NCM23-5 §2.

2. Use N191 and N193 with the real part in place of the imaginary part and the one-turn weighted complementary profile in place of the scattered profile. At a starting smaller height $s$, assume $\lambda_*\le C s$ and $|\eta_i|\le s^{1/4}$. Up to the larger stopping bands of those proofs one may impose the additional cutoff $|\eta_i|\le s^{2/5}$ at cost $O(s^{-3/20})$ by the half-plane estimate of NPH-3. The starting compact ranges and all bands here keep $|b|<r_*$ by N152. The starting costs in the enlarged test annuli are bounded by (2), with the difference between $Y_h$ and $P_h$ costing only $\exp(O(\sqrt{|q|}+\log s))$ additively. In the moving estimate use a *homogeneous continued* $P_h$ so there is no forcing error from (1). At a root its log upper bound is
\[
       \max(0,\Re(h a))+O(\sqrt{|a|}+\log s)
\]
and if $\Re(h a)$ exceeds this error by an adequate factor it gives the corresponding lower bound $\Re(h a)-O(\log s)$. In these statements the particles in the finite list use the same complementary column even if their initial short coefficients differ. The mixed equation, the fourth-norm primitive estimate and the bounded inner radius are exactly NPH-6 (16)–(18).

For the quantitative version in N193 take its full annulus and form the continuous $J$ with $Y_h,H_h$ as the two entries of its norm, maximizing over $h$. Thus the first levels are genuine single-valued projected stops. In that note's notation $D=(\log\log s)^d$ with fixed large $d$, the band is $s^{15/16}<|a_i|<Ds$, the random log level is of order $sD^{7/8}$ and the last gap is $\lfloor s^{3/4}\rfloor$. On this annulus replacing the continued homogeneous profiles and derivatives by these single-valued quantities costs $\exp(O(\sqrt{Ds}+\log s))$ additively in fourth norm under the log cutoff. Consequently the sign attaining the final norm has its homogeneous norm at least half the final value, and both homogeneous starting norms on the last interval are at most twice the previous level in modulus. The strip bound before that hit follows from (4) by the interior mean inequality, allowing $O(\sqrt{Ds}+\log s)$ instead of $O(\log s)$. The last-interval clock estimates (3),(4) of N193 apply unchanged to the single-valued stops. The same drift budget $O(s^{13/20})$, martingale tolerance $s^{7/10}$ and weight removal apply to the homogeneous column for each moving root. The anchor errors above are $o(s^{3/4})$. This gives the same real-part agreement $O(s^{9/10})$ at the enlarged hit, and the terminal second moment estimate in N193 §3 by the identical strip and lower-band tests. The additional log cutoff probability times $D^2$ is negligible. In particular, writing $\Delta=a_1-a_2$, the common-motion bound
\[
 \Pr\{\sup|\Delta-\Delta_{\rm start}|>\epsilon s\}
                               \le C_\epsilon(\log s)^{-2/3}          \tag{5}
\]
holds to the stops of N193 for each fixed choice of the two powers of $\log\log s$ there. For a bounded initial ratio the initial $\Re\Delta=o(s)$ follows by the same stopped second moment. No predicate on the equality of radial signs has been imposed.

3. Whenever $\lambda_*\le Cs$, there is a root of modulus $O(s)$ and all logarithms used are $\le s^{2/5}$, integration of (2) from the root and use of (4) gives on any other root of modulus $\le C' s^{1+1/20}$
\[
                         |\Re a|\le C'' s.                            \tag{6}
\]
Indeed the price on that whole band is $KC s+o(s)$, and the regular terms and short coefficients are negligible in log relative to $s$. This is a bound for both signs, and the initial height in this statement gives a bound for the common complementary column. The value of the sublinear correction in (2) matters for (6).

The compact stopped-band continuations above are on the NMQ normalization, using NPH-1–2 and N152. In a fixed occurrence away from $b=0$ the two local normalizations above the same $b$ give the paired lift, avoiding countably many critical values after the start. Compactness in both height bands and the opposite annulus precludes loss of a lift at ordinary coordinates. A finite stop without interior compactness through $b=0$ has probability zero by polarity. With the lower height cut large the annulus in $x(a)$ in NPH-1 covers the whole section, and the alternative exit through a cusp circle is excluded there. All uses of Brownian motions with a common projection are in its own clock before the stops.

## 3. Pairs at every large scale with a moderate actual logarithm

Assume a sequence (3) exists. We first produce an admissible pair at every sufficiently large score level, with a useful upper bound on its log lift. This step prevents a fast growth of the radii in the later block construction. Call a pair available when $\lambda_*(b)$ is at most the smaller modulus.

Increase $C$ to at least 1. From a late initial pair run until the larger modulus reaches $10(C+1)s$, with lower cutoff $s^{15/16}$. The probability of the lower cutoff tends to zero by the annular test. By (5), with high probability the smaller modulus at that hit is above $5(C+1)s$. By clipping below $T=(C+1)s$ in §2.1 and using the shrinking disk of the projection from N152, the price there is at most $2(C+1)s$ with probability tending to one. Impose also $|\eta_i|\le s^{2\cdot10^{-5}}$, whose loss tends to zero by the half-plane bound. Select one such available pair of ratio at most 2.

Fix a small $\varepsilon>0$, to be specified below. From an available pair with smaller modulus $S$, ratio at most 2 and both logarithms of modulus at most $S^{1/4}$, repeat a step to larger modulus $20S$. Impose the same lower cutoff $S^{15/16}$, the displacement bound $|\Delta-\Delta_{\rm start}|\le S$, price at most $2S$ by clipping at $S$, and the two log cutoffs $S^{2/5}$. With probability at least $1-\varepsilon$ this step succeeds, uniformly for all sufficiently large $S$. This follows exactly as in the initial step, since $20<L$, and with displacement $\le S$ the larger modulus at the stop exceeds the smaller by at most $5S$. Thus the next smaller modulus is between $15S$ and $20S$, the ratio is at most 2, and availability persists. The probability statement includes failures at earlier stops.

Write $S_0$ for the initial available smaller modulus, $t_j^0=\log S_0+j\log15$. Demand in addition after each step $j$ the two stronger log limits
\[
                       |\eta_i|\le \exp(0.0002 t_j^0)
\]
at that stage. At stage zero these hold with room by choice of $S_0$. All stages are on *one* projected path until failure, so the cost in the original probability of violating this extra bound at stage $j$ is at most $C_2 S_0^{0.00003}\exp(-0.0002 t_j^0)$ by the half-plane bound from the initial available pair. In this estimate reaching the next stage is a restriction on the event, not a conditioning. With $P_j$ denoting survival probability after $j$ steps,
\[
       P_{j+1}\ge(1-\varepsilon)P_j
                    -C_2 S_0^{0.00003}\exp(-0.0002t_{j+1}^0).
\]
Take $-\log(1-\varepsilon)<0.0001\log15$, and then $S_0$ sufficiently large. Dividing by $(1-\varepsilon)^{j+1}$ and summing gives $P_j\ge (1-\varepsilon)^j/2$ for every $j$. No positive probability of success forever is claimed.

For $0<p<1$ use
\[
 x=\log\min|a_i|,\quad y=\log\max|a_i|,\qquad
             F_p=-p^{-1}\log(e^{-px}+e^{-py}).                       \tag{7}
\]
In particular $x-p^{-1}\log2\le F_p\le x$, and the two derivatives are nonnegative, with sum one, the smaller-height derivative at least $1/2$. The Hessian bound in labeled log coordinates is $Cp$. **There is no imbalance penalty.** For each fixed $p$ and sufficiently large $t$ choose among the successful first $j$ steps the first smaller modulus reaching $\exp(t+p^{-1}\log2)$, taking $j$ large enough. It overshoots by at most a factor 20. We obtain an available pair with
\[
 F_p\ge t,\qquad y\le t+O_p(1),\qquad
 |\eta_i|\le\exp(0.0003t),\qquad v:=\log(1/|b|)\le\exp(0.0003t).
                                                                    \tag{8}
\]

## 4. Two buffered gates and the inverse widths

Use a fixed mesh $t_i=id$, $0<d<1/8$. Use blocks $B\le t_i<1.01 B$ with consecutive $B$ in ratio $1.01$. In each block impose
\[
  y\le U,\quad \max|\eta_i|\le L',\qquad
 U\in[1.03 B,1.04 B],\qquad L'\in[e^{0.1 B},2e^{0.1 B}].
\]
The log gate uses the two lifts of a pair. Let $v_i(U,L')$ be the minimum of $v$ among available admissible pairs satisfying these gates and $F_p\ge t_i$. By (8), for sufficiently late blocks it is finite and at most $\exp(0.0004 B)$, even with gates smaller by the buffers below. It is attained by local properness, using the closed normalized collision limits and the compact ranges at a minimizing sequence. The function is nonincreasing in both gates. Choose $U_B,L_B$ simultaneously for all indices of the block such that
\[
  0\le v_i(U_B-\epsilon_B,L_B-L_B^0)-v_i(U_B,L_B)
                \le e^{-0.002B},\qquad
   \epsilon_B=e^{-0.004 B},\qquad L_B^0=e^{0.01B}.                   \tag{9}
\]
Indeed integrate the two successive monotone differences over the independent uniform gates. Their summed expectation over the $O_d(B)$ indices is at most
\[
  C_d B e^{0.0004 B}
                \big(e^{-0.004B}/(0.01B)+e^{-0.09B}\big)
                       =o(e^{-0.002B}).
\]
Both sequences of gates are increasing between blocks sufficiently late.

Put $v_i=\inf_{j\ge i} v_j(U_{B(j)},L_{B(j)})$, $p_i=v_{i+1}-v_i$. Then $v_i\uparrow\infty$ by N152. Discard the steps $p_i\le e^{-0.001B}$, of finite total width. Otherwise $v_i=v_i(U_B,L_B)$. Choose the minimizer of the smaller gates from (9) and denote its real log position by $\widehat v_i$ and moduli by $s_i,M_i$. Then
\[
 \widehat v_i-v_i\le e^{-0.002 B}=o(p_i),\quad
       t_i\le F_p<t_i+d,\quad
       X_i:=\log s_i=t_i+O_p(1),\quad M_i\le s_i^{1+1/20}.             \tag{10}
\]
The score bound uses $\widehat v_i<v_{i+1}$ and the next gates. Call this index exceptional if the chosen point has price $\lambda_*\ge e^{-4}s_i$.

Work in the $z=-\log b$ plane from this point until the line $v_{i+1}$ or the earlier stops of N195 §§1–3. We give all changes relevant to the estimates there.

* Use the additional displacement limit $e^{0.009B}$ in $z$, costing $O(p_i e^{-0.009B})$ by half-plane harmonic measure, before the right line. This keeps both actual logarithms within the gates. The clipping estimate in §2.1 applies with floor $s_i e^{-5}$, stopped at active prices as in N195, since the smaller root stays below $e^2s_i$ until its upper stop. The imposed log gates are far below $s_i^{1/4}$.
* If $M_i/s_i\le(\log X_i)^{12}$, use (5) to the cutoff $s_i^{15/16}$ with displacement tolerance $s_i/10$ and a larger fixed power of $\log X_i$. The annular lower loss is $O((\log\log X_i)/X_i)$. The larger height cap is inaccessible on these good paths. At the upper stop of the smaller modulus $e^2s_i$ the other modulus is at least $\max(e^2s_i,M_i-(1.1+e^2)s_i)$, hence at least $M_i/3$. The negative-power mean log (7) increases by at least $(2-\log3)/2>d$.
* Otherwise keep the initial larger label within a fixed sufficiently small relative tolerance of $M_i$. In addition, if $\log M_i\ge1.02B$ use displacement tolerance $\epsilon_B M_i/10$. By (6) the real-part strip has width $O(s_i)$ up to the prescribed price and height stops. In this last case $M_i/s_i\ge\exp(0.009B)$ eventually at fixed $p,d$, so even the narrower tolerance divided by the width tends to infinity exponentially. The strip loss is $O(X_i^{-2})$ in both cases, by the strip exit estimate of N191. Below $1.02B$ the upper gate has ample room. Thus the upper gate is respected on all good paths, including the approach to the right line. The lower cutoff at fixed $R_1$ costs $O(1/X_i)$ by the smaller annular motion. At upper stop $e^2s_i$ the increase of $F_p$ is greater than $d$ by (7).

In particular the price increase by $1/4$ in the log clipping of N195 §1 or these early failures are required to make the upper stop possible before the right line. The two labels stay admissible, since within a component $d\eta$ is common. These checks give the early failure $O(t_i^{-2/3})$ apart from price and the negligible log displacement. On a left line at any fixed large $v_*$ the two heights would be bounded by N152, so the same lower-stop estimate covers that exit by increasing the lower cutoff in the annular calculation.

We recall explicitly the width and packing consequences. Put $Q_i=p_i/(p_i+v_i-v_*)$. The shift in (10) is relatively negligible in this exit probability. The price failure costs $C e^{-v_*}Q_i+C e^{-v_i}\min(1,\sqrt{p_i})$ by the strip decomposition of N173 §2 as used in N195. The initial displacement from the right line is at most $p_i$ and at least $(1-o(1))p_i$, so the same half-disk upper bounds and geometric sums hold. The log displacement costs $o(Q_i)$ using $v_i\le e^{0.0004B}$ and the next bound in (8), also at a block end. Absorbing the price term for $p_i\ge e^{-v_i}$ gives
\[
                 p_i\le C v_i t_i^{-2/3}+e^{-v_i}.                    \tag{11}
\]
For an exceptional step set
\[
           r_i=c_0\min(t_i^{2/3}p_i,\sqrt{p_i e^{v_i/2}}).
\]
For small fixed $c_0$, (11) gives $r_i\le v_i/100$ and $p_i/r_i\to0$. As in N195 §2, reaching the line $v_i-l$, $r_i\le l\le4r_i$, before the right line has density at least $c p_i/r_i^2$ on an interval of length $8r_i$ centered vertically at the start. This uses the strip Poisson formula, unaffected by (10). The failure bound from N173 (8) has the terms $O(t_i^{-2/3})$, $O(p_i e^{-0.009 B})$, and for price oscillation either $O(e^{-v_i+4r_i})$ when $r_i\ge1$, or $O_A(e^{-v_i}r_i)+O(p_i/(A r_i))$ when $r_i<1$. Take $A$ large and $c_0$ small. The remaining line mass is at least $c p_i/r_i$; the line density upper bound gives length $\gtrsim r_i$ there, or $\gtrsim\min(1,r_i)$ on the cylinder after division by the number of wraps of the indicated interval. Thus the projected set
\[
 v_i-4r_i\le\Re z\le v_i-r_i,\qquad
                  X_i-5\le\log\lambda_*(e^{-z})\le X_i+1
\]
has cylindrical area $\gtrsim r_i\min(1,r_i)$. There is bounded overlap at fixed $p,d$ simply because $X_i=t_i+O_p(1)$. **No joining of the two larger labels from different motions is made.** Ordinary area and area weighted by $(1+\Re z)e^{-\Re z/2}$ give
\[
 \sum_{i<N,\ \mathrm{exc}}r_i\min(1,r_i)=O_{p,d}(v_N),\qquad
             \sum_{i\ \mathrm{exc}}e^{-v_i/2}r_i^2<\infty .
\]
By $p_i\le C(r_i t_i^{-2/3}+e^{-v_i/2}r_i^2)$ this implies exceptional widths $o(v_N)$, using $\sum t_i^{-4/3}<\infty$ for $r_i\le1$ and $t_i^{-2/3}\to0$ for $r_i>1$. Fixed neighborhoods of block interfaces have total width $o(v_N)$ by (11) and the geometric growth of $B$.

At a remaining step away from interfaces use the two lines $v_{i-1}-e^{-0.0015B}$ and $v_{i+1}$. Stop also at smaller modulus $e^{-2}s_i$ and when the larger ratio to its start exits $[1/100,100]$. In the small-ratio case of the bullet list the latter is negligible by (5) and the triangle inequalities of N195 §3, while for the large ratios the strip bound applies. The clipped price stays below $e^{-15/4}s_i$ with probability tending to one up to these stops, by the shrinking projected disk. All successful pairs are available. At the left line the score is $\le t_i-d$ by its strict location before $v_{i-1}$ and the same gates. At the right it is $\le t_i+d$ by continuity from the left, and the lower-height stop also lowers it by more than $d$ as in N195, using (7). Both labeled logs have bounded stopped displacements, since for ratios above 20 there is no interchange before the stops on the controlled displacement ranges; one can explicitly stop at a fixed labeled log displacement bound if necessary. Taylor expansion of (7) and harmonicity of each labeled log up to the bounded stops give expected terminal score at least $t_i-Cp-o(1)$. With $Cp<d/2$ this implies
\[
           p_i\le(1+C'p/d+o(1))p_{i-1}+O(e^{-0.0015B}).
\]
Indeed the right exit probability is $(p_{i-1}+O(e^{-0.0015B}))/(p_{i-1}+p_i+e^{-0.0015B})$ on the unrestricted strip. This proof only needs the center score at least $t_i$, not equality.

Summing the positive and then negative changes gives the total-variation bound of N195 §4, with summable extra errors. As there, take a sequence $d\downarrow0$, numbers $J$ of neighbors with $Jd\to\infty$, relative tolerances $\xi$ with $Jd\xi\to0$, then $p\downarrow0$ sufficiently small for each choice, and indices sufficiently late that $pX_i\to\infty$ and $1/p=o(B)$. There are arbitrarily late nontiny nonexceptional centers with all widths in this neighborhood within relative $\xi$, in one block. Indeed the failed variation tests have total width at most $(2J+2)/\xi$ times the total variation, and we can make its limiting ratio to $v_N$ arbitrarily small. At these centers use $z=z_0+w u$, $\Re z_0=\widehat v_i$, $w=p_i/d$. Then $b(u)=e^{-z}\to0$ on compact disks because the left mesh neighbors escape. By the mesh bounds and (9)–(10),
\[
 F_p\le t_i+\Re u+o(1)\quad\text{for every available admissible pair
 satisfying the block gates},\qquad
 F_p(0)=t_i+o(1),\qquad \lambda_*(b(0))\le s_i e^{-4}.                \tag{12}
\]
For the first bound take the next mesh line strictly to the right of the point in question. The logarithm motion on any fixed disk is $O_D(w)=o(e^{0.009B})$ by (8), using indices sufficiently late for each mesh. Thus all labels in the two actual center logarithm charts retain a large log buffer. Only $b(u)\to0$ locally uniformly, hence $b'(u)\to0$, is needed, without a positive lower bound on the width.

## 5. Two actual logarithm charts in the comparison

We give the details connecting (12) to proper divisors. This is where both the restriction on regrouping and the height gate must be enforced a second time. All limits here are on fixed disks followed by diagonal selection. Put $s=s_i,M=M_i,r_i=M/s$ and pass to a subsequence with a fixed choice of components and either $r_i\to r<\infty$ or $r_i\to\infty$.

For bounded ratios, let $A_j=\lim a_j(0)/s$, $|A_1|=1,\ |A_2|=r$. The difference $c_0=A_1-A_2$ is purely imaginary by §2.2. For unbounded ratios put $A_1=\lim a_1(0)/s,\ A_2=\lim a_2(0)/M$, and pass to a limit $\gamma\in[1/2,1]$ for the derivative of (7) in the smaller log. By (6), $A_2$ is purely imaginary. In the half-plane $\Re u\ge0$ the witness conclusions of N197 §§1–2 now read
\[
 \begin{array}{ll}
 (a_1-a_2)/s\to c_0,\quad a_1a_2/s^2\to A_1A_2 e^{2u}
                                                & (r<\infty),\\
 a_1/s\to A_1 e^{u/\gamma},\quad a_2/M\to A_2    & (r_i\to\infty).
 \end{array}                                                        \tag{13}
\]
These are at witnesses approaching each proposed parameter, with the corresponding uniform-in-probability version on stopped local motions.

Here is the argument with the gates included. Use
\[
 f(x)=\min(\sqrt r\, e^x,e^{2x})\ \text{in the first case},\qquad
 f(x)=e^{x/\gamma}\ \text{in the second}.
\]
At a witness in (13) the smaller modulus is between $s f/5$ and $6s f$ with room, by the product and difference inequalities in N197 §1. In the disk of radius $1/100$ about this witness stop on leaving $[s f/10,10 s f]$ in the smaller modulus and at price $s f/20$, starting with limsup price at most $s f/40$. Here $f$ is evaluated at the limiting center. Use also the fixed larger cutoff $100(1+r+f)s$ in the bounded case, with the displacement control (5). In the other case the larger displacement is $o_{\Pr}(M)$ by (6) and the planar strip test. If the original $\log M_i\ge1.02B$, require additionally displacement $o_{\Pr}(\epsilon_B M_i)$ in that case. This holds because $s_i/(\epsilon_B M_i)$ decays exponentially in $B$, with any fixed enlargement of the strip constant. One stops at an adequate small fraction of the buffer to justify the estimate, and a finite number of steps uses a negligible part of the buffer in probability. In the complementary range the cap has ample room even for fixed enlargements of $M_i$. The log buffer is retained by (12). Thus the upper score bound in (12) really applies up to the stops. The price oscillation from the clipping floor $s f/40$ tends to zero in probability by §2.1.

For bounded ratio the score displacement is $\tfrac12$ times the log of the modulus ratio of the products, up to $o(1)$, by (7) and $p\to0$. For unbounded ratio it is $\gamma$ times the smaller log displacement up to $o_{\Pr}(1)$. The stopped holomorphic martingales
\[
   \frac{a_1a_2}{s^2 A_1A_2}e^{-2u},\qquad
   \frac{a_1}{sA_1}e^{-u/\gamma},
\]
respectively, are bounded, start at $1+o(1)$ and have modulus at most $1+o_{\Pr}(1)$ by (12). Their squared terminal distances from 1 thus tend to zero in expectation. The maximal inequality and the product and difference estimates prevent an early height exit with nonvanishing probability. This permits passage to a witness near every point of the disk of radius $1/200$ by a Brownian tube and then a diagonal limit. Continue in finitely many steps with nondecreasing limiting real parts. An excess of the price above $s f/20$ at any point of the smaller disk would give a fixed-test strict modulus superlevel reaching out of the larger disk by subharmonicity, encountered with probability bounded below by a Brownian winding tube, as in N197 (3). Thus the deterministic price bound there holds. This argument is local in $u$, even when two points in this plane have the same $b$.

Translate to the right by an integer $j$ at a witness near $j$. For bounded ratio rescale by $s\sqrt r\,e^j$, and in the other case by $s e^{j/\gamma}$, keeping $M$ and multiplying the new $u$ displacement by $\gamma$. First hold $j$ fixed, then let it tend to infinity sufficiently slowly. The restarted motions on every compact disk have the same estimates by the deterministic price bound, allowing backward steps with clipping and stops $0.065 s f$ and $0.08 s f$ as in N197 §2. For fixed $j$ and disk, arbitrarily high probability is obtained with finitely many steps by continuity of the projected Brownian paths. The product after translation stays near its nonzero normalized value, so the square root chosen at the center persists along the path as the difference divided by the new scale tends to zero. Writing $s,M$ for the new scales, we obtain on such paths
\[
 \begin{array}{ll}
           a_1/s,\ a_2/s=\zeta e^u+o(1)&(r<\infty),\\
           a_1/s=\zeta e^u+o(1),\quad a_2/M=\xi+o(1)&(r_i\to\infty),
 \end{array}                                                         \tag{14}
\]
where $|\zeta|=|\xi|=1$, together with a deterministic $\lambda_*(b(u))\le C_D s$ on each fixed disk, and $M/s\to\infty$ in the second case. In the narrow-cap case preserve the stronger $o(\epsilon_B M_i)$ displacement from the original larger point. These assertions follow first for each fixed neighborhood and fixed number of steps, then by sequential compactness and diagonal choice as in N197 §2. All buffers just verified hold through this choice.

Now fix a disk and choose a path in (14) enclosing it by a subpath in a slightly larger disk, using a tube with a transverse crossing. **Keep only the actual logarithm chart of each witness**, with $\eta$ continued as the affine log over the $u$ disk and component fixed. These two charts can coincide. A candidate from either chart is covered by the same log bound. On the surrounding path (2) and the value (4) at the smaller witness bound the complementary column in both entries by $\exp(C'_D s)$ throughout the annulus $R+1\le |q|\le C' s$, also up to $2M$ in the unbounded case. The constant $C'_D$ can be independent of any fixed enlargement $C'$ for sufficiently late indices by (2). This bound extends inside by the maximum principle in $u$ at each fixed $q$, using the single-valued $Y_h$. Hence (4) bounds every candidate's real part there by $C''_D s$ in these ranges.

On the surrounding path every candidate of modulus $\le2C's$ in the retained charts satisfies
\[
                          |a|\le (1+o(1))s e^{\Re u}.                 \tag{15}
\]
Indeed in the bounded case replace one witness of the corresponding chart by a violating candidate, keeping the other one, and in the unbounded case pair that candidate with the larger witness. The resulting pair is admissible even when both are in the same chart, and is available by the strict price margin of the witnesses. The change in score for a violation by a fixed factor has a strictly positive lower bound by (7) and (13)–(14). The witness score differs from the upper bound (12) by $o(1)$, first for each fixed translation $j$ and then diagonally. The replacement satisfies the upper gate since all fixed multiples of $s$ are far below it. This proves (15). In the unbounded case it suffices to retain the smaller chart for (15) if the larger one is different.

There is no root of modulus $C's$ in the smaller charts inside for sufficiently large fixed $C'$. Run the projected Brownian motion from such a supposed root to displacement $C's/4$ or exit to the surrounding path. The real-part strip bounds the former probability below $1/2$ by choosing $C'$ sufficiently large, while the latter without such a displacement contradicts (15). Compact-band lifting as above is sufficient. On the subrange below this separating circle (15) now holds inside by the maximum principle applied to $ae^{-u}$ on the normalization, using a compact superlevel to exclude escape at the lower cutoff.

For the unbounded case we still need a graph near $M$. Let $\delta_i=1/20$ except in the narrow-cap case, where $\delta_i=\epsilon_B/20$. Thus $\delta_i M/s\to\infty$. On the surrounding path the larger witness is at distance $o(\delta_i M)$ from its original center $a_{2,i}$. No second point in its **own component and same logarithm chart** is within $4\delta_i M$ of this center there. Indeed both would be below the height gate by (9). They would form an available admissible pair with score at least $\log M-p^{-1}\log2-O(1)$. This exceeds the witnessed score at the same point by a quantity tending to infinity, by integrating the smaller derivative $\ge1/2$ in (7) from the witnessed smaller log up to $\log M-O(1)$. Here the translation is fixed first, then sent to infinity slowly. Test now the circle of radius $2\delta_i M$ about $a_{2,i}$ inside the surrounded region. The strip and displacement test with displacement $\delta_i M/2$ as above exclude it. The enclosed larger divisor is finite proper and has degree one by the count at a regular point of the surrounding path and continuation across that path. Indeed one may choose a regular boundary point and keep the same separating circle in a neighborhood by compactness; the count is locally constant there. Alternatively perturb the enclosing path in the open set with the same separation and count. The maximum principle gives the uniform larger asymptotic in (14) for this graph.

For the small divisor(s), (15) and the original derivative costs supplied by (2) at the new center meet the concentration hypotheses in NCM23-1. The proof there uses the upper bound along tracked lifts and the near-maximal witness, first on any fixed enlarged disk. We may take the separating circle $C's$ beyond all needed trial bounds, increasing $C'$ slowly by diagonal selection. A sufficiently high tracked lift above a fixed power of $s$ cannot cross that circle. The field motion is homogeneous for $P_h$, with short and sine terms only in the root tests (4). The affine logarithm charts have $b\to0$ uniformly on compact disks and $b'\to0$. This is all that is used of the shrinking displacement in NCM23-1: the opposite clock is bounded in expectation by $C_D\sup|b|^2$, and the derivative in the weighted equation is $c'=b'$. If the chart has a long winding, the coefficient of the short term in a continued frame is its constant initial one (changing by at most a multiple of the logarithm displacement when compared to bounded-sector frames). Its log cost is $o(s)$ by the gate. The normal concentration (4) there therefore makes the region above $s^{1/2}$ a nonempty proper finite divisor in each required chart on every fixed disk. The witnesses ensure nonemptiness. No assumption on properness across arbitrary shears was used.

In the bounded case, two different components now contradict NCM23-1 (7)–(9): using the two opposite real powers, the real constants in the two calibrated logarithms differ by $(4/k)\log(m_1/m_2)$ while their difference tends to zero. If both witnesses are in the same chart, the scalar combination of columns is fixed up to a common sign. The degree-one argument of NCM23-5 §7 using N171 then excludes a second height, counting collision multiplicities. In that argument two roots with identical relative sign use the *same exact* profile, so the zero integer is impossible for different points: in the growing disk the scalar root is simple, and two identical normalized germs with the identical mark are one germ on the reduced component. Opposite signs give an odd integer. The symmetric-square argument of N171 applies with the squares of $i\pi n/h$ now all nonpositive, still with one strict sign for different labels. In the unbounded case the same argument gives a single small graph in its own chart.

## 6. Opposite tests for very unequal height graphs

We have the two graphs in (14), denoted $A,B$ for the smaller and larger, with fixed angular intersections $m_A,m_B$ and $M/s\to\infty$, $M\le s^{1+1/20}$. Their marks use the common homogeneous complement $P_h$, with independent short multiples. The estimate (1) of N199 on the initial derivative of this column holds up to any fixed multiple of $M$ by (2) and the short bound. Both graphs have $\log(2+|\eta|)=o(s)$. We explain the changes in N199 in detail because an additive error across the large distance would be insufficient.

Fix $h=\pm k/2$. On a ray of bounded $u$ length the initial derivative propagated to its end is estimated by (2) of N199, using $P_h$ as the homogeneous profile and its *actual value at $A$* as forcing. Indeed
\[
    (\partial_q P_h)_u=b'\left(h^2+\frac1{4(q-c)^2}\right)P_h .
\]
The homogeneous moving lower limit in its primitive acts on an annulus of path diameter $O(M)$, inner radius $\asymp s$. Splitting at a fixed inner point, the fixed-limit Volterra evolution has double factorial series majorized by $\exp(C\sqrt{\sup|b'|\,M v})$ over length $v$, and the changing-limit part acts on the inner subannulus of path diameter $O(s)$ with bound $C s\sup|b'|$. The variation-of-constants estimate is therefore $\exp(C\sqrt{M v}+o(s)v)$ for homogeneous propagation, with the corresponding convolution for the forcing, exactly as in N199 §1. The weighted complementary profile is single-valued on the large $q$ annulus. At $A$ its value is bounded by a constant times the weighted plane plus $\exp(o(s))$, by (4).

Choose the growing rectangle of N199 §1 in which $\Re(hA)$ increases to the right at speed at least $c_*s$ and dominates the incoming derivative cost on the final subrectangle. This is possible for each sign by $A/s\to\zeta e^u$ and the initial bound $\le C_1s+o(s)$ independent of the annulus enlargement. As in (3) there, integrating the convolution over this final reach with $C\sqrt{M v}-c_*s v/2\le C'M/s$ gives
\[
       \sup_q |P_h(q,c(u))/P_h(A,c(u))|
                           \le\exp(C'M/s+C'\log s).
\]
All regular errors in (4) on the earlier reach are $\exp(o(s))$ before comparison with the exponentially large plane there. On a fixed disk inside the final rectangle let $\phi=\log P_h(A,c(u))$ with a local determination. By the exact anchor (4),
\[
 \phi=h(A+c)+\tfrac12\log(A-c)-\log m_A+i\pi l_A+O(e^{-c_*'s})
\]
for some integer $l_A$ with local choices of the weight. In particular $\phi'=h A'+O(1)$ on a smaller disk. Set $l=h b'/A'$ and $P_h(q,c)=\exp(\phi+l(q-A))F(q,u)$, so $F(A,u)=1$ exactly. As in N199 (4), with $V=h^2+1/(4(q-c)^2)$ and $D=\phi'+l'(q-A)-lA'$,
\[
       (F_q)_u+D F_q=-l F_u+(b' V-l'-l D)F.
\]
Thus $\Re D\ge c's$, $|l|+|l'|\le C/s$, $|b'V-l'-lD|\le CM/s^2$. The Cauchy estimate and final horizontal integration on a disk shrunk by $2s^{-1/4}$ give
\[
    \sup |F_q|\le e^{-c''s^{3/4}}
            + C(s^{-7/4}+M/s^3)\sup_{\rm larger}|F|.
\]
After integration from $A$ over $O(M)$ this multiplies the larger-disk bound by $O(s^{-7/10})$. Iteration on order $s^{1/4}$ nested disks removes the original $\exp(O(s^{1/20}+\log s))$ loss; on a fixed inner disk $F=1+O(s^{-7/10})$ over the full comparison annulus.

At $B$ this makes $|P_h(B,c)|$ exponentially large on the scale $s$, since $|l(B-A)|=O(M/s)$. The sine and short terms there cost only $\exp(o(s))$, so (4) at $B$ forces the weighted plane there to be exponentially large as well. Taking the ratio of the two anchor equations gives
\[
 h(1-b'/A')(B-A)+\tfrac12\log\frac{B-c}{A-c}
                =\log(m_B/m_A)+i\pi l_h+O(s^{-7/10})                 \tag{16}
\]
on that disk. The integer includes all weight and angular signs. The same logarithm of the ratio can be used for both tests, choosing the determination near $\log(M/s)+\log(\xi/\zeta)-u$ on larger fixed compact sets. The left side is holomorphic on each such set, bounded by $C_Ds^{1+1/20}$, and the integer has the same order bound by evaluation in its disk. Three circles centered on the growing disk, with sufficiently large fixed outer radius so the outer interpolation weight is less than $1/4$, transports (16) with $o(1)$ error to zero, for both signs separately. Addition and taking real parts gives
\[
                   \log(M/s)=2\log(m_B/m_A)+o(1).
\]
This contradicts the unbounded ratio because the list is fixed. This finishes the proof of the claim.

## 7. Nonvacuous price and scope

For each fixed component the actual outward height test of NCM23-4 can use the stronger (2) at its successful hits of $|a|=s$, except for conditional probability tending to zero. To check the tail, first estimate through $10s^{1.49}$ on an annulus with an inner radius slightly smaller than $R$. Run the first stage to $s^\theta$ with $0<\theta<1/4$ using weight $\mu=s^{-0.495}$. Its drift and bracket bounds are $O(s^{2\theta-0.99}+s^{0.99})$ and weight removal costs $O(s^{0.995})$. Thus for fixed $\theta$ the first-stage log error is $o(s)$ except for probability $o(1/\log s)$ by the same maximal estimates. In the second stage of NCM23-4, with $\mu^2=\max(\delta_s,s^{-1/2})/s$ and the opposite-radius bound $\delta_s\to0$ there, weight removal still costs $o(s)$ and the conditional expected drift and bracket are $o(s)$. The lower-return error on the successful path costs at most $\theta+o(1)$; send $\theta$ to zero as in that note. The log gate $(\log s)^3$ costs $O((\log s)^{-3})$ before conditioning. This gives the price bound through $s^{1.49}$ at $T=C_3s$ by interior mean, with $C_3$ fixed sufficiently large. The homogeneous derivative is converted to $H_h$ as in §2.

For the remaining dyadic $l=2^j s^{1.49}$, $j\ge0$, use the full stopped path with $\mu=l^{-1/3}$ on the enlarged annulus through $10l$. The expected drift and bracket are $O(s^2 l^{-2/3}+l^{2/3})$. Their sum relative to $l^{3/4}$ over these annuli is $O(s^{2-1.49(17/12)}+s^{-1.49/12})=o(1/\log s)$. The ordinary initial and short costs $O(\sqrt l+\log s)$, the root cost $O(s+\log s)$ and the weight-removal cost $O(l^{2/3})$ are all $o(l^{3/4})$. The maximal estimate and interior mean thus prove (2) beyond the earlier radius too. This shows price control for every fixed component separately, even at simultaneous first-height tests with a common $a$. It does not make their $c$ values the same.

The proof uses the prescribed opposite **real** exponents in (4), the exact weight, the primitive angular intersections and the logarithmic correction (1). An added entire incident density may have exponential growth in these comparisons; the actual mixed-wall example is not subject to the regular sine estimates as a bound for such an added incident term. There has been no continuation through a deleted point and no replacement of the physical Helmholtz problem.

In particular this proof does **not** say that all high fibers consist of a single point. It says that two selected components with different fixed intersections cannot contribute to the *same* controlled fiber at comparable height and moderate actual log cost, or that the same log chart of one selected component cannot contribute twice under these conditions. Different logarithm lifts within a single component, or unrestricted changing components, have not been identified. The missing assertion for a contradiction is the production of such a common controlled fiber from the actual toroidal normalization. No overlap of windows and no yes/no determination of the full nested problem follow just from the argument here. **INCOMPLETE — OPEN.**
