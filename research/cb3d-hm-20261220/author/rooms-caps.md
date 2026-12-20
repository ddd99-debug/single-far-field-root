# Exact common modes on a folded mirror and the effect of a nonsymmetric perturbation

HM author construction at $k=1$. Use $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$, $B=MA$, and the coefficient-one incident field $e^{iz}$. The bounded common fluid is $H$, the unbounded one $E$, the filled envelope $O=\mathbb R^3\setminus\bar E$ and the asymmetric room $Q=O\cap G_A$. The aperture $I$ is the part of $H$ on $x=0$. All the bodies below have one aperture, nested inner and outer crossing curves in the mirror, and a connected smooth spherical wall. No scale limit is used as an example.

## 1. What is achieved

For a finite legal analytic pair with $JA=A$, we construct two independent real Dirichlet eigenfunctions at one on $H$ that are **exactly the restrictions of two Dirichlet eigenfunctions at one on $Q$**. Both are $M$ even on $H$. They have $\partial_x w|_I=0$ and solve the complete chamber return with their actual aperture Cauchy data. The common extension includes all of $\Gamma_-$, both crossings, the full exposed face $\Sigma$ and the full aperture. This differs from tuning three eigenvalue locations separately.

The first body rotates about the $x$ axis. One of these modes is $J$ even and the other $J$ odd. The physical pressure fails. We then deform the construction to a nonrotating analytic body, still $J$ symmetric, retaining one exact $J$-even common mode. For this perturbation we also give a finite-carrier obstruction to a second $J$-even phase of the same polynomial class, and a separate physical pressure test. There is no assertion of a two-dimensional $J$-even extension space.

## 2. The transverse initial data

Let $\delta>0$ be small, $r^2=y^2+z^2,\ s=\delta r^2$. Fix $a=1,b=2,c=3$ and let
\[
 D=4s\partial_s^2+8\partial_s,\qquad
 F_j(s)=(s-a)^2(s-b)^2(c-s)H_j(s)\quad(j=0,2).
\]
Choose real polynomials with $H_0>0$ on $[0,c+1]$ and
\[
 DF_0(c)=D^2F_0(c)=0,\qquad D^3F_0(c)=-48,\qquad
                         DF_2(c)=2(3-\pi^2).                   \tag{C1}
\]
For example choose $H_0(c)=1$ and prescribe the jets of $F_0$ successively through order six. The value and first derivative are fixed, the third and fifth derivatives can be set to zero, and the three displayed powers of $D$ have nonzero leading coefficients $(4c)^j$, so determine the second, fourth and sixth derivatives. Division by the simple factor at $c$ gives the jet of $H_0$ through order five. Add a sufficiently large positive multiple of $(s-c)^6$ to its Taylor polynomial to give the desired positivity by compactness. One can add a further positive multiple of $(s-c)^{2d}$ for any $d\ge4$. Take $H_2(c)=0$ and $H_2$ affine, choosing its derivative by (C1). Put
\[
 F_\delta=F_0+\delta^2F_2,\qquad
 \Phi(x,s)=\cos(x\sqrt{1+\delta D})F_\delta(s).
\]
Here $\Phi$ also depends on $\delta$. The last formula is the Taylor series in the nilpotent operator $\delta D$ acting on polynomials of the indicated finite degrees, so is a finite algebraic operation. Directly,
\[
 \Phi(0,s)=F_\delta(s),\quad \partial_x\Phi(0,s)=0,\qquad
         (\partial_x^2+1+\delta D)\Phi=0 .
\]
Since $\Delta_{y,z}(z h(s))=\delta z D h(s)$, and likewise for $y$,
\[
                  W_1=z\Phi(x,s),\qquad W_2=y\Phi(x,s)          \tag{C2}
\]
are entire real Helmholtz functions with even $x$ parity. To third order, uniformly with every fixed number of derivatives on compact sets,
\[
 \begin{split}
 \Phi={}&F_\delta\cos x-\tfrac{\delta}2x\sin x\,DF_\delta
 +\tfrac{\delta^2}8(x\sin x-x^2\cos x)D^2 F_\delta\\
 &+\tfrac{\delta^3}{48}((x^3-3x)\sin x+3x^2\cos x)D^3F_\delta
 +O(\delta^4).
 \end{split}                                                     \tag{C3}
\]
This is just the expansion of $\cos(x\sqrt{1+t})$ at $t=0$.

## 3. Two crossings and the correct continuations

Write $x_1=\pi/2,\ x_2=3\pi/2$. Fix a small $\eta>0$, to be decreased in the closing step. For $0\le s\le c-\eta$ away from fixed small neighborhoods of $a,b$, (C3) and positivity of the perturbed factor $H_0+\delta^2 H_2$ give simple roots near $x_1,x_2$ for every sufficiently small $\delta$. In either of those neighborhoods $DF_\delta$ has a fixed positive lower bound by the strict double minimum at its center. There put
\[
 A_0=F_\delta,\qquad B_0=\delta DF_\delta/2,\qquad
                 \lambda=A_0/(A_0+B_0)\in[0,1].
\]
On $0\le x\le7\pi/4$,
\[
       \frac{\Phi}{A_0+B_0}
       =\lambda\cos x-(1-\lambda)x\sin x+O(\delta).
\]
This holds with derivatives in $x^2$ by evenness and the finite series. The model has exactly two zeros there as a function of $x^2$, one with $0\le x\le x_1$ and the other with $\pi\le x\le x_2$. For $0<\lambda<1$ use the strictly increasing $x\tan x$ on each of these two intervals up to its pole. Opposite signs of sine and cosine exclude the gaps. At the endpoints in $\lambda$ use the explicit functions. Both roots are simple in $x^2$, including the lower one at zero with derivative $-1$ for $\lambda=0$. Compactness gives a uniform lower bound on the absolute derivative at the roots. The perturbed value at zero remains exactly $\lambda$, so the lower root in $x^2$ remains nonnegative. This analysis matches the roots away from the two neighborhoods.

Call the upper positive root $g(s)$. Choose the square root of the lower root in $x^2$ with sign $+,-,+$ successively on $[0,a),(a,b),(b,c-\eta]$, and call it $f(s)$. The signed root extends real analytically across each zero. In fact $\partial_{x^2}\Phi$ there is $-\delta DF_\delta/2<0$ and the implicit equation factors the lower root in $x^2$ as $F_\delta(s)$ times a positive analytic unit. Both sheets have $g>|f|$ throughout. At the corresponding physical radii $r_i=\sqrt{a/\delta}$ and $r_o=\sqrt{b/\delta}$ the signed slopes are exactly
\[
                   f_r(r_i)=-1,\qquad f_r(r_o)=1 .              \tag{C4}
\]
Indeed $\partial_rF_\delta(\delta r^2)=0$ there and $\delta DF_\delta$ equals the second physical radial derivative of $F_\delta(\delta r^2)$ at either minimum. The quadratic part of $\Phi$ is a positive multiple of $(r-r_*)^2-x^2$. Thus the smooth continuations of the sheet change signs at the required circles and each has a right-angle crossing with its mirror.

## 4. Closing the two sheets on the positive side

This step makes the profile bounded without prescribing a wall on an arbitrary truncation. Let
\[
   C_\delta(x)=\delta^{-3}\Phi(x,c),\qquad
   L_\delta(x,s)=\int_0^1\partial_s\Phi(x,c+t(s-c))\,dt .
\]
The choice (C1) gives
\[
 \begin{split}
 C_\delta(x)&=x(\pi^2-x^2)\sin x-3x^2\cos x+O(\delta),\\
 L_0(x,s)&=\frac{F_0(s)}{s-c}\cos x .
 \end{split}
\]
The quotient at $s=c$ is defined by the derivative. All these expressions extend analytically in $\delta$ at zero. On $[x_1,x_2]$ both leading summands of $C_\delta$ are nonnegative and their zeros are disjoint. Thus $C_\delta$ is uniformly positive on a slightly larger interval $[x_1-\alpha,x_2+\alpha]$ with $x_1-\alpha>0$. Define
\[
       S=c-s,\qquad X=L_\delta(x,s)/C_\delta(x).
\]
The nodal equation is exactly $SX=\delta^3$. At $\delta=0,S=0$, $X$ changes sign with nonzero $x$ derivative at both $x_j$, and is positive in between.

Here are details ensuring the correct one of the two hyperbola branches is followed. Choose disjoint small endpoint intervals around $x_1,x_2$ where $X_x$ has fixed nonzero sign for all sufficiently small $\eta,\delta$ and $0\le S\le\eta$. Pick $\tau>0$ small. Then $X=\tau$ has one solution in each interval, with the two solutions bounding a central interval on which $X\ge\tau$, by compactness and the shape at $S=\delta=0$. For $S\in[\delta^3/\tau,\eta]$ the two solutions of $X=\delta^3/S$ in those endpoint intervals are simple and distinct. They coincide at $S=\eta$ with the two roots already selected there, one per interval. At $S=\delta^3/\tau$ they have $X=\tau$. For the remaining portion $X\ge\tau$ use the coordinates $S,x$. On a fixed neighborhood of the limiting central interval we have $X\ge\tau/2$ for all sufficiently small $S,\delta$. The equation $S X=\delta^3$ has a unique small solution $S(x)$ by monotonicity in $S$ and the implicit function theorem. The condition $X=\tau$ on this curve gives exactly the two previously obtained joining points since it forces $S=\delta^3/\tau$. Between them $X\ge\tau$, hence $0<S\le\delta^3/\tau$. These descriptions agree on analytic continuations around the joins. In particular the joined arc is simple, lies entirely at $x>0$, and the gradient of $\Phi$ is nonzero there. The enclosed part of the meridian in $s\ge c-\eta$ also lies at $x>0$. A monotone graph representation of this short closing arc is unnecessary.

Take $\delta$ small enough for all of the preceding choices and fix it at a positive value. The signed lower sheet, upper sheet and closing arc form a simple curve in the half-meridian $r\ge0$ between two distinct points on the axis. Both graphs are analytic in $r^2$ at the axis. Rotation yields a compact connected analytic embedded sphere, bounding a connected open material $A$ with connected exterior. This follows also by rotating the meridian interior obtained by adjoining the axis segment and using the smooth caps at its endpoints. The material is single-sided and lies in $r<\sqrt{c/\delta}$ with $|x|\le 2\pi$ after the choices above. For $s\le c-\eta$ it has fibers $f<x<g$. It rotates about the $x$ axis and is $J$ invariant.

## 5. Topology, interface data and the pressure

The positive closing arc is separated from its mirror. On the graph region the two complete walls meet only at the indicated circles, and $A\cap B$ consists precisely of $a<s<b,\ f<x<-f$. The bounded common fluid is
\[
                 H=\{s<a,\ -f<x<f\}.
\]
The graph description gives all components there. In the outer strip $c-\eta<s<c$ each closing arc and its reflection bound a disk in their respective half-meridians together with the two root endpoints' connecting segment at $s=c-\eta$. The complements of those attached disks toward increasing $s$ are connected to the free region $s\ge c$. Thus no other bounded common fluid is created. In particular the mirror disk $I$ has area $\pi a/\delta$. For $s\le a/2$ one has $f>1$ uniformly for small $\delta$, so $|H|\ge\pi a/\delta$. The nonoverlapping materials above the disk there have fiber lengths $g-f>2$, giving $|A\triangle B|\ge 2\pi a/\delta$. The clearance $g-|f|$ in the graph region has a positive lower bound by the root estimates. Both crossings have the fixed angle (C4).

The positive part of $Q$ is $H\cap\{x>0\}$. On the negative side, for $s<a$ the fibers are $-g<x<0$, for $a<s<b$ they are $-g<x<f$, and beyond $b$ the negative part is the reflected material there. The pieces communicate through the indicated open sections. The true negative annulus $\Gamma_-$ on $a<s<b$ belongs to $x=f$ and the upper hidden wall $\Gamma_h$ is the same sheet for $s<a$. The remaining exposed negative face $\Sigma$ consists of the reflection of the upper graph, the closing arc and the lower graph beyond $b$. These give the full boundary up to edges. The opening and the exposed face are separated by a positive distance. The rooms are connected Lipschitz domains, using the nonzero angles at the circles.

By (C2) the two functions vanish on the two complete physical walls. Their restrictions to $Q$ and $H$ are therefore Dirichlet modes there. They are independent in every open subregion by analyticity and the independent factors $y,z$. On the aperture both have $\partial_x W_j=0$. With $a_j=-i W_j|_I$ as the negative impedance input, one has $C_-a_j=-a_j$ and $C_+(-C_-a_j)=-a_j$, equivalently $C_+C_-a_j=a_j$. Their pressure on $\Sigma$ is the actual normal derivative from $Q$. This calculation makes no independent choice of the two sets of Cauchy data.

These specific pressures cannot give $\beta$ even by arbitrary complex linear combinations. Equality of the pressure together with the Dirichlet data on an exposed open patch would identify the envelope field $Z$ there and then throughout $E$ with the corresponding entire combination of (C2), by Cauchy uniqueness. In the exterior mirror plane, at fixed $y=0$ and large real $z$ this field is polynomial in $z$ instead of $e^{iz}+O(1/|z|)$. No polynomial has the latter behavior. The test of the **full** space below covers this body as well as the perturbation. A separate exclusion for this first body is the usual rotating-pair argument.

## 6. An exact nonsymmetric change, with a physical test on all room modes

Choose $H_0$ above with degree at least eight. Change the first initial data by
\[
 U_\epsilon(0,y,z)=z\left[F_\delta(s)
              +\epsilon (s-a)^2(s-b)^2 \delta z^2\right],\qquad
 \partial_xU_\epsilon(0,y,z)=0 .                                 \tag{C5}
\]
Keep $\delta$ fixed and take a sufficiently small nonzero real $\epsilon$. Use $\cos(x\sqrt{1+\Delta_{y,z}})$ on the polynomial initial data. Again this series in the Laplacian terminates. Its result is odd in $z$ and even in $x,y$. Divide by $z$ to obtain a real analytic even function $\Phi_\epsilon$ of all three coordinates, extending across $z=0$. It is a small perturbation of $\Phi$ with derivatives on every fixed compact set.

Away from the circles the gradient on the selected surface of $\Phi$ is nonzero. This remains true on any of its compact parts in the perturbed construction, and ordinary implicit continuation in a tubular chart gives a unique small normal graph there. Near either crossing, use the equation for $\Phi_\epsilon$ in $x^2$ as in §3. The data (C5) retain the double factors, and $\partial_{x^2}\Phi_\epsilon$ stays strictly negative at them. Thus the signed lower root extends real analytically, agreeing with the ordinary continuations. Its slopes are again exactly (C4). Indeed the transverse Laplacian after dividing by $z$ is
\[
       \partial_y^2+\partial_z^2+2z^{-1}\partial_z
\]
on even polynomials in $z$. At the double factors the last term vanishes, including at $z=0$ by factoring the derivative there. The transverse Hessian has only the radial entry. The same signed-square-root calculation applies. These continuations preserve a legal embedded sphere and the paired topology. More explicitly the graph regions persist on smaller fixed collars with strict clearance away from crossings, and the closing arc is changed in a compact subset strictly in $x>0$ by an ambient small isotopy, together with the reflected change in $x<0$. Near each crossing both signed surfaces have the same two transverse labels as before. They can be straightened simultaneously by their signed graph defining functions. These local identifications can also be joined by integrating a partition-of-unity combination of the deformation velocities solving both normal equations near the intersections, and one normal equation elsewhere. The resulting compactly supported ambient isotopy of the pair preserves all components. The volume lower bounds of §5 persist, for example with a factor $1/2$. The exact common $J$-even mode $U_\epsilon$ on $Q,H$ has $h_I=0$.

### Absence of rotational patches

In the choice of $H_0$ make the last positive multiple of $(s-c)^{2d}$ large enough that $H_0'(a)<0$. Then $h=(c-s)(H_0+\delta^2 H_2)$ satisfies $h(a)>0,\ h'(a)<0$. At $r_i$ put $t=r-r_i$ and write the divided data as $A_2(\phi)t^2+A_3(\phi)t^3+O(t^4)$, with $z=r\cos\phi$. The divided transverse operator has radial part $\partial_r^2+3r^{-1}\partial_r$ and angular terms of order $O(t^2)$ on these data. In particular the signed root satisfies
\[
        f(r,\phi)=-t\left[1-\left(A_3/A_2+3/(2r_i)\right)t+O(t^2)\right].
\]
To verify this, the coefficient of $x^2$ in $\Phi_\epsilon$ is $-A_2-(3A_3+3A_2/r_i)t+O(t^2)$, and terms in $x^4$ do not enter. The ratio $A_3/A_2$ is the radial log derivative after removing the double factor in $t$. Its angle dependence comes only from $h(s)+\epsilon s\cos^2\phi$. It is nonconstant since $h(a)-a h'(a)>0$ and $\epsilon\ne0$. Thus the body lacks the $x$ rotation.

A continuous rotation group preserving the body fixes its centroid on the $x$ axis by the $y,z$ reflections. Any axis of full rotational symmetry must contain that centroid. There cannot be two distinct such axes, since their infinitesimal rotations and bracket generate all rotations through the centroid, and the $x$ width is much smaller than each transverse width. Hence the axis, if it existed, would be preserved as a line by both coordinate reflections and would have to be parallel to a coordinate axis. The unequal widths exclude the $y,z$ axes and the preceding jet excludes $x$. On an analytic connected boundary infinitesimal rotational tangency on any open patch would propagate over the whole boundary by analytic continuation and imply global invariance by the rotation flow. This also excludes open rotating patches.

### The prescribed pressure on the entire return space

Denote reflection in $z$ by $K$. The perturbed domains remain $K$ symmetric. On $H\cap\{z>0\}$ the function $U_\epsilon$ is strictly positive. Indeed the divided function is positive between the aperture and its first positive root. This follows at the unperturbed body from the first-root construction, persists on compact regions away from the zero walls, and follows in uniform collars from the simple-root property away from the crossing and the strictly negative $x^2$ derivative near the crossing. The factor $z$ is positive on the indicated half. This half is connected and Lipschitz. Its principal Dirichlet eigenvalue is therefore one and simple. For example, minimize the Rayleigh quotient by compactness and take the absolute value of a real minimizer. A nonnegative first mode is positive by the interior strong minimum principle. Orthogonality with $U_\epsilon$ forces its eigenvalue to equal one. A sign-changing minimizer is impossible since its absolute value would be positive everywhere, proving simplicity. Consequently the entire $K$-odd real Dirichlet eigenspace at one in $H$ is spanned by $U_\epsilon$.

If $w$ is a full $Q$ mode with $h_I=0$, then its restriction to $H$ is $M$ even by analytic Cauchy uniqueness on $I$, hence vanishes on both hidden walls. Its $K$-odd part on $H$ is therefore proportional to $U_\epsilon$, and so is its $K$-odd part on $Q$ by continuation. This argument uses $h_I=0$. For an unrestricted room mode the difference of the two reflected fields need not vanish on either side of $H$. We next test the actual pressure on the full space without making a hidden equality assumption.

### A persistent full-space pressure gap

Keep $\delta$ fixed. On the unperturbed rotating body choose an open annular band $S$ with compact closure in the smooth exposed face, away from the axis and the circles. Let $R=\sqrt{c/\delta}$. Every Fourier mode in the angle $\phi$ of a Dirichlet eigenfunction at one on $Q$ is itself a Dirichlet eigenfunction or zero, by rotation projections. For $|n|>R$ its angular derivative energy is at least $(n/R)^2$ times its squared norm, ruling it out. Thus all room pressures on $S$ lack these orders.

The true $\beta$ has a nonzero projection on $S$ in **every** order. The exterior solution projected to order $n$ has zero trace there. If the corresponding pressure vanished as well, zero extension and unique continuation would imply that projected total vanishes in $E$. Its incident term is the projection of $e^{iz}$, independent of $x$ and nonzero for some small fixed transverse radius. This follows by the Taylor expansion, whose first such coefficient is $i^{|n|}(r/2)^{|n|}/|n|!$. Sending $x$ to infinity at this radius contradicts the $O(1/|x|)$ outgoing correction. Hence a smooth compactly supported test of that order on $S$ annihilates the full room pressure space and pairs nontrivially with $\beta$.

For sufficiently small $|\epsilon|$ this gives, on the images $S_\epsilon$ of the same band, a constant $c_*>0$ independent of $\epsilon$ with
\[
  \inf\left\{
      \|\beta_\epsilon-\partial_n w\|_{L^2(S_\epsilon)}:
       w\in H^1_0(Q_\epsilon),\quad(-\Delta-1)w=0
      \right\}\ge c_* .                                        \tag{C6}
\]
Indeed use the simultaneous ambient diffeomorphisms above, equal to the identity outside a fixed large ball and converging smoothly to the identity as $\epsilon\to0$. The exterior pressures on the band converge. To check this, truncate at an enclosing sphere with exact outgoing Dirichlet-to-Neumann condition and the fixed incident load there. The pulled-back sesquilinear forms on the common $H^1$ space with zero wall data converge in operator norm by the Jacobian and coefficient formulas. The limiting operator is invertible by the usual outgoing Dirichlet argument, also given in the exterior-screen proof in ports.md of the HM main notes. Briefly, the exact spherical outgoing operator has eigenvalues $h_l^{(1)\prime}(R_0)/h_l^{(1)}(R_0)$ at radius $R_0$, with positive imaginary parts by the Wronskian and negative real parts for large $l$. Thus the truncated form is coercive after a compact correction and its kernel vanishes by the imaginary flux and continuation. Inversion is stable by the Neumann series. This gives $H^1$ convergence and local regularity on a slightly larger smooth exposed patch gives convergence of the pressures on the band. One may equally use weak conormal convergence there by Green's formula.

If (C6) failed along $\epsilon\to0$, take modes with mismatch tending to zero. Their $L^2$ norms are bounded. Otherwise divide by those norms, use the Dirichlet energy identity and compactness on the pulled-back domain to obtain weak $H^1$, strong $L^2$ convergence to a normalized limiting mode with zero pressure on the band. The conormal passes to the limit by Green's formula against smooth test extensions supported near that patch, since the pulled-back coefficients converge uniformly. Zero Cauchy data force the limiting mode to be zero, a contradiction. With bounded norms the same argument would give a limiting mode matching the true unperturbed pressure there, contradicting the high-order test. This proves (C6). Orthogonal projection on the finite-dimensional pressure span gives a separating test on each deformed band if desired. This estimate concerns the full return space and does not rule out an arbitrary unrelated impedance input in the first equation of (4) alone.

## 7. Why the polynomial construction cannot retain a second phase after this change

There is a separate exact obstruction internal to this construction. For the parameters selected below, every real $M$-even Helmholtz function with polynomial data on $x=0$ vanishing on the common-mode wall patch is proportional to $U_\epsilon$ when $\epsilon\ne0$. Even arbitrary polynomial degree and arbitrary $y$ parity are allowed. At $\epsilon=0$ the space is exactly the span of (C2), in particular it has only one $J$-even direction.

Write $F=zP$ for (C5) and $G$ for the competing polynomial. Put
\[
             L=\sqrt{1+\Delta_{y,z}}-1,\qquad A_F=e^{ixL}F .
\]
All these operators terminate on the polynomials concerned. The fields are $\Re(e^{ix}A_F)$ and $\Re(e^{ix}A_G)$; the coefficients of $\bar A_F$ below are conjugated with the variables kept real, hence also define polynomials.

### A common graph forces the two polynomial amplitudes to be collinear

Take a patch of the lower sheet with $z\ne0$, $x=f(y,z)$ nonconstant and $A_F$ nonzero. Such a patch exists. For the original radial data with $s$ in a compact subinterval of $(0,a)$, $A_F/z=F_\delta+O(\delta)$ at the selected bounded $x$. At a fixed point there this stays nonzero for small $\epsilon$. The analytic sheet is nonconstant since it reaches the first crossing. Both fields vanishing there implies
\[
                  A_F\bar A_G-A_G\bar A_F=0
\]
on that graph. If this polynomial were nonzero, choose a line $u=u_0+t v$ cutting the patch, with $x=f(u)$ nonstationary there and with the restricted polynomial nonzero. These conditions can be met by moving $u_0$ slightly to avoid the common zero locus of the coefficients in $x$, then choosing a direction. Locally $t=t(x)$ is analytic and algebraic over $\mathbb C(x)$ by the polynomial equation. On the same arc
\[
                   e^{2ix}=-\bar A_F/A_F
\]
would then be algebraic over $\mathbb C(x)$. This is impossible. An identity with polynomial coefficients in $x$ among powers of this exponential would extend to the complex plane. Setting $x=-iT$ and dividing by the largest exponential shows that its nonzero leading polynomial would tend to zero as $T\to+\infty$. Thus collinearity is a polynomial identity, valid for all $x,y,z$.

### Degree rigidity

Let $N$ be the degree of $F$ and $M_0$ that of nonzero $G$, and denote the top homogeneous parts by $F_N,G_{M_0}$. Here $F_N$ is a nonzero multiple of $z r^{N-1}$ and $N>3$. Scale $(x,y,z)\mapsto(t^2x,ty,tz)$ and keep the highest weighted terms in the collinearity identity. In $A_F$ they give $e^{ix\Delta_{y,z}/2}F_N$, and similarly for $G$. Indeed every higher Laplacian power in $L$ decreases the weighted degree. With $v=ix/2$ this says the cross product of the two heat polynomials at $v,-v$ is symmetric under $v\mapsto-v$.

The linear coefficient gives $(\Delta F_N)G_{M_0}=F_N\Delta G_{M_0}$, where here $\Delta$ is transverse. Hence for $C=N^2-1>0$,
\[
                 r^2\Delta G_{M_0}=C G_{M_0}.
\]
This identity also holds for $F_N$. Either homogeneous polynomial of degree $d=N,M_0$ has a Laplacian equal to $C$ times itself divided by $r^2$. Repeating the polar formula, the heat polynomial divided by its constant term has first coefficients, in $v/r^2$,
\[
        1,\quad C,\quad C(C-4d+4)/2,\quad
                C(C-4d+4)(C-8d+16)/6 .
\]
A series ending sooner has the corresponding zero factors. The cubic coefficient of the symmetry identity therefore forces
\[
                (16 C/3)(M_0-N)(M_0+N-3)=0 .
\]
In particular $M_0=N$. This argument has imposed no cutoff on the competing polynomial.

### Divisibility and the remaining motion

Choose $H_0$ precisely as its degree-five Taylor polynomial at $c$ plus $A(s-c)^{2d}$, $d\ge4$, $A>0$ sufficiently large. This accomplishes the previous positivity and derivative choices. We claim $P$ and $Q_F=LF/z$ are coprime in $\mathbb C[y,z]$. First take $\epsilon=0$. In the variable $s$ these polynomials are $F_\delta(s)$ and $(\sqrt{1+\delta D}-1)F_\delta(s)$. At $a,b$ the latter has leading term $\delta DF_0/2$ with nonzero coefficient. At $c$ it equals
\[
        \delta^3\left[DF_2(c)/2+D^3F_0(c)/16\right]
                    +O(\delta^4)=-\pi^2\delta^3+O(\delta^4)
\]
by (C1). All other roots of $F_0$ are simple and have $DF_0\ne0$ for large $A$. To see this set $h=A^{-1/(2d)}$ and $s=c+h v$. Then $H_0(c+hv)$ tends with derivatives on compact sets to $1+v^{2d}$ with $2d$ distinct nonzero complex roots. The rescaled $F_0(c+hv)/h$ tends to a nonzero multiple of $v(1+v^{2d})$ whose second derivative does not vanish at those roots. Thus $F_0''$ there has size comparable to $1/h$ and $F_0'$ is bounded. With $A$ fixed at such a value, for small $\delta$ the remaining simple roots persist and $(\sqrt{1+\delta D}-1)F_\delta/\delta$ converges to $DF_0/2$ there. This proves coprimality in $s$, and substitution preserves the Bézout identity.

For fixed such $\delta$ the total degrees of $P,Q_F$ stay unchanged under (C5). Coprimality persists for small $|\epsilon|$. Indeed after homogenization the set of pairs with a common factor of a given positive degree is closed by projective compactness of the factor and quotient coefficient spaces and continuity of multiplication. Only finitely many degrees occur, and a common factor supported at infinity is impossible for the limiting polynomials of full degrees.

Now differentiate the exact collinearity identity at $x=0$ to get $(LF)G=F LG$. Cancelling $z$ gives $Q_F G=P LG$, hence $P$ divides $G$. The degree result gives
\[
                        G=(\alpha y+\beta_0 z+\gamma)P .
\]
The commutator with a linear multiplier in $L$ is its gradient dotted with $\nabla (1+\Delta)^{-1/2}$, by expanding the Laplacian powers. Substitution gives
\[
      [\alpha(z\partial_y-y\partial_z)-\gamma\partial_z]\,
                            (1+\Delta)^{-1/2}P=0.
\]
The bracket commutes with $\Delta$ by Euclidean invariance, so it annihilates $P$ itself. The two terms have opposite $y$ parity and $P$ depends on $z$, forcing $\gamma=0$. For $\epsilon\ne0$, $P$ is not radial and $\alpha=0$ as well. At $\epsilon=0$ the two surviving directions are exactly (C2), as claimed.

This obstruction concerns polynomial mirror Cauchy data. It does not constrain every possible analytic continuation out of an arbitrary chamber. It explains a loss of phase in the explicit symmetry-breaking operation, independently of the physical pressure exclusion (C6).
