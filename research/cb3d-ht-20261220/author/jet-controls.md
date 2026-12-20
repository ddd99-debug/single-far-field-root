# Paired corner coefficients on a genuine spectral level

We test the proposal to correct all the paired jets of the two **actual** room modes by supported changes converging to a seam. The issue is not just preserving the eigenvalue. The weaker real row in the fourth harmonic is borderline in the slope of these changes. At any already paired fourth jet the principal response has a real integral constraint around the seam, even with perfectly nonzero phase drift. We derive it with a remainder on the curved finite chamber. This concerns the chamber step, prior to the separate pressure test (1).

## Set-up

Use a fixed finite room of [the spectral construction](spectrum.md) after the double eigenvalue has been set to one, keeping the $S$ symmetry. More generally its assembly away from the edges may vary with the same hypotheses: both double modes $S$-even, three independent compensation directions away from the edges, and the two prescribed parabolic corners interchanged by $S$. Perturbations supported away from those corners can break the extra $Z$ symmetry. At one corner use that manuscript's parabolic coordinates $u,v>0$, $P=\sqrt a+u,\ D=\sqrt a-v$, meridian radius $r=PD$, angular variable $\vartheta$. Set $u=s\cos t,\ v=s\sin t$, $0<t<\pi/2$. Write the two real orthonormal eigenfunctions as a column and multiply by $\sqrt r$ to get $F$. Use the operators
\[
 V(u)=(\sqrt a+u)^2+(\partial_\vartheta^2+1/4)/(\sqrt a+u)^2,\qquad
 \mathcal L=2V(0).
\]
The equation is
$(\partial_u^2+\partial_v^2+V(u)+V(-v))F=0$.
Both components are analytic at the seam by separation as proved in the spectral note. Write $B_n$ for the coefficient of $\sin nt$ in the **homogeneous polynomial of degree $n$** restricted to the unit circle (not the projection of the total field at a positive radius). In particular
\[
 F=s^2 A\sin2t+s^4\left[B\sin4t-\frac{\mathcal L A}{12}\sin2t\right]+O(s^5),
 \quad A=B_2,\quad B=B_4 .                                         \tag{44}
\]
This follows by the differential equation and zero traces. Pairing under $R$ requires the vanishing of the vector $B_n$ for every $n$ divisible by four, since the required symmetry at this end is $(u,v)\mapsto(-v,-u)$, under which the indicated sine is odd. Conversely if they all vanish the difference with the reflected field cannot have a first nonzero homogeneous polynomial: this would be harmonic with zero traces on the axes, odd under the reflection. Thus this is exactly the jet problem in the given analytic collar.

For small $h>0$ move the side $v=0$ outwards in coordinate units by $\epsilon t_0(s/h,\vartheta)$ and $u=0$ outwards by $\epsilon t_1(s/h,\vartheta)$, with fixed smooth real profiles compactly supported in $1<s/h<2$, making the $S$ copies in the other collar. In physical units the speeds acquire the metric factor $\sqrt{P^2+D^2}$. A motion on a face of $A$ induces the rotated motion on $B$ at the other room and vice versa, as in §3 of the spectral note. For each fixed $h$ take the exact compensation curve there to preserve the whole double level. The basis is continued orthonormally with zero matrix of inner products between its Eulerian derivative and the old basis, which is possible by infinitesimal orthogonal rotation since the original traces vanish. A dot denotes derivative in $\epsilon$ at zero.

## A response including the perpendicular order

For $n=4,8,\ldots$ fixed and $t_\pm=t_0\pm t_1$, the following formula holds in each fixed angular $C^j$ norm as $h\downarrow0$:
\[
\begin{split}
 h^{n-1}\dot B_n={2\over\pi}\int_1^2 \rho^{-n}
   \bigg\{2 A t_-+h^2\rho^2\bigg[
   4 B t_+ -{(\mathcal L A)t_-\over6}
               +{\mathcal L(A t_-)\over 2(n-1)}
   \bigg]\bigg\}\,d\rho+o(h^2).                                     \tag{45}
\end{split}
\]
The expansion is uniform for profiles in a bounded subset of $C^\infty$ with the indicated support. All real rows act on the same profiles. We prove it before considering its price.

### Actual residual and angular estimates

The three compensation coefficients have derivatives $O(h^3)$ by the Hadamard formula, since both conormals are $O(h)$ on the support of surface size $O(h)$. The Eulerian derivative $\dot\psi$ solves the homogeneous equation in the room with boundary values minus the normal speed times each outward conormal. In the collar $F'=\sqrt r\,\dot\psi$ has the same equation as $F$, with boundary data $t_0\partial_v F$ at $v=0$ and $t_1\partial_u F$ at $u=0$. In particular the apparent height and conormal metric factors cancel. The fixed finite compensation terms on the remaining faces are retained in the global estimates below.

The $H^1$ norm of $\dot\psi$ is $O(h)$. In fact the side data of size $O(h)$ have a lift of $H^1$ size $O(h)$ by cutoff extensions a distance $c h$ into the room on boxes of transverse area $O(h^2)$, with the same estimates after any fixed number of angular derivatives. Use an $O(h^3)$ lift on the far compensation disks. On subtracting the lift solve on the orthogonal complement of the double space, bounded from the dual form space to the form space by the fixed spectral gap, and use the chosen normalization on the double space. This proves the bound. In a slightly smaller collar every fixed angular derivative has the same $H^1$ estimate. For example, subtract the local lift and use the zero side traces. Difference quotients in the periodic coordinate commute with the equation and the lifted right hand sides have all fixed angular derivatives bounded in the dual of $H^1_0$ by $C_j h$. On nested collars the local energy estimate gives the next $H^1$ bound from the $L^2$ bound on the difference quotient, itself given by the previous $H^1$ estimate. No uniform spectral gap for moving families is used.

Use scaled variables $(u,v)=h(\xi,\eta)$, $(\xi,\eta)=\rho(\cos t,\sin t)$, and write
$G=h^{-1}F'(h\xi,h\eta,\vartheta)$.
On the quadrant up to radius $c/h$, all fixed $\vartheta$ derivatives have bounded energy in the transverse derivatives. The scaled $L^2$ norms on dyadic annuli of radius $T$ are $O(T)$ by angular Poincaré in $t$, using the zero traces, with a fixed bounded lift on $1\le\rho\le2$. The scaled equation is
\[
      \Delta_{\xi,\eta}G+h^2[V(h\xi)+V(-h\eta)]G=0.
\]
The traces at $t=0,\pi/2$ respectively are, with signs $+,-$,
\[
  t_i(\rho,\vartheta)\left[2\rho A+
      h^2\rho^3(\pm4B-\mathcal L A/6)\right]+O(h^3).               \tag{46}
\]
All such bounds include each fixed finite number of angular derivatives.

### Reading the coefficient on an inner arc

One must take care with the singular test for a high $n$. On a fixed quarter disk $\rho<c_0<1$ replace $G$ by $G_*$ with the same Dirichlet data and operator $\Delta_{\xi,\eta}+h^2\mathcal L$. The difference has transverse $H^1$ norm $O(h^3)$ with every fixed angular derivative, by the $O(h)$ coefficient error in the brackets, the bounds just proved and coercivity on the disk for small $h$ (the angular second derivative has the favorable sign). On a slightly smaller annulus away from zero the error in the function and transverse first derivatives is also $O(h^3)$ in angular $C^j$ and transverse trace norm on a smaller fixed arc. This follows by the ordinary two-dimensional local $H^2$ estimate up to the straight axes with homogeneous traces, treating the angular derivatives as known.

The homogeneous degree-$n$ coefficients of $G$ and $G_*$ differ by $o(h^2)$ in any fixed angular $C^j$ norm. Here is one justification. They both have uniform bounds on all fixed transverse and angular derivatives near the corner. Indeed use §4 of the spectral note on a smaller fixed square, separately at every angular Fourier frequency $l$. The two one-dimensional positive operators there now have potentials $h^2 V_l(\pm h\xi)$, or the constant $h^2V_l(0)$. The same comparison gives bounds by polynomials in $N=p+h|l|$ times $\exp(-cN)$ on a smaller complex bidisk for each $p$-th separated extension, times the data norm for that frequency on the artificial side. In detail, the one-dimensional Dirichlet eigenvalues are between $cN^2$ and $CN^2$ by the form bounds, and their difference from the other potential is at least $c'N^2$ for small enough $h$. Thus the factor with zero initial value and final value one has initial derivative at most $C N e^{-cN}$ by the hyperbolic sine comparison. The normalized eigenvector has polynomial initial derivative by the equation and its energy. The complex growth of both initial-value problems is at most $\exp(CN |z|)$ after scaling the derivative by $N$. The square expansions hold by the product-basis integration argument there. The data norms on the artificial sides decrease faster than any inverse power of $1+|l|$, uniformly by the fixed angular estimates and trace inequality. This proves the claimed uniform bounds. From $O(h^3)$ in $L^2$ the required jet comparison now follows by Taylor extraction on a quadrant of radius $h^\gamma$. Extract degree $n$ with moments exact through degree $M$ to bound the error by
$C_M(h^{3-\gamma(n+1)}+h^{\gamma(M+1-n)})$.
Take $\gamma<1/(n+1)$ positive and then $M$ large. For angular uniformity apply the argument also to derivatives and use circle Sobolev embedding. At fixed $h$ these coefficients do give derivatives of the original coefficients, since the local separated representation for the original eigenfunctions is unchanged near the corner throughout the variation and is bounded on the artificial boundary data at any fixed derivative order.

On a fixed small arc of radius $\rho_0$ as above take the test with vector action
\[
             Z=\sin(nt)\left[\rho^{-n}
                +{h^2\rho^{2-n}\mathcal L\over4(n-1)}\right].
\]
Operators are moved by periodic integration by parts, or applied frequency by frequency. For the inner normal into the hole the integrated expression $G\partial_\nu Z-Z\partial_\nu G$ equals $n\pi/2$ times the degree-$n$ sine coefficient of $G$, up to $o(h^2)$. To see this first use $G_*$. Its $n$-th sine projection is regular, begins in degree $n$, and is $O(\rho^n)$ at the origin in every fixed angular norm: the axes permit odd reflection for this constant transverse potential. Its radial Wronskian with $Z$ gives the factor $2n\int_0^{\pi/2}\sin^2(nt)\,dt=n\pi/2$ at zero. The residual of $Z$ under the constant operator has just the term $h^4\rho^{2-n}\mathcal L^2\sin(nt)/(4(n-1))$ with integrable product of size $O(h^4)$ up to the arc. The arc and coefficient comparisons now transfer the formula to $G$. This avoids integrating a divergent singular test directly against lower polynomial terms of the curved equation.

### Reading the same coefficient from the moved faces

Multiply $Z$ by a radial cutoff equal to one until radius $c/(2h)$ and zero past $c/h$ in the fixed collar. The integrated Green residual over $\rho_0<\rho<c/h$ is $O(h^3)$ with each fixed angular derivative. Indeed the nonconstant coefficient error in the operator applied to the test is bounded as a differential operator in $\vartheta$ of fixed order by
$C(h^3\rho^{1-n}+h^4\rho^{2-n})$, since $h\rho$ is bounded. On dyadic annuli the $L^1$ bound on $G$ and its angular derivatives is $O(T^2)$ in transverse variables (also uniformly in angle by one more derivative). Thus the sum is $O(h^3)$ for $n\ge4$, including $O(h^4|\log h|)$ when $n=4$. Cutoff terms are $O(h^n)$ after integration. The opposite signs of the two outward normal derivatives of the sine on the axes give the difference of (46). Dividing the inner-arc identity by $n\pi/2$ yields exactly (45), because the sine coefficient of $G$ is $h^{n-1}\dot B_n$.

## The second row and its actual price

Let
\[
 W=\det(A,A'),\qquad J=\det(A,B),\qquad
 m_\pm=\int_1^2\rho^{2-n}t_\pm(\rho,\vartheta)\,d\rho
\]
with prime denoting $\partial_\vartheta$. Taking the determinant with $A$ in (45) gives
\[
 \frac\pi2 h^{n-3}\det(A,\dot B_n)=4Jm_+
       +\frac{2}{a(n-1)}
            \left(Wm_-'+\frac{4-n}{6}W' m_-\right)+o(1).         \tag{47}
\]
In particular the term with the angular derivative is genuine. The leading parallel moment $\int\rho^{-n}t_-\,d\rho$ can independently be set to zero or assigned using a second radial profile, by independence of the two powers on $(1,2)$. An $h^2$ change of this first moment pays any remaining parallel contribution at the scale of (47) when $A$ is nowhere zero.

If $W$ never vanishes, the first-order part of (47) has exactly one real obstruction on smooth periodic data. Namely, setting $b_n=(4-n)/6$,
\[
       \int_0^{2\pi}\frac{|W|^{b_n}}{W}\,
              [Wm_-'+b_n W'm_-]\,d\vartheta=0
\]
by periodic differentiation, and integration after multiplying by this weight solves every target satisfying the condition. When $J\not\equiv0$, $m_+$ can supply the missing mean by a smooth bump on the nonzero set. However if $B=0$, required already for fourth-order pairing, this control contributes zero at every level. In a reflection subspace the weighted mean can vanish by parity, but for the extra $Z$ symmetry and an exactly double room the real plane and its reflected direction then fail the four-phase test of §3 of the spectral note. Breaking that symmetry has to be paid for.

This provides a countertest to a proposed flat interpolation. At the first potentially mismatched degree $n=4$ a family of velocity profiles of the form $h\,o(1)$ in fixed scaled $C^\infty$ norms changes $\det(A,\dot B_4)$ by $o(1)$. The shape derivative of $\det(A,B)$ additionally contains $\det(\dot A,B)$. For these velocities it is also $o(1)$, by the uniform degree-two estimate on $G$ proved above. In particular a fixed perpendicular fourth-order error cannot be removed in one affine correction on a shrinking ring by profiles of this kind, despite the divergent gain $h^{-3}$ for the parallel part. More generally, even at the $h$ velocity scale and $B=0$ the integrated perpendicular response with weight $1/W$ is $o(1)$ by (47). Both estimates concern linearized motions. They do not control the nonlinear derivative uniformly on a sequence of changing rooms. At higher degrees $n$ the small size $h^{n-3}$ might suffice for the oscillating part, but the lost mean and simultaneous control of earlier jets are unresolved.

The annular calculation does not rule out contributions from other radii, other edge profiles, or a nonlocal exact shape solve. It is independent of assuming any positive distance between the actual walls. Even complete correction of these jets would still have to satisfy the physical projection (3).
