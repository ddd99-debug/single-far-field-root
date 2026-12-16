# NBM30. Common motion through a genuine low edge with two high ends

Use the actual one-axial-puncture setting, fixed two-sign test and the probability law $\mathbb P_*$ of N213, normalized by the earlier high count $\alpha_n$. Put $m=L n$, $M=Bm$, $L,B>1$ fixed. Choose the levels simultaneously for N213, N215, N217 at these fixed multiples and the two ratios $m/n,M/n$, as permitted there. Write $v=\log m$ and $\alpha=\alpha_m\sim\alpha_n\sim\alpha_M$. In particular $1/\alpha=O(v)$.

On the actual marked edge $(X,Y)$ from N215 let $\rho_j$ denote the first hit of $K_j$ by either coordinate after the old high is chosen at $\tau_n$. Use $x=X_{\rho_m}, y=Y_{\rho_m}$. Suppose on a set $\mathcal E$ measurable at $\rho_m$ there are actual jointly zero marked edges
\[
                         A-x-y-C
\]
with the following bounds, imposed only at that stop:
\[
 |x|,|y|\le1/4,\qquad
       \left|\frac{k}2 |\Im D|-m\right|\le C_*m^{0.94},\qquad
       |D|\le2m^{1.01}\quad (D=A,C).
\]
Both initial imaginary parts have the same sign. Make any measurable choice of the two outer marks from the stopped data. The existence conditions of N219 on the simultaneous event imply these bounds. If that event used auxiliary future tests, take the measurable superset requiring only the actual stopped witnesses. We work on a sequence with
\[
                   \mathbb P_*(\mathcal E)\ge c\,\alpha/v
                                                                    \tag{1}
\]
for fixed $c>0$. If there is no such sequence, this argument makes no assertion of overlap.

Continue these same four coordinates along the original projected motion to $\rho_M$. With conditional probability tending to one given $\mathcal E$, both outer coordinates remain above modulus 1, both middle coordinates reach the final intervals of N217 in their respective projections, and
\[
 \left|\frac k2 |\Im D(\rho_M)|-M\right|\le C M^{0.94}
                    \quad (D=A,C)
\]
with the same final sign. Each sign occurs with probability bounded below, even in the conditional law given the history to $\rho_m$, apart from errors tending to zero in conditional mean. Moreover, writing $\Delta=A-C$,
\[
 \sup_{\rho_m\le t\le\rho_M}
      |\Delta(t)-\Delta(\rho_m)|/m \ \longrightarrow 0,\qquad
          \frac{[\Delta]_{\rho_M}-[\Delta]_{\rho_m}}{m^2}
                  \ \longrightarrow 0                               \tag{2}
\]
in probability given $\mathcal E$. The bracket is for the real part. The same conclusion holds for a finite set of fixed factors $B$, with one conditional initial event and simultaneous selection. In particular it requires neither a regular inverse disk nor small real offsets between $A$ and $C$.

## 1. Projections and path bounds

The projection $X$ is the motion in N213 from the original rotationally invariant annulus density, reweighted at $\tau_n$ by the count above 1 there. Power-small deleted path events stay power small after that reweighting by NFA28-gap, since the expected excess above one is power small and $1/\alpha_n=O(v)$. This remains true after conditioning by (1). Projection $Y$ starts at $|Y_n|>1$. From its first entrance into a fixed small disk about zero before its $M$ contact, it has the usual projected law in its Brownian clock. All the power-small estimates used below hold in this marginal too. In detail, to apply N217 for an arbitrary start $|Y_n|>1$, first run $Y$ to the circle $|Y|=1/2$. Its hitting measure has density bounded by an absolute constant relative to uniform. Both its $M-M^{3/4}$ and $M$ contacts must pass that circle for large $M$. Under the original unweighted rotational start the first hit there is uniform. Mark continuation and the tests concerning the full list on the final interval depend only on the path after this entrance. Apply the resulting domination before conditioning on $\mathcal E$. One may complete either projected motion separately to its own contact after a common stop. As in N213 and N215 these completions give marginal estimates, not new physical incidence data.

The joint extensions up to the geometric and height cutoffs are ordinary continuations on normalized incidence, with the conformal clocks of N135 and N213. In particular a chosen outer edge continues along its own inner coordinate. Polar projection values are avoided by each marginal, also at stops, and countably many possible marks cause no extra deletion. With bounded heights kept away from zero, a premature loss would require the middle projections to diverge or approach zero. Both stop before going through $K_M$. The finite projected paths up to their first contacts avoid zero almost surely. Equivalently on compact bands the stopped lifts extend by local normalization. These arguments also allow the outer edges to continue individually up to their own middle projection's first contact after the joint stop.

Here is a useful pathwise upper bound uniform for all marks. With power-small failure in either unconditioned marginal, at every visited point before or at its first $M$ contact any joint height satisfying
\[
          M_0\le |D|\le M^{1.03}
\]
obeys
\[
                    k|\Im D|/2\le M+C M^{0.52}.                     \tag{3}
\]
Choose the fixed $M_0$ large enough that the middle parameter $b$ must be in the small physical disk of NMA26-price, by R2243. Use the fixed compact start on the ray at $|z|=C_0\ell_M$ as there, decreasing the required upper bound on $|b|$ so that all relevant points are on the later side of that initial circle by exterior distortion. For $1-|z|\ge M^{-2}$, the conformal radial length to the point is $O(1+\ell_M\log M)$ by N183. For smaller positive depths use the good angles of N217 §1 with its derivative bound up to depth $10M^{-0.24}$. Except on the power-small event controlled by the same conditional-exit maximal argument, **every** visited point of depth $r\le M^{-2}$ has a good angle within $r$ of its argument. This applies to the whole precontact path since the martingale of the deleted exit angles can be stopped on its first large value. Approach along that good radius to depth $r$ and then transversely. Hyperbolic distortion and the derivative bound $C\ell_M r^{-1/100}$ there make the additional length bounded. Use the actual good radial terminal path for a contact. All paths have $J\le e^M$ on their short test, and have length at most $O(1+\ell_M\log M)$. The mixed evolution estimate of NMA26-price (4), with both weighted determinations, therefore bounds the scattered value at the root by
\[
              C(1+\log M)\exp(M+C\sqrt{|D|}).
\]
The growing one of the two *actual* plane terms at this root has modulus $\exp(k|\Im D|/2+O(1))$, and gives (3). For smaller heights (3) holds trivially. This estimate would have additional illumination terms for a mixed experiment.

## 2. Survival and agreement of signs

Conditional on the history at $\rho_m$ each outer height is a planar Brownian motion up to its stopping in its own clock. The clocks need neither be equal nor be independent. Continue its individual middle path through its own $M$ contact if needed. Stop the outer motion temporarily at the first hit of $|D|=1$, $|D|=M^{1.03}$ or the lines $\Im D=\pm 3M/k$, or the middle contact. The lines are impossible before the other stops off the deleted event in (3). The probability of a horizontal escape to the outer circle before the lines is $O(e^{-cM^{0.03}})$ by the strip exit bound of N191, because $|D(\rho_m)|\le2m^{1.01}$. For the lower circle use the strip with half-width $3M/k$. Its positive Green function with pole at 0 is
\[
          -\log |\tanh(\pi k D/(12M))|.
\]
It is bounded at each starting height uniformly since $|\Im D(\rho_m)|\ge c' M$, and is at least $\log M-O(1)$ on the lower circle. Optional stopping gives an upper bound $O(1/v)$ for this loss before any other cutoff. This argument is unconditional on the pathwise good event, which is only deleted afterwards. Thus both heights survive through their own contacts except with conditional probability $o(1)$. For comparing to a joint stop we can take the separate completions after that stop independently given the stopped data.

Apply N215 §§3–4 from the **original** $n$ event to the larger level $M$, with $M/n=BL$ fixed. Outside probability $o(\alpha/v)$ in the original normalized law its separation and synchronization conclusion holds whenever $|Y(\rho_M)|\le1$ and the large-vertex exceptions have been excluded. Specifically the parts used are (7), the large-$X$ bound and the first paragraph of §4, which precede any new-high selection. The event $|Y(\rho_M)|\le1$ is automatic here on the successful outer survival event once the following negligible cases are removed. The starting outer sizes are at least $c'M$. In the preceding lower-circle argument one may replace the lower threshold 1 by $M^{1/2}$, losing only the factor 2 in its probability bound. Hence both outer heights stay above $M^{1/2}$ with probability tending to one. R2243 then keeps their middle neighbors uniformly small. The separation estimate and the genuine low-edge comparison of N215 apply after conditioning by (1). In particular both short-test maxima are $(1+O(M^{-c_1}))e^M$, both conformal depths are at most $C M^{-1/2}$, and a common sign attains a value comparable to $e^M$ at both endpoints. This is where the singular mixed equation on the low edge matters. The quoted comparison uses the separated contour construction of N183 and N185, not the equation with its pole discarded.

By continuity on each projection the earlier crossing of $K_{M-M^{3/4}}$ has occurred by this stop. Indeed the actual short-test value is already larger than $e^{M-M^{3/4}}$ in the small physical disk. The selected outer label remains high at its own contact and so N217 on that entire final interval puts it on one of the two banks and suppresses the other short-test sign. The common large sign just obtained forces equality of the two bank signs at $\rho_M$. No high-end formula to unit accuracy has been assumed.

## 3. Return to the history

Stop the four-coordinate motion additionally at either temporary cutoff or either $M^{1/2}$ lower stop used above. Include the line cutoffs even on the deleted paths. Up to the combined stop, $m^{-1}\Im\Delta$ is a uniformly bounded martingale under the law given $\mathcal E$, with terminal second moment tending to zero by §2. The conditional law is legitimate because $\mathcal E$ is measurable at the starting stop. Martingale isometry bounds the expected normalized bracket by this second moment. The real part has the same bracket by holomorphy and the martingale maximal inequality bounds its displacement in squared mean too, using localization if needed. Removing the negligible extra stops proves (2).

The same martingale argument for $m^{-1}\Im A$, now retaining the terminal sign, shows
\[
 \mathbb P_*(\Im A(\rho_M)>0\mid\mathcal F_{\rho_m})
         =\frac12\left(1+\frac{k\,\Im A(\rho_m)}{2M}\right)
                           +o_{L^1(\mathcal E)}(1).
\]
The formula uses bounded tested values before removal of the exceptional stops. Its main term and complement are bounded below by $(1-1/B)/2+o(1)$. This is simultaneous motion of both actual signed branches through the low edge, on macroscopic scales.

The estimate is conditional on a sufficiently frequent simultaneous start. It does not upgrade $o(m)$ to an unscaled phase estimate. In particular the initial real shift, a possible odd half-period offset and corrections from the radial square-root weights have not been discarded.
