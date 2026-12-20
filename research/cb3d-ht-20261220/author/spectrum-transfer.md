# A formal wall identity at one crossing point forces an exact physical patch

**Problem and scope.** For the [original three-dimensional CB problem](../problem.md), fix any $k>0$, unit direction $d$, the unique coefficient-one incident wave $p(X)=e^{ikd\cdot X}$ and the full complex FF4 column. This is an author result on actual exposed matches. In particular it tests the two [half-turn templates](core.md). It does not assert uniqueness for arbitrary smooth materials. The hypothesis below is on **one wall at one point**. There is no assumption of a true or formal analytic graph on either side, and no mirror symmetry is needed.

## 1. The test

Suppose two legal materials $A,B$ have equal columns and a transverse crossing at $P$ whose local common fluid sector belongs to the unbounded common component $E$. Translate $P$ to zero. Let $N_A,N_B$ be the two outward unit normals there. Let $e$ be the normalized projection of $N_A$ onto the tangent plane of $B$, and $t$ a unit tangent to the seam. Put
\[
      \alpha=\arccos(e\cdot N_A),\quad
      \beta=\pi/2-\alpha,\quad q=\pi/(2\beta),\quad
      \ell_m=\log(e_{\rm nat}+m),\qquad
      M_m=(m!\,\ell_m^{\,m})^{1/q},                                        \tag{T1}
\]
where $e_{\rm nat}$ is the natural exponential base. In particular $q=1$ at right angles. Use normal graph coordinates for $A$, with graph $h(Y)$ over its tangent plane. Write the other wall in the independent rigid frame
\[
           X=z e+s t+yN_B,\qquad \partial B:\ y=b(\xi),\qquad \xi=(z,s).
\]
Both graphs start in order at least two. Let $T_{m-1}$ be Taylor truncation at the origin. The hypothesis on $A$ is
\[
    |h(Y)-T_{m-1}h(Y)|
       \le C^{m+1}M_m |Y|^m
                 \quad(m\ge1,\ |Y|<r_0).                                   \tag{T2}
\]
At right angles, ordinary Gevrey-2 control near the point is sufficient. No uniformity in the base point of a Taylor expansion is required. The true $B$ wall initially has only the smoothness required in the question.

Then the following conclusions hold.

1. The homogeneous Taylor coefficients of $b$ of degree $m$ have unit-sphere bounds $C_1^{m+1} M_m$, and
   \[
       |b(\xi)-T_{m-1}b(\xi)|\le C_1^{m+1}M_m|\xi|^m                         \tag{T3}
   \]
   on the local **exposed** side, including its rim by limits. This estimate holds up to tangential approaches to the seam. No estimate is asserted on the hidden side of $B$ away from the point.
2. Let $\mathcal P$ be a real analytic germ in the two base coordinates and finitely many of the following variables at their values at zero:
   \[
      D_\xi^\gamma b(\xi),\quad
      \Re D_X^\lambda U_B(X(\xi,b(\xi))),\quad
      \Im D_X^\lambda U_B(X(\xi,b(\xi))).                                 \tag{T4}
   \]
   These are true full-wall values of all indicated own-fluid derivatives. In particular the wall pressure, its tangential derivatives and analytic geometric expressions in the graph derivatives can be used. If the result of substitution has **zero full formal jet at zero**, it vanishes identically on the local exposed side of $\partial B$. The conclusion is an exact equality on a relative open sheet, even if the Taylor series in (T4) diverge.

For example, in either template it is impossible for the Gaussian curvature of this $B$ graph to vanish to infinite order at the point. Indeed the graph expression $\det D^2 b/(1+|\nabla b|^2)^2$ is analytic in finite graph jets. A zero jet would imply an open piece of zero curvature, contradicting [one-patch.md](one-patch.md), §1. Similarly the formal tangency at one point to a specified infinitesimal rotation implies a true locally rotational patch, giving all the exclusions for real patches with their respective hypotheses. The condition can concern the pressure as well as the geometry. See §8 below.

This result removes the requirement of convergence of the second formal graph from [spectrum-germ.md](spectrum-germ.md). The transverse coordinate of an edge point can be highly singular for the zero equation of the other field. The proof allows arbitrarily high but finite first orders, and allows the leading pressure polynomial to vanish on the projected inward ray.

## 2. The physical jet and the analytic caps

Let $u=U_A$. The true fields have the same jets at zero by Rellich and unique continuation on $E$, then smooth limiting derivatives from the common sector. On the exposed $B$ graph $u=0$ and its derivatives there agree with the one-sided derivatives of $U_B$. No other common fluid is used. Let $\widehat F(z,s,y)$ be the formal Taylor series of $u$ in the displayed $B$ frame, and $\widehat b$ that of $b$. We have
\[
      \widehat F(\xi,\widehat b(\xi))=0,\qquad
      \widehat D(\xi)=\widehat F_y(\xi,\widehat b(\xi))\not\equiv0 .         \tag{T5}
\]
For the second assertion, the actual $u$ has finite vanishing order at the smooth own wall by [spectrum-point.md](spectrum-point.md), §§2,5, or [edge.md](edge.md), §1. Nontriviality follows from the end behavior and connected own exterior. The first homogeneous term $H$ of $\widehat F$ is harmonic and has zero trace on $y=0$. Then $\partial_y H(\xi,0)$ is a nonzero polynomial, since a harmonic polynomial with both zero data on that plane is zero by the normal recursion. This polynomial is the leading term of $\widehat D$. The proof never assumes a nonzero first derivative at the point.

Here are the exact ingredients of the analytic-cap construction [spectrum-germ.md](spectrum-germ.md), §§2–4,7. They require only the one-point condition (T2) on $A$, with no input concerning the second wall. Set
\[
              n_j=2^j,\qquad r_j=\delta(n_j\ell_{n_j})^{-1/q}
\]
for fixed small $\delta>0$. Successive radii have ratios bounded above by a number less than one and below by a positive number. There are analytic functions $v_j$ on complex balls of radius $a r_j$ centered at zero such that, after fixed shrinks of $a$,
\[
 \begin{split}
  &|v_j|\le C,\qquad |v_{j+1}-v_j|\le C e^{-c n_j}\quad (|X|<a r_j),\\
  &|v_j-u|\le C e^{-c n_j}
                     \quad (|X|<a r_j,\ X\in\overline{G_A}\text{ real}),\\
  &T_m v_j\longrightarrow T_m\widehat F\qquad(m\text{ fixed}).              \tag{T6}
 \end{split}
\]
The difference bound uses only the portion of the ball where both functions are defined, which is obtained by the stated fixed shrink. All fixed derivatives of $v_j$ are uniformly bounded on a smaller ball, by telescoping and Cauchy. Any fixed number of derivatives of the consecutive differences have the same exponential bound with a smaller exponent. In particular each fixed Taylor coefficient converges exponentially.

To specify the dependence, the construction replaces $h$ by $T_{n_j-1}h$ with error $O(e^{-c n_j})$ and a uniform analytic graph bound $C|Y|^2$ on complex balls of size $4r_j$. It solves the local correction with zero data on the approximating graph and compares via a small-ball barrier to a smooth extension of $u$. A uniform analytic extension of the corrected field is proved there by flattening at scale $r_j$ and a factorial derivative induction. The overlap of two successive caps in a real box yields the exponentially small complex difference by polynomial extrapolation. The Taylor limits are checked against the real solution, without differentiating a small real error across a changing wall. The second line of (T6) includes any strip where the real point lies outside the approximating fluid by at most $C e^{-c n_j}$. There one joins vertically to the approximating graph and uses the smooth true zero trace and the bounded gradient of the analytically extended cap. No true field behind its wall is used for identities.

We will use two elementary consequences on shrinking balls. They apply also with a parameter in a fixed complex disk provided all bounds are uniform there. Suppose $a_j$ is bounded and holomorphic on balls of radius $a r_j$ and successive differences have the first-line bound in (T6), on balls after a fixed shrink. The coefficient of degree $m$ of the Taylor limit along any complex unit direction is bounded by $C_2^{m+1}M_m$. Indeed Cauchy and telescoping cost at most
\[
           C_3^{m+1}\left(1+\sum_j e^{-c n_j}(n_j\ell_{n_j})^{m/q}\right).
\]
Use $\ell_u\le\ell_m+u/(e_{\rm nat}+m)$ to absorb the growth of $(\ell_u/\ell_m)^{m/q}$ into $e^{cu/3}$ for large $m$, and then maximize $u^{m/q}e^{-cu/3}$ and sum the remaining exponential. The claimed bound follows from $m!\ge(m/e_{\rm nat})^m$, with small orders absorbed.

Second, if every limiting coefficient is zero, then $|a_j|\le C e^{-c' n_j}$ on a smaller ball of radius $a' r_j$. Indeed the contribution of a coefficient of order $m$ there is bounded by $C\sum_{l\ge j} e^{-c n_l}(C' a' r_j/r_l)^m$. For $m\le\epsilon n_j$, use $\log(r_j/r_l)\le C_4(l-j)$ and $n_l=2^{l-j}n_j$ to bound this by $C e^{-c n_j/2}$ for sufficiently small $\epsilon$. Sum these orders and use the original analytic ball bound for the geometric tail. This argument, called the zero-coefficient estimate below, is uniform over complex unit directions.

## 3. Formal coefficients of an arbitrary smooth second graph

Choose real lines $s=\lambda z$ in the parameter plane. By (T5), on a fixed small complex disk of $\lambda$ around some real value,
\[
       \widehat D(z,\lambda z)=z^h(d(\lambda)+O(z)),
                    \qquad |d(\lambda)|\ge d_0>0 .
\]
Here $d$ is the nonzero leading polynomial evaluated at $(1,\lambda)$, and $O(z)$ in a formal equation designates terms of order at least one. Choose an integer $p>h$ with $p\ge2$ and write
\[
       \widehat b(z,\lambda z)=P(z,\lambda)+z^p\widehat w(z,\lambda),
                     \qquad w_0(\lambda)=\widehat w(0,\lambda),
\]
where $P$ is the truncation below degree $p$ in $z$. Then
\[
   \widehat F(z,\lambda z,P+z^p w)
         =z^{p+h}\big(d(\lambda)(w-w_0(\lambda))+O(z)\big).                \tag{T7}
\]
Indeed subtract the identity on $\widehat b$, and use the derivative series and $2p>p+h$. Coefficients are polynomial in $\lambda,w$ at each fixed degree.

To realize the coefficient estimates without assuming convergence of $\widehat F$ or $\widehat b$, let $f_j=v_j(z,\lambda z,P+z^p w)$ and set
\[
       L_j(z,\lambda,w)=
           z^{-(p+h)}( f_j - T^{(z)}_{p+h-1}f_j).
\]
Only the Taylor terms in $z$ through the indicated **fixed** degree are subtracted. On $|z|<a' r_j$, for $\lambda$ in the fixed disk and $w$ in a fixed disk containing the unit neighborhoods of $w_0(\lambda)$, these are bounded holomorphic functions with exponentially small consecutive differences on a smaller such domain. Indeed $f_j$ has bounded derivatives of every fixed order on these domains by (T6). The divided remainder uses a fixed order derivative, and the cost in the difference bound is at most a fixed power of $r_j^{-1}$. By (T7) and (T6) one has
\[
       L_j(z,\lambda,w)=d(\lambda)(w-w_0(\lambda))+O(r_j+e^{-c'n_j})
\]
uniformly there, with the same convergence for the $w$ derivative on a smaller disk. For all large $j$ the unique root in $|w-w_0(\lambda)|<1/2$ is holomorphic in $z,\lambda$ by Rouché and the implicit function theorem. Denote it by $w_j$. Two consecutive roots differ by $O(e^{-c'n_j})$ on their common smaller domain. Indeed the divided difference in $w$ differs uniformly little from the nonzero $d(\lambda)$ on this convex disk. For each fixed order the Taylor limits are the coefficients of $\widehat w$ by the triangular implicit recursion with that nonzero linear coefficient. This last assertion also follows by passing to the coefficient limits in the normalized equation.

The first estimate of §2 for $P+z^p w_j$ now bounds the degree $m$ coefficient of $\widehat b(z,\lambda z)$ by $C^{m+1} M_m$ on a fixed real interval of $\lambda$. This coefficient is a polynomial of degree at most $m$ in $\lambda$. Polynomial extrapolation to the complex unit disk costs at most another constant to the power $m+1$ by the Chebyshev formula. Cauchy bounds its individual coefficients. Homogenizing and absorbing $m+1$ proves the claimed bound on every complex unit direction of the graph plane. There is no loss in the Gevrey exponent from a pressure zero of high order.

## 4. The real error is controlled even up to tangency

Put $b_j=T_{n_j-1}b$, now the actual Taylor polynomials in both base variables. On a complex ball of radius $a_4r_j$ with $a_4>0$ small these satisfy
\[
      |b_j(\xi)|\le C|\xi|^2,\qquad
      |b_{j+1}(\xi)-b_j(\xi)|\le C e^{-c n_j}.                              \tag{T8}
\]
This follows by the coefficient bound and summation, since $m\le2n_j$ in that difference and $|\xi|(m\ell_m)^{1/q}$ is uniformly small there. All fixed derivatives have bounded norms on a smaller ball by telescoping, and preserve exponential difference estimates. The compositions $a_j(\xi)=v_j(\xi,b_j(\xi))$ have the hypotheses of the zero-coefficient estimate by (T6), (T8) and (T5). Hence
\[
                       |v_j(\xi,b_j(\xi))|\le C e^{-c n_j}                 \tag{T9}
\]
on a smaller complex ball. For real $\xi$ on the exposed part, $v_j(\xi,b(\xi))$ has the same bound by (T6) and the exact physical zero. Define in a full real base neighborhood of size $a_5 r_j$,
\[
        \Delta_j=b-b_j,\qquad
        D_j(\xi)=\int_0^1 (v_j)_y(\xi,b_j+\lambda\Delta_j)\,d\lambda .
\]
For $a_5$ small the graph arguments stay in the analytic cap ball over this entire real neighborhood. Thus $|\Delta_jD_j|\le C e^{-c n_j}$ on the exposed part. Dividing by $D_j$ pointwise would be unjustified.

Instead choose an inward direction $v$ in the base of the exposed graph at the crossing with the leading homogeneous polynomial of $\widehat D$ nonzero on $v$. Such directions form a nonempty open set by transversality and (T5). With $h$ the degree of that polynomial and a constant phase factor $\lambda_0$ of modulus one,
\[
                       \Re(\lambda_0\partial_v^h D_j)\ge c_0>0
\]
throughout this real neighborhood for large $j$, after shrinking. This follows from convergence of the finite jets at zero to (T5), and the uniform next derivative bound by (T6), (T8) and smoothness of $b$. The segment in direction $v$ from any exposed point, of length up to a sufficiently small constant times $r_j$, stays on the exposed side in a slightly larger ball, by the strict inward angle and a local graph description of the seam.

Take a point with $|\xi|<a_5 r_j/2$ and $D_*=|\Delta_j(\xi)|>0$. Since $\Delta_j(0)=0$ and its gradient is uniformly bounded, a segment of length $\delta_0D_*$ with small fixed $\delta_0>0$ fits this margin, and $|\Delta_j|\ge D_*/2$ there. For $h>0$ the $h$-th finite difference at step $\delta_0 D_*/h$ of $\Re(\lambda_0D_j)$ is at least $c_0(\delta_0 D_*/h)^h$ by repeated integration. Consequently $\sup|D_j|\ge c_1D_*^h$ on this segment. For $h=0$ this holds directly. The product estimate therefore gives
\[
             |b-b_j|\le C e^{-c_2 n_j}
     \qquad (|\xi|<a_5r_j/2,\ \xi\text{ on the exposed side}).             \tag{T10}
\]
The fixed exponent loss caused by $h+1$ changes only $c_2$. Neither higher order stationary directions nor points arbitrarily near the seam on the exposed side invalidate the argument.

We detail why this yields (T3) for every truncation order. Let $r=|\xi|$ and take the largest $j$ with $r<a_6r_j$ for fixed small $a_6<a_5/2$, so
\[
                c_3\le r(n\ell_n)^{1/q}\le c_4,\qquad n=n_j,
\]
where $c_4$ can be made as small as needed. For $m\le n$ the sum of the omitted terms of $b_j$ from degree $m$ to $n-1$ is bounded by $2C^{m+1}M_m r^m$ with $C$ the original coefficient constant. Indeed $M_{l+1}/M_l\le C'((l+1)\ell_{l+1})^{1/q}$ and we chose $c_4$ small. The error $e^{-c_2 n}$ in (T10) is bounded by $D^m M_m r^m$ for all such $m$ when $D$ is sufficiently large. To check this, the latter is at least $[D c_5(m/n)^{2/q}]^m$, using $m!\ge(m/e_{\rm nat})^m$ and $\ell_m/\ell_n\ge m/n$. The minimum of $t\log(D c_5 t^{2/q})$ for $0<t\le1$ tends to zero from below as $D$ increases. For $m>n$ enlarge $D$ so that the successive ratios of $D^lM_l r^l$ are at least two for all $l\ge n$. The additional Taylor terms up to $m-1$ are dominated by this increasing majorant. These estimates give (T3).

## 5. Exponential control of formal identities on the approximants

The second assertion needs more than (T3). In particular a flat error at the rate in (T3) on a *real* ray alone is not a uniqueness criterion.

Use the same analytic expression $\mathcal P$ at the cap graph $(\xi,b_j(\xi))$, replacing $b$ by $b_j$ and the physical field derivatives by the derivatives of $v_j$ there. For real and imaginary parts use their holomorphic complexifications, with $(v_j)^\#(X)=\overline{v_j(\overline X)}$ as the partner. The Taylor polynomials $b_j$ have real coefficients. The values substituted lie in the complex neighborhood of analyticity for all large $j$ on a ball of radius $a_7r_j$, since each finite jet converges at zero and the next derivatives are bounded. Denote the result by $P_j(\xi)$. It is holomorphic and bounded on that ball, with exponentially small consecutive differences on a smaller ball by (T6), (T8) and the fixed-derivative estimates. Its Taylor limits are precisely the formal substitution in §1, because the two physical jets agree at the point. Thus the zero-coefficient estimate gives
\[
               |P_j(\xi)|\le C e^{-c n_j}\qquad (|\xi|<a_8r_j) .            \tag{T11}
\]
This is still an estimate on an auxiliary graph only. We next identify the actual complex branch of the wall where the estimate must hold.

## 6. A parabolic pencil that avoids every finite-order degeneracy

We need a fixed angular aperture in a complex normal direction. The real linear directions $s=\lambda z$ used in §3 would generally tilt that direction. Instead set
\[
                 s=\lambda z^2 .
\]
By (T5),
\[
          \widehat D(z,\lambda z^2)=z^l(d_*(\lambda)+O(z)),                 \tag{T12}
\]
where $l$ is the least weighted degree for weights $1,2$ in $z,s$. The coefficient polynomial $d_*$ is not identically zero. Indeed each monomial of that degree gives a distinct power of $\lambda$. Choose a closed complex disk about a real value on which $|d_*|\ge d_1>0$. This works even if $\partial_y H$ is identically zero on the single ray $s=0$.

For $z$ take the bent sector
\[
           z=\zeta-D_0\zeta^2,\qquad |\arg\zeta|<\beta,\quad
                              0<|\zeta|<r_* ,
\]
with $D_0$ large, then $r_*$ small. Take $j$ with $a_9r_{j+1}\le|z|\le a_9r_j$ for sufficiently small fixed $a_9$. All estimates below also apply in slightly enlarged adjacent annuli. We use complex points
\[
            X=z e+\lambda z^2 t+yN_B,
          \qquad |y-b_j(z,\lambda z^2)|\le c_5 |z|^2 .                      \tag{T13}
\]
Here $c_5>0$ is fixed. The direction of $X$ to first order is exactly the desired $e$. The $O(|z|^2)$ corrections are bounded independently of the bend once $D_0 r_*$ is small by (T8).

Write $X=U+iV$ in real vectors. The entire real disk
\[
              U+\{Y':Y'\perp V,\ |Y'|\le|V|\}
\]
has height in the $N_A$ direction at least
\[
 |\zeta|\cos(|\arg\zeta|+\alpha)-
      D_0|\zeta|^2\cos(2|\arg\zeta|+\alpha)-C|\zeta|^2 .
\]
Indeed its minimum is $N_A\cdot U-|N_A\times V|$. The first cosine is nonnegative, and the second equals $-\sin\beta$ at both sector edges. Thus we can give the disk a margin of any prescribed fixed multiple of $|z|^2$ above the tangent plane. The same holds with decreased margin if $z$ is changed in a complex disk of radius $c_6|z|^2$ and the same formula (T13) is used. The true $A$ graph has $O(|Y|^2)$ height, so the real disk with a collar of radius $c_7|z|^2$ is in the genuine fluid of $A$. It fits in the ball in (T6). For $V=0$ interpret the disk as a point.

We use the full-disk continuation of [spectrum-germ.md](spectrum-germ.md), §§5,7. It gives a single holomorphic continuation of $u$ to the points (T13), with
\[
      |D_X^\nu(u-v_j)(X)|+
      |D_X^\nu(u^\#-v_j^\#)(X)|\le C_\nu e^{-c_\nu n_j}                     \tag{T14}
\]
for every fixed derivative order after a fixed margin shrink. Here $u^\#$ means the same procedure starting with $\overline u$ on the real fluid. To recall the argument, solve the real time wave on the plane perpendicular to $V$, centered at $U$, with displacement $u$, velocity $i\partial_{V/|V|}u$, equation $W_{\tau\tau}=(\Delta_{\rm plane}+k^2)W$ and time $|V|$. It uses only the displayed real disk. The Cauchy–Riemann identities follow by differentiating in the real base and axial parameters and applying wave uniqueness, using Helmholtz for the axial pair. Small imaginary displacements of the base data are available by harmonic lifting on real balls of radius $c_7|z|^2$. The continuation agrees for nearby directions of $V$ by uniqueness along the nearby segment starting at a real fluid point. For the difference use (T6), interior estimates on those real balls and a cutoff outside the disk through the same margin. Wave energy and Sobolev embedding cost only fixed powers of $|z|^{-1}$, absorbed by the exponential. This uses no analytic continuation of the true $A$ graph through the edge. The conjugate partner comes from the same physical field, not another incident experiment.

For $\xi=(z,\lambda z^2)$ in the annulus, (T9), (T12) and (T14) imply
\[
  |u(\xi,b_j(\xi))|\le C e^{-c n_j},\qquad
  |u_y(\xi,b_j(\xi))|\ge c' |z|^l .
\]
For the second inequality expand $(v_j)_y(\xi,b_j(\xi))$ as a function of $z$ on the pencil through order $l$. Each of these finitely many coefficients converges exponentially to (T12) and the next derivative is uniformly bounded by (T6), (T8). Since $|z|\asymp r_j$, the exponential and order $l+1$ remainders do not affect the bound. Also $u_{yy}$ is uniformly bounded throughout a smaller tube by (T14) and (T6).

Rouché in $y$ now gives one simple zero $y=b_*(z,\lambda)$ in the disk about $b_j(\xi)$ of radius $|z|^{l+3}$, and it satisfies
\[
                   |b_*(z,\lambda)-b_j(z,\lambda z^2)|
                                       \le C e^{-c' n_j} .                 \tag{T15}
\]
Indeed the linear term dominates the constant and second-order error on that circle. On the whole disk its divided difference differs from the central derivative by at most $C|z|^{l+3}$. Dividing the exponentially small central value by the lower derivative bound proves (T15). On the overlaps the consecutive centers differ exponentially by (T8), so the two exponentially close roots lie in the same uniqueness disk. This gives a single holomorphic function on the small sector and the parameter disk. It has the same local estimates for the complex $z$ displacements of size $c_6|z|^2$ described above. At positive real $z$ and real $\lambda$ it is the actual $b(z,\lambda z^2)$ by (T10), the physical zero and uniqueness. One could also identify the branch here just with sufficiently many fixed Taylor orders.

All fixed graph derivatives in (T4) have the analogous exponential comparison with those of $b_j$. In pencil variables apply the differential operators
\[
                  \partial_s=z^{-2}\partial_\lambda,\qquad
                  \partial_z\big|_s=\partial_z\big|_\lambda-
                                                2\lambda z^{-1}\partial_\lambda .
\]
Cauchy on the stated complex $z$ disks and on a slightly smaller $\lambda$ disk loses only fixed powers of $|z|^{-1}$ for finitely many derivatives of (T15). These powers are absorbed by reducing the exponent. Thus no unbounded inverse of the coordinate change is invoked at $z=0$. Similarly (T14), (T15) give the exponential comparison of the field variables in (T4) evaluated on the same branch, using bounded next derivatives and the entire joining segments in (T13).

## 7. Exactness on the real exposed sheet

Evaluate $\mathcal P$ with these holomorphic data on the pencil, using both $u$ and $u^\#$ for the complexified real and imaginary parts. For each real $\lambda$ in a fixed interval the result $P_*(z,\lambda)$ is holomorphic on the bent sector, agrees with the true substitution for $z>0$, and by (T11), (T14), (T15) obeys
\[
       |P_*(\zeta-D_0\zeta^2,\lambda)|
             \le C e^{-c n_j}\le C' e^{-c'\Phi(|\zeta|^{-q})},
             \qquad \Phi(v)=v/\log(e_{\rm nat}+v).
\]
Here $n_j\asymp\Phi(|\zeta|^{-q})$ by the choice of radii. Put $\zeta=w^{-1/q}$ with the principal branch in $\Re w>D_1$, $D_1$ sufficiently large. The result is bounded holomorphic throughout that half-plane, with uniform decay $C'e^{-c'\Phi(|w|)}$. It vanishes identically. For the short argument, if nonzero choose a real $w_0>D_1+1$ where it is nonzero and compose with
\[
           w=D_1+1+(w_0-D_1-1)(1+\eta)/(1-\eta)
\]
on the unit disk. Scale to modulus at most one. The circular means of minus the logarithm of its modulus are bounded by the finite central value by subharmonicity of the logarithm. At boundary angles $\theta\ne0$ the line $\Re w=D_1+1$ is interior to the original domain, where the negative logarithm is at least $c''\Phi(1/|\theta|)-C''$ near zero. Its integral diverges, contradicting Fatou.

Varying $\lambda$ in the real interval gives a real open set $z>0$, $s=\lambda z^2$ of exact agreement with the identity. It lies on the exposed side since $N_A\cdot e>0$. That side is locally connected after shrinking the graph neighborhood by transversality. On it $b$ is analytic since it is a smooth zero graph of the interior analytic solution $u$ in $G_A$, including at critical points by [spectrum-germ.md](spectrum-germ.md), §6. All field variables there are derivatives of this same interior solution, and the expression is analytic. Hence the identity propagates throughout the local exposed sheet. This proves the second assertion. For a globally defined analytic geometric identity on a connected exposed face, ordinary continuation on that face applies as well.

## 8. Physical consequences and countertests

### 8.1. A formal angular filter that has to fail on a true difference-room state

Let $L=(a\times(X-C))\cdot\nabla$ be the generator of rotations about any affine axis with direction $a$ **not parallel** to $d$. At the point in §1 there are no complex polynomials $P,Q$, not both zero, for which
\[
                  P(L)U_B+Q(L)\overline{U_B}
                         \quad\text{has zero full jet at }P .              \tag{T16}
\]
In particular no nonzero real phase of the matched difference-room field can have just finitely many angular orders about such an axis, even as a formal jet at that one point. In the test the operator in (T16) can be applied to the smooth room-side jets of the candidate without solving an auxiliary scattering problem. In the half-turn room $Q_{\rm room}=B\setminus\overline A$, a matched state is the restriction of $U_A$ and has the same edge jets as $U_B$ by limits from $E$. Statements about singular corner modes without such jets are not in this test.

Indeed the expression in (T16) is a Helmholtz solution on $G_B$ since $L$ commutes with the Laplacian and $k$ is real. Both its value and its normal derivative along the $B$ graph are analytic expressions of type (T4). They vanish formally by (T16), so they vanish on a genuine open patch. Local Cauchy uniqueness, for example by extending by zero and using the weak equation, then connectedness of $G_B$, imply the identity throughout $G_B$.

The last step is specific to the physical data. Let $m$ be the maximum degree, with top coefficients $p_m,q_m$ (possibly one zero). On $X=r\omega$ divide the identity by $r^m$. The derivatives of the actual outgoing correction of any fixed order are $O(r^{-1})$ uniformly, for example by differentiating the fixed-sphere exterior representation. Each rotation contributes at most one power of $r$, so the scattered parts after division tend to zero. For the prescribed plane the leading expression is
\[
    [ik(a\times\omega)\cdot d]^m
      \{p_m e^{ikr d\cdot\omega}+(-1)^m q_m e^{-ikr d\cdot\omega}\}
                    = O(r^{-1}).
\]
Choose $(a\times\omega)\cdot d\ne0$ and $d\cdot\omega\ne0$. The mean square in $r$ gives $p_m=q_m=0$, a contradiction. A finite angular list is annihilated by the nonzero polynomial with roots $i m'$ for its angular indices $m'$. This is a single-point jet obstruction on the **total field**, distinct from the double-factorial far-field array test for an invariant material in R193. For the [two-radius mixed experiment](spectrum-two-radius.md), the transverse finite angular content is entirely consistent with the prescribed *mixed* illuminations there. Their leading end term is not the coefficient-one plane used in the contradiction above.

In fact the no-identity assertion (T16) at a point of $A$ needs only the normal rate $q=1$ there on $A$, with $U_A$ used in (T16), even without a crossing. To see this directly use (T6) on $A$ and the zero-coefficient estimate on the corresponding differential expressions in the caps. The harmonic-disk wave argument (T14) along the inward normal $zN_A$ works throughout $\Re(1/z)>D$ and gives the decay in §7 for each fixed Cartesian derivative of the expression. Each has zero Taylor series by assumption. The same half-plane argument gives all derivatives zero on that inward ray, and interior analyticity gives the identity on the connected own exterior. At a match the $U_B$ jet at $P$ is exactly this same jet of $U_A$. The stronger sector rate in (T2) is needed in our proof for general graph identities, not for this particular total-field test.

### 8.2. A full-jet geometric consequence beyond convergent formal graphs

Apply the result to the real analytic graph identity
\[
        (a\times(X-C))\cdot
                         (N_B-e\,b_z-t\,b_s)=0 ,
\]
where $N_B$ here is the fixed graph normal at $P$. If it holds to every order at the point, some exposed open patch is exactly rotational about this line. There is no need for the remaining profile to have a convergent Taylor series. For the half-turn torus this invokes [spectrum-torus-all.md](spectrum-torus-all.md) for any axis. For the radial template [one-patch.md](one-patch.md) covers axes coplanar with the incident axis, and [spectrum-skew.md](spectrum-skew.md) covers all horizontal axes when the entire seam is perpendicular. The Gaussian-curvature consequence of §1 is independent of a choice of axis.

For a local illustration with divergent formal graphs on both sides, use perpendicular axes $x,y$ in a normal plane and $s$ the third Cartesian coordinate. Let
\[
        g(t)= t^2\int_0^\infty\frac{e^{-u}}{1+t^2u^2}\,du,\qquad
        A:\ x=g(y)+\lambda s^2,\quad
        B:\ y=g(x)+\mu\,\psi(x,s)
\]
as local wall graphs with positive coordinate fluid sides. Take $\psi$ smooth and flat at zero, for instance $\psi=s^2 e^{-1/(x^2+s^2)^{1/4}}$ off zero and zero there. Each has a divergent series because the successive even powers of $g$ have coefficients $(-1)^j(2j)!$ at degree $2j+2$. Differentiation of the integral to every fixed order is justified locally by polynomial moments, or by expressing the denominator inverse as the half sum of $(1\pm i t u)^{-1}$. The finite geometric expansion bounds the remainder after $j$ terms by $(2j)! |t|^{2j+2}$. Thus the first graph obeys (T2) at $q=1$ and the second has zero formal Gaussian curvature regardless of $\mu$. At a match the second graph would have to be actually developable on an open exposed patch. For $\mu\ne0$ even this local possibility is excluded, since at $s=0$, $x>0$ small the determinant is $2\mu g''(x)e^{-1/\sqrt x}\ne0$. This illustration concerns the local geometric input, with no assertion that the displayed walls have already passed lower-order compatibility tests on neighboring seam points.

### 8.3. Why arbitrary flat contact is not sufficient locally

For a check on the rate assumption, write $Z=x+i y$ and choose $0<\delta<2/3$. On a sector slightly wider than $-\pi/2\le\arg Z\le\pi$ take the branch
\[
   f(Z)=Z+\epsilon \exp[-e^{i\delta\pi/4}Z^{-\delta}].
\]
The extra term and all its derivatives are flat at zero uniformly on a slightly narrower such sector, since $\delta(3\pi/4)<\pi/2$. It can be extended smoothly across zero and the omitted wedge by an angular cutoff equal to one on the indicated closed sector and a slightly larger one. The real map $(x,y)\mapsto(\Re f,\Im f)$ is then a local smooth diffeomorphism at zero with identity jet. The two faces $\Re f=0,\Im f=0$ are orthogonal at their straight intersection over the extra coordinate $s$. In the union of the two local fluid sides $\Re f>0$ or $\Im f>0$ the original holomorphic formula applies sufficiently near zero. There the field
\[
                  e^{iks}\Im(f(Z)^2)
\]
solves the full three-dimensional Helmholtz equation and has two independent real phases, with both zero faces. Both wall germs are tangent to planes to infinite order. For $\epsilon$ real nonzero, neither wall obeys (T2) at the crossing. For example on the positive imaginary ray the real perturbation has size $|\epsilon|\exp[-c y^{-\delta}]$ along a sequence where its oscillatory cosine equals one, and on the positive real ray the imaginary part has the analogous size along a sine sequence. The graph displacements have comparable sizes by the derivative tending to the identity. Neither can satisfy the optimized $O(\exp[-c'\Phi(1/r)])$ bound of (T2) for a flat series. Their changes on these rays are nonzero arbitrarily close to the edge. This is a local countertest, without the prescribed incident and outgoing end or compact closed walls. It illustrates why (T3) and the identity transfer cannot simply be attributed to smooth formal crossing equations alone.

No argument here proves that every actual match has a point satisfying (T2), or forces a particular differential identity at such a point. A general half-turn pair with independent infinite jets is not ruled out.
