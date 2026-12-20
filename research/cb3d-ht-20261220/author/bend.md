# A geometry-independent transverse constraint on the whole physical zero wall

The full three-dimensional CB problem uses the coefficient-one plane at the preassigned frequency and its complete complex FF4 column. We prove a quantitative obstruction to the half-turn search that also applies to arbitrary competitors, without requiring any graph, curvature or regularity bounds on the competing family. We do not conclude general uniqueness.

## 1. Statement and relation to prior work

Use a fixed enclosing unit ball, $K\ge1$ the dimensionless wavenumber, $p=e^{iKd\cdot x}$, $|d|=1$. For any bounded set $D$ write $h_D(n)=\sup_{\bar D} n\cdot x$. Let
\[
 U=p+v,\qquad
 v(x)=\int\frac{e^{iK|x-y|}}{4\pi |x-y|}\,d\mu(y),\qquad
 F(\omega)=\int e^{-iK\omega\cdot y}\,d\mu(y).
\]
Here $\mu$ is a finite complex measure supported on a compact set $D\subset\bar B_1$. We require the physical energy identity
\[
          2\Im F(d)=\frac K{8\pi^2}\|F\|_{L^2(S^2)}^2.               \tag{102}
\]
For the present applications it holds by Green's identity. In particular the exterior Dirichlet solution for a smooth body inside the ball has this form with measure minus its outward pressure times area. To see (102), the imaginary flux of the total is zero on a large sphere. The scattered flux tends to $K\|F\|^2/(16\pi^2)$, the incident flux is zero and the imaginary cross term is $-\Im F(d)$ by testing the source representation with $\bar p$. The latter sign follows from $(\Delta+K^2)v=-\mu$ distributionally, or the bilinear Green formula with $\bar p$. The same calculation applies to a Lipschitz Dirichlet body with a finite pressure measure.

Suppose a second bounded open body $D'$ in $B_1$ has zero trace of $U$ on the exposed part of its boundary in the unbounded common fluid of $D,D'$, wherever the boundary is disjoint from $D$. For this statement require pointwise vanishing at such points in the closure of that component. It suffices that the actual far fields agree when $D$ is a Dirichlet body and $D'$ a legal smooth competitor: Rellich, continuation in the unbounded component, then continuity from the fluid give the assertion. For the half-turn problem we will also take a Lipschitz union for $D'$.

There is a numerical constant $c>0$ such that for any unit $n\perp d$ with
\[
        \delta=\min(1,h_{D'}(n)-h_D(n))>0
\]
one has
\[
     \log\!\big((2+K)(2+\|\mu\|_{\rm TV})\big)\ \ge\ c K\delta^3 .   \tag{103}
\]
It suffices to have the zero condition at first contacts along the curves constructed in §3. In particular (103) has **no regularity constant for either body**. It is uniform over all directions, all topologies and all other components of joint fluid. As usual a prescribed physical $k$ and a housing of radius $a$ give $K=ka$ by similarity, with support distances divided by $a$. The dimensionless pressure mass is then the physical one divided by $a$.

The power in (103) also occurs in [R464](../baseline/R464.md) under analytic reference assumptions. [R405](../baseline/R405.md) uses smooth support charts with uniform bounds. We use the idea of proper projection from [R370](../baseline/R370.md) but replace straight longitudinal continuation by an explicit curved family. The latter change is important even for polynomially bounded mass: at very large forward distance the attenuation of a *straight* vertical complex shift need not beat the available mass. The cutoff argument in [R2213](../baseline/R2213.md) motivates the use of the real far-zone bound. Below we need this bound for both radial signs. No assertion from a rejected historical draft is used.

## 2. Real bounds on two radial lifts

We can assume throughout that $Q=\|\mu\|_{\rm TV}\le e^K$, since otherwise (103) holds. Translate the origin by any bounded real amount, say at most five, perpendicular to $d$. It suffices to assume $|y|\le6$ below. The new column is the old one times a unit angular phase equal to one at $d$, so (102) persists.

For real unit $\omega$ and real $r$ of either sign use the analytic radial lift of $v(r\omega)$ from infinity: in the distance kernel take
\[
      D_y=r\sqrt{1-2\omega\cdot y/r+|y|^2/r^2}
\]
with the square root near one. Thus for $r<0$ the distance in this formula is negative. For some fixed $r_*>1$ and $C$,
\[
          |r e^{-iKr}v(r\omega)|\le C(2+K)^2,\qquad |r|\ge r_* .    \tag{104}
\]
Here and later the negative lift denotes the continuation of the indicated layer, with no change in $\mu$.

Indeed for large fixed $|r|$ the normalized integrand is a holomorphic function of $\omega\cdot y$ in $|\omega\cdot y|\le 18$, with modulus bounded there by $C e^{C K}$ since $D_y-r=O(1)$. This is uniform up to $r=\infty$, where the normalized field is $F/(4\pi)$. A Taylor polynomial of degree $m$ has uniform error $C e^{C K} 3^{-m}$ on the real range, including integration against $\mu$ by increasing $C$. Restrictions of polynomials of degree $m$ contain only harmonics through $m$. The $L^2$ norm of each spherical row of degree $l$ above $m$ is bounded by the same error with a constant. Taking $m=l-1$ and using the addition theorem for evaluation, the sum above degree $A K$ has supremum at most one for a fixed sufficiently large $A$, both at infinity and on the stated real radii. Consequently
\[
           \|F\|_\infty\le C(2+K)\|F\|_2+C .
\]
By (102), $\|F\|_2\le C$.

Each row at positive radius of $r v$ is its limiting coefficient in $F/(4\pi)$ times a scalar $u_l(Kr)$ satisfying
\[
 u_l''+(1-l(l+1)/t^2)u_l=0,\qquad
 u_l=e^{it}(1+O(t^{-1})),\quad u_l'=e^{it}(i+O(t^{-1})).
\]
This follows by angular separation and the outgoing condition, or by the finite outgoing spherical Hankel polynomial. For the latter, substitute $u_l=e^{it}\sum_{j=0}^l a_j t^{-j}$, $a_0=1$,
$2i(j+1)a_{j+1}=(j(j+1)-l(l+1))a_j$. Thus $u_l(-t)=\overline{u_l(t)}$ for real $t$. The normalized formula continues to the other sign by analyticity in $1/r$ near zero of both the integral and the finite polynomial. For $t>0$ the quantity
\[
             |u_l'|^2+(1-l(l+1)/t^2)|u_l|^2
\]
has derivative $2l(l+1)|u_l|^2/t^3\ge0$ and tends to two. For $l\le AK$ and $|r|\ge r_*$ sufficiently large this bounds $|u_l(Kr)|$ by two. Sum the low rows by the addition theorem and use the estimated tail, proving (104).

## 3. Fibers and the near part of the contour

Take coordinates with $n$ first, $d$ third and the origin translated transversely to put $h_D(n)=0$. We may translate also in the second coordinate by any $u\in(-2,2)$, so a source has coordinates $(y_1,y_2,y_3)$ with $y_1\le0$ and $|y|\le6$. Set
\[
 \alpha=49/100,\quad L=10^5,\quad
 g(z)=\left(1+\frac{z+\sqrt{z^2+L^2}}{L}\right)^\alpha,\qquad
       X_T(z)=(a+Tg(z),0,z),\qquad \delta/4<T<4,\quad a>0.                   \tag{105}
\]
We suppress the parameter $a$ in $X_T$; here it is a free additive offset unrelated to a housing radius. In the original frame the second coordinate is $u$. Branches are positive for real $z$. We use a contour symmetric about the real line. It is enough to control the lower side $z=s-it$, $t>0$, for $U^+=U$ with its continued distance and the upper side for $U^-(X)=\overline{U^+(\bar X)}$. For this proof write
\[
       D_y(z)=\sqrt{(z-y_3)^2+(a+Tg(z)-y_1)^2+y_2^2} .
\]
Use the branch positive on the real line. Along bounded real intervals and far upstream we use $t=\eta\delta$ for fixed sufficiently small $\eta>0$. Far downstream we use $t=s/10$. The transition will be on a **fixed** compact positive $s$ interval, where $t$ can vary from $\eta\delta$ to $s/10$. All constants in the proof are numerical, even when large.

For the fixed interval and near part, write $p_1=s-y_3$, $a+Tg(s-it)-y_1=b-i v_1$. For $s\ge0$ and $t\le s/10$ or for arbitrary $s$ and $0\le t\le\eta\delta$, $J=\Re\sqrt{(s-it)^2+L^2}$ satisfies $J\ge|s|$ (by squaring, with the positive branch). The argument of the power in (105) has real part $(L+s+J)/L$ and negative imaginary part of magnitude $t(1+s/J)/L$. Consequently $b\ge a+T$ by $\Re (x-iq)^\alpha\ge x^\alpha$ for $x>0,q\ge0$, as follows by differentiation in $q$. Also $v_1\ge0$. For $s\ge0$ we have
\[
  \frac{v_1}{b}
       \le \tan\!\left(\alpha\arctan\frac{t}{s+L/2}\right)
       \le \frac{\alpha t}{s+L/2}.                                  \tag{106}
\]
Indeed $(s+L/2)(1+s/J)\le L+s+J$, and convexity of tangent gives the last inequality. At $s<0$ the upper bound $\alpha t/L$ suffices. We also have $v_1/t\le 1/100$ throughout these ranges: bound $\Re g\le 4(1+s_+/L)^\alpha$ directly from the formula and use (106) for $T\Re g$ instead of $b$. These estimates extend to the limit from positive $t$.

On the indicated region $D_y^2$ has positive real part. For small $t$ this follows from $b>\delta/4$ and the last bound on $v_1/t$. For $t\le s/10$ we only use larger $t$ at $s\ge100$ where $p_1\ge s-6$. To estimate the attenuation put $D_y=A_1-i B_1$ with $A_1>0$. Squaring and eliminating $A_1 B_1=p_1 t+b v_1$ gives
\[
 (t^2-B_1^2)(t^2+A_1^2)=
 t^2\{b^2+y_2^2-2p_1 b(v_1/t)-(b^2+t^2)(v_1/t)^2\}.                \tag{107}
\]
The braces dominate $c b^2+y_2^2$ with $c>0$. For $s\ge0$, divide the subtracted terms by $b^2$ and use
\[
    2(s+6)\frac{\alpha}{s+L/2}+10^{-4}
       +\left(\frac{\alpha t}{s+L/2}\right)^2 <0.99 .
\]
For $s<0$ use $p_1\le6$ and the small-$t$ estimates. On any fixed compact $s$ interval, $t\ge\eta\delta$ thus gives
\[
             \Im(D_y-z)=t-B_1\ge c'\delta^3,\qquad |D_y|\ge c'\delta.
                                                                    \tag{108}
\]
Here $t^2+A_1^2\le C(1+b^2)$ and $|B_1|<t$. For $s\le-100$ with $b\le |s|$ the quantity $p_1+b v_1/t$ is negative, so $B_1<0$. For $s\le-100$ with $b>|s|$, $t^2+A_1^2\le C b^2$. This proves the first bound upstream too. Branches are holomorphic in a neighborhood of every closed truncated region under consideration by strict separation and (105). The estimates hold uniformly over the real fiber parameters.

Thus on the near and upstream lower contour
\[
       |e^{-iK z} v(X_T(z))|\le C Q\,\delta^{-1} e^{-c'K\delta^3}.    \tag{109}
\]
The forward estimate for arbitrarily large $s$ must still be proved. Using (109) outside its stated range could invalidate properness of the projection.

## 4. The whole downstream contour

For $z=s-is/10$ and $s$ above a fixed large $S$, first consider $a\ge s^{2/3}$. Then (107) directly gives $t-B_1\ge c s b^2/(s^2+b^2)\ge c' s^{1/3}$, and $|D_y|\ge c s$. The modulated integral is smaller than one for $S$ sufficiently large since $Q\le e^K$. For $0<a<s^{2/3}$ put
\[
       l=1/z,\qquad w=(a+Tg(z))/z,\qquad D_0=z\sqrt{1+w^2}.
\]
The square roots here are those near one after removal of $z$. Uniformly in $a,T$, $\Re l,\Im l$ are comparable to $1/s$ and $\Re w,\Im w$ to $W=a/s+T s^{\alpha-1}$, all positive. Moreover
\[
    \Im(D_0-z)\ge c_0 s W^2\ge c_0 T^2 s^{-1/50}.                               \tag{110}
\]
Indeed $g(z)=(2z/L)^\alpha(1+O(s^{-1}))$ there and $2\alpha-1=-1/50$. For the lower bound apply (107) with $y=0$, $b=a+T\Re g\asymp s W$ and $t=s/10$. We fix $S$ large after all numerical constants in this downstream argument. Choose the contour height $\eta\delta$ up to $S$ and interpolate continuously to $s/10$ from $S$ to $2S$, using §3 up to $2S$.

Consider the function of two independent complex variables
\[
 \begin{split}
  A_y(l,w)&=\sqrt{(1-l y_3)^2+(w-l y_1)^2+l^2y_2^2},\\
  E_y(l,w)&=(A_y(l,w)-\sqrt{1+w^2})/l,\\
  H(l,w)&=\int (4\pi A_y(l,w))^{-1} e^{iK E_y(l,w)}\,d\mu(y).
 \end{split}                                                       \tag{111}
\]
They are holomorphic on a fixed small bidisk (the quotient is removable) and $H=e^{-iK D_0}v(X_T(z))/l$ at the indicated arguments. The branches agree there by taking $s$ large and moving from real $z=s$ down the vertical segment. On the real bidisk,
\[
                     |H|\le C(2+K)^2                              \tag{112}
\]
by (104) with $\omega=(w,0,1)/\sqrt{1+w^2}$, $r=\sqrt{1+w^2}/l$. This requires **both** radial signs.

To evaluate $H$ at the desired point take the complex line
\[
        l_\xi=\Re l+\xi\Im l,\qquad w_\xi=\Re w+\xi\Im w,
       \qquad |\xi|\le R_s=s^{1/4},\quad \Im\xi\ge0 .
\]
Since $W=O(s^{-1/3})$, it lies in the small bidisk for $S$ large. We claim uniformly on this half-disk
\[
                \Im E_y(l_\xi,w_\xi)\ge -C |w_\xi|^2 .             \tag{113}
\]
In fact at $w=0$,
\[
 E_y(l,0)=-y_3+
       (y_1^2+y_2^2)\frac{l}{A_y(l,0)+1-l y_3}.
\]
The fraction is real on the real line with real part of derivative uniformly positive near zero. Its imaginary part is nonnegative for $\Im l\ge0$. The coefficient of $w$ in $E_y$ is $-y_1/A_y(l,0)$. The reciprocal has positive real part bounded below and imaginary part bounded by $C\Im l$ for $\Im l\ge0$. Along the line,
\[
       |\Re w_\xi|\Im l_\xi\le C (R_s/s)\Im w_\xi .
\]
Thus $\Im(w_\xi/A_y(l_\xi,0))\ge0$. Since $y_1\le0$ the linear contribution has the favorable sign. The uniform Taylor remainder gives (113).

On the semicircle (111)–(113) bound $\log |H|$ by
\[
          C+\log(2+Q)+C K R_s^2 W^2.
\]
On its diameter we have (112). The harmonic measure of the arc at $\xi=i$ is $O(1/R_s)$, by scaling and the gradient estimate after odd reflection at the center of the diameter. Applying the subharmonic maximum principle gives
\[
 \log |H(l,w)|
    \le C+2\log(2+K)
     + C s^{-1/4}\log(2+Q)+C K s^{1/4} W^2.           \tag{114}
\]
For a zero of $H$ the inequality is automatic. This interpolation is only in the analytical representation of the one fixed field.

Put $M=\log((2+K)(2+Q))$. Suppose $M\le c_* K\delta^3$ for a sufficiently small numerical $c_*>0$. From (110),(114), $T\ge\delta/4$, $\delta\le1$, and $v=l e^{iK D_0}H$, we get on the downstream lower contour
\[
      \log |e^{-iKz}v(X_T(z))|
         \le C+2\log(2+K)-\log s-c_1 K T^2 s^{-1/50}.              \tag{115}
\]
Indeed $M s^{-1/4}\le 16 c_* K T^2 s^{-1/50}$ and the last error in (114) divided by $K sW^2$ is $O(s^{-3/4})$. First take $S$ large and then $c_*$ small.

For $s\ge(2+K)^5$ (115) is negative for large $K$. Up to this point its last negative term has magnitude at least $c_2 K \delta^2(2+K)^{-1/10}$, which dominates $\log(2+K)$ since $\delta^3\ge\log(2+K)/K$ for $c_*\le1$. Bounded $K$ are ruled out by decreasing $c_*$. Likewise (109) is strictly less than one since $\log(1/\delta)\le\log(2+K)$ and the constants on the near contour are fixed. This proves that $U^+$ has no zero on the entire lower contour. Reflection gives the corresponding assertion for $U^-$ on the upper one.

## 5. Projection and contradiction

For fixed $K,Q,\delta$ truncate at $\Re z=\pm S'$ for sufficiently large $S'$. On the two closing vertical segments, $|D_y|\ge c S'$ uniformly. Along their lower halves (107) still gives $\Im(D_y-z)\ge0$ all the way to the real line, so $|e^{-iKz}v|\le C Q/S'<1$. Use the reflected estimate on the upper halves. Consequently no common zero is on the boundary of the bounded contour for any real $(T,u,a)$ in the connected box of (105). Common zeros inside it are finite at each parameter: $U^+$ is holomorphic through the closure and is not identically zero. Both totals are jointly holomorphic locally including in the complexified parameters, using the reflected function with conjugated parameters for the second. This follows from strict separation in §3 on the compact region and the uniform finite measure. Translations of the second coordinate simply subtract $u$ from the second source coordinate in the kernel.

The real parameters with a common zero inside form a closed locally real analytic subset of the box. Closedness follows by compactness and absence of boundary common zeros. At a parameter with common zeros, isolate each in a small disk with $U^+\ne0$ on its circumference. At nearby parameters no other common zeros can occur by compactness. Form the monic polynomial of all $U^+$ roots in each disk by integrating powers of $z$ against its logarithmic derivative and Newton's identities. The product of $U^-$ over these roots is holomorphic, including multiple roots. For example, it is the determinant of $U^-$ applied to the companion matrix by the Cauchy integral on the disk boundary. The product over disks is a single local analytic equation. A subset so described which contains a real open set is the whole box: at any relative boundary point of its interior the local equation vanishes on an open set and hence on a connected neighborhood, a contradiction.

There is such an open set. Points of the open $D'$ with first coordinate greater than $3\delta/4$ give one by letting $0<a<\delta/8$ and projecting $(x_1,x_2,x_3,a)\mapsto((x_1-a)/g(x_3),x_2,a)$ in the shifted first coordinate and original second coordinate. Indeed $1\le g(s)\le2$ for $|s|\le1$, the first coordinate is at most two, and the projection is a submersion. Each corresponding real fiber first hits $\bar D'$ coming from $s=-\infty$, while its first coordinate stays positive and therefore outside $D$. At this first point the zero condition holds. Its real $s$ is inside the contour. This argument does not identify physical fields in any bounded component of joint fluid.

This is impossible. At fixed $K,Q,S',T,u$ take $a$ arbitrarily large. On the compact truncated region $D_y=a+O(1)$ in modulus and with bounded imaginary part, uniformly in $y$. Both continued scattered terms are then $O(1/a)$, whereas the moduli of both planes are bounded below by positive constants independent of $a$. Thus the fiber there is empty. This proves (103).

## 6. Consequences for the real search

For any two original equal-column competitors supported in the unit housing, (103) gives
\[
 \max_{n\perp d,\ |n|=1}(h_B(n)-h_A(n))_+
 \ \le C\left(\frac{\log((2+K)(2+\|q_A\|_{L^1(\partial A)}))}{K}\right)^{1/3}.
                                                                    \tag{116}
\]
The removed truncation costs at most a factor two. This assertion does not require any bound on the other pressure. If $\|q_A\|_1$ is large one may also use the local volume norm: in a fixed ball containing the housing with clearance,
\[
                  \|q_A\|_1\le C(1+K^2)\|U_A\|_2 .
\]
Indeed for the zero extension, each positive and negative part of each real component gives a nonnegative distribution under $\Delta+K^2$, by the convex smoothing argument in [inner-gap.md](inner-gap.md). On a smooth wall their signed differences give the actual real and imaginary conormals. Bound the masses on the housing with a fixed smooth nonnegative cutoff equal to one there. No sign is assumed for either full component. Thus an arbitrary competing family with even a fixed positive transverse support gap requires exponential amplification on the smaller-support side.

For the half-turn radial or toroidal crossing tests with connected common exterior, equal data glue to the actual total in the exterior of $C=A\cap B$, as in inner-gap.md, and this solution is zero on both complete outer faces of $O=A\cup B$ as well as on the seams. Consequently (103) applies with **$D=\bar C$ and $D'=O$**, even though neither envelope is an original body. The pressure measure bound just proved holds for $C$ by the same argument in the Lipschitz weak equation. Equivalently the glued solution has bounded gradients near the ridge for each fixed smooth pair and the conormal measure has no edge contribution by excising a tube and letting its radius tend to zero. On $G_C=G_A\cup G_B$ the volume norm is bounded by the sum of the two physical volume norms. Thus, writing $R$ for the given half-turn, we have simultaneously for all $n\perp d$ under (T)
\[
 0\le h_O(n)-h_C(n)
 \le C \left(\frac{\log((2+K)(2+\|U_A\|_{L^2(B_3\cap G_A)}))}{K}\right)^{1/3}.
                                                                    \tag{117}
\]
Here the housing ball is centered on the rotation axis, so both original norms agree. For a radial pair star-shaped about its center, the norm is $O(1)$ uniformly in all derivatives, by the radial multiplier in §1 of [ray.md](ray.md): use that proof at frequency $K$, with source norm $O(K)$ supported in a fixed annulus. The positive integral there contains $K^2\|U_A\|^2$ on $B_3\cap G_A$, and the right side is bounded by the square root of the energy times $O(K)$.

In the transverse graph templates the left side is **strictly positive for each direction**. Equality would give a point of $\bar C$ maximizing that direction on both smooth bodies, so a common point with equal outward normals, contrary to transversality. The estimate therefore obstructs designs with materially protruding outer parts even if $h_A=h_B$ identically in all the measured transverse directions. It is uniform when only the size and pressure are controlled and all slopes or curvatures vary. For example, if a sequence of positive radial pairs has a transverse direction in which the support of the larger envelope exceeds that of the smaller by a fixed fraction of the housing radius, the sequence cannot solve (T) for unbounded dimensionless size, with no regularity at all imposed on its limits. Neither a positive gap for each single pair nor this asymptotic estimate proves impossibility at every finite size. An exposure restricted to a bounded joint-fluid component would not suffice for the argument.
