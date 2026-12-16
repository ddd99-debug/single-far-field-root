# NHD38-05. Iterated earlier contacts and removal of the high defect

This is a further argument for the physical **one-puncture alternative** of N245. It addresses the remaining earlier low histories of NHD38-04. We claim that on a common subsequence of the selected blocks
\[
                              H_N=o(1).                              \tag{1}
\]
It does not address $L_N$ of N245 or any other alternative of the original problem. In particular it is not a proof of the full strictly nested assertion.

Retain NHD38-01 through 04, including both cutoff choices, the notation for the signed heights and the physical price $P=P_M$ shifted by $\log j$, where $j=\log_2 N$. Fix one orientation, $X$ contacting at level $q$ of sign $\sigma$, and the other threshold as in N245. Write $g=g_q^\sigma$, $D=D_{2N}$, $\Gamma=\Gamma_j$, $\alpha,\epsilon$ for (1) of NHD38-depth, $s=D/j=o(1)$ and $R=N^{1/3}$. We use the square average in N245. The finite absolute initial law can be normalized. Use all N245 removals, so $|Y_S|\ge R$ and $p(Y_t)<q$ throughout. We can also remove all paths that previously had
\[
               0\le q-p(Y)\le C\big(1+\log(2+|Y|/N)\big)              \tag{2}
\]
for any fixed large $C$. Stop at the first such event and again at $S$ or the first $p=q$. The expectation of the right side on that event tends to zero since $|Y|\ge cN$ there, its probability is $O(s)$ and the strip tail gives uniform logarithmic moments. Consequently a test $\widetilde p(Y)\ge q-C_1 b$ can use the simpler test $p(Y)\ge q-C_2 b$ on these paths for $b\ge1$. From now on $b$ is a **level difference** and does not denote the function $b(t)$ of NHD38-04.

## 1. Uniform estimates at returns of the short projection

We will need a stronger block selection, still compatible with NHD38-depth:
\[
             \Gamma\,(1+\log(j/D))\ \longrightarrow\ 0.               \tag{3}
\]
Indeed $\sum_{j\le J}\Delta_j(1+\log(j/D))^2=o(J)$. To check this, replace $j$ inside the logarithm by $J$ and sum the boundedly overlapping increments of $\log(1/d_{2^j})$ against the decreasing function $(1+\log(CJ/t))^2$ at their upper endpoint shifted to be positive. The shift and constant absorb the bounded difference between $D$ and that endpoint. The resulting upper bound is a constant times the integral of this function from $0$ to $D_{2^J}+C=o(J)$, which is $o(J)$ by rescaling $t/J$. Finite initial indices contribute $O((1+\log J)^2)$. This proves (3) by selection with weight $1/j$. We may also impose $\Gamma\log j\to0$ whenever $D\le j^{1/10}$, already following from (3). In selecting the rates of NHD38-depth decrease its $\epsilon$ further if needed.

Fix a deterministic $b$ with $1\le b\le N^{7/10}$ and put
\[
               v=q-b,\qquad \delta_b=C_3\Gamma b/N .
\]
The **single-sign** compactum $K_v^\sigma$ lies in $\{g\le\delta_b\}$. In the annulus between $K_q^\sigma$ and $K_{N/2}^\sigma$, compare the subharmonic short log test with $q-cNg/\Gamma$ as in NLG37-low and NHD38-depth. This proves the bound wherever the short value is at least $v$. Filling complementary components preserves it by the maximum principle. Thus
\[
                       g\le g_v^\sigma+\delta_b                      \tag{4}
\]
everywhere, also by the maximum principle in the exterior, with the bounded harmonic difference regular at infinity. The constant $C_3$ is fixed.

For $X$ run the following alternating stops, allowing completion of the planar motion up to its own $q$ contact. First hit $K_v^\sigma$. Thereafter return to $g=2\delta_b$ and hit $K_v^\sigma$ again, repeating if possible before the $q$ contact. The **sum** of the hitting angle laws on the exterior disk of $K_v^\sigma$ has bounded density, independent of $b,q,N$. One can include any subsets of the actual stops before $S$. To see this, first hit $g=2\delta_b$ from the compact initial law, with bounded angular density in the $q$ disk. Between successive starts on that circle use the transition through $g=\delta_b$ and back to $2\delta_b$, killed on attaining 0 in Green height. Its kernel commutes with rotations and has mass $1/2$ by the logarithmic martingale. The selected returns after $K_v^\sigma$ may skip some such cycles, so the sum of laws of **all** the beginnings on $g=2\delta_b$ is an upper bound, with bounded density. From uniform angle there, the first $K_v^\sigma$ hit has uniform angle in its own disk by composition of harmonic measures from infinity. Applying strong Markov at the beginnings and summing proves the assertion. This does not claim that a last return is itself a stopping time.

Two consequences apply to the other coordinate $Y$ at these hits. Use the actual pair and only visits up to $S$.

* For $|Y|\le1$ outside $K_v^\sigma$, the expected sum of $g_v^\sigma(Y)$ is at most $C\Gamma j/N$. Indeed NLG37-low §§1–3 use only the sign attaining the threshold, both radial determinations of that sign, the actual joint zero and the exterior short bound on the two legs. Applying that proof to the single sign, replace $G_N$ by $\Gamma$ since the lower compactum $K_{N/2}^\sigma$ has this bound for the Green function of every such $K_v^\sigma$. In the comparison for the shorter interval $v-N/2\ge N/3$ one can take $\eta=C\Gamma/N$ instead of $2G_N/N$, with $\eta\ge N^{-2}$. The final bound there is $C\eta(\log(1/\eta)+D)\le C\Gamma j/N$. The deterministic angular estimate applies to all low labels over the hit, and the summed density was just proved.
* Visits with $1<|Y|<R$ have averaged probability $O(N^{-1-c})$ for some $c>0$, uniformly for deterministic shifts $b$ as above. This is N245 §4 with $1/3<3/8$, using the single-sign contact density just proved. In averaging the translated levels $q-b$ we may integrate on $[N/2,2N]$ and intersect the block selections with the adjacent one. The moment $8/5$ gives exponent $(1-1/3)8/5>1$. We will use only $O(j^2)$ such shifts, so these visits cost $o(1)$ even with weight $C N$.

A low visit with $g(Y)>2\delta_b$ has $g(Y)\le 2g_v^\sigma(Y)$ by (4). Thus the cost of ever reaching $|Y|=R$ after this visit, multiplied by $C N$, is $O(\Gamma)$ for all such visits of this fixed $b$. Stop $g(Y)$ at the target radius or the contact with $K_q^\sigma$. On the radius it is $\ge c j$ by capacity comparability and the logarithmic potential formula. Every **further** transition from $|Y|\le1$ to $|Y|\ge R$ costs conditionally at most
\[
                                 \rho=C_4 s,                          \tag{5}
\]
since $g\le C D$ at $|Y|\le1$. These estimates follow by strong Markov and are valid without knowing the selected transition times, by using the first possible successive transitions. Increase $C_4$ by a fixed constant when convenient. We have $\rho\to0$.

## 2. Grouping scales

Use a fixed $0<\kappa<1/100$ with $\kappa<p_*-1$ for $p_*=21/20$. Take $0<\beta<\alpha/20$, decreasing $\epsilon$ in NHD38-depth so $\epsilon+2\beta<\alpha$. Set $E_D=1$ if $D\le j^{1/10}$, and $E_D=e^{\beta D}$ otherwise. Use the global price scales $h=h_0 2^l$, $l=0,1,\ldots$, with $h_0$ as in NHD38-04 for the chosen cone. Group consecutive scales by starting at $a=h_0$, admitting all $h$ from $a$ through $E_D a^{1+\kappa}$, then starting the next group at the next scale. For a group $G$ let $B_G$ be 256 times its largest scale. For every member,
\[
                       256 h\le B_G\le 256 E_D h^{1+\kappa}.          \tag{6}
\]
Use also a special index $G=0$, $B_0=256h_0$. The number of groups meeting $h\le \sqrt N\, j^{11}$ is at most $C(1+\log(j/D))$. In the small $D$ case this follows since $\log j\le C\log(j/D)$ and log starting scales increase at least geometrically. Otherwise after the first group the next logarithm is at least $\beta D$ and subsequent logarithms grow at least geometrically.

The shifts in §1 will be
\[
                      b=B_G A^m,\quad A=2^{18},\quad m\ge0.           \tag{7}
\]
They do not depend on the threshold $q$. Each shift used is $\le N^{7/10}$ and $m=O(j)$. For the low visits with $g(Y)>2\delta_b$ we will require $m$ **additional** transitions (5) after reaching $R$. Summing their charges gives $O(\Gamma(1+\log(j/D))\sum_{m\ge0}\rho^m)=o(1)$ by (3). This grouping is needed because using all the dyadic thresholds separately in the low estimate can lose a power of $j$.

## 3. A backwards decomposition of actual paths

Initially use the large cone, deleting its strip tail. The same decomposition is later used with the smaller cone restricted to paths inside its cutoff. All paths here obey the global two-sign price bound, the small-Green timing exception and the angular travel bound of NHD38-depth and NHD38-04. The displacement conclusion for $h\ge j^{40}$ applies simultaneously to any qualifying ascent, as in NHA37-displacement §§3–4. All these exclusions had probability $O(N^{-6})$ or smaller after changing constants, also on the polynomial number of scales.

An endpoint $T$ is initially $S$ with $P(X_T)\ge q-C$ by (2) and the cone integration. In later steps it is an earlier visit to $K_{q-b_{\rm old}}^\sigma$ with $|Y_T|\ge R$ and $p(Y_T)<q-4b_{\rm old}$, for which we require $P(X_T)\ge q-b_{\rm old}-C$. Let $H=h_0$ initially and $H=256 b_{\rm old}$ at such a later step. Use the same backward selection as (1) of NHD38-04 but ending at $T$, with the floor $H$:
\[
 f(t)=(q-\min_{[t,T]}P(X))_+,\quad
 t_0=\text{last }t\le T\text{ with }\quad
 \widetilde p(Y_t)\ge q-64\max(H,f(t))
 \ \text{or}\ 
 |Y_t|\le 1,\ a_\sigma(X_t)\ge q-64\max(H,f(t)).                       \tag{8}
\]
A time exists at the initial point. It may be $T$ itself. On $[t_0,T]$ the price stays above $q-\max(H,f(t_0))$.

**When $f(t_0)\ge H$**, choose $h$ the largest global price scale at most $f(t_0)$. Then $h\ge H$, since $A$ and 256 are powers of two. Record a new ascent at this $h$, replacing any previously recorded one, and set $G$ to its group and $m=0$. The ascent of NHD38-04 §1 occurs after $t_0$ and by $T$: indeed the final gap at $T$ is at most $b_{\rm old}+C<h/30$ in a later step, or at most $C<h/30$ initially. If $h>N/16$ first use $N/16$ for the ascent as there, since $b_{\rm old}\le N^{7/10}$. On the moving band the strict failures after $t_0$ give precisely the two alternatives (3) of NHD38-04. Hence $h\le\sqrt N\, j^{11}$ and we can retain the same net ascent $\ge h/6$ within $E_{q,h}$ before the first tiny Green level. The cost of a large rise or of the shortened interval is the one already proved, including arbitrary earlier endpoints. In particular $P\ge q-2h$ from the witness to this ascent.

**When $f(t_0)<H$**, keep any recorded ascent. If this is the initial step use $G=0,m=0$. Otherwise keep $G$ and increase $m$ by one. Here $P\ge q-H$ on $[t_0,T]$. We have made no claim that a new price ascent occurs on this step.

Use $b$ from (7) for the resulting indices. In both cases the threshold differences in (8) are at most $b/2$. In the second case of a later step this follows from $64 H=2^{14} b_{\rm old}$ and $b=2^{18}b_{\rm old}$. If $b>N^{7/10}$ we terminate this path exceptionally. At the last newly recorded ascent one had $B_G\le N^{0.55}$ for large $N$, since $D=o(j)$ and (6) holds. Thus exceptional termination requires at least $c j$ consecutive steps without a new ascent. Each backward restart below includes another distinct transition (5) on the path, so the total charge for this event is at most $CN\rho^{c j-1}=o(1)$. This also ensures termination in finitely many steps: at any new ascent in later steps $h\ge 256 b_{\rm old}$, so successive shifts always increase by at least a fixed factor.

The rule for finishing or restarting a step is as follows.

1. If the first test of (8) holds, we have an earlier visit with $p(Y)\ge q-C b$ at $t_0$ by (2). Finish.
2. Otherwise $X_{t_0}\in K_{q-b}^\sigma$ and $|Y_{t_0}|\le1$. After the **last** preceding $g(X)=2\delta_b$ take the first visit $\tau$ to $K_{q-b}^\sigma$. It is among the alternating stops of §1, occurs by $t_0$, and between $\tau$ and $t_0$ we have $g(X)\le2\delta_b$. For $|Y_\tau|\le1$ with $g(Y_\tau)>2\delta_b$ use the summed exceptional estimate of §2. For $|Y_\tau|\le1$ with $g(Y_\tau)\le2\delta_b$ finish at this earlier small Green visit. Discard $1<|Y_\tau|<R$ by §1.
3. For $|Y_\tau|\ge R$, if $\widetilde p(Y_\tau)\ge q-4 b$ finish at this earlier signed test, using (2). Otherwise $p(Y_\tau)<q-4b$ and cone integration gives $P(X_\tau)\ge q-b-C$. Indeed the winning short value at $\tau$ is $e^{q-b}$ and the true joint anchor is at most $C e^{q-4b}$, so the same calculation as in NHD38-04 §1 applies. **Restart** with $T=\tau$ and $b_{\rm old}=b$. This earlier high endpoint precedes $|Y_{t_0}|\le1$ and the old endpoint $|Y_T|\ge R$ of the just completed step. Thus each restart adds a compulsory low-to-high transition of $Y$ in the subsequent history.

After $m$ consecutive later steps without a new ascent there are at least $m$ such transitions after the current endpoint $T$, by construction, regardless of which still later events have been forgotten. At a low visit in step 2 the first ascent to $R$ by the current $T$ is in addition to these $m$. This justifies the timing used in §2.

At termination outside the stated exceptions we have a visit before the retained ascent (if any) with one of
\[
              p(Y)\ge q-C b,\qquad
                   |Y|\le1,\quad g(Y)\le2\delta_b.                    \tag{9}
\]
The $m$ transitions give the following visit charge rule. For any deterministic region of allowed visit locations, its probability of being visited with (9), multiplied by
\[
                               C b\,\rho^m,                           \tag{10}
\]
bounds the full terminal charge coming from those visits. Use the first such visit. On the first test apply the nonnegative stopped height $q-p(Y)$ to $S$ if $m=0$, or to the first subsequent $|Y|\le1$ if $m>0$, always stopping also at $p=q$. At that low return $q-p\ge cN$, and the chance of the $m$ ensuing climbs is bounded by $\rho^m$. On the second test the chance to reach $R$ by the current endpoint is at most $C\delta_b/j$ by Green sampling, followed by the $m$ further transitions. Use $N\delta_b/j\le C b$. No future information is required at the first visit, because earlier than an admissible visit the required transitions must still occur. In the case $G=0$ no angular restriction is needed. The first test has probability $O(s)$ and the second costs at most $C\Gamma b\rho^m/j$ outright. Summing (7) gives $O(h_0(s+\Gamma/j))=o(1)$ for the large cone, also for the smaller one when $D\le j^{1/10}$.

If a price ascent at $h$ is retained, then on the whole interval from the visit (9) to that ascent we have the following alternative at every point:
\[
                P\ge q-C b\quad\text{or}\quad g(X)\le C\Gamma b/N .   \tag{11}
\]
This follows by concatenating $[t_0,T]$ from (8) with the preceding return intervals $[\tau,t_0]$ as far as the step of the retained ascent. All shifts in that portion are at most $b$. No claim about pressure being large in the gaps between the endpoints and the preceding low witnesses is needed.

## 4. Charging the retained ascent

We give details of the changes to NHD38-04 §§2–4, since counting an arbitrary earlier visit without the transition factors would fail. The shifts obey
\[
              b/h\le 256 E_D h^\kappa A^m .                           \tag{12}
\]
First, when $D\le j^{1/10}$ we may restrict to $A^m\le h^2$ for paths with a retained ascent. Indeed (10) without angular restrictions, summed for $A^m>h^2$, costs at most
$C\sum_h h^{1+\kappa}\sum_{m:A^m>h^2}(A\rho)^m=o(1)$.
This uses $\rho\to0$ and the geometric sum over dyadic $h\ge h_0>1$. Thus in the large cone when $D\le j^{1/10}$ and $h<j^{40}$, (9) is a prior test with $b\le C j^{121}$. As in NHD38-04 §3, a previous visit to either test implies that, up to negligible charge, the **whole** trajectory is in $|Y|<C_0N\log j$. Specifically we may use the first tests $p(Y)\ge q-Cj^{122}$ or $|Y|\le1$, $g(Y)\le Cj^{122}/N$ with no angular requirements. The part before either occurrence is paid by the same height or Green sampling with the previous horizontal-tail indicator. The part afterwards is paid by the rectangle with initial height $O(j^{122})$ or first hitting $|Y|=1$ and using strip survival. Take $C_0$ sufficiently large. Reapply §§1–3 of this proof with the smaller cone to those paths, starting from the original endpoint $S$, not from an earlier selected time. Thus for the large cone only $h\ge j^{40}$ or $D>j^{1/10}$ requires a retained-ascent estimate.

Take
\[
        L_M=1+(M/N)^{16}+\log j,\qquad
               d_0=C_5\Gamma(b+L_M)/N .
\]
By (11) and NHD38-depth, all intermediate Green depths are $o(1)$, and depths $>d_0$ require a large $U_q$. As in NHD38-04 §2, for the event where the maximum disk depth exceeds $d_0$, sum dyadic witnesses using angular enlargement $C\delta j$. At given $h,m$ the visit probability is at most $Cj B_q (b+L_M)^{-p_*}$, with $B_q$ the Poisson boundary moment. The charge by (10) is at most $Cj B_q h^{1-p_*}\rho^m$. The sums and block average tend to zero by NHD38-depth.

At smaller depth use angular cells of width comparable to $d_0 j$, with fixed enlargement containing the ascent and earlier visit. The number of cells and discrete indices is polynomial in $N$ since $d_0\ge cN^{-2}$. For $E$ the part of $E_{q,h}$ in the enlargement of a particular cell, intersection multiplicity is bounded independently of $b$. The analogue of NHD38-04 (6) for cells with $|E|\ge a_*$ is
\[
          C b\rho^m d_0 j\, (h/N) A_j/a_* .                            \tag{13}
\]
Here the physical price being integrated in $q$ is exactly that of the retained ascent, so (4) of that note is unchanged. Relative to its (6) this is at most the factor
$C E_D^2 h^{2\kappa} (A^2\rho)^m$. The extra factor is summable in $m$ and leaves the following estimates valid.

* For $j^{40}\le h\le\sqrt N\,j^{11}$ the cost after summing $m$ is bounded by
$C E_D^2\Gamma A_j j^{23}h^{1+2\kappa}/\min(h,\sqrt N)^2$. Its dyadic sum tends to zero by the lower and upper cutoffs and the exponential area selection. Cells with area below the same $a_*$ as in NHD38-04 §2 are excluded outside polynomially negligible probability by its physical displacement and survival tests.
* For $D>j^{1/10}$ and $h<j^{40}$ the crude gradient argument of that section applies even after the changed cell selection. The additional factors after summing $m$ are at most $E_D^2$ times a polynomial in $j$. The $e^{-\alpha D}$ in the area bound absorbs them.
* For $D\le j^{1/10}$ in the smaller cone, $j^{3/4}\le h<j^{40}$, use (8) of NHD38-04. Formula (13) after summing $m$ is at most
$C\Gamma A_j j^2(\log j)^2 h^{-1+2\kappa}$. Its dyadic sum tends to zero since $\Gamma A_j=o(j^{-3/2})$, by NHD38-depth and $\epsilon<\alpha$. The small-area exception is treated next.

For this last case $b\le C h^{3+\kappa}$ by the restriction $A^m\le h^2$. Start at the first visit of each type (9) in each cell, with $|Y|\le M$. Their probabilities sum to $O(1)$ for fixed $h,m$ by the angle bound. Use the early stage and late stage in NHD38-04 §4 with $r=N/h^3$. The initial height at the distant visit is now at most $C b=o(r)$ and the initial Green value at the low visit is at most $C\Gamma b/N$. The strip before the height reaches $r$ has unchanged width, so its horizontal error is still $Ce^{-c h^2}$. The fixed-center crossing for a price gain $h/13$ in this early stage still requires area at least $c h^4/(N^2 j(\log j)^2)$ by NHD38-02 §1. In the later stage the conditional probability of reaching the intermediate stop is now bounded by $C b/r$ or $C\Gamma b/N$. It is followed by the same $O_K(h^{-K})$ conditional probability of the prescribed ascent in a smaller cell by NHD38-02 §2. After the full $C N$ charge the cost summed over cells is therefore at most
$C_K (b h^3+\Gamma b)h^{-K}$. There are $O(1+\log h)$ permitted $m$ here. Summing with a fixed sufficiently large $K$ gives $o(1)$. The estimate in this paragraph did not need a further reduction by $\rho^m$.

This exhausts the terms and proves (1) in the stated alternative. The proof rests on the earlier marked one-sign and two-sign physical estimates. A formal mixture is not covered by the signed distant anchor, the high-sheet bound or the lower radius estimate. The low simultaneous angular competition of N245 remains a separate issue. No conclusion for the whole nested problem follows.
