# A uniform gap from complete interior spherical walls for large angular reactions

Fix \(k,R>0\). On the sphere of radius \(R\) place a finite real reaction \(\lambda=\eta\rho(\omega)\) with arbitrary scale \(\eta\ge0\) and
\[
                   0<c\leq\rho(\omega)\leq C<\infty .
\]
The function \(\rho\) may be merely measurable and may vary with the scale. Illuminate the layer by one prescribed unit plane. For a fixed \(a\in(0,R)\), no complete compact zero walls of these total fields can converge in Hausdorff distance to \(\{|x|=a\}\) in each of the following cases.

1. The ball \(B_R\) has no Dirichlet eigenvalue at \(k^2\).
2. Its resonant degree is \(L\), with \(j_L(kR)=0\), and \(j_L(ka)\ne0\).
3. Its resonant degree is \(L=0\), also when \(j_0(ka)=0\).

Equivalently, in the listed cases the Hausdorff distance of any such complete zero wall from the indicated sphere has a strictly positive lower bound for all scales and all the stated angular profiles. The same proof works for arbitrary compact sets of zeros converging to the whole sphere. The bound holds simultaneously on compact sets of eligible inner radii and over every direction of the unit plane. Thus every inner radius is covered unless the outer and inner radii are two Dirichlet roots of the same strictly positive angular degree. At finite scale the exact concentric inner sphere is already excluded even in that latter case. [Finite-strength inverse-design theorem](./resume-angular-reactive-shell-inverse-design-13.md)

## Boundary reduction and the weak inverse limit

Write \(q(\omega)\) for the exterior physical conormal of the hard Dirichlet sphere with the prescribed incidence. Its zonal spherical expansion and Wronskian coefficients are given in the preceding note. They occur in every degree, with phases asymptotic to \(i^n\) times a positive real factor. In particular \(q\) is not real up to one constant phase. Use a fixed coordinate system with \(d=e_3\), which is possible even for a sequence of directions by rotating the profiles.

Write \(\mathcal H_n\) for the harmonics of degree \(n\). In the resonant case let \(E=\mathcal H_L\), and in the nonresonant case let \(E=\{0\}\). Let \(\Pi\) be its orthogonal projection. Set
\[
 B_n=k\,\frac{j_n'(kR)}{j_n(kR)}
          -k\,\frac{h_n^{(1)\prime}(kR)}{h_n^{(1)}(kR)}
 \quad (\mathcal H_n\perp E),
 \qquad B|_E=0.
\]
For fixed \(kR\) the large-degree Bessel expansions give \(B_n=(2n+1)/R+O(1)\). For instance \(s j_n'/j_n=n-sj_{n+1}/j_n=n+O(1/n)\) and \(s h_n'/h_n=-(n+1)+s h_{n-1}/h_n=-(n+1)+O(1/n)\). The imaginary part is bounded, by the outgoing Wronskian. Hence the real diagonal operator \(B_{\rm re}\) is self-adjoint bounded below, with domain \(H^1(S^2)\), and \(B_{\rm im}\) is bounded on \(L^2\).

Let \(w\) be the total trace at the layer and set \(v=\eta w\) for \(\eta>0\). A regular solution in the inner ball has \(\Pi v=0\) at the resonant degrees. Its inner conormal in \(E\) is an unknown \(Z\in E\); put \(Z=0\) in the nonresonant case. The transmission condition in every degree becomes the exact equation
\[
          (\rho+B/\eta)v=q-Z,\qquad \Pi v=0 .                         \tag{1}
\]
In fact, the outer conormal is \(q+T_{\rm out}w\), whereas the regular inner conormal consists of the usual interior Dirichlet-to-Neumann value on \(E^\perp\) plus \(Z\).

Take arbitrary \(\eta_n\to\infty\) and profiles \(\rho_n\) satisfying the pointwise bounds above. The inverses \(T_n=(\rho_n+B/\eta_n)^{-1}\) are uniformly bounded on \(L^2\) for large \(n\). Every weak-operator subsequential limit has the form
\[
                   T=M_\tau,\qquad C^{-1}\leq\tau\leq c^{-1}           \tag{2}
\]
for a real measurable function \(\tau\). Here no angular derivative of any \(\rho_n\) is assumed. To see this, \(A_n=\rho_n+B_{\rm re}/\eta_n\) is uniformly positive, and \(\|T_n-A_n^{-1}\|=O(\eta_n^{-1})\) by boundedness of \(B_{\rm im}\) and the resolvent identity. For multiplication \(M_\psi\) by a coordinate function, \([B,M_\psi]\) is bounded: that coordinate shifts harmonic degree only by \(+1\) or \(-1\), and adjacent diagonal values of \(B\) have bounded difference. Thus \([T_n,M_\psi]=-T_n[B,M_\psi]T_n/\eta_n\) tends to zero in operator norm. A weak operator limit commutes with all the coordinates, hence all spherical polynomials, and is multiplication by an \(L^\infty\) function. Indeed its action on each polynomial is multiplication by its value on \(1\); density and its \(L^2\) norm bound give the assertion. The upper bound in (2) follows from coercivity. For smooth \(h\ne0\) use
\[
 \langle A_n^{-1}h,h\rangle\geq
   \frac{\|h\|_2^4}{\langle A_nh,h\rangle}
   \ \geq\ \frac{\|h\|_2^4}{C\|h\|_2^2+O_h(1/\eta_n)} .
\]
The weak limit and density give the lower bound. Separability permits weak-operator subsequences on bounded sets.

Write \(v_n,Z_n\) for the unknowns in (1). On the fixed finite-dimensional \(E\), the compressions \(\Pi T_n|_E\) converge in norm along the chosen subsequence to \(\Pi M_\tau|_E\), which is positive definite by (2). Thus \(\Pi v_n=0\) gives
\[
 Z_n\longrightarrow Z\in E,\qquad
 v_n\rightharpoonup v=\tau(q-Z),\qquad \Pi v=0.                      \tag{3}
\]
For \(E=\{0\}\) the conclusions hold with \(Z_n=Z=0\).

Let \(P\) denote regular interior Helmholtz propagation of data in \(E^\perp\), with no degree in \(E\). Its degree-\(s\) radial multiplier is \(j_s(kr)/j_s(kR)\). On each compact inner ball it takes weakly converging \(L^2\) data to smoothly converging fields, by geometric large-degree decay and interior elliptic estimates. In the resonant case define \(\Phi(r)=j_L(kr)/(k j_L'(kR))\); thus \(\Phi'(R)=1\). The actual interior field is exactly
\[
             u_n(r,\omega)=\Phi(r)Z_n(\omega)+\eta_n^{-1}P v_n(r,\omega).
 \tag{4}
\]
Use only the second term when \(E=\{0\}\).

## Consequences for a near-spherical zero set

Suppose compact zero sets of the fields in (4) approach \(r=a\). For bounded scales the uniform finite-reaction result applies. It remains to use (2)–(4) for scales tending to infinity.

In the nonresonant case the scaled limit \(P(\tau q)\) is zero on the whole sphere \(r=a\), by uniform convergence on its neighborhood. Every regular inner Helmholtz wave vanishing there is either zero or a single degree \(s\), by the absence of positive common roots of distinct spherical Bessel orders. Its trace at \(R\) is therefore zero or one spherical harmonic. The trace here equals \(\tau q\) in \(L^2\), which is nonzero. It cannot equal a single spherical harmonic \(Y\). On almost every latitude, averaging this equality in azimuth gives
\[
   q(\mu)\,\frac1{2\pi}\int_0^{2\pi}\tau(\mu,\phi)\,d\phi
           =b P_s(\mu)
\]
for one complex constant \(b\). The average is strictly positive, so \(b\ne0\) and \(q\) would have constant phase modulo sign on the full sphere. Its even and odd high coefficients exclude this. The trace assertion may also be seen mode by mode, since each radial multiplier tends to one for each fixed nonresonant degree as \(r\uparrow R\).

In the resonant case with \(\Phi(a)\ne0\), the quantities \(\eta_n Z_n\) are bounded in \(E\). Otherwise divide \(\eta_n u_n\) by \(\|\eta_n Z_n\|\); a subsequence converges on compact annuli to \(\Phi Y\) with \(Y\in E,\ \|Y\|=1\). The limiting zero sphere would make \(\Phi(a)Y=0\). Hence \(Z_n\to0\), and along a subsequence \(\eta_nZ_n\to Y\) in \(E\). By (3) the scaled interior field converges to \(\Phi Y+P(\tau q)\). Its trace at \(R\) is again \(\tau q\), since \(\Phi(R)=0\), while vanishing at \(r=a\) requires at most one degree. The same latitude contradiction applies.

Finally suppose \(E=\mathcal H_0\) and \(j_0(ka)=0\). In each member choose \(\theta_n\) so \(e^{-i\theta_n}Z_n\) is real, arbitrarily if it is zero; on a subsequence the phases converge to \(\theta\). In \(\eta_n\operatorname{Im}(e^{-i\theta_n}u_n)\) the *whole* first term of (4) disappears at every radius, irrespective of its size. The compact inner limit is \(P\operatorname{Im}(e^{-i\theta}v)\), zero on \(r=a\) and of zero mean on every sphere. The only permitted degree at this radial root is zero. The limit field is therefore zero and its trace on \(E^\perp\) vanishes. By (3),
\[
       0=\operatorname{Im}(e^{-i\theta}v)
          =\tau \operatorname{Im}(e^{-i\theta}q),
\]
because \(e^{-i\theta}Z\) is real. This contradicts positivity of \(\tau\) and the genuine phases of \(q\). Compactness of any chosen set of eligible inner radii gives the stated uniformity.

## Original smooth perforated bodies

For any sequence of finite strengths and profiles in the theorem, actual connected smooth sound-soft obstacles can approximate their fields in the central free annuli with error \(o(1/(1+\eta_n))\) in \(C^1\). For each finite member use the positive surface-reaction capacity approximation and then join its perforations by sufficiently thin tubes along a tree; both choices may depend on the desired error of that member. The proof above then also excludes any sequence of complete zero walls of those actual unit-plane fields tending to the eligible spheres. This transfer states the required *relative* accuracy as the strength diverges. Qualitative convergence to a hard closed sphere alone would not identify the scaled field in (4). For \(L=0\) the conclusion is consistent with arbitrarily small unscaled pressures on the entire spheres \(r=j\pi/k\). [Genuine one-component approximation and resonant spherical fields](./resume-closed-vortices-of-one-physical-soft-body-12.md)

One remaining class has \(j_L(kR)=j_L(ka)=0\) with \(L>0\). The resonant coefficient there is a complex spherical harmonic, and a single global phase need not make it real. The preceding scalar-phase cancellation uses \(L=0\) at this step.
