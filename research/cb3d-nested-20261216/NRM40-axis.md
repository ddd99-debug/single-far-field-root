# NRM40-1. A return from the material side forces a singular logarithmic axis coefficient

**Scope.** This is a local conclusion for an actual first-inward determination at a nonanalytic rim of the signed disk, not a no-return assertion. The axis below is the complex diagonal of the two characteristic coordinates. In general the branch at this diagonal is *not* the physical diagonal. The result needs neither a uniform wall radius nor a one-sheet first-inward surface.

Use $x=\rho+iz,\ t=-\rho+iz$ and denote the vector of the two unweighted total-field entries by $U$. The real section is $t=-\bar x$. Put
\[
 r=(x-t)/2,\quad z=(x+t)/(2i),\quad Z=\sqrt{x-t}\,U,\quad
 V(s)=\tfrac14(k^2+s^{-2}).
\]
The equations are $Z_{xt}=V(x-t)Z$ and
$U_{rr}+r^{-1}U_r+U_{zz}+k^2U=0$.
Signs from the half-sum and from square roots are retained on prescribed paths.

Let $p$ be an off-axis nonanalytic point of the physical signed rim and let $e$ be the unit exterior normal in its complex coordinate. Suppose an actual first-inward determination, along a path that has entered the material through an analytic patch and afterwards stayed inside it, has an analytic through-germ at $p$ for a remote opposite exterior chart. Precisely, the germ on a full disk about $p$ agrees on a material-side piece with that determination for an open set of remote opposite values. Such a return is the potential loss in the pricing argument. It occurs as a necessary alternative in N264 at every off-axis point of a discrepancy arc on the one-sheet surface.

In the local coordinate $s\mapsto p+es$ **for drawing paths only**, choose $x_*=-a$, $T_0=4a$ for small $a>0$, and write $x,t$ also for the corresponding local coordinates when giving intervals below. The genuine horizontal trace at $T_0$ extends to $|x|<3a$. The vertical trace at $x_*$ is defined on the exterior interval $0<t\le 4a$. Continue these traces by the mixed equation along straight normal segments with
\[
             -a\le x<t\le4a,\qquad x<3a.
\]
For every $s\in(0,a]$ there is a logarithmic expansion of the resulting unweighted branch at $x=t=s$. Its coefficient, as a holomorphic vector germ in $z=(p+es)/i$, is nonzero as a germ and **does not extend holomorphically through $p$ along this exterior interval** (in the $s$ coordinate). A zero of the coefficient at a single point is not a zero germ.

## 1. The two traces

First continue the material determination in the disk of the assumed through-germ at the remote test. By the first-inward Goursat transport (NRS-4), this is allowed over the opposite exterior on any compact path remaining inside the material part, in particular to $x_*$. We can and do use a fixed analytic entrance away from $p$ and an actual incoming path to $x_*$ missing $p$ with positive margin. The opposite test can be moved along a compact exterior path to a fixed small positive normal point and finally down the exterior interval to $4a$. Choose $a$ sufficiently small that the initial compact path misses $|x|\le3a$. The final normal piece does also. At $x_*$ the complete vertical determination exists on this path, with the same marking. The mixed equation in a disk times a thin path tube now gives the horizontal through-germ at $4a$ on $|x|<3a$. On the material piece it agrees with the given determination. In this and the following transports the thin tubes can be abstract path tubes. For disjoint compact traces the coefficient is holomorphic on the product, the square root can be chosen continuously, and the double Volterra series solves the Goursat problem uniquely. This needs no continuation through a characteristic pole.

The vertical trace at $x_*$ **cannot** be holomorphic through $t=0$. Here is the reason. Transport back along the fixed incoming path to a physical exterior point $P$ using the asserted through-germ, if it exists. The path misses $p$, and at any sufficiently small positive $t$ we have the required horizontal data on it from the complete opposite profiles. The mixed equation on this path times a little disk through $t=0$ gives the physical exterior vertical through-germ at $P$, up to the cosine sign. A change of that sign replaces a total by $2H-U$, with $H$ entire, so does not affect extendibility as a vector. The physical corner argument of NRS-6 now applies. In detail, carry the trace in the physical exterior to points near the reflected physical mate $-\bar p$, keeping a fixed margin from $p$ since $\Re p\ne0$. Complex conjugation with coordinate exchange for the two real-section entries supplies the other through-trace. Their Goursat rectangle has no diagonal and extends the physical meridian at the rim. A nonzero real component is real analytic there. Its lowest nonzero homogeneous term is harmonic at this off-axis point, with simple zero directions. Dividing by the appropriate power of the tangent coordinate in the blowup of the graph gives a simple implicit equation at the tangent direction, making the smooth wall analytic. This contradicts the choice of $p$.

## 2. Logarithmic expansion without a diagonal regularity assumption

Let $P_z=\partial_z^2+k^2$, and put
\[
 J_r=\sum_{m\ge0}\frac{(-r^2 P_z/4)^m}{(m!)^2},\qquad
 Q_r=-\sum_{m\ge1}h_m\frac{(-r^2 P_z/4)^m}{(m!)^2},
 \qquad h_m=\sum_{j=1}^m j^{-1}.
\]
On each small sector of a collision the expansion has the form
\[
                  U=J_r A+(\log r)J_r B+Q_r B.                  \tag{1}
\]
To justify its use, the needed noncharacteristic Cauchy data at $r_0\ne0$ have a $z$ disk substantially larger than $|r_0|$. Indeed fix $s$ strictly between $0$ and $4a$ and below $3a$, with a small disk about it avoiding the anchors and contained in the exterior and the through-disk. Start at the normal endpoints $s-\delta,s+\delta$ for $\delta>0$ arbitrarily small. Simultaneously translate both endpoints and the terminal pieces of the two disjoint stems by the same small complex displacement, keeping the earlier pieces fixed outside this disk. This can be done by $w\mapsto w+\eta\chi(w)$ for a smooth cutoff $\chi$ equal to one near the center, with $|\eta|\,\|\nabla\chi\|_\infty<1/2$ independent of $\delta$. Both paths stay disjoint, the horizontal data are available in the through-disk and the vertical data in the exterior. The Goursat germs along such stems vary by analytic continuation. For justification subdivide a deformation into close steps, so that traces of one color at consecutive steps are disjoint from those of the other color at either step. On their thin path neighborhoods uniqueness on overlaps identifies the germs, including the endpoint neighborhoods. A contractible family of translations thus gives one branch on a $z$ disk of radius independent of $\delta$ at $r_0=-e\delta$, together with its $r$ derivative. No uniform size bound on these Cauchy data as $\delta\to0$ is required.

The radial recurrence verifies (1) formally. The Wronskian of $J_r$ and $\log r\,J_r+Q_r$ is $1/r$ in commuting formal series in $P_z$, by the differential equation and its leading term. Thus at $r_0$ the inverse matrix is $r_0$ times the adjugate. This is also an analytic identity on successively smaller disks for $|r_0|$ sufficiently small compared with the initial radius. In fact on losing a radius $d\le1$, Cauchy bounds give
\[
 \|P_z^m f\|_{\rm smaller}
 \le \|f\|_{\rm larger}(2m)!\,d^{-2m}(1+k^2)^m.
\]
The factor $(2m)!/(m!)^2\le4^m$ and geometric convergence absorb the harmonic numbers and radial differentiation. Finite compositions of the displayed series are absolutely summable for small enough radii, by dividing the disk loss into fixed parts. This justifies the inversion and evaluation. The resulting $A,B$ give (1) by uniqueness at $r=r_0$ away from the singular axis. These expansions agree in overlaps on the $x<t$ side by uniqueness and the fixed logarithm there, and $B$ is independent of the additive constant in the logarithm. In particular they define one coefficient germ along the stated exterior interval. A positive diagonal meridian has square-zero increment operator $(C-I)^2$ on this branch. If $B$ vanishes as a germ the branch is regular and even in $r$.

## 3. Reflection through the mixed collision

Suppose $B$ extended along this interval through $s=0$. This includes the case that it vanishes as a germ anywhere on the interval. Take $s_0$ sufficiently small and positive. In (1), the expression
\[
                     (J_rB)(z),\qquad
       r=e(s_0-t)/2,\qquad z=(2p+e(s_0+t))/(2i)
\]
is holomorphic in $t$ on a neighborhood of $[0,s_0]$ by the Cauchy estimates just given. For $0<t<s_0$ close to $s_0$, the two configurations $(t,s_0)$ and $(s_0,t)$ have the same $z$ and opposite $r$. On passing by a half turn around the diagonal,
\[
                 U(s_0,t)=U(t,s_0)\ \pm i\pi(J_r B)(z).         \tag{2}
\]
Here the arguments of $U$ are given in the local normal coordinate. The sign depends on the bypass. The even terms, including $Q_rB$, cancel.

It matters which determination is used in (2). Choose $t_1<s_0$ sufficiently close to $s_0$ and $x_1<t_1$ in the same small collision chart. Use the vertical path from $4a$ to $t_1$ with a small detour below the normal line around $s_0$, staying to the right of $x_1$. For $x\le x_1$ this changes no value, since the detour retracts without meeting the horizontal leg. Next extend $x$ from $x_1$ to $s_0$ by a small upper detour about $t_1$ inside the collision chart. This gives the indicated half turn with no further winding. The full horizontal path can now be deformed to an upper semicircle $\gamma$ from $-a$ to $s_0$, disjoint from the chosen vertical path, and avoiding $[0,t_1]$. Indeed the upper open half-disk is free of the vertical stem, and the two fixed horizontal endpoints are disjoint from it. The deformations are in the through-disk. With this fixed $\gamma$ we can continue $t$ down the positive interval from $t_1$ to $0$ without meeting $\gamma$. Uniqueness on overlaps proves (2) along that interval, since its right-hand side is defined there by the original straight segments and the assumed extension of $B$.

At $t=0$ the right-hand side is holomorphic. In particular $U(t,s_0)$ there is obtained with the horizontal through-data and vertical stem ending at $s_0$ strictly away from $0$. Transport the resulting extension of $U(s_0,t)$ back to $x_*$ along $\gamma$, using the known values on $\gamma$ for any sufficiently small positive $t$. The two traces stay disjoint on a fixed final disk about $0$. This gives a through-extension of the vertical trace at $x_*$, contradicting §1.

Consequently even the coefficient $B$ has an actual obstruction at $p$. All arguments used vector entries of the true continued field and allowed separate cosine determinations. No statement identifies this mixed determination at $x=t$ with the genuine physical regular axis.

## Limit of the implication

For a discrepancy in N264 the $j$ product is regular on a disk about $p$ in both variables. It represents the arriving $i$ determination when *both* arguments lie in the comparison components, and gives through-data at a fixed opposite test. In §3 one argument was brought instead from the true exterior of $i$. The two paths need not be continuations within the same component of the comparison. The singular coefficient therefore cannot simply be declared zero by NRS-8. Similarly the proof supplies no uniform Brownian clock or slope estimate giving a price for all such mixed collisions. It works for analytic entire half-sums with a sign-changing cosine component even in the presence of a smooth added incident wave. Thus by itself it does not supply the required pure-plane separation.
