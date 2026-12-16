# NTL53-03. Quantitative localization of all genuine payments at the first possible loss, without a simple-contact hypothesis

Use the one-sheet finite expanding case and genuine terminal conventions of N396. Let $m$ be the first positive directed marked return length. Consider loss of reverse price at step $m+1$ of a path starting at a genuine mark. On a.e. such path let $x$ be its initial angle, $h=h_{m+1}$ the fixed bounded payment function of N396 on a local arc, and $w(t)$ the centered last angular displacement from its observed terminal angle at an accepted input $t$. Use small fixed terminal-neighborhood lists as in N396 §1; the statement on $w(t)$ concerns the lists that pass those tests. Take $r=e^{-n}$, $n$ integer, and $D_j$ from NTL53-01.

For some $\kappa>0$, for all sufficiently large $n$,
\[
 \left|\left\{ |t-x|<r:\ t\text{ accepted},\
                     |w(t)|> r e^{D_6(n)}\right\}\right|
                    \le e^{-\exp(n^\kappa)} .                      \tag{1}
\]
This includes $h(t)> r e^{D_6(n)}$. There is no extra assumption on the order of first disagreement of the two pressure profiles. All contacts that could still support such a loss are covered. The constants and the starting index may depend on the observed path. This strengthens the near-linear scale bound at the first possible loss in N400, but does not eliminate the borderline inverse-square moment of N396.

## 1. Type of failure and actual earlier-slot control

If (1) fails on positive measure, include that failure as a shortening-invariant terminal test before applying the infinite inverse-list argument in NTL53-01. Measurability uses the fixed countable angular and state neighborhoods of N396, the a.e. list interpreted there, and the usual completed projection for exceptional null sets. An assertion with some positive exponent can use the countable list of rational exponents. The angular center and limits are properties of the true terminal tuple. Work on one eligible member of this failed test with the estimates in NTL53-01–02. Extend forward from the last low to a second actual mark if needed, as in N392; additional supports used in NTL53-01–02 are **not** retained in the following trial.

Start the genuine trial from the original first attainment of depth $r$ in the input $w_0$ (centered at $x$). Stop at $|w_0|=r n^{12}$, the genuine first death, or the fixed chart and state stops of N388 and N392. Up to the input side and first death the lists, retained positions, memory charts and determinations stay in the prescribed small buffers except on an event of probability $\le e^{-\exp(n^b)}$ for some $b>0$, by those results. Here and below one may decrease $b$ after a finite number of steps.

The earlier angular slots through $m$ stay in their respective boxes $|w_i|\le C r n^{12}$ with the same type of exception. To check this use the true N394 graphs on that enlarged region above a bottom $\delta'=\exp(-\exp(n^{b'}))$ of sufficiently reduced exponent. The initial element follows those graphs until the first hit of $\delta'$ or an earlier stop. The real-jet and height estimates of N394 give heights $\le C\delta'$ for all these slots at the first hit, by taking the graph errors much smaller first. After that hit each projected angular Brownian motion moves by at most $r$ before real exit, except with probability $O(\delta'/r)$ by half-plane comparison. Earlier stops only shorten the trial.

We need the following sharper physical and memory estimate on these earlier slots up to the stops:
\[
      |a_i-a_{i,*}|+\|M_i-M_{i,*}\|\le r e^{C D_2(n)}
                       \qquad(0\le i\le m),                         \tag{2}
\]
again outside an exceptional event of the same type. Here $M_i$ means the independent memories, not the moving free inputs. The initial errors satisfy this bound by NPR47-02, the comparability N371 and the individual memory clock estimates. For the trial, use the clock argument of N400 §2 as follows. Above a depth $\delta''=\exp(-\exp(n^{b''}))$, $b''<1/2$ small, the physical image of the specified angular box lies in a disk of radius $r\exp(C D_1(n))$ by N398, applied at a slightly enlarged scale to absorb $n^{12}$. Start each projected trial at depth comparable to $r$. The unweighted expected physical clock accumulated below $\delta''$ before the stops is $\le C\delta''/r$ by the half-plane Green kernel and finite area of the univalent collar. Stop also at first use of $\sqrt{\delta''}$ of that clock, at cost $\le C\sqrt{\delta''}/r$.

For a completed physical planar Brownian motion, the chance of spending at least half of a clock interval of length $T$ inside a disk of radius $l$ is $\le C e^{-cT/l^2}$ when $T/l^2$ is large. Indeed in blocks of length $K l^2$ the expected occupation fraction is $\le C(1+\log K)/K$ by the heat kernel from any start. The chord majorant for the exponential of a variable in $[0,1]$ and conditional iteration give the assertion for fixed large $K$. Thus total physical clock exceeding $T=r^2 e^{C' D_1(n)}$ costs a doubly exponential exception by taking $C'$ large. The independent increments are bounded analytic martingale integrals in that clock. Their exponential maximum estimate of N367 §1 at threshold $r e^{C D_2(n)}$ gives (2), with constants enlarged. This estimate allows repeated visits to the very shallow layer.

## 2. Transfer to the full penultimate jet

Let $R=2^{-N}$ be one of the good heights of NTL53-02 §4 chosen so that
\[
               \log(R/r)=\tfrac12 D_6(n)+O(\log^2(n+2)).
                                                                    \tag{3}
\]
Such a choice exists for all large $n$ by that result after converting bases. In particular $N\asymp n$. The initial $w=w_{m+1}$ has modulus $\le r e^{C D_2(n)}$ by NPR47-07 and the typical projected angular offset bound, so it starts below $2R$ in modulus.

Up to all the stops on a good trial, whenever $w$ lies in the central cropped region of (1) of NTL53-02, it belongs to its bad set. It suffices to show this where the intrinsic buffers hold and all $|G^{(j)}|\le e^{D_3(N)}$ through order $\ell-1$; other points already belong to that set. Use the **current** last data throughout, and subtract the original terminal equations in all earlier slots as in N378. The errors are bounded by (2) by the separated memory representation, and the free input differences telescope with their exact incidence factors. Thus
\[
                      Z_*(c)-W_*(A_{\rm current})
                                    = O(r e^{C D_2(n)}).
\]
First-entry inversion gives $\widehat A(c)-A_{\rm current}$ of the same order. For the ordinary graph derivatives, the partials of positive order in the test variable do not contain the additive free input at their base; the changes are again of this order by (2). Similarly the changes in the $Z$ partials through order $\ell-1$ with the last data retained cost at most $r e^{C D_2(n)}(1+\sum_{j\le\ell-1}|G^{(j)}|)$, by the separated formula. A change of the unknown additive input at $u$ disappears from each positive test derivative. Use the graph polynomial of NPR47-06 or ordinary scalar implicit differentiation. The current residual of order $\ell-1$ is **zero** by analytic identity on the chosen germ, continuing to all ordinary chart points of the trial. Consequently
\[
                        |J(w)|\le r e^{C' D_3(N)}
                                       \le R e^{-D_5(N)}.           \tag{4}
\]
This includes $\ell=1$ by the undifferentiated equation itself. The actual chart need not carry any of the extra inverse histories used for the lower test. In particular no new regularity of $G'$ or higher derivatives is asserted at an unrelated near-real point: excessive derivatives were included in the bad set.

By NTL53-02 the chance of crossing to $4R$ on such a trajectory is at most $C\exp(-c e^{N^\alpha})$. A limiting displacement past $4R$ forces a crossing before death by continuity. All estimates are uniform for large $n$ on this one eligible observed history. This uses the unconditioned charged trial and not a motion conditioned on a simultaneous terminal angle.

## 3. Return to true payments

The input first hit has horizontal error $\le C r n^4$ by the usual half-plane law. The density of real exits on $|t-x|<r$ before the side $r n^{12}$ is at least $c/(r n^8)$ by half-plane hitting and side subtraction. Complete at earlier charged exceptions. At a true death the last angular position on the retained list is its physical terminal value interpreted by N396. As $4R<r e^{D_6(n)}$, the exceptional probability just proved forces (1) by this density lower bound, decreasing the final exponent. This contradicts membership in the original failure test.

The two actual entries and their differentiated independent memories enter through NTL53-01 and the exact last-variable comparison (4). A mere angular Pick function or a mixture with uncontrolled exterior growth does not supply these pressure pivots and nonidentity hypotheses. The normalization and pure growth inputs in N347, N376, N386 and NPR47-04 are retained. This is a necessary restriction in the one-sheet finite collar, not a proof for general nested bodies.
