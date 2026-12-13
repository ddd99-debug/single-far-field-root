# The first real axial singularity of every physical quadrature for a class of nonspherical walls

## Statement

Let the true exterior total at prescribed \(k>0\) and \(p=e^{ikz}\) be \(U\) for a compact sound-soft body of revolution with radial boundary \(r=P(\cos\theta)>0\), where \(P\) is a real polynomial of degree \(N\ge2\). Assume \(P(\cosh u)>0\) for all \(u\ge0\). Define
\[
 z_0=P(1),\qquad a(u)=e^{-u}P(\cosh u),\qquad b(u)=e^uP(\cosh u).
\]
Assume the global minimum \(m=\inf_{u\ge0}a(u)\) is attained at \(u_*>0\), with \(a'(u)<0\) on \(0\le u<u_*\), and \(b(u)>z_0\) on \(0<u<u_*\). No condition on the derivative at the minimizing endpoint is needed.

For every complex \(c\ne0\), the actual real axial function
\[
                       \psi(z)=\Re\big(c U(0,0,z)\big),\qquad z>z_0 ,
\]
has a single-valued real-analytic continuation on the whole open interval \(m<z<\infty\). This continued branch has no real-analytic extension through \(z=m\). Thus the *first obstruction met in continuing the physical real-axis germ downward from the exterior* is at precisely \(m\), for each phase, each incident frequency, and the one prescribed plane. If the same hypotheses hold for \(P(-t)\), its corresponding minimum \(m_-\) gives the obstruction at \(z=-m_-\) from the southern axis. In that orientation use the nonzero backward atom present in every real quadrature.

Two such bodies giving equal complete far fields for the actual single plane must have both of these axial obstruction heights equal when their common axis and physical height coordinate are fixed. This also identifies arbitrary positive scales and axial translations in any one fixed *oriented* nonspherical profile of this class that obeys the hypothesis at both ends. At scale \(\lambda>0\) translated by \(h\) along the axis, the two recovered physical heights are \(h+\lambda m,\ h-\lambda m_-\). In the comparison the two rotation *lines* can initially be different parallel lines: equal data force them to coincide. Copies with arbitrary mutually reversed profile orientations are outside this two-parameter assertion.

Examples without a north–south rigid symmetry are supplied by
\[
                  P(t)=B+\epsilon T_4(t)+\tfrac12\epsilon P_3(t),          \tag{1}
\]
where \(T_4\) is the fourth Chebyshev polynomial, \(P_3\) the third Legendre polynomial, \(B>0\), and \(\epsilon>0\) is sufficiently small. This excludes nonidentical homothetic or axially translated copies of these actual nonspherical walls regardless of their positive clearance, overlap, or individual shell spectra. No finite spherical mode expansion for the scattering on these bodies is assumed.

## Proof

**Zero-wall equation for the real axis.** The real analytic physical wall gives analytic boundary regularity and Cauchy continuation of \(U\) across its northern pole into a small collar. Thus \(\psi\) initially extends to an interval below \(z_0\). The radial representation also puts every point of the true north axis above \(z_0\) in the exterior. For any interval on which its continuation is real analytic the single-valued circular mean
\[
 V(s,z)=\frac1{2\pi}\int_0^{2\pi}\psi(z+s\cos\phi)e^{ks\sin\phi}\,d\phi
\]
is well defined whenever \([z-|s|,z+|s|]\) lies in that interval. Near an exterior axis point this is the actual evaluation \(\Re(cU)\) complexified in the Cartesian variable to \((i s,0,z)\), where complexification is applied to the real-analytic quadrature after taking its real part on real space. Indeed both analytic even functions of \(s\) solve \(V_{ss}+s^{-1}V_s=V_{zz}+k^2 V\) with the same axis values. Circular averaging gives the equation for the displayed result and the axial Helmholtz equation gives it for the actual field. Its Taylor recursion uniquely determines all even coefficients from the value at zero.

Initially the physical zero surface near the pole therefore gives the following identity at \(s=(b(u)-a(u))/2,\ z=(b(u)+a(u))/2\), for small positive \(u\):
\[
   0=\int_{a(u)}^{b(u)}
        \frac{\psi(t)\cosh(k\sqrt{(t-a(u))(b(u)-t)})}
             {\sqrt{(t-a(u))(b(u)-t)}}\,dt .                              \tag{2}
\]
Specifically for small purely imaginary \(u\), the complexified meridian evaluates at a true point of the outer wall, and the one-variable identity theorem gives its zero for real \(u\) near zero. Pairing the two signs of \(\sin\phi\) in the mean and setting \(t=z+s\cos\phi\) gives (2), up to the irrelevant factor \(1/\pi\).

**Continuation to the first turning point.** On the strictly decreasing branch, invert \(a(u)\) and write \(b=\beta(a)\). Then \(\beta\) is real analytic for \(m<a<z_0\) and \(\beta(a)>z_0\). Choose \(c_0<z_0\) so close to the pole that \(\psi\) is already analytic on a neighborhood of \([c_0,\infty)\) on the real line, and (2) is known for \(a\) on an interval to both sides of \(c_0\). We prove extension to every \(\mu\) with \(m<\mu<c_0\). For \(\mu\le a<c_0\), split (2) at \(c_0\) and introduce
\[
  K(a,t)=
     \frac{\cosh(k\sqrt{(t-a)(\beta(a)-t)})}{\sqrt{\beta(a)-t}},
 \qquad
 H(a)=-\int_{c_0}^{\beta(a)}
       \frac{\psi(t)\cosh(k\sqrt{(t-a)(\beta(a)-t)})}
            {\sqrt{(t-a)(\beta(a)-t)}}\,dt .
\]
Every value used to compute \(H\) belongs to the known interval. For \(a<c_0\), \(H(a)\) is real analytic locally: substitute \(t=\beta(a)-y^2\) to remove the upper root and rescale the resulting finite interval to a fixed interval; the remaining factor \(t-a\) is strictly positive there. The kernel \(K\) is jointly real analytic on a neighborhood of the compact triangle \(\mu\le a\le t\le c_0\), because \(\beta(a)>z_0>c_0\) uniformly there and \(\cosh(k\sqrt{\cdot})\) is entire in its argument. In particular \(K(a,a)>0\).

The unknown axis values must solve
\[
                    \int_a^{c_0} \frac{K(a,t)\psi(t)}{\sqrt{t-a}}dt
                           =H(a).                                         \tag{3}
\]
Put \(x=c_0-a,\ v=c_0-t\), \(K_1(x,v)=K(c_0-x,c_0-v)\), \(h(x)=H(c_0-x)\). The function \(h(x)/\sqrt x\) is real analytic through \(x=0\). Indeed the already true solution near \(c_0\) satisfies (3) there, and the substitution \(v=x y\) on its left gives exactly \(\sqrt x\) times an analytic integral in \(x\). The quotient is real analytic on all of \([0,c_0-\mu]\).

Apply the Abel operator \(Af(x)=\int_0^x f(y)/\sqrt{x-y}\,dy\) to (3) in the new coordinates. Interchange the integrals to obtain
\[
      \int_0^x L(x,v)\varphi(v)\,dv=(Ah)(x),\qquad
      L(x,v)=\int_0^1\frac{K_1(v+(x-v)y,v)}{\sqrt{y(1-y)}}\,dy ,
                              \quad\varphi(v)=\psi(c_0-v).
\]
The kernel is jointly analytic on the compact triangle and \(L(x,x)=\pi K_1(x,x)>0\). Writing \(h(y)=\sqrt y\,\tilde h(y)\) gives \(Ah(x)=x\int_0^1\sqrt{y/(1-y)}\,\tilde h(xy)\,dy\), an analytic function including at zero. Differentiate and divide by \(L(x,x)\) to get the ordinary Volterra equation of the second kind
\[
   \varphi(x)=\frac{(Ah)'(x)}{L(x,x)}
            -\int_0^x\frac{\partial_x L(x,v)}{L(x,x)}\varphi(v)\,dv .
\]
It has a unique solution throughout this interval, real analytic there. For detail, extend the right side and the kernel holomorphically on neighborhoods of the compact interval and triangle. For \(x\) in a sufficiently thin complex neighborhood of \([0,c_0-\mu]\), every ordered pair of points on the straight segment from zero to \(x\) stays in the corresponding kernel neighborhood. The iterated integrals are therefore analytic with bounds \(C_0(C|x|)^j/j!\), giving a normally convergent series. Recovering (3) is legitimate: the differentiated equation integrates back with both primitives zero at \(x=0\), and \(A^2 f(x)=\pi\int_0^x f(y)\,dy\) gives injectivity of \(A\) on continuous data. Local uniqueness matches the solution already known near \(c_0\). Using all \(\mu>m\) and uniqueness on overlaps gives the asserted single-valued real-analytic continuation to \(z>m\).

**Sharpness of the endpoint.** Suppose the true continuation extended through \(m\) on the real line. The circular mean would now be real analytic at every pair \(s(u),z(u)\) for \(u\ge0\), since \(a(u)\ge m\) globally. Its zero near the outer pole would propagate along this entire real \(u\)-ray. The contradiction at complex infinity from [the axial interval contact theorem](2026-12-03-axial-interval-continuation-forces-two-real-polar-contacts.md) applies verbatim to the actual outer solution itself. Its proof needs only a single-valued real continuation of \(\psi\) on all these intervals. Concretely, \(a(u)\to+\infty\) because \(N\ge2\), so the mean reaches the physical outgoing layer representation on the cone \(z-|s|>R\) for any enclosing sphere. With \(\xi=e^u\), \(r=P((\xi+\xi^{-1})/2)\) grows in modulus like \(|\xi|^N\), and \(s=r(\xi-\xi^{-1})/2,\ z=r(\xi+\xi^{-1})/2\) have degree \(N+1\) at infinity. At \(s=-iL\) on a branch at infinity, the point \((i s,0,z)\) has real transverse coordinate and imaginary height \(-L+o(L)\). The outgoing layers have growth at most polynomial times \(\exp(C L^{N/(N+1)})\), by the single-valued branch \(r[1+(-2Z\cdot y+|y|^2)/r^2]^{1/2}\) near complex infinity. The real quadrature has a nonzero delta atom in the growing axial direction, its opposite atom decays, and its extra smooth Herglotz term divided by the growing exponential tends to zero by dominated convergence. Such a total cannot vanish there. This proves that \(m\) is indeed the first real obstruction. The same proof in southern coordinates works for every nonzero real quadrature, which has both antipodal atoms even though the underlying physical experiment has exactly one unit incident plane.

**Scales and shifts.** Equal complete far fields for the same unit plane give equal exterior totals near infinity and hence the same north and south axial germs along the same line. If the rotation lines are initially distinct but parallel to \(d\), their two half-turns generate a nonzero transverse translation. To justify use of the symmetry on a common domain, their far-field patterns are invariant under their individual half-turn actions with the standard translation phase, by covariance of scattering. The composite translation would give \((e^{-ik\hat x\cdot b}-1)f(\hat x)=0\) on \(S^2\) with \(0\ne b\perp d\). Its multiplier is nonzero on an open dense subset, hence \(f\equiv0\) by continuity. Exterior uniqueness then makes the total the nonvanishing unit plane, impossible on a nonempty sound-soft wall. Thus the axes coincide. Heights of the two first real-axis obstructions are intrinsic and must agree. Scaling the profile by \(\lambda\) scales \(a,b,m,m_-\) by \(\lambda\), and translation by \(h\) shifts both physical heights by \(h\). This remains valid at fixed prescribed \(k\): the preceding obstruction proof was independent of the value of any positive \(k\) and of the constant phase from moving the coordinate origin. The difference of the two heights is \(\lambda(m+m_-)>0\), which determines \(\lambda\), then either height determines \(h\).

For (1), \(T_4(\cosh u)=\cosh4u\) and \(P_3(\cosh u)=(5\cosh3u+3\cosh u)/8\). For either sign the extended radius is
\[
             B+\epsilon\cosh4u
                   \ \pm\ \frac{\epsilon}{16}(5\cosh3u+3\cosh u).
\]
It is positive and increasing for \(u>0\): the lower-order sum is at most \(\epsilon\cosh4u/2\), and its derivative is at most \((18\epsilon/16)\sinh4u\). Thus \(b(u)>z_0\). In \(a'=e^{-u}(r'-r)\), the bracket starts at \(-z_0<0\) and tends to \(+\infty\). Its derivative from the degree-four part is at least \(12\epsilon\cosh4u\), while the corrections have absolute derivative at most \((66\epsilon/16)\cosh4u\). The bracket increases strictly, proving the required unique minimum at both poles. For sufficiently small \(\epsilon\), the body is strictly convex by smooth perturbation of its radius-\(B\) sphere. Its polar mean curvatures differ: the first variation of their sum-of-principal-curvatures difference under the odd \(P_3/2\) term is nonzero by \(-(\Delta_{S^2}+2)P_3/B^2=10P_3/B^2\); the even term contributes equally at both poles. The unique northern and southern support points of this convex body cannot be interchanged by a rigid symmetry. This verifies the nonsymmetric examples.

The invariant uses the continuation of an actual *one-variable exterior axis germ*. It does not give analytic continuation of the pressure throughout the solid. Two unequal general profiles can share both obstruction heights.
