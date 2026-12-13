# No real algebraic impedance on a concentric interior sheet has the full column of a hard sphere

## Statement

Fix the original \(k>0,d\in S^2\). Let \(0<b<a\). A real surface reaction \([\partial_r V]=\alpha(\omega)V\) on \(r=b\), with the physical unit plane plus outgoing wave, homogeneous free media on both sides, regular interior and continuous trace, cannot have the same full far field as the sound-soft ball \(r<a\) if its angular profile is real algebraic on the sphere. Here the stated class includes real rational functions regular on the real sphere and real analytic algebraic branches; more generally it suffices that on some opposite pair of meridians the reaction has algebraic germs in a rational meridian parameter on their common great circle. In this last formulation assume that the reaction law holds pointwise on the indicated circle and that the evaluated profiles are real there. The sign of the real reaction is unrestricted. The conclusion allows resonance of the interior sphere \(r=b\).

The enforced ratio, averaged over reflections of the chosen meridian about its incidence-axis coordinate, extends to a meromorphic function \(T(\mu)\) of the complex variable \(\mu=\omega\cdot d\). With \(\tau=ka^2/b\), any such real reaction would satisfy
\[
               T(-iL)=-\frac{2\tau}{b} L(1+o(1))\quad(L\to+\infty).     \tag{1}
\]
It must be real on a real interval. Thus it cannot be a rational function (nor algebraic). More generally this meromorphic function cannot have finitely many poles and order strictly below one. The theorem concerns a possible passive singular limit of actual obstacles; arbitrary angular laws and general interior scatterers are separate problems.

## Proof

Use ball-center coordinates and polar axis \(d\), dropping the common constant phase if the center is translated. Equal columns force the exterior total on \(r>b\) to be the analytic continuation of the hard ball total. With \(h_l=h_l^{(1)}\), its angular expansion on \(r=b\) has terms \((2l+1)i^l w_l P_l(\mu)\), where
\[
   w_l=j_l(kb)-\frac{j_l(ka)}{h_l(ka)}h_l(kb).
\]
For all large \(l\), \(j_l(kb)\ne0\). The interior regular solution is fixed at that degree by its trace. The outer-minus-inner radial derivative coefficient, in the same normalization, is
\[
   g_l=-\frac{j_l(ka)}{h_l(ka)}
                \frac{i}{k b^2 j_l(kb)} ,
\]
by the Wronskian of \(j_l,h_l\). The finitely many degrees at a root \(j_l(kb)=0\) either preclude an interior solution because of its boundary data, or allow additional real-sphere harmonics of that degree in its normal derivative with arbitrary complex coefficients. The argument allows all these finite-degree additions. All other terms are zonal.

Reflect the two halves of the meridian circle by reversing the transverse coordinate while keeping \(\mu\) fixed, and average the two values of the jump. At fixed \(\mu\) the trace \(w\) is identical on both halves. The averaged exceptional spherical harmonics become polynomials in \(\mu\), because they are restrictions of harmonic polynomials and odd powers of the transverse coordinate cancel, while its square is \(1-\mu^2\). Thus the averaged numerator \(g\) has precisely the indicated large-degree coefficients; additions at low degrees are harmless polynomials. Both \(g,w\) are entire functions of \(\mu\) by the following factorial bounds. The required average reaction is \(T=g/w\) where \(w\ne0\). An open real interval where this quotient is defined exists since \(w\) is nonzero by the asymptotics below. If the meridian profiles have algebraic germs, the average is an algebraic germ in \(\mu\), using the algebraic change of variable from a rational uniformization of the meridian conic. The meromorphic global quotient must consequently be rational: the polynomial equation holds everywhere by the identity theorem, giving at most polynomial growth near infinity off the finitely many zeros of the leading coefficient by the root bound. This also bounds the number of poles in the finite plane.

**An angular test with a positive leading measure.** At fixed positive arguments the large-degree formulas \(j_l(z)=z^l(1+O(l^{-1}))/(2l+1)!!\) and \(h_l(z)=-i(2l-1)!!\,z^{-l-1}(1+O(l^{-1}))\) give
\[
     w_l=-\frac ab j_l(\tau)(1+O(l^{-1})),\qquad
     g_l=\frac ab\,\frac{2l+1}{b}j_l(\tau)(1+O(l^{-1})).
\]
For the first formula \(j_l(kb)/j_l(\tau)\) decreases exponentially because \(b<a\). For the second, substitution and cancellation of double factorials gives the displayed leading coefficient and positive sign.

For \(L>0\), \(i^lP_l(-iL)\) is strictly positive (all terms in the elementary polynomial formula have the same sign after rotation). Moreover \(j_l(\tau)>0\) for all sufficiently large \(l\). The weights \(M_l=(2l+1)i^lP_l(-iL)j_l(\tau)\) then have a positive tail. The plane-wave expansion gives \(\sum_l M_l=e^{\tau L}\). Each fixed set of terms is at most polynomial in \(L\). Their first moment satisfies \(\sum_l l M_l=(\tau L+O(1))e^{\tau L}\): differentiate the plane-wave expansion in \(\tau\) and use \(\tau j_l'(\tau)=l j_l(\tau)-\tau j_{l+1}(\tau)\). The error sum is \(O(e^{\tau L})\) because \(j_{l+1}(\tau)/j_l(\tau)=O(1/l)\) on the positive tail. Termwise operations are justified by normal convergence on all compact angular and positive frequency-argument neighborhoods. Consequently replacing the coefficients in the positive tails by multiplicative \(1+o(1)\) changes each of the two leading asymptotics by \(o(1)\) relatively: truncate any fixed finite prefix, then make the supremum of the remaining relative error arbitrarily small. We obtain \(w(-iL)\sim-(a/b)e^{\tau L}\), \(g(-iL)\sim (a/b)(2\tau L/b)e^{\tau L}\). This proves (1).

Since the purported quotient is real on a physical interval, it obeys \(T(\bar\mu)=\overline{T(\mu)}\) globally. A real rational function with the growth in (1) would have leading term \(c\mu\) at infinity with \(c\in\mathbb R\), which is impossible by the nonzero real limit of \(T(-iL)/L\). Finally if the real meromorphic function has only finitely many poles and order less than one, remove the poles by a polynomial. The result has polynomial bounds on the imaginary axis by (1) and reflection. The Phragmén–Lindelöf principle in the two half-planes, dividing by a sufficiently large power of \(\mu+1\) or \(\mu-1\) with pole in the other half-plane, gives a global polynomial bound. Thus the quotient would again be rational. This proves the final claim.
