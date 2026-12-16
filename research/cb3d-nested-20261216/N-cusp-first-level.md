# N158. Both individual lower orders at an isolated toroidal pair must be infinite

Continue with the physical cusp of NPH-1–5 and N156. We use $G(t)$ here in the **original** convention of NPH-5, with the penalty $\eta=-\log(c-e)$ and $t=\Re\eta$. Choose the inner geometric cutoff $R_1$ large enough as in that construction. For each entry $j=+,-$ put
\[
       L_j(T)=\log M_j(e^{-T}),\qquad V_j(T)=\log L_j(T).
\]
In particular $V_j(T)\ge cT$ by NPH-4 after decreasing the positive constant. We prove, with some uniform $C$ for all sufficiently large $T$,
\[
                G\big(T+C\log V_j(T)\big)
                      \ \ge\ V_j(T)/3-C\log V_j(T).                    \tag{1}
\]
Thus a bounded limiting slope of $G$ forces a common upper bound $V_\pm(T)=O(T)$, contradicting N156. By the finite-slope implication of NPH-5, a finite **lower** order of even one entry would give this bounded slope. Consequently
\[
                 \lim_{T\to\infty} V_\pm(T)/T=+\infty,
                 \qquad \lim_{t\to\infty}G(t)/t=+\infty .
\]
This conclusion leaves possible singular germs with growth faster than every finite order. We do not assert that they are realizable.

## 1. The true singular column and its fixed logarithmic correction

Fix the sign $j$. For $|q|$ large and $|c-e|<r_0$ on a small punctured disk, use the weighted periods $P^w,D^w$ of N156, for this entry. The short one $D^w$ is holomorphic across $c=e$, and single-valued for the large $q$ annulus including arbitrarily many turns. The complementary one gains a fixed integral multiple $dD^w$ on a positive $c$ turn. In fact a circuit acts by a squared twist with the regular short cycle fixed (no overall sign since this column extends and is not the zero germ). In $q$ the scale sign cancels the weight. Hence
\[
             Y(q,c)=P^w(q,c)-\frac d{2\pi i}\log(c-e) D^w(q,c)
\]
is single-valued and holomorphic on the whole indicated product. As in NPH-6, the regular column and its $q$ derivative on a slightly smaller product are $O(\exp(C\sqrt{|q|}))$ by the compact-rectangle continuation. In the same region
\[
             \partial_c\partial_qY=
             \tfrac14\big(k^2+(q-c)^{-2}\big)Y
                         - \frac{d\,\partial_qD^w}{2\pi i(c-e)} .      \tag{2}
\]
In particular subtracting the logarithm does **not** give the homogeneous equation. At a root in $V$ with $|a|\ge R_1$ the marked complementary coefficient has absolute value the fixed integer $m\ne0$. The short coefficient and the subtracted term together are bounded in modulus by $C(1+|\eta|)$ in this representation. This uses the fixed logarithmic coordinate of NPH-5, exactly as in N156 §3, even after arbitrary winding. The entire part is the unit plane plus compact sine layer. Consequently
\[
                   |Y(a,c)|\le C(1+|\eta|)\exp(C |a|) .              \tag{3}
\]
All compact charts and cutoffs in this argument can be chosen with fixed margins. Take the large anchor $a_0$ in NPH-4 beyond the inner cutoff of the $q$ annulus and $R_1$ still larger. Increasing $R_1$ in the NPH-5 envelope only decreases $G$ for positive values. Hence a lower estimate with this cutoff implies the same estimate for the earlier envelope. The estimates at an anchor may alternatively be transferred by the compact rectangular comparison of NPH-4.

## 2. A single singular entry gives a uniform high target

Write $s=L_j(T)$ and $A_s=s^{1/3}$. Use $R_0<\min(|a_0|,R_1)$ fixed in the above range. Define
\[
      J_s(c)=\sup_{R_0\le|q|\le A_s}|Y(q,c)|,\qquad
      B_n=\{e\}\cup
        \{0<|c-e|\le r_0:\ J_s(c)\ge \exp n\}.
\]
Here $n$ ranges through integer levels between $s/8$ and $s/2$. The continuous subharmonic $J_s$ has log maximum $o(s)$ on every fixed compact opposite annulus, by the Goursat estimate in NPH-4. Yet at some $e^{-T}\le|c-e|<r_0/2$ it is at least $\exp(s-O(1))$. Indeed the large value in the definition of $M_j$ is in this neighborhood for large $T$. In bounded-sector frames there the change to $P,D$ is a bounded matrix with bounded inverse, $D$ is bounded at the fixed anchor, and the logarithmic correction at the test point costs at most $O(1+T)$. The weight there is bounded away from zero. This proves the assertion. By the superlevel argument of N139, every $B_n$ is connected to $e$, and in particular contains a continuum reaching distance $e^{-T}$. These sets are inside the open disk for large $s$.

Take a regular start on the actual component with $|a_*|>2R_1$ and $0<|c_*-e|<r_0/4$, available by NPH-3. Choose $R_1$ large enough that while $|a|\ge R_1$ this component cannot exit the working $c$ disk: at its rim $c$ lies in an ordinary compact part and N152 bounds $|a|$. The $x$ coordinate remains inside the annulus of NPH-1 for large $|a|$, and there is no other lateral boundary. Choose $n$ uniformly in the integer interval $[s/3,s/2]$, independently of Brownian motion in $c$ from $c_*$. Stop that motion at the first hit of $B_n$ or departure from the disk. The motion lifts on the actual joint curve as long as $R_1<|a|<A_s$, up to these stops almost surely. Indeed the coordinates on each such finite stopped path are bounded, the $c$ path avoids the point $e$ and countably many projection exceptions, and the compact normalization and the local power charts apply.

We claim that with probability $1-o(1/\log s)$ a hit before disk departure cannot carry a root of this lifted path with $R_1\le |a|\le A_s$, provided the lift has stayed in that band. The estimates will be for the full base path stopped at the level or disk, whether or not the lift has already left the band.

## 3. Flatness at the hit without neglecting (2)

The process $\eta$ from its fixed start, in its own clock, stays in a right half-plane until the disk exit. Therefore
\[
        \Pr\{\sup|\eta|>(\log s)^3\}\le C(\log s)^{-3}
\]
as in NPH-3. Use this additional cutoff. Then the forcing term in (2) has size $\le\exp(C s^{1/6}+C(\log s)^3)=\exp(o(s))$ throughout the test annulus. At the first exit at level $l$ (or disk exit) the first term has prior size $\le C e^l$.

For details of the flatness estimate take the normalized fourth norm with area divided by $A_s^2$ on the annulus. Average over $n$ as above. The last $1+\lfloor\log s\rfloor$ successive increments between exits at levels $l-1,l$ before exit at $n$ all take time at most $s^{-4/3}$ except with probability $O(s^{-b})$ for some $b>0$. This is N139 (1) for the fixed disk and length scale $s^{-2/3}$, summed over the indicated shifts. Its hypotheses hold for these sublevels and all the required earlier levels by connectedness, with fixed linear room in the level range. Allow a fixed large multiple of $\log s$ for the total clock, excluding probability $O(s^{-2})$ by the geometric tail of the exit time from a bounded disk. The latter bound follows by requiring the Brownian displacement on each unit interval to be less than the disk diameter if the path has not yet exited.

Apply the scalar fourth moment martingale bound to the increments of $\partial_qY$ in (2), with the additional stops just described, and integrate in $q$. For a last increment the expected fourth norm is $\le C s^{-2/3} e^l$. The earlier aggregate increment to the beginning of this list costs at most $C\sqrt{\log s}\exp(n-\lfloor\log s\rfloor)$ in the same norm. The initial derivative has log size $o(s)$ by the compact-chart bound and Cauchy. Consequently except with probability $o(1/\log s)$ the derivative at the hit has normalized fourth norm $o(e^n/A_s)$, by Markov (for example require relative error $s^{-1/8}$). These estimates are applied to the stopped increments, using them on the event that none of the extra cutoffs intervened.

The oscillation of $Y$ throughout the annulus is then $o(e^n)$ by the radial and circular integration estimate N140 (3), which also holds on the single annulus with this normalization. At an actual hit $J_s=e^n$, so everywhere there $|Y|\ge e^n/2$. This contradicts (3) at a root in the band with $|\eta|\le(\log s)^3$. This proves the claim.

## 4. Reaching the upper height

Stop the lifted first height at the two height circles or the hit. The opposite disk exit is inaccessible in the band. By optional stopping of the bounded harmonic function $\log(|a|/R_1)$ and the claim, the upper circle is reached with probability at least $c/\log s$ before or at the hit, for all large $s$. The base can reach distance $e^{-T}(\log s)^{-P}$ from $e$ before that hit only with probability $\le C(\log s)^{-\gamma P}$, by the successive annulus winding test N143 §3 on the continuum in $B_n$, uniformly in $n$. Choose $P$ with $\gamma P>2$. We can therefore select an actual upper point with
\[
          |a|=s^{1/3},\qquad |\eta|\le(\log s)^3,\qquad
                   \Re\eta\le T+P\log\log s.
\]
Its real logarithmic coordinate tends to infinity by N152. The definition of $G$ gives (1) by eventual monotonicity. If $G$ has bounded slope then (1) gives $V_j(T)\le C'(T+\log V_j(T))$, which implies $V_j(T)=O(T)$ for both entries as claimed.

The argument uses neither an unproved finite-strength representation of the singularity nor a second incident experiment. The upper test (3) in isolation is not a pure-only condition. The use of N152, NPH and N156 carries the actual two prescribed planes, opposite radial determinations, and nonzero physical cusp mark. The remaining case of infinite lower order cannot be discarded because such growth has been forced.
