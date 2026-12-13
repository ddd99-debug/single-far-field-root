# Native author snapshot, propositions 219–221

These are author proofs. Their implications and hypotheses are narrower than the original conjecture.

# Proposition 219. Conormal mass required by a distant physical wall

## statement

In Proposition 218 assume that the source's complete FF4 \(F\) obeys the pure-plane optical identity \(\|F\|_2^2=(16\pi^2/k)\Im F(d)\). This holds for the true signed conormal of every original body. With \(\rho=ka\) and \(L=\log(2+kM)\), the radius bound for every open zero patch and every competing material improves to
\[
                    \frac{C_\rho}{k}\left(1+\frac{L}{\log(2+L)}\right).
\]
In particular a realizer that reaches radius \(r\), with \(kr\) large for the fixed \(\rho\), requires \(kM\ge \exp(c_\rho kr\log(kr))\).

## proof

Translate and scale by \(X=k(x-o)\), dividing the field by \(e^{ikd\cdot o}\). The new source mass is \(m=kM\) and the new FF4 is \(k e^{ik(\theta-d)\cdot o}F(\theta)\). Write \(f_\ell\) for each spherical harmonic degree of this normalized pattern. The plane expansion, \(|P_\ell|\le1\), and the integral formula \(j_\ell(v)=v^\ell(2^{\ell+1}\ell!)^{-1}\int_{-1}^1 e^{ivt}(1-t^2)^\ell dt\) give
\[
             \|f_\ell\|_\infty\le m(2\ell+1)(D_\rho/\ell)^\ell,\quad \ell\ge1.
\]
Choose \(N\ge N_0(\rho)\) with \(m\sum_{\ell>N}(1+\ell)^5(2D_\rho/N)^\ell\le1\). It suffices to take \(N\le C_\rho(1+L/\log(2+L))\). The forward evaluation of the tail is at most one. Evaluation on degrees through \(N\) has \(L^2\) norm \((N+1)/\sqrt{4\pi}\) by the addition theorem. The optical identity gives \(\|\sum f_\ell\|_2\le C(N+1)\).

At dimensionless radius \(x>\rho\) the exact outgoing field is \((4\pi x)^{-1}\sum_\ell w_\ell(x)f_\ell\), where
\[
 w_\ell=e^{ix}\sum_{j=0}^{\ell}\frac{i^j(\ell+j)!}{(\ell-j)!j!\,2^j x^j}.
\]
The radial equation \(w''+[1-\ell(\ell+1)/x^2]w=0\) gives \(Y'''+4[1-\ell(\ell+1)/x^2]Y'+4\ell(\ell+1)Y/x^3=0\) for \(Y=|w|^2=\sum c_jx^{-2j}\). Hence \(c_0=1\) and
\[
 \frac{c_{j+1}}{c_j}=\frac{(2j+1)[\ell(\ell+1)-j(j+1)]}{2j+2}.
\]
For \(\ell\le N,\ x\ge2(N+1)\) the terms decrease geometrically. Thus \(1\le Y\le2,\ |Y'|\le C/x\), and \(\Im(\bar w w')=1\) gives \(|w'|\le C\). For \(\ell>N\) bound each absolute polynomial coefficient by \(\binom{\ell}{j}\ell^j\). After multiplication by the estimate on \(f_\ell\), the sum and its first radial derivative are bounded by a constant times \(m\sum_{\ell>N}(1+\ell)^5(D_\rho/\ell+D_\rho/x)^\ell\le C\). Orthogonality and degree-\(N\) evaluation bound the low modes by \(C(N+1)^2\), including the derivative. Consequently \(|s|+|\partial_xs|\le C(N+1)^2/x\) for \(x\ge2(N+1)\).

Put \(R=2(N+1)\) and choose a smooth cutoff \(\chi_R\) rising radially from zero to one on \(R<x<2R\). The equivalent source \(-(\Delta+1)(\chi_Rs)\) is supported in this shell and has mass \(O(N^3)\), using the derivative bounds \(O(R^{-1})\) and \(O(R^{-2})\) for the cutoff. Its exact outgoing potential agrees with \(s\) outside \(2R\). Proposition 218 gives a dimensionless radius \(O(N)\). Scaling back proves the estimate. The full Hankel and cutoff calculation is also recorded in native return 72-U1XW10.

# Proposition 220. The true mixed pressure on every rigid placement that contains an inner source

## statement

Let \(R\in SO(3)\) and \(a\in\mathbb R^3\) satisfy \(\bar A\subset RB+a\). Write \(p_v(a)=e^{ikv\cdot a}\), \(\beta=k/(8\pi^2)\). For the two original fields at the prescribed plane define \(J(R,a)=\int_{\partial B}\overline{q_B(y)}U_A(Ry+a)\,dS_y\). Then
\[
 J(R,a)=p_{Rd}(a)F_A(Rd)-p_d(a)\overline{F_B(R^Td)}
     -i\beta\int_{S^2}e^{ik\theta\cdot a}F_A(\theta)\overline{F_B(R^T\theta)}\,d\theta .
\]
At a match with column \(F\), if \(Rd=d\), this gives
\[
 \frac2\beta\Im\big(\overline{p_d(a)}J(R,a)\big)
     =\left\|F-e^{ik(d-\theta)\cdot a}F(R^T\theta)\right\|_2^2 .
\]

## proof

The material-outward conormal has transform \(\widehat q_C(k\theta)=-F_C(\theta)\), and \(S_C^+q_C=p\) throughout \(C\). In the mixed integral \(L^\pm=\int_{\partial B}\bar q_B(y)(S_A^\pm q_A)(Ry+a)\,dS_y\) the difference of the free kernels is \(i\beta\int e^{ik\theta\cdot x}d\theta\). Thus \(L^+-L^-\) is the spherical integral above with multiplier \(i\beta\). Reverse the order in \(L^-\). The inner integral is the conjugate of the true \(B\) potential at \(R^T(x-a)\in B\), giving \(L^-=-p_{Rd}(a)F_A(Rd)\). The outer integral of the incident plane is \(-p_d(a)\overline{F_B(R^Td)}\). Subtracting \(L^+\) proves the first identity. The second follows from \(2\Im F(d)=\beta\|F\|_2^2\).

For strict nesting this gives every translation and rotation derivative in a neighborhood of the identity. For a nonzero containment translation the squared norm is strictly positive since \(F\) is nonzero on an angular open set. The very same calculation works for any equivalent compact inner source with the given transform. For example, the field of a sound-soft sphere extends across its wall into a collar. A cutoff in that collar supplies an ordinary interior volume source giving the same column and the same complete family of mixed pressure integrals. Only the outer boundary condition was used to evaluate \(L^-\).

# Proposition 221. Uniform length and volume bounds outside the logarithmic enclosure

## statement

Fix \(k,d,a,M\) and \(\eta>0\). Let \(D\) be the transverse threshold in Proposition 218 for \(|e\cdot d|\ge1/3\). The source may range over all finite complex measures of variation at most \(M\) in the ball of radius \(a\). For each such \(e\) and \(0<\epsilon<1/2\), the area of
\[
 \{b\in e^\perp:|b|\ge D+\eta,\ \inf_{s\in\mathbb R}|U(b+se)|\le\epsilon\}
\]
is at most \(C\epsilon^\gamma\), for constants independent of the source. Outside \(|x|\ge4(D+\eta)\), the real zero set of \(U\) has uniformly bounded total length. If a bounded original material has \(|U|\le\epsilon\) on its wall wherever the wall is accessible from infinity outside the source housing, its volume outside this larger radius is at most \(C'\epsilon^{\gamma'}\).

## proof

All real points where \(|U|\le1/2\) have radius at most \(S=a+M/(2\pi)\) by the real kernel bound. The parameter space of sources is compact in the weak-star topology. Off the characteristic locus, fields and their local holomorphic derivatives depend continuously on the measure, uniformly on compact charts. Work on the compact product with \(D+\eta\le |b|\le S\) and \(|s|\le S\).

At a real zero isolate the axial root in a disk outside the two squares of Proposition 218. For \(b\) near this base, including its complex neighborhood, and nearby measures, the argument principle gives a monic inside-zero polynomial \(P\) of fixed degree. Let \(Q\) be the remainder of the reflected field on division by \(P\). The coefficients and their base derivatives are continuous in the measure by their contour formulas. On a smaller disk \(U/P\) is bounded away from zero. By the polynomial resultant identity the analytic resultant satisfies
\[
                |\operatorname{Res}(P,Q)|\le C(|U|+|U^\sharp|)
\]
there, uniformly for nearby parameters. One may use the determinant of multiplication by \(Q\) modulo \(P\) and its adjugate, which also handles degree drops in \(Q\). At the reference measure the resultant is not identically zero as a function of the base by Proposition 218. Thus a real directional derivative of some order \(j\) of a rotated real part is bounded below by a positive constant on a rectangle about the base. Shrinking the neighborhood preserves this bound for all nearby measures. At points with nonzero field a neighborhood already excludes all sufficiently small values.

On a line in the chosen derivative direction, a sublevel set of length \(l\) contains \(j+1\) points with spacing at least \(l/[3(j+1)]\). Their divided difference has magnitude at most \(C_j\epsilon/l^j\), whereas the derivative lower bound gives a strictly positive lower bound by the mean-value theorem. Integrating the resulting one-dimensional estimate and taking a finite subcover proves the area claim.

For exact zeros two distinct nearby derivative directions retain the same lower bound. By Rolle's theorem each parallel line in their respective directions has at most \(j\) resultant zeros in a smaller convex rectangle. Its nontrivial real analytic zero set is locally a countable union of rectifiable curves and points. The length area formula in the two directions bounds its length there. Each physical fiber in the small axial chart has at most \(\deg P\) zeros, so the same formula bounds the integral of the projected tangent length of the spatial real zero set. This spatial analytic set has dimension at most one in the region considered by Proposition 218. Two nonparallel oblique projections with the required transverse clearance exist locally at every point of \(|x|\ge4(D+\eta)\); the sum of their projected lengths bounds below the length of every unit tangent. Finite covering gives the asserted length bound.

Finally select finitely many oblique \(e\) so that every unit vector has projected norm greater than \(1/3\) for one of them. For each line meeting the material with \(|b|\ge D+\eta\), the uppermost material point is accessible on its source-free upper ray. Thus \(b\) belongs to the estimated sublevel projection. The outermost material radius is no greater than \(S\), by applying the same amplitude bound at its exposed radial support. Fubini with maximum line length \(2S\) proves the volume assertion. This estimate concerns small true field values on the exposed wall; a small far-field discrepancy alone does not give that premise.
