# NVM54-05. A whole pressure frame survives the common ascent by selection among many genuine prefixes

Use the positive unpriced event $E$, the common $Y$ and the source of NVM54-02. Use any finite list $E_\ell$ of positive terminal subclasses with fixed small state neighborhoods $U_\ell$ and exit densities $f_\ell\ge c>0$ on a common angular set $F$ of positive length. Require eventual stay in $U_\ell$ on $E_\ell$. In the two-step case we can and do take three such neighborhoods so the **current** pressure rows of any choice of one member in each have smallest singular value uniformly bounded below. Indeed by NGF51-06 almost every conditional terminal row distribution spans, and countably many choices of sufficiently small neighborhoods, pivots, lower mass bounds and component determinations suffice. Take one positive-measure choice. For general $m$ there is at least the single test $E$.

Let $0<\epsilon\ll 1$. The starting $Y$ has angle uniform on $F$ and independent height $h<S<2h$ uniform there. Run only the common log-angle motion, tilted by $\Im y/S$, until hitting the level $R$. One can take $R$ **independent of $h$**, sufficiently small depending on $\epsilon$ and a prescribed probability of exception. More precisely, choose $R$ uniform in $[b,2b]$ independently, with $b$ small, or choose suitable deterministic levels by averaging. For fixed $\epsilon$, as first $h\downarrow0$ and then $b\downarrow0$, with probability tending to one there are, in **every** class $\ell$, at least $c'/\epsilon$ distinct last incoming edges with whole prefixes over this motion satisfying the following.

* They start at the given $Y$ and survive the entire common ascent through height $R$ without any proper death. They stay in $U_\ell$ with every earlier $s_j/S_{\rm current}\le\epsilon$ throughout.
* At the initial $Y$ their earlier heights obey even $\max s_j/S\le\epsilon_h$, $\epsilon_h\downarrow0$ sufficiently slowly, and their ordinary conditional success probabilities for $E_\ell$ exceed $1-\epsilon_h$.
* The same paths selected at the top can be followed down along the entire common segment. In particular in the two-step case at every time of this *one motion*, allowing the choice of representatives from these survivors, one obtains a uniform full frame of true pressure tests.

The positive constant $c'$ is independent of $\epsilon$. The representatives may depend on the future of the trial. This last point is essential given NVM54-01 for any list fixed before the trial. There is no claim that one can send $\epsilon$ to zero with $b$ fixed.

## 1. Splitting off a source with uniform pressure and height restrictions

Use the original killed ordinary motion on the normalization from NVM54-02. For each $\ell$ its probability $p_\ell$ of future $E_\ell$ is harmonic on ordinary charts by the strong Markov property. Take the first hit of a small level $S=\delta$ and retain the rest of the path only in the open set
\[
             U_\ell,\qquad \max_{j\le m}s_j/S<\epsilon,\qquad
                        p_\ell>1/2,\qquad S<S_* .
\]
Here $S_*$ is a small fixed collar cutoff chosen so that NVM54-02 (1) holds for every slot. Kill at entry failure or departure, including failure of the original conditions. At the $Y$ boundary every survivor is in $E_\ell$ a.s., by convergence of the original conditional probability martingale to $1_{E_\ell}$. Conversely on $E_\ell$, as $\delta\downarrow0$ the first hit approaches the genuine exit, and all the retained conditions hold on the entire remaining path. Hence the new $Y$ circle exit density $f_\ell^*$ is bounded by $f_\ell$ and differs from it in $L^1$ by arbitrarily little. We use a **subprobability** source at the first hit, without renormalizing after restrictions.

Let $V_\ell$ be the occupation density from this retained source. Since this counts a portion of the original occupation, $V_\ell\le V$ on the reduced surface of the original motion (or after pushing down to it). In particular the constants of (1) of NVM54-02 are **independent of $\delta$ and $\epsilon$**. This matters for counting the edges surviving at the top. Below height $\delta$ the function $V_\ell$ is positive harmonic on its retained surface, zero off the retained components, with no interior source. These are properties of the killed Brownian Green function. Equivalently integrate the Dirichlet Green function against the first-hit source and exhaust by relatively compact regular domains. Surface clocks are conformally invariant for the Green density relative to the matching pulled-back area. In exits through a vanishing earlier angular height the bound $V_\ell\le C s_j$ gives zero limiting value. For exits at ordinary interior boundaries one has zero value at regular points, with irregular points polar. Alternatively choose the buffers by ordinary scalar analytic coordinate and harmonic inequalities and use exhaustion. In particular killing occurs with zero Green value almost surely. The pointwise upper bounds for sums of $V_\ell$ on ordinary fibers follow from the almost-everywhere bounds by considering any finite local subcollection and continuity, then exhausting.

For $Y$ ordinary put
\[
               W_\ell(Y)=\sum_{P\mapsto Y} V_\ell(P)/(2S).
\]
This function is bounded independently of the restrictions. In every thin slab approaching zero it tends in the normalized $L^1$ sense of NVM54-02 to $f_\ell^*$. Indeed take the full occupation of this retained source. Its portion on paths killed before $Y$ reaches its circle contributes $o(1)$ in this norm, by the $I_h$ second moment bound in NVM54-02 and eventual avoidance of small heights on every such path. The remaining portion is (2) of that note. The same conclusion holds when at the initial small slab one keeps only states with $\max s_j/S\le\epsilon_h$ and $p_\ell>1-\epsilon_h$, by the same clipping argument since all retained $Y$ exits belong to $E_\ell$. Denote this restricted lower-slab mass by $W_\ell^0$.

## 2. Conservation of surviving weight along the common tilted path

Fix $2h<R<\delta$. For each $\ell$ continue all retained initial histories of $W_\ell^0(Y_0)$ along the same $Y$ trial until killed or the first attainment of $R$. At each time sum the weights $V_\ell(P)/(2\Im y)$ of the remaining histories, with killed weights set to zero. Call the sum $M_\ell(t)$. Distinct surviving germs stay distinct on the ordinary paths by uniqueness of continuation, polar branch sets being avoided. Thus
\[
  M_\ell(0)=W_\ell^0(Y_0),\qquad
       0\le M_\ell(t)\le W_\ell(Y_t)\le C.
\]
Each continued weight is a bounded martingale under the tilt. Indeed $V_\ell$ is harmonic away from the source, the denominator implements the change of law, and the zero-killing boundary condition holds. On this entire strip there is no visit to the source. The tilted height hits $R$ almost surely and has no zero before it. Exhaustion up to critical values and compact ordinary charts causes no additional loss, by the polar and compact-continuation rules of N369. Summing nonnegative martingales gives a martingale by conditional monotone convergence and the displayed bound. Hence in particular, writing $T$ for the top hitting time,
\[
                     \mathbb E^+ M_\ell(T)=\mathbb E W_\ell^0(Y_0).   \tag{1}
\]

Under the common tilt, the real angular increment to $T$ is $O_{\mathbb P}(R)$ uniformly for $S<R$ by the Bessel hitting clock in NVM54-04. Its distribution given the starting height and top height is independent of the starting angle. Consequently the ending angular law is bounded by $1/|F|$ with respect to angle length. For uniform $b<R<2b$, NVM54-02 and continuity of translations in $L^1$ give
\[
            \mathbb E^+|W_\ell(Y_T)-f_\ell^*(\arg Y_0)|=o_b(1)
\]
uniformly in $h<b/2$. The analogous starting estimate for $W_\ell^0$ is $o_h(1)$. Equation (1) and $M_\ell(T)\le W_\ell(Y_T)$ therefore give
\[
   \mathbb E^+|M_\ell(T)-f_\ell^*(\arg Y_0)|\le o_b(1)+o_h(1).
\]
In fact the same concentration in probability holds uniformly up to $T$ by the martingale maximal inequality. Taking $\delta$ sufficiently small first ensures that $f_\ell^*\ge c/2$ outside an arbitrarily small exceptional subset of $F$, simultaneously for all $\ell$. The order is fixed $\epsilon$, desired error, then $\delta$, then $b$, then $h$. This proves the claimed probability assertion as $b$ and $h$ become small. To obtain deterministic top levels independent of $h$, use an ordinary sequence $R\to0$ at which the angular $L^1$ errors for all $W_\ell$ tend to zero. Such levels exist by averaging. The same estimates then hold for all sufficiently small $h$.

At $T$ each last incoming edge contributes at most $C\epsilon$ to this sum, by the transfer bound over its penultimate slot. The lower threshold $c/4$ for $M_\ell(T)$ gives the stated count, with a further finite choice of representatives. All these histories survived the entire common ascent by the definition of the sum, proving the assertion.

## 3. Distinction from a fixed-list trial

For any fixed $\epsilon$, the selected histories have arbitrarily small initial price ratios and reach a height independent of the initial one, keeping all actual regular pressure tests. The earlier slots at the top, however, are bounded by $\epsilon R$, not by $o_h(R)$. NVM54-04 cannot simply be invoked uniformly over the retrospectively chosen survivors. The loss of current member identity when counting the inverse fibers is crucial. A finite family selected in advance on an actual terminal motion dies with high tilted probability by NVM54-01. No contradiction between these statements follows without controlling the selection cost.