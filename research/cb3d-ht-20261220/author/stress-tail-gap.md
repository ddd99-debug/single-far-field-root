# Comparing the two directed tests to the localized lower bound

This is an author-side check of [directed.md](directed.md) and [directed-tail.md](directed-tail.md) against §10 of [tilted-integrated.md](tilted-integrated.md), denoted by D. The directed estimates are additional author arguments. This note gives no review verdict. Use their exact physical hypotheses, in particular D's matched common-center graphs, and keep (304) at the chosen maximizing point. It is not implied by D(42).

## 1. Which amplitude can be eliminated?

Write $q=R^{.01}\log R$, $Y=x-x_*$, $t=|Y|/R^2$, and distinguish the polynomially weighted room norm $M_p$ of (305) from the stretched exponential room norm $M_s$ of (316). Use $V_p,V_s$ for their weights, $V_0$ and $B$ from (305), and $H$ from (316). In the common exterior $Z$ equals the true total, and on either room $w$ equals the corresponding true total. Both extensions have zero trace. Consequently
\[
 H-1=\max\left\{\sup e^{-t^{.15}}|w|,\ \sup e^{-t^{.15}}|Z|\right\},
 \qquad H\ge \exp(c_0 q)
\]
by D(42). Also $\log S\ge c_1 q$ by (306) and D §10. D(42) is a lower bound on the maximum of two quantities.

In fact (305) **forces growth in the common exterior itself** under (304). The elementary weight inequalities are
\[
 \sqrt{V_p(Y)}\ge c (1+t/\gamma)^{-200}
      \ge c R^{-20}(1+t)^{-200},
 \qquad
 \sqrt{V_0(Y)}\ge c(1+t)^{-200}.
\]
For the first, $h_p\ge-C(1+t/\gamma)$, and $e^{\operatorname{arsinh}(-a)}\ge c/(1+a)$ for $a\ge0$. Both weights vary by bounded factors on unit balls by (307). The zero-extended fields satisfy
\[
 |w(Y)|\le C\|w\|_{L^2(B_1(Y))},\qquad
 |Z(Y)|\le C\|Z\|_{L^2(B_1(Y))}
\]
by the submean inequality for the squared harmonic lifts. This applies to $Z$ too since its trace is zero and its own-side derivatives are bounded at fixed geometry up to the seams. The local $V_0$ integral of $|Z|^2$ is at most $2B^2$, using the supremum before transverse integration. Since $\sup_{t\ge0}e^{-t^{.15}}(1+t)^{200}<\infty$,
\[
 H\le 1+C R^{20}M_p+C B
      \le C R^{22}+C R^{19.90} B.                                 \tag{A}
\]
The second inequality is (305). For large $R$ the polynomial is negligible compared with $H$. Hence
\[
 B\ge c R^{-19.90}H,\qquad
 \sup_{Y}(1+t)^{-198}|Z(Y)|\ge c R^{-21.90}H\ge \exp(c_2 q).
                                                                    \tag{B}
\]
Indeed $B$ is at most $C R^2$ times the indicated supremum. In the squared norm the residual weight is bounded by $C(1+|y|/R^2)^{-4}$, whose integral in two dimensions is $O(R^4)$. The power 198 is only a convenient choice. This localization has a polynomial weight. It need not identify the point supplied by (42). The estimate also implies a growing unit-ball norm of the common exterior total by the same submean inequality.

Substitution in (316) eliminates $H$ in favor of $B$:
\[
 M_s\le C R^2 + C\big(S^{-1/3}+e^{-cR^{.012}}\big)B,\qquad
                   M_s/B\le e^{-c_3 q}.                            \tag{C}
\]
The fixed powers of $R$ are absorbed since $S\ge e^{c_1q}$. Also $R^{.012}/q\to\infty$. This direction of the comparison leaves the exterior term uncontrolled from above. In particular $(B)$ gives a lower bound on a still larger quantity; it cannot supply the upper bound needed for absorption.

For clarity $V_s\le C V_p$, with no useful uniform converse. If $h_p\ge-20$, this follows from $V_s\le1$. Otherwise the square-root term in the numerator of $h_p$ changes by at most $10R^2$ upon switching the scale to $R^{.64}$. Thus $h_s\ge\frac12 R^{1.36}|h_p|$ and $V_s$ is bounded by $C(1+|h_p|)^{-400}$. Reversing this inequality would invalidate a comparison of the two room norms.

## 2. Where a large room amplitude could still lie

The same submean estimate and (317) imply
\[
           |w(Y)|/H\le C e^{\Phi(h_s(Y))/2} M_s/H .
\]
Directly from (316), $M_s/H\le e^{-c_4 q}$ for large $R$. The corresponding estimate holds also for $|\beta|(B_1(Y))$ and the local Newton potential in D(3), after enlarging the ball by a fixed factor, by D(2)–(3). Therefore if a fixed fraction of $H$ is achieved by $e^{-t^{.15}}|w|$, the point must obey
\[
 \Phi(h_s)\ge c q,\qquad h_s\ge c q^4,\qquad
                  |Y|\ge c R^{.58}(\log R)^4.                     \tag{D}
\]
The second inequality follows by inverting $\Phi^4=h_s+\sqrt{1+h_s^2}$, and the last by $h_s\le C(1+|Y|/(\gamma R^{.64}))$. In particular the lower bound on $H$ cannot be assigned to a room point in the central ball $|Y|\le\gamma R^{.64}$. The location permitted by (42) is much larger.

For such a large room point one also has $P(Y)\le C R^{.47}\log R$ by the same nested cutoffs as in D(22). Here is the check for the additional location assertion. If $D'=P(Y)>0$, a ball of radius $cD'$ about the point lies strictly above the score $P_*$, with all radial centers at radii at least $c_0R$. There is no requirement $D'\ge R^{.49}$ for the angular partition itself: its disks have that radius, their centers are on the cutoff support, and multiplying the angular cutoff by the spatially supported test keeps the product supported inside that test. The angular lower bound $cR^{-.94}$ and D(13) therefore contract the norm by $C l R^{.47}/D'$ at each step between two balls of fixed small relative radii, whenever the inner one contains the unit ball. Choose $l=\lfloor c' D'/R^{.47}\rfloor$ for small $c'$. Relative to $H e^{t^{.15}}$, the initial norm is bounded by $C(1+D')^{3/2}\exp(C(D'/R^2)^{.15})$ by subadditivity of the power. Thus once $D'\ge C'R^{.47}\log R$ with $C'$ sufficiently large the contracted norm on the unit ball is $o(1)$ relative to that amplitude, uniformly in $D'$. This contradicts the submean estimate. In view of (D) this possible room point is on the low-score side $P(Y)\le\gamma |Y|/2$.

## 3. Checking the actual power of the chart error

One can remove the $S^{-1/2}H$ term of (316) by retaining the sizes before rounding the errors. This is an author-side refinement of that calculation, with the same comparison and choice of scales. It still leaves the longitudinal tail.

### 3.1. Size of the physical field near the selected radius

In the proof of (306) retain the angular cap in D(18). The surviving backward boxes on scales $s<C_2S$ use radial segments $[s/4,s/2]$ in an angular cap of area $\le C/R$. Bounded overlap gives $\sum P_b^2 J_0\le CS^3/R$ for those boxes. The larger scales were already discarded at cost $o(N)$ in the proof of (306), by angular ineligibility. Thus
\[
                    N\le C S^3/R .                                \tag{E}
\]
For an observation point $x$ with $S/2\le s=|x|\le2S$, the submean inequality bounds $|w(x)|$ by $C\sqrt{N/S}$. By D(1)–(3) the scattered correction $F^s=Z-p$ satisfies
\[
 |F^s(x)|\le C\sqrt{N/S}
             +C\int \frac{|w(x')|}{\sqrt{1+|x-x'|^2}}\,dx' .
\]
Indeed apply D(3) for distance below one, and use the first estimate of D(2) with $(1+|x-x'|^2)^{-1/2}$ for the rest, cutting off outside all the occupied regions at fixed geometry. Its Laplacian is nonpositive. By Cauchy–Schwarz against $r|w|^2dx'$ the squared integral term is bounded by
\[
 N\int_{S^2}\int_{a_*}^{b_*}
       \frac{r\,dr\,d\omega}{1+(r-s)^2+rs|\omega-\hat x|^2}
            \le C N\,\frac{\log(2+s)}s .
\]
Here $\hat x=x/s$. For $s/2\le r\le2s$ the integrand is at most $Cs/(1+s^2|\omega-\hat x|^2)$ and outside that range at most $C/s$. Each radial interval has length at most four. Integrate using the chordal angular variable with area element $2\pi u\,du$. For $|Y|\ge S/2$ the penalty in $H$ beats the global $CS^3$ bound since $S$ exceeds every fixed power of $R$. Thus
\[
             H\le C\left(1+S\sqrt{\log(2+S)/R}\right).              \tag{F}
\]

### 3.2. Which steps really cost an additive inverse power of $S$?

In the proof of (316) keep a tail symbol $e_R=C e^{-cR^{.012}}$, allowing any fixed polynomial in $R$ before decreasing $c$. The tails in (318) are in fact of this kind times $H$, since $(D_0/L)^{1/4}=R^{.015}$ and the high-score cutoffs decay faster. The kernels and off-window estimates in §§3–5 of [directed-tail.md](directed-tail.md) use only these tails or Gevrey bounds. In particular $\sqrt{T\delta^2}=R^{.015}$. It remains to separate the coordinate errors there.

1. In (321) the displacement of the test in the pressure integral costs at most
\[
                   C T^{-1/2}(D_0^2/S)M .
\]
In the notation of (313), $|G_0(\Theta(Y))-G_0(Y)|\le C T^{-1/2}(D_0^2/S)\sqrt V D(y)$ by the gradient estimate and weight comparability. Pull the positive majorant $\sqrt V D(y)$ back to the physical chart and insert a cutoff on a slightly larger ball. Its physical derivative is bounded by $C\sqrt V D(y)$ on that ball, since $|\nabla\log V|=O((\gamma L)^{-1})$ and $|\nabla D|\le C\delta D$. By the second estimate of D(2), the weighted energy of $w$ and the single radial interval of length at most four, its pressure integral is $\le C M\|D\|_2$. This is the same majorant calculation as in (312). Hence this error is already absorbed by $C T^{-1/2}R^{-1/4}M$. The chart Jacobian and metric estimates inside the weak equation are relative errors on the same tests. For (322) only the upper bound on the positive majorant is needed, with $\lambda\le C$ in the chart.

2. In (323), changing coordinates in the weighted mass of $v$ costs
\[
       C\big(D_0/S+D_0^2/(S\gamma L)\big)M^2+C e_R^2 H^2
\]
by (317), the Jacobian, and (318) outside the inner cutoff. The first coefficient tends to zero. There is no standalone $S^{-1}H$ loss here. The weighted one-dimensional deficits in (321) use $O(S^{-1})$ times the local energy when freezing the radial volume, and the seminorm argument there for the varying weight. These also preserve the stated relative bounds. Thus (321)–(324) can use $e_R H$ in place of $\mathfrak e H$, retaining the relative terms as written and changing constants.

3. In the last $Z$ sampling, $Z$ vanishes at the image points and its gradient has unweighted norm at most $C D_0^{3/2} H$ in the ball of radius $10D_0$ by the stated energy test. Indeed the envelope factor on this ball is bounded and the volume is $O(D_0^3)$. The interpolation between the identity and the chart costs $C D_0^2/S$. The averaging kernels, including their one derivative, have bounded $L^1$ norm. The receiver $V\bar f_0$ has unweighted $L^2$ norm at most $C T^{-1/2}M$ by (321), since $0<V\le1$. Thus the last physical change of samples contributes at most
\[
          C T^{-1/2}D_0^{7/2} S^{-1} H M
                       = C R^{2.295} S^{-1}H M .
\]
The receiver is supported in the indicated window before shifting. All shifts have length at most $6T$ and stay inside the enlarged ball. There is no additional summation in the shift variable beyond the kernel $L^1$ norm.

Consequently the absorption giving (316) yields
\[
           M_s\le C R^2+C R^{2.295}S^{-1}H+e_R H .
\]
If $\log S\le R^{.012}$, (F) bounds the middle term by $C R^{2.295}/S+C R^{1.795+.006}\le C R^2$. If $\log S> R^{.012}$, its coefficient is $\le C e^{-cR^{.012}}$. Combining the two cases and then using (A) gives
\[
 \boxed{\displaystyle
       M_s\le C R^2+C e^{-cR^{.012}}H
                 \le C'R^2+C'e^{-c'R^{.012}}B .}                  \tag{G}
\]
The second inequality adjusts constants to absorb $R^{19.90}$ and $R^{22}$. In particular a room response $M_s>2 C R^2$ in the first inequality would require $\log H\ge c' R^{.012}$, hence $\log S\ge c''R^{.012}$ by (F). Nothing here supplies that room lower bound. The direct conclusions (A)–(D) only used the existing (316) and are independent of this refinement.

## 4. Numerical ranges left by the inequalities

Here are scalar consistency checks, **not** putative fields, domains, or counterexamples. Let $q=R^{.01}\log R$ as above and take $A>0$ larger than the fixed lower-bound constants. Choose the following orders of magnitude:
\[
 \begin{array}{c|c}
     \text{quantity} &\text{size}\\ \hline
     p_0 &1\\
     S &e^{10A q}\\
     H &e^{A q}\\
     N,\ \mathcal V,\ \text{smaller normalized solid volume} & S^{5/2}\\
     M_s &R\\
     M_p &R^{.6} H\\
     B &R^2 H
 \end{array}
\]
These sizes obey (42)–(43) at the level of amplitudes and volumes, (305), (316), and even (A)–(G). In particular $S^{-1/2}H$ and $e^{-cR^{.012}}H$ both tend to zero. The large lower bound in (42) is compatible with a small $M_s$ even when both additive leakage terms tend to zero.

The different norms can have these disparate scales without any conflict in their weights. Take $e=-e_3$ for a numerical direction check, and consider an offset $Y$ in the negative first transverse direction of size $R^{.90}$, with local $z=0$. It lies on the low-score side. The penalty in $H$ is $1+o(1)$ as a multiplicative factor and the polynomial weight $V_p$ is bounded below by a fixed positive constant. In contrast $h_s\asymp R^{.36}$ and $\sqrt{V_s}\le e^{-cR^{.09}}$. This still holds within a transverse radius $R^{.6}$ and fixed vertical thickness at that offset. A room amplitude of order $H$ measured over that size of region would cost order $R^{.6}H$ in the old norm and $o(1)$ in the new one. The old exterior norm allows a factor $R^2$ relative to an amplitude on transverse scale $R^2$, since it takes a vertical supremum before integration. These observations only compare the weights. They assert no existence of a compatible pressure or true geometric realization at the example sizes.

If instead $M_s$ itself is assumed large, the large-$S$ alternative is nonempty at the numerical level as well. For instance take $H=\exp(R^{.02})$, $S=H^{10}$, the same volume orders, $M_s=H^{1/2}$, $M_p=R^{.6}H$, $B=R^2 H$. Then $M_s/(H e^{-cR^{.012}})\to0$ for every fixed $c>0$. Hence a lower bound on the total response alone, even stronger than (42), does not reverse (G).

The first missing comparison is an upper bound of the exterior amplitude by the smaller-window room norm with a loss below the reciprocal leakage factor, or an independent obstruction to such large exterior responses. For example $H\le R^C(1+M_s)$ with fixed $C$ would close the estimates by (G) and (42), as would a corresponding upper bound on $B$ by (A). Neither follows from the two weight choices. A proof covering all tilted supports would also have to handle the absence of (304).
