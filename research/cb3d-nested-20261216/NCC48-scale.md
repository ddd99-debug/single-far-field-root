# NCC48-05. A common scale bound for the actual pressure and the angular derivative

On a first unpriced step as in NCC48-03 put $s_i=-\log|X_i|$, $a_i=\psi(X_i)$, $w$ the last output angular variable, $\Im w=S$, $c=\psi(Y)$. Let $z$ be the penultimate angular coordinate with $\Im z=r$. For each of the orders $m=1,2,4$ use the original scalar forms of NCC48-03, or reductions by regular identities on the same chart. Write the actual equality as
\[
                      B\,dc=\sum_{i} b_i\,da_i.                    \tag{1}
\]
Here $B=TP$ for order one, $B=\lambda-dA/dc$ for order two, and $B=R_4/K$ for order four in that note's conventions. At order two the quotient has the genuine expressions in §3 of that note, on the selected history. Use only members with the indicated representation, with the same failure selection rule as there. The assertion concerns every late time of the path.

Set $d_i=s_i|\psi'(X_i)|$ and $d_c=S|\psi'(Y)|$. For the terminal angle coordinate charts, the omitted factors $|X_i|,|Y|$ are bounded above and below by fixed constants. Then
\[
             d_c |B|\ \le C \sum_i |b_i|\,d_i .                    \tag{2}
\]
No subpower factor occurs here. In fact if $B_0(t)$ denotes the frozen holomorphic approximation of the intrinsic multiplier at this center from NCC48-03 §3, then for a fixed small relative disk $|w'-w|<\epsilon S$,
\[
        d_c\sup_{w'} |B_0(\psi(Y'))|\le C\sum_i |b_i|\,d_i .        \tag{3}
\]
One uses $B_0(c)=B$ at the center. When reducing (1) retain this intrinsic multiplier, changing only the regular combination on the right. In particular the hyperbolic speed on the true motion satisfies
\[
       \rho=\frac{r|w_z|}{S}\ \ge\
        c_0\,\frac{|\sum_i b_i(a_i)_z|}{\sum_i |b_i(a_i)_z|}.        \tag{4}
\]
This is stronger than extracting occasional cancellations from non-univalence: the angular speed cannot be extremely small at **any** late time without a correspondingly accurate cancellation in the true pressure equation.

## 1. Trial and the displacement budget

As in NCC48-03 use the actual terminal motion in a finite support, with a monitored event retaining its current chart, joint circle termination for the lows and all the eventual bounds of that note and its dependencies. Restarts and constants can be chosen from countable lists. We estimate at an adapted late center, and may first take rational times with strict margins. High conditional probability of continuing the event along the terminal path is used only to ensure the existence of suitable fresh paths. All probability estimates for the trial Brownian motions themselves are unconditional after the current state.

Run a fresh joint motion until output departure from a buffered relative angular disk $|w'-w|<\delta S$, physical state buffer stops or genuine loss. Choose $\delta$ for the intrinsic estimates of NCC48-03 §3. A completed output Brownian path has a fixed positive probability $p$ of surrounding $|w'-w|\le 2\epsilon S$ by a loop before departure for a suitable small $\epsilon$. On trajectories remaining in the monitored event there can be no earlier loss or stop before relative disk departure since the full path continues to the circle with that output. Initial failure of the event on a fresh future has probability $o(1)$ along the actual path.

For each low $i$, the probability of a displacement $K_1 d_i$ of $a_i$ before these stops is at most $C K_1^{-\beta}$, for some absolute $\beta>0$ and fixed large $K_1$. In fact by Koebe the initial distance to $L$ is comparable to $d_i$. In physical Brownian time the projection must avoid the nondegenerate connected continuum $L$ throughout. Across successive disjoint concentric annuli around its start, beginning a fixed multiple of the initial distance away, there is a universal positive chance of a Brownian loop separating the rims, which would hit $L$. Stop at $K_1 d_i$ well below $\operatorname{diam} L$ for the given fixed $K_1$ and all late centers. Applying the strong Markov bound on a geometric sequence of annuli proves the estimate. This is the same physical estimate used in N349. Choose $K_1$ to make the sum of the exceptions smaller than $p/8$.

The combined low quadratic clock on the monitored path after the center is $O_*(S^2)$, since the other supports have depths at most $C S$ there. Regular state values have remaining oscillation $O_*(S)$ by N347 as in NCC48-03 §2. Throughout, an $O_*(S^j)$ error may use $S^j\exp(C E(N))$ with $E(N)=o(N)$ from NPR47-07, increasing $C$ finitely many times. A regular coefficient therefore changes by $O_*(S)$ on the requested monitored trajectories. All Itô estimates below can first stop at the fixed chart stops, clock cutoff and those adapted oscillation thresholds. If a coefficient difference is $O_*(S)$, its integral against any low differential is $O_*(S^2)$ in sup with arbitrarily small exceptional probability, by the stopped isometry and maximal inequality with larger exponential constants. No drift term is introduced by analytic changes of variable. This reasoning does not bound variation by total arclength of a Brownian path.

## 2. The intrinsic multiplier

Write $B_{\rm mov}$ for the true scalar in (1) along the trial. We need
\[
                 \sup |B_{\rm mov}-B_0(c_{\rm mov})|=O_*(S)          \tag{5}
\]
up to the stops on the monitored trials, with an additional exceptional probability as small as desired. For order one this follows from $P=G'+E$, $T,E$ regular and the intrinsic $G'$ envelope on the relative output disk. For order two, when $G'$ is regular on the finite support, $G''=O_*(1)$ there, and
\[
    dA/dc=T P_2/(\lambda T p_2)
\]
has the frozen approximation of NCC48-03 §3 with the same bounds. When instead $dA/dc=\Theta$ is regular on the pair given by NPR47-05, simply freeze $\Theta$ at the center. In either case $\lambda=(G'^1+E^1)/p^1$ has the required approximation.

At order four freeze the two opposite bases $u,a$ as in NCC48-02 §4 and take $B_0=\widehat R_4/K_{\rm center}$. The estimates (2) of that note hold. In $\widehat P_j-P_j$ for $j\le4$ the common top derivative cancels and the remaining intrinsic derivatives are at most $O_*(1)$. Hence all those differences cost $O_*(S)$ by changes of the regular coefficients. The marked graph derivatives $h_j$ on the two tests differ by $O_*(S)$ since the marked arguments are in the regular chart and the frozen test changes by $O_*(S)$ over the relative disk. For the slope one needs a better bound. At a true zero the opposite derivative vanishes, and $dA=\lambda dc$ gives exactly
\[
                d(\widehat h_1-h_1)
                       =(\widehat h_2\widehat P_1^1-h_2P_1^1)\,dc .
\]
The coefficient costs $O_*(S)$, so the integral from the center costs $O_*(S^2)$ after the small probability exception of §1. This suffices against the $O_*(S^{-1})$ fourth jet. All other terms in the scalar residual difference cost $O_*(S)$ as in NCC48-03. Both $R_4$ and its hat are $O_*(1)$ here: the actual bound follows on the monitored path from NPR47-05 or NPR47-06 according to the choice of histories, and the hat then from the difference. Alternatively keep $K_{\rm mov}$ on the right of (1) when applying the argument and divide the final bound by the nonzero center pivot. Its regular variation suffices in either formulation. This proves (5).

## 3. A loop in the output

Let $\mathcal B$ be a primitive of $B_0$ on the physical output disk. It is defined on the entire disk image by the buffered single-variable calculations. Integrate (1) and use §1 and (5). Apart from the stated exceptions, at every time before departure on retained trajectories,
\[
      |\mathcal B(c_{\rm mov})-\mathcal B(c)|
         \le K_1 \sum |b_i| d_i+O_*(S^2) .
\]
The $b_i$ on the right are center values. Indeed all differences of coefficients against the low differentials contribute $O_*(S^2)$ as above. The sum is at least $S^{1+o(1)}$ by earlier comparability, the regular nonzero coefficient pivots and NPR47-07. The error is therefore absorbed with a fixed constant. The total exception can be made less than $p/2$ on the tail by first choosing the constants in the stopped estimates. There exists a surrounding loop with this bound. The maximum principle in $w'$ followed by Cauchy on the enclosed disk and distortion of $\psi$ proves (3), hence (2). This is a test on the whole intrinsic output disk without a single-valued inverse there.

The proof applies at all sufficiently late rational times on fixed monitored events. The intrinsic calculations and (2) are continuous at retained ordinary centers, so passage to all late times follows with a fixed slack. For (3) shrink the relative radius slightly if needed and use the fixed determination of the frozen tests in the buffers. Finally the earlier slopes satisfy $|(a_i)_z|\asymp d_i/r$ by positive pricing and $|c_z|\asymp d_c\rho/r$. Insert these in (1) and (2) to get (4).

No reverse inequality for the pressure scale in (2) has been proved. This comparison still permits an exceptional set of recurrent low-speed windows accompanied by genuine cancellations. The absolute output normalization here uses the actual pressure expressions of NCC48-01 to NCC48-03.
