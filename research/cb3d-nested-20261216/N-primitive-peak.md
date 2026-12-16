# N432. A necessary logarithmic drawdown of the actual transverse primitive

Use N416, N418 on the positive normalized mass asserted by NHI50-2..5 in the divergent alternative of NLG49-4. Work on a retained nonlattice pair of high leaves along the same finite low word, with $x_m$ the last parent. All sign choices, slots and launches are tested before selection. The notation $T,\omega,T_s^\omega,b(t),R,\delta$ is that of N418, in particular $T$ is the strong band start. At the last low parent take
\[
        G(x)=\partial_q Z_\omega(x,q_0), \qquad 1<|q_0|<2
\]
for the weighted cosine. One of a fixed finite list of $q_0$ suffices. Then, for every sufficiently small fixed mesh $\delta>0$, off negligible normalized losses,
\[
\begin{split}
 R-C\delta
 &\le n^{-1}\log^+\sup_{t\le T}|G(x_m(t))|\le R+C\delta,\\
 n^{-1}\log^+|G(x_m(T))|&\le R-b(T)+C\delta+o(1).
\end{split}                                                       \tag{1}
\]
Here the supremum uses the current compact-start launch of this slot. We can take $C$ absolute, changing the preparatory slacks. In particular $b(T)\ge c_*>0$ independent of the mesh. This result does not treat $R$ as a stopping-time value.

## 1. Upper and terminal bounds

N418 §1 bounds the derivative at any fixed $q_0$ through $T$, by the same maximal estimate there for the difference of the two tests, followed by Cauchy on the interior of the test annulus. In detail on each mesh segment after $T_s^\omega$, the differential of $G$ in the physical position is
\[
              dG=\left(h^2+\frac1{4(x_m-q_0)^2}\right)
                                         Z_\omega(x_m,q_0)\,dx_m . \tag{2}
\]
Its size coefficient is $\le C e^{(s+2\delta)n}$ up to violation, with square root of remaining conformal clock bounded by $\exp((-\min(b(T_s^\omega),3)+\delta)n)$ as in N418. Thus maximal increments have cost at most $e^{(R+4\delta)n}$ off exponentially small errors. This uses the observed $b$ at the start of each segment and a separate upper cap for that segment, before maximizing. Up to the first weak grid hit use the one-sign reverse bounds of N418 and Cauchy. The last low slot has been launched by then and its current launch persists to $T$. This proves the first upper bound for every test. At $T$ use N418 §2, specifically $\max_i\ell_i\le R+7\delta$ and N416 (1), giving
\[
             \max(\ell_0,\ell_m)+ b(T)\le R+7\delta+o(1).
\]
Derivative evaluation at the interior anchor costs a constant times the current full short price in amplitude. This proves the second line, and forces a realizing grid index $s$ of $R$ with $s\ge c_*/2$, $T_s^\omega<T$, $b_s=b(T_s^\omega)\le1$.

## 2. The lower bound is pathwise once the physical scale is controlled

Set $x_*=x_m(T_s^\omega)$ and $X_*=\phi(x_*)$. NHI50-1 §3 in the one-sign application of NHI50-5 gives $\log|Z_\omega(x_*,q_0)|=sn+o(n)$ at each fixed test: in the genuine short ring the entire terms are bounded and the winning amplitude is transferred with exponentially small relative error. Use three distinct fixed interior tests. At each possible $x_*$ in the closed low disk at least one multiplier in (2) has modulus bounded below by a fixed positive constant, by compactness and the at most two zeros in $q$. For that test $|G'(x_*)|\ge e^{(s-\delta)n}$ for large $n$.

We detail the physical scale lower bound. Off exponentially small errors one has
\[
                     |\psi'(X_*)|\ge e^{-\delta n}.
\]
Use N416 §1 with both inequalities for the log derivative of $1/(\psi-p)$, at two separated $p$ on $L$, until log disk depth $2n$. The hyperbolic clock before that depth is $\le C n$ off an exponential exception, and the maximal martingale inequality gives log variation at most $\delta n/2$ from the compact launch values, for both derivatives. At $X_*$ one of the two distances to $p$ is bounded below. A retreat to depth $\le n$ after depth $2n$ costs $O(e^{-n})$ by sampling $-\log|X|$ on the ordinary projection. The compact initial positions and earlier killing are allowed as in N416. We have used only estimates summed over launches before any choice of $s$.

In a physical disk $|x-x_*|\le D_*$ with
\[
                  D_*=c(1-|X_*|^2)|\psi'(X_*)|
                        \ge c e^{-(b_s+\delta)n}
\]
for a fixed small $c>0$, the inverse lies within a fixed small hyperbolic ball of $X_*$ by local univalence and Koebe covering. On the disk the cost of $G$ is at most $e^{C_0 n}$, with $C_0$ fixed, by the true polynomial bound NLS45-09 and compact test transfer as in N424, followed by Cauchy in $q$. The disk is inside the physical domain. Continue a single determination there; all path determinations have the same modulus. The radius tends to zero since the terminal point has exponentially small distance to $L$.

Suppose on the incoming launch path through $T_s^\omega$ we had $|G|<e^{(s-b_s-4\delta)n}$. Its last approach across this disk contains a compact connected set from $x_*$ to the circle (the launch is from a compact interior set). On $|x-x_*|\le c_\delta D_*$ subharmonic comparison gives
\[
                         |G(x)|\le e^{(s-b_s-3\delta)n}.
\]
Indeed the harmonic probability of reaching the outer circle before that continuum is $\le C\sqrt{c_\delta}$ by the planar Beurling estimate, so choose $c_\delta$ small in terms of $C_0,\delta$. Cauchy at the center gives $|G'(x_*)|\le C_\delta e^{(s-2\delta)n}$, impossible. This proves the first lower bound. The argument even places the required large value on the final incoming disk segment to the realizing signed contact.

## 3. The retrospective maximum problem

With an upper level $r$ specified at a start, after hitting $(r-\epsilon)n$ in log, a subsequent fall to $(r-c)n$ before the ceiling $(r+\epsilon)n$ costs at most $2\epsilon/(c+\epsilon)$ by ordinary annular sampling. The peak $R$ in (1) can require order $1/\epsilon$ different tests. The one-level estimate does not suffice. For an abstract countertest run $G=\exp(W)$ with $W$ planar Brownian motion starting at real coordinate $n$ until that coordinate hits $0$ or $3n$. The probability to reach $2n$ and then hit zero before $3n$ is $1/6$. The peak is random, lies between $2n$ and $3n$, and the drawdown is at least $2n$ on that event. This does not impose (2), the true time-dependent depth or any physical wall.
