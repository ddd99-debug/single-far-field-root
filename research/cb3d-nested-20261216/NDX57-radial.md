# NDX57-02. A compressed quadratic radial crossing cannot use finitely many fixed separated leading frequencies

NDX57-01 shows why the triangular comparison in N470 cannot in general be run with the low diameter alone. Here the genuine angular geometry rules out its mechanism and a wider family. The result concerns leading terms on the actual high crossing, with no assumption that zeros of a surrogate are roots of the physical problem.

Use NNT42, NLS45-09, NHQ46-01 and the actual radial accesses of N468. Suppose there are $n\to\infty$, $\delta>0$, angles $\xi_n$, and intervals in $\delta n\le s\le n$ with
\[
 \begin{split}
 X(s)&=\xi_n\exp(-e^{-s}),\qquad x(s)=\psi(X(s)),\\
 \operatorname{diam}x(\text{interval})&=o(1),\\
 r n^2\le |v(s)|&\le R n^2,\qquad
        \operatorname{osc}_{\text{interval}}\Im v\ge r n^2
 \end{split}                                                        \tag{1}
\]
for some $0<r<R$, where $v(s)$ is a true high root. For instance a quadratic escape with a small low diameter on every late macroscopic interval supplies such a crossing by the quadratic bound at an earlier depth. The coordinates are $x=\rho+iz$, $v=-\rho+iz$.

Then neither of the true signed nonplane entries, continued with the zero determination, admits the following leading description on this crossing and its fixed small complex parameter disks. Let $m$ be fixed, $a_j,b_j$ be fixed complex frequencies, the $a_j$ pairwise distinct and the $b_j$ pairwise distinct, and $C_{j,n}$ arbitrary complex coefficients, not all zero. Define
\[
        B(s)=\max_j |C_{j,n}\exp(n a_j x(s)+ b_j v(s)/n)|.
\]
The excluded description is
\[
 G(x(s),v(s))=\sum_{j=1}^m C_{j,n}\exp(n a_j x(s)+b_j v(s)/n)
                                                   +o(B(s)).        \tag{2}
\]
The error is uniform over disks $|s-s_0|\le\epsilon$ about real points of the interval, with any fixed sufficiently small $\epsilon>0$. It suffices to have (2) near the real points of large angular speed selected in §2. What matters is the estimate relative to the largest individual term, even if the terms cancel exactly to leading order. The assertion in particular excludes the family (2)–(4) in NDX57-01 as a leading description of such a true radial crossing. It also applies to fixed parameters with $a_j b_j=h^2$.

## 1. Real angular bounds

The high position is simple by NLS45-09. Uniformly on fixed small disks in $s$ the trace of all active positions has bounded real part of size $O(n)$ by NHQ46-01. Its derivative is $O(n)$ by the harmonic interior estimate. The trace differs from the high position at the real center by $O(\sqrt n)$ by NLS45-09. On a slightly larger disk the trace consequently remains of modulus at least $r n^2/2$ for large $n$, so there is still a single high position, which varies holomorphically and has
\[
        |\Re v|\le C n,\qquad
       |v(s_0+u)-v(s_0)|\le C n|u|,\qquad |u|\le\epsilon .          \tag{3}
\]
The selected physical equality $G=-\sqrt{v-x}\,e^{h(x+v)}$ holds on these disks by continuation, with $h$ either fixed sign of $k/2$. The short radial parameter chart for $x$ is univalent on the strip $|\Im s|<\pi/2$ restricted to sufficiently large real part, since the two exponential maps are injective there, and $\psi$ is univalent. Write $d(s_0)=|x'(s_0)|$. By the unit disk distortion estimates the displacement on $|u|\le\epsilon$ is at most $C d(s_0)$, and every sufficiently small fixed concentric disk has image containing a disk of radius $c_\epsilon d(s_0)$ about $x(s_0)$. Uniformly here $d(s_0)=o(1)$ by bounded image and finite area, or by (1) and one-sided distortion. Strip radial speeds are used only in these chart estimates.

## 2. Many large angular speeds outside finitely many exceptional levels

Pass to a subsequence omitting fixed zero coefficients if necessary. Let $\tau(s)=\Im v(s)/n^2$ on the real interval. For each pair $j,k$ with $\Im (b_j-b_k)\ne0$, exclude the values of $\tau$ at which the following equality can hold to within some fixed additive constant $C_0>0$:
\[
 \log|C_{j,n}/C_{k,n}|+n\Re((a_j-a_k)x)
     -n\Im(b_j-b_k)\tau+\Re(b_j-b_k)\Re v/n=0 .                    \tag{4}
\]
Here allow $x$ anywhere in a disk containing the real low path with radius equal to its diameter plus $\sup_{s_0} C d(s_0)$ for the constant in §1, and allow $|\Re v|\le Cn$. By (1) all the excluded $\tau$ lie in a finite union of intervals of total length $o(1)$. Enlarge that union by an additional $C/n$ at each end of each interval, sufficient for the $\Im v/n^2$ changes on the complex parameter disks in (3). Choose $C_0>\log(4m)$.

The real interval maps onto a real $\tau$ interval of length at least $r$, and $|\tau'|\le C/n$. The integral of $|\tau'|$ on the preimage of the nonexcluded levels is at least $r-o(1)$, by integrating a primitive of their indicator between a maximum and a minimum. The portion where $|\tau'|<r/(4n)$ contributes at most $r/4$. Thus after discarding bounded end intervals there is a set of real parameters of length at least $c n$ with
\[
                 |v'(s_0)|\ge (r/4)n
\]
and nonexcluded $\tau(s_0)$. Select at least $c' n$ points separated by a fixed multiple of $\epsilon$ by a greedy choice.

## 3. A nonzero normalized high slope forces modal cancellations throughout a disk

At any selected point the holomorphic functions
\[
          V_n(u)=(v(s_0+u)-v(s_0))/n
\]
are uniformly bounded, vanish at zero and have derivatives of modulus at least $r/4$ there. On $|u|\le\epsilon/2$ the real part of $h V_n$ reaches at least a fixed positive constant, by compactness and the open mapping theorem. Throughout the disk the log change of $B$ is $o(n)$ by (3) and $d(s_0)=o(1)$. From the true zero and (2), $|P|\le(m+o(1))B$ there. Evaluating this first at a point of positive real increase, then using the upper Lipschitz bound for $V_n$ near zero, proves
\[
                   |P(s_0+u)|\le e^{-c n} B(s_0+u)
                        \quad (|u|\le\epsilon_1)                    \tag{5}
\]
for uniform $c,\epsilon_1>0$. The bounded change of the square-root logarithmic modulus and bounded low position have been included. The genuine coefficient-one incident is used in passing from (3) to (5).

Everywhere on this smaller disk at least two terms in (2) have magnitudes within a factor $4m$ of the maximum, since otherwise their sum cannot satisfy (5) with the stated relative error. At each point such a pair obeys (4) to within $C_0$ there. By the choice of the level it must satisfy $\Im(b_j-b_k)=0$. Since $\Re v/n$ is bounded, this places $x(s_0+u)$ in the union of **the same finitely many strips** for every selected disk,
\[
       \left|\Re((a_j-a_k)x)+n^{-1}\log|C_{j,n}/C_{k,n}|\right|
                                                        \le C/n.    \tag{6}
\]
These are genuine strips of widths $O(1/n)$ by the frequency separation.

Moreover $n d(s_0)\ge c_1>0$. Otherwise choose centers with $n d(s_0)\to0$, take a nonconstant limit $V_*$ of $V_n$ and divide the terms at the center by $B(s_0)$, extracting limits $c_j$ of these normalized coefficients, some of modulus one. On $|u|<\epsilon_1$ one then has $n(x(s_0+u)-x(s_0))=o(1)$ and $B(s_0+u)/B(s_0)=O(1)$. Hence (2), (5) give the identity
\[
                         \sum_j c_j e^{b_j V_*(u)}=0 .
\]
It is impossible by the open mapping theorem and the Vandermonde determinant for distinct $b_j$.

## 4. The area contradiction

The selected angular disks of radius $\epsilon_1$ can be taken disjoint. By §1 their pairwise disjoint physical images have total area at least $c_2 n/n^2=c_2/n$. Yet by (6) they all lie in finitely many strips of width $O(1/n)$ inside one disk of radius $o(1)$. The available area there is $o(1/n)$, a contradiction.

This argument uses no estimate on the length inside the shrinking disk. It explains an actual missing feature of NDX57-01: that spiral cannot occur at bounded radial angular cost on each of its repeated windings. The result does not provide (2) for arbitrary genuine fields. In particular a continuous spectral superposition, adjacent frequencies merging with $n$, or a remainder large on the scale of the individual terms may evade this mechanism.
