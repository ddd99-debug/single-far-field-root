# NVM54-02. Positive multiplicity and positive pressure-test mass at the very same interior output point

Assume an actual unpriced last step of a length-$m+1$ marked-start word as in NVM54-01. There is a positive-probability local version of this event, denoted $E$, on a normalized surface of such words with the actual initial ordinary mark. Use one ordinary starting point and stop the motion if any of the small fixed buffers fail. We take $E$ to require a successful terminal segment, so the last disk projection $Y$ exits on the unit circle on $E$. We may further restrict $E$ by terminal state conditions.

Write $X_j$ for earlier low disk slots $(0\le j\le m)$, $X_{m+1}=Y$, $s_j=-\log|X_j|$, $S=-\log|Y|$. Put $f_E(\theta)\,d\theta=\mathbb P(E, \arg Y_{\rm exit}\in d\theta)$. This is an absolutely continuous measure. Use Euclidean disk clocks of generator $\Delta/2$.

## 1. Occupation over current histories

Work on the normalization of the reduced geometric tuples of the **positions**, including the ordinary mark. Use ordinary charts and delete the polar exceptional branches. The active saturated zero-component choices are those in N371. For any slot $X_j$, the geometric suffix from this slot has at most $d^{m+1-j}$ choices over it, by the finite forward collar. In the estimates using this fact we collapse all earlier histories having the same suffix. For ordinary points, two coinciding suffixes as reduced tuples are identified as germs after deleting the polar set of distinct intersections. These conventions do not count possible further copies of a path used to specify an independent memory determination as additional suffixes. One can also keep those copies in the motion and then sum the occupation over the copies.

Use fixed small argument and state buffers on a positive-probability tail, including the finite choices of incidence constants, evaluations and determinations. These restrictions are available by N361, N371 and the qualitative regular terminal limits. Use countable ordinary chart restarts on these tails and the strong Markov property to take an ordinary starting point with positive remaining success probability. Fix the restriction so the coordinates have regular separated neighborhoods, the siblings at every earlier slot are separated, and all needed topological and local state charts are those of the path. If one retains state on a further continuation surface, use the ordinary germs of continuation from the chosen start. They admit countably many charts by analytic continuation along polygonal approximations in ordinary coordinate disks. A geometric suffix is still counted once after pushing the occupation down.

Denote the ordinary state by $P$. Let $V(P)$ be the expected occupation density in the $Y$ clock with reference area $dA_Y$ pulled back on ordinary charts. The density is defined almost everywhere. Indeed the projected time integral up to the stop is bounded in expectation by the corresponding one for a completed disk path, and a countable atlas suffices. The same function $V$ is the occupation density in each $X_j$ clock for pulled-back area $dA_{X_j}$, by conformal change of time and the identical area Jacobian. Completing each projected motion to disk exit gives
\[
     \sum_{P:X_j(P)=X} V(P)\ \le\ G_{\mathbb D}(X_j^{\rm start},X)
                    \ \le\ C s_X,\qquad s_X=-\log|X|,               \tag{1}
\]
almost everywhere in a sufficiently small outer collar, including $j=m+1$. Here
$G_{\mathbb D}(z,X)=\pi^{-1}\log |(1-\bar z X)/(X-z)|$.
The inequality also holds for any single group with a fixed suffix, since all summands are nonnegative. Null exceptions in the individual projections transfer to the other ordinary projections by countable charts.

## 2. Strong boundary disintegration

Write $p_E(P)$ for the probability of the prescribed future test at a current state. We use terminal tests determined by the future and the present chart with its labels. Thus $p_E$ along the motion before stopping is the bounded conditional probability martingale. For $Y=e^{-S+i\theta}$ one has
\[
        \frac1{2S}\sum_{P:Y(P)=Y} V(P)p_E(P)
           \ \longrightarrow\ f_E(\theta)
          \quad\text{in }L^1(d\theta\,dS/h),\qquad h<S<2h.          \tag{2}
\]
This is a statement about interior densities on every thin slab, stronger than convergence against fixed continuous functions of the exit angle.

Complete the $Y$ motion in the disk, appending independent Brownian increments if necessary, and let $\tau$ be its unit circle exit. For $T=1_E$, the density of
$\mathbb E[T\int_0^\tau 1_{\{Y_t\in dA\}}dt]$
is exactly the numerator in (2) by conditional expectation, as no appended portion is used on $E$. For the full disk path let $I_h$ be time in $h<S<2h$. Uniformly over starts,
\[
            \mathbb E I_h\le C h^2,\qquad
            \mathbb E I_h^2\le C h^4 .
\]
The first follows by integrating $G_{\mathbb D}$ in the angle first, whose integral is $2\min(-\log|z|,S)$, and the second by integrating over ordered pairs of times and conditioning at the earlier one. For $\delta$ below the starting height, stop at the first $S=\delta$. Conditional expectations $T_\delta$ of $T$ there converge in $L^2$ to $T$ as $\delta\downarrow0$. Use the completed filtration including the lifted history up to its own stop. The tests here are determined before or as limits up to disk exit. In particular success requires staying inside the prescribed open buffers at every interior time and is tested by the terminal limits, with no new randomness at exit. A proper earlier stop is detected before exit. At fixed $\delta$, for $2h<\delta$, the density for $T_\delta$ is
$\mathbb E[T_\delta G_{\mathbb D}(Y_{\tau_\delta},Y)]$
by strong Markov. Dividing by $2S$ gives uniform convergence to the corresponding mixture of Poisson exit densities with respect to $d\theta$. The substitution error on the left in the normalized $L^1$ norm is bounded by
$C h^{-2}\mathbb E[|T-T_\delta| I_h]\le C\|T-T_\delta\|_2$.
For exit measures the total variation error is at most $\mathbb E|T-T_\delta|$. This proves (2).

In (2) one can instead sum full $V(P)$ on the states $p_E(P)>1-\epsilon$ with any fixed $0<\epsilon<1$. One can also restrict this sum by any current conditions holding eventually on $E$. Indeed along paths on $E$ the martingale tends to one and all the conditions hold eventually. On paths outside $E$ either there is a proper earlier stop or the martingale tends to zero. The time spent on the difference is bounded by $I_h$ times a bounded error tending to zero almost surely, since visits to these slabs approach the disk exit. The same second moment bound proves the substitution. In particular take
\[
             \max_{j\le m} s_j/S\le\epsilon                         \tag{3}
\]
and, for a given terminal row cell, require the current normalized row to be within $\epsilon$ of the cell. One can take $\epsilon=\epsilon(h)\downarrow0$ sufficiently slowly by a diagonal choice for finitely many such tests.

## 3. Multiplicity and the two-step pressure frame

On a positive-measure set $F$ of angles with $f_E\ge c>0$, except for area $o(h)$ on $F\times(h,2h)$, these current states have total $V/(2S)$ mass at least $c/2$. By (1),(3) each fixed last incoming edge contributes at most $C\epsilon(h)$ even with every inverse prefix over that very edge included. Thus there are at least $c'/\epsilon(h)$ genuinely different last edges at this *same ordinary* $Y$. The histories used here all have ordinary success probability at least $1-\epsilon(h)$. Existence for a particular prescribed finite factor of tilted height before losses follows for any fixed number of them by coupling the common $Y$ and the union bound, or by using the stronger simultaneous-tail trial NVM54-01 on actual terminal motions. No assertion is made at a diverging factor faster than the errors allow.

For $m=1$, assume the two-step law of NGF51-01..06. Fix the same final intrinsic pair $G$ and its determination throughout, in local charts as there. The regular normalized rows are
\[
  \widehat R_P=R_P/\|R_P\|,\qquad
  R_P(\xi,b)=\det[p_P,\xi+b E_P],\quad (\xi,b)\in\mathbb C^2\times\mathbb C.
\]
Shrink the buffers so all the indicated regular coefficients are bounded and the pressure pivot is bounded below. The terminal row law given $\theta$ charges no complex projective hyperplane by NGF51-06. Projection null comparison in its proof applies also at our fixed interior start. Indeed its proof only uses a positive actual terminal event and the transfer of null sets of shortening-invariant tests. The conditional Gram matrix of the normalized rows therefore has strictly positive smallest eigenvalue almost everywhere in the exit law. Restrict $F$ further to ensure a fixed positive lower bound and $f_E\ge c$ on a set of positive measure. Apply (2) to the finitely many entries of this Gram matrix by partitioning the compact row sphere into sufficiently small cells and using the substitution just proved. Rows at current states with conditional cell success $>1-\epsilon$ correspond to at most one such cell when $\epsilon<1/2$. The total mass is uniformly bounded by (1). Thus, shrinking constants, on sets $\mathcal G_h$ covering $F\times(h,2h)$ up to area $o(h)$ we obtain
\[
     \sum_{P\in\mathcal P(Y)} \frac{V(P)}{2S}|R_P\Theta|^2
              \ \ge\ c_0\|\Theta\|^2 \qquad(\Theta\in\mathbb C^3),    \tag{4}
\]
where $\mathcal P(Y)$ is the selected collection satisfying (3). All rows are at the same current $Y$. The estimate needs no fixed list of inverse histories for the different $Y$ and no exchange of an angular limit with a prescribed inverse choice. The compact chart of the common $G$ can be fixed using the intrinsic components of N376 and N390. Equivalently one can partition according to countable determinations and restrict to a positive event before applying (2).