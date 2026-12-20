# An obstruction to hidden continuation across a planar source aperture

Fix the original \(k>0,d\in S^2\), and take coordinates \(x=(b,z)\) with \(z=d\cdot x\), \(b\in d^\perp\). Consider an arbitrary nonzero positive finite Borel measure \(\mu\) with compact support \(K\subset\{z=0\}\). Put
\[
 f(\theta)=\int_K e^{-ik\theta\cdot y}\,d\mu(y),\qquad
 v(x)=\int_K\frac{e^{ik|x-y|}}{4\pi|x-y|}\,d\mu(y).
\]
If \(k\,\operatorname{diam}K\le\pi/2\), **no original sound-soft obstacle has complete far field \(c f\) for any complex scalar \(c\)** under the coefficient-one incident \(p=e^{ikz}\). The body may have arbitrary size, topology and smooth boundary as specified in CB.md. The support may have positive planar area, interior, holes, or several connected components. A plane at another height follows by translation, with its constant incident phase absorbed in \(c\).

There are two explicit smooth, nonnested material housings for which the same family of outgoing fields has a genuine additive difference in a bounded common-fluid component. Their walls cross orthogonally on the exposed circle. For one choice of scalar their whole angular response extends to a reciprocal unitary scattering law. The theorem rules out the required sound-soft wall even for this choice. Both this exact exclusion and the model below have author status. General CB remains OPEN and NOT_LEAN_FORMALIZED.

## The upper rays over the rim

Suppose \(D\) realizes \(c f\). The case \(c=0\) contradicts Rellich's lemma and the nonvanishing incident plane on the wall. For \(c\ne0\), its scattered field \(s_D\) agrees with \(c v\) in the connected exterior of a containing ball. The following real-space assertion does not impose compatibility of distinct continuations across a positive-area screen. For every \(y\) in the boundary of \(K\) relative to its plane,
\[
                 (y+[0,\infty)d)\cap\overline D\ne\varnothing .       \tag{1}
\]
In fact (1) holds for any compactly supported complex measure on the plane, with \(K\) its support, and every \(k>0\).

If a ray in (1) missed \(\overline D\), it would have positive clearance because the material is compact. A narrow vertical cylinder about it in \(z>0\) is in the own fluid and connects directly to the region of known equality at infinity. The analytic function \(s_D/c\) on a full ball about \(y\) therefore gives an analytic extension \(v_+\) of the upper-side potential through the plane. The single layer is even in \(z\), so on the lower half of that ball it is the reflected \(v_+(b,-z)\). Since \(v\in L^2_{\rm loc}\) (the translated three-dimensional Newton kernel has uniformly bounded local \(L^2\) norm for sources on a compact set), no distribution supported on the plane has been omitted. The distributional equation \((\Delta+k^2)v=-\mu\) forces
\[
                  d\mu(b)=-2\,\partial_z v_+(b,0)\,d^2b
\]
on the planar ball. The density on the right is real analytic. It vanishes on an open planar patch outside \(K\), as such a patch occurs in every ball about any relative boundary point. Analytic identity makes it vanish on the whole in-plane ball, contradicting \(y\in\operatorname{supp}\mu\). This proves (1) without passing through \(K\) along the ray.

## The optical mean and its minimum

Write \(m=\mu(K)\) and \(B(y)=\Im v(y)\) on the plane, using the entire regular imaginary kernel even when the real potential is singular. With \(\operatorname{sinc}t=\sin(t)/t\) and \(\operatorname{sinc}0=1\),
\[
 B(y)=\frac{k}{4\pi}\int_K\operatorname{sinc}(k|y-a|)\,d\mu(a),
 \qquad
 \frac1m\int_K B(y)\,d\mu(y)
   =\frac{k}{16\pi^2m}\int_{S^2}|f(\theta)|^2d\theta
   =\Im(-1/c)=:I_0 .                                               \tag{2}
\]
The first integral identity follows by integrating a plane wave over the unit sphere. The last equality is the optical theorem applied to \(F_D=cf\), since \(f(d)=m\). In the FF4 convention \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\) the scattered flux is \(k\|F\|_2^2/(16\pi^2)\). In the total flux the incident-scattered cross term is \(-\Im F(d)\), by the ball Green identity with the entire conjugate plane, and the full Dirichlet wall contributes zero. This gives the normalization in (2).

The function \(B\) is real analytic on the full plane and tends to zero at planar infinity. If \(k\operatorname{diam}K\le\pi/2\), it is strictly positive on \(K\) and its planar Laplacian is strictly negative there. Indeed for radial argument \(t=k|y-a|\), the planar Laplacian of the sinc kernel divided by \(k^2\) is
\[
 -\int_0^1 \left(s^2\cos(st)+s\,\frac{\sin(st)}{t}\right)\,ds<0,
                         \qquad 0\le t\le\pi/2 .
\]
Here one differentiates \(\operatorname{sinc}t=\int_0^1\cos(st)\,ds\); the value at zero is the continuous limit. Thus \(B\) attains its minimum on \(K\) at a point \(y_*\) of its relative boundary. An interior minimum would have nonnegative Laplacian.

For \(x=y+zd\) with \(y\in K,z>0\), write \(R_a=(|y-a|^2+z^2)^{1/2}\), \(h_a=R_a-z\). Then
\[
 I_y(z):=\Im(e^{-ikz}v(y+zd))
       =\frac1{4\pi}\int_K\frac{\sin(kh_a)}{R_a}\,d\mu(a).
\]
For \(a\ne y\), \(0<h_a\le |y-a|\) and
\[
 \frac{d}{dz}\frac{\sin(kh_a)}{R_a}
 =-\frac{k h_a}{R_a^2}\cos(kh_a)-\frac{z}{R_a^3}\sin(kh_a)<0
 \quad(z>0).
\]
For \(a=y\) the integrand is identically zero. Dominated convergence, using \(|\sin(kh_a)|/R_a\le k\), gives
\[
 I_y(0+)= B(y)-\frac{k}{4\pi}\mu(\{y\}).
\]
In particular \(I_y(z)\le B(y)\), with strict decrease for \(z>0\) when the support is not a singleton.

By (1) the ray above \(y_*\) has a highest material point of height \(z_D\ge0\). Every point above it on the ray is reached directly from infinity within the upper-half own fluid, so \(s_D=c v\) there. The smooth actual zero wall at the last material point now gives
\[
                I_0=\lim_{z\downarrow z_D} I_{y_*}(z)
                    \le \min_K B\le \frac1m\int_K B\,d\mu=I_0 .     \tag{3}
\]
Consequently \(B\) is constant on \(K\), by continuity and the definition of the support. This is impossible if \(K\) has positive planar area. A real analytic function that equals a constant on a planar set of positive area equals it throughout the plane, whereas \(B>0\) on \(K\) and \(B\) tends to zero at infinity. The analytic zero-set fact also follows by Fubini on a rectangle of positive area and two applications of the one-variable real analytic identity theorem.

For completeness suppose equality in (3) holds on a zero-area support. Every point is now a relative boundary point, and (3) holds on every ray since \(B\) is constant on \(K\). An atom is excluded by the strict loss in the one-sided limit at its ray (including a singleton). Every last material height is zero by strict decrease at positive height. It follows that \(K\subset\partial D\). The full own fluid thus misses \(K\), so \(s_D=c v\) there by connectedness and continuation. Let \(s_D\) be represented by its smooth physical single layer on \(\partial D\), as follows from zero extension of the Dirichlet total and outgoing uniqueness. The difference of that layer and \(c v\) has source a finite wall measure \(\xi\), vanishes in \(G_D\), and belongs to \(L^2_{\rm loc}\). Its interior restriction is a Dirichlet eigenfunction at \(k^2\), allowing the zero function. In detail test its global distributional equation with a smooth compact extension of each smooth Dirichlet eigenfunction of \(D\). The source pairing vanishes by the zero trace. The interior \(L^2\) coefficient is therefore zero except at \(k^2\), since the two eigenvalues subtract. Completeness of the Dirichlet eigenbasis for the bounded smooth material gives the assertion, including interior smoothness up to the wall. Green's formula on its zero extension shows that \(\xi\) has a smooth surface density. Thus \(\mu\) also has a smooth density on \(\partial D\), impossible for a nonzero measure supported on a set of zero two-dimensional Hausdorff measure. This finishes the exclusion.

The earlier positive-transverse-source-projective-uniqueness.md (source ref 184, native return 187) treated supports of zero two-dimensional Hausdorff measure, using path connectivity after deleting the support from each own fluid. Equations (1) and (3) cover positive-area apertures that can cut such a fluid. The zero-area endpoint argument above reproduces the earlier surface-measure step and includes equality in the diameter bound.

## Nonnested housings with an actual additive continuation in the pocket

Choose dimensionless cylindrical coordinates \((r,\phi,t)\) about \(d\) and scale lengths by \(\ell>0\) to physical space, so the physical longitudinal coordinate is \(z=\ell t\). Put
\[
 a=15/4,\quad b=9/5,\quad c_0=21/4,\quad
 h(r)=a(1-r^2)+b,\qquad
 A_\pm=\left\{r^2+\frac{(t\mp h(r))^2}{c_0^2}<1\right\}.
\]
The two materials are smooth images of solid ellipsoids by the global shears \(t\mapsto t\pm h(r)\). Each has connected complete smooth boundary and connected interior and exterior. For \(u=(1-r^2)^{1/2}\), their half-thickness is \(c_0u\) and their inner-face height difference from the symmetry plane is
\[
  g(r)=h(r)-c_0u=a(u-3/5)(u-4/5).
\]
They overlap in an open belt, neither contains the other, and their two walls meet only at \(t=0\), \(r=3/5,4/5\). At \(r=4/5\) the exposed crossing is orthogonal because \(g'(4/5)=1\) and the facing graphs are \(t=\pm g(r)\). The bounded common-fluid pocket is \(r<3/5,\ |t|<g(r)\). At \(r>4/5\) the gap connects directly to infinity. The common regions above and below the full housings connect around \(r>1\).

Take \(r_*=\sqrt{51}/10\), so \(u=7/10\) there. The two smooth spanning disks
\[
      \Sigma_\pm:\quad t=\pm[h(r)-h(r_*)],\qquad 0\le r\le r_*
\]
have a common rim and lie strictly in their respective materials: \(h(r_*)<c_0(7/10)\le c_0u\) for this whole disk. Let \(K\) now be the flat spanning disk \(t=0,\ r\le r_*\) in physical coordinates, and let \(\mu\) be its planar area measure. On all three disks take the orientation of positive \(d\)-component of the normal. With \(w(x)=\sin(kz)/k\) and \(\Phi(x)=e^{ik|x|}/(4\pi|x|)\), set
\[
 V_\pm(x)=\int_{\Sigma_\pm}
       [\,\Phi(x-y)\partial_\nu w(y)-w(y)\partial_{\nu_y}\Phi(x-y)\,]\,dS_y .
\]
The corresponding potential on \(K\) is exactly \(v\), since its two planar Cauchy values of \(w\) are \(0,1\). Green's representation on the regions bounded by each curved disk and the flat one gives \(V_\pm=v\) outside those regions. The top disk minus the bottom disk is oriented outwards on their enclosed region, so \(V_+-V_-=w\) inside it. This includes the entire bounded common-fluid pocket since \(g(r)<h(r)-h(r_*)\) there. These identities hold on the open regions, with the values in the plane obtained by continuity away from the curved disks. In particular both fields extend smoothly throughout their respective own fluids, they agree in the unbounded common fluid, and their difference in the pocket is a nonzero real analytic function vanishing on its actual joint seam at \(t=0\). Repeated continuation of the flat layer around its rim changes it by integer multiples of \(w\). Indeed its upper and lower values agree on the flat disk interior and its upper-minus-lower normal derivative is \(-1\), so crossing from above continues the lower-side germ as \(v-w\). A loop circling the rim once crosses this disk once. This gives additive monodromy independently of any assumption of two signed continuations.

The example can satisfy the scalar optical identity and the full angular reciprocity and unitarity relations exactly. Write \(I_f=\int_{S^2}|f|^2\), \(\gamma=k/(8\pi^2)\) and \(\alpha=2i/(\gamma I_f)\). For a unit plane of direction \(e\), assign the outgoing corrections \(\alpha\overline{f(e)}V_\pm\). At \(e=d\) the incident coefficient is one and the common far field is \(\alpha m f\ne0\). The angular kernel \(T(\theta,e)=\alpha f(\theta)\overline{f(e)}\) has \(I+i\gamma T\) equal to the unitary reflection \(I-2P_f\), with \(P_f\) the orthogonal projection onto \(f\). Since \(f(-\theta)=\overline{f(\theta)}\), \(T(\theta,e)=T(-e,-\theta)\). These are identities for the explicit response law. Choose \(\ell\) so \(2k\ell r_*\le\pi/2\). The no-realizer theorem proves that already its single prescribed column cannot come from a smooth sound-soft obstacle, even if the wall, size and topology are allowed to change. Thus a global continuation construction can satisfy the pure incident wave, outgoing radiation, a hidden jump, a rational exposed crossing, optical energy and reciprocity, while the Dirichlet trace fails on the proposed geometry.
