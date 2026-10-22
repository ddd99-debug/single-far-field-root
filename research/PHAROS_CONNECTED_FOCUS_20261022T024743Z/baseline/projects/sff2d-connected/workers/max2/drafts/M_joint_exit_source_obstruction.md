# Original-cover return probe: the full-source transport obstruction

Author research / substantive failure report, 2026-10-21. This is not a verified fact and does not assert a counterexample to the physical problem. The accepted input is **fact_id `0e9e4b0317bb0e20`**. All new calculations below belong to this one diagnostic argument; they are not being used as unverified predecessors of a new theorem.

The fixed objects are exactly the actual complete density \(q\), coefficient-one plane wave \(p\), selected component \(C\), normalization \(S\), canonical logarithm \(R\), original covering π, basepoint, and original triple law μ in that fact. In particular, \(Z=z\circ\pi\), \(W=w\circ\pi\), and the sheet is not reselected at a stopping boundary. The target remains
\[
 \int_1^\infty E_B(T)\,\frac{dT}{\sqrt T}<\infty
\]
for one fixed permissible \(B\), with the accepted regular-radius liminf definition of \(E_B\).

**Outcome.** The proposed return argument can actually pay a uniform bound on the number of repeated excursions, without assuming proper coordinate projection or a uniform probability of returning from the exterior. It cannot pay the size of the \(W\)-coordinate after such an excursion. Differentiating both complete source equations identifies the missing transport coefficient explicitly. An exact capped Green formula shows both the resulting nonnegative transport integral and the high-level flux which must be retained before passing to the original endpoint law. Neither term is controlled by the accepted exponential estimate. The two analytic stress tests below distinguish this failure from any counterexample to the actual source system.

## 1. The finite-radius event remains the original event

Fix a permissible \(B\) as in the accepted fact and one of its transverse radii \(r<1\). Let \(D_r=\{|ζ|<r\}\), let Ω be the component of \(D_r\cap\{|Z|<B\}\) containing zero, and put
\[
 A=\partial\Omega\cap\{|Z|=B\},\qquad
 \omega=\omega_\Omega^0.
\]
The other boundary portion lies on the full circle ∂\(D_r\). Its finitely many corners have zero harmonic measure. Keep
\[
 u_{r,T}=P_{D_r}[\mathbf1_{\{|W|>T\}}|_{\partial D_r}],
 \qquad E_{B,r}(T)=\int_Au_{r,T}\,d\omega.                 \tag{1}
\]
This is a terminal event on the entire original radius-\(r\) circle, even after a path first exits through \(A\). No terminal value of \(W\) is replaced by its value at that first exit.

The accepted harmonic function \(H_B\circ\pi\) is positive on Ω and its boundary and dominates \(e^{\gamma_B\sqrt{1+|W|}}\) there. Thus
\[
 \int_A e^{\gamma_B\sqrt{1+|W|}}d\omega\le H_B(s_0).       \tag{2}
\]
This is an exponential moment of the **first-exit coordinate**, not of the eventual terminal coordinate. The distinction in (1) is precisely the issue studied below.

## 2. What the coordinate logarithm does pay: geometric repetition

Choose fixed \(b>\max(1,|z_0|,|a_0|+\rho)\), then a permissible \(B>b+2|a_0|\). If desired \(b\) can also exceed the modulus of every point of Γ. Write
\[
 v=\log\frac{|Z-a_0|}{\rho},\quad
 v_b=\log\frac{b+|a_0|}{\rho},\quad
 m_B=\log\frac{B-|a_0|}{\rho},\quad
 \kappa=\frac{v_b}{m_B}<1.                               \tag{3}
\]
These are the same positive harmonic logarithm and fixed-coordinate bounds used in the accepted theorem.

Start at any point ξ of \(D_r\cap\{|Z|=b\}\). On the component of \(D_r\cap\{|Z|<B\}\) containing ξ, harmonic representation of \(v\), its nonnegativity on the whole boundary, and \(v\ge m_B\) on the artificial part give
\[
 \mathbb P_\xi\{\text{reach }|Z|=B\text{ before }\partial D_r\}
 \le \frac{v(\xi)}{m_B}\le\kappa.                        \tag{4}
\]
Here probability is just the corresponding harmonic measure. The same calculation works on every component and does not require a bound on \(W\), finite topology of \(S\), or a one-to-one coordinate map.

After an exit to ∣\(Z\)∣=\(B\), use harmonic measure in the component of \(D_r\cap\{|Z|>b\}\) to define the subprobability kernel for return to ∣\(Z\)∣=\(b\), killed on ∂\(D_r\). Its total mass is at most one. Compose it with the inner passage in (4). The resulting one-cycle kernel \(K_r\), acting on bounded functions on ∣\(Z\)∣=\(b\), satisfies
\[
 \|K_r\|_{\infty\to\infty}\le\kappa.                    \tag{5}
\]
The chance of \(n\) completed cycles is consequently at most \(\kappa^n\). This is a uniform **termination opportunity during the inner passage**; it is not a positive lower bound for the probability of returning from the exterior.

Apply the two harmonic representations to the specific bounded function \(u_{r,T}\). On the inner interface they give
\[
 u_{r,T}=g_{r,T}+K_ru_{r,T}
        =\sum_{n\ge0}K_r^ng_{r,T},                      \tag{6}
\]
where \(g_{r,T}\) retains the terminal circle indicator on paths killed before the next full cycle. The series converges in the bounded-function norm by (5). Substituting the exterior representation of \(u_{r,T}|_A\) into (1) retains exactly the original finite-radius terminal event. It gives no decay in \(T\): only \(0\le g_{r,T}\le1\) has been proved uniformly on the interface.

### Sharp stress test of the proposed unweighted inference

For any \(0<\kappa<1\) and \(L>1\), let a countable-state chain, at state \(n\ge0\), terminate with probability \(1-\kappa\), with terminal observable \(Y=L^n\); otherwise move to (n+1). Its return kernel is
\[
 (Kf)(n)=\kappa f(n+1),\qquad \|K\|_\infty=\kappa.
\]
Start at \(n=0\), so the first-arrival observable is exactly one and has every exponential moment. The number of cycles \(N\) obeys
\[
 \mathbb P(N=n)=(1-\kappa)\kappa^n,
 \qquad
 \mathbb E\sqrt Y=(1-\kappa)\sum_{n\ge0}(\kappa\sqrt L)^n. \tag{7}
\]
The half-moment is finite exactly when \(\kappa\sqrt L<1\). For \(L\ge\kappa^{-2}\), it diverges despite the uniform geometric termination bound and a bounded initial observable. On each fixed state the no-further-cycle terminal law is a point mass and has every exponential moment. The tail exponent is \(-\log\kappa/\log L\le1/2\).

This is a counterexample only to the abstract step “geometric repetition plus finite local moments gives the desired global moment.” It is not a holomorphic surface, not a complete-source solution, and not a physical counterexample. It shows exactly why (5) cannot be the missing source estimate: a bound on the **weighted amplification during a return** is needed.

## 3. Exact capped transport, including the term that a Hardy replacement loses

Use the logarithmic Green function
\[
 G_r(a,\zeta)=\log\left|\frac{r^2-\bar a\zeta}{r(\zeta-a)}\right|,
 \qquad -\Delta_\zeta G_r(a,\zeta)=2\pi\delta_a.
\]
Define the nonnegative kernel
\[
 \mathcal G_{B,r}(\zeta)=\int_A G_r(a,\zeta)\,d\omega(a).  \tag{8}
\]
It is the Green weight for evolution **after the first artificial exit**, including any later returns. It obeys
\[
 \mathcal G_{B,r}(\zeta)=
 G_r(0,\zeta)-\mathbf1_\Omega(\zeta)G_\Omega(0,\zeta),
 \qquad 0\le\mathcal G_{B,r}\le G_r(0,\cdot),             \tag{9}
\]
off the boundary sets, which have area zero. To verify (9), fix ζ. Outside Ω, \(a\mapsto G_r(a,\zeta)\) is harmonic on Ω; its outer-circle boundary value is zero. Inside Ω, subtract \(G_\Omega(a,\zeta)\) to cancel the logarithmic pole and use the same boundary representation. This proves the identity without identifying any limiting artificial-boundary measure.

Take \(1\le L<M<\infty\), initially avoiding the critical moduli of \(W\) and nontransverse intersections with the finitely many boundary arcs. Define the bounded radial function
\[
 \Phi_{L,M}(w)=\int_L^M
       \mathbf1_{\{|w|>T\}}\frac{dT}{2\sqrt T}
   =\begin{cases}
      0,&|w|\le L,\\
      \sqrt{|w|}-\sqrt L,&L<|w|<M,\\
      \sqrt M-\sqrt L,&|w|\ge M.
     \end{cases}                                       \tag{10}
\]
Tonelli and the Poisson formula give the exact identity
\[
 J_{r;L,M}:=\frac12\int_L^M E_{B,r}(T)\frac{dT}{\sqrt T}
       =\int_A P_{D_r}[\Phi_{L,M}(W)|_{\partial D_r}](a)d\omega(a).
                                                               \tag{11}
\]
For smooth Ψ, the chosen Green normalization gives
\[
 P_{D_r}[\Psi|_{\partial D_r}](a)
       =\Psi(a)+\frac1{2\pi}\int_{D_r}G_r(a,\zeta)\Delta\Psi(\zeta)dA(\zeta).
\]
This follows directly by applying Green's second identity after deleting a circle of radius ε about \(a\); the inner-circle term converges to Ψ(\(a\)) and the outer term is its Poisson integral. Smooth radial approximations to (10), followed by the coarea formula, yield
\[
 \begin{split}
 J_{r;L,M}={}&I_{r;L,M}+\mathcal A_{r;L,M}
                    +\mathcal F_{r;L}-\mathcal F_{r;M},\\
 I_{r;L,M}={}&\int_A\Phi_{L,M}(W)d\omega,\\
 \mathcal A_{r;L,M}={}&\frac1{8\pi}
  \int_{\{L<|W|<M\}\cap D_r}
       \mathcal G_{B,r}|W|^{-3/2}|W'|^2dA,\\
 \mathcal F_{r;t}={}&\frac1{4\pi\sqrt t}
    \int_{\{|W|=t\}\cap D_r}\mathcal G_{B,r}|W'|\,ds.
 \end{split}                                                   \tag{12}
\]
All four displayed quantities are nonnegative individually, but the last one is subtracted. For clarity, on \(L<|w|<M\), Δ\(\Phi_{L,M}=1/(4|w|^{3/2})\); the radial derivative jumps upward by \(1/(2\sqrt L)\) at \(L\) and downward by \(1/(2\sqrt M)\) at \(M\). Also ∣∇∣\(W\)∣∣=∣\(W'\)∣ on these positive levels. These facts give exactly the signs and constants in (12). Boundary regularity restrictions can be removed by monotone integration in the thresholds; they do not affect the target tail integral.

Two parts of (12) already have uniform bounds. First, (2) and \(x\le e^{\gamma_Bx}/(e\gamma_B)\) give
\[
 I_{r;L,M}\le H_B(s_0)/(e\gamma_B).                      \tag{13}
\]
Second, put \(v_w=\log(|W-\bar a_0|/\rho)>0\) and
\(c_0=\log(\rho+1+|a_0|)\). Then
\[
 \log^+(|W|/L)\le\log(1+|W|)\le c_0+v_w.
\]
The Green formula for ψ(\(w\))=\(\log^+(|w|/L)\) and (9) imply
\[
 \frac1{2\pi L}\int_{\{|W|=L\}\cap D_r}
       \mathcal G_{B,r}|W'|ds
 \le \int_{S^1}\log^+(|W(r\xi)|/L)dm
 \le c_0+v_w(0).
\]
Consequently
\[
 \mathcal F_{r;L}\le\tfrac12\sqrt L\,[c_0+v_w(0)].       \tag{14}
\]
The same bound at a variable \(M\) is only \(O(\sqrt M)\), not decay.

Now keep the accepted sequence \(r_n\uparrow1\) and its definition \(E_B(T)=\liminf_n E_{B,r_n}(T)\). Fatou gives, for every fixed finite (L,M),
\[
 \frac12\int_L^M E_B(T)\frac{dT}{\sqrt T}
       \le\liminf_n J_{r_n;L,M}.                        \tag{15}
\]
There is no exchange of the \(M\to\infty\) and \(n\to\infty\) limits here. The unpaid contribution in this attempted transport proof is the signed expression
\[
                   \mathcal A_{r_n;L,M}-\mathcal F_{r_n;M}.       \tag{16}
\]
Formula (12) is used to diagnose a failed proof step, not offered as a newly solved moment criterion. A uniform bound for the positive area term alone would be sufficient but is strictly stronger than the requested original endpoint statement.

### Why the high-level subtraction is essential

Here is an exact analytic test of that last distinction. On the parameter disk set
\[
 h(\zeta)=\frac{1+\zeta}{1-\zeta},\qquad
 Z=W=e^h,\qquad R=2h.
\]
Use the unit circle as a marked source boundary, \(a_0=0\), and \(0<\rho<1\). Then ∣\(Z\)∣,∣\(W\)∣>1, \(e^R=ZW\), and both coordinate logarithms have the same singular Herglotz atom. At every ξ≠1 the angular limit \(h_b(ξ)\) is finite and purely imaginary, so ∣\(W_b\)∣=∣\(Z_b\)∣=1. All endpoint coordinate moments are finite.

For each \(T>1\), the full-circle indicators \(\mathbf1_{\{|W(r\xi)|>T\}}\) tend to zero almost everywhere and are bounded by one. Also harmonic representation in Ω gives
\(0\le E_{B,r}(T)\le u_{r,T}(0)\). Therefore \(E_B(T)=0\) for every \(T>1\), for any admissible \(B>e\) and the accepted kind of radius sequence.

In contrast,
\[
 \int_{S^1}\sqrt{|W(r\xi)|}dm
     =\int_{S^1}\exp(\tfrac12\Re h(r\xi))dm\longrightarrow\infty.
\]
Indeed, writing ε=1−\(r\), on ∣θ∣≤ε the identity
\(\Re h(re^{i\theta})=(1-r^2)/|1-re^{i\theta}|^2\)
is at least \(c/\epsilon\), so this integral is at least
\(c'\epsilon e^{c/(2\epsilon)}\). The first-exit value ∣\(W\)∣=\(B\) and the no-exit terminal value ∣\(W\)∣≤\(B\) are bounded. Harmonic splitting of the full-circle moment then forces its after-exit moment, and hence the uncapped positive Green transport, to diverge with \(r\uparrow1\).

This model also obeys the joint **upper growth weakening** used in the source estimate: for α=0, λ=η=\(ik/2\),
\[
 |\Re(\lambda Z+\eta W)|=k|\Im W|\le k|W|
       \le k\sqrt{(|Z|+A_0)(|W|+A_0)}.
\]
It has finite corner endpoints and balanced singular losses. It has no supplied actual \(q\), no selected physical outer oval, and no complete scattering identities. It therefore refutes neither the actual endpoint moment nor the target theorem. Its purpose is narrower and rigorous: **replacing (15) by a uniform uncapped Hardy estimate introduces a genuinely stronger obligation, even under the retained growth weakening and endpoint classification.**

## 4. The full-source term governing the unpaid transport

We now use the equations themselves, rather than just their upper growth consequence. Use exactly the kernels \(J,E,E^c\), constants λ,η, and logarithms of the accepted fact. For \(a\in\Gamma\), put on the same canonical lift
\[
 t_a=(z-a)(w-\bar a),\quad
 L_a=R+l_a(z)+l_a^*(w),\quad
 K_a=E(t_a)-J(t_a)L_a/(4\pi),
\]
and let \(K_a^c\) use \(E^c\) instead of \(E\). From \(e^R=(z-a_0)(w-\bar a_0)\),
\[
 dL_a=\frac{dz}{z-a}+\frac{dw}{w-\bar a}.                 \tag{17}
\]
Every term in this differential is on the same \(S\). The identity uses the true \(R\), including its sheet, not a principal product logarithm.

Write
\[
 D_a=E'(t_a)-J'(t_a)L_a/(4\pi),\qquad
 D_a^c=(E^c)'(t_a)-J'(t_a)L_a/(4\pi).
\]
Differentiating both full source identities, which is legitimate on compact subsets of \(G\times G^*\), gives the four holomorphic coefficients on \(S\)
\[
\begin{split}
 A_z&=\lambda p-\int_\Gamma
       \left[(w-\bar a)D_a-\frac{J(t_a)}{4\pi(z-a)}\right]q(a)ds_a,\\
 A_w&=\eta p-\int_\Gamma
       \left[(z-a)D_a-\frac{J(t_a)}{4\pi(w-\bar a)}\right]q(a)ds_a,\\
 A_z^c&=-\lambda p^{-1}-\int_\Gamma
       \left[(w-\bar a)D_a^c-\frac{J(t_a)}{4\pi(z-a)}\right]\bar q(a)ds_a,\\
 A_w^c&=-\eta p^{-1}-\int_\Gamma
       \left[(z-a)D_a^c-\frac{J(t_a)}{4\pi(w-\bar a)}\right]\bar q(a)ds_a.
\end{split}                                                     \tag{18}
\]
Their tangent identities on the original disk are
\[
 A_z Z'+A_w W'=0,\qquad A_z^c Z'+A_w^c W'=0.             \tag{19}
\]
In particular the undivided, everywhere-valid identity is
\[
 (|A_w|^2+|A_w^c|^2)|W'|^2
       =(|A_z|^2+|A_z^c|^2)|Z'|^2.                     \tag{20}
\]
On the open set where the left coefficient is nonzero, the area term in (12) therefore has the explicit integrand
\[
 \frac{\mathcal G_{B,r}}{8\pi |W|^{3/2}}
       \frac{|A_z|^2+|A_z^c|^2}{|A_w|^2+|A_w^c|^2}
       |Z'|^2.                                         \tag{21}
\]
At zeros of the denominator the correct formulation remains (20), or the original ∣\(W'\)∣² in (12). We have not asserted that those zeros are absent, that the projection has bounded degree, or that a quotient estimate extends across them with a uniform constant.

A small denominator is not by itself evidence that the invariant integral diverges: the factor ∣\(Z'\)∣² may compensate it exactly. For example, at a ramification point with \(Z'=0\) and \(W'\ne0\), (19) forces \(A_w=A_w^c=0\), while the unquotiented density in (12) is finite. The gap is a global weighted transport estimate, not a claim that any critical point is fatal. A strategy demanding a uniform positive lower bound in (22) would also have to exclude such ramification, which has not been done.

In the accepted regular-part notation the denominator contains, exactly,
\[
 A_w=V_w-\frac{R H_w}{4\pi}
              -\frac{H}{4\pi(w-\bar a_0)},\qquad
 A_w^c=V_w^c-\frac{R H_w^c}{4\pi}
              -\frac{H^c}{4\pi(w-\bar a_0)}.             \tag{22}
\]
Thus the sheet-dependent \(RH_w\) term and the complete Cauchy derivative term are load-bearing in the return calculation. The fact that \(R\) is canonical does not bound them below. Taking absolute values in the original source integrals bounds the numerators in (18); it gives no lower bound for the two simultaneously cancelling expressions in (22).

There is also a direct check that using the single closed source wall does not turn this denominator into a positive local density. Let \(a=γ(s)\) be positive unit-speed parametrization of the complete wall, τ=γ′, so ∣τ∣=1. For the same full kernel, differentiation in the source parameter gives
\[
 \partial_s K_a=-\tau(K_a)_z-\bar\tau(K_a)_w.
\]
The normalized logarithms are single-valued as \(a\) traverses the complete wall. Integration by parts over that closed wall consequently gives
\[
 \int_\Gamma(K_a)_wq\,ds
      =\int_\Gamma K_a(\tau q)'\,ds
             -\int_\Gamma\tau^2q(K_a)_z\,ds,
\]
and hence
\[
 A_w=\eta p-\int_\Gamma K_a(\tau q)'\,ds
                  +\int_\Gamma\tau^2q(K_a)_z\,ds.        \tag{23}
\]
The conjugate-density identity has −η\(p^{-1}\), \(K_a^c\), and \(\bar q\). Equation (23) keeps the entire wall and uses its actual connected logarithm structure. It leaves two complete complex source integrals, not a positive multiple of \(q\) at an arrival point. Replacing it by a local Cauchy jump would omit these terms. No inequality for their cancellation has been derived.

## 5. Two direct attempts and their precise stopping points

**Return/renewal attempt.** The first-exit exponential moment (2), the uniform cycle bound (5), and the exact terminal-event decomposition (6) are compatible. To turn them into a half-moment, one would still need control of the weighted exterior transition on the same arrival states, including the \(R\)-coordinate. Nothing in (4) compares the incoming and returning \(W\) values. The exact countertest (7) shows why multiplying the geometric bound by local finite moments is invalid. Increasing \(B\) makes κ smaller but does not control how amplification grows with \(B\); choosing one fixed \(B\) does not remove that issue.

**Full-source transport attempt.** Formulas (17)–(23) use both actual source equations before any modulus estimate. They reduce a proposed derivative/Green bound to the simultaneous complex cancellation in (22), together with the high-level flux in (12). The upper kernel estimates from the accepted proof control the sizes of \(E,J,l_a,R\), but do not control the reciprocal source derivative in (21), its distribution among infinitely many returning sheets, or the signed defect (16). A pointwise lower bound would be stronger than necessary; a suitable integrated bound with the actual Green weight could suffice. Neither has been obtained. This is a statement of the precise missing source information, not a claim that the complete equations can never provide it.

The uncapped Hardy alternative was separately checked and rejected as an equivalent substitute: the model following (16) makes it diverge while the exact original remainder vanishes. In particular, full singular balance would not license dropping that negative high-level flux. Its common singular part is enough to create the discrepancy in that model.

The unused complex phases are not cosmetic. All of \(V_w\), \(RH_w\), the complete Cauchy derivative, and the conjugate-density counterpart remain in (22). Single-wall support has already supplied (17) and the endpoint-free integration by parts (23). An additional use of that support would have to restrict these complete cancellations or their weighted transport, rather than merely repeat the common-log construction.

**No source-derived decay of \(E_B\) has been proved. No actual-source counterexample has been constructed.** The current local-majorant-plus-unweighted-return strategy should not be continued as if only a routine probability comparison remained. Revisit it only with a concrete bound on (21)/(22), a finite-radius cancellation estimate for (16), or an explicit same-triple arrival construction with its weighted entropy sum proved finite. Even success there would pay the moment interface, not the independent C010 full-source compensation or the original uniqueness theorem.

## 6. Newly recovered finite-base control and the scope of the tests

During this probe, main published GM f87e04151a8e24c8 identifying the reviewed R008 finite-base result. I read the complete supplied MAIN003 and the actual finite-base review, in addition to the new coverage report. Its precise content is that, for each fixed \(C<\infty\), the same original surface has
\[
 \max(|z|,|w|)\le C\quad\Longrightarrow\quad |R|\le C_C<\infty.
\]
This is retained at its reviewed historical scope, not re-proved or silently promoted to a native fact. It rules out blaming a large \(R\) on a sequence for which both coordinates stay bounded. The unbounded return states and the increasing-\(M\) transport in (12) are outside that scope; the historical statement gives no growth rate for \(C_C\), no coordinate projection bound, and no original arrival-tail estimate.

There is an important additional limitation of the exponential test in section 3: it **fails this R008 finite-base bound**. Take \(h=1+it\) and let \(|t|\to\infty\); both coordinate moduli equal \(e\), while \(R=2+2it\) is unbounded. The test therefore only disproves the Hardy replacement using the analytic growth/endpoint/balance weakening explicitly listed there. It does not disprove that a stronger argument using all the actual source structure, including R008, could establish a Hardy estimate. The countable-state test in section 2 also makes no claim to realize the R008 geometry.

The complete R008 MAIN003 infinity attempts were also read. Its two-phase value identities retain the actual integer and give lower requirements on sheet size away from Stokes bands, not upper tail bounds. Its full annular cut identity retains the cut Cauchy functional and actual arc/whole-wall corrections and returns to the same square-root exponential growth class. The present derivative/return calculation is consistent with those recorded failures; it does not replace their complete terms by a local source jump.

Main also published acceptance of full singular balance as **fact_id e4c1af8963ee1d40** during the round. I read its full accepted statement. It identifies the two singular coordinate-log measures, including their continuous parts; it does not remove their common measure, prove the original moment, or estimate (22). No proof or verification of that sibling result was repeated.

## 7. Literature and scope ledger

- Accepted mathematical input: `0e9e4b0317bb0e20`, full statement and proof read. It is the only fact used here. The source interface and original endpoint law keep exactly its hypotheses.
- Memory and architecture: specified M audit, C013–C015/connected-log report, common-factor downstream audit, global architecture assessment; their claims were used to avoid duplicate routes, not as unverified proof bricks.
- Added historical reading: literature/notes/planar_positive_history_coverage.md in full; supplied fixed tree a3331d9111f12cbdccee1ec8171929016b26866d, research/CB2D_UNIQUENESS/rounds/R008/results/frozen/MAIN_003/PERSONAL_DERIVATION_003.md in full, and R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/FIRST_REPORT_002.md in full. The latter review supports the finite-base chain, not the author's infinity attempts. The underlying long A004 reconstruction was not re-read and is not represented as independently re-audited here.
- New targeted literature check: Xian-Jing Dong and Shuang-Shuang Yang, *Nevanlinna theory via holomorphic forms*, **arXiv:2201.02360v4**, 5 July 2022, Lemma 3.1. Matlas query returned its full Dynkin statement. Read local PDF/text, §2.2 Green normalization and the entire Lemma 3.1 statement/proof in §3.1.2. It states, for a relatively compact piecewise smooth domain and the Green function of Δ/2, \(\int_{\partial D}u\,d\omega-u(o)=\frac12\int_Dg_D\Delta u\,dV\). Here \(g_D=G_D/\pi\). Our finite-disk formula is proved directly above; the capped function is handled by explicit smooth approximation, not by asserting that a level curve is a polar singular set. No special holomorphic-form exhaustion hypothesis from that paper is imposed on the actual \(S\).
- Latest arXiv page was checked and lists v4. A targeted correction search found no relevant correction; this is not a claim that none exists. The nearby Hardy–Stein search results were not used as additional theorems.
- No computation, auxiliary source, new measurement, physical counterexample construction, or fact submission occurred in this probe. The two tests are expressly weaker analytic/probabilistic models.
