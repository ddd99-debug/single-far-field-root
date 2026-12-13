# Proposition 496. One target harmonic of modulated lengths determines the entire complex field on a regular amplitude level

## statement

Use a single original field, \(\rho=|U^0|\), and any regular value \(0<r<1\). For real \(a\in\mathbb R^3\) take \(V=e^{-ia\cdot x}U\) on the fluid and let \(C_V\) denote the length integral of Proposition 494 with this map in place of \(U\), weight one. Set
\[
               M(a,r)=\int_0^{2\pi}e^{-i\alpha}C_V(re^{i\alpha})\,d\alpha .
\]
The parameter only multiplies the **same** solution. The function of \(a\) on any open set determines the compact surface \(S_r=\{\rho=r\}\), the entire set \(X_r=\{\rho>r\}\), and both \(U\) and \(g=|\nabla\rho|\) on \(S_r\). With also its first \(r\)-derivative on that open set it determines the Cauchy data of \(U\) on \(S_r\).

## proof

The level is a compact real analytic surface, possibly disconnected. A compact collar of nearby levels is free of critical points by the behavior at infinity and the wall. The surface is given its unit normal \(\nu=\nabla\rho/g\) and \(H=\operatorname{div}_{S_r}\nu\). Write \(b=\Im(\nabla U/U)\), \(\eta=\bar U/r\) on \(S_r\). A subscript \(T\) means tangential projection. The area Jacobian of \(V\) there is \(rg|b_T-a_T|\), and the tangential gradient of its argument is \(b_T-a_T\). Thus ordinary surface coarea gives
\[
 {M(a,r)\over r}=\int_{S_r}\eta e^{ia\cdot x}g|b_T-a_T|^2\,dS
                 =T_r(e^{ia\cdot x})
\]
where
\[
 T_r(\phi)=\int_{S_r}\eta g\big(|b_T|^2\phi+2i b_T\cdot\nabla_{S_r}\phi
                       -\Delta_{S_r}\phi-H\partial_\nu\phi\big)\,dS .
\]
Indeed \(\Delta_{S_r}x=-H\nu\). Coarea can be applied in angle charts, ignoring the locus of zero tangential gradient, which has zero weight on both sides.

This compact distribution has order at most one after integrating by parts along the level. The coefficient of the derivative of the test in the normal direction is \(-H\eta g\). On each component \(H\) is real analytic and cannot vanish identically since then the coordinate functions would be harmonic on a closed surface. Thus this coefficient is nonzero on a dense open subset. It can be isolated there by tests of trace zero and arbitrary normal derivative. The entire Fourier transform on the displayed open set uniquely determines the distribution by analytic continuation and Fourier inversion. Its support is precisely \(S_r\). Along paths transverse to the surface, starting at infinity in \(X_r\), membership flips at each crossing by regularity and continuity of the zero extension. This determines \(X_r\) and hence \(\nu,H\). The normal coefficient gives \(\eta g\) by division and continuity, determining \(g>0\) by its modulus and \(U=r\bar\eta\) by its phase.

For clarity, compare two fields with the same two transforms at the specified level. Transport the surfaces by \(\nabla\rho/g^2\) as \(r\) varies. Their velocities at this level coincide as functions on the surface since both equal \(\nu/g\). The material derivatives of area, normal and mean curvature therefore agree by differentiating their local parametrization formulas through two tangential derivatives. Write \(T_r\) after tangential integration by parts as a value density and a normal derivative density. Both densities agree by testing the value and first normal jet separately. On differentiating the action on fixed tests, all terms from the motion of the two test jets and area agree. Equality of the derivatives of the transforms thus implies equality of the material derivatives of the normal derivative densities. Consequently the material derivatives of \(\eta g\) agree where \(H\ne0\) and then everywhere. The imaginary logarithmic derivative of \(\eta g\) is \(-b\cdot\nu/g\) under this motion. This yields the remaining normal phase derivative, giving \(\partial_\nu U=U(g/r+i b\cdot\nu)\).

# Proposition 497. Uniformly few low amplitudes can conceal a distinct pair even in hidden joint fluid

## statement

For two distinct original bodies of identical FF4 take a ball of radius \(R\) containing them strictly, and write
\[
                r_*=\min(1,(kR)^{-2}) .
\]
Among all common regular thresholds \(0<r<r_*\), the transforms in Proposition 496 can agree on an open set of \(a\)'s for at most
\[
                     \lfloor 2Rk/\pi\rfloor^3
\]
different thresholds. If there is no bounded joint fluid component on which the two totals differ as functions, there are no such thresholds. In all cases, equality also of the first \(r\)-derivatives on an open set is impossible at even one such threshold. Thus for almost every \((r,a)\) in this range the complex numbers \(M(a,r)\) differ.

## proof

Trim out **all** joint fluid components on which the fields coincide. More precisely let \(E'\) be their union, including \(E\), and take \(W'_j=U_j^0\) off \(\overline{E'}\), zero on \(\overline{E'}\). A boundary point of \(E'\) belongs to at least one closed material, since every point of the joint fluid has a connected open fluid neighborhood. By continuity both zero extensions vanish there. The \(W'_j\) are therefore compactly supported Lipschitz fields, solving the equation on their nonzero sets. Set \(w'=|W'_1|+|W'_2|\). Keep \(f\) from Proposition 473 defined using **only** \(E\). One still has
\[
                            |Lf|\le Lw'.
\]
Indeed each modulus has positive \(L\)-measure by the same submean argument, and near every regular exposed face the omitted side belongs to a material and the other body's fluid. Trimming retains exactly the other total on that side in a neighborhood of the face. The exposed rim carries no \(Lf\) mass by the same argument and hypotheses as in Proposition 473.

With \(N(x)=1/(4\pi|x|)\), \(\Phi(x)=e^{ik|x|}N(x)\), one has \(f=p-\Phi*Lf\) by the outgoing representation (the difference is entire outgoing). At any interior material point \(y\), away from the exposed source,
\[
       1=|\Phi*Lf(y)|\le (N*Lw')(y)=k^2(N*w')(y)-w'(y).
\]
The last distributional identity holds pointwise: the Newton potential of the positive measure equals its limiting ball averages by the radial shell formula and monotone convergence, while the right side is continuous. Integrating \(N\) on the housing ball gives at most \(R^2/2\) by centering at the pole, so \(\max_{j,x}|W'_j(x)|\ge(kR)^{-2}\). Fix a maximizing label, say 1, and point \(x\).

At any equality threshold Proposition 496 gives identical superlevel sets \(X_r\), and identical complex values on their boundaries. Then \(x\) lies in both fluids and outside \(\overline{E'}\), hence in a **fixed** bounded common fluid component \(H\) on which \(Z=U_1-U_2\) does not vanish identically. Moreover \(X_r\cap H\) has closure compact in \(H\), since both amplitudes are at least \(r\) on its closure while one is zero at every boundary point of \(H\). The boundary in \(H\) is nonempty and carries \(Z=0\). Equality of the additional derivative data would now give zero Cauchy data for \(Z\) on a regular patch, impossible by extension by zero across it and unique continuation.

List any finite number \(s\) of equality thresholds in increasing order. Use the successive bands \(r_j<|U_1|<r_{j+1}\) in \(H\), followed by \(|U_1|>r_s\) there. Each is nonempty by continuity on \(H\) from the maximum point to points outside the lowest closed superlevel. Each has closure compact in \(H\), boundary on the specified levels, and carries the nontrivial solution \(Z\) by unique continuation. The restrictions of \(Z\), extended by zero, give \(s\) independent functions of disjoint support up to null sets with Dirichlet quotient \(k^2\) throughout their span on the circumscribed cube of side \(2R\). This follows by integration by parts on the smooth levels and zero trace. Expansion in the sine basis bounds \(s\) by the number of positive integer triples of length at most \(2Rk/\pi\), giving the stated bound.

The nonregular values in the open interval have measure zero by Sard. At each remaining threshold outside the finite exceptional list, the transform difference is a nonzero real analytic function of \(a\); its zero set is null. Smooth dependence near regular levels and Fubini give the last assertion. These transforms require spatial information, and equality of their finite values has not been deduced from equality of the limiting data in Proposition 495.
