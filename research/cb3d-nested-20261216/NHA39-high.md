# NHA39-4. A complete high-defect estimate with genuine stopping times

This is a rederivation of the unscaled conclusion of NHD38-05 in the genuine one-axis-puncture setting. It uses NHA39-1–3 and the one-sign local estimate of NLG37-low. In particular it avoids the rate of any high multiplicity price and does not invoke N254 for the upper bound itself. We keep the letter \(j=\log_2 N\) for the block and write \(\sigma\) for a sign. All constants may depend on the fixed physical experiment.

## 1. Claim, upper gates and deletions

Start with one of the genuine positive laws of NHA39-3. Fix an orientation \(X,Y\) and a sign \(\sigma\). Average in \(q\in[N,2N]\) with \(dq/N\). Write \(p(Y)=-\sigma k\Im Y/2+\tfrac12\log N\), and \(S\) for the first short hit in either projection at signed levels \(q,2N\) (the second level for the other sign), stopped also at any of the distant heights \(3N\) as in N245. Write \(R=N^{1/3}\), \(D=D_{2N}\), \(s=D/j\). On the blocks of NHA39-3,
\[
  \boxed{\displaystyle
   \left\langle{\bf E}
    \mathbf1_{\{X\text{ hits at }q\text{ at }S,\ |Y_S|>1\}}
                                     (q-p(Y_S))_+\right\rangle=o(1).} \tag{1}
\]
Every tie may be counted. Lowering the other short threshold only removes possible contacts in this orientation on a common genuine path. The estimate therefore also applies with both thresholds varied in the square or by any coupling with marginal densities \(\le C/N\).

The weight is at most \(C N\). By the intermediate-radius assertion of NHA39-3 we can require \(|Y_S|\ge R\) up to \(o(1)\) in that weight. The angle of the hit is dominated by the single-sign marginal contact law since the test has not previously been reached. Delete also paths which by \(S\) have reached
\[
      q-p(Y_t)\le C_1(1+\log(2+|Y_t|/N))                              \tag{2}
\]
for large fixed \(C_1\). At the first such stop equality holds; the start is uniformly bounded. Apply optional sampling of \(q-p\) from that time to \(S\) and use the final positive excess bound of NHA39-3. The probability of the stop is \(O(s)\) since (2) requires \(|Y|\ge cN\), and \(\log(2+\sup |Y|/N)\) has bounded moments by the safety strip. This proves the \(o(1)\) deletion including histories that had ever crossed \(p=q\). On remaining paths write \(\widetilde p=p+\tfrac12\log(2+|Y|/N)\). Then \(\widetilde p\ge q-C b\) implies \(p\ge q-2C b\) for \(b\ge1\). In upper probability estimates on these paths, we stop as well at \(p=q\) when using nonnegative height \(q-p\). We never condition the motion on (2) failing in the future.

The estimates use the large cone \(M=C_0Nj\) with first gap \(h_0\) a sufficiently large fixed constant, or, on a subfamily below, \(M=C_0 N\log j\) with \(h_0=j^{3/4}\). Both use \(P=P_M\) of NHA39-1. Choose \(C_0\) large so the first cutoff \(|Y|\le M\) holds on the whole path to \(S\) outside probability \(O(N^{-9})\), by the strip. A later argument supplies the smaller cutoff. A basic observation at any actual contact \(a_\sigma(X_T)=q-b'\) with \(|Y_T|\ge R,\ |Y_T|\le M,\ b'=0\) or \(1\le b'\le N^{7/10}\), is
\[
 P(X_T)\ge q-b'-C
        \quad\text{if }\quad \widetilde p(Y_T)\le q-b'-C_2 .          \tag{3}
\]
Here \(C_2\) is fixed. On the actual label \(|G_\sigma(Y_T,X_T)|\le C e^{\widetilde p(Y_T)}\), using the prescribed plane exactly, whereas on a maximizing short determination \(|G_\sigma|\ge e^{q-b'}-C\). Integrate \(H_\sigma\) on the \(4\pi\)-cone to connect the two. The area mean on proportional disks and integration on radial and circular pieces cost at most \(C\sqrt{M/N}\sqrt N\|H_\sigma\|_4\), absorbed by the shift \(c_M=\log j\). This proves (3) uniformly, in particular at \(T=S\) outside (2).

## 2. Paying for an earlier short contact

Let \(1\le b\le N^{7/10}\) be a deterministic shift and \(v=q-b,\ g=g_q^\sigma,\ g_v=g_v^\sigma\). Write \(\Gamma\) for NHA39-3's quantity and \(\delta_b=C_3\Gamma b/N\). Then
\[
           K_v^\sigma\subset\{g\le\delta_b\},\qquad
                             g\le g_v+\delta_b.                      \tag{4}
\]
Indeed the one-sign log maximum minus \(q\) is \(\le-c N g/\Gamma\) between \(K_q^\sigma\) and \(K_{N/2}^\sigma\) by subharmonicity and the Green comparison of NHA39-3. This gives the inclusion also after filling by the maximum principle for \(g\). The second assertion follows by bounded harmonic comparison outside \(K_v^\sigma\), including infinity.

Use the alternating list of stops of the \(X\)-projection: first meet \(K_v^\sigma\), return to \(g=2\delta_b\), meet \(K_v^\sigma\) again, and so on, until the \(q\) contact. Beyond the true stop complete the coordinate by its own Brownian motion only for an upper bound. On the lifted genuine path use the listed stops up to \(S\), including visits regardless of whether \(Y\) has previously met \(K_v^\sigma\). Their **sum** of angle laws in the exterior disk of \(K_v^\sigma\) has density \(\le C\) uniformly. In fact from the compact dominating starts first hit \(g=2\delta_b\), with bounded angular density in the \(q\) disk. Count every cycle through \(g=\delta_b\) and back to \(2\delta_b\) before \(g=0\). The kernel at the outer circle commutes with rotations and has mass \(1/2\), since the chance of the return from \(\delta_b\) in the bounded Green annulus is \(1/2\). Its successive angular laws together have bounded density. Each list visit is the first \(K_v^\sigma\) hit after one of these beginnings. From uniform angle on that Green circle this hit is uniform on the \(v\) disk by composing the harmonic laws from infinity. Strong Markov and summation prove the assertion. For a prefixed start of NHA39-3 use this larger count only in the marginal \(X\) law. Since the prefix avoids \(K_v^\sigma\), the initial genuine hit and every subsequent listed visit belong to it. In the enlarged count several beginnings might charge the same visit; this only increases the upper bound.

We record the local input from NLG37-low §§1–3 precisely. At an ordinary hit \(x\) in the \(v\) disk with bounded angle density, one may bound \(g_v(y)\) for **any actual** exterior companion \(|y|\le1\), integrated in that law, by
\[
                         C\Gamma j/N .                              \tag{5}
\]
For completeness the scale substitutions are as follows. Use only the attaining sign on both legs, with \(v-N/2\ge N/3\), and (4)'s interpolation from the lower compactum whose \(g_v\) is \(\le\Gamma\). The normalized short values on either leg are then bounded by \(\exp[-\min(N/3,(1-|z|)/\eta)]\), \(\eta=C\Gamma/N\ge N^{-2}\). On the two bent angular paths the mixed Riemann formula NLG37-low (5) uses a single \(Z_\sigma\), both of its radial turns and the actual joint zero. The two alternatives there are \(1-|z_y|<A\eta\) or \(|x-y|\le C L_\theta\), with \(L_\theta\) the maximum terminal arc length in that note at depth \(A\eta\). In the earlier-leg integral (9) the change of \(N/2\) to \(N/3\) preserves all exponentially small terms because \(D=o(j)\) and \(\eta\ge N^{-2}\). In its angular estimate (10) the logarithmic derivative cost is \(C\eta\log(1/\eta)\), by Cauchy–Schwarz on dyadic terminal annuli and integration of \(|b-p|^{-2}\) in their univalent images. The Green comparison (11) integrated against the equilibrium law plus the large-arc exceptional cost therefore gives \(C\eta(\log(1/\eta)+D)\), which is (5). No dominance by a **two-sign** threshold is needed at these one-sign visits. The proof uses no near-race or N254 estimate. In particular (5) controls a selected companion without summing low multiplicity. If \(y\in K_v^\sigma\) its value is zero, and that case cannot have \(g(y)>2\delta_b\).

At a listed visit with \(|Y|\le1,\ g(Y)>2\delta_b\), (4) implies \(g(Y)\le2g_v(Y)\). Summing (5) at the actual visits is legal by the summed angle bound. The probability of later reaching \(|Y|=R\) before \(S\) costs at most \(C g(Y)/j\) conditionally at such a visit, by optional sampling up to radius \(R\) or \(K_q^\sigma\), since \(g\ge c j\) on that radius. Thus all these visits of one shift, followed by a rise to \(R\), cost at most \(C\Gamma\) after multiplication by \(CN\). Each **additional** transition from \(|Y|\le1\) to \(|Y|\ge R\) costs conditionally at most \(\rho=C_4 D/j=o(1)\), because \(g\le C D\) on the unit disk. All such bounds may use the first possible successive hits of these radii after the indicated stopping time. A retrospectively identified ordered sequence implies the corresponding first-hit tests succeed. Intermediate visits \(1<|Y|<R\) cost \(O(N^{-8})+o(N^{-16/15})\) in averaged probability per shift by NHA39-3. Polynomially many in \(j\) are allowed even with the full \(CN\) charge.

## 3. Choice of deterministic grids

Use dyadic gaps \(h=h_0 2^l,\ l\ge0\). Fix \(0<\kappa<1/100,\ 0<\beta<\alpha/20\) and choose \(\epsilon\) of NHA39-3 so \(\epsilon+2\beta<\alpha\). Take \(E_D=1\) for \(D\le j^{1/10}\) and \(E_D=e^{\beta D}\) otherwise. Form consecutive groups, a group starting at \(a\) including all remaining gaps through \(E_D a^{1+\kappa}\). For its index \(G\) write \(B_G\) for 256 times its last gap. Thus
\[
                 256 h\le B_G\le256 E_D h^{1+\kappa}.
\]
Add an index \(G=0\) with \(B_0=256h_0\) for the case of no retained ascent. There are \(O(1+\log(j/D))\) groups meeting \(h\le\sqrt N\,j^{11}\). Indeed the logarithms of starting gaps grow at least geometrically, and when \(D>j^{1/10}\) the second is at least \(\beta D\). When \(D\le j^{1/10}\) the bound follows from \(\log j\le C\log(j/D)\).

Use the shifts
\[
             b=B_G A^m,\qquad A=2^{18},\quad m\ge0,\quad b\le N^{7/10}.
                                                                         \tag{6}
\]
They are independent of \(q\); there are \(O(j^2)\) of them. In §2 the charges \(C\Gamma\rho^m\) from visits followed by the first rise and \(m\) additional transitions, summed over all shifts, are
\[
             O(\Gamma(1+\log(j/D))/(1-\rho))=o(1)                    \tag{7}
\]
by NHA39-3. This sums over groups, not separately over all their members.

## 4. The backwards rule, with the chronology kept

We give a pathwise construction. Only the resulting necessary events will be tested by stopping. The endpoint \(T\) is initially \(S\), with \(P(X_T)\ge q-C\), \(|Y_T|\ge R\). At a restart it is an earlier genuine hit with \(|Y_T|\ge R\), \(P(X_T)\ge q-b_{\rm old}-C\). Use \(H=h_0\) initially and \(H=256 b_{\rm old}\) at a restart. Define
\[
 f(t)=\big(q-\min_{t\le s'\le T}P(X_{s'})\big)_+ .
\]
Take the last \(t_0\le T\) satisfying
\[
 \widetilde p(Y_{t_0})\ge q-64\max(H,f(t_0))\quad\text{or}\quad
 |Y_{t_0}|\le1,\quad a_\sigma(X_{t_0})\ge q-64\max(H,f(t_0)).          \tag{8}
\]
It exists by continuity, closed inequalities and the initial price \(o(N)\). On \([t_0,T]\) the price is at least \(q-f(t_0)\), and every later time fails both tests.

If \(f(t_0)\ge H\), choose the largest grid gap \(h\le f(t_0)\); it satisfies \(h\ge H\) since the floors are grid points. Retain a **new** ascent, forgetting any previous one, and set \(G\) to its group, \(m=0\). To exhibit it set \(h'=\min(h,N/16)\). The minimum on this interval is \(\le q-h\) and the final price is \(>q-h'/30\). For the latter use the fixed large \(h_0\) initially, and at each restart use \(h\ge256 b_{\rm old}\) and \(b_{\rm old}\le N^{7/10}\). Thus a rising portion from \(q-h'/4\) to \(q-h'/30\) stays between those levels strictly after \(t_0\). There \(f(t)\ge h'/30\); by failure of (8) and the pure plane,
\[
 |G_\sigma(Y,X)|<e^{q-h'}\ (|Y|\ge1),\qquad
 \max_{\rm turns}|G_\sigma(1,X)|<e^{q-h'}\ (|Y|<1).
\]
Indeed \(64/30>2\) and the constants at the actual anchor and the bounded plane in the short test are absorbed for large fixed \(h_0\). For large gaps this lies in (1) of NHA39-1. Its displacement bound rules out \(h>N/16\), and yields \(h\le\sqrt N\,j^{11}\), outside polynomially negligible probability by NHA39-2. For small gaps these upper bounds already hold.

In all cases one may retain at least \(h/6\) net increase **before** the first \(g(X)\le e^{-N}\). Indeed, even for bounded gap in the large cone, the gradient of \(P\) along this band is at most \(C N j^2\). The unweighted primitive bound with the just displayed anchor gives \(C(M+\sqrt{MN}\exp(c_M-3h/4))\). NHA39-2 §3 excludes a gain of one after the first tiny Green level, and \(1/4-1/30>1/6\) leaves room. For example, keep the portion up to the first \(q-h/20\). All such assertions refer to arbitrary subintervals, so they remain valid when \(T\) is selected from the future. The whole retained ascent is in the deterministic base set
\[
   E_{q,h}=\{q-h/4\le P\le q-h/30,\quad g_q^\sigma\ge e^{-N}\}.
\]
For both cone cutoffs,
\[
              \langle |E_{q,h}|\rangle\le C(h/N) A_j,                \tag{9}
\]
since \(g_{2N}\ge g_q^\sigma\) and the price is fixed over \(q\). The physical base areas here carry no fiber multiplicity.

If \(f(t_0)<H\), keep the retained ascent if any. Initially assign \(G=m=0\); at a restart keep \(G\) and increase \(m\) by one. Then \(P\ge q-H\) on \([t_0,T]\). In either case use (6) with the resulting indices. The gap in (8) is at most \(b/2\), since in the ascent case \(f(t_0)<2h\) and otherwise \(64 H\le b/2\). At a new ascent the shift increases by at least a factor \(256^2\) over the previous shift, and otherwise by \(A\). If the next shift would exceed \(N^{7/10}\), delete this path. Every reset \(m=0\) had \(B_G\le N^{0.55}\) by the upper bound on \(h\) and \(D=o(j)\). Consequently this deletion needs at least \(c j\) consecutive restarts since the last reset. Each such restart supplies a distinct ordered low-to-high transition below, so the full cost is \(\le CN\rho^{cj-1}=o(1)\). This also makes the construction finite.

If the first test of (8) holds, finish at that visit with \(p(Y)\ge q-C b\) using exclusion of (2). Otherwise \(X_{t_0}\in K_v^\sigma,\ |Y_{t_0}|\le1\). After the last preceding \(g(X)=2\delta_b\), take the **first** \(K_v^\sigma\) visit \(\tau\) up to \(t_0\). It is a member of the alternating list in §2: if there was an earlier \(K_v^\sigma\) visit, the last intervening crossing of \(2\delta_b\) requires a new return and then a new visit on that list. If no such crossing has occurred since a swept start, take the initial genuine visit. By (4) and continuity \(g(X)\le 2\delta_b\) from \(\tau\) to \(t_0\). Crucially \(\tau\) itself is used for an upper bound only through the actual list.

* If \(|Y_\tau|\le1\), use (7) when \(g(Y_\tau)>2\delta_b\), and otherwise finish at \(\tau\) with \(g(Y_\tau)\le2\delta_b\).
* Discard \(1<|Y_\tau|<R\) by §2.
* For \(|Y_\tau|\ge R\) finish at \(\tau\) if \(\widetilde p(Y_\tau)\ge q-4b\), with \(p(Y_\tau)\ge q-C b\) as above. Otherwise (3) gives \(P(X_\tau)\ge q-b-C\). Restart with new endpoint \(T=\tau,\ b_{\rm old}=b\).

In the last case the new endpoint, the low visit \(t_0\), and the old endpoint occur **strictly in that order** in forward time, with \(|Y|\ge R,\ |Y|\le1,\ |Y|\ge R\) respectively. This proves the compulsory transitions used above. At a step with index \(m\), the subsequent history after the current \(T\) contains at least \(m\) low-to-high transitions in their required order. A new ascent merely discards earlier credits. A low visit being charged now must first attain \(R\) before or at the current \(T\), which is additional to these \(m\). In particular (7) uses \(m\) further transitions, with no requirement about which coordinate would have won an earlier sign test.

At termination, apart from the paid exceptions, there is an earlier visit satisfying
\[
         p(Y)\ge q-C b\qquad\text{or}\qquad
                    |Y|\le1,\quad g(Y)\le2\delta_b .                 \tag{10}
\]
When an ascent is retained this visit is no later than its beginning. On the whole part from this visit through the retained ascent,
\[
           P(X)\ge q-C b\quad\text{or}\quad g(X)\le C\Gamma b/N .     \tag{11}
\]
Indeed the pieces \([t_0,T]\) have the first bound, the pieces \([\tau,t_0]\) have the second, and older shifts on the way forward to that ascent were smaller. There is no uncovered portion between successive endpoints. No assumption about an earlier ascent surviving a later reset was made.

## 5. Charging a selected antecedent in deterministic regions

For any deterministic base region containing the selected visit (10), take the first actual visit to that region with the corresponding test prior to \(S\) and before killing at \(p=q\). On the paths being bounded, the required ordered events still follow this first visit. With the first test and \(m=0\), use the nonnegative stopped height \(q-p(Y)\) to bound the conditional charge by \(C b\). For \(m>0\), a low return after this first visit has probability at most \(C b/N\) by that martingale stopped also at \(|Y|\le1\). From there use the \(m\) transitions with conditional cost \(\rho^m\) and the terminal bound \(CN\). With the second test use \(C\delta_b/j\) for reaching \(R\) and then the additional \(\rho^m\). Hence for either test the charge is at most
\[
                 C b\,\rho^m\ \Pr(\text{first such visit}),          \tag{12}
\]
with the factor \(C b\) replaceable by \(C\Gamma b/j\) for the second test. The argument applies to closed enlarged cells, or first hits of compact subsets increasing to an open enlargement, losing fixed factors in the thresholds. If the first such visit occurs before the selected one, it still precedes the required rises. No identification of a last passage with a stopping time is used.

For \(G=0\) sum without angular localization. The first test has probability \(O(s)\) since \(b\le N^{7/10}\). The second uses the sharper factor in (12). The sum over \(m\) costs \(O(h_0(s+\Gamma/j))=o(1)\) in the large cone, and also in the smaller cone when \(D\le j^{1/10}\).

For retained ascents with \(D\le j^{1/10}\) we may restrict to \(A^m\le h^2\). Indeed with (12) alone the remaining sum is bounded by
\[
  C\sum_{\text{dyadic }h} h^{1+\kappa}
                 \sum_{A^m>h^2}(A\rho)^m=o(1).
\]
For example eventually \(A\rho<A^{-3}\); the power bound is summable in \(h\), and the first excluded \(m\) is positive. This proof is uniform in the starting gap \(\ge h_0\).

## 6. Smaller-cone reduction

For \(D\le j^{1/10}\) and \(h<j^{40}\) in the large cone, (10) and the preceding restriction imply an earlier test
\[
             p(Y)\ge q-Cj^{122},\quad\text{or}\quad
             |Y|\le1,\quad g(Y)\le C j^{122}/N .
\]
Use each first test separately. The probability of reaching modulus \(C_0N\log j/4\) before it costs \(O(j^{-K})\) by the strip for arbitrarily large fixed \(K\) after choosing \(C_0\). Multiplication by the respective gap or Green charge is harmless. After the second test the probability to reach \(|Y|=1\) first is \(O(j^{122}/N)\) since \(g\ge1\) there, followed by the same strip tail for exceeding \(C_0N\log j\). After the first test, before \(p=q\), apply rectangle survival in \(0<q-p(Y)<C N\) from distance \(r\le C j^{122}\) to the absorbing edge. The probability to traverse a horizontal distance \(c C_0N\log j\) before exit is \(O((r/N)j^{-K})\). For instance the sine series with vertical side value one and zero horizontal sides in a rectangle of height \(H\) and half-width \(L\), from its center line at height \(r\), is bounded in absolute value by \(C (r/H)e^{-\pi L/H}\) for \(L\ge H\) using the factors \(1/\cosh(m\pi L/H)\) and \(|\sin(m\pi r/H)|\le m\pi r/H\). Fixed scaling of \(p\) changes constants only. Thus the full weight \(CN\) is affordable. It follows that all these remaining paths may be required to stay within the smaller cone. Repeat §§1–5 from the original endpoint, recomputing \(P\), the last visits and every index. We do not compare the two retrospective decompositions. There remain only large gaps \(h\ge j^{40}\) in either cone, smaller gaps in the large cone with \(D>j^{1/10}\), or gaps \(j^{3/4}\le h<j^{40}\) in the smaller cone with \(D\le j^{1/10}\).

## 7. Localization between the visit and the retained ascent

Fix \(h,m\) with shift (6), put \(L_M=1+(M/N)^{16}+\log j\) and \(d_0=C_5\Gamma(b+L_M)/N\). In the single-sign disk \(z=\Phi_q^{-1}(X)\), let \(d=1-|z|\). By (11) and (4) of NHA39-3 all depths from the selected earlier visit through the retained ascent are \(o(1)\). At depth \(d>d_0\) one must have \(U_q\ge cN d/\Gamma\), for \(C_5\) sufficiently large. Outside probability \(O(N^{-8})\), every subinterval confined to depth \(\le\delta\) for any dyadic \(cN^{-3}\le\delta\le1/8\) has angular range at most \(C\delta j\). Indeed the local lifted logarithm of the disk variable is Brownian after time change, in a strip of width \(O(\delta)\) on this portion. A displacement grid of step \(\delta/100\) in the disk has expected count \(O(\delta^{-2})\) by the unit disk exit clock, and after discarding the first partial step the rectangle estimate applies from each possible grid start. Sum over these scales. The argument holds also for a start already in this annulus. Visiting a union of \(n_0\) angular cells of width \(C\delta j\) at depth \(\le\delta\) costs at most \(C n_0\delta j\). This follows by completing the marginal to its exit angle after a first visit: conditional probability of exit in the union enlarged by \(C\delta\) is bounded below by the disk Poisson kernel, and the full exit density is bounded as in NHA39-3.

If the maximum depth is larger than \(d_0\), take its dyadic majorant \(\delta\). There is a point of depth in \([\delta/2,\delta]\) with \(U_q\ge c N\delta/\Gamma\), with constants adjusted for rounding. The union of angular \(\delta\)-cells with such a witness has total length at most \(C B_q(\Gamma/(N\delta))^{p_*}\) by fixed-scale comparability of Poisson kernels and Jensen applied to \(U_q\). Enlarge the cells by \(C\delta j\) and use the previous visit estimate. Thus (12) bounds the total charge at these depths by
\[
               C j B_q\,h^{1-p_*}\rho^m
\]
after summing over \(\delta\), because \(b\ge h\). The sums over \(m,h\) and the average in \(q\) tend to zero by NHA39-3 (1).

Otherwise partition the angle circle into cells of width comparable to \(d_0 j\), and enlarge each by a fixed factor so the earlier visit and ascent fit together in its enlargement. These cells overlap boundedly even after enlargement. Their number is polynomial in \(N\), since \(d_0\ge cN^{-2}\). Call \(E\) the part of \(E_{q,h}\) in such an enlargement. With a deterministic area threshold \(a_*>0\), the number of cells with \(|E|\ge a_*\) is at most \(C |E_{q,h}|/a_*\). Thus (9), (12) and the visit estimate give the \(q\)-averaged charge for these cells as
\[
              C b\,\rho^m d_0 j\,(h/N) A_j/a_* .                    \tag{13}
\]
All the choices of cells and scales here depend only on the fixed levels and the geometry. Witness cells may be defined by a supremum over compact depth bands. Rounding their endpoints or using fixed larger angular neighborhoods changes only constants.

* For \(h\ge j^{40}\) take \(a_*=c h^4/(N^2 j^{18})\). Smaller cells are excluded outside probability \(O(N^{-7})\) by the uncompressed displacement and area estimates NHA39-1 §4 and NHA39-2 §2. Now \(L_M\le C h\). Sum (13) in \(m\) using \(b\le256 E_D h^{1+\kappa}A^m\) and \(A^2\rho\to0\). The cost is bounded by \(C\Gamma A_j E_D^2 j^{19} h^{-1+2\kappa}\). Sum dyadically using (1) of NHA39-3 and the lower cutoff on \(h\).
* For \(D>j^{1/10}\), \(h<j^{40}\), in the large cone take \(a_*=c h^2/(N^2 j^5)\). The crude gradient bound \(C N j^2\) of §4 and NHA39-2 (1) apply on the subset with this bound, excluding smaller cells. The factors in (13) after the \(m\) sum are bounded by a fixed polynomial in \(j\) times \(\Gamma A_j E_D^2\), whose exponential decay in \(D\) suffices.
* For \(D\le j^{1/10}\), \(j^{3/4}\le h<j^{40}\), in the smaller cone take \(a_*=c h^4/(N^2 j(\log j)^2)\). Here \(L_M\le C h\). The sum of (13) in \(m\) is at most \(C\Gamma A_j j^2(\log j)^2 h^{-1+2\kappa}\). Since \(\Gamma A_j=o(j^{-3/2})\), the sum over these \(h\) tends to zero. For this last case the exclusion of small cells requires a conditional argument.

## 8. Small cells in the smaller cone

For this case \(b\le C h^{3+\kappa}\). At each fixed \(h,m\) and each cell with \(|E|<a_*\), start at the **first** visit of each type in (10) with the earlier depth and angular restriction to this cell, also requiring \(|Y|\le M\). Sum probabilities of these visits over cells: the sum is \(O(1)\) by the visit estimate of §7. Each selected ascent occurs after the corresponding first visit even when there was an earlier visit in the same cell. No localization in the intervening times before the ascent is needed.

At the first type of visit set \(r=N/h^3\), and end an early stage on first reaching \(q-p(Y)=r\), \(p(Y)=q\), or \(S\). The initial gap is at most \(C b=o(r)\). The chance of horizontal displacement \(>N/h\) in that stage is at most \(C e^{-c h^2}\) by a strip of height \(O(r)\), even conditionally on the visit. This is negligible with the full \(CN\) cost and the summed visit probabilities since \(h\ge j^{3/4}\). Vertical displacement is \(O(r)\). For the low type of visit end the early stage on reaching \(|Y|=1\) or \(S\). Thus the moving anchor stays during the early stage within \(O(N/h)\) of a fixed lattice center in the distant case, on the appropriate lifted turn, or within 2 of the origin center for the low case. The distant center starts at modulus at least \(cN\); the disk of displacement cannot wind in \(Y\). The base \(X\) may wind arbitrarily, which is why the double-cover oscillator of NHA39-2 §3 is used.

If the portion of the retained ascent before the early-stage end gives a net increase at least \(h/13\), the lifted fixed-center price of NHA39-2 §3 increases by at least a fixed positive fraction of \(h\) there. Its projected gradient on that portion is bounded by \(C M/h\). All lattice centers, cells, gaps and shifts form polynomially many deterministic choices. NHA39-2 (1) thus forces area at least \(c' h^4/(N^2 j(\log j)^2)\), excluding this after choosing \(c<c'\). If the early gain is smaller, the later portion has gain at least \(h/13\) since the original was at least \(h/6\). This includes the possibility the whole ascent comes later. The intermediate stop must then be at gap \(r\) or at radius 1 respectively. Its conditional probability is at most \(C b/r\) or \(C\Gamma b/N\), by the nonnegative height or Green martingale. Starting again at that stop, NHA39-2 §§1–2 give probability \(O_K(h^{-K})\) of such a later ascent inside this prescribed \(E\), since \(a_*=o(h^4/(N^2(\log h)^{30}))\). This last inequality uses \(\log h=O(\log j)\). The upper bound is uniform in the genuine restarted state and imposes no conditions on the intervening trajectory except for the successful portion. The total cost at these \(h,m\) is at most
\[
                       C_K(b h^3+\Gamma b)h^{-K}
\]
after summing cells and multiplying by \(CN\). There are \(O(1+\log h)\) allowed \(m\) by \(A^m\le h^2\). A fixed sufficiently large \(K\) makes the dyadic sum \(o(1)\). This final charge did not use any additional \(\rho^m\) reduction.

All cases have now been accounted for, proving (1). Every step through §8 takes place before the safety stop. In particular it does not require an inverse of a label or an extension of a trajectory after an inaccessible boundary, nor any conclusion on the near defect \(L_N\). The fixed pure plane is used at real transported high anchors and to exclude intermediate labels on the true sign's short test, with the precise logarithmic normalization of \(p\). A mixed incidence need not have these values or this one-puncture structure.