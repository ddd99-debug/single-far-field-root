# The radial factor in the physical tensor bound

## RG1. A choice of the actual angular coefficient

Use RC and OM on the MV2 initial sequence, with PR and without the optional high-index end. We can and do require that on each open interval between consecutive zeros of
$$
          \omega(\sigma)=\Im(\bar G G'),\qquad \sigma=b\theta ,
$$
the function $|\omega|$ first increases strictly with positive derivative and then decreases strictly with negative derivative, with just one critical point. All the zeros of $\omega$ are simple. We check the simultaneous selection since two simple zeros alone would not imply the stated derivative signs.

In U2 use the two radius-twelve ends. First choose the separation large enough for U2 and PR3, and the product data and the local arc bump in U2. The normalized coefficient of F1, F3 before the seam corrections is as close to $(1,\cos\theta)$ as desired in $C^3_\theta$. Indeed (F.3) has error $O(b)$ in that norm for the disconnected exterior, by the background constant and linear terms with nonzero determinant in U2, and tube width is then taken sufficiently small at fixed $b$. The local inverse used after applying $T_b$ is uniformly bounded by F3 with this choice, as spelled out in U2. The $O(b)$ initial errors in the finite solve can thus be made small enough for any prescribed small tolerance on these three angular derivatives of the exterior coefficient. More explicitly in M3 the cost in any required finite low norm is at most $C N^L E_*$ at each step, with its sum as small as desired by taking the starting bandwidth large and the uniform W3 threshold before the final choice of $b$ and the tube radius, and the coefficient through these derivatives is continuous with uniform local bound under those changes by F1, F3 and the finite extraction E. For the following grades impose any summable list of additional tolerances on this finite set of derivatives by N5. PR3 uses the same ordering of small central scale followed by tube width and the same central corrections. For FA2 the exterior coefficient, in the now fixed normalization, can again be kept arbitrarily close by choosing the finite starting grade and approximation accuracy and protecting this finite list during the transfer. This uses the finite continuity in AS2 with the tolerance choices of AS4 and FA2, just as for preserving the strict PR margin.

The normalized coefficient is a **constant real nonsingular** transformation of the physical pair $G$ in RC1, including the nonzero scaling from the two length units and the sign in F1. Hence its determinant with its $\theta$ derivative is a nonzero constant times $\omega(b\theta)$. The normalized determinant is arbitrarily close to $-\sin\theta$ in $C^2_\theta$. Take disjoint fixed small neighborhoods of $0,\pi$ and of $\pi/2,3\pi/2$. Near the former the determinant has derivative of fixed nonzero sign and vanishes at the center by evenness of the pair. Near the latter its derivative has opposite signs at the ends and its second derivative has fixed nonzero sign. On the remaining closed arcs use the uniform nonvanishing margins of the sine and cosine. This proves the selection. The layer choice and all MV2 passage insertions leave this exterior, its incident plane and $G$ fixed. No physical lower bound uniform in $b$ is invoked.

## RG2. Exact profile obstruction

Use real smooth profiles $F,X,D_1,U$ on $0<x<\infty$ times the arclength circle, rapidly decreasing as in LG2, meaning with all their fixed $x,\sigma$ derivatives after multiplication by any fixed positive or negative power of $x$. The hypothesis includes compactly supported profiles. Define
$$
  R=x\left[(3+x\partial_x)(-\omega' X/6+\omega U)
                                  +\partial_\sigma(\omega D_1)\right].
                                                               \tag{RG.1}
$$
This is exactly (OM.11). The question here is cancellation of the limiting symbol (OM.8) on the full logarithmic line. As there, $\widehat H(z)=\int_0^\infty x^{-z}H(x)\,dx/x$. We retain the radial factor of the **physical** tensor from (RC.2).

**Theorem RG.** Suppose $X,D_1\ge0$ and for some single number $\delta>0$,
$$
                  |\delta x U|\le\sqrt{X D_1}
                      \quad\text{everywhere}.                   \tag{RG.2}
$$
Then the meromorphic identity
$$
 m(z)\left((z-2)\omega'\widehat F-6\omega\partial_\sigma\widehat F\right)
             + A_{z+2}(\pi/2)\widehat R(z+2)=0                    \tag{RG.3}
$$
forces $X=D_1=U=F=0$. Here $m,A$ are exactly those of OM4. In particular one cannot give the exact LG cancellation profiles a single positive admissible value of $\eta$ in the inequality $|rU|\le\sqrt{XD_1}$, $r=\eta x$. There is no uniform upper or lower cutoff in $x$ in the theorem. The conclusion also holds with the stronger requirement for small $x$ of a bounded ratio $|U|/\sqrt{X D_1}$ alone, imposed globally with $U=0$ on the vanishing set, as detailed below.

## RG3. Propagating all odd moments

Write $X_n,D_n^*,U_n$ for the moments $\int_0^\infty x^n H(x,\sigma)\,dx$ of $X,D_1,U$ respectively. The star distinguishes a moment from the profile. For $z=-5-2j$ with $j\ge0$, $m(z)=0$ and $A_{z+2}(\pi/2)=-1$. Consequently $\int x^{2+2j}R\,dx=0$. Integration by parts in (RG.1) gives
$$
       (\omega D_n^*)'=(n-2)\left(\omega U_n-\frac{\omega'}6 X_n\right),
             \qquad n=3,5,7,\ldots .                            \tag{RG.4}
$$
All the operations on each fixed moment are justified by rapid decrease. We make no assumption of determinacy of these moments on the whole half-line.

Move from either endpoint of one of the open intervals of RG1 to its unique interior maximum of $|\omega|$. Denote the distance traveled by $s$ and put $w(s)=|\omega|$. Thus $w(0)=0$, $w>0$ for $s>0$, and $\dot w>0$ up to but excluding the maximum. In (RG.4) expressed with $s,w$, the moment $U_n$ is multiplied by the orientation sign of this parametrization. By Cauchy–Schwarz and (RG.2),
$$
        |U_n|\le \delta^{-1}\sqrt{X_n D_{n-2}^*}.
$$
Writing $H_n=wD_n^*$, completion of a square gives
$$
     \dot H_n+\frac{n-2}{12}\dot w X_n
           \le \frac{3(n-2)}{\delta^2}\frac{w}{\dot w}\,H_{n-2}.
                                                               \tag{RG.5}
$$
Indeed the product term before completing the square is bounded by $w\sqrt{X_n D_{n-2}^*}/\delta$. This is the step in which a bound solely on $|rU|$ loses two powers of $x$.

Fix a closed segment $0\le s\le L$ short of the maximum. Write
$$
       M=\sup_{[0,L]} H_1,\qquad
       B(s)=\int_0^s \frac{3}{\delta^2}\frac{w(v)}{\dot w(v)}\,dv .
$$
The quantities are finite. All $H_n(0)=0$ and $H_n\ge0$. From (RG.5) and integration, for $k\ge1$,
$$
 H_{2k+1}(s)+\frac{2k-1}{12}\int_0^s\dot w X_{2k+1}\,dv
       \le M\,\frac{(2k-1)!!}{k!}B(s)^k
       \le M(2B(L))^k .                                         \tag{RG.6}
$$
For the induction insert the preceding upper bound for $H_{2k-1}$ alone, and integrate $B^{k-1}\dot B$ to get $B^k/k$. The last inequality follows factor by factor.

Both $D_1$ and $X$ now vanish whenever $0<s<L$ and $x>\sqrt{2B(L)}$. For $D_1$ use the first term of (RG.6) at each fixed such $s$. Positive mass on any compact subinterval of that radial range would give a strictly larger exponential base. For $X$ use the second term at $s=L$, since $\dot w>0$ on the segment and a positive value gives positive mass on a small rectangle. These arguments include $M=0$. Then $U$ also vanishes in the open region by (RG.2). Consequently $R(\cdot,\sigma)$ at every interior angle of the segment is supported in the same bounded radial interval down to zero, including after the angular derivative in (RG.1).

With the remaining possibility of support reaching zero, use the measure $x^2 R(x,\sigma)\,dx$ on $[0,\sqrt{2B(L)}]$. All its integrals against polynomials in $x^2$ vanish by (RG.4) or the preceding moments. Those polynomials are dense in the continuous functions by the one-to-one change $x\mapsto x^2$ on this closed interval. Hence $R$ vanishes for every positive $x$ at those angles. Let $L$ increase toward the maximum, and repeat from the other endpoint. RG1 and continuity give $R=0$ everywhere, even though the bounds $B(L)$ need not stay finite at the maxima.

## RG4. The remaining profiles and scope

Integrate (RG.1) multiplied by $x$ in $x$. The radial term integrates to zero, so
$$
                  \partial_\sigma(\omega D_2^*)=0 .
$$
The constant vanishes at the zeros of $\omega$. By nonnegativity and continuity $D_1=0$, and then $U=0$. The remaining term gives $(3+x\partial_x)(\omega' X)=0$. Rapid decrease and the dense nonzero set of $\omega'$ force $X=0$. If instead of (RG.2) one assumes $|U|\le C\sqrt{X D_1}$, one can go directly from (RG.4) at $n=3$ to
$$
          \dot H_3+\dot w X_3/12
                         \le 3 C^2(w/\dot w)H_3.
$$
The integrating factor on $[0,L]$ gives $H_3=X_3=0$ on the open segment. This also forces all three profiles zero by RG1 and continuity.

In either case (RG.3) implies on the imaginary line off isolated exceptional points that $\widehat F$ on any interval with $\omega\ne0$ is proportional to $|\omega|^{(z-2)/6}$. Its absolute value would diverge at an endpoint unless it vanished. Continuity and Fourier uniqueness therefore give $F=0$.

The meromorphic condition in this result comes from the leading projection, with the full radial line retained. For the rapidly decreasing LG inputs it is the strip cancellation test of LG3. For compact profiles the actual lower bound of OM applies as stated there. RG does not apply a negative radial moment to an approximate physical field. It excludes exact cancellation of the profile equation with even one positive admissible radial coefficient, by deriving radial bounds from the entire moment hierarchy. It does not imply a positive uniform defect as $\delta\downarrow0$. In LG the final $X,D_1$ vanish quadratically at the simple angular zeros whereas $U$ can vanish only linearly there for a suitable fixed $x$. Indeed $V$ of LG2 is nonzero, for instance $V(0)=-1/2$, and thus the scalar profile multiplying $\omega\omega'$ in $U$ is nonzero somewhere. The finite regularizations and the diagonal selection in LG do not have a common positive $\delta$. There is no contradiction with their small physical loss.
