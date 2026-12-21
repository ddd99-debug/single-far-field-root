# From a nearly confocal buried arm to an exact exposed paraboloid

## K1. Statement and the real fluid domain

Use the circular one-room mirror setting of CP, wave number one, incident $e^{iz_{\rm phys}}$ with coefficient exactly one. Write $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$. Put $U=(\rho-b+x)/(2b)$, $V_0=(\rho-b-x)/(2b)$ and use the real conformal transverse coordinates
$$
          U+i V_0=P(s+it),\qquad P(w)=w+\tfrac{1-i}{4}w^2 .
                                                                    \tag{K1}
$$
Reflection in $x=0$ interchanges $s,t$. The actual wall is $t=H(s,\theta)$ with fluid above and the buried arm at $s<0$. The exact graph $t=0$ is the paraboloid $\rho^2=b^2+2 b x$, since there $\rho=b(1+s)$ and $x=b(s+s^2/2)$.

**Theorem K.** A physical mirror match is impossible if the entire buried arm near the seam satisfies
$$
          |H(-x_0,\theta)|\le C\exp\!\left[
               -\frac{c}{x_0^2\log(1/x_0)}\right]
               \qquad (0<x_0<x_*,\ \theta\in S^1)               \tag{K2}
$$
for fixed positive $c,C$. In particular the negative wall need not be rotational or analytic. Neither an angular Fourier rate nor a complex meridian sector is assumed. This result concerns the absolute displacement from the confocal graph. Theorem J uses only angular oscillation and a different rate in its exclusion away from the confocal jets.

The proof will use the separated meridian equation of (CP5), a pair of integral operators reducing it to a wave equation, and moment estimates on three complex curves. A single-valuedness conclusion will come from the Cauchy transform of those moments. All powers and displacements in the proof are exact apart from explicitly bounded remainders.

Suppose that a match exists. The physical fields agree on the unbounded common exterior by Rellich and continuation. The no-hidden-fluid assumption makes this their whole overlap. Glue them on the union of the two own exteriors and call the result $Z$. It is even in $x$ by the incident symmetry and uniqueness. Each original field has smooth real jets up to its own wall. At the circle these jets agree by equality in the exterior wedge. They give the same Taylor expansions with uniform remainders in the local union of the two fluids. On either buried face the trace is zero. In particular these properties hold for $W=\sqrt{\rho/b}\,Z$ after (K1).

By (K2), all Taylor coefficients of $H$ at $s=0$ are zero. Smoothness through the seam gives the same jets on the positive side. Thus the formal series of $W$ on $t=0$ and on $s=0$ are identically zero by the actual smooth boundary conditions and reflection.

Choose
$$
       \delta(x_0)=C_1\exp[-c_1/(x_0^2\log(1/x_0))]
$$
with $C_1>C$ and $0<c_1<c$. Decrease the working radius so that $\delta$ is increasing, $\delta(x_0)/x_0$ increasing and $\delta(x_0)\ll x_0$. For $\sigma>\delta(x_0)$ small, the segment
$$
                  s=\sigma,\qquad -x_0\le t\le x_0
                                                                    \tag{K3}
$$
consists of full fluid circles. For $t<0$ use $\sigma>H(t,\theta)$, the reflected fluid side. For $t\ge0$ use $\max(s,t)>0$ and the vanishing first derivatives of the two graphs to choose the fluid with the larger normal variable. This also applies at $\sigma=\delta(x_0)$ by the strict margin to the bound (K2). At the lower endpoint $W(\delta(x_0),-x_0,\theta)=O(\delta(x_0))$ uniformly in angle by integrating the physical derivative from the true reflected wall. At the upper endpoint $W(\delta(x_0),x_0,\theta)=W(0,x_0,\theta)+O(\delta(x_0))$ since the horizontal segment is in the open fluid. These conclusions also hold for all shorter segments with the same $\sigma=\delta(x_0)$ and $|t|\le x_0$, with the same absolute error bound.

Take **any** fixed angular Fourier coefficient of $W$ on full fluid circles and denote it by $Y(s,t)$. The equation is
$$
    (\partial_s^2+V(s)+\partial_t^2+V(t))Y=0,\qquad
    V(s)=b^2(1+s)^2+(1/4-n^2)(1+s)^{-2},                       \tag{K4}
$$
where $n\in\mathbb Z$. To check it, $\rho/b=1+U+V_0=(1+s)(1+t)$ and $2|P'(s+it)|^2=(1+s)^2+(1+t)^2$. Apply the conformal scaling to the equation for the conjugated field in (E1). All angular derivatives are integrated over the full circle inside the fluid. The coefficient $Y$ is symmetric in $s,t$, and
$$
                         F(\sigma)=Y(\sigma,0),\quad \sigma>0
$$
is flat at zero with its real derivatives. No nonzero amplitude assumption is made on this coefficient.

## K2. Continuation in the positive normal coordinate

For the moment $\sigma>0$ is real and fixed. Consider the one-dimensional wave problem in $(\tau,t)$
$$
 \begin{split}
 B_{\tau\tau}-B_{tt}&=(V(\sigma+i\tau)+V(t))B,\\
 B(0,t)&=Y(\sigma,t),\qquad B_\tau(0,t)=iY_s(\sigma,t) .
 \end{split}                                                      \tag{K5}
$$
For $\sigma\ge\delta(x_0)$ it is defined on $|\tau|+|t|\le x_0$ by (K3). The initial functions and every fixed number of derivatives in $\sigma,t$ have uniform bounds there. This follows from the two physical smooth extensions with common jets and the analytic change of coordinates. More precisely the relevant intervals lie in the open union, and at each point the field and all derivatives can be estimated from one of the original smooth fields, uniformly on this compact collar. Differentiating under the angular integral is legitimate around each full circle.

The solution exists, is smooth, and satisfies uniform bounds for each fixed order of derivatives in $\sigma,\tau,t$ on the indicated diamonds. For example for $\tau\ge0$ use the d'Alembert formula, adding to the homogeneous wave its forcing integral
$$
    \frac12\int_0^\tau\int_{t-(\tau-r)}^{t+(\tau-r)}
                   (V(\sigma+i r)+V(h))B(r,h)\,dh\,dr .
$$
The integral is a contraction in uniform norm for small $x_0$. One may use negative times by reversing time. Derivatives in the parameters and $t$ obey the differentiated integral equation with the same leading operator and bounded lower terms, by translation of the integration interval. The first time derivative follows by differentiation of the limits, and further ones from the equation. These arguments also give uniqueness. The function $B_\tau-i\partial_\sigma B$ solves the homogeneous equation with zero initial data, by (K4), the initial data in (K5) and analyticity of the coefficient $V(\sigma+i\tau)$. Thus $B(\tau,0)$ defines a holomorphic continuation
$$
             F(\sigma+i\tau)\qquad
             \big(\sigma>\delta(|\tau|),\ |\sigma+i\tau|<r_0\big).
                                                                    \tag{K6}
$$
The boundary curves at $\sigma=\delta(|\tau|)$ away from zero are also interior to local continuations, because (K3) had strict physical clearance. Derivatives in (K6) of any fixed order are bounded. They satisfy all-order flatness there. Indeed at each real $\sigma$ all real derivatives are flat as $\sigma\downarrow0$. Taylor expansion along the vertical segment with the uniform bound on any desired next derivative proves the assertion. The domain in (K6) is star-shaped towards zero due to the monotonicity of $\delta(x_0)/x_0$.

## K3. A corrected trace and an approximate relation on two curves

For $|\sigma|$ small take the analytic kernel $K_\sigma(q,h)$ with
$$
 \begin{split}
   (K_\sigma)_{qq}-(K_\sigma)_{hh}&=V(\sigma+h)K_\sigma,\\
   K_\sigma(q,q)&=\tfrac12\int_0^q V(\sigma+v)\,dv,\qquad
   K_\sigma(q,-q)=0 .
 \end{split}                                                       \tag{K7}
$$
In variables $(q+h)/2,(q-h)/2$ this is an analytic double Volterra problem. The iterated integral series converges on a fixed small complex product by the two factorials, also holomorphically in $\sigma$. Set
$$
             T_\sigma f(q)=f(q)+\int_{-q}^{q}K_\sigma(q,h)f(h)\,dh .
$$
Then $(T_\sigma f)''=T_\sigma(f''+V(\sigma+\cdot) f)$. Indeed differentiate twice and integrate by parts on the right. The second derivative terms in the kernel agree by (K7), the terms in $f'(\pm q)$ agree, and the residual coefficients of $f(q),f(-q)$ are respectively
$$
   2((K_\sigma)_q+(K_\sigma)_h)(q,q)-V(\sigma+q),\qquad
   2((K_\sigma)_q-(K_\sigma)_h)(q,-q).
$$
Both vanish by the two characteristic values. The identity also holds on the imaginary segment using differentiation with respect to the complex line parameter $q=i\tau$, i.e. $\partial_q=-i\partial_\tau$. No analytic extension off the segment is needed for this integration by parts.

Apply $T_\sigma$ in $q=i\tau$ and $T_0$ in the real coordinate $t$ to (K5). The integrals use points of the same diamond, so the operations commute and the transformed function is a free wave there. For a free wave the sum of its values at $(\tau,t)=(x_0,0),(-x_0,0)$ equals the sum at $(0,x_0),(0,-x_0)$ by d'Alembert. Each operator at its parameter zero preserves the value. Write $K=K_0$ and
$$
  K^o(q,h)=K(q,h)-K(-q,h),\qquad
  D(q)=F(q)+\int_0^q K^o(q,h)F(h)\,dh .                        \tag{K8}
$$
This $D$ is holomorphic and flat on (K6), with bounded derivatives of all fixed orders. One may integrate on radial segments from zero or use path independence with the zero endpoint by boundedness.

Take $\sigma=\delta(x_0)$. The sum on the real $t$ axis after the transformations is
$$
 Y(\sigma,x_0)+Y(\sigma,-x_0)+\int_{-x_0}^{x_0}
                                  K^o(x_0,h)Y(\sigma,h)\,dh .
$$
For $h<0$ all $Y(\sigma,h)=O(\delta(x_0))$ as in K1. For $h\ge0$ replace them by $Y(0,h)=F(h)$ with the same error by symmetry. Thus the sum is $D(x_0)+O(\delta(x_0))$.

On the imaginary axis the corresponding sum is
$$
 \begin{split}
 F(\sigma+ix_0)+F(\sigma-ix_0)
 +\int_{-ix_0}^{ix_0}
        (K_\sigma(ix_0,h)-K_\sigma(-ix_0,h))F(\sigma+h)\,dh .
 \end{split}
$$
Split the integral at zero and reverse the first part. On each part the kernel becomes $K^o(\sigma\pm i x_0,\sigma+h)$ with error $O(\sigma)$, using the corresponding sign and the reversal. Adding the missing short integrals from $0$ to $\sigma$ costs $O(\sigma)$ as well. Thus the exact wave identity implies
$$
    D(\delta(x)+i x)+D(\delta(x)-i x)-D(x)=O(\delta(x)),
                       \qquad x\downarrow0 .                    \tag{K9}
$$
We use $x$ from here through K5 for this scalar parameter, unrelated to the original Cartesian coordinate. In particular (K9) does not assume access to the exact imaginary axis.

## K4. Moment control on three curves

We show that (K9) forces $D=0$. Put $p=2/3$. For $t=x^{-2}$ large and $\pm$ the two signs set
$$
        z_\pm(x)=\delta(x)\pm i x,\qquad
        T_\pm(t)=-1/z_\pm(x)^2,\qquad T_0(t)=t .
$$
In particular
$$
          |T_\pm-t|+|T_\pm'-1|
                         \le C\exp[-c t/\log(e+t)]              \tag{K10}
$$
with possibly adjusted positive constants. This follows by differentiation of $\delta$ and absorption of polynomial powers of $t$ in its exponential. The same type of bound holds for each fixed further derivative of the differences. The three curves are disjoint for finite large $t$, the first above and second below the positive real axis, and have real part increasing with uniformly positive derivative. Orient them by increasing $t\ge t_0$ where $t_0$ is sufficiently large. On them define the complex measure $\nu$ by these densities with respect to **complex** $dT$:
$$
 \begin{array}{c|c}
       T_+(t) & \tfrac12 T^{p/2-1}D(i/\sqrt T)\\
       T_-(t) & \tfrac12 T^{p/2-1}D(-i/\sqrt T)\\
       T_0(t) & -\tfrac12 T^{p/2-1}D(1/\sqrt T).
 \end{array}                                                       \tag{K11}
$$
Use the branches about the positive real $T$ axis. All three densities are rapidly decreasing by flatness. If $b_j(t)\,dt$ are the resulting measures with real parameters for $j=+,-,0$, then by (K9)–(K10)
$$
              |b_+(t)+b_-(t)+b_0(t)|
                         \le C\exp[-c t/\log(e+t)] .             \tag{K12}
$$
Only the sum, including the factors $T'_j$, needs this estimate.

The even moments are bounded geometrically. For $n\ge0$ set $P=p+4n$, $x_*=1/\sqrt{t_0}$. Direct substitution in (K11) gives
$$
 \begin{split}
 \int T^{2n}d\nu(T)
  &= e^{i p\pi/2}\int_{0}^{z_+(x_*)} q^{-P-1}D(q)\,dq
       +e^{-i p\pi/2}\int_{0}^{z_-(x_*)} q^{-P-1}D(q)\,dq\\
  &\qquad-\int_0^{x_*} q^{-P-1}D(q)\,dq .
 \end{split}                                                       \tag{K13}
$$
For instance along the upper curve $q=i/\sqrt T$ and $dq=-q\,dT/(2T)$. In reversing the integration limits one uses $e^{i P\pi/2}=e^{i p\pi/2}$. The integrals from zero are taken on the respective curves. They can all be deformed to the last radial path followed by paths joining the endpoints in the closed domain of (K6) away from zero. For example use circular arcs and short radial paths. The small closing arcs at zero contribute nothing by flatness for each fixed $P$. The common radial contribution cancels since $2\cos(p\pi/2)=1$. The remaining paths have a fixed positive minimum radius and bounded length. This proves
$$
                      \left|\int T^{2n}d\nu(T)\right|
                                  \le C R^{2n}                 \tag{K14}
$$
with finite $R$. This computation uses the curves themselves, not a replacement of the moments by approximate real moments.

### Quasianalyticity and the Cauchy transform

Let $\nu_e$ denote the sum of $\nu$ and its image under $T\mapsto-T$, and define for real $\xi$
$$
                      G(\xi)=\int e^{-i\xi T}\,d\nu_e(T).
$$
This is smooth because the curves lie in a fixed horizontal strip and have every absolute moment finite. All odd moments vanish, and (K14) bounds the even ones geometrically. Thus the formal Taylor series of $G$ is entire with growth at most $C e^{R|\xi|}$. We check it agrees on the real axis, which is essential for contour arguments with these nonreal measures.

On any fixed bounded real interval of $\xi$ the $n$-th derivative integrand is $L(T)=(-iT)^n e^{-i\xi T}$. Use (K12) for the common term $L(t)$ and (K10) for each difference $L(T_\pm(t))-L(t)$. Since the $b_j$ are bounded, the total absolute value of the **combined** integrand at parameter $t$ is at most
$$
             C^{n+1}(1+n)(1+t)^n e^{-c t/\log(e+t)} .
$$
This follows from the derivative in $T$ on the short joining segments, whose imaginary parts are bounded. The reflected measure satisfies the same estimate. Thus the derivative bounds (J7) hold for $G$ on every finite interval. The elementary quasianalytic proof in J3 gives equality with its entire Taylor series. In particular the exponential type bound holds on the real line.

Use the normalized Cauchy transform
$$
       C_\nu(w)=\frac1{2\pi i}\int\frac{d\nu_e(T)}{T-w},\qquad
       L_\nu(w)=-\frac1{2\pi i}
                 \sum_{j\ge0}\frac{\int T^j d\nu_e(T)}{w^{j+1}} .
$$
The series converges for $|w|>R$. For $\Im w$ larger than both $R$ and the height of the supporting strip, insert
$$
           (T-w)^{-1}=i\int_0^\infty e^{i\xi(w-T)}\,d\xi
$$
in the Cauchy integral. Fubini is justified by the strip bound and finite mass. Now substitute the entire Taylor expansion of $G(\xi)$ and integrate it term by term, justified by the absolute exponential majorant. This gives exactly $L_\nu(w)$. For large negative imaginary part the same argument with negative frequencies gives the identical series. Consequently, by analytic continuation, for sufficiently large $\Re w$ the upper region above $T_+$ and the lower region below $T_-$ both satisfy
$$
                           C_\nu(w)=L_\nu(w).                   \tag{K15}
$$
The curves there are ordered graphs over the real axis. The reflected measure is far away and poses no intervening cut. No convergence of a Laurent expansion at points of the unbounded support was presumed.

## K5. Crossing the curves and the exact rotation relation

Write
$$
 A(w)=\tfrac12 w^{p/2-1}D(i/\sqrt w),\quad
 B(w)=\tfrac12 w^{p/2-1}D(-i/\sqrt w),\quad
 C(w)=\tfrac12 w^{p/2-1}D(1/\sqrt w).
$$
The first function is initially defined above the upper curve near it and the second below the lower curve near it. Indeed for $q=i/\sqrt w$ at real positive $w$ the derivative of $\Re q$ in the upward imaginary direction is positive. At large $\Re w$ and near the upper curve the derivative of $\Re q-\delta(\Im q)$ has the same sign, by (K10) or directly from $\delta'=o(1)$. The lower case is its geometric reflection. The center function is analytic in a neighborhood of the real axis there. The initial functions also extend locally across individual points of the curves at every finite parameter by the strict clearance in K2.

The Cauchy jump above minus below an oriented graph of increasing real part is its analytic density with respect to $dT$. This follows by deforming a short arc in a neighborhood where the density is holomorphic and applying the residue formula. One may equivalently subtract the density at the evaluation point locally and compute the jump of the remaining logarithmic primitive. Thus by (K15) the function $A$ continues into the strip between the upper and central curves as $L_\nu-C_\nu$, and $B$ continues into the strip between the central and lower curves as $C_\nu-L_\nu$. At the central curve the jump is $-C$. All continuations have analytic boundary values locally at each finite large real $w$ by the same short-arc deformation. Consequently
$$
                         A(w)+B(w)=C(w)\qquad(w\gg1\ \text{real}).
$$
Equivalently $D$ continues through both imaginary boundary rays, with
$$
                         D(ix)+D(-ix)=D(x)                     \tag{K16}
$$
for every sufficiently small positive real $x$.

We verify growth control in the new regions, including arbitrarily close to the nearly coincident curves. For large positive $\Re w$ the Cauchy transform is uniformly bounded off the three graphs locally about the positive real ray. Indeed treat each separately. Parametrize by its real part $s$ as $\Gamma(s)=s+i\psi(s)$. The graph has bounded first two derivatives and the density with respect to $ds$ has uniformly bounded value and first derivative by (K8), (K10) and flatness. The integral over $|s-\Re w|>1$ is bounded by the total variation. On the remaining interval subtract the numerator at the central parameter. The difference is bounded in integral since $|\Gamma(s)-w|\ge |s-\Re w|$. For the constant numerator replace the denominator by $\Gamma(\Re w)-w+\Gamma'(\Re w)(s-\Re w)$. This changes the integrand by a bounded function since the numerator of the difference is $O((s-\Re w)^2)$ and both denominators have modulus at least $|s-\Re w|$. The integral of the reciprocal affine function is uniformly bounded by its logarithmic primitive. The real separation of the endpoints is two, the two endpoint moduli are comparable uniformly when the center is a bounded distance from the graph, and the signed change of argument is at most $\pi$. For a larger distance boundedness follows immediately as well. This proves the claimed bound separately for each curve with constants independent of their mutual separations. Therefore the newly continued $D$ has at most polynomial growth at the vertex.

For clarity, these continuations fill a full punctured right half-disk, including local neighborhoods of the imaginary axes away from zero. Near the upper side the map $w=-1/q^2$ sends the thin missing band between $\Re q=0$ and $\Re q=\delta(\Im q)$ to the band between the central and upper curves at large real part. This follows also by the sign check above and injectivity of the map on a small cone about the positive imaginary ray. The lower side is analogous. The rest was in (K6).

Continue by (K16) for successive quarter-turns on the argument covering. Here is an explicit gluing argument. On the open sector $-\pi/2<\arg q<0$ both $D(q)$ and $D(iq)$ are known. Define $D(-iq)=D(q)-D(iq)$ in the neighboring sector below. It agrees across their common limiting ray by (K16) near positive real $q$ and the local continuation already proved there. Equivalently start with the two adjacent open quadrants covered by the right half-disk and generate all others by the recurrence
$$
                  D(i^{j+1}q)=D(i^j q)-D(i^{j-1}q).
$$
Local holomorphy on the common rays follows inductively from the initial identity near the positive real ray and the same recurrence. Its characteristic roots are $e^{\pm i\pi/3}$, so the sequence has period six in the index $j$. After twelve quarter-turns the continuation returns to the same planar position and values. There is at most polynomial growth on these finitely many sectors. Thus on setting $q=\zeta^3$ we have a single-valued holomorphic function in a punctured disk with at worst a pole at zero. Flatness on the positive real ray forces every Laurent coefficient to vanish. Therefore $D=0$.

By the ordinary Volterra equation in (K8), $F=0$ on a positive interval. For example restrict to an interval where its length times the bounded kernel supremum is less than one and take the supremum of $|F|$. We have proved that $Y(s,0)=0$ for every projected mode separately.

## K6. Back to the complete physical boundary

The small convergence radii in the scalar calculation were allowed to depend on $n$. This does not restrict the conclusion to a finite collection of modes. The full circles at $t=0$, $0<s<s_1$ are in the open glued fluid for a common $s_1>0$ by the geometry in K1. Each Fourier coefficient is real analytic as a function of $s$ on that same connected interval, by interior analyticity and compactness of each circle. Its zero identity extends throughout the interval. Fourier completeness now gives
$$
                  W(s,0,\theta)=0
               \quad(0<s<s_1,\ \theta\in S^1).                 \tag{K17}
$$

Some real component of the total has a first finite nonzero transverse degree at the seam. Indeed (K2) implies (J1) under the smooth inverse coordinate change preserving the axes to first order, since the angularly independent reference graph is $t=0$ and the error is exponentially smaller than required in J. More explicitly, projecting the graph in (K1) onto the real $U$ axis is a local diffeomorphism with derivative tending to one. The displacement in $U$ and in $V_0$ from the image of the real axis has size bounded by a constant times (K2). Invert in $U$ and use the same bound with a changed positive exponent constant. Thus J4, for example in the mean channel, excludes flatness of the full field at the seam by the physical incidence and radiation argument. This use of J4 is independent of (E7).

Take the first such degree $j$ of one real component as a coefficient function of $\theta$. The equation makes its homogeneous polynomial in $(s,t)$ harmonic, since lower terms vanish and (K1) is conformal. It vanishes on the $s$ axis. Therefore on a nonempty open angular interval it is a nonzero multiple of $\Im(s+i t)^j$, with a simple normal zero at $s>0,t=0$. On a smaller interval the coefficient is bounded away from zero. The scaled function obtained by putting $t=s h$ and dividing the real component by $s^j$ has derivative in $h$ bounded away from zero for $|h|$ small and $s>0$ sufficiently small, uniformly on that interval. This follows by the common smooth Taylor bounds with one derivative. Those points are in the glued fluid, since $s>0$ and $|t|\le c s$ imply $s>H(t,\theta)$. Thus (K17) and the trace condition at the actual exposed face $t=H(s,\theta)$ force $H(s,\theta)=0$ on this positive open patch.

The connected open exposed face containing that patch is real analytic. Indeed it is a smooth zero surface of the other true total in its open fluid. A nontrivial real component suffices, by the analytic graph argument of Y5. Nontriviality follows from the incident plane and decay at infinity. The polynomial $\rho^2-b^2-2 b x$ in physical coordinates vanishes on the patch by (K1), hence on the entire connected component. This gives an open subset of the connected positive part of that paraboloid. It is relatively closed there, since the physical wall is compact, its open positive face has no boundary in $x>0$, and a connected component is relatively closed in the face. It would be the whole unbounded positive part, contradicting boundedness.

This proves the impossibility in Theorem K. In conjunction with the confocal-jet conclusion of J and CP, it distinguishes angular oscillation about an arbitrary radial profile from actual displacement to the confocal surface. The former at the rate of (J1) gives the exceptional Taylor series. The latter at the rate of (K2) excludes the remaining geometry. Neither estimate follows just from equality of the Taylor series.
