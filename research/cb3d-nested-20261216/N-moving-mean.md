# N305. The true decaying entry at a moving pair on a nondegenerate continuum

In the positive height-order alternative above N303, $d=2$, and the two high roots in each such growing window have **opposite** local determinations. The point of the proof is to handle arbitrarily large initial spacings $o(s)$ with no assumption of an isolated low point or uniform boundary disks. It uses N303 and a moving mean for the actual decaying sign. The obstruction at opposite determinations is retained.

## 1. A late interval with small low energy

Fix one sufficiently large initial choice $s,D$ from N303 and let $T\to\infty$ there. Take the same fixed pair of initial indices. Write $q_1,q_2$ for the two roots and take the exact decaying entry on the determination at $q_1$. Subtract just its prescribed plane and weight:
\[
 G(t,a)=\sqrt{t-a}\big(U_{-h}(t,a)-e^{-h(t+a)}\big),\quad
 H=G_t,\qquad H_a=VG .
\]
Signs use $h>0$ and the coordinates of N303. Use the finite angular test strips of N303 with any fixed sufficiently large buffers. Along the lifts we have
\[
 |G(q_1,a)|\le C e^{-cu},\qquad
 H(u,t)=H(0,t)+\int_0^u V(t,a(r))G(t,a(r))(1+iv)a_P(r)\,dr+E(u,t),
                       \quad \sup|E|\le e^{-T^2} .                  \tag{1}
\]
Time dependence of $G,H$ denotes evaluation at the actual $a(u)$ with the transported sign. Include the indicated stochastic error estimate in the simultaneous selection of N303. It follows by the same stopped argument: the extra term is the weighted entire sine correction on either sign, bounded with its test derivatives by $\exp(C\sqrt{s+T})$ times polynomial factors. Its $a$ derivative in the equation for $H$ is exactly $V$ times that term. Thus we may take $E$ holomorphic in the test. Retaining an inessential constant in the exponential error does not affect any estimate.

Pass to a subsequence with the same nonzero late displacement $d_0\in (\pi i/h)\mathbb Z$ for $\Delta=q_1-q_2$, and with $\tau=1+iv$ converging to $\tau_*$ with $\Re\tau_*=1$. Put
\[
       A(u)=P_0+\tau u-\beta d_0^2/D+d_0/2 .
\]
Then $q_1=A(u)+o(1)$ and $q_2=A(u)-d_0+o(1)$ uniformly at late times. There are scales $R\to\infty$ with $5R<T$ such that
\[
                   R\int_R^{4R}|a_P|^2\,du=o(1).                   \tag{2}
\]
Use disjoint bands beginning beyond $\sqrt T$ in N303 (2). In what follows all constants can depend on the initial $s,D$.

On test strips $c_0s\le |t|\le C R$ with fixed angular bounds enclosing several turns and on times up to $4R$ we have
\[
                    \log(2+\sup |H|)=o(R).                         \tag{3}
\]
For each fixed small $\theta>0$ use the moving sup weight $\exp(-\theta\,\mathrm{dist}(P_0+\tau u,t))$ with intrinsic Euclidean distance on the angular strip. Integrate $H$ from the moving anchor $q_1$ using (1). This costs at most a constant depending on $\theta,s,D$ times the moving norm, since a path of almost minimal length from the center has all prefix lengths within one of the respective distances, and the anchor is within bounded distance of that center. Choose the test strip with large enough outer margin to contain all centers, and the inner radius small enough compared with $s$. Movement of the weight costs $e^{2\theta(u-r)}$. Gronwall with (1) and (4) of N303 at the initial fixed $s$ gives log cost at most $O(\theta R)+O_{\theta,s,D}(\sqrt R+\sqrt{\log R})$, since $\int_0^{4R}|a_P|=O_s(\sqrt{\log R})$. Undoing the weight and letting $\theta$ decrease proves (3) for the same sequence. The center and both transported tests are taken on coherent angular lifts with bounded winding, since the high positions stay in the right half-plane.

At $u_c=5R/2$ the supremum of $|H|$ over any fixed rescaled neighborhood $|t-A(u_c)|<c_1 R$, $c_1>0$ small fixed, cannot be $\le e^{-c_2 R}$ on a subsequence for $c_2>0$. Otherwise (3) and overlapping three-circle inequalities in the rescaled variable give exponential smallness all around a fixed large circle of radius comparable with $R$ on both determinations, including paths from the root. Integrating from the root gives the same for the scattered field. The sum of the **unweighted** scattered determinations is an entire axisymmetric field $E_0(t,a)$ independent of the marking and nonzero: changing the sign of each source square root gives the sine correction, and if this vanished then the physical scattered field would also satisfy the reversed radiation condition and hence vanish, impossible on a sound-soft wall with the nonzero plane. These identities first hold in the actual exterior and then on the product by NRS-8. Pass to a limit $a(u_c)\to a_*$ of the bounded low positions. By the maximum principle in $t$ we would have $E_0(t,a_*)=0$ identically. This is impossible by the axial argument of NTD-01 §2 at the translated complex axial center $a_*$: its first nonzero homogeneous harmonic term of degree $j$ restricts to a nonzero multiple of $(t-a_*)^j$ on that null line. Equivalently in the power-series mean formula for the regular axis the leading axial coefficient is multiplied by the nonzero mean of $\cos^{2j}(\varphi/2)$ there. This proves the claimed lower bound.

## 2. A transverse normalization with no derivative assumption on the moving roots

Use $I=[R,4R]$, $t=A(x+iy)$, $x\in I$, $|y|\le c_3 R$, with $0<c_3<1/4$. On these tests, at times $u\in I$, maximize
\[
 W(u,x,y)|H(u,t)|,\qquad
 W=\exp\big[-\alpha (u-u_c)^2/R-b|x-u|+\alpha y^2/R-\eta|y|\big].
\]
Take fixed positive $b>4\alpha$ and $\eta>2\alpha$ for now. One can enlarge the square slightly for integrating from $q_1$ near the two time endpoints. To avoid using a maximum on an unbuffered edge, use instead $x\in I^+=[R-2,4R+2]$ for this maximization and in the comparison below use the nearest point of $I$ when $x\notin I$. Let the maximum be $M$. By (3) and the preceding lower bound, $\log M=o(R)$: use arbitrarily small fixed $c_1$ at the center and then decrease it to zero. Every maximizing position satisfies $u-u_c,x-u,y=o(R)$.

Integrating first from $q_1$ to $A(u)$ and then along the parallel coordinate axes in the $x+iy$ rectangle gives
\[
       W(u,x,y)|G(u,t)|\le C(M+e^{-cR}).
\]
In fact the first segment has length $o(1)$, and along the other two the reciprocal weight grows at fixed positive rate in the travel distance. For fixed $x,y$, $W$ is increasing as $u$ moves toward $x$ on either side. By (1)–(2), if $u'$ lies between $u$ and $x$ and is in $I$,
\[
       W(u,x,y)|H(u',t)-H(u,t)|\le o(M).
\]
In this estimate the worst weight ratio is one, and $\int_I |a_P|=o(1)$. Thus the diagonal $u=x$ in $I$ has normalized weighted sup $1+o(1)$, since maximizing positions are interior.

Set $\widetilde H=H-E$. On $x\in I$, $|y|\le c_3R$ consider
\[
        f(x+iy)=M^{-1} e^{-\alpha(x+iy-u_c)^2/R}
                       \widetilde H(x,A(x+iy)).
\]
In the upper and lower half-rectangles respectively multiply by $e^{\pm i\eta (x+iy)}$. The moduli are $\le1+o(1)$, tending to zero exponentially on the three sides away from the real edge by (3), and the supremum for the union is $1+o(1)$. The $\bar\partial$ derivatives of these two damped functions are bounded by $C |a_P(x)|$ by (1), since the Gaussian modulus and damping on the diagonal are exactly $W(x,x,y)$ and $\widetilde H$ varies in real time by the drift only. On each half-rectangle the Cauchy area correction has uniform sup $o(1)$. Indeed integration in $y$ of the absolute kernel at any point costs at most $C(1+\log^+(CR/|x-x_0|))$ with $x_0$ its real coordinate, whose $x$ square norm is $O(\sqrt R)$. Apply (2). Subtracting this correction and applying the maximum principle proves
\[
            \max_{x\in I}|f(x)|=1+o(1).
\]
The area correction is continuous up to the edge by truncating the kernel and using the same integrable bound, or by pathwise compact localization of the derivatives on each finite interval. These functions are holomorphic in the independent test before taking the moving diagonal.

For the strongest limit we may let $\alpha,\eta,b$ decrease to zero sufficiently slowly, for example by diagonal selection of fixed triples with $\eta=3\alpha,b=5\alpha$. Require all preceding $o(1)$ conclusions, $\log M=o(R)$ and distance of a real maximizing point $u_*$ to $u_c$ equal to $o(R)$, by taking $R$ sufficiently large for each fixed triple. Translate by $u_*$ and multiply by a constant phase to make $f(u_*)$ positive. The undamped functions have compact limits which are entire: on each fixed disk their $\bar\partial$ area corrections tend to zero by the same bounds, with the harmless fixed-disk cost of undoing the damping. The bounds $|f(x+iy)|\le (1+o(1))e^{\eta |y|}$ yield the constant limit one. In fact for a fixed triple one could instead retain an exponential type bound.

Let $B_*$ be the resulting phase times $M^{-1}e^{-\alpha(u_*-u_c)^2/R}$. Its modulus is $\exp(o(R))$. Uniformly for bounded complex $v'$,
\[
       B_* H(u_*, A(u_*)+v')\longrightarrow 1.                      \tag{4}
\]
Indeed the moving diagonal for this test uses real time $u_*+\Re(v'/\tau)$ rather than $u_*$. The weighted change is $o(M)$ by (1)–(2) on that bounded interval, with only bounded weight ratios. The complex Gaussian quotient tends to one. The discarded $E$ is negligible. The finite constants in these estimates may be retained on growing compact sets by the same diagonal selection.

## 3. Which determination survives

If the two marks agree, $G$ on the segment from $q_1$ to $q_2$ has exponentially small values at both endpoints by the decaying plane. Integrate $B_*H$ along that segment at $u_*$. Formula (4) gives a limit $-d_0\ne0$ whereas the true endpoint difference tends to zero. This is impossible. Among three or more initial roots two have the same relative determination by the common right-half-plane convention of N303. Thus the positive-order alternative forces $d=2$ and opposite determinations.

In that last case the correct conclusion after the same normalization is
\[
          B_* \sqrt{q_2-a}\,E_0(q_2,a)\ \longrightarrow\ -d_0 .
\]
Here $E_0$ is the unweighted sum of the two scattered determinations for the decaying sign. Indeed on the mark used at the second root the scattered term is minus the decaying plane. Changing to the first mark therefore gives the entire sum plus that plane. There is no contradiction from (4) alone. None of this treats subpower or bounded heights. The physical incident wave is essential both to (5) of N303 and to the exponentially small endpoint in the present sign. An arbitrary additional Herglotz component need not decay there.
