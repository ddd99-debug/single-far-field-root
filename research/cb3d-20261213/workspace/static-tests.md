# Tests on fixed configurations

These are direct working derivations for the exceptional-pair and construction questions. Their status is author-side. They use the fixed physical plane and do not settle CB.

## A compact axial source with one common phase cannot produce the wall

Normalize coordinates so \(d=e_3\), and put a closed axial segment \(I=[a,b]e_3\) strictly inside a proposed material \(D\). Consider the specific outgoing source
\[
 s(x)=\frac{C}{4\pi}\int_a^b e^{ikt}\frac{e^{ik|x-te_3|}}{|x-te_3|}\,d\eta(t)
\]
where \(\eta\) is any finite real signed measure and \(C\in\mathbb C\). The axial line leaves \(D\) above \(b\); at its highest material point \(ze_3\), \(z>b\). If this were the actual Dirichlet field, continuity on the upper exterior ray would give
\[
  0=U(ze_3)/e^{ikz}=1+\frac C{4\pi}\int_a^b (z-t)^{-1}\,d\eta(t).
\]
The integral is a nonzero real number, so \(C\) must be real. But the FF4 forward amplitude is then \(F(d)=C\eta([a,b])\in\mathbb R\). The outgoing optical theorem in this normalization gives \(\operatorname{Im}F(d)=k\|F\|_{L^2(S^2)}^2/(16\pi^2)\). It forces \(s=0\) outside \(D\) by Rellich, contradicting \(U=p\ne0\) on the wall. The argument does not assume a star-shaped or rotationally invariant candidate wall. It excludes the phase-aligned finite line source in this particular proposed counter-design.

For constant Lebesgue line density there is a separate local calculation. With transverse radius \(\rho>0\), set \(\xi_t=\sqrt{\rho^2+(z-t)^2}-(z-t)\). Then \(\partial_t\xi_t=\xi_t/\sqrt{\rho^2+(z-t)^2}\), so \(s/p\) is \(C( I(\xi_b)-I(\xi_a))/(4\pi)\), where \(I'(s)=e^{iks}/s\). The two endpoints yield independent coordinates off axis: \(\rho^2=2(z-a)\xi_a+\xi_a^2=2(z-b)\xi_b+\xi_b^2\), with \(\xi_b>\xi_a\), recovering \(z,\rho\) smoothly. Were \(I(\eta)-I(\xi)\) constant along a nonconstant regular real arc, the nonzero complex derivatives would give parallel tangents to \(I\) at both endpoints, hence \(k(\eta-\xi)\in\pi\mathbb Z\) along the arc. Its difference is constant, so both parameter derivatives agree. At a regular point this gives \(e^{ik\eta}/\eta=e^{ik\xi}/\xi\), contradicted by \(\eta>\xi>0\). This construction cannot even carry a second-dimensional open zero sheet away from the axis.

For an arbitrary complex finite line measure \(d\mu(t)=e^{ikt}(d\alpha+i\,d\beta)\), the preceding upper-pole and forward data yield a necessary static condition. Each outer-axis wall intersection \(z>b\) satisfies \(\int (z-t)^{-1}\,d\beta(t)=0\), and a physical nontrivial source satisfies \(\int d\beta>0\). Thus a real or sign-definite demodulated imaginary part cannot suffice. An analytic functional of infinite order or a surface density on a general wall need not be such a measure.

## First-order real control on a complete enclosing wall

Suppose \(\bar A\Subset B\) are a putative matched pair with actual conormals \(q=\partial_{\nu_A}U_A\), \(r=\partial_{\nu_B}U_B\). If \(q\) has a transverse zero \(y_0\), changing the inner wall on an arbitrarily small patch about \(y_0\) can produce a first-order outer trace which no real outer normal motion could cancel. This is a fixed-pair test of deformability.

Take \(P_x(y)=\partial_{\nu_y}G_A(x,y)\) and a real compactly supported inner speed \(h\). The outgoing first field has \(v_h(x)=-\int h q P_x\). Write \(L_x(h)=\operatorname{Im}(\bar r(x)v_h(x))\). If for a regular outer point \(r(x)\ne0\) this vanished for all \(h\), then \(\operatorname{Im}(\bar r(x)q(y)P_x(y))=0\) throughout the chosen inner patch. In the smooth local coordinates \((\operatorname{Re}q,\operatorname{Im}q)\) centered at the transverse zero, approaching \(y_0\) along the two coordinate axes gives that \(\bar r(x)P_x(y_0)\) is simultaneously real and purely imaginary, so \(P_x(y_0)=0\).

The outgoing field \(x\mapsto P_x(y_0)\) cannot vanish on all of \(\Gamma_B\). A zero trace there would force it to vanish in \(G_B\), hence throughout \(G_A\) by continuation. It is nonzero: the Poisson field for a Dirichlet boundary point mass has that nonzero distribution as its boundary trace, equivalently its near-pole kernel has the half-space Poisson leading singularity. Nonvanishing on \(\Gamma_B\) holds on a nonempty open patch. The set \(r\ne0\) is dense there by boundary unique continuation. Pick a common point; the preceding contrapositive supplies a real \(h\) giving \(L_x(h)\ne0\). No real outer speed times \(r(x)\) can cancel \(v_h(x)\). This does not rule out the stationary exact pair. It pays a first-order assertion on the *whole enclosing wall* which is not obtained merely from open-dense rank two in the three-dimensional fluid.

## Limits of other proposed transfers

For a reflection fixing the incidence, equality of scattering operators only up to conjugation does not ensure that the measured angular output is fixed. An odd scattered difference extended by zero across material can be split at the mirror only after controlling both planar traces in every hidden common-fluid pocket. The 2026-10-21 transplantation audit and the native round 2 mirror test bind those conditions.

The Pauli factorization of Helmholtz gives an outgoing spinor by applying an incident-annihilating first-order matrix to the physical total field. Its scalar normal current on a Dirichlet wall is proportional to \((d\cdot\nu)|q|^2\), with both signs in general. Integration recovers the momentum balance already carried by C061. This direct flux calculation supplies no new sign for a shell.
