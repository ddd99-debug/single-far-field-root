Run_id: 20261219T025200Z_51fe4eb9e605. Statement: Under the physical, spectral and boundary-order hypotheses of Lemma 1, a real rank-one match is impossible if the geometry satisfies (H), or if it satisfies (B),(C) with the specified finite observations of Lemma 4. Each exclusion uses real linear combinations of the dephased cross-wall differences alone and works without identifying which wall is short. The geometric classes have the nonemptiness properties in Lemma 5. There is no assertion that the examples realize any specified spectral multiplicity or calibration, or that the tests exclude every candidate.. Proof:
# Lemma 1. The real cross-wall tests

## statement

Fix the incident unit plane $p=e^{ikz}$, $k>0$. Assume the sound-soft, strictly nested, smooth, bounded, connected, coaxial three-dimensional materials $\bar A\subset B$ have connected individual exteriors and connected compact embedded one-sided walls, and meet the axis in open material. Assume their exterior Helmholtz totals have zero Dirichlet traces and Sommerfeld outgoing scattered parts with equal complete complex far fields (coefficient $f$ of $e^{ik|x|}/|x|$). Use the following explicit inputs of the one-lower-level real rank-one case throughout.

* The common shell field $u=U_A|_{B\setminus\bar A}$ has real and imaginary parts forming a basis of the full real axial shell Dirichlet eigenspace at $k^2$. On either wall $q_D=\gamma_D u$ is nonzero, where $\gamma_D$ is the material outward derivative. Along the generating arc from south pole to north pole it has a continuous strictly monotone phase lift of span $\ell_D$, with $\ell_A+\ell_B<2\pi$.
* On that space $v\mapsto g_v(\omega)=-(4\pi)^{-1}\int_{\partial D}e^{-ik\omega\cdot y}\gamma_D v\,dS_y$ has real rank one. This map is independent of D by Green's identity in the shell against planes.

Let $W=\Re(\alpha u)$ span the kernel with $|\alpha|=1$. Take any real complementary mode $v$, so $\Im(\alpha u)=\beta v+\gamma W$ with real $\beta\ne0,\gamma$. Put $r=\gamma_D W,\ s=\gamma_D v$. Let $t\in[0,1]$ be normalized cumulative surface area on the generating arc and put $d\sigma=|\partial D|\,dt$. For $E$ the other material and $x\in\partial E$ let
\[
 T_x(t)=e^{-ik z_x}\frac1{2\pi}\int_0^{2\pi}\frac{e^{ik|x-y_D(t,\varphi)|}}{4\pi|x-y_D(t,\varphi)|}\,d\varphi .
\]
Fix $x_0$ on that wall. The real and imaginary parts of $T_x-T_{x_0}$, the real parts of $\bar\alpha T_x$, and all positive-order observation derivatives of these rows along smooth real wall curves are real continuous functions orthogonal to both $r,s$ in $d\sigma$. So is their finite real span, called the test space.

## proof

Write $S_D$ for the layer with the indicated outgoing kernel. Zero extension of $U_D$ into D gives $U_D^0=p-S_D q_D$ since the source for $\Delta+k^2$ of the extension is $q_D\,dS$, the outgoing fundamental solution has source $-\delta$, and an entire outgoing difference vanishes. Rellich's lemma and continuation give $U_A=U_B$ outside B, with the corresponding matching derivatives at $\partial B$. For $D=A$ the total therefore vanishes at $\partial B$ and for $D=B$ the extension vanishes throughout A and on its boundary. Layer continuity gives $S_Dq_D=p$ on both walls.

The layer of $r$ has zero far field, so vanishes in the exterior of D by Rellich and continuation. For $D=A$ this suffices. For $D=B$ use the shell extension $W^0=S_B\gamma_B W-S_A\gamma_A W$ by the same source computation, with the shell normal reversed at A. Thus $S_B\gamma_B W$ equals W in the shell and vanishes at $\partial A$ by continuity. In either case, on $\partial E$,
\[
 S_D r=0,\qquad S_D s=-i\alpha p/\beta .
\]
The full surface element is $\rho\,dl\,d\varphi$ for arc length $l$. Thus the integral of $T_x$ against $r$ is zero and against $s$ is $-i\alpha/\beta$, with no conjugation. The conclusions follow by linearity and smooth differentiation at positive wall separation. For a mixed incident $p+H$ the dephased layer of $q_D$ on the other wall instead has the extra term $e^{-ikz_x}H(x)$, whose difference need not vanish. The rank-one splitting was used separately.

# Lemma 2. Ordered signs

## statement

For a short D, meaning $\ell_D<\pi$, each nonzero function in the test space has at least two sign changes. Here two sign changes mean three ordered nonzero values of alternating sign. For any two test functions F,G,
\[
 \int_{t<t'}[r(t)s(t')-s(t)r(t')][F(t)G(t')-G(t)F(t')]\,d\sigma(t)\,d\sigma(t')=0.
\]
In particular the second determinant cannot have one weak sign on the ordered triangle and be nonzero on an open piece. If one of these obstructions is found separately on each wall the assumed match is impossible, irrespective of which wall is short.

## proof

The columns $r,s$ are obtained from the physical real columns by an invertible real matrix. The physical determinant is the product of the pressure moduli and the sine of the phase difference, hence has a strict common sign for every ordered pair. Rotating the midpoint phase to zero gives a positive real column $h$ and another column $g$ with $g/h$ strictly monotone by the tangent formula. A nonzero continuous F of one weak sign cannot be orthogonal to h. If it takes both signs but has no alternating triple, all strictly positive points precede all negative ones or conversely, by their linear order. Take a separating point $c$ between these sets, allowing a zero interval. Then $F(g-(g/h)(c)h)$ has one weak sign and is nonzero on an open interval, again impossible. The displayed integral equals the determinant of the two-by-two pairing matrix by expansion and interchanging $t,t'$. The matrix is zero. The strict determinant sign proves the claimed obstruction without division by a test function. At least one wall is short.

# Lemma 3. Direct tests using both pairs of poles

## statement

At any observing pole x put $R_x(t)=|x-y_D(t,0)|$. If D is short and $R_x$ strictly monotone, the open distance interval multiplied by k must contain at least two distinct points
\[
          kz_x+\arg\alpha+\pi/2+\pi j,\qquad j\in\mathbb Z .
\]
In particular $k(\max R_x-\min R_x)>\pi$. With folds, a necessary common phase set for any declared collection of short walls is the intersection, over their observing poles, of the sets of $\theta\bmod\pi$ for which $t\mapsto\cos(kR_x(t)-kz_x-\theta)$ is identically zero or takes alternating signs at an ordered triple. The intersection uses the same $\arg\alpha\bmod\pi$.

Here is also an explicit exclusion independent of $\alpha$. Use dimensionless coordinates scaled by k about any chosen axial origin. Denote scaled height by z, radius by $\rho$, and for $c>0$ put
\[
 s_\pm(c)=\sqrt{\rho^2+(z\mp c)^2},\quad m_c=(s_+(c)+s_-(c))/2,\quad
 d_c=(s_-(c)-s_+(c))/2 .
\]
Assume the A poles are $\pm a$, $0<a<\pi/4$, and the B poles are $\pm R$, $R\in\pi\mathbb N$ positive. The following check excludes a match as in Lemma 1:
\[
 \begin{split}
 &\partial A:\quad |z|<\pi,\qquad m_R<R+\pi/4,\quad
 z\text{ changes sign exactly once from south to north},\\
 &\partial B:\quad |m_a-R|<\pi/8 .
 \end{split}                                                   \tag{H}
\]
This permits an arbitrary number of folds away from the specified crossing.

## proof

For the first assertion the real row $\Re(\bar\alpha T_x)$ has the indicated cosine sign, since there is no azimuthal distance variation. Apply Lemma 2. A single cosine zero may be crossed repeatedly along folded arcs. Count actual signs on the arc, discarding tangencies that do not change sign.

Multiplying T by the common phase of the original axial origin and by $4\pi/k$ gives the scaled dephased kernel. At the positive and negative observing poles of height $\pm c$ take its difference
\[
 L_c=e^{i(s_+(c)-c)}/s_+(c)-e^{i(s_-(c)+c)}/s_-(c).
\]
This uses only differences even with a different initial $x_0$. Abbreviate $m=m_c,d=d_c$. We have $m\ge c$, $|d|\le c$, $md=cz$ and
\[
 \tfrac12s_+s_- L_c=e^{im}\big[d\cos(d+c)-im\sin(d+c)\big].
\]
On A with $c=R$ take $-\Im L_R$. After multiplication by the positive factor $\tfrac12s_+s_-$ the value is
\[
 m\cos(m-R)\sin d-d\sin(m-R)\cos d ,
\]
using $2R\in2\pi\mathbb Z$. For $0<d<\pi$ this is positive. Indeed $0\le m-R<\pi/4$ and for $d<\pi/2$ one has $m\tan d>d\tan(m-R)$, while for $d\ge\pi/2$ the two terms have nonnegative sum with the first positive. For $d<0$ use oddness at fixed m. Since $|d|\le |z|$, the sign is that of z.

On B with $c=a$ take $\Re(i e^{i(\pi/4-R)}L_a)$. With the same positive factor this becomes
\[
 m\cos\delta\sin(a+d)-d\sin\delta\cos(a+d),\quad \delta=m-R+\pi/4.
\]
Now $0\le a+d<\pi/2$, $\pi/8<\delta<3\pi/8$ and $m>7\pi/8>\tan(3\pi/8)=1+\sqrt2$. For $d\le0$ both terms are nonnegative and cannot vanish together. For $d>0$ use $m\tan(a+d)>d\tan\delta$. This test is strictly positive. Lemma 2 applies without identifying the short wall.

# Lemma 4. A finite off-axis test on two radial bands at comparable scales

## statement

Keep the scaled units and common axial origin of Lemma 3. Use $r_y=\sqrt{\rho^2+z^2}$ for the scaled distance to the origin, independent of the pressure column r. Fix an integer $n\ge1$ and let
\[
 a=(n+1/2)\pi,\qquad b=(n+3/2)\pi.
\]
These are now reference radii, with no condition on the pole heights. Consider the bands
\[
 \partial A:\ |r_y-a|\le\pi/3,\qquad
 \partial B:\ |r_y-b|\le\pi/8.                                     \tag{B}
\]
For each observation radius $R=a,b$, let $E=A,B$ respectively, with source D the other body. Partition $[-1,1]$ into N equal intervals $I_j$ with midpoints $\xi_j$. On E require an observing point $x_j$ in the positive-radius meridian at distance at most $\epsilon$ from
\[
 X_R(\xi_j)=R(\sqrt{1-\xi_j^2},0,\xi_j).
\]
Define
\[
 h_R=\epsilon+R(2/N+2/\sqrt N),\quad \mathcal E_R=8(1+R)h_R,
 \quad u_\pm=b\pm\pi/8.
\]
The following explicit choices of tolerances suffice:
\[
 \begin{split}
 &h_R<1/2\quad(R=a,b),\qquad
 \sqrt{1+b^2}\,\mathcal E_b<\frac{1}{2b(a+\pi/3)},\\
 &\mathcal E_a<\frac{1}{a u_+}
   \min\left\{\frac{\sin(\pi/8)}{u_+},\
                    2\cos(3\pi/8)-\frac1{u_-}\right\}.
 \end{split}                                                       \tag{C}
\]
All right sides are positive, so N can be fixed sufficiently large and then $\epsilon>0$ sufficiently small. Conditions (B),(C) and the stated finite observations exclude a match as in Lemma 1. They allow unboundedly many folds between the designated points. The test functions involve no pressure, no phase $\alpha$ and no unknown data.

## proof

Use the scaled kernel
\[
 T_x^*(y)=e^{-iz_x}\frac1{2\pi}\int_0^{2\pi}
           \frac{e^{i|x-y(\varphi)|}}{|x-y(\varphi)|}\,d\varphi ,
\]
equal to T up to the same nonzero complex factor as in Lemma 3. The actual complex linear combination is
\[
 \mathcal L_R(y)=\sum_j w_j T^*_{x_j}(y),\qquad
 w_j=\frac12\int_{I_j}e^{iR\xi}(1+iR\xi)\,d\xi .
\]
The primitive of the integrand before the factor $1/2$ is $\xi e^{iR\xi}$. Thus $\sum_j w_j=\cos R=0$ and real parts after any rotation or scaling belong to the test space.

Replace $T^*_{x_j}$ inside each integral by $T^*_{X_R(\xi)}$ to define $G_R(y)$. The meridian distance in this replacement is at most $h_R$, since $|\sqrt{1-\xi^2}-\sqrt{1-\xi_j^2}|\le\sqrt{2|\xi-\xi_j|}$. The ideal observing sphere differs from all source radii by at least $2\pi/3$ for $R=b$ and $7\pi/8$ for $R=a$. Thus the line segments of replacement have distance at least $1/2$ from the full source wall, including both poles. At such distances the gradient in x of the scaled dephased kernel before averaging has norm at most $2/(1/2)+1/(1/2)^2=8$. The fundamental theorem of calculus gives the uniform error
\[
                  |\mathcal L_R-G_R|\le\mathcal E_R .                 \tag{D}
\]
This estimate uses neither a derivative bound nor a sampling condition on the source arc.

To compute $G_R$, the phases cancel. Rotating the source azimuth is equivalent to rotating the observing azimuth oppositely, so this is the normalized spherical average of
$(1+iR\xi)e^{i|X-y|}/|X-y|$ over $|X|=R$, where $\xi=X_3/R$. For $u=r_y>0$, $c=z/u$, put $l=\min(u,R),\ L=\max(u,R)$. With $j_0(l)=\sin l/l,\ j_1(l)=\sin l/l^2-\cos l/l$ we get
\[
 G_R(y)=\frac{e^{iL}}{L}\left[j_0(l)+iR\,c(1/L-i)j_1(l)\right].       \tag{E}
\]
Indeed relative to the axis through y the mean of $\xi$ at fixed cosine $\mu$ is $c\mu$. With $v=|X-y|$, substitute $\mu=(L^2+l^2-v^2)/(2Ll)$ in the two averages. The constant average is $(2Ll)^{-1}\int_{L-l}^{L+l} e^{iv}\,dv$ and the linear one is $c(4L^2l^2)^{-1}\int_{L-l}^{L+l}(L^2+l^2-v^2)e^{iv}\,dv$. Using the primitive $e^{iv}(-iv^2+2v+2i)$ for $v^2e^{iv}$ gives (E).

For source A, $R=b$ and the test is
\[
              (-1)^n\Re[(1+ib)e^{-ib}\mathcal L_b].
\]
In the ideal integral, $(1+ib)i b(1/b-i)$ is purely imaginary, so the value is $(-1)^n j_0(u)/b$. Its minimum on the band is at least $1/(2b(a+\pi/3))$.

For source B, $R=a$ and $j_1(a)=j_0(a)/a$. Take the test $(-1)^n\Re[e^{i(\pi/4-b)}\mathcal L_a]$. In the ideal integral this is
\[
 \frac1{a u}\left[(1+c)\cos\psi-\frac c u\sin\psi\right],
 \qquad \psi=u-b+\pi/4 .
\]
Since $\psi\in[\pi/8,3\pi/8]$, minimizing the bracket at $c=\pm1$ gives the positive bound in (C). The uniform error in (D) and the two tolerances now give strictly positive tests on both source walls, contradicting Lemma 2 on the short wall.

# Lemma 5. Nonempty geometric classes

## statement

For every prescribed k, (H) holds on legal pairs with arbitrarily large scaled transverse diameters, with unbounded axial folding on the outer generating arc and with the ratio of inner transverse diameter to inner total height arbitrarily large. Independently (B),(C) with the required observations hold at arbitrarily large scaled radii with both radial profiles oscillating by fixed positive amounts, arbitrarily many height reversals on both walls and a common bound on the difference of the two reference radii. The examples can be analytic, with neither body admitting any isometry reversing the axial direction. These statements concern the geometries only.

## proof

All examples are radial graphs around the origin of positive functions $r(\mu)$ of the direction cosine $\mu$, with solid the bounded side including the origin. Analyticity on a neighborhood of $[-1,1]$ gives a smooth analytic embedded full sphere including the poles, with connected bounded side and exterior. The scaled radial functions are converted to physical lengths by division by k.

For (H), fix $0<a<\pi/16$. With an integer $M\ge2$ set
\[
 r_A(\mu)=a+4\sqrt M\,(1-\mu^2)^M(1+\mu/8),\qquad
 r_B(\mu)=R+(\pi/32)\sin(J\pi\mu)
\]
with J a positive integer. Choose $R$ a sufficiently large positive multiple of $\pi$ after choosing M. The A height has the sign of $\mu$ and
\[
 |z|\le a+(9/2)\sqrt M |\mu|e^{-M\mu^2}
       \le a+9/(2\sqrt{2e})<\pi.
\]
Its equatorial radius is $a+4\sqrt M$. For fixed M the inner radial maximum $C_M$ is finite. Taking $R>C_M+\pi$ gives strict nesting. On A, $m_R\le\sqrt{R^2+C_M^2}$ by the quadratic mean, so $m_R<R+\pi/4$ for large R. On B, $|m_a-R|\le a+\pi/32<\pi/8$. The poles have the required heights. The A height is nonmonotone for sufficiently large M, since the value at $1/\sqrt{2M}$ tends to $4/\sqrt{2e}>a$ while the north pole has height a. On B the signs of $z'(\mu)=r_B+\mu r_B'$ alternate at successive points $\mu=j/J$ in $[1/3,2/3]$ once J is sufficiently large relative to R.

For (B),(C), choose $a,b$ as in Lemma 4 and fix N large and $\epsilon>0$ small as there. Use the profiles
\[
 r_A(\mu)=a+(\pi/4)\sin(J\pi\mu),\qquad
 r_B(\mu)=b+(\pi/10)\sin(J\pi\mu),
\]
where J is an arbitrarily large integer multiple of N. The two bands are disjoint in the required order. At each midpoint $\xi_j=-1+(2j-1)/N$ both sine terms vanish exactly, so the measured point deviations are zero. The derivative sign argument gives arbitrarily many height reversals on both walls, while $b-a=\pi$ independently of n. With strict slack in (B),(C), small uniform perturbations of the two radial functions also work, using the same fixed nodes.

In each example the poles of either body are opposite with equal radii. An isometry preserving the body and reversing the axial direction must map the rotation axis to itself, since rotations around two distinct parallel axes would generate a nonzero translation by composition of the half-turns. It must exchange the poles and therefore fix their midpoint. This forces $r(\mu)=r(-\mu)$, contrary to the formulas.

# Theorem. Explicit cross-wall exclusions for the one-lower-level real rank-one configuration

## statement
Under the physical, spectral and boundary-order hypotheses of Lemma 1, a real rank-one match is impossible if the geometry satisfies (H), or if it satisfies (B),(C) with the specified finite observations of Lemma 4. Each exclusion uses real linear combinations of the dephased cross-wall differences alone and works without identifying which wall is short. The geometric classes have the nonemptiness properties in Lemma 5. There is no assertion that the examples realize any specified spectral multiplicity or calibration, or that the tests exclude every candidate.

## proof
Use Lemma 1 on both source walls. Lemma 3 supplies one single-crossing and one strictly positive test in case (H). In the second case Lemma 4 gives a strictly positive finite combination on each source wall. Either pair contradicts Lemma 2. Lemma 5 supplies the geometric examples. Neither argument uses a conditional density result, or changes the calibrated physical field from row to row.


Use AGENTS.md to verify the above proof for the statement.