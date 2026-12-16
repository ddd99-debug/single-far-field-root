# NEL55-04. A renewed two-time depth bound on the adverse stretched-exponential sequence

Use NEL55-03. Fix any genuine global price
\[
           f(\psi(X))\le (P+o(1)) B(X),\qquad 0<P<\infty,
\]
available by NLS45-09. Take $\Delta>0$ valid in N446 part 1 and put
\[
                    b=P^{-1}+\Delta\log\lambda .
\]
One can use any slightly smaller $\Delta$ or smaller $b$. Fix any $0<r\le1$ and an arbitrarily small fixed error $\tau>0$. On the sequence (1) of NEL55-03, outside $o(p(n))$ on the event of $S_n$, there is a time up to $S_{rn}$ when the root has short value $\ge (1-\tau)rn$ and a low vertex $V$ of generation $O(H)=o(n)$ with
\[
             (b-\tau)rn\le B(V)\le(1-b+\tau)rn .                  \tag{1}
\]
Every input on its prefix has the same lower bound. The first such observation is available as a stopping time. In particular a failure of the proposed exponent $a$ requires $b\le1/2$. This comparison is on a *rare-hit* sequence. It does not require divergence of any fixed polynomial moment, a positive normalized mass of an unweighted high excursion, or a new assumption on the depth behavior of an individual orbit.

## 1. A common word and true prices at the earlier records

Use $n$ as the unit for logarithmic prices and all the notation of NEL55-03. Fix a mesh $\delta>0$ much smaller than $r$, $br$ and $\tau r$. We may suppose $b\le2$ since the initial and final depth bounds of NEL55-02 already give a contradiction for $b>2$ by N446. Take NEL55-03 for the absolute root level $rn$, the smaller absolute level $(1-\rho)rn$, and all the positive signed mesh levels $sn$ with $s$ an integer multiple of $\delta$ up to $r$, together with the corresponding absolute levels. Here $\rho$ is sufficiently small relative to $\tau$, $b$ and the band constants of N450. Keep both sign tests. Shrink the constant in $J=\lfloor\epsilon H\rfloor$ as needed. The word in NEL55-03 carries at least $cJ$ high parents at every tested time by actual continuation.

At an absolute level $sn$ each low through generation $J$ has at that hit
\[
                     B\ge b s n-o(n).                              \tag{2}
\]
In fact N446 part 1 gives a further low continuation through generation $\lfloor\Delta s n\rfloor$, an event of exponentially small exceptional cost for this fixed positive $s$. At its last point use the global price and $f=sn+o(1)$. Going back to the earlier vertex adds at least $(\lfloor\Delta s n\rfloor-J)\log\lambda-O(1)$ since $B=-\log(2t)+O(t)$ at these small heights. This proves (2). Through the rest of the path the physical clock square root of each such low is at most $e^{-(b s-\zeta)n}$ for any fixed small $\zeta>0$ by N416 §1 on the same compact-started lists. The log height gambler bound keeps $B\ge (b s-\zeta)n$ thereafter as well. Decrease $\zeta$ after fixing $\delta$, and take the first depth attainment just below the asserted lower bound in applying N416. All errors are exponential per launch and there are only $\exp(o(n))$ expected launches. The absolute first hit of $sn$ occurs before or at either single-sign first hit of this level. Consequently the same clock cap holds **from** the signed observation when it occurs by $S_{rn}$, on the actual word, without requiring a separate linear-length signed tree. The same argument from the absolute $(1-\rho)rn$ hit gives the left bound in (1) throughout the final band.

Let $\omega$ be the sign opposite the growing high leaves at $S_{rn}$. The following estimate is for every low in this word and every time $u$ on the last continuous band of the root between $(1-\rho)rn$ and $rn$:
\[
  \sup_{1\le |q|\le2}
      |Z_\omega(x_i(u),q)-Z_\omega(x_i(u),q_0)|
             \le \exp\big((R+5\delta)n\big),\qquad
  R=\max\left(2\delta,\ \max_s (s-b s)\right).                      \tag{3}
\]
The second maximum uses signed $\omega$ mesh hits at or before $S_{rn}$. Allow a mesh endpoint just above $r$ for the upper history bound. The observations used here are ordinary first hits. Test both choices of $\omega$ before selection.

Here is the stopped argument. Until the first signed hit $\delta n$ all corresponding short histories are below $2\delta n$, by the uniform one-sign upper test of NEL55-03. Between each attained signed mesh hit and the next or $S_{rn}$, those short histories are at most $(s+2\delta)n$, by the same test with sufficiently small ceiling slack. After the first signed hit the common low word of NEL55-03 is present and persists. Earlier signed hits prior to the existence of part of the final word cannot be used without that result. For each fixed exterior $q$ use
\[
  d\partial_q Z_\omega(x_i,q)
      =\left((k/2)^2+\frac{1}{4(x_i-q)^2}\right) Z_\omega(x_i,q)\,dx_i .
\]
The weighted cosine on the short annulus is controlled by both determinations of the same short entry. As in N418 §1, the difference in (3) and its tangential derivative on the two test circles have integrands bounded by $Ce^{(s+2\delta)n}$. Apply the stopped square maximal estimate with the clock from (2) for this $s$, integrating in test arclength and then using one-dimensional Sobolev evaluation and the maximum principle. The exceptions at slack $\delta$ are exponentially small per launch. The starting value at the first mesh hit is bounded by $C e^{2\delta n}$. The finitely many increments and the conditional estimate applied up to **all** times of each segment prove (3), also before the first mesh hit if needed. Compact clock and coefficient stops use the fixed bounds, with no conditioning on the final outcome. Profiles can be taken on continued determinations on the exterior annulus, where the common weight is single valued.

## 2. Absolute price at every low vertex on the last band

The low tree from $S_{(1-\rho)rn}$ persists and has the same labels at $S_{rn}$. On the last continuous band the full low and high dichotomy and per-entry comparisons hold throughout by N450 §1 and N456, now at scale $rn$ with $J=\epsilon H=o(n^a)$. The strip upper bound $K nJ$ and all pressure and separation errors can be taken at cost $o(p(n))$ by the choices of NEL55-03. At $S_{rn}$ choose two high parents along the word with joint small low physical distance and high displacement difference $O(n)$ by the box argument of N456, since the word has $cJ$ high parents and the transverse high width is $O(nJ)$. At all times in that last band the members of the pair and the intervening low vertices are present with these labels. The growing sign is constant there.

For every sufficiently small fixed price slack, N414 (1)–(3) apply at every tested time on this band. Use the degree fixed after choosing that slack, with radii enlarged to $C nJ$. To check the enlarged range, the part before the fixed exponential cutoff of N414 §1 costs $C(1+\delta' n)+O(\sqrt{nJ}+\log n)$ by N454, where $\delta'>0$ is chosen sufficiently small for the slack. Since $J=o(n)$ this is at most the remainder allowance for large $n$. On the terminal kernel the polynomial increase in radius is absorbed by the original exponential cutoff and the Cauchy tail for fixed sufficiently large degree. The low-leg separation in N414 §2 holds with the stronger $e^{-D_n/2}$ of N456. All the needed estimates on this retained list have exponential cutoff and length errors or the gap cost of N456, summable over the lists relative to $p(n)$. Use first violation with strict slack for continuous observation, as in N450. No length bound for all possible radial paths at the same point is required.

At a band time, estimate the **nonconstant** Laurent coefficients of the N414 polynomial on $|q-x_i|=3/2$ by (3). This circle lies within the short annulus. The strict positive-power triangular inversion of N414 (5),(6) bounds the terminal moments of every retained leg by $C e^{(R+6\delta)n}$, taking the remainder slack below $\delta$. On the actual low edge the two free anchors therefore sum with their incidence factors to $O(e^{(R+7\delta)n})$ by the two-leg formula and N418 §2. Here the earlier parts and corner have arbitrarily small log exponent by the fixed cutoff choice, the separation cost in all fixed powers is $e^{o(n)}$, and the true cosine is bounded at a low-edge zero by the weighted plane and sine. At the first high parent, evaluation of its opposite cosine at its high output has modulus $e^{o(n)}$ by the actual opposite plane and the genuine entire sine estimate. The nonconstant Laurent coefficients bounded above and the polynomial radius imply the same $O(e^{(R+7\delta)n})$ bound for its constant term and therefore for its short price. Chaining over the $O(J)$ intervening low vertices gives
\[
           1+\sup_{1\le|q|\le2}|Z_\omega(x_i,q)|
                             \le e^{(R+8\delta)n}.                  \tag{4}
\]
This holds at **every** time on that band. In particular a free large additive constant at one vertex cannot be neglected using only (3), and was removed using a genuine high endpoint.

## 3. A moving band contradiction

Assume all low vertices of the selected subword throughout this last band have $B>(R+14\delta)n$. Starting from that first depth attainment on each compact launch, their physical clocks have square roots and their displacements have sizes at most $e^{-(R+13\delta)n}$, with the usual exponential errors. If $R$ depends on which signed hits occur, test the finitely many possible values first. By (4), N414 (2),(3) with slack below $\delta$, and the enlargement just checked, the opposite subtracted partial derivatives are bounded by $e^{(R+10\delta)n}$. Their stochastic increments give the opposite incidence comparison (6),(7) of N450 with error $O(e^{-c_\delta n})$. Specifically use the capped physical clocks at these depth passages, retaining only the specified bounded integrands as in N450 §3. The gap estimate and the separated cutoffs give constant incidence choices on the last band. Take the supremum from the earlier cap start, not a conditional estimate from a last visit, and take area means for exterior tests over the enlarged rings of polynomial area. This covers every subinterval of the retained band.

The strong-sign high comparison has the same relative exponential precision as in N450 (5), since $R+13\delta$ is positive and fixed. The separation and diameter tests on the selected pair are those of N456. The frozen opposite comparison uses the true opposite sine and the full Laurent polynomial of degree $\lceil\log^3 n\rceil$ with the $O(n/\log^2 n)$ log remainder of N450 §4, as extended in N456. This latter approximation uses the earlier cutoff $\exp(-n/\log^2 n)$, independently of the fixed cutoff used to prove (4). Its error probabilities are $o(p(n))$ since $H=o(n^a)$. Thus N448 in its enlarged form gives a contradiction. It follows that an actual low on the band has $B\le (R+14\delta)n$.

Using $s\le r$ in (3) gives $R\le\max(2\delta,(1-b)r)$ if $b\le1$. For $b>1$, $R=2\delta$ would already contradict the lower bound from (2) at the absolute band start. First take the band width $\rho$ sufficiently small and the mesh $\delta$ sufficiently small to make the price and lower-bound slack less than $\tau r$. The fixed cutoff and history slacks can always be decreased afterward. This proves (1). For the first-observation assertion, test all currently active vertices to depth $J$ by the closed inequalities in (1), the root threshold and the indicated prefix lower bound. The event of finding such a vertex is detected at a stopping time by the same launch and localization argument as N450. The use of the selected word and the final continuous band proved existence only. No future labeling is used as the starting law of a fresh trial.

The whole argument uses the strict exponent slack in $H=o(n^a)$ with $a<1$. It does not provide the same estimate for a merely sublinear $H$ arbitrarily close to $n$.