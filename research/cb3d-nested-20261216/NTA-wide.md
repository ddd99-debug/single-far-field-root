# NTA. A lower growth bound in the unbounded-slope toroidal cusp

Work in the isolated-pair alternative of NTG-7 and the hypothetical genuine nested match. This note uses NMQ-transport.md, NPH-cusps.md, N156 (N-shear-plateau.md) and N158 (N-cusp-first-level.md). Use $a=\rho+iz,\ c=-\rho+iz$, the one prescribed plane $\exp(k(a+c)/2)$ and the conjugate incoming entry with its opposite plane. Fix a high-intersection component $V$ of NPH-1 reaching $|a|=\infty$, with focus $e$ and $\eta=-\log(c-e)$ on the large-$a$ restriction. In this note the original $G$ denotes the NPH-5 envelope with penalty $\eta$. The penalty $B=1+\log\eta$ and $G_B$ are as in N156. Keep $V_\pm(T)=\log\log M_\pm(\exp(-T))$ in the convention of N158, for the two actual anchor profiles.

The claim proved below is the following necessary condition. For some $b>0$ and all sufficiently large $t$,
\[
             G(t)\ge \exp(b\sqrt t),\qquad
                  V_\pm(t)\ge \exp(b\sqrt t).                          \tag{1}
\]
The constants need not be uniform in the geometry or in the chosen cusp. In particular this is a restriction even within the infinite-lower-order scenario of N158. The argument uses a moving scale in the logarithm of the height, so that the separation of two translated windows is allowed to be arbitrarily many angular periods of the local phase.

## NTA-1. Arbitrary fractional first-level cutoff

For every fixed $0<\gamma<1$ the estimate of N158 strengthens to
\[
 G(T+C_\gamma\log V_j(T))
              \ge \gamma V_j(T)-C_\gamma\log V_j(T),
                         \qquad j=+,-.                               \tag{2}
\]
Here and below increasing the fixed geometric cutoff in the auxiliary estimates is harmless, as explained in N158. To check (2), use $s=\log M_j(\exp(-T))$ and take $A_s=s^\gamma$ in that proof. On the $q$ annulus with this outer radius the regular column and its derivative cost $\exp(O(s^{\gamma/2}))$. The signed logarithmic forcing of (2) in N158 must still be included. On its stopped paths this forcing is $\exp(O(s^{\gamma/2}+(\log s)^3))=\exp(o(s))$. Likewise the full upper bound on a marked joint root in that band is $\exp(O(s^\gamma+\log(2+|\eta|)))$, negligible against levels $\exp n$ with $n\ge s/3$.

For the last $1+\lfloor\log s\rfloor$ level increments in the fourth-norm derivative estimate take length scale $l=s^{-(1+\gamma)/2}$ in N139. Their time costs are at most $s^{-1-\gamma}$ except with probability $O(s^{-b_\gamma})$ for some $b_\gamma>0$, after averaging the level and summing the shifts. Indeed $sl=s^{(1-\gamma)/2}\to\infty$ by a power. The expected normalized fourth norm of the martingale increment at level $v$ is then at most $C s^{-(1+\gamma)/2}\exp v$, as follows by taking the fourth root after the fourth-moment bound and integration in $q$. Multiplication by $A_s$ in the oscillation estimate leaves $O(s^{-(1-\gamma)/2})$ in units of the final level. The aggregate earlier term costs $O(s^{\gamma-1}\sqrt{\log s})$ in those units, and the initial derivative is negligible on fixed compact opposite charts by the same enlarged annulus estimate. Thus the exceptional probability can again be taken $o(1/\log s)$, using a small fixed negative power tolerance and the half-plane cutoff of N158. The last part of N158, using the target continuum reaching distance $\exp(-T)$, optional stopping of the height logarithm and the successive winding test, gives an actual height $s^\gamma$ with $|\eta|\le(\log s)^3$ and $\Re\eta\le T+C_\gamma\log\log s$. This proves (2). No assertion is made at $\gamma=1$.

## NTA-2. Long dyadic intervals and local curvature

By N158, $G(t)/t\to\infty$. Since $G(t)\le G_B(t)$ on the working half-plane after increasing its fixed starting radius, $G_B$ has the same superlinear property. Both are eventually strictly increasing and convex. Suppose for contradiction
\[
                    \liminf_{t\to\infty}\frac{(\log G_B(t))^2}{t}=0 . \tag{3}
\]
For all sufficiently large integers $k_0$ define
\[
       A_k=G_B^{-1}(2^k),\qquad W_k=A_k-A_{k-1},\qquad k\ge k_0 .
\]
Then $W_k/k$ is unbounded: a fixed upper bound would give $A_k=O(k^2)$, contradicting (3) by placing $G_B(t)$ between consecutive powers. Choose record indices with $W_k/k\to\infty$ and $W_{k-1}\le W_k$. In this notation $k$ in a subscript or a dyadic power is an integer index, unrelated to the physical wave number. In the rest of the proof write $N=2^k$, $W=W_k$ and use $k_{\rm ph}>0$ for the prescribed wave number.

Replace $B$ by the weak penalty $b_N=1+N^{-3}\log\eta$ and set $F=G_{b_N}$, $U=U_{b_N}$ in the definition in N156 §1. These have the same local finiteness and subharmonic properties as there. In particular $G_B\le F\le G_B+3\log N$ because $1\le|b_N|\le |B|\le N^3|b_N|$. For large $N$, $|\eta|\ge|b_N|$ on the entire working half-plane, so $G\le F$. On the central half of $[A_{k-1},A_k]$, all slopes of $F$ lie between $cN/W$ and $CN/W$. For the lower bound take a secant from $A_{k-2}$, using $W_{k-1}\le W$, and for the upper bound take a secant to $A_k$. Constants are fixed positive numbers. We have $W=o(N)$ because $A_k=o(N)$.

There exists a differentiability point $t$ in the central quarter of this interval with
\[
 \begin{gathered}
   g=F(t)\asymp N,\qquad \beta=F'(t)\asymp N/W\ \longrightarrow\infty,\\
   0\le F(t+v)-g-\beta v\le C_0(N/W^2)v^2
                                   \quad (|v|\le W/16).              \tag{4}
 \end{gathered}
\]
Indeed the nonnegative distributional second derivative on the central half has total mass $O(N/W)$. The points of the central quarter where an interval of radius $r\le W/16$ centered there has mass above $C_0(N/W^2)r$ have length at most $C W/C_0$: select disjoint intervals whose fivefold enlargements cover this exceptional set using the usual interval covering lemma. Choosing $C_0$ large and then integrating the derivative variation gives (4). Constants in what follows may absorb this choice.

Put
\[
               D=\max(1,N/W^2).
\]
Both $D/g\to0$ and $D/\beta\to0$. Crucially (4) is *not* assumed to have error $o(1)$ on fixed disks. The error is controlled in units of $D$ instead.

For every sufficiently small fixed $\theta>0$, let $T=t-\theta g/\beta$. Equations (2) and (4) imply
\[
        V_\pm(T)\le (1-\theta/4)g,\quad
         F(T)\ge (1-\theta)g,\quad t-T\asymp\theta W .                 \tag{5}
\]
Here the constants in the last comparison are independent of $\theta$ for small $\theta$. If one of the first bounds failed, there would be an earlier $T'\le T$ with $V_j(T')=(1-\theta/4)g$. The maxima in $M_j$ can be taken on fixed closed angular sectors, so these increasing-in-the-weak-sense radial maxima are continuous by uniform continuity on each truncated compact chart. Changing the finite sector convention by bounded transition matrices only changes the upper estimate by a negligible amount. Alternatively one can apply the first-level argument at the earlier chosen amplitude. Take $\gamma=1-\theta/8$ in (2). It gives
\[
    F(T+C_\gamma\log g)
       \ge (1-\theta/8)(1-\theta/4)g-O_\theta(\log g).
\]
But (4) bounds the left side by $g-\theta g+O(\theta^2 g)+o_\theta(g)$, since $\log g=o(W)$. This is impossible for sufficiently small fixed $\theta$. The other two statements in (5) follow from convexity and the slope bounds. The choice of $\theta$ will be made below independently of the large radii.

## NTA-3. Translation and concentration on two different length scales

At $t$ in (4) choose a maximizing pair $\eta_0,a_0$, and put
\[
     s=R_1|b_N(\eta_0)|e^g,\qquad J=\lceil s^2\rceil,\qquad
            \eta_j=\eta_0+\varepsilon 2\pi i j,\quad 0\le j\le J ,
\]
with $\varepsilon$ chosen to move away from the real axis. For shifts by any fixed multiple of $W$ in these windows, provided the real part stays above $T$,
\[
 \frac{b_N(\eta_j+z)}{b_N(\eta_0)}=1+o(1),\qquad
        \log(2+|\eta_j+z|)\le C N^3 |b_N(\eta_0)|+
                                              C\log s .              \tag{6}
\]
To see this first move away along the list, when the change of $\log\eta$ costs at most $C+2\log s$. A subsequent displacement $O(W)$ with $\Re\eta\ge T\ge cW$ costs a bounded change. Divide by $N^3|b_N(\eta_0)|$ and use $\log s=g+O(1)+\log|b_N(\eta_0)|$. In particular the right side of the second estimate is $o(s\exp(-o(g)))$ for any prescribed $o(g)$ in that expression. No upper bound on the imaginary part of the original maximizer has been used.

Consider subharmonic functions
\[
            P_j(z)=\frac{U(\eta_j+z)-g-\beta\Re z}{D}.               \tag{7}
\]
On every fixed disk, eventually $P_j(z)\le C_0(\Re z)^2$ for the entire list by (4), and $P_0(0)=0$. Take a fixed $r>0$ sufficiently small that $C_0(3r)^2<10^{-3}$. The claim in this section and the next is
\[
              \sup_{|z|<r} P_j(z)>-1,\qquad 0\le j\le J,               \tag{8}
\]
for all sufficiently large indices in the supposed sequence.

Suppose otherwise and pass to a subsequence with the first failed index $j$. Both $P_0$ and $P_j$ have uniformly bounded local absolute integrals and first weak gradients in $L^1$ on fixed disks. For $P_0$ use the value at zero, and for $P_j$ use a value above $-1$ in the preceding translated disk, at distance at most $2\pi+r$ from zero. The area submean at this center and the upper bound on a larger disk bound the negative integral. To detail the gradient assertion, for the nonnegative Riesz measure $\Delta P$ the mass of any fixed smaller disk is bounded by $\int P\,\Delta\chi$ for a nonnegative smooth cutoff $\chi$ equal to one on that disk. On a further smaller disk subtract the potential of this restricted measure using $(2\pi)^{-1}\log|z-w|$. Its gradient is locally integrable with a uniform bound by Fubini and integrability of $|z-w|^{-1}$. The harmonic remainder has bounded first derivatives on interior disks by the interior mean estimates and the absolute integral bound. This proves the gradient assertion, or the same calculation may be made first after convolution.

Pass to a subsequence with $P_0,P_j$ convergent in $L^1_{\rm loc}$ to subharmonic functions $P,Q$ in their upper semicontinuous representatives. For instance the uniform integral and gradient bounds give translation continuity in $L^1$ on smaller disks, and smoothing at a fixed small scale followed by compactness proves the subsequence assertion. Positivity of the limiting Laplacian and the local potential construction give the subharmonic representatives. The upper bound $Q\le-1$ holds on $|z|<r$. Also $P(0)=0$, since the submean bound at zero passes to every sufficiently small disk, and $P(z)\le C_0(\Re z)^2$. There is a common Lebesgue point $z_c$ in $|z|<r/2$ with $P(z_c)>-0.002$ and
\[
                              Q(z_c)=-\lambda,\qquad
                              1\le\lambda<\infty .
\]
Choose a small neighborhood $B_c$ about this point, with closure in $|z|<r$. On the whole of $B_c$ for sufficiently late indices $P_j\le-0.9\lambda$. Indeed first choose the larger neighborhood where $Q<-0.95\lambda$ by upper semicontinuity, then use disk means of a common small radius inside it and local integral convergence. Inside a smaller disk of positive area one can simultaneously enforce
\[
                    P_0(z)>-0.005,\qquad P_j(z)>-1.1\lambda           \tag{9}
\]
on, say, three quarters of the disk by the Lebesgue point property, after decreasing the disk and passing sufficiently far in the sequence.

Here is why actual phases can be imposed on top of these estimates. For $i=0,j$ and fixed $K_0>10$, consider the local means of
\[
                D\,|P_i(z+v/\beta)-P_i(z)|,\qquad |v|<K_0 .
\]
Integrated over the smaller disk and over $v$ they are $O_{K_0}(D/\beta)=o(1)$ by the first-gradient estimate and translation along line segments. Thus one may choose a center $z_*$ satisfying (9) with both such means $o(1)$. By subharmonicity the corresponding upper excesses $D(P_i(z_*+v/\beta)-P_i(z_*))$ are at most $o(1)$ uniformly for $|v|\le K_0-1$, by the disk mean of the positive part. For $i=0$ normalize the realizing root at $z_*$ by its argument. The holomorphic branch quantities
\[
       \frac{a}{R_1 b_N(\eta_0+z_*+v/\beta)}
                 \exp\{-U(\eta_0+z_*)-v\}
\]
have modulus at most $1+o(1)$ on that disk. At $v=0$ one is a unit number. The supremum of their rotated real parts, with lower floor $1/2$, is subharmonic, since the geometric cut is exponentially below the floor. The submean at $0$ implies that on all but $o(1)$ area in a smaller disk some root comes within $o(1)$ of this same unit number. This is the phase argument on the small scale $1/\beta$ and uses no holomorphic choice of a maximizing root. For $i=j$ the integral estimate directly gives the lower bound in (9), with $1.2\lambda$ in place of $1.1\lambda$, on almost all of the same disk in the $v$ variable. Take $K_0$ sufficiently large to choose $\Im v$ with the first height pointing within a fixed small angle of the positive real direction. We can therefore choose a common $z'=z_*+v/\beta$ in the smaller neighborhood, avoiding the countable critical and singular values, with two actual roots at $\eta_0+z'$ and $\eta_j+z'$ and **the same** $c$. With
\[
                t_* = t+\Re z',\qquad
                   A=R_1|b_N(\eta_0)|\exp(g+\beta\Re z')
\]
these satisfy, using (6),
\[
 \Re a^{(0)}\ge0.95 A\exp(-0.01D),\qquad
       -1.2\lambda D\le
        \log\left|\frac{a^{(j)}}{R_1 b_N(\eta_j+z')}\right|
                      -g-\beta\Re z'
                           \le-0.9\lambda D .                         \tag{10}
\]
Furthermore the upper inequality with the appropriate linear term holds for the whole $j$ window on $B_c$. We may keep $z'$ uniformly away from its boundary by the original choice of the smaller disk. All constants here may be fixed after the displayed subsequence. The subsequent argument chooses $\theta$ in (5) independently of the large indices.

## NTA-4. A retreat paid for by the size of the logarithmic deficit

Start with the smaller root of (10). In the $\eta$ plane consider the rectangle from $T$ to $t_*+h$, with vertical buffer $C_4(t_*-T)$ about $\eta_j+z'$, where
\[
             h=\lambda D/(10\beta)=o(1).
\]
Let $L$ be the affine chord of $F$ between its two vertical sides. The nonnegative harmonic deficit along the lifted path is
\[
                L(\Re\eta)-\log|a/(R_1 b_N(\eta))|.
\]
Stop at the boundary or at the lower cut $|a|=R_1 |b_N(\eta)|$. Compactness for each finite rectangle and local inversion away from the countable exceptional values justify the lift just as in N156. At the start the deficit is at most $2\lambda D$: use $L(t_*)\le F(t_*+h)$ and (4), noting that $|t_*+h-t|\le 2r$ eventually. At the lower cut it is at least $F(T)\ge(1-\theta)g$. Thus the total probability of hitting this cut first is at most $3\lambda D/g$ for small $\theta$, by optional stopping.

For free planar Brownian motion, first traverse to $\Re\eta=t_*-\lambda D/\beta$ before reaching the right side, within a vertical buffer $C_5\lambda D/\beta$. By scaling the probability is bounded below by a positive absolute constant. From the left end of this traverse reach $T$ before returning to $t_*-\lambda D/(2\beta)$, within the full vertical buffer. By the interval hitting formula and the half-plane vertical bound in NPH-3 the probability is at least $c_1\lambda D/(\theta g)$ for sufficiently large fixed $C_4$, with $c_1>0$ independent of $\theta,\lambda$. Indeed $t_*-T=(1+o(1))\theta g/\beta$ and $\lambda D/g\to0$. One may continue the free planar path after any earlier geometric stop when estimating these events. Fix $\theta>0$ sufficiently small so the product lower bound exceeds twice the lower-cut loss. This gives success probability at least $c_2\lambda D/g$. The same choice of $\theta$ can be decreased for the later application.

During the first traverse the path remains inside $B_c$ in the translated chart, because $\lambda D/\beta\to0$. By (7), the neighborhood upper bound and (6) its height is at most $(1+o(1))A\exp(-0.8\lambda D)$. During the second part use monotonicity of $F$ and (4) at $t_*-\lambda D/(2\beta)$ to get the bound $(1+o(1))A\exp(-0.49\lambda D)$. Both are strictly below
\[
                              S_*=A\exp(-0.4\lambda D).               \tag{11}
\]
In particular the positive probability just obtained is for a path which reaches $T$ without exceeding $S_*$. The logarithm of $S_*$ differs from $\log s$ by $o(g)$ since $\beta=o(g)$ and $D=o(g)$.

Apply the reverse estimate of N156 §4 with test scale $s'=|a^{(0)}|$, **the larger actual height**, and stopping cap $0.8s'$. By (10),(11) this is a looser cap than $S_*$, and $\Re a^{(0)}\ge0.95s'$ by the sector choice. Also $\log s'=\log s+o(g)$ by (4),(6),(10). The two-sided weighted cosine-column estimate uses only the true boundary values along the moving root, the weighted mixed equation, and the upper bounds for the clocks supplied by $|a|\le0.8s'$ and $|c-e|\le\exp(-T)$. With $\mu=\max(1/s',\sqrt{\exp(-T)/s'})$ the expected cost of the logarithmic norm estimate is $O(1+s'\exp(-T))$. Thus for any fixed positive tolerance in units of $s'$ its failure probability is $O(1/s'+\exp(-T))=o(1/g)$, since $T\ge cW\gg\log g$. At the successful far end, (5) gives
\[
     \log M_\pm(\exp(-T))\le \exp((1-\theta/4)g)=o(s').
\]
Angular costs in logarithm are $o(s')$ by (6) and the fixed nonzero intersection of NPH-1. The same small terminal bound for the weighted derivative over each enlarged fixed test annulus follows by the Goursat propagation and Cauchy estimates of NPH-6. The deterministic starting log norm of the transported weighted cosine column in either entry is consequently bounded by
\[
                      (0.8 k_{\rm ph}/2+o(1))s'                      \tag{12}
\]
in sup norm after passing to the interior annulus, exactly as in N156 §4. Here the leading coefficient is independent of any fixed outer test factor. The annular primitive estimate there requires $R_1>R_2+3$, allowed from the outset, but no proportional lower bound for the moving height.

The change of the mark to the larger point at exactly the same $c$ costs at most a common sign and $O(j)$ short cycles. Their size is $\exp(O(\sqrt{s'}+\log s'))$ by the regular short column and the fixed-factor rectangle argument, and $\log J=O(\log s)=o(s')$. The sine layer costs $\exp(O(\sqrt{s'}))$. The first plane at the larger point therefore contradicts (12), since its logarithmic size is at least $0.95 k_{\rm ph}s'/2+O(1)$. This proves (8). Neither a zero-free sector in a singular profile nor a chosen holomorphic largest root was assumed.

## NTA-5. One common opposite value and the zero count on an expanding annulus

Now (8) and the submean argument of NTA-3 give a common constant $C_9$ for the integrals of $|P_j|$ on $|z|<r$, independent of $N,j$. Choose $C_{10}$ so large that $P_j\ge-C_{10}$ except on at most one eighth the area of this disk for each $j$. By Fubini, for all large $N$ one can choose a common $z'$ where the bound holds for $j=0$ and for at least $J/2$ different indices. Discard the countable singular and critical values and their translates. Set again $t_*=t+\Re z'$ and $A=R_1 |b_N(\eta_0)|\exp(g+\beta\Re z')$. The selected heights at $c=e+\exp(-\eta_0-z')$ obey
\[
                   A\exp(-C_{11}D)\le |a|\le A\exp(C_{11}D)          \tag{13}
\]
for some fixed $C_{11}$. Indeed (4),(6),(7) give the bounds and $U$ is positive there since $D+\beta=o(g)$. The different translates give distinct normalized points, and distinct projected heights as the singular images were excluded, by the single-valued lifted logarithm and the mark uniqueness of NMQ-2.

For clarity we obtain the needed profile bound at this $c$ directly. From the selected height for $j=0$ take a rectangle as before, now with rightward allowance $h=D/\beta$, left side at $T$ and the same vertical buffer. On the entire rectangle $|a|\le S= A\exp(C_{12}D)$ while in the lift above the lower cut, with $C_{12}>C_{11}+5$ fixed sufficiently large. This follows by (6) and monotonicity of $F$, using (4) at $t_*+h$. The starting chord deficit is at most $C_{13}D$, independent of $\theta$. Therefore the lower-cut loss is at most $2C_{13}D/g$ while the free left-exit probability is at least $cD/(\theta g)$ by the same interval and half-plane estimates. By decreasing the fixed $\theta$ in (5) for this application, there is a probability at least $c'D/g$ of a successful retreat. We have $\log S=\log s+o(g)$, so the same two-sided estimate with $S$ as scale and cap bounds the deterministic starting weighted cosine log size by $(k_{\rm ph}/2+o(1))S$ on any fixed outer multiple of $S$, down to $R_2+2$. As before the leading constant is independent of the outer multiple and both entries have been retained. There is no need to have a center of size comparable to $S$.

In the notation of N156 §5 let $P^w,D^w$ be the weighted complementary and regular short columns for this fixed $c$, and $H$ the unweighted entire pair. Both weighted columns are single valued on the large-$q$ annulus. The complement has a nonzero fixed coefficient of magnitude $m$, and the logarithmic cost of the remaining shear is $o(S)$ by (6). Thus on $R_2+2<|q|\le C_{14}S$ we have
\[
     \log^+|P^w|\le C_{15}S+o(S),\qquad
                 \log^+|D^w|=O_{C_{14}}(\sqrt S+\log S)
\]
for each fixed $C_{14}$, with the same $C_{15}$. The heights (13) are all zeros of the same scalar holomorphic function
\[
            \mathcal D(q)=\frac{q-c}{2}\det(H,D^w)^2
                                     - m^2\det(P^w,D^w)^2 .           \tag{14}
\]
This eliminates every short coefficient by the determinant and the common sign by squaring. Bounds on the annulus give $\log^+|\mathcal D|\le C_{16} S$ with $C_{16}$ depending on the outer multiple.

To check the lower test in the present scales, $D^w_-$ is a nonzero germ across the focus, by the short-cycle argument of N156 §5 (the other labeled collision otherwise forces both angular periods of the incoming entry to vanish, impossible for its nonzero conjugate radiation). At some fixed $q_0$ beyond the inner rim its modulus is at least $\exp(-C(1+t))$ by Taylor expansion at $e$. The annulus comparison of N156 transports this to a point in $|q-LS|<LS/8$, $L$ arbitrarily large fixed, with log lower bound $-O_L((\sqrt S+t+\log S)\log S)=-o(S)$. Indeed the hit probability from $q_0$ before the two fixed-inner and $3LS$ outer rims is at least $c_L/\log S$ by the annular hitting formula followed by a scaled corridor. Apply the subharmonic inequality with the upper bound for $D^w_-$. We used $t=o(N)$ and $\log S\ge cN$, which follow from $A_k=o(N)$ and the scale choice. At the test point the growing plus plane times $D^w_-$ dominates the sine and opposite plane in the first determinant of (14). Taking $L$ sufficiently large compared with $C_{15}$ shows $\log|\mathcal D|\ge0$ there. In particular $\mathcal D$ is not identically zero. All outer annulus factors may be fixed large enough before invoking the reverse bound.

The final count must allow the increasing radius ratio in (13). Between the lower bound $A\exp(-C_{11}D)$ and the test point near $LS$, this ratio is at most $\exp(C_{17}D)$ and the inner radius tends to infinity. Cover the annulus in (13) by $O(1+D)$ dyadic annuli, each with a fixed number of disks of radius a small constant times their scale. Every disk can be joined to the lower test point by $O(1+D)$ overlapping disks at successively comparable radii, inside an enlargement by a fixed factor. Arrange that each preceding disk lies in twice the next disk and fourfold disks stay inside the enlarged annulus. Three circles on radii $1,2,4$ times the next disk radius propagates a lower bound $-B$ for the log maximum to $-2B-C_{16}S$. Consequently each disk has lower log maximum $\ge -S\exp(C_{18}D)$. Jensen about a maximizing point, with an outer disk of three times the disk radius, gives at most $C S\exp(C_{18}D)$ zeros on that disk. This uses the full smaller disk lying inside twice the radius about the maximizing point. The bound on the whole count is
\[
                       S\exp(O(D))=\exp(\log s+o(g))=o(s^2).
\]
This contradicts $J/2$ distinct zeros. Therefore (3) is impossible, and $G_B(t)\ge\exp(b_0\sqrt t)$ eventually for some $b_0>0$.

### Passage to both profile growth functions and the original envelope

For each entry $j$, for all large $T$ one has
\[
                            G_B(T/3)\le V_j(T)+O(1).                  \tag{15}
\]
Indeed use a normal radius $t'\in[T/2,2T/3]$ for $G_B$ in the sense of NPH-5 (7), available since the exceptional length is finite. The bounded phase window of N156 §1, with the fixed penalty $B=1+\log\eta$, supplies a true root with the chosen plane growing at a fixed positive rate, $|\Re\eta-t'|=O(1)$, and $|a|\ge c|B(\eta)|\exp G_B(t')$. The compact Goursat estimate gives
$d|a|\le\log M_j(\exp(-T))+C\sqrt{|a|}+C\log(2+|\eta|)$.
The last two costs are absorbed by the displayed lower bound for $|a|$. This proves (15) by monotonicity. It follows that $V_\pm(T)\ge\exp(b_1\sqrt T)$ for some $b_1>0$ and all sufficiently large $T$.

Finally, take $\gamma=1/2$ in (2). At some $T'\le T/2$ the continuous $V_+$ reaches $\exp(b_2\sqrt T)$, for any sufficiently small fixed $b_2>0$ and all large $T$. The displacement $C_\gamma\log V_+(T')$ is $O(\sqrt T)$, so (2) and monotonicity give $G(T)\ge\frac12\exp(b_2\sqrt T)-O(\sqrt T)$. This proves (1) after reducing the constant.

## NTA-6. Charging disjoint failed terminal bounds on one Brownian motion

In fact there is a fixed $b>0$ for which the stronger estimates
\[
                         G(t),\quad V_+(t),\quad V_-(t)
                                    \ \ge\ \exp(bt)                   \tag{16}
\]
all hold eventually. Throughout this section the physical wave number is fixed as before. Letters $k,K$ in dyadic scales are integer indices. We first make explicit the quantitative part of the preceding argument that does **not** need $W_k/k\to\infty$.

Call an index usable if $W_{k-1}\le 2W_k$. On any sequence of usable indices with $W=W_k\to\infty$, the point selection and the slope and curvature estimates (4) hold with uniform constants. The lower secant simply uses $W_{k-1}\le2W$ instead of $W_{k-1}\le W$. We can fix $\theta>0$ sufficiently small, independent of the indices, so that for all sufficiently far such indices at least one of the two signs satisfies
\[
       V_j(T)>(1-\theta/4)g,\qquad
            T=t-\theta g/\beta .                                      \tag{17}
\]
Indeed if the two opposite inequalities held along a subsequence, (5) would be available directly. The rest of NTA-3 through NTA-5 applies as written except for the comparison of the failure probability in the reverse estimate. That comparison only needs
\[
            1/s'+\exp(-T)=o(D/g),\qquad 1/S+\exp(-T)=o(D/g),
\]
since the success probabilities were at least constant multiples of $D/g$ and $\lambda\ge1$. This follows from $D/g\ge c/W^2$, $T\ge cW$, and $\log s',\log S\ge cN$, where $N=2^k$. All other uses there of the width require only $D/g\to0$, $D/\beta\to0$, $W=o(N)$, and the upper scale comparison $t=o(N)$. The constants used to select $\theta$ are uniform: the first-exit estimates of NTA-4 use a loss at most $3\lambda D/g$ and gain at least $c\lambda D/(\theta g)$ independent of the subsequential $\lambda$. In NTA-5 the absolute integral bound follows from the uniform fixed-disk upper bound and (8), so $C_{13}$ there is also uniform. Choose the one small $\theta$ at the outset, meeting both exit estimates, and keep it for both uses. This establishes (17).

Decrease that initial choice of $\theta$ sufficiently also for the uniform Taylor bounds below. For this index define
\[
     T_k=t-\theta g/\beta,\qquad
     R_k=t-\theta g/(2\beta),\qquad
     s_k=\exp((1-\theta/4)g),\qquad \gamma=1-\theta/8 .
\]
Here $R_k$ and $T_k$ are real log-distance thresholds. The interval $[T_k,R_k]$ is inside $[A_{k-1},A_k]$, so these intervals are disjoint up to endpoints. The widths $R_k-T_k$ are at least $c_\theta W_k$. By (4) and $G_B\le F$,
\[
                 G_B(R_k)\le (1-7\theta/16)g,\qquad
                  \log(s_k^\gamma)\ge(1-6\theta/16)g .               \tag{18}
\]
The gap is a fixed positive multiple of $2^k$. In the entry furnished by (17), the anchor reaches log size at least $s_k$ at a distance at least $\exp(-T_k)$ from the focus.

### Scales and a common lift

Suppose $A_K/K$ is unbounded and pass to a sequence on which it tends to infinity. Retain only indices
\[
 \mathcal I_K=\{k:\ \lceil 3\log_2 K\rceil\le k\le K,\
           W_{k-1}\le2W_k,\quad W_k\ge\sqrt{A_K/K}\}.
\]
Their widths sum to at least $c A_K$ for all large $K$. The indices with $W_k<W_{k-1}/2$ together cost at most half the sum of all preceding widths. The discarded short widths cost at most $K\sqrt{A_K/K}=o(A_K)$. The early indices cost $O((\log K)^2)$ by the already proved lower bound for $G_B$ just before (15). These bounds and the telescoping sum of all widths give the assertion. In particular (17)–(18) hold for every retained index eventually by the sequence assertion.

Take a fixed regular starting point in the chosen physical component with $|a_*|>2R_1$ and $0<|c_*-e|<r_0/4$ as in N158 §2, using a sufficiently large geometric cutoff. From $c_*$ run a **single** ordinary planar Brownian motion stopped on departure from $|c-e|<r_0$, and lift from that starting point while
\[
                     R_1<|a|<\exp(2^K).
\]
The disk departure is inaccessible while the lift stays in this band by N152, exactly as in N158. Up to the two height stops the lift exists almost surely, since for fixed $K$ it cannot disappear at an interior projected value by properness and the polar exceptions of local projection. Thus it reaches one height stop before disk departure. By optional stopping of $\log(|a|/R_1)$ the probability of the upper height stop is
\[
             \frac{\log(|a_*|/R_1)}{2^K-\log R_1}\ge c2^{-K}.          \tag{19}
\]
When discussing the complete base path up to disk departure use the continuous $-\log(c-e)$ from its fixed starting germ, which agrees with $\eta$ during this lift. Its right-half-plane maximum obeys
\[
                     \Pr\{\sup|\eta|>2^{2K}\}\le C2^{-2K}             \tag{20}
\]
by the same half-plane Brownian bound as in NPH-3.

For each $k\in\mathcal I_K$ choose independently of this motion and of the other indices an integer $n_k$ uniformly between $s_k/3$ and $s_k/2$. Use the scalar singular column of the sign in (17), with the logarithmic subtraction and the exact forcing term in N158 (2). Take the full annulus with outer radius $s_k^\gamma$ and the first target $B^{(k)}_{n_k}$ from N158 §2 for this column and radius. The target contains a continuum from $e$ reaching distance $\exp(-T_k)$, by the anchor size in (17). This construction uses merely that the anchor size is **at least** $\exp(s_k)$; no equality at the radius is necessary.

Outside (20), and apart from events of total probability $o(2^{-K})$, none of these target hits can occur while the lift has stayed in $R_1\le |a|\le s_k^\gamma$ from the start to that hit. For precision the first-level estimate of NTA-1 can be run with the additional cutoff $|\eta|\le 2^{2K}$ instead of $(\log s_k)^3$. In fact $2^{2K}=o(s_k)$ uniformly on the retained indices because $\log s_k\ge cK^3$. In the equation after logarithmic subtraction the forcing therefore still costs at most $\exp(O(s_k^{\gamma/2})+2^{2K})=\exp(o(s_k))$. The root bound is $\exp(O(s_k^\gamma+K))=\exp(o(s_k))$. The averaged short-clock estimate of N139 and the fourth moment estimates in N158 §3 now give an error $O(s_k^{-b_\gamma})$ with a common $b_\gamma>0$, in addition to the **one** event (20). The disk-clock large deviation cost is also a fixed negative power of $s_k$. The comparison constants for the two signs are uniform, and $\sum_{k\in\mathcal I_K} O(s_k^{-b_\gamma})=o(2^{-K})$. This estimate is applied on the original Brownian law, including the random choices of levels. No estimate conditional on the rare event (19) has been presumed.

On a path reaching the upper stop in (19), subject to (20) being absent, $\Re\eta$ must cross each $R_k$ before $|a|$ reaches $s_k^\gamma$. Indeed for $\Re\eta\le R_k$ the definition of $G_B$ and (20) give
\[
          \log |a|\le G_B(R_k)+O(\log K)<\log(s_k^\gamma).
\]
Here an initial compact range of $\Re\eta$ contributes only a fixed bound by N152, and the penalty $\log|B(\eta)|$ costs $O(\log K)$. The last inequality is (18). Thus, outside the discarded events, the path of $c$ crosses every annular range of log radii $[T_k,R_k]$ **before** hitting the respective target.

### Joint price of the crossings

Condition now only on the independent target choices. Within each annular range a crossing to the smaller radius before meeting its continuum has probability at most $C\exp(-b_1(R_k-T_k))$, uniformly from the outer circle. This is the successive annulus winding bound of N143 §3. One may see it by selecting a fixed number of logarithmic units per trial and using a Brownian circuit in the next annulus that separates its two boundary circles. A connected continuum joining $e$ to the required outer distance must intersect such a circuit. Each trial has a fixed positive probability by scaling and the intervening disk hitting estimates. The bound permits arbitrary outward excursions between the trials. The crossing ranges for distinct indices are ordered and disjoint. Use the strong Markov property at the first entry to the outer circle of each successive range. Requiring the full prehistory to avoid its corresponding target can only lower the upper bound obtained by checking just this crossing. Thus the probability of all required crossings is at most
\[
       C^{|\mathcal I_K|}\exp\left(-b_1\sum_{k\in\mathcal I_K}
                                      (R_k-T_k)\right)
                \le \exp(O(K)-c_\theta' A_K)=o(2^{-K}).
\]
This remains true on averaging over the targets. It contradicts (19) after (20) and the summed first-level errors. Hence $A_K=O(K)$.

Inverting the dyadic levels gives $G_B(t)\ge\exp(bt)$ for some positive constant. Estimate (15) gives the same form for both $V_j$, with a possibly smaller $b$. To return to $G$ via (2), choose $b'>0$ so small that $V_+(t/2)>\exp(b't)$ eventually and $C_{1/2}b'<1/2$. At the first crossing of $\exp(b't)$ below $t/2$, (2) with $\gamma=1/2$ gives $G(t)\ge\tfrac12\exp(b't)-O(t)$ by monotonicity. This proves (16).

## NTA-7. What prevents the same argument from closing the fast regime

A bounded sequence of dyadic inverse widths, or even widths tending to zero with divergent sum, is consistent with (16). In such a regime the error scale in (4) can be as large as the full logarithmic height. The gradient cost $D/\beta$ in NTA-3 no longer tends to zero, the smaller-height starting deficit can absorb the whole cost of reaching the lower cut, and the annular counting loss $\exp(O(D))$ need not be subexponential in $\log s$. In particular, increasing the number of translated windows without restoring the weight control and the existence of roots at those windows is not a remedy.

For a simple check on the local envelope issue, an illustrative positive-part log height on a right half-plane is
\[
 U_0(t+i v)=
 \begin{cases}
   \exp(\alpha t)\cos(\alpha v),& |v|<\pi/(2\alpha),\\
   0,&\text{otherwise},
 \end{cases}
 \qquad\alpha>1.
\]
It is subharmonic by the sign of the boundary normal derivatives of its positive harmonic piece. It has compact vertical support on every finite strip, is the positive part on its selected strip of the log modulus of $\exp(\exp(\alpha\eta))$, and has convex circular maximum $\exp(\alpha t)$. The scaled phase windows around the maximum have the expected local exponential shape. But the translate at $2\pi i$ lives outside the support, even though the height is arbitrarily large at the original maximum. This is **only** a check on the proposed use of subharmonicity and local phase concentration. It has no supplied pair of physical fields or closed walls.

A second unfinished possibility was to stop the two characteristic variables at singular targets constructed from their own complete profiles. When the opposite variable is also near a missing point, the uniform annulus in the first-level estimate of N158 is no longer available. There are two issues: independent singular data on the other characteristic, and the moving diagonal in the weighted mixed equation. A bound for one anchor on a stopped path is not automatically a bound on all intervening paths of the other coordinate. The mesoscopic estimates proved here avoided that step by using the full large-variable annulus and one fixed cusp intersection throughout.

The physical marked continuation and the real-radiation arguments enter through the dependencies of NMQ, NPH, N156 and N158. At the core of NTA-4 and NTA-5 the true prescribed planes supply the comparison between log growth of two different heights at the same opposite point and the nontrivial lower test for (14). An entire supplemental incident field need not obey the compact sine-layer bounds there. The geometric lower-bound argument is not a contradiction to the mixed examples.

**INCOMPLETE — OPEN.** This branch excludes a further class of growth behavior, not the full isolated-pair possibility or the nested problem. No independent checking of these partial arguments was requested.
