# NCC48-06. An unpriced step consumes unbounded local time of leading physical ties

Use NCC48-05, retaining any of its nontrivial scalar representations with nonzero regular coefficients after omitting identically zero terms. Write
\[
 q_i=b_i(a_i)_z,\quad X_i^0=\log|q_i/q_1|,\quad
 K=\max_i X_i^0,\qquad X_1^0=0 .
\]
The superscript $0$ distinguishes these real processes from disk coordinates. Use the penultimate angular clock $dT=r^{-2}dt_z$ and $dT'=\rho^2dT$. All statements are on the ordinary final segments of the finite selected diagrams. There the $q_i$ are nonzero holomorphic germs at the motion and each $X_i^0$ is a real continuous local martingale. The increasing term $L$ in $K=K(0)+M_K+L$ is the local time of the leading ties in the following precise sense: form successive maxima using Tanaka's formula. Retain the increasing local time increments of a tied pair of leaders whenever that maximum still attains the final maximum. This rule is made precise below and does not count arbitrary ties below the maximum.

Let
\[
 A(T)=\int_0^T (1-\rho^2)_+\,dT,\qquad
 \tau(T)=\sum_i\langle X_i^0\rangle_T,\qquad
 \ell(v)=\log(10+v)\,[\log\log(100+v)]^{1+\epsilon},\quad \epsilon>0.
\]
At a first unpriced step,
\[
 L\longrightarrow\infty,\qquad
 A(T)\le C_\epsilon (1+L(T))\,\ell(1+L(T)),\qquad
 L(T)\le C\sqrt{(1+\tau(T))\log\log(100+\tau(T))}.                  \tag{1}
\]
Thus **exact changes or ties of the leading moduli** are needed, and the increasing term must diverge, beyond the existence of near cancellations. This criterion uses a clock of the relative physical slopes only. If all relative physical logarithms have finite bracket then the loss is excluded regardless of how large a common absolute derivative fluctuation is.

For exactly two terms one has $2L$ equal to the symmetric local time at zero of the single nontrivial real ratio logarithm. Moreover for every fixed real $v$ the same bounds through the middle term in (1) hold with this local time taken at $v$, all fixed countable levels simultaneously. The ratio $q_2/q_1$ then revisits every nonempty open subset of the punctured complex plane. In particular $m=1$ at a two-step first loss (NCC48-04) would require this behavior, even if no critical point lies on the actual motion.

## Proof

At retained ordinary times, local logarithms of the nonvanishing holomorphic functions give the martingales. A zero of a nonzero germ is polar. Earlier univalent slopes in the $z$ parameter are nonzero throughout sufficiently late actual neighborhoods by NCC48-03. A zero of the last step derivative or of the scalar $B$ in NCC48-05 can likewise be avoided on the Brownian motion. We never regard a reciprocal derivative as holomorphic across a projected critical value. Use ordinary rational restarts with chart stops and then the event of remaining on the indicated terminal portions.

For the maximum use $K_j=\max(K_{j-1},X_j^0)$, $K_1=0$. Tanaka's formula in its symmetric convention gives martingale part selected from the two active martingale parts, with half weight on equality, and increasing part
\[
 dL_j=\left(1_{\{K_{j-1}>X_j^0\}}+\tfrac12 1_{\{K_{j-1}=X_j^0\}}\right)
             dL_{j-1}+\tfrac12\,d\mathcal L^0(K_{j-1}-X_j^0).
\]
Here $\mathcal L^0$ denotes symmetric local time at zero. This is just the formula for the absolute value in the representation of the maximum by the sum and absolute difference. It gives the claimed support and $\langle M_K\rangle\le\tau$ by convexity. The last estimate of (1) follows by applying the Brownian maximal bound of NPR47-02 to each $X_i^0$ and $M_K$ with bracket cutoff $\tau$. Finite bracket means finite limit. In these estimates one may take $\tau=O(1+T)$: the regular coefficient logarithms have finite terminal limits, and Koebe on the fixed input disks of NCC48-03 gives $|\partial_z\log(a_i)_z|\le C/r$ there. Finite limits of the continuous real local martingales on a terminal event imply finite bracket by Brownian time change.

Consider the actual process
\[
             H=\log(S/r)+\log |B\,\partial_w c/q_1| - K .            \tag{2}
\]
By (2) of NCC48-05 and earlier slope comparability, $H\le C$ throughout the late path. The constant does not grow as $T$ increases. All non-height terms in (2) except the maximum are local martingales, including the ordinary scalar $B$ in the representation at actual states. The heights in their own angular clocks give
\[
                H=H(0)+M+\tfrac12 A-L+O(1) .                       \tag{3}
\]
Here $M$ is a real continuous local martingale and the bounded error is the negative part integral for the height drift from NPR47-08 §2. No bracket bound for $M$ is presumed. If $L$ stays bounded, (3) bounds $M$ above throughout the final segment. It has a finite limit there by Brownian time change, so $A$ remains finite. This contradicts $S/r\to\infty$ by NPR47-08 §2.

For the quantitative bound, localize the eventual upper bound for $H$, the initial value and the error in (3) using integers after countably many restarts. Until $L=2^{j+1}$, the martingale $M$ on that event stays below $C+2^{j+1}$. The ordinary two-level hitting bound gives probability at most $C'/[(j+2)\log^{1+\epsilon}(j+2)]$ of reaching
\[
               -2^j(j+2)\log^{1+\epsilon}(j+2)
\]
before $C+2^{j+1}+1$. This estimate may stop at chart/lifetime stops and only concerns actual motion before the stops. Sum over $j$. Along the indicated eventual event one concludes $-M=O((1+L)\ell(1+L))$. Inserting this into (3) proves (1). These local martingale estimates are never taken under conditioning on a prescribed terminal folded diagram.

For two terms replace $K$ by $(X_2^0-v)_+$, a bounded difference from the original maximum, and repeat (2)–(3). This gives the fixed-level variant. The real bracket is infinite, so the complex logarithm of $q_2/q_1$, continuously lifted along the motion, is a planar Brownian motion in an infinite common clock by conformal time change. Planar recurrence gives the stated open-set visits. For a finite initial list with only one remaining term, $L=0$ already contradicts (3).

These facts are necessary conditions. In particular an infinite local time for a nonconstant complex ratio is consistent with ordinary Brownian recurrence. The argument does not bound that total time independently of the input clock. It invokes the physical pressure estimate of NCC48-05; the semimartingale identities in isolation are not a purity test.
