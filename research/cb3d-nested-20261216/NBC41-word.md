# NBC41-03. No positive derivative exponent on measured through-terminal systems with finite trace limits

Use the actual one-sheet Green case of NBC41-01. At a vertex take an $X$ terminal path germ as in NGP40-01. At each step the two path germs are related on some final segment by a through-analytic physical diffeomorphism as in NBC41-01 and the actual conformal clocks. Common vertices along a word mean equality of terminal germs, not merely equality of projected limiting coordinates. Assume that $F$ has a finite limit along each retained vertex path in its determination. Restrict to systems with the following uniform data.

* Terminal points range over a compact subset of $L\cap K^\circ$. Pairs are separated. The step and its inverse are univalent with fixed physical buffers around the terminal points, uniform derivative bounds above and below, and uniform second derivative bounds.
* Equation (1) of NBC41-01 has uniform radii and bounds for the analytic kernels and regular terms after recentering each integral at its terminal point along the given path. The terminal trace values in these equations are uniformly bounded.

These restrictions allow countable exhaustions of the indicated steps, symmetric under inversion. Recentered memories exist on almost every eligible tail by the last assertion of NBC41-02, with the countable choices of original chart elements as in NBC41-01.

**Conclusion.** For almost every Brownian terminal path at $y$, on the event of a finite trace limit,
\[
 \limsup_{N\to\infty}\frac1N\log
   \sup_{\substack{T\ {\rm retained\ word\ from\ this\ germ}\\
                   {\rm length}\le N}} |T'(y)|=0.                     \tag{1}
\]
The empty word is included. This is in the **physical complex coordinate**. The null set may be taken under the $X$ pole law, hence also under the incidence projections of NGP40-01. The result is simultaneous over the words and does not require open angular intervals or a continuous uniformization up to the boundary.

## 1. Prefix records

Use a representative path at $y$ with NBC41-02. If (1) fails, for some $\delta>0$ there are arbitrarily large $N$ and words of at most $N$ steps with log derivative at least $2\delta N$. Let $S_h$ be the log derivative of the prefix of length $h$. Successive differences have modulus at most $M$, uniformly. Take positive indices $h$ at which $S_h-\delta h$ attains a strict new record, starting from zero. The largest record is at least $\delta N$, so there are at least $\delta N/M$ indices. Their $S_h$ values increase by at least $\delta$ per retained index and are at most $MN$.

Reverse a record prefix and put $l=h$. The centers are now $x=x_0,\ldots,x_l=y$. Write $P_i$ for the first $i$ composed maps in this direction and $d_i=|P_i'(x)|$, with $P_0$ the identity. Then
\[
                           d_i\le e^{-\delta i},\qquad d_l=e^{-S_h}. \tag{2}
\]
There is a common $R>0$ so all $P_i$ are univalent on $B(x,R)$ and
\[
 |P_i'(s)/P_i'(x)-1|\le1/4,\qquad
  B(x_i,d_iR/2)\subset P_i(B(x,R))\subset B(x_i,2d_iR).               \tag{3}
\]
Indeed induct using the uniform log derivative Lipschitz bound for each step: the total log distortion is at most a constant times $R\sum_{i\ge0}e^{-\delta i}$, and all displacements stay within the fixed buffers for small $R$. Integrating on straight segments gives univalence and the inclusions. Choose $R$ also small for the analytic charts below, the interior material condition and a point of $L$ outside each image disk.

For any fixed $A>1$, the indices
\[
                       j=\left\lceil S_h/\log 2+\log_2 A\right\rceil
\]
on the records have at least $c_\delta N$ distinct values, $c_\delta>0$ depending only on $\delta,M$, since a unit bin has bounded multiplicity. They are below $(M/\log 2)N+O_A(1)$. Thus choosing a sufficiently small density error $\epsilon$ depending only on $\delta,M$, the good indices of NBC41-02 meet arbitrarily large record indices for each fixed $m$. Take the constant $C$ there, then $A$ so large that $C/A<R/32$. Select words and records with $j\to\infty$, $m\to\infty$ and (1) of NBC41-02 together with
\[
                              \frac{d_l}{2A}\le r_j\le\frac{d_l}{A}.  \tag{4}
\]
Uniformity of $C$ in $m$ is essential. All choices of density error can use a countable sequence tending to zero.

## 2. Lifting the final portion

Set $U_i=P_i(B(x,R))$. The actual terminal path at the $i$th vertex eventually lies in one component $W_i$ of $U_i\cap D$. By NBC41-01 (2) successively,
\[
                                P_i(W_0)=W_i .                       \tag{5}
\]
The paths and the germs at the finitely many steps need initially agree only on a sufficiently short final segment. By (3), (4) and NBC41-02, the entire portion of the representative path at $y$ from time $t_j$ lies in $U_l$, hence in $W_l$ by connectedness. Its pullback $s=P_l^{-1}(B_t)$ runs in $W_0$ within $R/8$ of $x$. Every intermediate image lies in the correct component by (5). The equations and their integral determinations continue along the longer path by uniqueness. One cannot justify this step by assuming that a positive-measure set of admissible angles contains the whole itinerary.

At $s_j=P_l^{-1}(B_{t_j})$ one has
\[
                         \operatorname{dist}(s_j,L)\ge c_0>0        \tag{6}
\]
uniformly. In fact the disk about $B_{t_j}$ of radius $r_j$ belongs to $W_l$ by the first distance hit and (3), (4). Its inverse contains the disk about $s_j$ of radius $r_j/(3d_l)$ by the derivative bound. No nontangential approach to the terminal point is assumed.

## 3. Uniform analytic remainders for long words

On $W_0$ use the continued determinations along the pulled-back path and put
\[
                          D_i(s)=F(P_i(s))-F_{i,*}.
\]
These are analytic on $W_0$ by simple connectivity. We claim that along the path
\[
 D_0(s)=\gamma D_l(s)+A^{(l)}(s)
                    +\int_x^s K^{(l)}(s,t)D_l(t)\,dt,\quad|\gamma|=1, \tag{7}
\]
with $A^{(l)},K^{(l)}$ uniformly bounded analytic functions on $B(x,R)$ and its square. A fixed shrink of $R$ before the choices in §1 is allowed. The lower limit means terminal approach.

To verify the bounds, insert $P_i,P_{i+1}$ in (1) of NBC41-01 and subtract center values, transferring constant parts in the integrals to the regular term. The analytic remainder vanishes at $x$ by the limiting equation, and is $O(d_i)$ on the disk by (2), (3) and the uniform analytic and center bounds. The two kernels after change of integration variable have size at most $C_1d_i$ because they include $P_i'$ and $P_{i+1}'$. We can first integrate from an ordinary point $s_0$ on the path very near $x$. The changed analytic remainder tends uniformly to the centered one on smaller fixed disks by convergence of the analytic memories at each terminal germ. For each finite word we take $s_0$ sufficiently late that these added errors are at most $d_i$ for every $i$ simultaneously. No uniform positive time of agreement of the tail germs is used.

With this ordinary lower limit solve the Volterra equation for $D_i$ in terms of $D_{i+1}$. It gives a constant leading coefficient of modulus one, an analytic remainder of size $C_2 d_i$ and an analytic kernel of size $C_2 d_i$. Indeed a kernel $K$ acts by $\int_{s_0}^s K(s,t)D(t)\,dt$. Two such operators compose with kernel $\int_t^s K_1(s,b)K_2(b,t)\,db$, bounded by $2R\|K_1\|\|K_2\|$ on the full disk by straight segments. On the actual inputs the formula follows by ordered integration on an interior path and path independence of the inner analytic integral. The inverse for the self-kernel now follows by a geometric series on sufficiently small disks. The identities on $W_0$ follow first near $s_0$ and then by analytic continuation. In iteration, if the later kernel and analytic term are bounded by $b$, the earlier ones are bounded by $(1+C_3 d_i)b+C_3 d_i$. This uses both the unit leading coefficient and a common full disk. By (2), $\sum d_i\le (1-e^{-\delta})^{-1}$, so these bounds are uniform in the word length.

Send $s_0$ to $x$ for the finite word. Analytic additions converge by recentering, and the kernel operations on full disks converge by the uniformly convergent series on slightly smaller disks. The final integral converges by the following bounds. Equivalently use a convergent subsequence of analytic remainders at ordinary lower limits and the same bounds. This avoids any assumption of rectifiability of a Brownian terminal path.

On the entire pulled-back portion, $|D_l|\le1/m$. In the integral in (7) use $w=P_l(t)$ and expand
\[
             K^{(l)}(s,P_l^{-1}(w))(P_l^{-1})'(w)
\]
about $y$ on the disk of radius $d_lR/2$ from (3). Its modulus there is at most $C_4/d_l$, so the Taylor coefficients of index $b$ are bounded by $(C_4/d_l)(2/(d_lR))^b$. The analytic moment bounds (1) of NBC41-02 give an integral of modulus at most
\[
          \frac{C_4 C r_j}{m d_l}
               \sum_{b\ge0}\left(\frac{2 C r_j}{d_lR}\right)^b
                   \le C_5/m .                                     \tag{8}
\]
These same estimates justify passage from ordinary lower limits by termwise integration on compact portions followed by a geometric majorant for differences of terminal primitives.

## 4. Forced extension

Pass to a subsequence with $x\to x_\infty\in L\cap K^\circ$, $s_j\to z_\infty\in D$ and $|z_\infty-x_\infty|\le R/8$. The analytic pairs $F_{0,*}+A^{(l)}$ are uniformly bounded on their disks and along a further subsequence converge locally uniformly on $B(x_\infty,R/2)$. Take a fixed disk about $z_\infty$ compactly inside that disk and $D$, of radius below $c_0/4$ from (6). It lies in $W_0$ for all large words because it then contains $s_j$. Choose the sign of the original $F$ there consistently on a subsequence. The pulled-back path starts near $z_\infty$ and leaves this fixed disk since its terminal belongs to $L$. Inside this disk along the path (7), (8) give uniform discrepancy tending to zero between the fixed analytic branch and the bounded analytic approximants. There is an accumulating set of equality for the limit pair: take points of the paths on a countable family of distinct concentric radii in the middle third of the disk and extract a diagonal subsequence. The identity theorem gives agreement on the disk.

Thus an actual fixed-neighbor germ continues to $x_\infty$ in a disk wholly in $K^\circ$. The full-profile argument of NBC41-01 excludes this since $x_\infty\in L$. This proves (1).

## 5. Scope

Finite trace limits follow on marked finite-clock diagrams with a genuine ordinary mark under N258 §3 by the affine memory bounds. They have not been deduced here for every unmarked component. This theorem controls physical derivative products, not the count of distinct terminal vertices or the relative price products of NGP40-03. No rough prime-end set has been identified with an open angular interval. The statement does not account for steps without through-analytic physical relations, multi-input histories, or true rim stops outside $K^\circ$. The actual two-entry equations are used, but this homogeneous local mechanism alone is not a test distinguishing the two possible types of illumination.
