# NCY43-19. A trace differential for a finite low chain and synchronized deep inputs

Here is an extension of the linear probe beyond a single low input. The input and the other low vertices need not be single-valued in one another. We keep the actual one-sheet finite expanding alternative, the tilted terminal chain of NCY43-18, and NCY43-17, so each pole-bearing low input has just one active pole. Isolate the chosen tuple of terminal **disk angles** along the chain: at each step keep every successor with the designated limiting angle. At the last step keep the pole over each resulting path. Call this finite list the retained paths.

Use $x=x_1$, $b=b_1$, $W$ the real width of the tagged $A$ over $x$, $n=\log W$. We prove the lattice condition of N299(ii) almost surely on the following part of the common event:
\[
   b/n\to\infty,\qquad
   b-b_i=O(\log(2+b))\ \text{along every retained path}.            \tag{1}
\]
A sufficient condition for the depth comparison, including a test in terms of inverse multiplicities of the terminal angles, is given separately. It is not assumed for arbitrary chains.

## 1. Proper local lists and the regular observables

Use the angle tuple from a given path and separate all other limiting angles at each stage by rational disk neighborhoods. Distinct angles can be separated this way on a late terminal chart since only finitely many choices are under consideration. All designated low outputs have an interior angular margin on this chart. Include buffers on discarded outputs so no active output is on the separating contours. Use the pole cutoff and a gap to all other outputs at the two end slots of every retained path. Conditions are required on **all** retained paths. Such chart choices and restarts are countable. In particular no single, possibly ramified, angular choice is required to persist as an isolated graph on a prescribed disk. Every path selected in this way has the same physical limiting endpoints. The tilted bounds and separations of successive low positions in N297 apply simultaneously to the finite choices.

On this open region over the $x$ plane $A$ is a single holomorphic function and the retained list projects properly locally to $x$, with fixed total degree $l$, counting multiplicities. Use $C,c$ for the final pole and the final low physical point on each path, and put $D=(A-a)-(C-c)$, $a=\psi(x)$. Write $\operatorname{Tr}$ for the sum over the list. For $0\le p\le l$ take the following linear differentials in $x$, with $h=k/2>0$:
\[
 T_{\sigma,p}=\operatorname{Tr}\left[
 D^p\left(A'+a'-C'-c'
          +\frac1{2\sigma h}\left(\frac{A'-a'}{A-a}
                               -\frac{C'-c'}{C-c}\right)\right)\right],
   \qquad u_\sigma=\log^+\max_p |T_{\sigma,p}| .                    \tag{2}
\]
The differentials are holomorphic wherever the list is buffered and both poles stay outside the fixed exterior radius. Indeed a holomorphic one-form on the normalized finite lift has holomorphic trace: on each small interior ramification disk take a primitive there and differentiate its holomorphic trace. This also proves removal at multiple-root points. The tests in (2) are therefore subharmonic after taking the indicated max and positive log.

On any stopped part with high moduli between a fixed large constant and $e^{K n_0}$, where $n_0$ is the initial log width, and with the stated fixed buffers, we have
\[
                      u_\sigma\le b+O(1+n_0).                       \tag{3}
\]
To see this, use the normalized input $z=(x-x_*)/t(x_*)$ at a current point. The finite Blaschke comparison of NCY43-02 gives a fixed buffered disk for the list as in NCY43-07, working inside slightly wider buffers. At each step the depths on a cluster are comparable to those at its center members. At each designated last input use the **full** positive harmonic sum of active output heights, whose value at the center is $O(1+n_0)$ by the upper modulus bound and fixed upper bounds on all other active outputs. Harnack gives the same bound on the small buffered disk in its own input. Thus all the high moduli in the preceding disk are at most $e^{O(1+n_0)}$ there. The poles stay outside a fixed outer test circle with a margin by the gaps and the same finite Blaschke comparison, making the denominators harmless.

We recall a derivative estimate for this use of a finite list. If $f$ is holomorphic on a finite proper lift of a disk of bounded degree and $|f|\le M$, the integral over a smaller disk of $\sum |f'_j|^2$ is $O(M^2)$. This follows by testing the distributional Laplacian of $\sum|f_j|^2$ against a smooth cutoff. The equality away from the branch set suffices, by subharmonicity and removal for the bounded trace. Thus the integral of the **sum of lengths** of the differentials on some fixed smaller circle is $O(M)$. The same holds for a fixed finite family with separate normalizations. Cauchy's formula on such a circle, applied to the trace coefficients, gives the bound $e^{O(1+n_0)}$ for (2) in $z$, hence (3). Throughout the proof the constant in a polynomial loss may depend on the fixed finite list.

## 2. Prices and the large-depth restriction

Suppose the two physical endpoint limits have nonlattice displacement. They stay a fixed positive distance from $\mathcal L_0$ after a countable localization. By NCY43-08 the logarithmic high heights of every tag retained here have limiting ratios one. The strip estimate then places **all** their moduli up to width $e^{j+1}$ below $e^{(1+\delta)j}$ eventually for every fixed $\delta>0$. We detail why the signed real coordinates of the other tags are $O(W)$ and why the sharper single-tag current budget remains available.

For integer log width bands $[j,j+1]$ fix a small $\delta>0$ so that the power losses of NCY43-05 at scale $e^{(1+\delta)j}$ are $o(e^{(1-\gamma')j})$ for some $\gamma'>0$. Use the clock and drift localizations of NCY43-18. Stop first when $b=Kj$, for a fixed sufficiently large $K$ (for example a sufficiently large multiple of $10^4$, depending on the fixed polynomial losses below). On (1) this is at width $e^{o(j)}$ and all earlier high moduli are $e^{o(j)}$. Each endpoint's exterior derivative and anchor price before this cut has logarithm $o(e^{(1-\gamma')j})$, decreasing $\gamma'$ if necessary. Indeed use NCY43-05 on its own low coordinate, taking the low cutoff exponent there larger than $2K$ and initial signed budget $e^{j/2}$. No slot has exceeded that cutoff. The starting prices and all earlier compact portions are harmless. The low memories have this same log bound by §1 of NCY43-18.

At the cut the remaining drift and square root of clock on **all** low slots are $\le e^{-Kj+O((Kj)^{3/4})}$, also under a common low law as in NCY43-18. Thus for any signed budget $h M$ imposed by the running maximum of $\sigma\Re A$ up to a given observation, we have on the prefix to this observation, for $M\le 4 e^{j+1}$,
\[
 \max\log(2+|E_i|+|\text{memory}|+|Z_{\sigma h,q}|)
               \le \max\{h M,e^{(1-\gamma')j}\}+O(j^2).             \tag{4}
\]
The derivative tests are on the exterior annulus from a fixed large $T_0$ to a fixed multiple of $e^{(1+\delta)j}$, at the two end inputs. For the estimate after the cut first control the derivative at $A$'s input by the stopped isometry of NCY43-11, using the true tag value to give the primitive. This bounds $E_1$ at the fixed exterior test. Then control the memories and other inputs by the stopped square estimate, using $E_1$ as forcing. Finally control the derivative at the last input by the same stopped isometry, now taking the primitive from $E_m$ and integrating in the exterior over paths of length $O(e^{(1+\delta)j})$. One convenient choice uses successive caps of size $\exp(\max\{h M,e^{(1-\gamma')j}\}+D j)$ with a sufficiently large fixed $D$ increased between stages to cover polynomial factors. Apply the estimates at integer-rounded budgets, with annulus buffers and the ordinary absolute-value Hilbert norms of NCY43-06 §3. The costs of the derivatives, integrands and sup evaluations at these fixed buffers are at most a fixed polynomial in $e^j$ times the cap; kernels on the low fixed disks have fixed norm. The $e^{-Kj+o(j)}$ small-clock factor beats these costs including $O(e^j)$ budget choices after $K$ is chosen large. The sine price $O(e^{(1+\delta)j/2})$ is covered by the floor. This proves (4) with summable stochastic losses, using stops at the stated path conditions as usual. The tag bound and NNT42 (1) at every other terminal pole give the real bounds asserted above.

Consequently the width conclusion of NCY43-18 applies, giving
\[
                              b/W\longrightarrow0 .                 \tag{5}
\]
Here (1) was used to return from $b_m$ to $b$. No such use is allowed if the faster input has no comparison with the other end.

## 3. Sharp comparison at real records

Use the unilateral tag $A$ to schedule the real contacts of NCY43-13, and later NCY43-14. In the fixed-parameter version disregard an arbitrarily small upper frequency of adverse depth advances exactly as in NCY43-13 §3. In the quantitative version use its shrinking advance from NCY43-14 (6). At a tested signed contact let $B=b_{\rm hit}$, and let $v$ bound the increment in the last tested real advance, enlarged below as needed. In the first schedule use $v=\epsilon b_{\rm start}$ with arbitrary fixed small $\epsilon$ on switches with bounded depth and width ratios. In the quantitative schedule use $v=e^{-3L}b_{\rm start}$, when the schedule applies after establishing $\log b\sim n$. In each use $B^{3/4}+n=o(v)$, and the length of the last real advance dominates $B$ by (5) or the choice of $L$. The running depths of all retained slots at its beginning are $\ge B-v-O(\log(2+B))$ by (1).

Let $M$ be the signed target and $\sigma$ its sign. The preceding budget (4) at the beginning of this advance is below $h M$ by more than $2 B$ for large scales. Starting there the low clocks and drifts and the argument of (4), now with exponentially small slack in units of $v$, give at the contact
\[
 \begin{split}
   \sup|Z_{\sigma h,q}|,\ \sup\|\text{memory}\|
                        &\le e^{h M-B+O(v)},\\
    |E_i| &\le e^{h M+O(n)}.                                         \tag{6}
 \end{split}
\]
The first sup is over the exterior tests at both end inputs, the other sup over all edge memories, with their analytic evaluation parameters. Indeed from the start of the advance stop the square root of the low clock and drift at $e^{-B+2v}$ after rounding. At a derivative or memory cap $e^{h M-B+6v}$ each true or inferred primitive is bounded by $e^{h M+O(n)}$. The increment comparison in squared norm therefore fails with probability at most $\exp(O(n)-c v)$. Rounding $B,v,M$ and the previous-contact budget to integers from within the advance uses at most $e^{O(n)}$ choices on $B\le O(W)$, including both scheduled and auxiliary tests. In the first schedule take $v\ge K' n$ with $K'$ arbitrarily large by (1); in the second use $v\ge e^{n/3}$. The earlier budget saving in (4) exceeds the needed advance error in both schedules. This proves (6) by summability and the countable common-law localizations. As before, integer rounding of the early gate can be towards the later time by up to two units, preserving the lower bound on all achieved depths.

As in NCY43-18, (6) gives signed alignment of every retained last pole within $O(n)$ of the target, with the difference allowed by the polynomial modulus buffers. It also gives, with $\tau=(-1)^{m-1}$,
\[
 G_\sigma=\frac{A-a}{\tau(C-c)}\,e^{\sigma k(A+a-C-c)}
                  =1+O(e^{-B+O(v)}).                               \tag{7}
\]
In particular $|D|\ge c_0>0$ on the selected nonlattice event at every such test for all large scales. Otherwise $A-a-(C-c)\to0$ implies $e^{2\sigma k(a-c)}\to\tau$, a contradiction. This lower bound needs no choice of the integer along the path.

## 4. Turning the value comparison into a trace differential estimate

At the point of (6) normalize the initial disk coordinate to $z$. On $|z|\le 4r$ with $r=e^{-v}$, the following estimates hold for all lifted members, with constants depending only on the finite lists and localizations. Each high variable has displacement at most $e^{O(n)}r^\alpha=o(1)$ from some central value along its connected cluster, where $\alpha>0$ is fixed. This follows by root perturbation on the normalized buffered disk in §1, or by using the finite Blaschke bounds through the intermediate slots and the single high graph on the final normalized disk. The Cauchy bound on the latter uses the Harnack argument in §1. Each low variable stays within $e^{-B+O(B^{3/4}+n)}$ of its central value along its cluster. Indeed the low disk motion stays in a fixed multiple-depth chart since these are proper finite successive clusters. Use the cone bound and ordinary conformal distortion there, and (1). If several center values belong to one cluster their separation is subject to the same bounds by the disk comparison.

One needs estimates on actual lifts, not just values of unrelated center determinations. Choose a circle $r<|z|<2r$ with the sum of all low physical variation lengths over the finite lift at most $e^{-B+o(v)}$, and a radial segment to this circle with the same bound. Here are details for the radial segments. On $|z|\le 4s$ with $s\le r$, the low displacements in each connected cluster are in fact bounded by $e^{-B+O(B^{3/4}+n)}s^\alpha$, by the finite Blaschke estimate for each successive step starting with this radius, decreasing $\alpha$ as needed. Subtract a constant on each connected component; the energy estimate of §1 on the dyadic annulus $s<|z|<2s$ gives expected radial length for a uniform direction $\le C e^{-B+O(B^{3/4}+n)}s^\alpha$ by Cauchy–Schwarz in polar coordinates. Sum over dyadic scales, and over all lifts. The same estimate on the outer annulus selects the circle. Avoid branch values on these paths, except possibly at the original center where one takes all initial germs. Every sheet on the selected circle is then reached by one such lift from the center and a circular segment. The high lengths on the circle can also be taken $\le e^{O(n)}$ by the same derivative estimate without subtracting center values.

Along these very short low paths (6) persists, with a larger fixed constant multiplying $v$ in its first line. Indeed the input $E_1$ is bounded by its true primitive at the moving $A$ plus a polynomial times its exterior derivative bound; the movement of $A$ is $o(1)$. Use the exact low equations to bound all other inputs by this and the memory states. The memory differentials have bounded evaluation kernels, and each endpoint derivative differential is $VZ\,da_i$ with primitive obtained from the fixed test and integration length $e^{O(n)}$. Total low length $e^{-B+o(v)}$ absorbs all polynomial factors in these inequalities, or just stop at first failure of the enlarged cap. Coherent signs are followed on the genuine paths. Thus (7) holds on the entire chosen circle and every sheet there. By the maximum principle on the proper finite lift it holds inside, since $G_\sigma$ is holomorphic with no high-to-low collision there.

Use the small logarithm of $G_\sigma$ on this lift. The differential in (2) before multiplication by $D^p$ is $d\log G_\sigma/(\sigma k)$. Cauchy's formula bounds the derivative of the trace of $D^p\log G_\sigma$ in $z$ by $e^{-B+O(v)}$, using the circle and $1/r=e^v$. The term with $dD^p$ instead is bounded by the same estimate by Cauchy's formula for the traced one-form and the high and low lengths on the chosen circle. This proves the desired signed estimate in the original variable
\[
                              u_\sigma\le O(v).                      \tag{8}
\]
The use of a linear differential and the proper trace is essential: no individual derivative bound at an intermediate ramification point was imposed.

## 5. Lower bound without a discriminant

At any tested point, in the normalized input $z$, put $R=A-a$. The exact identity
\[
 (C-c)\left(\frac{A'-a'}{A-a}-\frac{C'-c'}{C-c}\right)
  = A'+a'-C'-c'-2a'+2c'-\frac{A'-a'}{A-a}D                         \tag{9}
\]
allows a lower test if $|A'|\ge e^{-\lambda b}$ and $\max|D|\ge e^{-\lambda b}$, for small $\lambda$ and $\lambda b\gg n$. Indeed multiply by $D^p$ and trace for $0\le p<l$. The left side uses $C-c=R-D$, hence is a combination of the traces in (2) for both signs, with coefficients at most $e^{O(n)}$. The terms with $a'$ and $c'$ are bounded by $e^{-B+O(B^{3/4}+n)}$ by the fixed normalized disk derivative estimate in §1 with the low center constants subtracted componentwise. The same bound holds for $a'$ itself. By Newton identities at least one of $\sum D^p$, $1\le p\le l$, is at least $c_l e^{-l\lambda b}$ when $\max|D|\ge e^{-\lambda b}$: otherwise the monic coefficients of the rescaled roots $D/e^{-\lambda b}$ would all be too small for a root of modulus at least one. Thus in the original coordinate
\[
                 \max_\sigma u_\sigma\ge
                           B-O_l(\lambda b)-O(n+\log B).             \tag{10}
\]
Here $B$ is the current running depth, $b$ the test starting depth and $B\ge b$. The observed instantaneous logarithm differs from $B$ by $O(\log B)$. Formula (9) avoids any Vandermonde lower bound for distinct paths with possibly identical terminal poles as functions.

At signed tests take $\lambda b=v$ (or a smaller fixed fraction thereof). The derivative condition for $A$ follows from the independent real randomization as in NCY43-13 §3 or NCY43-14 §4: $A$ is an isolated single high output of the **first** low variable. Taylor precision $e^{-K'' B}$ on its fixed normalized buffered disk and the inverse exclusion of length $\operatorname{poly}(B)e^{-cv}$ suffice. Only this one direct inverse is used. The $D$ condition holds by (7). Together with (8) this gives $u_{-\sigma}\ge B-O(v)$. At the interior probe after establishing $\log b\sim n$, avoid a loss of $\max|D|$ by sampling its subharmonic log on the finite lift (the max over all paths descends). The initial bound is fixed by (7), the upper bound $O(n)$ until the prescribed high and angular cutoffs. The ordinary loss probability is $O(n/(\lambda b))$, summable for small fixed $\lambda$ as in NCY43-14 §3. The same tagged density comparison and the independent probe level give (10) with lower bound $.99 b$ in that use. No separation of distinct $C$ sheets is needed.

## 6. Application of the width estimates

The contradiction in NCY43-13–17 now applies with (2). For clarity the inputs to those probabilistic arguments are exactly the following.

* The tagged pole law dominates the event, all other high logarithms have ratio tending to one, and the signed real positions have the prefix bound from (4). All fixed-angle and low cluster cutoffs are eventually respected. Thus the width and buffer estimates of NCY43-13 §§1–2 apply. The depth bounds required there are (1) and (5).
* The fixed-frequency estimates NCY43-13 (4) follow from (8),(10) with $\epsilon$ decreased to absorb the finite constants. Its stopped upper bound is (3). Its §4 lower tail and §5 exponent therefore give $\log b\sim n$ as there.
* Use the quantitative schedules of NCY43-14. The cap (3) has coefficient one on $b$. Replace its separation indicator by $\max|D|\ge c_0$, decrease $c_0$ on a countable localization, and use (7)–(10) including the interior probe. The factor $O(v)$ is absorbed by $e^{-2L}b$ eventually. All failure indicators besides the monotone last-advance loss and the stated buffers are eventually absent on the event, hence have summable predictions by the argument of NCY43-14. The confidence, drift and fluctuation estimates of NCY43-15–16 use only these inputs and the ordinary tagged real motion. In particular (2) need be holomorphic only up to the fixed cluster and real/height/depth cutoffs. Properness ensures this, and all discarded buffers have their former failure estimates or are eventually unused on the common event. The argument of NCY43-17 yields the contradiction to (5).

This proves the fixed-lattice assertion in (1). The key restriction is synchronization of the negative log depths. Without it, (6) is controlled by the **smallest** negative log depth while (3) and the conversion from normalized to unscaled derivatives pay for the **first** one.