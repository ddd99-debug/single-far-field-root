# NCM23-3. Every fixed cusp component actually reaches large roots with nearly linear initial cost

In the true isolated toroidal alternative of NPH-1 through NPH-5, let $V$ be any one fixed large-intersection component at the focus $e$. The entry signs are coupled by the physical marking. Here $s$ denotes a desired **height modulus**, not a profile maximum. For every sufficiently large $s$ write $g=\log s$ and let $D$ be any deterministic positive function with $D=o(g)$. There exists an actual point in $V$ with
\[
 \begin{gathered}
       |a|=s,\quad c\to e,\quad \eta=-\log(c-e),\quad |\eta|\le g^3,\\
 \max_{h=\pm k/2}\log^+
    \|\partial_qP_h(\cdot,c)\|_{L^4(R<|q|<10s e^D)}
                                         \le C s\,g^B ,                \tag{1}
 \end{gathered}
\]
where $B$ is a fixed constant and $P_h$ is the common weighted complementary column in a bounded-sector frame at $c$. The inner $R$ is fixed sufficiently large. In particular the cost requirement (2) of NCM23-2 holds at such points for any $D\gg\log g$ with $D/\log g\to\infty$ and $D=o(g)$. The geometric matching hypotheses of that theorem, including the deterministic height cap on a whole window and comparability at its center, do not follow.

## A common stopping barrier for both signs

Use the weighted columns $Y_h$ with their logarithm subtracted as in N158 §1 and include both signs in
\[
     J_s(c)=\max_{h=\pm k/2}\sup_{R_0\le |q|\le s}|Y_h(q,c)|,\qquad
     B_n=\{e\}\cup\{0<|c-e|\le r_0:\ J_s(c)\ge e^n\}.
\]
Here $R_0<R$ is sufficiently large, $r_0$ is small, and the lower geometric cutoff $R_1$ for the moving height is larger than $R+4$. For the first-level argument the annulus has outer radius $s$, not the enlarged outer test radius of (1). Put $N=\lfloor s g^B\rfloor$ and take $n$ uniformly on the integers $[N/3,N/2]$. Both weighted short columns are regular through $e$. At an ordinary anchor at least one of the complementary entries is unbounded by NPH-4, so the sets $B_l$, $N/8\le l\le N/2$, are nonempty and joined to $e$ as in N158 §2. A fixed compact ordinary $c$ annulus has log cost $O(\sqrt s+\log s)$, so each such superlevel stays away from the outer rim and a regular starting point $c_*$ can be fixed on the actual component with $|a_*|>2R_1$ as in N158. All $B_l$ are nested compact sets, and the planar first-level spacings use N139 (1). This argument does not exchange the two physical signs at the moving root.

Run planar Brownian motion in $c$ from $c_*$ to the first hit of $B_n$ or disk exit. Lift the actual root until that stop, the height circles $|a|=R_1,s$, or the logarithmic cutoff $|\eta|=g^3$. The logarithm is the branch supplied on $V$ by NPH-5, continued along the base path. Its cutoff loss is $O(g^{-3})$ by the half-plane bound of NPH-3. The disk exit cannot occur within this height band by the choice of $R_1$. The projection and normalizations are the same as in N158 §2.

## Flatness with a logarithmic rather than power loss

Let $\gamma>0$ be the absolute exponent in N139 (1). Choose a constant $p>0$ with $p\gamma>4$, take $B=p+4$, and use length $l=g^p/N$ in that inequality. For each of the last $1+\lfloor g\rfloor$ level spacings the averaged probability of duration exceeding $l^2$ is
\[
                          O(g^{-p\gamma}+g/N).
\]
This uses the fixed linear room among levels to average over shifted indices; all the earlier levels needed for N139 are present. The union has probability $o(1/g)$. Stop the base clock additionally at a sufficiently large multiple of $g$, with probability loss $O(e^{-2g})$ by bounded-domain exit estimates. Until $|\eta|=g^3$ the forcing term
\[
   -d\,\partial_qD_h^w/(2\pi i(c-e))
\]
in N158 (2) is bounded by $\exp(C\sqrt{s}+C g^3)=\exp(o(N))$. Here $d$ is the fixed angular increment and $D_h^w$ the short column.

Use the normalized fourth norm with area divided by $s^2$ on the original annulus. At any of the last increments ending at level $v$, the expected fourth norm of the increment of $\partial_qY_h$ is at most $C l e^v$ after stopping the individual increment at length $l^2$, by the fourth-moment martingale bound for N158 (2). All previous stops are retained. At the beginning of this list the earlier total increment has expected norm at most $C\sqrt g\, e^{n-\lfloor g\rfloor}$, using the total clock stop. The initial norm is $\exp(o(N))$. The estimates hold for both signs. Multiplying by $s e^{-n}$ and summing the geometric series gives
\[
                 O(s l+s\sqrt g\, e^{-\lfloor g\rfloor}).
\]
The second term of this last display, if only $\lfloor g\rfloor$ increments are used, is not small. Use instead $1+\lfloor 3g\rfloor$ last increments throughout. Their spacing union estimate is unchanged in order, and the displayed bound becomes $O(g^{-4}+s^{-2}\sqrt g)$. Thus, outside probability $o(1/g)$, the derivative norms at a hit have size $o(e^n/s)$, for instance by the threshold $g^{-1}e^n/s$. The distinction between truncated increments and actual ones costs only the spacing and clock exceptional events just estimated.

The annular oscillation estimate of N140 (3) now gives $o(e^n)$ oscillation in $q$ for both signs at the hit. At least one sign attains modulus $e^n$ on the annulus by the definition of the first hit, hence that sign has modulus $\ge e^n/2$ everywhere there. At a root in the band, N158 (3) instead bounds both signs by $\exp(Cs+O(\log(2+|\eta|)))$, smaller than $e^n/2$ for large $s$. Thus a hit in the band before the two height circles has probability $o(1/g)$, including the additional cutoffs. Optional stopping of $\log(|a|/R_1)$ shows that the upper circle is reached with probability at least $c_1/g$ for fixed $c_1>0$. Only bounded stopped logarithms are used. This is an existence argument at each prescribed large $s$ and need not select one path for all heights.

## The enlarged test annulus at the selected root

Keep the same experiment up to the just described upper hit. Before encountering $B_n$ the actual values $|Y_h(a,c)|$ are bounded by $e^n$ on the moving band. More useful for this step is the true homogeneous period $P_h$, taken from one initial comparison frame at $c_*$. Its difference from $Y_h$ is a continuing logarithmic multiple of $D_h^w$. On the original annulus the log of this added cost is $O(\sqrt{s}+\log g)$ by $|\eta|\le g^3$. Consequently $|P_h(q_*,c)|\le 2e^n$ throughout the stopped path at a **fixed** ordinary $q_*$ with $R+2<|q_*|<R_1$. No mark of the physical root has to be moved in this estimate.

Apply the N135 (3)–(5) weighted derivative estimate at this fixed center on $R<|q|<10s e^D$, using the one-turn cone. The outer radius tends to infinity, and the same primitive bound holds uniformly as explained in NCM23-2. Here one may keep the intrinsic unsmoothed distance to $q_*$, since the weight is fixed. Choose $\mu=s^{-1/4}$. The drift and bracket bounds for the logarithmic norm have expectation $O(\mu^{-2})=O(\sqrt s)$ by the fixed bounded $c$ clock in expectation. The initial derivative has log norm $O(\sqrt{s e^D}+G_0)$ with $G_0=O(g+D)$ by compact ordinary continuation and Cauchy estimates. Removing the weight costs only $O(\mu s e^D)=o(s)$, since $D=o(g)$. With the fixed forcing floor $2 e^n$ and its polynomial prefactor the stopped log norm therefore remains at most $n+o(N)$ outside probability $o(1/g)$; already a tolerance of $s$ in the random error has failure probability $O(s^{-1/2})$. This uses the homogeneous equation of $P_h$, retaining the nonhomogeneous term only in the earlier flatness calculation for $Y_h$. Changing at the endpoint to a bounded-sector frame costs a sign and $O(1+g^3)$ short multiples, negligible in logarithm on the enlarged annulus. The two signs share the same selected upper hit because their combined exceptional probability is $o(1/g)$.

The probability lower bound for the upper circle exceeds all these losses. Take one such point. It satisfies (1), with $c\to e$ by N152 and the fixed choice of cusp. This establishes the assertion.

## What the selected points do not imply

This estimate is pointwise at actual fixed-intersection roots, with a growing test annulus. For different components the selected opposite projections may differ. A center selected by hitting a prescribed height need not maximize the height envelope at its radius or admit the deterministic exponential cap of NCM23-2. Convex normality concerns maxima, whereas the stopping argument selects particular paths of controlled profile cost. No identification of these sets has been made. The argument uses the original pure incidence for the bound at the simultaneous root, along with the forced physical nonzero angular intersections and the fixed compact-source continuation estimates. It is not a replacement for those checks on a mixed experiment.
