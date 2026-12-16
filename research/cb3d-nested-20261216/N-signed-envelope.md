# N418. A two-time depth inequality at the actual weak record

Keep a nonlattice subword and its two high leaves from N416. Use the final strong band **start** $T=S_{(1-\varrho)n}$, as in that result. Let $\omega$ be the other sign in NHI50-5. Write $s$ for logarithmic weak short levels divided by $n$ and $T_s^\omega$ for the absolute first root hits of these levels $sn$. At a time $t$ with the word active write
\[
         b(t)=\frac1n\log\frac1{1-|X_m(t)|^2},
\]
the depth of the last low position. For every fixed small $\varepsilon>0$, choose a sufficiently small fixed mesh $\delta>0$ with $\delta\ll\varepsilon,c_*$. Off negligible normalized losses there is a **previous** weak first hit, at a level $s$ on this mesh, on exactly the same continued word, with
\[
       b(T)+ b(T_s^\omega)+\max(\ell_0,\ell_m)
                            \ \le\ s+\varepsilon,\qquad
            T_s^\omega<T,\qquad s\le 1-\varrho .                   \tag{1}
\]
The level can be chosen bounded below by $c_*/2$ where $b(T)\ge c_*>0$. The levels selected may be different on different trajectories. The two terms on the left charge both the cost of creating a large hidden profile and the cost of using it. Only an upper bound on the first price would not force this two-time inequality.

## 1. Histories on a finite signed grid

Use $\delta$ also small enough for the split of NHI50-5–6. The sign conclusions proved there at the first weak reach through the final stop hold at any fixed positive fraction at most one if reached: NHI50-5 §3 uses an arbitrarily small slack *relative* to that first level, and the other sign's modulus cutoff uses the available final bounds. If the first root hit $\delta n$ of this sign is later than $T$ or never made, the weak prices at $T$ at all low vertices are $\le e^{2\delta n}$ by NHI50-5 §2 on the histories to $T$. This contradicts N416. The same reasoning allows strict inequality in time at the first small level. At every attained grid level from $\delta$ up to the last one before $T$, the low tree and high leaves persist until the final observation, by NHI50-5 §3 and the two-sign modulus bound. Thus these hits are on the actual observed word. Sum the estimates for the finite grid.

Up to the next such root hit, or $T$ if earlier, all the low records in this sign are at most $(s+2\delta)n$ off integrable errors, by the reverse transmission of NHI50-5 §2 with fixed intermediate levels spaced through the word between $(s+\delta)n$ and $(s+2\delta)n$. This is a single-entry estimate; no cap of that size is used on the other sign. By N416 §1 the entire subsequent physical clock at each low point, up to the earlier of actual termination or $T$, has square root at most
\[
             \exp\{n(-\min(b(T_s^\omega),3)+\delta)\}.
\]
Indeed at the initial hit the last low point has the smallest depth by expansion. If the depth lies below a small grid constant, use the same first-passage estimate starting with a finer grid. There is a fixed positive lower depth bound at these finitely many levels from polynomial pressure. The weak determination at the short annulus is followed by continuation. A sign change would not affect estimates on whole profiles, but the short derivatives at each leg use a single compatible lift.

Define
\[
 R=\max\{2\delta,\ \max_{T_s^\omega<T}
                              (s-\min(b(T_s^\omega),3))\}.
\]
If a last grid level is exactly attained at $T$, cover that time by continuity from the preceding segment. For each of the low points and a fixed anchor $T_0$ in the short annulus one then has
\[
              \sup_{1\le |q|\le2}
             |Z(x_i(T),q)-Z(x_i(T),T_0)|\le e^{(R+5\delta)n}.        \tag{2}
\]
To prove this, on a segment after the grid hit use
\[
           d\partial_q Z(x_i,q)
                 =\left(h^2+\frac1{4(x_i-q)^2}\right)Z(x_i,q)\,dx_i .
\]
The integrand costs at most $C e^{(s+2\delta)n}$ on the short annulus, since the short test includes both determinations. Stop on violations and apply the squared maximal inequality at the indicated clock cap. This bounds increments of the primitive in (2) relative to their initial values by $e^{(s-\min(b(T_s^\omega),3)+4\delta)n}$ off exponentially small errors. For uniformity one can use the area method on slightly smaller and larger exterior rings, or directly integrate on the short annulus as follows. The difference on the left at fixed $q$ is itself an analytic martingale with differential bounded in modulus by $C e^{(s+2\delta)n}|dx_i|$ by integration in $q$ along paths of length $O(1)$. For its derivatives in $q$ the same bound holds by the displayed differential. Take the maximal estimate for the difference on the two boundary circles and its tangential derivative there in squared arclength norm. One-dimensional Sobolev evaluation on those circles and the maximum principle give the full bound. Initial short data at the first mesh point cost at most $e^{2\delta n}$, and summing over the fixed grid proves (2).

## 2. A current large constant cannot carry the payment alone

At $T$ take N414 (1) with remainder exponent $\delta$. On the short circle centered at $x_i(T)$ with radius $3/2$, (2) gives every nonconstant Laurent coefficient bounded by $C_\delta e^{(R+5\delta)n}$. This is true for the polynomial associated with each of the finitely many legs separately. By positive-power triangular inversion, (6) of N414 now bounds the actual terminal moments by the same quantity, regardless of the constant. In the two-low Riemann formula take the matching two legs. The terms from the earlier parts and corner cost $e^{\delta n}$ by N414 §2 with the small cutoff chosen there. On the terminal parts retain only the free anchor values in (5) there: the other terms cost at most $e^{(R+6\delta)n}$ after taking the separation slack sufficiently small for the fixed degree. Transferring the remaining free anchors to $T_0$ uses (2). Thus along each low edge at $T$ the two free anchors, with their actual unit incidence factors, sum to $O(e^{(R+6\delta)n})$. Here we used that the actual weighted cosine is bounded on the low edge by the physical plane and sine. At the first high parent the same nonconstant coefficient bound and (1) of N414 at the actual high argument imply that its short value at $T_0$ is at most $e^{(R+6\delta)n}$ up to a fixed factor: the weak plane decays and the actual sine costs $e^{o(n)}$. Consequently
\[
                          \max_i\ell_i\le R+7\delta .
\]
Now (1) of N416 gives $b(T)+\max(\ell_0,\ell_m)\le R+7\delta+o(1)$ since all intervening depth losses are at least $b(T)$. For sufficiently small $\delta$ neither the floor nor a truncated depth of three can realize the maximum defining $R$. Its realizing index satisfies (1) above after decreasing the mesh. All arguments with previously unknown active labels and levels use the finite launch count before selection.

There is a useful price consequence. Suppose on the selected word one had the extra instantaneous estimate
\[
       f(z)\le P\log(1/(1-|X|^2))+o(n)
\]
at the last low position of these hits and at $T$, with $P>0$ independent of the mesh. Here $f$ is the maximum log of both short entries. Then $b(T)\ge(1-\varrho)/P-o(1)$ and $b(T_s^\omega)\ge s/P-o(1)$ by instantaneous transmission. Letting the mesh and tolerance go to zero in (1) forces $P\ge2$. In particular an improvement of the genuine polynomial estimate to a power **strictly below two at just these contact positions** would rule out the divergent regime. At power two one would need almost full opposite height and vanishing scaled endpoint prices. The existing bound NLS45-09 does not provide this exponent. This argument does not assign an exponent to a general scattered profile with an arbitrary incident belt.
