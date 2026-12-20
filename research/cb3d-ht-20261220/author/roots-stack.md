# Superpolynomial growth at every supporting point of an exact half-turn match

## 1. Quantifiers and dependency

Use the actual three-dimensional sound-soft experiment in [pressure-back-amplitude.md](pressure-back-amplitude.md), §1. Thus the materials, whole smooth boundaries and own exteriors satisfy all original connectedness conditions, the materials are positive radial graphs about one point of an axis parallel to the prescribed unit direction $d$, and $B=\mathscr R A$ for the half-turn about this axis. The zero set of the difference of radii is regular. The sole incident wave is the coefficient-one plane $e^{ikd\cdot x}$ with $k>0$ prescribed, and the full complex far fields of the Sommerfeld scattered waves are equal. Use the dimensionless coordinates with plane $p=e^{iz}$, $d=e_3$, the normalized maximum radial gap $W$ and $R=1/(1-\pi^2/W^2)$. A match has $W>\pi$ by (P3)–(P4). All statements about large $R$ are for matches, hence $W\le4$ for the range of interest.

Fix $0<\eta<1/20$, $\sigma=\eta/10$ and any fixed $P_0\ge1$. Take $c\in[-.4,.4]$ and **any** maximizing eligible point $x_*=S\omega_0$ of §2 of the cited amplitude argument, with
\[
   H=R^{1/2-\sigma},\quad D_0=R^{1/2-3\sigma},\qquad
   \mathcal H(x)=(c|x|-x_3)_+e^{-|\omega+e_3|},\qquad
   H_*=\mathcal H(x_*)\ge 5c_0R .
\]
All powers written as decimals have their exact rational values. We prove that for sufficiently large $R$, uniformly in these choices of $c$ and maximizer,
\[
       \boxed{\ \exists\,D\in\{A,B\},\ \exists\,x\in G_D:\quad
                    |U_D(x)|>(R+|x-x_*|)^{P_0}.\ }                 \tag{Q1}
\]
Thus the entire polynomial-growth alternative (Y1) is excluded. No growth of the housing radius is ruled out in advance. An unconditional consequence is
\[
          \sup_{y\in\mathbb R^3}
                \|U_A\|_{L^2(B_1(y)\cap G_A)}\ \ge c'_{P_0} R^{P_0}
                                                                    \tag{Q2}
\]
for every fixed power. This follows by symmetry and the unit-ball mean inequality for the squared modulus of the zero-extended Dirichlet solution lifted by an exponential in one extra variable, as in §7 of the amplitude argument. For physical units the radius is $1/k$ and the integral in the squared norm is multiplied by $k^3$.

The mathematical dependencies here are (Y3)–(Y10), including the near-full disk in §2.2, and the first assertion of (Y2) proved in §§5–6. In particular we need that under (Y1) the **radial derivative** at the winning angle satisfies $0<c-(\omega_0)_3<R^{-1/2+\eta}$. We do not use the asserted near-support amplitude in (Y2), the continuum of supporting heights, or any upper bound on total volume. The argument below tests successively many different actual interior portions of a single radial cone.

## 2. A common illuminated cone at separated depths

Suppose instead that the two true fields obey (Y1), for a sequence $R\to\infty$. Write $O=A\cup B$, $b_*=\max(a,b)$ and $a_*=\min(a,b)$ for the two radial orders. The fields $w^\#$, $F^s$ and the upper pressure $\beta$ are those of (Y3), with the two actual rooms extended by zero. In particular $F^s=-p$ throughout $O$, and $w^\#$ is supported on the single open interval $a_*<r<b_*$ on each ray (and may vanish at further points).

By §2.2 of the amplitude argument there is a fixed choice of $\xi=\omega_c$ with $S|\xi-\omega_0|\le C H$ and a disk of physical angular radius $c'D_0$ about $\xi$ at $S$ missing $\{b_*\ge S\}$ on a fraction smaller than every fixed inverse power of $R$. Throughout, rapid means $O_n(R^{-n})$ for every fixed $n$ with uniform constants as in that argument. Put $m=\lfloor R^{.20}\rfloor$ and
\[
                s_j=S-j A H,\qquad x_j=s_j\xi
                                      \quad(1\le j\le m),           \tag{Q3}
\]
where $A\ge10$ is a large fixed separation factor to be chosen. Since $S\ge c_0R$, uniformly $s_j/S=1-o(1)$. The Lipschitz bound on $\mathcal H$ and the first part of (Y2) give
\[
  |\mathcal H(S\xi)-H_*|\le C H,\qquad
  0\le\mathcal H(\xi)\le C R^{-1/2+\eta}.
\]
Indeed $|\xi-\omega_0|\le C H/S$ and $e^{-|\xi+e_3|}\le1$. Therefore
\[
            \mathcal H(x_j)\ge H_*-C_0 H,\qquad
            |x_j-x_*|\le C R^2 .                                   \tag{Q4}
\]
The extra loss in units of $H$ is at most $C A R^{.20-1/2+\eta}=o(1)$. Thus $C_0$ is fixed **before** taking $A$ large, with only the threshold for $R$ changing. All centers have positive height.

Use (Y10) with $m$ there equal to three, $P$ the identity, $\lambda=-e_3$, $T=D_0$ and a nonnegative fixed smooth unit-integral bump $\chi$ supported in a sufficiently small ball about zero. This obeys (Y9); also $R^{.46}\le D_0\le H$ and the $B$ in that formula is $H$. The sample balls about $x_j$ are at radii below $S$ and project into the same previously chosen disk at $S$ by $s_j/S=1-o(1)$. Hence each lies in $O$ up to a rapid volume fraction by polar integration over radial length at most $C D_0$. The bound (Y1) costs only a fixed polynomial there. It follows that
\[
     \int D_0^{-3}\chi(t/D_0)e^{-it_3} F^s(x_j+t)\,dt
                          =-e^{i(x_j)_3}+O(R^{-\infty}).
\]
Consequently for the exact sampled kernel in (Y10),
\[
         \int_{|x'-x_j|\le C_3 H} |K_j(x')|\,d|\beta|(x')\ge 1/2
                           \quad \text{for every } j .              \tag{Q5}
\]
Here $C_3$ is fixed from (Q4) before the separation factor $A$. Also $\sup|K_j|\le C/D_0$ by scaling the integral of $|x|^{-1}$ against the three-dimensional bump. No derivative or variation in the sampling index is assumed.

## 3. Each sample requires a large angular section of the real room

We claim there exists $r_j$ with $|r_j-s_j|\le(C_3+4)H$ for which
\[
  \left|\left\{\omega:\ a_*(\omega)<r_j<b_*(\omega),\
                |r_j\omega-x_j|<(C_3+4)H\right\}\right|_{r_j}
                          \ge R^{1-4\sigma}.                       \tag{Q6}
\]
The notation on the left is surface area in the metric of the sphere of radius $r_j$. An arbitrary fixed positive small coefficient on the right also suffices. To see this, suppose all the sections, or almost all, in this ball have smaller area. For a zero-extended $H^1$ function $v$ supported on such a section the metric inequality
\[
                \int |v|^2 \le C R^{1-4\sigma}
                                    \int |\nabla_{\rm sphere} v|^2   \tag{Q7}
\]
holds. The containing disk has radius $O(H)=o(r_j)$, or $o(r)$ at any tested slice $r$. A uniformly comparable planar chart and a zero extension to the plane therefore suffice. For compactly supported functions on the plane, the two one-dimensional fundamental theorem inequalities along coordinate lines, multiplied and integrated, give $\|v\|_2^2\le\|\partial_1 v\|_1\|\partial_2 v\|_1$. The derivatives vanish almost everywhere off the section, and Cauchy–Schwarz yields (Q7). Approximation gives the line inequalities for compactly supported $H^1$ functions. We will only use functions compactly supported well inside the chart.

For $V=r w^\#$ use the actual room energy identity with a cutoff $\zeta$ compactly supported in the ball,
\[
 \int\big(|(\zeta V)_r|^2-(1-1/R)|\zeta V|^2+
                        r^{-2}|\nabla_\omega(\zeta V)|^2\big)\,dr\,d\omega
      =\int (R^{-1}\zeta^2+|\nabla_x\zeta|^2)|V|^2\,dr\,d\omega .
\]
The radial difference is nonnegative after integration by the interval inequality, including when a cutoff does not itself cover the whole interval. On each sphere (Q7) applies to $\zeta V$ for almost every $r$, since the product is supported in the intersection used in (Q6) at that slice. Absorb the $R^{-1}$ term and take nested cutoffs, each equal to one on the next ball, from radius $(C_3+3)H$ down to $(C_3+1)H$ in any fixed number $n$ of steps. The squared mass contracts at each step by
\[
                   C_n R^{1-4\sigma}/H^2=C_n R^{-2\sigma}.
\]
The initial mass is polynomial in $R$ by (Y1) and (Q4), with exponent independent of $n$. Thus the norm in the last ball is rapid. By (Y3)–(Y4), covering the ball in (Q5) by polynomially many unit balls, its entire pressure variation is rapid. This contradicts (Q5). It proves (Q6) uniformly at the selected samples, including cases where the room is highly disconnected and without any regularity bound on its angular sections.

## 4. The area contradiction

Fix $A>4(C_3+4)+10$. The radii supplied by (Q6) are pairwise separated by more than $4$ when $R$ is large. Hence the angular sets in (Q6) are pairwise disjoint: one direction cannot meet the same single interval of length $\le W\le4$ at two such radii. This concerns the sum of the two labels, not only a single component.

Measure all these sets on the sphere of radius $S$. Each still has area at least $\tfrac12 R^{1-4\sigma}$ because every radius in use has ratio to $S$ tending uniformly to one. All sets lie in the **same** angular disk of physical radius $C H$ at $S$ centered at $\xi$. Indeed
\[
           r_j|\omega-\xi|
               \le |r_j\omega-x_j|+|r_j-s_j|\le 2(C_3+4)H .
\]
Their disjointness requires
\[
              \lfloor R^{.20}\rfloor R^{1-4\sigma}
                                 \le C H^2 = C R^{1-2\sigma}.
\]
This is impossible since $.20>2\sigma$. It proves (Q1) and hence (Q2).

The missing angular fraction can be the same on every sample because the material fills inward along each ray. The pressure requirement is imposed separately at every sample by the prescribed plane and outgoing field. A generic family of unforced shell modes would not give (Q5). The result does not show that the required large fields are impossible at unbounded scale and does not decide the full half-turn problem.
