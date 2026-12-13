# Exponential growth toward the center of a spherical phase wall

## Statement

Let \(a,k>0\), \(c\in\mathbb R^3\), and illuminate the solid sound-soft ball \(B(c,a)\) with
\[
 H_\alpha(x)=\int_{S^2} e^{ik\omega\cdot x}\,d\alpha(\omega),
 \qquad \alpha=\sum_{\nu=1}^{N} m_\nu\delta_{d_\nu}+g\,d\omega ,
\]
where the \(d_\nu\) are finitely many distinct unit directions, each \(m_\nu\ne0\), \(N\ge1\), and \(g\in L^2(S^2)\) can have arbitrary norm. Let \(s\) denote the single-valued continuation of its actual outgoing scattered wave to \(\mathbb R^3\setminus\{c\}\). Set \(\gamma=ka^2/2\). For any real unit vector \(e\), first merge atoms with identical projection \(e\cdot d_\nu\), using their centered weights \(m_\nu e^{ikc\cdot d_\nu}\) and omitting any zero sum. If none of the original directions is parallel to \(e\), then
\[
 \limsup_{r\downarrow0}r\log(1+|s(c+re)|)
 \ \ge\ \gamma\max_{w}\sqrt{1-w^2},                                     \tag{1}
\]
where the maximum is over the surviving projections, and the lower bound means zero for the empty set. The upper bound \(\gamma\) holds in all directions. In particular, if a surviving perpendicular projection occurs under the hypotheses of (1), the directional exponential rate is exactly \(\gamma\). With an atomic incident component, every open cone at \(c\) contains a ray of strictly positive exponential growth. The statements are pointwise in direction and do not require uniformity in the diffuse correction.

Consequently **every smooth original CB obstacle** reproducing this sphere's full far field for this same illumination strictly contains \(c\) in its open material. More generally the same strict containment follows if a Helmholtz field smooth up to the boundary on the whole own exterior of that obstacle agrees at infinity with this scattered wave. Apply this to a single genuine unknown obstacle \(C\) under the original unit plane \(p=e^{ikd\cdot x}\). If one real tested phase \(\Re(\zeta U_C)\), \(|\zeta|=1\), continues from infinity to the exterior of a ball with zero trace on its entire sphere, its center lies strictly inside \(C\). No spherical symmetry, relationship between radii, common-fluid connectivity or genus restriction is imposed on \(C\). This conclusion also permits a phase wall obtained by continuation instead of actual enclosure.

## Proof

Work in coordinates centered at \(c\), absorbing \(e^{ikc\cdot\omega}\) into the measure. All \(L^2\) and finite-measure assumptions persist. Put \(z=ka\), \(\tau_n=j_n(z)/h_n^{(1)}(z)\), and
\[
                 M_n(e)=\int_{S^2}P_n(e\cdot\omega)\,d\alpha_c(\omega).
\]
Here \(P_n\) is the usual Legendre polynomial with \(P_n(1)=1\). The spherical plane expansion and the Dirichlet condition give
\[
         s(c+re)=-\sum_{n\ge0}(2n+1)i^n\tau_n h_n^{(1)}(kr)\,M_n(e).       \tag{2}
\]
This is the true solution outside the ball. The estimates below continue it on every positive radial interval. They also work on smaller complex spatial charts away from the real center: the angular Legendre factors there gain at most \(C^{n+1}\) on compact sets and the factorial angular decay absorbs that factor. Thus the real-space Helmholtz continuation is analytic on the whole punctured space.

For \(t=1/r>0\) put \(A_e(t)=r e^{-ikr}s(c+re)\). Each normalized Hankel factor has a terminating polynomial in \(t\), with coefficients given by (10.49.6) in [NIST DLMF §10.49](https://dlmf.nist.gov/10.49). The absolute estimates just below justify both the sum and coefficient extraction. With \(j\) denoting differentiation order, its Taylor derivatives at zero are
\[
 A_e^{(j)}(0)=\frac{i}{k}\left(\frac{i}{2k}\right)^j
     \sum_{n=j}^\infty (2n+1)\tau_n
                     \frac{(n+j)!}{(n-j)!}\,M_n(e).                      \tag{3}
\]
Indeed the polynomial in \(kr e^{-ikr}h_n^{(1)}(kr)\) has the prefactor \((-i)^{n+1}\), and the minus sign in (2) gives \(+i/k\) after multiplication by \(i^n\).

At fixed positive \(z\), large-order spherical Bessel estimates give
\[
 \tau_n=i\,\frac{z^{2n+1}}{(2n+1)!!(2n-1)!!}\,(1+O_z(n^{-1})).
                                                                            \tag{4}
\]
These follow by using the power series for the fixed-argument \(J_{n+1/2}\) and the dominant term of \(Y_{n+1/2}\), or the fixed-argument large-order expansions in [NIST DLMF §10.19](https://dlmf.nist.gov/10.19). In particular the ratios \(|\tau_{n+1}/\tau_n|\le C_z/(n+1)^2\) hold beyond a fixed index. If \(W_{nj}=(2n+1)|\tau_n|(n+j)!/(n-j)!\), then for \(n\ge j\) large
\[
           W_{n+1,j}/W_{nj}\le\frac{C_z}{(j+1)(n-j+1)}.
\]
Consequently \(\sum_{n>j}W_{nj}=O_z(W_{jj}/j)\). We have \(|M_n(e)|\le\|\alpha\|_{\rm TV}\) on the real sphere, and the finite initial \(j\) also give absolutely convergent sums. At the diagonal,
\[
 (2j+1)\tau_j(2j)!
    =i z^{2j+1}\frac{4^j(j!)^2}{(2j)!}(1+O_z(j^{-1}))
    =i z^{2j+1}\sqrt{\pi j}(1+O_z(j^{-1})).
\]
After division by \((i\gamma)^j\), (3) therefore reads
\[
 \frac{A_e^{(j)}(0)}{(i\gamma)^j}
     =-a\sqrt{\pi j}\,M_j(e)
                         +O_{a,k}\big(\|\alpha\|_{\rm TV}/\sqrt j\big).    \tag{5}
\]
The same absolute coefficient estimates with \(|M_n|\) prove normal convergence of the polynomial double series on every compact \(t\)-disk. They justify (3) and show \(A_e\) is entire of exponential type at most \(\gamma\); for example \(|A_e(t)|\le C(1+|t|)e^{\gamma|t|}\). Enlarging the intermediate weights by \(C_1^n\) for angular complexification on a compact changes the exponential type bound there but preserves entire convergence. Since \(s=t e^{ik/t}A_e(t)\) for real \(t>0\), the claimed general upper bound follows.

For fixed \(e\), the sequence \(\sqrt{(2j+1)/(4\pi)}P_j(e\cdot\omega)\) is orthonormal in \(L^2(S^2,d\omega)\). Hence the \(L^2\) part of \(\alpha_c\) contributes \(o(j^{-1/2})\) to \(M_j(e)\), by Bessel's inequality. For each surviving projection \(w=\cos\phi\), \(0<\phi<\pi\), the fixed-angle Legendre asymptotic is
\[
 P_j(\cos\phi)=\sqrt{\frac{2}{\pi j\sin\phi}}\,
        \cos\big(j\phi+\tfrac12\phi-\tfrac\pi4\big)+O_\phi(j^{-3/2}).
\]
See [NIST DLMF §14.15(iii)](https://dlmf.nist.gov/14.15#iii) together with the ordinary large-argument Bessel expansion. Thus \(A_e^{(j)}(0)/\gamma^j\) is a finite sum of exponential sequences \(b_v v^j\) plus \(o(1)\). For each surviving \(w\), the two distinct unit multipliers and their coefficients are
\[
 v_\pm=i e^{\pm i\phi},\qquad
 b_\pm=-\frac{a m(w)}{\sqrt{2\sin\phi}}\,
                   e^{\pm i(\phi/2-\pi/4)},
\]
where \(m(w)\) is the merged centered weight. All multipliers from distinct surviving projections are distinct, since the angles lie strictly between zero and \(\pi\). In particular \(b_-\ne0\) and \(\Re(\gamma v_-)=\gamma\sin\phi>0\).

Consider the exterior Borel transform
\[
                 {\cal B}_e(\lambda)=\sum_{j\ge0}
                              A_e^{(j)}(0)\lambda^{-j-1},\qquad |\lambda|>\gamma.
\]
For every surviving \(v\), take \(\lambda=(1+\epsilon)\gamma v\), \(\epsilon>0\). Then \((\lambda-\gamma v){\cal B}_e(\lambda)\to b_v\): the matching series is geometric, the other finite geometric series stay bounded, and an \(o(1)\) remainder has vanishing Abel mean. This gives a nonremovable singularity at that point, without claiming that the remainder has a meromorphic continuation.

If the radial growth rate on the left of (1) were smaller than \(\Re(\gamma v_-)\), choose \(0<h<\Re(\gamma v_-)\) strictly above that growth rate. Then \(|A_e(t)|\le C e^{ht}\) for real \(t\ge0\). The Laplace integral \(\int_0^\infty e^{-\lambda t}A_e(t)\,dt\) is analytic for \(\Re\lambda>h\). For \(\Re\lambda>\gamma\) it agrees with \({\cal B}_e\) by termwise integration of the Taylor series using the absolute coefficient estimate. The connected set \(\{\Re\lambda>h,\ |\lambda|>\gamma\}\) carries that agreement to the exterior radial approach to \(\gamma v_-\). Analyticity inside the half-plane contradicts its nonzero Abel limit after multiplication by \(\lambda-\gamma v_-\). This proves (1) for each surviving angle. Removing the finitely many poles \(e=\pm d_\nu\) and great circles \(e\cdot(d_\nu-d_\mu)=0\) leaves a dense open set of directions on which all distinct atoms survive. Each open cone therefore contains a ray obeying the strictly positive bound.

To obtain strict burial, suppose the potential of the nonempty ball and a field smooth on another original body's exterior up to its whole wall agree near infinity. Removing one point from the connected open exterior leaves it connected in dimension three. Unique continuation therefore identifies both fields throughout that punctured exterior. If \(c\) is in the own fluid, every sufficiently short ray from \(c\) is available. If \(c\) lies on the smooth wall, an open cone of short outward rays is available by the local one-sided graph description. In either case the comparison field is bounded there, contradicting (1) on one ray. Thus \(c\) lies in the open material. For far-field equality use Rellich on the two outgoing waves. Regularity here only concerns the comparison wave on its own side.

For the final application let \(F_C\) be the complete outgoing FF4 column of the true source body and \(JH(\theta)=\overline{H(-\theta)}\). At phase \(\zeta\) the real far-exterior wave \(v=\Re(\zeta U_C)\) has the incident/outgoing decomposition
\[
 v=H_{\alpha_*}+s_*,\qquad
 \alpha_*=\tfrac12(\zeta\delta_d+\bar\zeta\delta_{-d})
                 -i\frac{k}{16\pi^2}\bar\zeta(JF_C)\,d\omega .
\]
Its scattered part \(s_*\) is outgoing and smooth throughout the own exterior of \(C\) up to the wall, and the two atomic weights are nonzero. This decomposition follows by cancelling the incoming spherical component of the conjugated outgoing field with its Herglotz wave; its constants and the full moving-wall version are independently verified in receipt 20261203T130834Z_60a485149aa5. A zero trace on the spherical phase wall makes its real continuation the corresponding total for that ball and this very same incident measure. The scattered wave for the ball agrees at infinity with \(s_*\). The strict-burial conclusion applies, irrespective of the geometry of \(C\).
