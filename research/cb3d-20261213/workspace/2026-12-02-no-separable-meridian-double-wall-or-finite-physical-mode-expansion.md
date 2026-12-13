# Closed coordinate walls and finite separation rank for the physical plane-wave field

## Statement

Fix \(k>0\). Use cylindrical coordinates \((\rho,\phi,z)\) about a straight line and the open meridian half-plane \(\rho>0\). For an axially invariant Helmholtz solution \(U\), set \(P=\sqrt{\rho}\,U\). Call a local conformal coordinate system \(\zeta=\rho+iz=f(s+it)\), \(f'\ne0\), separable if the equation for \(P\) has the form
\[
 (\partial_s^2+\partial_t^2+A(s)+B(t))P=0.
\]
All charts and coordinate leaves below are real Euclidean meridian charts. Reflections of the coordinate parameters give the same conclusions.

1. Every such chart satisfies
\[
 (f')^2=a f^2+i b f+c,\qquad a,b,c\in\mathbb R.                         \tag{1}
\]
Conversely each local conformal solution of (1) gives a separable chart. Its coordinate leaves, revolved about the axis, lie on quadrics. The only compact connected smooth embedded complete walls containing an open patch of such a revolved leaf and real analytic everywhere are spheres and spheroids. No strictly nested, distinct original bodies can have the same complete far field for a single unit plane if the outer wall contains even one such open revolved patch. This geometric conclusion allows any incidence direction, a nonaxial inner body and arbitrary shape away from the patch.

2. Suppose \(U=e^{ikz}+U^s\) is the actual total for a nonempty original sound-soft body invariant under rotations about the axis, with \(U^s\) outgoing. On **every** open rectangle of **every** separable meridian chart in the fluid, \(P\) has infinite separation rank. In particular, no identity
\[
              P(f(s+it))=\sum_{j=1}^N X_j(s)Y_j(t)                        \tag{2}
\]
holds there, even when the factors have arbitrary separation constants or have not been required individually to solve equations. More generally, an identity with \(N=1\) is impossible in any local conformal meridian chart, without assuming the chart is separable. A constant phase of the incident wave from moving the origin along the axis is immaterial.

These conclusions leave unrestricted two-phase, infinite-rank eigenfields on a general shell.

## Proof

**Classification using the reduced potential.** In the physical meridian the equation for \(P\) is
\[
 (\partial_\rho^2+\partial_z^2+V)P=0,\qquad V(\rho)=k^2+g/\rho^2,\qquad g=\tfrac14 .
\]
In the chart its potential is \(\mathcal V=|f'|^2V(\Re f)\). On a rectangle, additivity is equivalent to \(\partial_{st}\mathcal V=0\). With \(w=s+it\) this says \(\Im\partial_w^2\mathcal V=0\). Regard \(K=(f')^2\) locally as a holomorphic function of \(\zeta\); primes on \(K,V\) below denote their corresponding single-variable derivatives. Differentiation gives
\[
 \frac{4\partial_w^2\mathcal V}{|f'|^2}
       =2K''V+3K'V'+KV'' .
\]
Thus \(I=\Im K\) is harmonic and
\[
 (k^2\rho^4+g\rho^2)I_{\rho\rho}-3g\rho I_\rho+3g I=0.                 \tag{3}
\]
At each \(z\) the two independent solutions in \(\rho>0\) are \(\rho\) and \(\rho/\sqrt{k^2\rho^2+g}\), as substitution and their nonzero Wronskian show. Write \(I=\rho C(z)+\rho H(z)/\sqrt{k^2\rho^2+g}\). Substituting in the harmonic equation and dividing by \(\rho\) gives
\[
 C''+\frac{H''}{(k^2\rho^2+g)^{1/2}}
       -\frac{3gk^2 H}{(k^2\rho^2+g)^{5/2}}=0 .
\]
The three functions of \(\rho\) are linearly independent on every open interval. Consequently \(H=0\), \(C''=0\), and \(I=\rho(2az+b)\) with real constants. Subtracting the holomorphic function \(a\zeta^2+i b\zeta\) leaves a real constant. This proves (1) locally and hence on a connected chart by analytic continuation. The same differential criterion proves its converse. At least one of \(a,b,c\) is nonzero.

**The coordinate leaves.** It suffices to treat \(s=s_0\); rotating the parameter \(w\) by a right angle changes \(K\) to \(-K\). Write \(\gamma(t)=f(s_0+it)\). Equation (1) gives
\[
 \ddot\gamma=-a\gamma-i b/2,\qquad
 \dot\gamma^2=-a\gamma^2-i b\gamma-c.                                    \tag{4}
\]
For \(a\ne0\), \(h=\gamma+i b/(2a)\) satisfies \(\ddot h=-ah\) and \(\dot h^2+ah^2\in\mathbb R\). If \(a>0\), \(h=Ae^{i\sqrt a\,t}+Be^{-i\sqrt a\,t}\) and \(AB\) is real. Shifting \(t\) makes \(A,B\) real when both are nonzero. A single exponential gives a circle. Otherwise \(\rho=(A+B)\cos\tau\), \(z+b/(2a)=(A-B)\sin\tau\), where \(\tau\) includes the phase shift. The nondegenerate leaves are axis-centered ellipses. If \(a<0\), write \(h=Ae^{\sqrt{-a}\,t}+Be^{-\sqrt{-a}\,t}\). Again \(AB\in\mathbb R\). With \(A=R e^{i\delta}\), \(B=S e^{-i\delta}\) and \(R,S\) real, the two coordinates are \(\cos\delta(Re^\tau+Se^{-\tau})\) and \(\sin\delta(Re^\tau-Se^{-\tau})\). They lie on axis-aligned hyperbolas or straight lines, including straight rays when one coefficient is zero. Degenerate elliptical leaves also give straight segments. Every nonaxial slanted line obtained this way passes through the center on the axis.

For \(a=0,\ b\ne0\), (4) gives \(\gamma=-ib t^2/4+(d+ie)t+D\) and \(2de=-b\Re D\). If \(d\ne0\), elimination of \(t\) gives \(z=\gamma_0-b\rho^2/(4d^2)\). If \(d=0\), \(\rho\) is constant. For \(a=b=0\), \((f')^2=c\in\mathbb R\setminus\{0\}\), giving horizontal or vertical lines.

Each revolved nondegenerate leaf thus belongs to the zero set of an explicit nonzero polynomial in \(\rho^2=x^2+y^2,z\). The straight-line cases give a plane, a circular cylinder or a cone, as applicable. The identity theorem on a connected analytic wall extends vanishing of that polynomial from an open patch to the complete wall. At each regular point of the quadric the same-dimensional embedded wall is relatively open there, and compactness makes it relatively closed. Thus it contains every connected regular component it meets. The planes, cylinders, cones, paraboloids and hyperboloids listed above have only unbounded regular components. A cone vertex alone cannot contain a wall. In a degenerate straight-line case one takes the reduced plane or cylinder equation. This leaves a complete sphere or spheroid. In a proposed exact strictly nested pair the inner field is a nonzero Helmholtz solution on a neighborhood of the complete smooth outer Dirichlet wall and agrees with its true exterior total. The archived smooth nodal-wall regularity theorem gives analyticity of that wall. The fixed-single-plane ellipsoid uniqueness theorem then excludes the pair. See the [strict-nesting analyticity input](frequency-divisor-exclusion.md) and the [ellipsoid theorem with its frozen C139/C141/C142 proof references](ellipsoid-hard-realizers-and-convex-stability-v2.md). Only this last passage uses the previous obstacle uniqueness results.

**Finite rank gives a polynomial differential identity.** Let \(\mathcal V=A(s)+B(t)\). If (2) holds on a rectangle, take a representation of minimal length there. Both sets of factors are then linearly independent. Each factor is a linear combination of values of the smooth kernel with the other variable fixed, by an invertible evaluation matrix. Hence all factors are smooth. Put \(L_s=\partial_s^2+A\) and \(L_t=\partial_t^2+B\). The field equation gives \(\sum_j (L_sX_j)Y_j=-\sum_j X_j(L_tY_j)\). Evaluating at an invertible set of \(t\)'s shows that \(L_s\) preserves the finite span of the \(X_j\); evaluation in \(s\) gives the same conclusion for \(L_t\) on the \(Y_j\). The finite tensor product is invariant under \(L_s-L_t\). It follows that some nonzero polynomial annihilates \(P\) under this operator.

We identify the operator in physical coordinates, allowing its polynomial identity to continue throughout the actual exterior. The principal part \(\partial_s^2-\partial_t^2\), including its first-order change-of-coordinate terms, becomes
\[
 \mathcal D=2(K\partial_\zeta^2+\bar K\partial_{\bar\zeta}^2)
                  +K'\partial_\zeta+\bar K'\partial_{\bar\zeta}.
\]
The multiplier \(D=A-B\) satisfies \(\partial_w D=\partial_{\bar w}\mathcal V\). Substitution of (1), or direct differentiation in \(\rho,z\), gives
\[
 D=V\Re K+2k^2(az^2+bz)+C_0
\]
with a real constant \(C_0\). Define the Euclidean rotation derivatives \(\Omega_x=y\partial_z-z\partial_y,\ \Omega_y=z\partial_x-x\partial_z,\ \Omega_z=x\partial_y-y\partial_x\), and write
\[
 \mathcal L=\Omega_x^2+\Omega_y^2+\Omega_z^2,\qquad
 \mathcal K=z\Delta_\perp-(x\partial_x+y\partial_y+1)\partial_z,\qquad
 \mathcal J=a\mathcal L+b\mathcal K+c\partial_z^2 .
\]
Here \(\Delta_\perp=\partial_x^2+\partial_y^2\). On every axial Helmholtz solution \(u\),
\[
  \rho^{-1/2}(\mathcal D+D)(\sqrt{\rho}\,u)
                    =-2\mathcal Ju+(a+C_0)u.                               \tag{5}
\]
For verification, the real differential part is \(\Re K(\partial_\rho^2-\partial_z^2)+2\Im K\partial_{\rho z}+\Re K'\partial_\rho+\Im K'\partial_z\). Substituting \(K=1,i\zeta,\zeta^2\), respectively, and using \(\Delta_\perp u+\partial_z^2u=-k^2u\) gives \(-2\partial_z^2,\ -2\mathcal K,\ -2\mathcal L+1\), with \(C_0=0\) in each case. In particular
\[
 \mathcal K=\tfrac12(\Omega_y\partial_x+\partial_x\Omega_y
                       -\Omega_x\partial_y-\partial_y\Omega_x).
\]
These operators commute with \(\Delta\) and preserve axial symmetry. Iterating (5), the polynomial identity gives \(q(\mathcal J)U=0\) on the rotated open patch for some nonzero polynomial \(q\). Analytic continuation in the connected exterior gives the identity everywhere there.

**Testing the identity on the prescribed incoming and outgoing parts.** Each derivative \(\partial_j\) or \(\Omega_j\) maps an exterior outgoing Helmholtz solution to another outgoing solution of order \(O(1/r)\), with respective leading far-field actions \(ik\omega_j\) and \(\Omega_j^{S^2}\). This follows by differentiating the outgoing layer representation on a fixed enclosing sphere, or its full far expansion. A finite composition has the same property. The remaining term \(q(\mathcal J)e^{ikz}\) is a polynomial in the spatial coordinates times the plane. A polynomial decaying in all directions at infinity vanishes identically. Thus **both** \(q(\mathcal J)e^{ikz}=0\) and \(q(\mathcal J)U^s=0\) are necessary. The far field \(F\) of \(U^s\) is nonzero: otherwise exterior Rellich gives \(U^s=0\) and the nowhere-zero plane would have zero trace on the obstacle.

If \(a\ne0\), write \(m=\deg q\). The top spatial homogeneous part of \(e^{-ikz}q(\mathcal J)e^{ikz}\) is
\[
             [t^m]q(t)\,(-ak^2\rho^2)^m .
\]
Indeed the term of maximum degree gain of \(\mathcal L\) on a polynomial times the plane is multiplication by \(-k^2\rho^2\). A derivative of the polynomial instead of the plane loses at least one degree at that step, while \(\mathcal K\) gains at most one and \(\partial_z^2\) gains none. This contradicts the necessary incoming identity, including \(m=0\).

If \(a=b=0\), then \(c\ne0\). The outgoing identity gives \(q(-ck^2\mu^2)F(\omega)=0\), \(\mu=\omega_z\). Some open patch has \(F\ne0\); the multiplier cannot vanish there for nonzero \(q\).

Finally suppose \(a=0,\ b\ne0\). Translate the origin a distance \(z_0=c/b\) along the axis. The operator about the new origin is \(\mathcal K_{z_0}=\mathcal K-z_0\Delta_\perp\), so \(\mathcal J=b\mathcal K_{z_0}-ck^2\) on Helmholtz solutions. Use the far field in this translated frame, still nonzero, smooth and axial. The incident plane is an eigenfunction with \(\mathcal K_{z_0}e^{ikz}=-ik e^{ikz}\). On its outgoing angular amplitude \(\mathcal K_{z_0}\), in the new frame, acts as
\[
               ik\,[\,\mu-(1-\mu^2)\partial_\mu\,].
\]
Indeed the angular first-order vector from the symmetrized rotation-translation expression is \(ik(\omega_x\Omega_y^{S^2}-\omega_y\Omega_x^{S^2})\), while differentiating the multipliers contributes \(ik\mu\). Put \(h=\operatorname{artanh}\mu\). The unitary map \(F(\mu)\mapsto v(h)=\operatorname{sech}h\,F(\tanh h)\) from \(L^2((-1,1),d\mu)\) to \(L^2(\mathbb R,dh)\) conjugates the angular operator to \(-ik\partial_h\). The outgoing identity implies
\[
                    q(-ik b\partial_h-ck^2)v=0 .
\]
By Fourier transformation the \(L^2\) function \(\widehat v\) is supported on the finite set of real zeros of \(q(kb\xi-ck^2)\). It vanishes. This contradicts the nonzero scattered far field and proves the infinite-rank assertion in all charts.

If a single nonzero product existed in an arbitrary conformal chart, choose a smaller rectangle with both factors nonzero. Dividing the reduced equation by their product gives \(\mathcal V=-X''/X-Y''/Y\), so \(\partial_{st}\mathcal V=0\). The real potential then admits real one-variable summands on this rectangle. The preceding argument applies. A product identically zero on a rectangle is excluded by unique continuation and the incident wave.

**Boundary-condition checks.** The real solution \(j_0(kr)=\sin(kr)/(kr)\) is a single product after multiplication by \(\sqrt{\rho}\) in the conformal polar-meridian chart \(f(w)=e^w\). It has many complete spherical zero walls. Its incoming part is a spherical wave. The incident plane by itself is a single product in the Cartesian meridian chart and has no Dirichlet wall. The proof for a genuine obstacle uses both the precise incident plane and a nonzero smooth scattered amplitude. A general common zero wall gives an eigenfunction on the region between walls. No finite-product representation in an additive chart follows from that eigenfunction condition.
