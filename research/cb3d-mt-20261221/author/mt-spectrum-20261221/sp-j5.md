# A transverse two-ball vortex at an exact interior spectral level

Author proof and interval calculation for MT. Coordinates in this note are translated and reflected later when the calibration is used. Let \(p(X)=e^{iz}\), \(k=1\), \(c=21\), and take the balls of radius \(a\) centered at \(\pm(c/2)e_y\), where \(a\) is the zero of the spherical Bessel function \(j_5\) enclosed in **sp-j5.py**,
\[
                 a=9.35581211104274617143623\ldots .
\]
More precisely take the limit of the indicated positive-to-negative sign bisection, whose first 850 steps enclose at least one such zero. The initial interval contains at most one such zero. Between consecutive positive zeros of \(w(r)=rj_5(r)\), integration of \(w''+(1-30/r^2)w=0\) and Dirichlet Poincaré give spacing at least \(\pi\). Let \(U\) denote their actual exterior Dirichlet total field. The union is a disconnected *auxiliary* scatterer only.

**Claim.** Put
\[
 x_0=10.602196300321395388,\qquad z_0=-10.389948565790080057,\qquad
 D_0=\{(x,z): |(x,z)-(x_0,z_0)|\le 10^{-7}\}.
\]
Here the displayed finite decimals defining \(D_0\) are exact. In \(D_0\) there is exactly one zero \((x_*,z_*)\) of \(U(x,0,z)\). Its real Jacobian is invertible and
\[
 x_*-a>1.24,\qquad
 \left|\Re\left(e^{-iz_*}\frac{U_z-U_x}{\sqrt2}(x_*,0,z_*)\right)\right|>.015 .   \tag{V1}
\]
The solution is even in \(y\). The plane through the zero normal to \(e_x\) therefore has positive clearance from the entire pair. The isolated single-ball eigenspace for eigenvalue 1 consists precisely of the \(l=5\) harmonics, of real dimension 11. This arrangement differs from the previously archived coaxial example in **92f649.json** (old axial incidence, radius 5 and centers \(\pm8e_z\)) whose vortex is within the projected radius.

## 1. One infinite trace system including every azimuth

Let \(h_n=h_n^{(1)}\) denote the outgoing spherical Hankel function, \(j_n=\Re h_n\) at real arguments. Use normalized surface measure \(d\omega/(4\pi)\). At the lower ball take the polar axis \(+e_y\) and at the upper one \(-e_y\). In both systems measure azimuth \(\phi\) by \(z+i x\) in the transverse plane. Reflection in \(y\) identifies them. Let \(t\) be the polar cosine, and for \(0\le m\le n\) use
\[
 Y_{nm}=W_{nm}(1-t^2)^{m/2}P_n^{(m)}(t)e^{im\phi},\qquad
 W_{nm}^2=(2n+1)\frac{(n-m)!}{(n+m)!}.
\]
Here \(P_n^{(m)}\) is the ordinary derivative of the Legendre polynomial. Negative orders are the complex conjugates. This basis is orthonormal, with \(\sum_{|m|\le n}|Y_{nm}|^2=2n+1\). The input plane has on either sphere coefficients
\[
                   p_{lm}=i^l j_l(a)\,W_{l|m|}P_l^{(|m|)}(0)
\]
by the plane wave expansion. These formulas follow from the spherical harmonic addition formula with this normalized measure and the integral of \(e^{iat}P_l(t)/2\) on \([-1,1]\), equal to \(i^l j_l(a)\) by Rodrigues' formula.

Write \(f\) for the trace of the outgoing field radiated by one sphere alone in the representation, the same unknown on both spheres. Its separated exterior field is
\[
             \mathcal H f(r,\omega)=
        \sum_{n,m} f_{nm}\frac{h_n(r)}{h_n(a)}Y_{nm}(\omega).
\]
Let \(T\) transfer that outgoing field from the upper sphere to the lower sphere. The exact equation is
\[
                           (I+T)f=-p .                              \tag{V2}
\]
Indeed reflection gives the same equation on the other sphere. The series converges on separated sets, as quantified below. For any \(L^2\) solution of (V2), \(Tf\) is smooth because the spheres are disjoint, so \(f\) itself is smooth. The two outgoing fields added to the incident plane satisfy both full boundary conditions. Exterior uniqueness identifies the physical solution. Neither a single scattering approximation nor a division by the resonant \(j_5(a)\) is used.

## 2. Exact translation blocks

The operator \(T\) preserves each \(m\), with identical blocks for the two signs. For \(m\ge0\) define \(L\) on polynomials by
\[
 L(P_q)=i^{-q}h_q(c).
\]
With row \(l\), column \(n\), the block is
\[
 T^m_{ln}=(-1)^m i^{l+n}\frac{j_l(a)}{h_n(a)} W_{lm}W_{nm}
              L\!\left[(1-t^2)^m P_l^{(m)}(t)P_n^{(m)}(t)\right].       \tag{V3}
\]

Here is a derivation fixing all signs. In the lower frame write \(H_{nm}(X)=r^nY_{nm}(\widehat X)\). For a harmonic homogeneous polynomial \(H_n\), differentiation of a radial function gives
\[
 H_n(\nabla)g(r)=H_n(X)(r^{-1}d/dr)^n g(r).
\]
In the product rule the terms containing a contraction vanish by harmonicity. Thus \(H_{nm}(\nabla)h_0(r)=(-1)^n h_n(r)Y_{nm}\), by the spherical Bessel recurrence. For a regular Helmholtz solution near zero, its coefficient of \(j_l(r)Y_{lm}\) is \(\overline H_{lm}(\nabla)u(0)\). Indeed on each plane wave this holds by the same expansion as above, and integrating plane waves against spherical harmonics verifies it on every regular spherical mode. The local regular expansion follows by spherical projection and the radial equation, or this coefficient extraction follows by applying it only to the finite Taylor polynomial of order \(l\).

Changing the polar axis of the source contributes \((-1)^{n-m}\), leaving a net \((-1)^m\) after the differentiation just described. Expand the product \(\overline{Y}_{lm}Y_{nm}\) into zonal polynomials \(\sum_q A_q P_q\). In the homogeneous polynomial identity the term \(q\) comes with a factor \(|X|^{l+n-q}\). As a differential operator this gives \(\Delta^{(l+n-q)/2}\), hence the factor \((-1)^{(l+n-q)/2}=i^{l+n-q}\) acting on the outgoing solution off its pole. The zonal derivative of \(h_0(|X-ce_y|)\) at \(X=0\) gives \(h_q(c)\), since \(P_q(-1)=(-1)^q\). Evaluation at the target sphere multiplies by \(j_l(a)\), proving (V3).

The code computes \(B_j=L(t^j)\) by
\[
  B_j=\sum_{\substack{0\le q\le j\\j-q\ {\rm even}}}
      (2q+1)i^{-q} h_q(c)\frac12\int_{-1}^1 t^j P_q(t)\,dt .
\]
The integral with the factor \(1/2\) is \(j!/((j-q)!!(j+q+1)!!)\) by Rodrigues. It starts at \(1/(j+1)\) for even \(j\) or \(1/(j+2)\) for odd \(j\), and the ratio in the step \(q\mapsto q+2\) is \((j-q)/(j+q+3)\). The matrices of coefficients of \(P_l^{(m)}\) and \(P_n^{(m)}\) flank the matrix with entry \(\sum_{t=0}^m(-1)^t\binom mt B_{i+j+2t}\). Thus (V3) uses only finite arithmetic, with no quadrature. The Legendre coefficients and all Hankel values are calculated from factorials and \(h_0(r)=e^{ir}/(ir)\), \(h_1=(1/r-i)h_0\), \(h_{j+1}=(2j+1)h_j/r-h_{j-1}\).

## 3. Infinite remainders

Let \(P_N\) now denote the orthogonal projection onto all degrees \(n<N\). The squared Hilbert–Schmidt norm of the entire input degree \(n\) under \(T\) is
\[
 B(n)=\frac{2n+1}{2ac|h_n(a)|^2}\int_{c-a}^{c+a} r |h_n(r)|^2\,dr.          \tag{V4}
\]
This follows by the pointwise sum of \(|Y_{nm}|^2\) and the change \(r^2=a^2+c^2-2ac t\). For exact integration use
\[
 |h_n(r)|^2=\sum_{j=0}^n c_{nj} r^{-2j-2},\qquad
 c_{n0}=1,\qquad
 c_{n,j+1}=c_{nj}\frac{(2j+1)(n(n+1)-j(j+1))}{2j+2}.
\]
To check it, the recurrence for \(h_n\) makes \(|rh_n|^2\) a polynomial in \(r^{-2}\). The equation for \(w=r h_n\) gives \(v'''+4(1-n(n+1)/r^2)v'+4n(n+1)v/r^3=0\) for \(v=|w|^2\), yielding the coefficient recursion with the outgoing normalization. The \(j=0\) integral is logarithmic and the others are differences of powers divided by \(2j\).

For \(n\ge N\ge1\), \(c_{n,n-k}/c_{nn}\le(2/n)^k/k!\) by the positive recursion. At \(r\ge r_0>a\) the numerator of the squared Hankel ratio is at most its value at \(r_0\); bound the denominator below by its last term. Therefore
\[
 \sum_{n\ge N}(2n+1)\sup_{r\ge r_0}|h_n(r)/h_n(a)|^2
 \le E_N(r_0):=e^{2r_0^2/N} w^{N+1}
 \left(\frac{2N+1}{1-w}+\frac{2w}{(1-w)^2}\right),\quad w=(a/r_0)^2 .       \tag{V5}
\]
This proves convergence on separated sets, including derivatives by interior estimates away from the sphere. Taking \(r_0=c-a\) bounds the entire squared Hilbert–Schmidt norm of \(T(I-P_N)\). For \(M\ge N\) we compute the other tail exactly by subtraction:
\[
 H_M=\|(I-P_M)T P_N\|_{\rm HS}^2
     =\sum_{n<N}B(n)-\sum_{m=0}^{N-1}(2-\mathbf 1_{m=0})
             \sum_{l=m}^{M-1}\sum_{n=m}^{N-1}|T^m_{ln}|^2.                 \tag{V6}
\]
The subtraction is carried out in ball arithmetic, including all degrees of each sign.

## 4. Validated solve and a transverse zero

Run **sp-j5.py** with Python 3 and python-flint 0.7.1, in ordinary mode with assertions enabled. The complete stdout is **sp-j5-output.txt**. The certificate uses integer combinatorics, rational operations and Arb/Acb real and complex balls at 1100 bits including the matrix inverses. The real and imaginary parts of each analytic value are enclosed. The printed decimal summaries are not fed back. In particular \(j_5(a)\) need only be enclosed, not rounded to an exact zero inside the translation matrices.

Use \(N=66,M=106\). Every block inverse of \(I+P_NTP_N\) on its degree-truncated range has squared Frobenius norm below 100. The remaining diagonal is the identity. The strict enclosures in the script are
\[
 \begin{array}{ll}
 E_N(c-a)<5\cdot10^{-9}, & H_N<2\cdot 10^{-13},\\
 H_M<1.6\cdot10^{-23}, & \|f_N\|^2<1.21,\\
 \|(I-P_N)p\|^2<10^{-96}, &\mathrm{res2}<4\cdot10^{-30}.
 \end{array}
\]
Here \(f_N\) solves the projected equation and is zero off the range of \(P_N\). The plane tail is \(1-\sum_{l<N}(2l+1)j_l(a)^2\). The variable **res2** is the squared norm of \((I+T)f_N+p\) on \(l<M,\ |m|<N\). On the omitted azimuths the transferred density vanishes identically, since each azimuth is preserved. The norm of the full residual is at most
\[
 \sqrt{\mathrm{res2}}+\sqrt{H_M}\|f_N\|+\|(I-P_N)p\| < 5\cdot10^{-12}.
\]
The omitted operator has norm at most \((E_N(c-a)+H_N)^{1/2}\), by disjoint input columns in the Hilbert–Schmidt sum. Thus \(\|(I+T)^{-1}\|\le10/(1-10\sqrt{E_N(c-a)+H_N})<11\), and the error in \(f_N\) is below \(5.5\cdot10^{-11}\). This is a bound for the complete infinite equation.

Write \(U_N\) for the plane plus the two outgoing fields from \(f_N\). At all points at distance at least 16 from each center, one-sphere evaluation has norm below 6, by summing the first \(N\) contributions \((2n+1)|h_n(16)/h_n(a)|^2\) and adding (V5), as checked in the script. Hence
\[
                  |U-U_N|<6.6\cdot10^{-10},\qquad |U|,|U_N|<16
\]
throughout the radius-two ball about \((x_0,0,z_0)\), which has that clearance. In the evaluation on \(y=0\), both outgoing fields coincide. The code combines the \(\pm m\) terms by \(2\Re(z+ix)^m\) for \(m>0\), with the factor \(r^{-m}\) in the Legendre recurrence and \(r^2=x^2+z^2+(c/2)^2\). The normalized recurrence for the polynomial derivative \(P_l^{(m)}\) follows by differentiating the Legendre generating function. In particular the order-\(m\) initial term divided by \(r^m\) is \((2m-1)!!/r^m\). The plane and trace data are azimuth-even, so the two coefficient lists for opposite orders agree.

On the radius-one ball about the same point, the first and second directional derivatives of any of the displayed Helmholtz fields are bounded by \(4e\) and \(24e\), respectively, times their sup norms on the larger ball. Lift the function to a harmonic function in dimension four by multiplying by \(e^t\) in the extra variable. Differentiate the unit ball Poisson formula at its center. The first multiplier is \(4\omega\cdot v\) in direction \(v\), the second \(24((\omega\cdot v)^2-1/4)\). The same second-derivative bound holds for mixed real unit directions by polarization. Thus one may use a uniform Hessian bound 1100 for \(U\) and \(U_N\).

At the center the script proves \(|U_N|<10^{-13}\) and encloses its forward differences \(X,Z\) with common step \(10^{-14}\), obtaining
\[
 \frac{|\Re X\Im Z-\Im X\Re Z|}{\sqrt{|X|^2+|Z|^2}}>.029,\quad
 |X|+|Z|<3,\qquad
 |\Re(e^{-iz_0}(Z-X)/\sqrt2)|>.02 .
\]
The associated real matrix \(J=(X,Z)\) has least singular value \(>.029\) by the determinant bound. The derivative of the actual two-coordinate map differs from \(J\) at the center by less than \(2\cdot10^{-8}\) in operator norm, by the derivative bound on \(U-U_N\) and the Taylor estimate on each finite difference. Throughout \(D_0\) the difference is less than .00012 by the Hessian estimate. The map
\[
                      (x,z)\mapsto(x,z)-J^{-1}U(x,0,z)
\]
with complex values identified with real pairs has Lipschitz constant \(<.005\) there. Its center displacement is below \(2.4\cdot10^{-8}\), so it maps that closed disk into itself. This proves existence and uniqueness in the disk and nonsingularity. The same estimates and the phase change of at most \(10^{-7}\) prove (V1). A further enclosure in the same calculation is
\[
 \Re(e^{-iz_0}Z)<-.0094,\qquad \Im(e^{-iz_0}Z)>1.404 .
\]
The same derivative and phase errors imply
\[
 \Re(e^{-iz_*}U_z(x_*,0,z_*))<-.009,\qquad
 \Im(e^{-iz_*}U_z(x_*,0,z_*))>1.4.                                   \tag{V7}
\]
Reflection in \(y\) is inherited by exterior uniqueness.

Finally the degree-\(l\) radial equation in the ball has the regular solution \(j_l\) at eigenvalue 1. The code encloses all \(j_l(a)\) for \(0\le l\le9,\ l\ne5\) away from zero. Higher degrees have Rayleigh quotient at least \(l(l+1)/a^2>1\). The radial equation and simplicity of its regular solution therefore identify the entire eigenspace claimed at the start. No claim of matching of the auxiliary two-ball obstacle is involved.
