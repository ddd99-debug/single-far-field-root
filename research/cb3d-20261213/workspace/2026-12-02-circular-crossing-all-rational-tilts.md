# A circular crossing obstructs one-plane equality at all but countably many tilts

Fix \(k>0\) and a circle of radius \(R>0\) in physical three-space. In cylindrical coordinates about its axis take \(x=\rho-R,\ z\) normal to the circle plane, and \(\vartheta\in\mathbb R/(2\pi\mathbb Z)\) around the circle. The cross-sectional vector \((x,z)\) has its radial axis in the direction of increasing \(\rho\). Fix a reduced angle \(\alpha=p\pi/q\), \(0<p<q,\ q\ge3\). Let \(e_1=(\cos\delta,\sin\delta)\), \(e_2=(\cos(\delta+\alpha),\sin(\delta+\alpha))\), and let \(Je_j\) be their positive right-angle rotations.

Suppose the complete smooth walls of two original obstacles have this circle as an exposed intersection curve. In the normal planes their local graphs about the circle are
\[
            (x,z)=t e_j+f_j(\vartheta,t)Je_j,\qquad
            \partial_t^a f_j(\vartheta,0)=0\quad(0\le a\le q+1).
                                                               \tag{1}
\]
Only these finite jets are prescribed. The functions may vary arbitrarily with \(\vartheta\) in higher orders, and the obstacles outside the tube may have any original admissible geometry.

For the fixed \(k,R,p,q\) there is an explicitly enumerable countable set of possible tilts \(\delta\bmod 2\pi\). Outside it these two bodies cannot give equal complete complex far fields for any prescribed single unit plane \(e^{ikd\cdot X}\). Each transverse and circular Fourier index contributes at most \(2(q-2)\) possible tilts in one period. For \(q=3,4\) the exceptional sets below are finite and independent of \(k,R\) and both indices. For every \(q\ge3\), outside a further countable set of tilts depending only on \(R,p,q\), at most countably many positive frequencies can survive the test. These are necessary exceptional sets. A root does not supply a pair.

## The first resonant row

Suppose the physical data agree. Rellich's lemma gives equality on the unbounded common fluid. The two fluid half-spaces are transverse along the circle, so a sufficiently small coordinate quadrant of common fluid at each foot lies in that unbounded component, by exposure. All smooth one-sided derivatives agree at the foot. A nonzero real quadrature of the actual field has a finite first nonidentically vanishing transverse homogeneous Taylor section along the circle. Indeed otherwise every mixed derivative would vanish at every foot. For a true smooth Dirichlet wall boundary strong unique continuation forbids a flat nonzero quadrature. The standard proof lifts the Helmholtz solution to a harmonic function in one extra dimension and reflects the Dirichlet function oddly in smooth boundary normal coordinates to a uniformly elliptic Lipschitz equation. Each physical real quadrature is nontrivial by its unit plane at infinity. These are the one-sided facts used in [the archived complete two-wall jet, part A](./pharos/facts/97a3c2ad3e87809a.md).

Multiply that field by \(\sqrt{R+x}\) and denote the result by \(W\). In the coordinates above its exact equation on each own fluid is
\[
 (\partial_x^2+\partial_z^2)W+
 \left[k^2+(R+x)^{-2}(\partial_\vartheta^2+\tfrac14)\right]W=0 .
                                                               \tag{2}
\]
This smooth nonzero factor preserves the first degree \(m\) and the zero traces. At degree \(m\) the transverse section is harmonic and zero on both tangent rays. Hence \(m\in q\mathbb N\) and it is \(A(\vartheta)r^m\sin(m\phi)\), using coordinates \(x=r\cos(\phi+\delta)\), \(z=r\sin(\phi+\delta)\). At least one of the Fourier coefficients \(A_\ell\), \(\ell\in\mathbb Z\), is nonzero. Only finite smooth jets are Fourier transformed. No rotational covariance of either body or field is used.

Divide this Fourier component of the jet by \(A_\ell\). Write \(r^{m+t}P_t(\phi)\) for its homogeneous section at degree \(m+t\), so \(P_0=\sin(m\phi)\). Under (1) both traces force \(P_t(0)=P_t(\alpha)=0\) through \(t=q\). In fact replacing a ray by its graph changes a homogeneous term of degree \(h\ge m\) by \(O(r^{h-1}r^{q+2})=O(r^{m+q+1})\). Lower transverse sections vanish identically on the circle. Put \(c_\ell=\tfrac14-\ell^2\), which is nonzero at every integer \(\ell\), and
\[
 V_0=k^2+c_\ell/R^2,\qquad
 V_j(\phi,\delta)=
  c_\ell(-1)^j(j+1)R^{-j-2}\cos^j(\phi+\delta)\quad(j\ge1).
\]
For \(1\le t<q\) the two endpoint conditions and
\[
 (\partial_\phi^2+(m+t)^2)P_t
          =-\sum_{j=0}^{t-2}V_jP_{t-2-j}                          \tag{3}
\]
uniquely give \(P_t\), since \(\sin((m+t)\alpha)\ne0\). An empty sum is zero. Thus \(P_1=0\), and \(P_t\) for \(t\ge2\) is a trigonometric polynomial in the *tilt* \(\delta\) of degree at most \(t-2\). Induct in (3), observing that \(V_j\) has tilt degree at most \(j\) and the inverse endpoint problem has no tilt dependence. The coefficients are polynomials in \(k^2\).

At \(t=q\) multiply (3) by \(\sin((m+q)\phi)\) and integrate on \([0,\alpha]\). The endpoint terms vanish and give the necessary scalar equation
\[
 E_{m,\ell}(k,\delta)=
 \int_0^\alpha \sin((m+q)\phi)
           \sum_{j=0}^{q-2}V_j(\phi,\delta)P_{q-2-j}(\phi)\,d\phi=0 .
                                                               \tag{4}
\]
This is the first rational-angle row of the complete actual jet evaluated on (1). Its tilt degree is **exactly** \(q-2\). Indeed all terms other than \(V_{q-2}P_0\) vanish or have degree at most \(q-4\). Put \(h=q-2\) and \(b=2m+q\). Up to the nonzero real factor \(c_\ell(-1)^h(h+1)/(2^hR^{h+2})\), the coefficient of \(e^{ih\delta}\) in that last contribution is
\[
 I=\int_0^\alpha e^{ih\phi}\sin((m+q)\phi)\sin(m\phi)\,d\phi
  =\frac{(e^{-2i\alpha}-1)h}{2i}
        \left(\frac1{h^2-q^2}-\frac1{h^2-b^2}\right).             \tag{5}
\]
To verify (5) expand the product into \((\cos(q\phi)-\cos(b\phi))/2\). Both cosines at \(\alpha\) equal \((-1)^p\) and both sines vanish. Thus integrating either cosine against \(e^{ih\phi}\) gives the common numerator \(((-1)^p e^{ih\alpha}-1)h/i\), divided by \(h^2-q^2\) or \(h^2-b^2\). Here \(0<h<q<b\) and \(e^{-2i\alpha}\ne1\). This proves \(I\ne0\) independently of \(k\).

The zero set of (4) at fixed \(m,\ell,k\) has at most \(2h\) elements in a tilt period, by multiplying the Laurent polynomial by \(e^{ih\delta}\). Taking the union over \(m\in q\mathbb N,\ell\in\mathbb Z\) proves the first assertion. For the frequency assertion take the union of the tilt zero sets at any one positive reference frequency. Outside that countable union every corresponding polynomial in \(k^2\) is nonzero at the reference frequency and has only finitely many positive roots, possibly none. The necessary frequencies form a countable union of finite sets.

## Two low denominators

For \(q=3\), (4) contains only the first harmonic. The surviving real part in (5) is a nonzero real constant times \(\cos(\delta-\alpha)\), since \((e^{-2i\alpha}-1)/i=-2e^{-i\alpha}\sin\alpha\). Thus a match requires \(\cos(\delta-\alpha)=0\). For \(q=4\), \(P_2=-V_0\sin(m\phi)/(4(m+1))\). Its \(V_0\) contribution integrates to zero by orthogonality of the two Dirichlet sine functions, as does the constant harmonic in \(V_2\). The residue is a nonzero real constant times \(\cos(2\delta-\alpha)\). Thus a match requires \(\cos(2\delta-\alpha)=0\). The complementary choices of ray or orientation describe the same necessary wall condition in the corresponding coordinates.

The first result for \(q=3\) recovers the circular radial-ray exclusion of [the planar third-angle work](./pharos/facts/9f9202935386ed39.md) when \(\delta=0\). The earlier general-denominator calculation supplies the full finite recurrence and a straight-subarc exclusion with a mismatch in one wall coefficient. The present circular calculation permits matching straight-generator jets on both walls and instead uses the nonzero tilt harmonic in the curvature potential, including for every denominator \(q>3\). The construction of a [smooth nonremovable circular right-angle crossing](./closed-circular-transverse-seam-flat-nonremovable-local-countertest.md) has \(q=2\); (5) indeed vanishes at \(h=0\). The unrestricted two-obstacle conjecture remains open.
