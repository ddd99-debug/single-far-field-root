# Testing latitude continuation after the exact Hardy correction

**Later comparison.** [The twisted fold test](fold.md) rules out every true double-wall completion retaining the two equatorial rows (30), irrespective of the high-order corrections. It leaves calculations on outgoing fields without the two complete walls and conclusions with weaker hypotheses distinct.

This calculation uses the notation in roots-hardy.md and (B1) of roots.md. Put $\mathcal N=1+\|c\|$ for the full norm at $r_c=R/3$, including any monopole. The problem is extension of the **same** two equatorial sheets. Every normalized latitude $t=u_Z$ is fixed as a set by the half-turn. Two continuous radial graphs exchanged by that turn must meet on every latitude. At a meeting of regular sheets the radial derivative vanishes. More generally, if the equal-graph set has empty interior, subtracting the two zero values, dividing by their gap off that set, and passing to the limit also gives this derivative.

## 1. Even the fourth-order real compatibility can fail

For (H1) permit the replacement
\[
              W_1=-2\epsilon\beta C S+\lambda_* C^3 S .
\]
This is paid for by exactly the same infinite angular inverse. Near $\theta=\pi/2$ consider a hypothetical smooth real merger. It is a graph over $t$ since the equatorial gap has simple derivative in $\theta$. Write $Y=s-1$. At a merger $U=U_s=U_\theta=0$. Using (H7) and (H1), the equations $U_s=U_\theta=0$ imply
\[
           Y=t^2+O(t^3),\qquad
           C=-\frac{\beta}{\epsilon}t+j_2 t^2+O(t^3)
\]
for a real $j_2$. Indeed the first derivatives give $Y'(0)=0$, $C'(0)=-\beta/\epsilon$, and the $t^2$ coefficient in $U_s$ is $2[Y]_{t^2}-2$. The resulting fourth coefficient of the real part of $U$ on this curve must vanish. It is
\[
   K-\epsilon^2 j_2^2,\qquad
   K=-\frac{\beta^4}{\epsilon^2}-\frac43+\epsilon^2+
     \frac{R^2\beta^2}{3}
       +\lambda_*\frac{\beta}{\epsilon}
                          \left(1-\frac{\beta^2}{\epsilon^2}\right).    \tag{L1}
\]
To verify the calculation put $L_0=s^2\partial_{ss}+\partial_{\theta\theta}+R^2/s^2$. Through total degree four in $Y,C,t$, (H7) yields
\[
 P+tW_1-\tfrac12t^2 L_0P-\tfrac16t^3(L_0-2)W_1
           +\tfrac1{24}t^4\big[(L_0-6)L_0P-2\partial_{\theta\theta}P\big].
\]
The $i\sigma P^2$ term in $U_t$ starts contributing in total degree five. The stated divisibility of the other remainders puts them above degree four as well. For evaluation use
\[
 \begin{split}
 L_0P &=2s^2+2\epsilon^2(2C^2-1)+R^2P/s^2,\\
 (L_0-2)W_1&=\big[-2\epsilon\beta(R^2-6)+6\lambda_*\big]C
                                        +O(|CY|+|C|^3),\\
 [(L_0-6)L_0P-2\partial_{\theta\theta}P]_{Y=C=0}
          &=-8+24\epsilon^2+4R^2\beta^2 .
 \end{split}
\]
Substitution, grouping the leading $-(\epsilon C+\beta t)^2$ together, gives (L1). Thus for $\lambda_*=0$ and sufficiently small $\epsilon$, **no** choice of the high-order errors in (H1) gives a smooth real merging pair, even for $\sigma=0$ and irrespective of all wall extensions away from this point.

This fourth coefficient alone is adjustable. Take $j_2=0$ and solve $K=0$ for $\lambda_*$, which is $O(\epsilon)$ as $\epsilon\to0$. This clears the displayed scalar test only. The next proof applies also after that change, and allows all remaining angular modes, derivatives and higher-order remainders to vary.

## 2. A norm cost on every fixed rescaled latitude interval

**Proposition.** Fix any $T>0$. At the equator suppose
\[
 \begin{split}
 U(s,\theta,0)&=P+P^4 E_0,\\
 U_t(s,\theta,0)&=\epsilon B_\epsilon(\theta)
                         +i\sigma P^2+P^3 E_1,                    \tag{L2}
 \end{split}
\]
where $|\sigma|\le1$ and $B_\epsilon$ is any $\pi$-periodic profile bounded by a fixed constant on a fixed complex angular strip. Holomorphy on that strip is required. We impose only local analytic divisibility near the two graphs and their merger, without a uniform bound on the $E_j$. If two smooth real radial graphs on $0\le t\le T\epsilon$ are exchanged by the half-turn, coincide on a set with empty interior, are zero sheets of this field, and start at the pair $1\pm\epsilon C$ in $s$, then for sufficiently small $\epsilon>0$,
\[
                            \mathcal N\ge c_T \epsilon^{-5}.       \tag{L3}
\]
The positive constant depends on the fixed profile bounds and strip, $T$, and the fixed radii. This applies to (H1), also with the fourth-order repair above. It requires no uniform geometric derivative or choice of vortex structure on the latitude band.

### Proof

The fixed-radius analyticity from (B1) gives bounds $C\mathcal N$ for $U$ and its fixed derivatives on a product neighborhood of $s=1$, $t=0$, $\theta$ real. For real $\theta$ the quotients $E_j$ are analytic on a fixed small $s$ disk by removable singularities. On its boundary the divisors in (L2) have a uniform lower bound for small $\epsilon$. Hence $E_j$ are bounded by $C\mathcal N$ on the disk. All fixed angular derivatives needed below have the same type of bound on a smaller disk. Indeed the Cauchy integral in $s$ of each quotient on the outer circle continues it there for real $\theta$ and is holomorphic in a uniform small complex angular strip with the same bound. This argument does not assume a uniform neighborhood in the initial divisibility condition.

For bounded complex $y,\tau$, uniformly in real $\theta$,
\[
 \epsilon^{-2} U(1+\epsilon y,\theta,\epsilon\tau)=
 y^2-C^2+B_\epsilon(\theta)\tau-\tau^2+
                         O\big(\epsilon+\mathcal N\epsilon^5\big).
                                                                     \tag{L4}
\]
Here are details tracking the derivatives on the entire band. In the Taylor polynomial through total degree six in $Y,t$, consider the initial error terms $P^4 E_0$ and $tP^3 E_1$. Their coefficients of $Y^i t^j$ in rows $j=0,1$ are $O(\mathcal N\epsilon^{7-i-j})$ for $i+j\le6$, as are their fixed angular derivatives, by the displayed powers of $P$. Equation (H7), solved for $U_{tt}$, preserves these estimates inductively. Indeed a coefficient in row $j+2$ uses coefficients in rows at most $j+1$, of total degree at most $i+j+2$, with finitely many angular derivatives. All its operator coefficients are analytic independently of $\epsilon$ near the base. Hence the propagated errors contribute at most $O(\mathcal N\epsilon^7)$ before rescaling. The order-seven Taylor remainder of the actual field is bounded by the same quantity. In the remaining Taylor data, $i\sigma P^2$ in row one contributes $O(\epsilon^5)$ before rescaling by the same order count. The bounded low terms give $Y^2-\epsilon^2 C^2+t\epsilon B_\epsilon$ and the coefficient $-1+O(\epsilon^2)$ of $t^2$ by (H7), with all terms of total degree at least three bounded coefficientwise. This proves (L4).

Suppose (L3) failed, and take a sequence $\epsilon\to0$ with $\mathcal N\epsilon^5\to0$ and the stated real sheets. Pass to a subsequence with $B_\epsilon$ uniformly convergent on a smaller strip to a holomorphic $\pi$-periodic $B$. On a circle $|y|=Y_0$ large enough in terms of $T$ and the profile bound, (L4) and Rouché count exactly two roots for every $0\le\tau\le T$, all $\theta$. The moving real graphs remain inside this circle by continuity. At meetings the roots are counted with multiplicity at least two by the initial observation on the derivative, including by one-sided limits if needed. The limiting squared half-gap of the roots is therefore
\[
                          D(\theta,\tau)=C^2-B(\theta)\tau+\tau^2 .
\]
For example the midpoint and squared half-gap converge uniformly by the contour power sums, with derivative convergence from (L4) on a slightly larger disk. In particular $D$ is real nonnegative on the full real rectangle, and for each $\tau\in(0,T)$ it vanishes somewhere in $\theta$ by half-turn exchange and compactness of the angular circle.

At any such interior zero, $\partial_\tau D=0$ by nonnegativity. Consequently $B(\theta)=2\tau$ and $\cos^2\theta=\tau^2$. Taking infinitely many distinct $\tau$ in $(0,\min(T,1))$ gives infinitely many angular zeros of
\[
                            B(\theta)^2-4\cos^2\theta .
\]
Analyticity forces this function to vanish identically on the connected strip. The factorization then forces $B=2\cos\theta$ or $B=-2\cos\theta$ identically, both impossible for a $\pi$-periodic profile. This proves (L3).

The argument applies to arbitrarily small fixed $T$, without waiting for the two limiting roots to separate at a distant latitude. The explicit Hardy family with $L$ fixed and $\epsilon$ small has uniformly bounded $\mathcal N$ by its actual inverse estimates, so this construction fails the continuation test even if the cap of the chosen trial walls is discarded.

## 3. What remains if the transverse Hardy data are entirely freed

There is a weaker cost on a slightly longer interval even without (L2). Keep the same equatorial root locations and suppose only that
\[
                    |U_{ss}(1,\theta,0)|\ge\nu>0
\]
uniformly on the equator. For each fixed $T>1$, a real radial pair as in the proposition on $0\le t\le T\epsilon$ requires
\[
                          \mathcal N\ge c_{T,\nu}\epsilon^{-1/7}.   \tag{L5}
\]
There are no fixed angular profiles or derivative data in this estimate. It does not impose that nondegeneracy on an arbitrary CB pair.

Indeed suppose $\epsilon\mathcal N^7\to0$. The equatorial row factors as $U=P A$ there, with $A$ and each fixed derivative bounded by $C\mathcal N$ on a common smaller complex neighborhood. For every real angle the two zeros give divisibility in $s$ away from their coincidence. At coincidence the derivative also vanishes, by continuity of the divided difference. Cauchy integration of $U/P$ on a small fixed outer circle then proves the factorization and bounds also in a complex strip, as in the proof of (L4). Since $U_{ss}(1,\theta,0)=2A(1,\theta)-\epsilon^2 C^2 A_{ss}(1,\theta)$, we have $|A(1,\theta)|\ge\nu/4$ for all real $\theta$ along this sequence. Choose a small fixed $a>0$ depending on the norm bounds and on $\nu$. On $|s-1|\le a/\mathcal N$, $|\Im\theta|\le a/\mathcal N$ we have $|A|\ge\nu/8$. On the radial circle the product has modulus bounded below by $c\mathcal N^{-2}$ for sufficiently small $\epsilon$ along the sequence. Thus (B1), the first latitude derivative bound $C\mathcal N$ and Rouché give a uniform two-root contour on the same angular strip for $|t|\le a'/\mathcal N^3$ for sufficiently small fixed $a'>0$.

Write the midpoint and squared half-gap as $m,g$ in the $s$ coordinate. On this polydomain $|m-1|\le a/\mathcal N$ and $|g|\le a^2/\mathcal N^2$. They are analytic by the contour formulas. On a smaller polydomain Cauchy bounds give
\[
  |m_t|\lesssim\mathcal N^2,\qquad
  |g_{t\theta\theta}|\lesssim\mathcal N^3,\qquad
  |g_{ttt}|\lesssim\mathcal N^7.
\]
Choose $1<T'<T$ and a meeting angle $\theta_*$ at $t_*=T'\epsilon$, inside that smaller polydomain. The two real branches remain the selected pair by continuity and counting, so at this meeting $g=g_t=g_\theta=0$. There $m=1+o(1)$ by the derivative bound and $m(0)=1$ on the equator, and $g_{\theta\theta}=o(1)$ by the bound and $g(\theta,0)=\epsilon^2 C^2$. The local factorization
\[
                      U=A_*[(s-m)^2-g]
\]
has $A_*\ne0$ at the meeting by multiplicity exactly two. Equation (H7) at that point now gives
\[
  0=2m^2+(1-t_*^2)(2m_t^2-g_{tt})
                       +(1-t_*^2)^{-1}(2m_\theta^2-g_{\theta\theta}).
\]
The derivatives of $m$ here are real, hence $g_{tt}\ge 2-o(1)$. Taylor expansion at the fixed angle $\theta_*$ from $t_*$ back to zero yields
\[
      \epsilon^2\ge g(\theta_*,0)\ge (1-o(1))(T')^2\epsilon^2
                                      - O(\mathcal N^7\epsilon^3),
\]
a contradiction. This proves (L5).

Both costs concern a specified family of nearly merging roots in an entire equatorial set. They allow large data at the inner sphere, a degenerate equatorial coefficient, a different placement of the two graphs, or the absence of such a source sphere. There is no independent upper bound here on the size of all physically admissible corrections at that sphere.
