# A uniformly loaded circular line source under a unit axial plane

## Statement

Fix the original \(k>0\), coefficient-one plane in any direction \(d\), complete complex FF4 and the original sound-soft CB class with arbitrary competitor topology. Put a circle of radius \(R>0\) in a plane perpendicular to \(d\), with origin at its center after removal of the corresponding constant unit phase. Use its uniform probability measure \(\sigma_R\). Consider the prospective scattered field
\[
 C I_R(x),\qquad I_R(x)=\int\frac{e^{ik|x-y|}}{4\pi |x-y|}\,d\sigma_R(y),
 \quad C\in\mathbb C\setminus\{0\}.
\]
If its far field equals that of any original body, then the entire circle is in the interior of the body and the whole symmetry axis is disjoint from its closure. For each prescribed \(k,R\) only finitely many complex weights \(C\) can even pass the necessary equatorial conditions below. No weight is possible when \(kR\le\pi/4\), or whenever \(kR\) exceeds one absolute finite constant. There is no size or geometry bound on a competing body. The compact middle range is retained and there is no claim about all possible distributed sources. This checks a proposed exact counterexample mechanism for the original problem; no artificial incident correction is permitted.

## Proof

Write \(d=e_z\), \(\rho=\sqrt{x_1^2+x_2^2}\), and use dimensionless \(a=kR,x=k\rho,z=kx_3\) in the rest of the proof. Absorb the factor \(k/(4\pi)>0\) into a nonzero complex weight \(c\). The normalized outgoing potential is
\[
 K_a(x,z)=\frac1{2\pi}\int_0^{2\pi}\frac{e^{iD}}{D}\,d\phi,\quad
 D=\sqrt{x^2+a^2-2ax\cos\phi+z^2},\qquad U=e^{iz}+cK_a .
\]
An actual matching body's field agrees with this explicit field throughout its own fluid minus the source circle. Indeed removing a smooth curve from a connected open three-dimensional set preserves path connectivity by path transversality, and Rellich equality and continuation apply. The real part of \(K_a\) diverges to \(+\infty\) when the distance to the ring tends to zero at a fixed ring point: the local arclength integral of \(1/\sqrt{\epsilon^2+s^2}\) diverges logarithmically, the \((\cos D-1)/D\) correction is bounded, and the remote arc stays bounded. Two-sided comparison follows also directly from \(D^2=(x-a)^2+z^2+4ax\sin^2(\phi/2)\). Its imaginary part is smooth there. The true field is bounded at a fluid point and up to its own smooth wall, excluding source points in either location. The complete ring lies strictly inside the material. The explicit analytic field away from this ring has zero trace on every actual wall point by approaching through the own exterior.

On the axis \(K_a(0,z)=e^{iL}/L,\ L=\sqrt{a^2+z^2}\). At a true wall point there \(cK_a=-e^{iz}\), and with \(v=z/L,\ |v|<1\), we get
\[
 L U_z/e^{iz}=iL(1-v)+v,\quad
 L^2 U_{zz}/e^{iz}=1-3v^2-L^2(1-v^2)+iL(3v^2-1).
\]
The first derivative is nonzero. Rotational invariance of the explicit field gives zero horizontal derivatives on the axis. Thus the wall is locally a real graph \(z=g(x_1,x_2)\) there with horizontal tangent. Even for a body without assumed symmetry, the Helmholtz equation and symmetry of the explicit field give \(2U_{x_1x_1}=-U_{zz}\) at this zero. The graph condition gives \(g_{x_1x_1}=U_{zz}/(2U_z)\) real. The two formulas above require
\[
            3v^2-1+L^2(1-v)^2(1+v)=0.                             \tag{1}
\]
Any intersection with the wall is transverse to the axis and entails a material axis interval, with two distinct endpoints on the wall. The modulus of \(cK_a=-e^{iz}\) gives the same \(L=|c|\) at each endpoint, hence they must be \(z,-z\) with \(z\ne0\). Subtract (1) at \(v,-v\): its difference is \(-2L^2v(1-v^2)\ne0\). This excludes all axis contacts.

Let \(g_a(x)=\Im K_a(x,0)\), including its removable imaginary value at \(x=a\). The identity
\({\rm sinc}|X-Y|=(4\pi)^{-1}\int_{S^2}e^{i\omega\cdot(X-Y)}d\omega\)
gives
\[
 g_a(x)=\int_0^{\pi/2}J_0(a\sin\theta)J_0(x\sin\theta)\sin\theta\,d\theta ,
 \qquad g_a(a)>0.
\]
In the physical sign convention \((\Delta+1)U=-c\,4\pi\sigma_a\). The entire real Helmholtz wave \(h=\Im(U/c)=\Im(e^{iz}/c)+\Im K_a\) vanishes on the wall of the matching body. Test this inhomogeneous equation against \(h\) over that bounded body. Both real boundary traces are zero (equivalently test the equation for \(\Re(U/c)\)); Green gives \(\int h\,d\sigma_a=0\). This is legitimate with the logarithmic source: remove a thin source tube and take its distributional limit, or insert a cutoff equal to one near the source and use the distribution equation there plus ordinary Green near the smooth wall. Since \(h\) is constant on the ring, \(\Im(1/c)=-g_a(a)\).

Follow a radial ray in the equatorial plane out from a source point. It meets the wall at some \(x>a\). There \(c=-1/K_a(x,0)\), and \(h=0\) gives the necessary conditions
\[
                  g_a(x)=g_a(a),\qquad
                     \partial_x |K_a(x,0)|^2=0.                    \tag{2}
\]
For the second, \(U_z=i\) on this whole equatorial plane since \(K_a\) is even in \(z\). The complex gradient of a smooth zero wall is a complex scalar times its real normal. Thus \(U_x/U_z\) is real at the intersection. With \(cK_a=-1\) this says \(\Re(K_{a,x}/K_a)=0\). The argument uses no transversality of the ray to the wall. The first function in (2) is real analytic across \(x=a\) and on the full real axis, and tends to zero as \(x\to\infty\) by the physical ring integral, while \(g_a(a)>0\). Its equation in (2) has only finitely many solutions \(x>a\), and each with nonzero \(K_a\) fixes \(c\).

For \(x>a\), substituting \(u=D-x\) in the angular integral gives, up to a positive constant independent of \(x\),
\[
 e^{-ix}K_a(x,0)=\int_{-a}^a
 \frac{e^{iu}\,du}{\sqrt{a^2-u^2}\sqrt{(2x+u)^2-a^2}}.
\]
Indeed the end distances are \(x\pm a\) and the four distance factors after substitution are \(a-u,a+u,2x+u-a,2x+u+a\). The positive weight is strictly decreasing in \(x\). In the double integral for the squared modulus the phase factor is \(\cos(u-v)\), nonnegative, and positive on the interior near the diagonal, for \(2a\le\pi/2\). Differentiating the two weights makes the derivative strictly negative, contradicting (2).

For large \(a\) the first equation in (2) localizes every possible crossing next to the ring. Uniformly for \(x\ge a\ge2\),
\[
             2\sqrt{ax}\,g_a(x)=J_0(x-a)+O(a^{-1/2}+a^{-1}\log a).           \tag{3}
\]
To verify (3), set \(t=\sin\theta\) in the Bessel arguments. For \(t\le1/a\), use \(|J_0(s)|\le C(1+s)^{-1/2}\), giving a contribution at most \(C/a\) *after* multiplying by \(\sqrt{ax}\), since \(t(1+xt)^{-1/2}\le\sqrt{t/x}\). For \(t\ge1/a\), apply \(J_0(s)=\sqrt{2/(\pi s)}(\cos(s-\pi/4)+O(1/s))\) to both factors. The scaled integrated error is \(O(a^{-1}\log a)\). Complete the principal trigonometric integrals to \([0,\pi/2]\) at cost \(O(1/a)\). The difference phase gives exactly \(J_0(x-a)\); the sum phase \(\sin((x+a)\sin\theta)\) contributes \(O((x+a)^{-1/2})\) by endpoint stationary phase or van der Corput, splitting where the first or second derivative is bounded below. The quoted Bessel estimates follow directly from the circular integral for \(J_0\) by stationary phase at its two simple stationary points; the leading error is \(O(s^{-3/2})\). For every fixed \(\epsilon>0\), \(\sup_{h\ge\epsilon}J_0(h)<1\), by the same integral, strict inequality for each positive \(h\), and decay at infinity. Since \(2a g_a(a)\to1\), \(\sqrt{a/x}\le1\), and the error in (3) is uniform, \(g_a(x)=g_a(a)\) is impossible for \(x\ge a+\epsilon\) when \(a\) is sufficiently large depending on \(\epsilon\).

It remains to check the actual complex layer near \(x=a+h\), uniformly for large \(a\), to exclude even a crossing arbitrarily close to the logarithmic singularity. Put \(m=1+h/a,\ L=\sqrt{h^2+ms^2},\ W=(1-s^2/(4a^2))^{-1/2}\). The exact identity from \(s=2a\sin(\phi/2)\) is
\[
             T=\pi a K_a(a+h,0)=\int_0^{2a} e^{iL}W\,ds/L .
\]
For \(a\ge2,\ 0<h\le1/2\) there are absolute positive constants with
\[
 \Re T\ge c_0\log(1/h)-C_0,\quad
 \partial_h\Re T\le-c_0/h+C_0,\qquad
 |\Im T|+|\partial_h\Im T|\le C_0.                                  \tag{4}
\]
On \(0\le s\le1\) the principal real term is
\(m^{-1/2}{\rm asinh}(\sqrt m/h)=\int_0^1 ds/L\). Its derivative from the \(h^2\) term is \(-1/(h\sqrt{h^2+m})\), and increasing \(m\) contributes a nonpositive derivative. Replacing \(\cos L\) by 1 costs a bounded \(C^1_h\) term since \((\cos L-1)/L\) has bounded value and derivative here and \(L_h=(h+s^2/(2a))/L\) is bounded. Replacing \(W\) by 1 in the principal term costs a bounded \(C^1_h\) term as well, using \(W-1=O(s^2/a^2)\) and integrating \(s^2(h+s^2/(2a))/L^3\) on this interval (split at \(s=h\)). The imaginary integrand \(\sin L/L\) has bounded value and derivative here.

On \(a\le s\le2a\) the undifferentiated tail is bounded absolutely by \(\int_a^{2a}W ds/s=O(1)\). On \(1\le s\le a\) integrate \(e^{iL}\) by parts once: \(W/(L L_s)=W/(ms)\) has uniformly bounded endpoint values and total variation there. The \(h\)-derivative of the entire tail from \(1\) to \(2a\) is bounded absolutely by a constant times \(\int_1^{2a}(h/s^2+1/a)W\,ds=O(1)\). This proves (4). Choose one absolute \(\epsilon\in(0,1/2)\) so small that (4) gives \(\Re T\,\partial_h\Re T+\Im T\,\partial_h\Im T<0\) for all \(0<h\le\epsilon\). Thus on this interval the second condition of (2) fails. By (3) with this one fixed \(\epsilon\), the first condition fails everywhere else for all sufficiently large \(a\). This proves the claimed large-size exclusion.