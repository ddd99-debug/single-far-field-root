# N116. Trapping the real imaginary-radius branches at both ends of the physical axis

Research proof, not independently checked. No solution of strict nesting is inferred. Use coordinates with $d=e_z$. For a toroidal inner material, the axial trace $f(z)=U_A(0,z)$ is real analytic on the **whole real line**. For a disk inner material use either exterior half-line. With real $H,z$ and $[z-|H|,z+|H|]$ in the chosen interval put
\[
 V(H,z)=\frac1{2\pi}\int_0^{2\pi} f(z+H\cos\varphi)e^{kH\sin\varphi}\,d\varphi .
\]
This is the R971 interval formula applied to both quadratures. On the stated domain it is real analytic and locally represents $U_A(iH,z)$ from the physical axis. The equation is
\[
 V_{HH}+H^{-1} V_H=V_{zz}+k^2V,\qquad V_H(0,z)=0 .
\]
It follows either by the planar circular mean equation or expansion of the actual regular three-dimensional equation. In particular no zero continuation across a wall away from the axis has been assumed.

**Claim.** All one-dimensional real zero branches of the complex $V$ above stay in a bounded set, depending on the actual experiment. This includes intervals with endpoints arbitrarily far out on **opposite** sides of a toroidal body. Only one experiment is used. A discrete common zero need not satisfy the same bound. The new part is the crossed-axis estimate below, which needs the prescribed planes and the true outgoing and conjugate incoming determinations.

Work with $H\ge0$ by evenness. Let $t=z+H,\ l=z-H$, so the two characteristic coordinates are $a=it,b=-il$. The analytic pair is the continuation of $(U_A,\overline{U_A})$ from real points. At real $(H,z)$ its second component is the complex conjugate of the first by evenness. A real zero arc gives a positive-dimensional joint complex zero germ by local analytic set theory. The continuation along the axis interval follows by starting at $H=0$ and using R971 on its subintervals, so a different mark cannot be chosen halfway. For an axis-touching body, both endpoints stay in the signed exterior of the actual disk and R2277 gives the claim on each half-line.

If the body misses the axis, for any fixed $L$ enclose it strictly in a smooth auxiliary disk body with upper pole below $-L$ and similarly in one with lower pole above $L$. For instance first translate it vertically downwards and enclose it in a large ball lying below $-L$. Then restore its height by a smooth vertical shear depending on $\rho$ which is the inverse translation over its entire radial projection and zero near the axis. This gives the required solid without asserting that the auxiliary wall has zero trace. Apply R2277 to the actual continuation outside each enclosing body. This bounds all joint curve points with $l\ge-L$ or $t\le L$. Only $t\to+\infty,\ l\to-\infty$ remains.

## 1. Bounded marks and a restriction on comparable variables

Use R1747 Appendix T §§1–3 for the actual torus source. In particular the two meridian measures $\mu_j$ for $j=\pm1$ are conjugates from a single smooth compact source in a connected positive meridian disk, a positive distance from the axis. Write $u,h$ for source radius and height. Here $a,b$ replace $\alpha,\beta$ there, and
\[
 A=(a-u-ih)(b-u+ih),\quad B=(a+u-ih)(b+u+ih),\quad B-A=2u(a+b).
\]
The fields are the planes $p_j=\exp(jk(a-b)/2)$ plus $s_j$. In the latter the sine terms are $ji$ times the angular average of $\sin(k\sqrt Q)/\sqrt Q$ for $Q=(1-\tau)A+\tau B$, $\tau=(1-\cos\varphi)/2$. The cosine terms use the same primitive integral combination $m C+nD$ for both fields, with $C$ the short angular cosine average and $D$ the companion
\[
 \frac{2}{\pi i}\int_0^{\sqrt A}\frac{\cos(kv)}{\sqrt{(A-v^2)(B-v^2)}}\,dv.
\]
Signs of local cycle bases are immaterial, provided they are common. These formulas follow by continuing the two cycles of the four-point double cover in the squared integration variable, as detailed in the reference. The uniformity over source labels here is important. In fixed narrow sectors of the two positive imaginary rays with $\min(|a|,|b|)$ large, $A/B$ stays close to 1, and $1-A/B$ lies in a fixed sector separated from a full turn, since it is $2u(a+b)/B$. Thus the basis has no accumulated turns throughout this product, even at very different moduli. The integers for the physical continuation are bounded there. Indeed they are locally constant in a continuous choice of basis, the product is connected, the relative sectors can be chosen uniformly for the whole meridian disk, and this continuation agrees with the interval determination along the connected real crossed-end set. One can start at any one finite pair on it. The compact smooth source was supported off the axis, so varying the two real endpoints through the axis channel never hits $A B=0$.

We prove a stronger local restriction. In variables
\[
 S^2=ab,\quad \xi=a/S,\quad w=(\xi+\xi^{-1})/2,\quad c=(\xi-\xi^{-1})/(2i)
\]
consider any compact set of $\xi\in\mathbb C^*$ avoiding $w=0$, with a fixed finite choice of local marks at infinity. There are **no** one-dimensional simultaneous zero germs there as $|S|\to\infty$. The choice of signs of $S,\xi$ may be simultaneous. The short cycle is taken with root near $S$. A local basis transported along any bounded rotation of $S$ on a sufficiently small angular disk has bounded changes of marking because $1-A/B=(4uw/S)(1+O(1/|S|))$. Here $|a|,|b|$ are comparable and $M=\max(|a|,|b|)$ is comparable to $|S|$.

To prove this, suppose such a sequence exists and take $0\le\arg S\le\pi$. By the period estimate (7) of R1747 Appendix T, $|s_j|\le C\log M\,e^{k\Im S}/M$ on compact angular charts. Its proof uses the short cycle estimate and the integral from $0$ to $A$ in the scaled variable with an integrable square-root endpoint and logarithmic cost of the adjacent point $B$. Since $p_+p_-=1$, at joint zeros $\Im S\to+\infty$. If $n=0$, primitivity gives $m=\pm1$ and the short waves are opposite single exponentials up to a common sign change, so $s_+s_-=O(M^{-2})$. This case is impossible.

For $n\ne0$, on each small chart, as $M,\Im S\to\infty$,
\[
 B_j^{\,0}:=S e^{ikS}s_j=L_j(\xi)+o(1),\qquad
 L_j=\tfrac{m-j}{2} F_j+nG_j,\qquad
 F_j=\int e^{ikhc}J_0(kuw)\,d\mu_j .                                  \tag{1}
\]
Here $J_0$ denotes the angular average of the ordinary exponential. The corresponding local companion symbol is
\[
 G_j=\gamma\int e^{ik(hc+uw)}
          \int_0^{\infty e^{i\vartheta}}
        \frac{e^{ik\lambda}}{\sqrt{\lambda(\lambda+2uw)}}\,d\lambda\,d\mu_j ,
 \qquad \gamma\ne0 .
\]
Both $L_j$ are holomorphic and not identically zero on each chart. Indeed $F_j$ is nontrivial by the nonzero physical outgoing radiation and conjugation. The inner integral as a function of $q=2uw$ obeys $q I''+(1+ikq)I'+(ik/2)I=0$ by integration by parts, and at zero has a nonzero logarithmic coefficient proportional to $e^{-ikq/2}J_0(kq/2)$. This follows by reduction of order and the logarithmic growth on the positive imaginary ray, as in R1747 Appendix T (10). Thus continuation around a simple zero of $w$ changes $G_j$ by a nonzero multiple of $F_j$. This proves the stated nonidentity for each mark and each sign.

We give the extra uniformity needed in (1). R1747 uses the asymptotic in its large imaginary regime. It holds also with arbitrarily slowly growing $\Im S$ here. Put $a_0=\sqrt A=S-hc-uw+O(M^{-1}), b_0=\sqrt B=S-hc+uw+O(M^{-1})$. Choose a fixed ray of argument $\vartheta$ in the upper half-plane with sine bounded below, $\Re(e^{i\vartheta}\bar S)\ge c_1|S|$ for some $c_1>0$, separated from the direction of $-w$. There are finitely many choices on sufficiently small charts by compactness, including at real limiting directions of $S$. Take the segment $v=a_0-\lambda$ on this ray up to length
\[
          D_*=\min(M^{1/3},\Im S/4),
\]
then join to zero by the straight segment. The last join is inside both endpoint moduli by at least $c_2 D_*$ and lies between imaginary heights 0 and $\Im S-c_3D_*$. Write its variable as $v=r e^{i\psi}$ and $d=|S|-r$. Since $|a_0|,|b_0|=|S|+O(1)$ and $d\gtrsim D_*$, the absolute value of the inverse square-root product on the join is $\le C/(M d)$, and its complex derivative is $\le C/(M d^2)$. Integrate each exponential by parts once in $v$. The absolute bound for the integral is $C e^{k(\Im S-c_3D_*)}/(M D_*)$ including endpoints. This avoids a factor growing like $\log M$ even when $D_*$ grows slowly. On the initial ray use the factorization
\[
 (A-v^2)(B-v^2)=\lambda(2a_0-\lambda)(b_0-a_0+\lambda)(b_0+a_0-\lambda).
\]
The last and second factors divided by $2S$ tend uniformly to 1, and the direction of the ray separates the other two roots. After normalization, the decreasing contribution is dominated by an integrable multiple of $e^{-k|\lambda|\sin\vartheta}/\sqrt{|\lambda|(1+|\lambda|)}$, while the opposite exponential tends uniformly to zero in the integral by $D_*\le\Im S/4$. This proves (1) for this companion. The arcs give a basis with the short cycle and have no extra turns, as is also seen by the separated initial ray and the inward radial join. On overlaps any necessary fixed integral basis change is absorbed into $m,n$. In a neighborhood of each sequence limit one uses the same rays and bounds on slightly larger charts. The estimates then hold on complex $\xi$ disks of fixed radius and $S$ disks of radius one. Consequently $\partial_S B_j^{\,0}=o(1)$ and $\partial_\xi B_j^{\,0}=L_j'+o(1)$ by Cauchy estimates.

Now if both limiting symbols at a limiting angle were nonzero, use the two zero equations
\[
        S e^{ik(1+jc)S}+B_j^{\,0}=0 .
\]
At those zeros take the two rows of logarithmic derivatives of the exponential term divided by $-B_j^{\,0}$ and scale the $\xi$ column by $1/S$. They tend to
\[
       \left(ik(1+jc),\;jik\,c'(\xi)\right),\qquad j=+1,-1,
\]
evaluated at the limiting angle. The determinant is nonzero since $c'=w/(i\xi)$. The common zero would be isolated. Thus all possible limiting angles of **curve** points lie among the discrete zeros of the two symbols on finitely many charts. This is stronger than a real sublevel test for points.

Finally take one proposed limit $\xi_*$ and a small closed disk about it avoiding $w=0$ and $\xi=0$. Transport the marks over
\[
            |S|>R,\qquad -\epsilon<\arg S<\pi+\epsilon
\]
times the disk. The slit sector has width less than $2\pi$. The basis changes from the finitely many leading charts are bounded, including those with the opposite simultaneous choice of signs near the lower sectors. This also follows by writing $1-A/B=4uw/S+O(M^{-2})$ with a uniformly small relative error on the disk and using a continuous argument over this product. Thus only finitely many symbols have to be considered on a smaller neighborhood of $\xi_*$, using $-S,-\xi$ where necessary. Shrink the disk so that its circle contains none of their zeros. For $R$ sufficiently large no positive-dimensional joint component reaches this side circle, by the preceding limiting argument. The union of positive-dimensional components projects properly onto the sector wherever present, since the angular disk is compact with no such side limits. The projection of each such component is both closed and open, by properness and the open mapping theorem. It cannot be constant since no compact positive-dimensional analytic curve lies in a single angular disk. But the positive real $S$ ray has no joint zeros by the product bound (7). This contradiction proves the restriction.

## 2. Sector weights for very different moduli

It remains possible in principle that both endpoints go to infinity with one modulus much smaller. We use the subharmonic projection idea of R2277 §2 with a different fiber estimate. One cannot sum over all toroidal markings in that proof.

Take $a,b$ in narrow sectors about the **same** positive imaginary ray as above, both moduli large. Assume $|b|\le |a|$ for now. Use the physical continued marking on the product. In these sectors the result of §1 implies $|b|=o(|a|)$ uniformly on common curve points. Indeed comparability gives $w$ bounded away from zero. The nonplane estimate (6) of R1747 gives
\[
        |s_j|\le C(1+\log |a|)\exp(C\sqrt{|a|(1+|b|)}).
\]
It uses bounded marks and $|1-A/B|\asymp 1/|b|$ here. Hence the two opposite planes imply $|\Re a|=o(|a|)$ on these curve points. The same conclusions hold on slightly wider sectors.

Choose a sufficiently large fixed $R_1$, and $\delta=\pi/(2n_0)$ for a sufficiently large integer $n_0$ so that twice this $b$ sector lies inside the working charts. Use in the fiber the positive harmonic function
\[
 h_0(b)=(|b|^{n_0}-R_1^{2n_0}|b|^{-n_0})
                     \cos(n_0(\arg b-\pi/2)),
 \qquad |b|>R_1,\quad |\arg b-\pi/2|<\delta .
\]
It is zero on the two sides and the short base. For fixed sufficiently large $a$ in the $a$ sector, sum $h_0(b)$ over the normalization of the reduced one-dimensional joint zero set in this $b$ sector up to $|b|\le|a|$, counting projection degrees. Denote this sum by $P(a)$.

Here is a polynomial bound on the number of fiber points with multiplicity. Write $T=|a|$. In the enlarged $b$ sector from $R_1/2$ to $2T$, each full field is holomorphic with log modulus bounded above by $C T$ by the plane and period estimates. For each $a$ choose **one** entry and a point in a small fixed disk about $iT$ of radius a fixed small fraction of $T$, at which that entry has modulus at least 1. To see this, $\Im S$ can be kept above $0.8T$ there and $|\Re(a-b)|/2$ below $0.3T$ by the sector and disk choices. If $n=0$ use the short exponential growing with $\Im S$. Otherwise either leading symbol of (1) is nontrivial as $b/T$ varies. The maximum of its modulus on the small disk is uniformly bounded below, by passage to a convergent subsequence of $a/T$ and local nonidentity, using a smaller disk and the finite marks if necessary. Hence the nonplane contribution dominates the plane at a suitable point.

Pass to $\log(-ib)$ on that enlarged sector. The smaller rectangle $\log R_1\le\Re\log(-ib)\le\log T,\ |\Im\log(-ib)|\le\delta$ has fixed buffer in the enlarged one. It can be covered by $O(1+\log T)$ disks of a common small fixed radius $r_0$ with fourfold disks still inside, and with chains of $O(1+\log T)$ steps of center displacement at most $r_0$ from the initial disk. Include the initial point just obtained with the same fixed buffers. If the maximum of log modulus on one small disk is $\ge-H_0$, then the doubled disk at the next center has the same lower bound. Three circles at radii $r_0,2r_0,4r_0$ gives $\ge-2H_0-CT$ on the next small disk. Thus every small disk has a polynomial lower bound $-T^C$ for the maximum. Jensen on a disk about such a maximizing point of radius $3r_0$ bounds the zero count in the original small disk by a polynomial, using the fixed ratio $2/3$. The entry chosen at the start is the same throughout each count. A joint curve at the fiber costs at least its projection multiplicity in this count by local analytic divisibility, or Weierstrass preparation. No vertical component is possible by the nonzero test point. This proves $P(a)\le C |a|^{C'}$.

The sum $P$ is subharmonic for large $a$ in the sector. Near the side edges and base use the positive part of the harmonic weight in the adjacent open charts, first for a smooth side or base separately. At the base corners take the function inside the quadrant and zero on the rest. Its distributional Laplacian has positive side measures and no point term by the vanishing and bounded first derivatives. Thus the zero extension is subharmonic. There are no curve points near the upper truncation by §1. The sum over a local finite projection, including branch multiplicities, is continuous subharmonic, by the mean inequality off the branch values and removability there. These facts apply in a neighborhood of every fixed large $a$, since the working sectors extend through the compact fiber boundaries.

The support of $P$ is eventually in every arbitrarily thin sector about the positive imaginary ray. The positive harmonic barrier
\[
       (C_q |a|^{-q}+\epsilon |a|^q)
              \cos(q(\arg a-\pi/2))
\]
on a sufficiently small sector with cosine at least $1/2$ proves $P(a)=O_q(|a|^{-q})$ for every $q>C'$. Indeed take the side rays outside the support far enough out, choose the first constant on the corresponding initial radius, use the second term on arbitrarily large outer circles and then take $\epsilon$ to zero. On the physical ray $b=i|b|$ the individual weight tends to infinity with $|b|$, a contradiction for every proposed escaped sequence with both moduli tending to infinity. The same argument with the two sectors interchanged treats the other order. The estimates and the constant-mark argument used only the symmetric endpoint factors and the two opposite planes. This proves the claim.

## Limits

This proves a bound on actual **branches** in the real interval continuation, not analytic continuation of the obstacle through an arbitrary complex singularity. Arbitrarily large winding on the toroidal cover, characteristic coordinates approaching a core boundary, and comparable configurations approaching the exceptional axis $w=0$ were not discarded in a global covering argument. Instead the real crossed-axis experiment fixes the paths, and the remaining real intervals are in the R2277 setting. The two logarithmic derivative rows in §1 depend on the precise plane. An extra Herglotz illumination modifies the two equations before this differentiation and also affects the sector estimate with a growing plane. The claim does not assert the nonexistence of a compact real zero curve of the weighted hyperbolic equation. Such a return, or a stopped branch at a true pole of the material, still matters to the original question.
