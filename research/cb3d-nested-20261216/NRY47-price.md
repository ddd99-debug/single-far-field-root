# NRY47-2. All positions on a shortest marked path have comparable Green heights and positive prices

Assume the arbitrary-tie one-sheet setting of N369, including $L\Subset K^\circ$, two actual physical entries and genuine nonextension. Suppose a positive terminal event admits a simple folded joint path joining two distinct projected ordinary marks. Use the least positive such length $m$ in N369. Fix the observed terminal path $x_0,\ldots,x_m$, $a_i=\psi(x_i)$, $s_i=-\log|x_i|$, and let $v_e$ be any one of the NLT43-2 compact-source potentials positive on the selected normalized component of each joint step $e$. Use a fixed choice per component as in NLT43-6. Then, almost surely on all these paths, along their common terminal segment,
\[
              \liminf\frac{\min_e v_e}{\max_i s_i}>0.                \tag{1}
\]
Consequently all Green heights are comparable. Each endpoint of each joint step has positive compact-source price. The limiting ratios of any two heights exist in $(0,\infty)$, and the angular derivative limits and non-atomicity of the adjacent dilation in NLT43-2 apply. No finite branching assumption is made.

The same proof works for any finite path with the N347 regularity and distinct low positions, two genuine ordinary marks, and the following trial property of N369 §1. In fixed disjoint buffers on the low positions, away from the two ordinary mark buffers, no true death involving only a nonempty proper subset of the low positions has positive probability from sufficiently late ordinary starts. This includes the corresponding shortest directed path in the finite active alternative. It does not supply that trial property for longer, arbitrarily chosen paths.

## 1. Genuine ordinary trials

Work at a typical actual terminal diagram with N369 §§1–2 and NRY47-1 holding simultaneously, using the common path and null comparisons of N361. Use all finite compact test systems with rational disks and paths as needed for NRY47-1. The ratios of disk potentials in NLT43-1 §2 (5) hold at each position along the actual tail. A target component is the actual reduced normalization, with a strictly positive compact-source potential $v_e\le\min(s_i,s_{i+1})$. In particular it has a positive lower bound on each nonempty compact part. The constants may depend on the observed terminal diagram.

Write $S=\max_i s_i$ at an ordinary start on the late path. Run a new Brownian trial on this actual finite normalization. Keep the full state and angular buffers of N369, slightly smaller than their regular neighborhoods. All $s_i$ are bounded in these buffers. At a true death before a buffer stop all $s_i$ vanish simultaneously by N369 §1. All controls, including $F_i$ and the two mark positions, stay bounded before the stops by the N347 chart. The chance of a buffer stop before a prescribed success is at most $C S$ by N369 §2, with $C$ independent of sufficiently small fixed success heights.

Fix a small $\rho>0$. Success is the first hit $\tau_0$ of $\max_i s_i=\rho$ before a buffer stop or death. On the completed projection for a maximizing initial index, the probability to hit height $\rho$ before its circle is $S/\rho$. There is no loss by earlier death on these paths, by simultaneity. Thus for $\rho$ small and fixed, from all sufficiently late starts,
\[
               \Pr(\text{success})\ \ge S/(2\rho) .                \tag{2}
\]
Below, probabilities conditioned on success are bounded by dividing unconditioned upper bounds by (2). We do not treat a conditioned motion as a martingale.

Two estimates will be used throughout.

* At **any** trial time up to success, each position has no atom in the interior of the disk in any subsequential conditional limiting distribution. Indeed for $z$ in the open disk the unconditioned chance of visiting a ball of radius $r$ about $z$ is at most $C_z S/\log(1/r)$ for small $r$. Stop the ordinary disk Green function with pole $z$ at the ball using completion of this projection. The initial value is at most $C_z S$ and on the ball boundary the value is at least a constant times $\log(1/r)$. This estimate is uniform in the start on a sufficiently late path. Divide by (2) and use open balls in weak convergence. In particular it holds also for the physical positions in compacta of $D$.
* The physical clock of a slot before leaving a shrinking angular height collar has a vanishing conditional first-moment bound, in the following iterated sense. Write $d[a_i]$ for one real coordinate clock of the conformal martingale. Prior to all stops,
\[
 \lim_{\delta\downarrow0}\limsup_{\rm late}
   \frac1S\,{\bf E}\!\int 1_{\{s_i<\delta\}}d[a_i]=0.                \tag{3}
\]
Indeed use the disk Green potential of the area measure
$1_{\{0<-\log |x|<\delta\}}|\psi'(x)|^2dA(x)$ under completion. This is a decreasing restriction of a finite measure by univalence and the bounded outer collar. By NLT43-1 §2 (5), along the actual projected terminal path the potential divided by its height tends to the density of the Poisson sweep at that angle for every member of a countable decreasing sequence of $\delta$. These densities decrease almost everywhere to zero by their integrals. Since $s_i\le S$ this proves (3). It also applies to the expected clock with a bounded adapted integrand squared as a factor, with fixed bound. In particular by stopped martingale maximal estimates and (2), physical position displacements and increments of any such bounded-integrand martingale against $da_i$ are small in conditional probability up to the first $s_i=\delta$, in the same iterated sense.

## 2. An initial group reaches ordinary compacta

Suppose there is a sequence of ordinary late starts with $\min_e v_e=o(S)$. One edge can be fixed after taking a subsequence. For each integer $r\ge0$ put $\rho_r=2^{-r}\rho$, and on success let $\tau_r$ be the first time $\max_i s_i=\rho_r$. At each fixed $r$ this is defined and $\tau_{r+1}\le\tau_r$ for sufficiently late starts. On finitely many undefined initial terms use arbitrary bounded values. Set
\[
        d_{i,r}=s_i(\tau_r),\qquad b_{i,r}=\sup_{t\le\tau_r}s_i(t).
\]
In conditional law take a joint subsequential limit for these countably many bounded variables, all positions and mark positions, and all $F_i$ at the indicated stops. All fixed coordinates range in compact closures. Include also the suprema of the changes of physical positions and the bounded regular memories described below, using scalar truncated norms. One can work with a realization converging coordinatewise almost surely by the representation theorem for weak convergence on a compact metric product. All remaining null assertions are countable.

In the limit the sets $I_r=\{i:b_{i,r}>0\}$ decrease with $r$ and are nonempty by $\max_i d_{i,r}=\rho_r$. They stabilize to a nonempty set $I$. For any $r$ and any $i$, if $b_{i,r}>\rho_l$ for $l>r$, then $d_{i,l}>0$ almost surely. In fact before $\tau_l$ all the heights are at most $\rho_l$, and afterwards the chance to reach a fixed $\eta>\rho_l$ from $s_i(\tau_l)<\epsilon$ is bounded by $\epsilon/\eta$ on this starting event. This is unconditioned optional stopping of the nonnegative harmonic height up to the trial stops. The initial chance of reaching $\tau_l$ is at most $\sum_i s_i/\rho_l\le(m+1)S/\rho_l$. Dividing by (2), and then letting $\epsilon$ decrease to zero for rational $\eta>\rho_l$, proves the assertion for limit variables. Thus almost surely at some finite $l$,
\[
                  d_{i,l}>0\ (i\in I),\qquad
                  b_{i,l}=0\ (i\notin I).                          \tag{4}
\]
Indeed fix a stabilizing $r$ and take $\rho_l$ less than the minimum of the strictly positive $b_{i,r}$. The index $l$ is allowed to depend on the limiting sample. Each assertion at a fixed $l$ has been imposed simultaneously.

If $I$ is the entire set, some fixed $l$ and some positive rational $\eta$ have positive probability that all $d_{i,l}>\eta$, if this case has positive probability at all. At such stops the selected edge belongs to a fixed compact part of the normalization by local properness on compact ordinary products. Thus $v_e$ reaches a fixed positive lower bound. Optional stopping for that superharmonic function gives unconditioned probability $o(S)$ by our choice of starts. After division by (2) this event cannot have positive limiting probability. So $I$ must be proper.

## 3. A frozen block forces a forbidden ordinary coincidence

Fix $l$ in (4). We detail the passage for slots with $b_{i,l}=0$ in the limit. On the conditional realizations approaching such a limit, all the following assertions hold almost surely in the limiting law.

1. The entire physical displacement up to $\tau_l$ tends to zero for any such slot. For every pair of neighboring such slots the regular part of their joint edge equation, **after** removing both free anchor terms, tends to its original terminal value. In fact the independent evaluation memories of NSC22-01 (1) have bounded coefficients of $da_i$ on the fixed buffers. Equation (3) gives the supremum estimate for these memory increments and physical displacements before $\tau_l$ on $\{b_{i,l}<\delta\}$. It yields zero limiting increment on $\{b_{i,l}=0\}$ by taking $\delta\downarrow0$, using continuous evaluation on smaller buffered charts. The claim includes only such slots and does not assert constancy of their $F_i$.
2. For any ordinary test position $t$ in a fixed compact tube in $D$, the full ordinary profile of that slot **minus $F_i$** tends to its original terminal limit, locally uniformly in $t$, with the same qualification. Use the fixed anchor and all sign choices of N323 §1. On the part where the slot stays near its original physical end the test tube is separated from the slot. The derivative of the weighted cosine evolves by $d(Z^0)_t=V Z^0\,da_i$. Its primitive is bounded by the bounded anchor and a multiple of a buffered derivative norm. Stop at a large fixed bound for that norm, initially bounded along the original tail by NUC44-5 §1. The preceding (3) and the stopped Hilbert maximal inequality give zero limiting increment of the derivative on smaller compact tests and exclude that extra stop on the indicated limiting event. One may use the area norm and bounded primitive operators on finite disk chains as in NUC44-2 §2. The same argument applies to the regular entire terms with their fixed square roots. Include a countable cover by such tubes and their scalar truncated errors in the joint subsequence. For a current ordinary opposite position the true zero uses one of these signs after normalizing the anchor coefficient to one. Indeed NRS-8 gives just the two cosine determinations, and the compact tube from the anchor determines one weighted cosine. The signed half-sum accounts for the remaining choice. At the slot itself use the original continuously followed anchor on the small angular cap.

Let $p,\ldots,q$ be any consecutive maximal block of indices outside $I$. At $\tau_l$ its opposite positions $t,s$ at its ends are ordinary in the limit. Each is either the original mark, now at its trial position, or the adjacent position in $I$. At least one is in $I$. These two positions are separated by the original buffers: if both are low positions they come from distinct slots, and a mark is separated from all the low buffers. Two original marks as endpoints of this block would require $I$ empty.

Let $f_i$ be the limiting trial value of $F_i$ at $\tau_l$ minus its original terminal value. For an edge $e=i(i+1)$ inside the block, subtract the original terminal joint equation from the trial equation. By item 1 and NSC22-01 (1),
\[
                     \sigma_{ie} f_i+\sigma_{i+1,e}f_{i+1}=0.
\]
Hence $f_q=\theta f_p$ with a nonzero constant from a countable list, equal to one for $p=q$. By item 2 and the actual ordinary zeros at the two ends,
\[
                        f_p=-Z_{p,*}(t),\qquad f_q=-Z_{q,*}(s).
\]
These are full profiles with no unknown translation. For sign changes along an approximating sequence take the finite union over possible signs. The original terminal path has the conclusion of NRY47-1 for these very slots and profiles, even if $p=q$. Thus $(t,s)$ belongs to a discrete set in each of countably many pairs of separated ordinary test disks. In particular the position of the adjacent index in $I$ belongs to a countable set fixed by the original terminal path. This is impossible by the first estimate of §1, since at this fixed $l$ it is interior. The original path was fixed before the new trials. There is no disintegration at a random moving atom.

All proper nonempty initial groups have now been excluded. This proves (1). Since $v_e\le \min(s_i,s_{i+1})$, its stated consequences follow by NLT43-2 and the common terminal path comparisons. Only positive prices along the indicated diagrams have been proved. There is no positive global lower bound over all paths, no assumption or conclusion of global strict ordering, and no conclusion for diagrams without distinct reachable marks.
