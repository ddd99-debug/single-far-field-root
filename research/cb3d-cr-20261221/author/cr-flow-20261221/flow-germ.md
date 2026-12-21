# Shared smooth buried germs restrict all matching completions and incident directions

This proof for CR concerns the one-room circular mirror problem. It uses the fifth-order periodic pencil of MT, with a larger space of actual fields on the **same local reentrant exterior**. The full physical walls can differ away from the prescribed buried germ. In particular, a half-turn symmetry imposed **only on a smooth buried collar** can rule out every completion even when the two-dimensional necessary test of MT passes exactly. We include the local finite-order argument and the pencil calculation.

## DG1. Statement

Work at frequency one with \(M(x,y,z)=(-x,y,z)\), \(\rho e^{i\theta}=z+iy,\ t=\rho-b,\ u=(t+x)/\sqrt2,\ a=(t-x)/\sqrt2\), \(b>0\). Consider the legal one-room mirror geometry with unique seam \(x=0,\rho=b\) and physical wall \(a=H(u,\theta)\), fluid above, with \(H=H_u=0\) at zero. Fix the **actual smooth negative germ** \(u<0\) along the entire circle. Different completions may have different positive arms, remote caps and buried walls away from the germ. At every completion the whole wall remains smooth. Thus the Taylor coefficients of this germ determine those of the joined wall. No analyticity of the germ or the completion is assumed.

Set
\[
 H=\alpha u^2+\gamma u^3+h_4u^4+h_5u^5+O(u^6),\quad
 d_0=\gamma-2\alpha^2,\quad
 E_0=d_0-\sqrt2\alpha/b-1/(4b^2).
\]
Use \(w=s+iy_*\) in the transverse plane only, and
\[
   Z_c(w,\theta)=w+Cw^2+D_3w^3+C_4w^4,\quad
   C=(-1+i)\alpha,\quad D_3=i d_0,\quad C_4=(1+i)c_4 .
\]
Choose the real \(c_4\) to cancel the degree four coefficient in
\[
             H(\Re Z_c(s,\theta),\theta)-\Im Z_c(s,\theta)
                        =\mu(\theta)s^5+O(s^6).
\]
Degrees two and three already cancel and the fourth coefficient contains \(-c_4\) with no other dependence on it. For \(j=2,6,10,\ldots\), with primes denoting angular derivatives, put \(\lambda_j=(j+1)(j+3)\). Write \(\mathcal N_j\) for the real smooth periodic solution space of
\[
 -2 E_0 p''+2(j+1)E_0'p'
 +\left[(j+1)E_0''-2b^2 d_0-E_0/2+
              \lambda_j(2(\alpha')^2+4 b^2\mu)\right]p=0,
 \qquad N_*=\sum_j\dim_\mathbb R\mathcal N_j .                         \tag{DG1}
\]
The sum may be infinite. This is exactly MT's (PC1)–(PC2), with subscripts to avoid conflicts with the incident direction, material and domain notation.

Suppose that for each of \(m\) distinct unit vectors \(d_i\) tangent to the mirror plane there is some completion of this germ with matching complete complex far fields for its own unit plane \(e^{i d_i\cdot X}\). A completion can be the same or different for different vectors. Then
\[
                               N_*\ge 2m .                              \tag{DG2}
\]
Opposite directions count separately. For a fixed direction, if two distinct matching completions exist then \(N_*\ge4\). Hence \(N_*\le3\) allows at most one matching completion at the prescribed direction, even without an analytic buried germ.

In particular, if the buried germ is invariant under the rotation about the \(x\)-axis through \(2\pi/m\), then matching at the prescribed single plane \(e^{iz}\) requires (DG2). The full material and the exposed face have **no** cyclic symmetry requirement. This follows by rotating the putative one experiment and its two actual fields together as a mathematical consequence. No additional measured columns are assumed.

## DG2. Finite order on the common reentrant exterior

Each matching completion has a true total \(Y_i\) in the exterior of \(D_i=A_i\cap MA_i\). It is the gluing of the two actual totals on \(G_{A_i}\cup G_{MA_i}\), which agree on their overlap by Rellich. The exterior is this union by the transverse partition, with boundary the two buried faces and their seam. The glued field has zero wall values, local finite energy up to the boundary and the prescribed incident and outgoing parts at infinity. It is even under \(M\). In a sufficiently small common tube, the entire \(3\pi/2\) exterior sector is identical for every member of a fixed finite collection, since the two buried arms there are fixed. These fields are smooth up to their two respective physical walls and have identical jets on the two covering parts of each such field by agreement on an open sector approaching the seam. Thus any real linear combination of their real and imaginary parts is smooth in that local exterior up to its sides, with a common Taylor expansion and smooth remainders up to any finite order on the closed sector. It has zero Dirichlet values on the sector sides.

For a local solution of this kind all jets zero at a seam point force the solution zero. We give details since the common sector is reentrant. Lift a real solution \(v\) to the harmonic function \(e^y v\) with an extra real variable \(y\) independent of the physical variables. Flatten the two walls using their signed distance functions to smooth extensions, a local arclength parameter on the seam of the nearest seam point, and the extra variable. Orient the two transverse distances \(x_1,x_2\) so that the local exterior in these coordinates is the complement of the negative quadrant times the other variables. The differential at the point is orthogonal. The pulled-back gradient form has smooth symmetric positive matrix \(A\) with \(A=\mathrm{Id}\) along the straight edge. The term edge in the lifted variables includes the extra coordinate. The matrix may mix tangent and normal directions elsewhere on either wall.

We arrange exact tangency of the frequency vector field by a further \(C^{1,1}\) coordinate change. Near side \(x_i=0\), with \(i=1\) or \(2\) and \(l\) the other transverse index, keep \(x_i\) unchanged and add to each coordinate \(x_k\), \(k\ne i\), the correction
\[
           -x_i\,\zeta(x_i/x_l)
                    \frac{A_{ik}(x|_{x_i=0})}{A_{ii}(x|_{x_i=0})} .
\]
Here \(\zeta\) is smooth, one near zero and supported in \((-1/3,1/3)\), the correction being zero when \(x_l=0\). Use the sum of these two disjoint corrections extended to the edge. The coefficient quotient is smooth and \(O(|x_l|)\) with bounded derivatives on the side. In the cutoff strip each first derivative of the correction is \(O(|x_l|)\) and all second derivatives are bounded by differentiating the formula. It is therefore \(C^{1,1}\) across the edge with identity differential for the coordinate map there, and the map is invertible on a sufficiently small tube by its first derivative bound. The sides are fixed pointwise, and the sector is preserved locally. On side \(i\) the derivative matrix has row \(e_i\) unchanged and rows \(e_k-(A_{ik}/A_{ii})e_i\) for \(k\ne i\). Thus the transformed coefficient, computed by conjugating the old one by this derivative and its transpose and dividing by the Jacobian, has zero normal-tangential entries on that side. Denote the resulting Lipschitz matrix again by \(A\), and the lifted harmonic function in this chart by \(U\).

In a ball centered at the lifted seam point (origin in the chart), let \(C_*\) denote the straight cone just described, \(d=4\) the lifted dimension, \(R=|X|\), \(\omega=X/R\), \(\beta=A\omega\cdot\omega\), \(Z_*=AX/\beta\). Then \(\beta=1+O(R)\), \(\nabla\beta=O(1)\), \(Z_*=X+O(R^2)\), \(D Z_*=\mathrm{Id}+O(R)\) almost everywhere. Crucially \(Z_*\) is tangent to both sides of the cone. Define
\[
        H(R)=\int_{C_*\cap\partial B_R}\beta U^2,\qquad
        J(R)=\int_{C_*\cap B_R} A\nabla U\cdot\nabla U
                         =\int_{C_*\cap\partial B_R} U q_R,\quad
            q_R=A\nabla U\cdot\omega .
\]
If the field is nonzero locally then both functions are positive for small radii by the equation, the zero side values and interior uniqueness. The energy formula follows by testing against \(U\). At almost every small radius,
\[
 \begin{split}
       H'&=(d-1)H/R+2J+O(H),\\
       J'&=(d-2)J/R+2\int_{C_*\cap\partial B_R} q_R^2/\beta+O(J).
 \end{split}                                                            \tag{DG3}
\]
For \(H'\), replace \(\beta\partial_R U\) by \(q_R-(A\omega-\beta\omega)\cdot\nabla U\). The latter difference vector is tangent to the sphere, of size \(O(R)\) and with bounded surface divergence. Integrate by parts on the spherical sector, with zero side value of \(U\). For \(J'\) integrate the divergence of
\[
             (A\nabla U\cdot\nabla U)Z_*
                        -2(Z_*\cdot\nabla U)A\nabla U.
\]
The second derivatives cancel by the equation and the remaining integral is \((d-2)J+O(RJ)\) by the coefficient bounds. Its spherical flux is \(R J'-2R\int q_R^2/\beta\). On the sides both terms have zero flux because \(Z_*\) is tangent and \(U=0\). These integrations are legitimate by the bounded derivatives of the pulled solution and Lipschitz coefficients, or by removing a transverse tube about the edge with vanishing boundary area and taking the limit. Sphere differentiation uses the fixed conic angular set.

Cauchy-Schwarz gives \(J^2\le H\int q_R^2/\beta\). Thus the frequency \(R J/H\) has derivative bounded below by a negative constant times itself by (DG3). It stays bounded above near zero by its value at a fixed radius times a constant. Then \(H'/H\le K/R\) gives \(H(R)\ge c R^K\), inconsistent with flatness, which persists under the bi-Lipschitz coordinate change. This proves the local finite-order assertion, without an analytic side hypothesis.

## DG3. Applying the periodic pencil to the larger field space

For clarity we verify the pencil input from MT, review-normal, Sections 1–4 of the periodic calculation. For a real member of the common local space multiply by \(\sqrt\rho\), preserving the vanishing order and zero traces. It satisfies
\[
         (\partial_u^2+\partial_a^2+1+
              \rho^{-2}(\partial_\theta^2+1/4))V=0 .
\]
A nonzero member has a first nonzero transverse homogeneous term as a function along the circle. Otherwise differentiation along the seam would give a flat field at each point, excluded in DG2. Its degree \(j\) term is harmonic in \((u,a)\), vanishes on the tangent ray of the negative arm and is even under interchange of \(u,a\). Thus it equals \(p(\theta)\Im(u+ia)^j\) with \(j=2\bmod 4\). Indeed the value on the negative ray removes the real harmonic term, and the mirror sends \(u+ia\) to \(i\overline{u+ia}\). The constant term is zero. All these identities on polynomials follow from the real equation and zero values on the common sector. An open transverse sector determines the polynomial coefficients and a negative ray suffices for a homogeneous trace.

For the change \(u+ia=Z_c(w,\theta)\) of DG1, \(Z_c(i\bar w)=i\overline{Z_c(w)}\), the wall is \(y_*=\mu s^5+O(s^6)\) near the negative real ray. Multiplying by \(|Z_{c,w}|^2\), the transformed equation is
\[
   \Delta_w\widetilde V+|Z_{c,w}|^2\widetilde V+
      |Z_{c,w}|^2\rho^{-2}(\mathfrak D^2+1/4)\widetilde V=0,\quad
   \mathfrak D=\partial_\theta-Q\partial_w-\bar Q\partial_{\bar w},
               \quad Q=Z_{c,\theta}/Z_{c,w}.
\]
The angular derivative uses fixed physical coordinates, hence the inverse differential in \(\mathfrak D\). The order \(j+1\) term is zero by harmonicity, symmetry and zero trace. At order \(j+2\) the unique symmetric term with zero real-axis trace is
\[
            -\frac{|w|^2\Im w^j}{4(j+1)}
                  \{p+(p''+p/4)/b^2\} .
\]
Order \(j+3\) does not enter the calculation at increment four since all terms after the Laplacian preserve or increase transverse order. At degree \(j+4\) the real-axis trace must be \(-j\mu p\,s^{j+4}\). There the homogeneous symmetric harmonic freedom has zero real-axis trace.

Here are the coefficients of the particular solution needed for this trace. Put \(L_c=(1-i)/(2\sqrt2)\), so \(\rho=b+L_c Z_c+\bar L_c\bar Z_c\), and \(Q_3=D_3'-2CC'\), \(A_1=2C-2L_c/b\). Expansion gives
\[
 \begin{split}
 Q&=C'w^2+Q_3w^3+O(|w|^4),\\
 b^2|Z_{c,w}|^2\rho^{-2}
      &=1+A_1 w+\bar A_1\bar w+3i E_0(w^2-\bar w^2)
                            +R_{11}w\bar w+O(|w|^3),\\
 Q_3+A_1 C'&=iE_0',\quad
 Q_3'+A_1 C''=i(E_0''+4(\alpha')^2),\quad (C')^2=-2i(\alpha')^2 ,
 \end{split}
\]
where \(R_{11}\) is real. The pure quadratic coefficient in the second line is \(3D_3-6CL_c/b+3L_c^2/b^2\). For \(p w^j\) before taking the imaginary part, the increment-one contribution of \(\mathfrak D^2\) is \(-j(2C'p'+C''p)w^{j+1}\). At increment two the coefficient of \(w^{j+2}\) is \(-j(2Q_3p'+Q_3'p)+j(j+1)(C')^2p\). Multiplication of the increment-one term by \(\bar A_1\bar w\) gives a real coefficient because \(\bar A_1 C'\) and \(\bar A_1 C''\) are real. The order \(j+2\) field above likewise contributes only real coefficients. Thus the only terms of the non-Laplace part at degree \(j+2\) affecting the imaginary trace after the Laplacian inversion are
\[
 i(M_0-jM_1/b^2)w^{j+2}-i M_0 w^j\bar w^2,\quad
 M_0=3d_0 p+3 E_0(p''+p/4)/b^2,\quad
 M_1=2E_0'p'+(E_0''+2(j+3)(\alpha')^2)p .
\]
Invert each monomial \(w^l\bar w^k\) as \(w^{l+1}\bar w^{k+1}/[4(l+1)(k+1)]\), which commutes with the mirror, and use the negative sign from the equation. The real-axis coefficient after taking imaginary part is
\[
             -\frac{M_0-jM_1/b^2}{4(j+3)}+\frac{M_0}{12(j+1)} .
\]
Adding \(j\mu p\) and multiplying by \(4b^2(j+1)(j+3)/j\) gives (DG1). This verification uses the actual buried arm only. No angular independence or assumed one-sided analytic expansion has been used.

In the finite-dimensional real span of all the local fields under consideration, filter by vanishing of the transverse coefficients below degree \(j\) along the entire circle. The intersection of the decreasing sequence is zero by DG2, so the filtration eventually reaches zero. Each successive quotient injects by the leading term into \(\mathcal N_j\) at degrees \(2\bmod4\), with other quotients zero. Therefore this full local span has dimension at most \(N_*\).

## DG4. Independence even for opposite directions and different completions

All local exterior sectors are incident to one common unbounded open fluid for this finite collection. Indeed along \(x=0,\rho>b\) the ray to infinity is outside every material, since there is no other wall point on this plane and the materials are bounded. The sector joins this diagonal and the whole common exterior of a sufficiently large ball. The same assertion with \(G_{A_i}\) in place of \(G_{D_i}\) applies to a fluid patch adjacent to the common negative physical arm, since one can join that patch to the positive diagonal in a small common local half-chart.

Suppose a real relation among the phases holds on the common reentrant sector. Write it as \(\Re\sum_i c_i Y_i=0\) for complex constants \(c_i\). It continues by the real Helmholtz equation on the indicated common component. At infinity put
\[
             P(X)=\sum_i c_i e^{i d_i\cdot X},\qquad
                S=\sum_i c_i(Y_i-e^{i d_i\cdot X}).
\]
Then \(\Re P=O(|X|^{-1})\) globally at large radius, so \(\Re P\equiv0\) by averaging its squared modulus over growing balls. Indeed combine equal frequencies in this finite sum first, including the opposite directions introduced by the real part. Every mixed oscillatory exponential with a nonzero frequency has mean tending to zero by scaling the ball and integrating in that direction. Thus any surviving coefficient would give strictly positive limiting mean square.

It follows that \(\Re S=0\) in the exterior of a large ball. An outgoing field with purely imaginary values there has zero imaginary flux on each such sphere, so its FF4 far amplitude vanishes by the radiation law, and \(S=0\) there by Rellich. Therefore \(\sum c_i Y_i=P\) on the common component by continuation. The shared buried patch has zero values for every \(Y_i\) and is adjacent to this component. Hence \(P\) vanishes on that patch. All \(d_i\) lie in the mirror plane, so \(P\) is independent of \(x\). The projection of the patch onto \((y,z)\) has interior, since the buried normal has nonzero \(x\) component at and near the transverse circular seam. Thus the entire plane sum vanishes identically. For distinct directions all \(c_i=0\), again by growing-ball means. This proves real independence of the \(2m\) phases, including the case of opposite directions with potentially different remote completions. Combined with DG3 it proves (DG2).

If the direction is the same for two completions, the same argument gives \(c_1+c_2=0\) and either both coefficients zero or equality of the two complete far fields. In the latter case the two physical materials \(A_1,A_2\) have a shared open wall patch with identical fluid side incident to the unbounded common exterior, as explained above. They must coincide. We recall the propagation proof here.

Start with the relatively open set of points of the first wall at which the two walls and sides agree locally and the fluid half-chart belongs to the unbounded common component. At a limit point both walls are present and their normals coincide. In a small common graph cylinder write the surfaces as \(x_3=f_1(s),f_2(s)\) with fluid above. The region above the maximum is connected to the unbounded common component through the approaching agreement patches. If there are differences arbitrarily near the point, there is a sequence of open difference sets with, for instance, \(f_2>f_1\) accumulating there, or the reversed ordering. In the first case the actual \(U_{A_1}\) vanishes on the upper graph there by agreement from the common fluid and the physical zero trace of the second field. Write \(U_{A_1}=(x_3-f_1(s))B(s,x_3)\) by vertical integration on its fluid side. On those open sets \(B(s,f_2(s))=0\). At the limit point every derivative of \(f_1-f_2\) is zero by approach from the open agreement set. Thus every derivative of \(B(s,f_1(s))\) is zero there by the chain rule and continuity up to the boundary from the difference sets. The reversed ordering gives the analogous conclusion for the other material.

Together with the zero trace the result forces all field jets zero at that smooth wall point by the noncharacteristic equation, impossible for a nontrivial incident field. The required finite-order argument on a single smooth half-chart follows also from DG2 using physical normal coordinates, with the sphere sector a hemisphere, no second side and the coefficient already orthogonal to the boundary there. This proves local agreement at the limit point with its incident fluid, hence relative closedness. Connectedness of the full first wall gives inclusion of that whole wall. The same propagation with indices reversed gives equality, and the bounded material sides agree. We have proved that distinct completions for the same direction give four independent real local fields. This proves the second assertion following (DG2).

Finally a cyclic symmetry of the actual buried germ gives, by rotation covariance of the true problem and commutation of rotations about \(x\) with \(M\), all the rotated completions with their distinct rotated directions. The local fluid is shared even when the full materials have no symmetry. Each incident coefficient remains exactly one under these origin-centered rotations. This proves the asserted cyclic test.

## DG5. A smooth nonrotational buried germ passing the two-dimensional count exactly

For any \(b\ge1\) take
\[
      \alpha=0,\quad \gamma=\frac1{3b^2},\quad h_4=0,\quad
        V=\frac14+4b^2,\quad h_5=\frac{V-1}{360 b^4}.
\]
On the negative arm in a full collar prescribe for example
\[
         H(u,\theta)=\gamma u^3+h_5u^5
                   +u^6\left(\cos(2\theta)+e^{-1/u^2}\sin(2\theta)\right)
                   \qquad(u<0).
\]
This is a smooth germ, invariant under the half-turn about \(x\), with genuine azimuthal dependence. It has no jointly real analytic continuation through the circle by the nonzero flat term. In (DG1), \(d_0=\gamma,\ E_0=1/(12b^2),\ \mu=h_5\). Indeed \(C=0,\ c_4=0\), and \(\Re Z_c(s)=s\) to the order used for the discrepancy. Division by \(2E_0\) gives the constant-coefficient equation
\[
                -p''-V p+\lambda_j \frac{V-1}{15}\,p=0 .
\]
At \(j=2\) this is \(-p''-p=0\), with real dimension two. At every \(j\ge6\) under consideration the coefficient of \(p\) is strictly positive, since \(\lambda_j\ge63\) and \(V\ge17/4\). Integration against \(p\) gives no nonzero solution. Thus \(N_*=2\). The two-dimensional test of (PC3) alone gives no contradiction. The new test requires at least four dimensions and strictly excludes every completion, irrespective of the unknown positive arm and all remote portions.

Here is an explicit way to realize the prescribed starting germ on actual legal walls. First use the same displayed formula on both sides of zero, extending the flat term by zero at the origin. Put
\[
 x=(u-H)/\sqrt2,\qquad \rho=b+(u+H)/\sqrt2,\qquad
 v=x/\sqrt{x^2+\rho^2},\qquad L(v,\theta)=\log(\sqrt{x^2+\rho^2}/b).
\]
At the seam \(\partial_u v=1/(\sqrt2 b)>0\), hence these define a smooth \(L\) for small \(|v|\), with \(L(0,\theta)=0,\ \partial_v L(0,\theta)=1\). Choose a small \(\delta>0\) so that \(v L(v,\theta)>0\) for \(0<|v|\le2\delta\). For an even smooth cutoff \(\xi\) equal to one on \(|v|\le\delta\) and zero on \(|v|\ge2\delta\), take the radial material with
\[
 \log(R(\omega)/b)=
       \xi(v)L(v,\theta)+(1-\xi(v))
                         \big(v+v^6\omega_y/4\big),\qquad v=\omega_x .
\]
Take \(0\le\xi\le1\), extending the first term by zero off its collar. The last angular term breaks the half-turn symmetry away from the collar and is smooth at the poles. For \(v>0\) we have \(R(\omega)>R(M\omega)\), since the \(v^6\omega_y\) contribution cancels in the difference and both other comparisons are strict. The material is the bounded radial interior including the origin, with smooth embedded full wall, connected interior and exterior. The chamber on the negative side is the interval between the smaller and larger radii over the open negative hemisphere, connected with positive volume, and the common exterior is the connected exterior of the maximum radial graph. The only seam is the indicated orthogonal circle by the derivative at zero. Thus this is an actual physical starting geometry. More generally the exclusion uses only the stated negative germ. The use of other fifth-order coefficients in this example is deliberate. In the suggested degenerate five-jet of CR the first periodic space is infinite-dimensional, so (DG2) alone does not exclude that case.
