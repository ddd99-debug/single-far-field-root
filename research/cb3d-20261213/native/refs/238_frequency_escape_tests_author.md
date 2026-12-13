# A genuine interior scattering zero wall can terminate on a positive-capacity screen

## Question and scope

For the strictly nested case \(\bar A\Subset B\), the field of the fixed outer reference \(B\) continues to \(G_A\) whenever the two measured fields coincide. If \(A\) varies with \(k\), these continuation domains can vary. Even a fixed common analytic domain for all frequencies does not suffice to carry the extra real zero wall down to zero frequency. The examples below use actual scattering solutions and identify what prevents that inference. They do not give equal complete far fields for the prescribed single plane.

For an exterior zero sheet, the [fixed-obstacle frequency theorem](./frequency-divisor-exclusion.md) uses a fixed open spatial domain, the positive equilibrium field at \(k=0\), and a compact interior set meeting the real common divisor at every exceptional slice. Compact containment provides the closed part of its open-and-closed argument. For a proposed interior application, analytic continuation of the outer field through its original boundary gives a fixed collar. An inner obstacle can lie beyond this collar. The compact-containment condition on the additional wall remains to be proved even if a joint branch has already been constructed on a larger domain.

## An explicit spherical calculation from the original plane data

Fix an outer sphere \(r=b>0\) and any incident direction. The spherical mean of the actual coefficient-one incident plane is \(j_0(kr)\). The spherical mean of the actual sound-soft total field, which is also the complete total field for this regular radial Herglotz illumination, is
\[
 U_b^{(0)}(k,r)=j_0(kr)-\frac{j_0(kb)}{h_0^{(1)}(kb)}h_0^{(1)}(kr)
                =e^{-ikb}\frac{\sin(k(r-b))}{kr}.
\]
It is jointly real analytic for \(r>0\) across every \(k\ge0\), with value \(1-b/r\) at \(k=0\). For every \(k>\pi/b\) the inner sphere \(a=b-\pi/k\) is another zero wall. Under this single radial illumination, its full far field equals that of the outer sphere by outgoing uniqueness. As \(k\downarrow\pi/b\), the second wall collapses to \(r=0\), which is missing from the common continuation domain. At the threshold the removable radial singularity of this particular slice does not restore a positive inner sphere.

The actual full plane detects these two spheres already in its first angular order. Set \(x=ka\) and \(y=kb=x+\pi\). The identity
\[
       j_1(x)y_1(y)-y_1(x)j_1(y)=\frac{\pi}{x^2 y^2}
\]
follows by inserting \(x^2j_1(x)=\sin x-x\cos x\) and \(x^2 y_1(x)=-\cos x-x\sin x\). Thus \(j_1(x)/h_1^{(1)}(x)\ne j_1(y)/h_1^{(1)}(y)\). This calculation separates the physical information contained in the averaged column from that in the full plane column.

## A fixed oblate spheroid and a screen of positive capacity

Fix \(c,b>0\). With cylindrical coordinates \((\rho,\phi,z)\) introduce oblate spheroidal coordinates
\[
 \rho=c\sqrt{(1+\xi^2)(1-\eta^2)},\qquad
 z=c\xi\eta,\qquad \xi>0,\quad -1\le\eta\le1.
\]
Let \(D_s\) denote the solid oblate ellipsoid bounded by \(\xi=s>0\), including its interior focal disk. The fixed outer body is \(D_b\). As \(a\downarrow0\), the nested smooth compact solids \(\bar D_a\) decrease to
\[
                     K=\{z=0,\quad\rho\le c\}.
\]
The disk has positive Newtonian capacity because its normalized area measure has finite Newtonian energy. Capacity is continuous from above for decreasing compact sets, hence even the limiting inner capacity is positive. The spatial region \(\mathbb R^3\setminus K\) supports the positive \(\xi\) branch for all frequencies. [NIST DLMF, oblate coordinates and Laplacian](https://dlmf.nist.gov/30.14)

Fix \(m=0\) or \(m=1\). For \(k\ge0\) set \(q=kc\). In the \(e^{im\phi}\) sector the angular operator on the sphere is \(-\Delta_{S^2}-q^2\eta^2\), with its usual regular conditions at the poles. Its principal angular mode has the form
\[
 \Psi_{m,k}(\eta,\phi)=S_{m,k}(\eta)e^{im\phi},\qquad
 -((1-\eta^2)S')'
       +\left(\frac{m^2}{1-\eta^2}-q^2\eta^2\right)S=\lambda_m(k)S.
\]
The principal eigenvalue in this fixed sector is simple, by the scalar interval ground-state theorem, and its real factor \(S\) is positive on \((-1,1)\) and even. Normalize \(\Psi\) in spherical \(L^2\) with this choice of sign. These are locally real-analytic functions of \(k\) by the isolated simple spectral projection for a bounded analytic perturbation of the fixed angular Laplacian. The radial equation at this angular eigenvalue is
\[
      ((1+\xi^2)R')'
       +\left(q^2\xi^2+\frac{m^2}{1+\xi^2}-\lambda_m(k)\right)R=0 .
       \tag{1}
\]
In particular \(\xi=0\) is an ordinary point of the radial equation. The radial solution \(L_k(b)=0,\ L'_k(b)=1\) is jointly real analytic in \((k,\xi)\) down to \(k=\xi=0\). For each positive \(k\) the actual outgoing scattering solution in this angular channel with a nonzero regular incident component has total field \(C_k L_k(\xi)\Psi_{m,k}\), \(C_k\ne0\). The physical meaning and nonvanishing of the component used here are verified below.

For \(0<a<b\) set \(\Omega_a=D_b\setminus\bar D_a\) and let \(\lambda_{1,m}(\Omega_a)\) be its first Dirichlet eigenvalue in the \(e^{im\phi}\) sector. Define
\[
              k_m(a)=\sqrt{\lambda_{1,m}(\Omega_a)},\qquad
              k_{*,m}=\sqrt{\lambda_{1,m}(D_b\setminus K)}>0 .
\]
The map \(a\mapsto k_m(a)\) is continuous and strictly increasing. Continuity on \(0<a<b\) follows by pulling the smooth domains back to a fixed shell by a smooth rotation-equivariant diffeomorphism. If strict domain monotonicity failed, an extended smaller-shell minimizing eigenfunction would minimize on the larger shell and vanish on an open set, contradicting unique continuation. As \(a\downarrow0\) the increasing shell spaces exhaust \(H^1_0(D_b\setminus K)\), also in each sector: approximate first by compactly supported smooth functions, then apply the angular projection, which keeps the supports away from the rotation-invariant disk and boundary. At the other endpoint the shells lie in arbitrarily thin collars of \(\partial D_b\); the normal-coordinate Poincaré inequality gives \(k_m(a)\to\infty\). Consequently every \(k>k_{*,m}\) occurs.

At \(k=k_m(a)\) take a ground state in this sector. Its real meridian factor can be chosen positive away from the axis. The meridian Dirichlet form has positive kinetic energy with measure \(\rho\,d\rho\,dz\) and the additional real potential \(m^2/\rho^2\). Taking the modulus preserves its minimum, and the interior strong maximum principle applies locally where \(\rho>0\). Project the positive factor onto \(S_{m,k}\) in \(L^2(d\eta)\) at each \(\xi\). The result is positive on \(a<\xi<b\), solves (1) by angular integration by parts, and vanishes at \(a,b\). The smooth-sector endpoint conditions remove the polar boundary terms. Since solutions of (1) zero at \(b\) form a one-dimensional space, \(L_k(a)=0\). The true total for this incident mode therefore vanishes on both confocal walls, agrees in their common exterior, and has exactly the same complete complex far field for both.

Conversely a zero at \(0<a<b\) of that mode gives a nonzero Dirichlet eigenfunction on \(\Omega_a\) in the same sector. Its energy implies
\[
                      k^2\ge\lambda_{1,m}(\Omega_a)>k_{*,m}^2 .
\]
The exact matching set among strictly inner confocal spheroids for this frequency-dependent physical mode is thus \((k_{*,m},\infty)\). In the \(m=1\) example the two real quadratures in the shell are independent. Their angular factors are rotated versions of \(\cos\phi\) and \(\sin\phi\) because \(L_k\) and \(S_{m,k}\) are real. Thus the loss at finite frequency also occurs with an inner set of positive capacity and with the two independent shell eigenfunctions required by the original plane experiment.

Taking \(a\downarrow0\) in (1) yields \(L_{k_{*,m}}(0)=0\). Its derivative there is nonzero, since \(L'_k(b)=1\). At any point \(0<\rho<c\) of the disk interior put \(\eta_0=\sqrt{1-\rho^2/c^2}\). At fixed \(\rho,\phi\) the positive \(\xi\) coordinates satisfy
\[
   \eta=\operatorname{sgn}(z)\eta_0+O(z^2),\qquad
   \xi=\frac{|z|}{c\eta_0}+O(|z|^3).
\]
The threshold field has leading term
\[
 \frac{C_{k_{*,m}}L'_{k_{*,m}}(0)S_{m,k_{*,m}}(\eta_0)}
       {c\eta_0}\,e^{im\phi}|z|
\]
with nonzero coefficient. Its normal derivative jumps across the real disk. The limiting wall is a genuine obstruction to a single analytic branch agreeing with the field on both sides. For \(m=0\) the normalized zero-frequency radial solution is \(L_0(\xi)=(1+b^2)(\arctan\xi-\arctan b)\), which has no inner zero for \(0<\xi<b\).

## The incident mode is an exact component of a coefficient-one plane

Take the original equatorial unit plane \(p=e^{ikx_1}\). At each \(\xi\), its projected coefficient onto \(\Psi=\Psi_{m,k}\) is
\[
 I_k(\xi)=\int_{S^2} e^{iq\sqrt{1+\xi^2}\,\omega_1}
                      \overline{\Psi(\omega)}\,d\omega .
\]
The product \(I_k(\xi)\Psi(\eta,\phi)\) solves Helmholtz off the disk, as follows directly by projecting the equation in oblate coordinates. It is even and analytic in \(\xi\) near zero. At large positive \(\xi\), put \(h=q\sqrt{1+\xi^2}\). Integration in latitude about \(e_1\), followed by integration by parts, gives
\[
 I_k(\xi)=\frac{2\pi}{ih}
      \big[e^{ih}\overline{\Psi(e_1)}-e^{-ih}\overline{\Psi(-e_1)}\big]
      +O(h^{-2}).
\]
For smooth angular data the longitudinally averaged latitude weight is smooth up to both endpoints; this also follows by averaging its Taylor series at the poles. Both displayed angular values are nonzero because \(S_{m,k}(0)>0\). In particular this incident component has a nonzero incoming coefficient.

It is also an actual entire incident field in Cartesian coordinates. Write \(S_{m,k}(\eta)=(1-\eta^2)^{m/2}f(\eta^2)\). The regular angular eigenfunction divided by this endpoint factor is analytic at both poles by the regular Frobenius solution, and even by the ground-state parity. The differential equation has no other finite singular points, so this quotient extends to an entire even function of \(\eta\). Indeed continuations about each of the two finite singular points are trivial on the physical germ, using paths from the real interval, and those loops generate the fundamental group. Thus \(f\) is entire. The even solution of (1) is proportional to
\((1+\xi^2)^{m/2} f(-\xi^2)\) by substituting \(\eta=i\xi\) in the angular equation and taking the branch equal to one at zero. Its value at zero is nonzero. Evenness, nonvanishing, and uniqueness for (1) identify \(I_k\) with a nonzero multiple of this solution.

It follows that the projected incident field is proportional to
\[
     c^{-m}(x_1+i x_2)^m f(-\xi^2)f(\eta^2).
\]
The last factor is symmetric in \(-\xi^2,\eta^2\), whose sum and product are \(1-(x_1^2+x_2^2+x_3^2)/c^2\) and \(-x_3^2/c^2\). A symmetric entire function of two complex roots is entire in their elementary symmetric variables. For this particular product one can expand \(f\) into Taylor polynomials, use the elementary symmetric polynomial theorem on the products, and take uniform limits on compact coefficient sets, whose possible roots stay bounded. This gives the claimed entire Cartesian field. Its incident amplitude and density may depend on \(k\). In the case \(m=1\) its zero-frequency plane projection vanishes, so the zero-frequency test on the normalized standing radial solution and the actual constant-plane equilibrium test are separate statements.

Projection of the actual \(D_b\) scattered field in \(\eta,\phi\) at fixed \(\xi>b\) gives a pure outgoing radial solution times \(\Psi\). One direct justification is the uniform physical expansion and its radial derivative on the sphere at infinity: \(|x|=c\xi+O(\xi^{-1})\) and \(\hat x=\omega+O(\xi^{-2})\) uniformly over this parameter sphere. Integrating the uniform expansion leaves only \(e^{iq\xi}/\xi\) in the leading scattered term and preserves its outgoing derivative condition. The projected solution vanishes at the outer wall after adding the projected incident. Exterior uniqueness identifies it with the actual scattering solution for the entire incident field just constructed. The nonzero incoming coefficient proves \(C_k\ne0\). Changing to \(D_a\) at a zero of \(L_k\) therefore preserves the complete far field for this same entire incident field. If desired its smooth Herglotz representation follows by choosing a smooth spherical density with this same incoming angular amplitude using the preceding latitude asymptotics; the difference is entire and outgoing, hence zero.

For the **complete original plane**, two distinct confocal spheroids in this example cannot match at even one frequency. They are invariant under every rotation about the \(z\)-axis. Rotating an exact equality for \(d=e_1\) would give infinitely many equal columns for distinct incident directions. Their actual inner-obstacle totals restricted to a single bounded shell would be linearly independent Dirichlet eigenfunctions at \(k^2\), contradicting finite multiplicity. This argument does not depend on the focal-screen asymptotics.

## Consequence for the fixed-reference question

The examples isolate the missing closedness input in a proposed frequency propagation. The spherical example uses a fixed smooth angular density and a genuine single-plane projection. The oblate example permits nonvanishing limiting capacity, and its \(m=1\) version supplies the real two-dimensional shell eigenspace. All the oblate radial and angular branches needed for the normalized nodal calculation are joint analytic families on one fixed complement, including down to zero frequency. Their extra zero walls disappear through the boundary of that complement at a strictly positive frequency. To carry the *original* interior divisor to zero would require a mechanism using the full incident atom to exclude this kind of limit, or a different argument altogether. For a fixed arbitrary analytic outer body, discreteness of the set of frequencies admitting any strictly inner competitor has not been established here. AUDIT_FINDING_ONLY. Original CB OPEN and NOT_LEAN_FORMALIZED.
