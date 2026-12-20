# Compact nonspherical double walls and the cost of locally reproducing the prescribed plane

## Statement

Fix the original \(k>0,d\in S^2,p=e^{ikd\cdot x}\). Let
\[
 H\alpha(x)=\int_{S^2}e^{ik\omega\cdot x}\,d\alpha(\omega),\qquad
 E_r(\alpha)=\|H\alpha-p\|_{L^2(B_r(x_*))},
\]
where \(x_*\) is any fixed calibration center.

**Transfer to the actual plane in a bounded housing.** Suppose \(0<r<R\), \(E_r(\alpha_j)=\epsilon_j\to0\), \(\epsilon_j>0\). If \(E_R(\alpha_j)\) stays bounded below by a positive constant, then
\[
 \liminf_{j\to\infty}
 \frac{\log(2+\|\alpha_j\|_{\rm TV})}
 {\log(1/\epsilon_j)\log\log(1/\epsilon_j)}
                      \ \ge\ \frac1{\log(R/r)}.                             \tag{1}
\]
The measures may be complex and have arbitrary angular supports or degrees. Consequently, a strict limsup inequality in the opposite direction forces \(H\alpha_j\to p\) in \(L^2(B_R(x_*))\) and in every fixed interior smooth norm. This includes all polynomial angular costs in \(1/\epsilon_j\).

Suppose there are exact mixed matches \(A_j\Subset B_j\) for \(H\alpha_j\), both walls in a compact smooth family of original bodies, in a fixed compact subset of \(B_R(x_*)\), with wall clearance bounded below. Under that strict cost condition a subsequence gives **distinct strictly nested original smooth bodies with exactly equal complete far fields for \(p\)**. The same transfer holds without any angular cost hypothesis if the calibration contains a complete spherical annulus enclosing the housing and the error tends to zero in \(L^2\) on that annulus. In particular near any compact family of strictly separated smooth pairs known to distinguish \(p\), such a sequence of exact mixed matches cannot have a polynomial calibration cost, and cannot converge to \(p\) throughout an enclosing annulus. These conclusions impose no symmetry or convexity.

**An exact compact sequence with a slit in the calibration.** The corrected C095 theorem and its previously established first-order wall consequence give the following sequence. There is a fixed radius \(M\) and, at the same prescribed \(k,d\), smooth zonal finite-spherical-harmonic densities \(\alpha_j\) and strictly nested original walls \(A_j\Subset B_j\) of revolution with the following properties.

* The two complete complex scattered far fields are exactly equal and nonzero for \(H\alpha_j\). The bodies converge smoothly to distinct concentric balls. All curvature derivatives are bounded and wall clearance and shell volume stay positive. For the \(j\)-th pair neither wall is contained in any real algebraic surface of degree at most \(j+2\). In particular both are nonspherical at each finite stage.
* The incident fields converge to the **unit plane** in \(C^\infty\) on every compact subset of the open set
\[
     \{|x|>M\}\setminus\{s d:s>M\}.
\]
Writing this open set as \(\Omega\), convergence on a calibration ball in its full \(L^2\) norm is asserted here for every fixed \(B_r(x_*)\Subset\Omega\), meaning that its **closed** ball is contained in \(\Omega\). The compact-subset assertion is \(C^\infty_{\mathrm{loc}}(\Omega)\) convergence. Yet on an interior ball containing the complete pair they converge after a subsequence to a smooth two-degree Herglotz seed different from \(p\). The two limiting balls have different actual far fields for \(p\).
* In every full annulus \(M<R_1<|x|<R_2\) the \(L^2\) error in the incident fields diverges. In each such annulus this divergence occurs in every fixed tube about its missing ray segment, while the error tends to zero on compact sets off the ray. For any fixed calibration ball \(B_r(x_*)\Subset\Omega\) and any concentric larger ball \(B_R(x_*)\) containing an open subball of the central convergence region, the positive interior limit discrepancy and \(E_r\to0\) imply (1). The example can alternatively be made with \(\alpha_j=\delta_d+h_j\,d\sigma\), \(h_j\) a finite spherical-harmonic polynomial, preserving the prescribed coefficient-one atom at every finite stage. Its additional smooth component is nonzero.

Thus convergence of the illumination to a plane in \(C^\infty_{\mathrm{loc}}\) on a fixed off-wall open set can coexist with exact, geometrically compact, genuinely nonspherical double walls. Flow to the plane on a bounded region containing or completely surrounding the walls would produce a legal original counterexample under the stated geometric compactness. The exhibited sequence has the explicit interior and annular failures above.

## Proof

**Radial propagation without a global angular support restriction.** Put \(\gamma_j=\alpha_j-\delta_d\) and move the expansion origin to \(x_*\), multiplying the measure by a unit phase. In the usual orthonormal spherical harmonics the regular Helmholtz expansion has radial factors \(j_l(ks)\). If
\[
 W_l(b)=\int_0^b j_l(ks)^2 s^2\,ds,
\]
then \(W_l(b)>0\), and for fixed \(0<r<R\)
\[
                     W_l(R)/W_l(r)\le C_{k,r,R}(R/r)^{2l+3}.
\]
Indeed \(j_l(ks)=(ks)^l(1+O_{k,R}(1/l))/(2l+1)!!\) uniformly on \([0,R]\), in the factored expression; finitely many remaining orders have positive denominators. Orthogonality therefore bounds the norm on \(B_R\) of the part through degree \(L\) by \(C(R/r)^L\epsilon_j\). In the tail the addition formula bounds the complete degree-\(l\) contribution pointwise by \((2l+1)\|\gamma_j\|_{\rm TV}\sup_{s\le R}|j_l(ks)|\). The factorial radial bound and summation for sufficiently large \(L\) give
\[
 E_R(\alpha_j)\le C(R/r)^L\epsilon_j+
             C(1+\|\alpha_j\|_{\rm TV})\left(\frac{C}{L+1}\right)^{L+1}.    \tag{2}
\]
Let \(b_j=\log(1/\epsilon_j)\) and \(L=\lfloor(b_j-\sqrt{b_j})/\log(R/r)\rfloor\) for large \(j\). The first term tends to zero. If the left side is bounded below, taking logarithms of the second gives (1). If the claimed strong conclusion failed, its contrary subsequence would satisfy (1). Interior elliptic estimates upgrade convergence on strictly smaller compacts.

For complete spherical-annulus calibration the same orthogonal expansion gives
\[
 \|v\|_{L^2(B_{R_2})}\le C\|v\|_{L^2(B_{R_2}\setminus\bar B_{R_1})}
\]
for every entire Helmholtz solution \(v\). Here \(C^2\) can be taken as the supremum of \(W_l(R_2)/(W_l(R_2)-W_l(R_1))\), finite since this ratio tends to one. There is no exceptional frequency. The annulus and the expansion origin can be translated.

By compactness of the smooth wall family, pass to smoothly converging pairs \(A,B\), with \(A\Subset B\) and the original connectedness and regularity properties. Compact family here means compactness **in the space of such smooth embedded bodies**, for example precompact smooth normal graphs with smooth embedded subsequential limits and uniform tubular radius. The common strict clearance makes the limiting pair distinct. Exterior Dirichlet scattering depends continuously on these shapes and the boundary values of the incident field in this topology. Explicitly the invertible exterior combined-field boundary equation pulls back to each fixed limiting wall, its operator converges in the boundary trace spaces, and the inverses stay bounded. The incident traces converge smoothly from the housing estimate, and the smooth far-field integrals converge on the whole observation sphere. Equivalently one can first bound the far-field difference between the two inputs uniformly on the compact family by their interior \(L^2(B_R)\) difference using the trace and interior estimates. The exact mixed equality passes to \(F_A[p]=F_B[p]\). This proof needs no control of the incident field far from the bodies. If the pairs stay near a compact collection distinguishable under \(p\), the pure far-field difference has a uniform positive minimum on that collection and on a sufficiently small neighborhood. It follows that \(E_R\) is bounded below for any exact mixed matches there, establishing (1) in that case.

**Simultaneous, finite, zonal Runge approximation.** Normalize \(k=1,d=e_3\) for construction. Fix \(M>L\), where \(L\) is the analytic input radius of corrected C095 and \(B_M(0)\) contains the central geometric apparatus with clearance. For a central axial field \(g=\sum_l a_l(2l+1)!!\,j_l(s)P_l(\cos\theta)\) one has
\[
               \|g\|_{X_L}=\sum_l |a_l|L^l\le C_{M,L}\|g\|_{L^2(B_M)}.     \tag{3}
\]
To verify (3), orthogonality gives squared coefficient weights \((2l+1)!!^2 W_l(M)\,4\pi/(2l+1)\), bounded below for large \(l\) by a positive constant times \(M^{2l}/(l+1)^2\). Apply Cauchy–Schwarz and \(L/M<1\), enlarging the constant for small degrees.

Outside \(B_M\) choose increasing bounded open annular sectors exhausting the slit exterior, for example \(M+1/j<|x|<M+j+1\) and \(\angle(x,d)>1/j\). Each is separated from the closed central ball. The complement of their union with the central ball, both taken closed, is connected: the radial gap communicates with the unbounded component through the removed polar cone. The field may be specified independently on neighborhoods of the two closures. On their union such data can be approximated arbitrarily closely in \(L^2\) by a **single** Herglotz wave with finite harmonic-polynomial density. Indeed an \(L^2\) functional annihilating all of these waves has zero Fourier transform on the \(k\)-sphere after extension by zero and, if needed, conjugation. The outgoing free-space volume potential of that extended function then vanishes on the connected open complement by Rellich. Its distributional support is in the union of the two closures. Testing its Helmholtz equation against the desired smooth local solutions, extended by cutoffs equal to one near these closures, shows that the functional annihilates those targets as well. Hahn–Banach gives the approximation. For axial targets average the approximant over rotations about \(d\); the domains are invariant, the error cannot increase and its density becomes a finite zonal polynomial. A compact set inside the slit exterior eventually lies with fixed clearance in each sector. Arbitrarily small \(L^2\) errors there yield convergence of all derivatives on that compact by interior regularity.

**The true two-wall section.** Here are the precise external project inputs used in this step. At unit frequency the corrected C095 construction uses seed radii \(a,b=a+2\pi\), a compact cylinder of parameters \(\lambda\), and
\[
 q_0(\lambda)=c_0(\lambda)j_0(s)+c_3(\lambda)j_3(s)P_3(\cos\theta)
\]
with bounded continuous coefficients. For \(t>0\) sufficiently small it has a continuous two-wall section for any input sufficiently close, uniformly in \(X_L\), to \(q_{t,\lambda}=(1-t)q_0(\lambda)+tp\). On the two boundary circles the two real controls have windings \(+1,-1\), preserved by sufficiently small uniform perturbations. Their common zero gives two actual complete nested analytic walls with equal nonzero outgoing scattering. The small analytic wall increments tend to zero uniformly as \(t\) and the input perturbations tend to zero. Module K and the full-input section, frozen proof blob aad2488611d5e0b451474284eecbd49bc3db2687, are detailed in the [C095 interface and sign calculation](resume-forward-aperture-07.md). For each fixed \(D\), both wall graphs of the sufficiently small affine family, and sufficiently close perturbations at each such fixed \(t\), avoid every real algebraic surface of degree at most \(D\). The proof uses their two transcendental first physical wall velocities and the closedness of the bounded-degree class. [First-order calculations and bounded-degree conclusion](resume-transcendental-wall-velocities-13.md)

Choose \(t_j\downarrow0\) small enough for the last assertion at \(D=j+2\). On \(B_M\) approximate the three targets \(j_0,j_3P_3,p\) by finite polynomial waves \(g_{0j},g_{3j},g_{pj}\), respectively. On the \(j\)-th exterior sector simultaneously prescribe targets \(0,0,p/t_j\) for the same three waves. Form the continuous family
\[
 I_{j,\lambda}=(1-t_j)\big(c_0(\lambda)g_{0j}+c_3(\lambda)g_{3j}\big)
                              +t_j g_{pj}.
\]
The simultaneous approximation can be arbitrarily precise for each fixed \(j\), even for its large third exterior target. By (3) and boundedness of the seed coefficients, choose it sufficiently accurate in the central ball to preserve both control windings, the nonzero outgoing monopole, the two degree-\(j+2\) exclusions and the uniform small wall increments. Also choose the sector errors to tend to zero. A continuous nonvanishing map on the whole parameter cylinder would give the same winding on both boundary circles. Thus some \(\lambda_j\) has both controls zero. Its uncorrected \(I_j=I_{j,\lambda_j}\) has precisely the asserted two physical complete walls and is itself a finite smooth Herglotz wave. The common positive analytic width and the wall increment estimate give convergence of each normal graph to its seed sphere in every fixed \(C^m\), by Cauchy estimates. This gives uniform separation, curvature control and volume convergence.

After a parameter subsequence \(\lambda_j\to\lambda_*\). By (3) and the construction, \(I_j\to q_0(\lambda_*)\) in \(X_L\), and also in \(L^2(B_M)\) from the actual central approximation. The limit is different from \(p\), which has infinitely many nonzero spherical degrees. The two distinct concentric ball limits distinguish \(p\): a matching ball pair would require each active angular degree to have a radial Dirichlet eigenfunction in \(a<s<b\), impossible for \(l(l+1)>k^2b^2\) by the radial energy identity. Meanwhile \(I_j\to p\) on every compact of the slit exterior by the sector construction. In particular \(E_r\to0\) for \(B_r(x_*)\Subset\Omega\). On every fixed open central subball \(V\Subset B_M\), analytic unique continuation gives \(\|q_0(\lambda_*)-p\|_{L^2(V)}>0\). Thus \(V\subset B_R(x_*)\) gives a positive lower bound on \(E_R\) as required for (1). For the optional version with unit atom, prescribe \(0,0,0\) on the sectors and again \(j_0,j_3P_3,p\) on \(B_M\). Replace the preceding family with
\[
  I_{j,\lambda}=p+(1-t_j)\big(c_0(\lambda)g_{0j}+c_3(\lambda)g_{3j}-g_{pj}\big).
\]
It has the same central affine target and the exterior target \(p\). The remainder is nonzero for large \(j\) since the central limit differs from \(p\).

If some full annular error had a bounded subsequence, the annular estimate would bound \(I_j-p\) on the full enclosed ball. Elliptic compactness gives an analytic subsequential limit on its interior. This limit is identically zero by convergence on its open slit annular part and unique continuation, contradicting the nonzero central limit. The annular norms must therefore diverge. Away from any fixed tube about the missing polar ray, the closed annulus is a compact subset of the slit exterior, so its error tends uniformly to zero there. Finally, the rotation sending \(e_3\) to \(d\) and the physical map \(x=k^{-1}O x'\) return the construction to the preassigned experiment. The angular densities push forward by \(O\); an included unit atom stays of mass one. Both far fields acquire the same nonzero scaling factor \(k^{-1}\) in the specified FF4 normalization.

**Calibration balls tangent to the missing ray.** Compact containment in \(\Omega\) matters. For the constructed axisymmetric sequence at least one bounded open ball contained in \(\Omega\), but tangent to the omitted ray, has unbounded errors. In normalized coordinates take \(D_s=B_1((1,0,s))\) for \(M+2\le s\le M+3\) and put \(v_j=I_j-p\). If all \(\sup_j\|v_j\|_{L^2(D_s)}\) were finite, Baire's theorem, applied to the closed sets of parameters where all these norms are at most an integer, would give an interval on which they are uniformly bounded. Closedness follows by continuity under translations for each fixed smooth \(v_j\). For \(0<\rho<1\) the ball of radius \(\rho/2\) centered at \((\rho,0,s)\) lies in \(D_s\). The scaled interior \(L^2\)-to-sup estimate and axisymmetry give \(|v_j|\le C\rho^{-3/2}\) around the full circle at height \(s\) and radius \(\rho\). This bound is integrable with volume element \(\rho\,d\rho\,d\phi\,ds\). Convergence away from the ray now gives local \(L^1\) convergence to zero throughout a cylinder crossing the ray. Interior estimates upgrade it to local uniform convergence there (one may use the mean-value bound on the harmonic lift \(e^{kt}v_j(x)\) in one extra variable). Choose a closed spherical annulus whose ray segment lies strictly inside this cylinder. Its remaining portion away from a smaller tube is compact in \(\Omega\). Uniform convergence to zero on the entire annulus would contradict the proved annular divergence. This supplies the boundary-tangent countercheck and fixes the scope of ball calibration.

This packet uses the archived corrected C095 section for the construction, rather than a new independent verification of its numerical high-mode inverse. The pure-endpoint transfer and angular cost bound above are independent of C095. The example gives neither an exact distinct pair for the pure plane nor a general prohibition on such pairs.
