# N376. Quantitative separation of the actual frozen profiles on a shortest path

Work at a typical terminal path of N369 satisfying NRY47-2 and N347. Write $x_i=\xi_i e^{iw_i}$ with $s_i=\Im w_i$ tending to zero, $a_i=\psi(x_i)$, and $A$ for the ordinary argument of the starting mark. Use one path of length $m$ with all low limits separated. Both the shortest folded and shortest forward versions of N369 are allowed. Fix $1\le j\le m$, with prefix ending at $b=j-1$. Write the full marked profile at slot 0 as $P(A)$ and the full test profile of slot $b$ on the edge to $j$ as $Q(t)$, both normalized to free input coefficient one. Thus $P(A_{\rm current})=Q(a_j)=0$ on the actual joint germ. The successive incidence equations inside the prefix give factors
\[
         \theta=\prod_{i=0}^{b-1}(-\sigma_{i,e_i}/\sigma_{i+1,e_i})
\]
with empty product one. Form the scalar residual of $Q(t)=\theta P(A')$ by solving coordinate 1 for $A'$ near the mark, then taking the difference in coordinate 2. Exchange coordinates to use a nonzero ordinary pressure pivot. At terminal states use the **full** frozen profiles of slots $b,0$, i.e. $Q_*,P_*$. As a function of $w$ take $t=\psi(\xi_j e^{iw})$. Denote the terminal scalar by $H_*(w)$.

For $R_n=n^6 2^{-n}$ and any fixed $l\ge 10$, almost surely for all large $n$ the scalar is defined and uniformly bounded on
\[
                 |w|<10 R_n,\qquad \Im w>R_n n^{-l}.               \tag{1}
\]
Moreover on a fixed compact disk about $i$ in the scaled coordinate $w/R_n$, say radius $1/10$, one has
\[
                        \sup |H_*|\ge \exp(-n^{14}).                \tag{2}
\]
The assertion is for the specific late determinations, with no extension through $L$.

## 1. Intrinsic evaluations

At slot $j$ take a small fixed angular cap and the preimage of a small fixed physical disk about $a_{j,*}$, with buffers. Use their intersection component containing the late tail. This component is simply connected as follows from the Jordan criterion. Indeed a Jordan loop in the cap bounds a disk there and the maximum principle keeps $\psi$ in the physical disk on its inside. The free input $F_j$, the independent evaluations $M_j$ with increments $K_j F_j\,da_j$, and the position are holomorphic on the component with the actual late determination. For $M_j$ use a primitive starting from the actual state at a late point. In particular the edge formula NSC22-01 (1) on this component is
\[
 Q(t)=F_b+M_b(a_b,t)+
  \frac{\sigma_{j,e_b}}{\sigma_{b,e_b}}\big(F_j(t)+M_j(t,a_b)\big)
                 +H_b(a_b,t).                                      \tag{3}
\]
The $b$ data here are at a chosen base state. The $j$ data are taken at the independent test $t$, with the same primitive irrespective of the base point. This is the full profile in the variable $t$ at ordinary base positions, by the regular separated two-leg formula, including the weighted entire terms and the actual determination. In particular it is eligible for the ordinary moving-family test in NRY47-1 §§2–3. At terminal base data take (3) by a limit with the test fixed.

The $j$ data on (1), and on its enlargement by fixed factors, tend uniformly to their terminal data. First $\psi$ has that property by N365 (1) and the logarithmically enlarged cone estimates, or distortion and integration on segments of quasihyperbolic length $O_l(\log n)$ from a depth $2^{-n}$ first hit. Thus the connected enlarged truncated cap belongs to the component, since that first hit after a fixed ordinary restart is at angular distance $O(n^4 2^{-n})$. On new unconditioned $j$ trials from the hit, a fixed change of any $F_j,M_j$ before projected exit of the component has probability $O(2^{-n})$. In fact up to the smaller simultaneous buffers this is N369 §2, using comparability of all $s_i$ there at the start, and buffer exit itself costs that much. True earlier loss cannot occur by N369 §1. This bounds changes of the intrinsic data independently of lifts. Any fixed excessive value in (1) would force a connected superlevel crossing to a fixed fraction of local depth by a scalar norming functional and the maximum principle. Reaching the crossing costs at least a negative power of $n$ by the $O_l(\log n)$ buffered disk chain and a final separating loop, as in N365 §4. This is impossible. Use a countable sequence of fixed thresholds. The limiting $Q$ at these tests tends to zero by (3) and the terminal edge equation. The inverse of the first marked component is regular there by pressure polarity. This proves the upper assertion.

## 2. A test at an adapted ordinary time

At each ordinary time $\tau$ use the same residual with base data taken at $\tau$ and center $t=a_j(\tau)$. Differentiate in the local angular translation $x_j(\tau)e^{iu}$ at $u=0$ with the base held fixed. For some finite $q\ge1$ its order $q$ derivative $B_q$ is not identically zero as an ordinary germ of the simultaneous base. Otherwise the residual vanishes in a product neighborhood since its order zero value is zero by the genuine equations. This gives the moving profile identity of NRY47-1 (2) with different ordinary tests. That proof rules it out even if $b=0$, when the tests are separated on the same slot. This is where the two prescribed plane growth laws, the mixed equation with its weight, and first inward nonextension enter.

$B_q$ is holomorphic along the ordinary motion, with isolated zeros avoided almost surely. On all sufficiently late points
\[
                 \log^+|B_q|\le C+q\log(1/s_j).
\]
Indeed §1 works on relative disks at every such point by the logarithmic cone estimate N365 (1), with $2^{-n}$ comparable to $s_j$. The inverse at the current base data remains in the same regular neighborhood. Apply Cauchy in $u$.

At the first hit $\tau_n$ of $s_j=2^{-n}$ after a fixed restart, almost surely eventually
\[
                     |B_q(\tau_n)|\ge e^{-n^3}.
\]
Use countably many ordinary restart charts inside fixed buffers with fixed $q$, bounded initial $|\log|B_q||$, and a fixed integer upper constant in the preceding estimate. Stop on leaving chart conditions or exceeding that bound. Up to $\tau_n$ the harmonic local martingale $\log|B_q|$ is bounded above by $C+ q n\log2$. By the nonnegative supermartingale inequality applied to its deficit below that constant, hitting $-n^3$ costs $O(n^{-2})$. Sum, then retain paths obeying the bounds. A later fixed restart does not affect late first hits. All chart choices and comparisons transfer by N361. No martingale is conditioned on a final diagram.

On $|u|<2^{-n}/4$ the residual at $\tau_n$ must thus have modulus above $e^{-2n^3}$ somewhere by Cauchy. Choose one such test measurably from a countable dense list in $u$ at $\tau_n$. Keep that $x_j(\tau_n)e^{iu}$ fixed, including its intrinsic $j$ data, and continue **only the base** along the original motion. This gives an adapted bounded holomorphic scalar up to state and inverse stops. More precisely use countable buffered data neighborhoods where (3) and the scalar inverse are defined with fixed bound $C_0>1$, imposing at the test time that the independently frozen test data lie in the corresponding neighborhood. Discard the trial if no such test exists. Along the retained tails one can fix such neighborhoods eventually by §1. No test relative to a future endpoint is needed to apply the martingale estimate.

For the selected test the nonnegative logarithmic deficit below $\log C_0$ reaches $n^6$ with conditional probability $O(n^{-3})$ before these stops. The bound also covers a strict crossing at the limit by continuity. Summing gives at the selected point $w_n$
\[
         |H_*(w_n)|\ge e^{-2 n^6},\qquad
         \Im w_n\asymp 2^{-n},\qquad |w_n|\le C n^4 2^{-n}.
\]
The inverse agrees with the terminal branch by the small fixed buffer. From $w_n$ the probability to hit the disk in (2) before exit of (1) is at least $c n^{-6}$ by the flat boundary estimate in the scaled cap as in N374. Use $\log(C_0/|H_*|)$ with enlarged constant if needed. If (2) failed its initial value would be at least $c n^8$, impossible. This proves (2). No uniform constants across all terminal paths or physical derivatives through $L$ are asserted.
