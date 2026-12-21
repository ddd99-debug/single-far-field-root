# Detecting the true \(2/3\) coefficient for entire classes of buried arms

Author proof for CR VI. Use F1–F3 of the reentrant-edge calculation. The model incident is \(e^{iz}\) and the mirror reverses \(x\). All conclusions concern the smooth physical materials in the one-room model, even though the detection uses the actual exterior solution of their Lipschitz intersection \(D\). Neither physical material is assumed rotational or analytic.

## JI1. Results

1. Fix any admissible buried-arm geometry, hence \(D\). Allow arbitrary positive dilations of the buried geometry and arbitrary admissible exposed continuations after dilation. At all but a discrete set of scales there is no matching continuation. The exceptional set has no accumulation at zero and is finite in every bounded interval of scales. This makes no assertion of the existence of even one exceptional matching scale.
2. Suppose \(D\) is invariant under rotations about the \(x\)-axis and has a circular seam of positive radius in the plane \(x=0\). At **every** scale there is no matching exposed continuation. In fact all sufficiently large positive angular orders of the genuine incident field give a nonzero \(2/3\) coefficient after projection. The negative conclusion persists on an open neighborhood of each such buried geometry in the smooth geometry class, including nonrotational perturbations. No compactness prior on the exposed continuations is needed.
3. For the radial family in Section IV of CR with \(f\) replaced by \(\epsilon f\), fix any \(b>0\), including the suggested Bessel scale. Except at a discrete subset of real \(\epsilon\) the corresponding buried arm admits no matching exposed continuation. This includes every sufficiently small \(|\epsilon|\), with the threshold depending on \(b\). On a bounded \(\epsilon\)-interval only finitely many values are left undetermined by this test. We do not infer the status of a specified nonzero parameter from genericity.

The first assertion changes the geometric size at the original frequency. A frequency variable is used below to analyze the rescaled fixed domain. The angular projections in the second assertion use only the given pure incident plane.

## JI2. Positivity and the first coefficient

Take the \(3\pi/2\) exterior coordinates of F1 and \(\nu=2/3\). Let \(U\) be a real positive solution near the closed seam, of local finite energy and zero trace on both buried sides, satisfying
\[
                     -\Delta U + c(X)U=0
\]
in the exterior tube, with bounded nonnegative \(c\). The expansion (F1) for an angularly averaged field uses only the bounded zeroth order term in the local calculation F2, so applies unchanged to this equation, with the appropriate mass factor. Then the coefficient with the constant test \(1\) is strictly positive.

To prove this, take \(\nu<\beta<\gamma<1\). Inside the angular interval \((0,\alpha)\) choose a concentric smaller interval \((a,a+L)\) of length \(\pi/\beta<L<\alpha=3\pi/2\). Define
\[
       F(v)=\frac1{\beta^2}
              \left(1-\frac{\cos(\beta(v-L/2))}{\cos(\beta L/2)}\right),
                        \qquad 0\le v\le L.
\]
Since \(\pi<\beta L<2\pi\), this function vanishes at its endpoints, is positive inside and satisfies \(F''+\beta^2 F=1\). Put \(w=r^\beta F(\varphi-a)\) in this smaller sector. In physical coordinates
\[
              \Delta w=r^{\beta-2}+O(r^{\beta-1})
\]
uniformly in the entire angular interval, including its endpoints. Indeed the flat transverse Laplacian gives the displayed leading term. The transverse Cartesian second derivatives cost \(O(r^{\beta-2})\), multiplied by \(O(r)\) in the change from the flat principal part. The bounded first-derivative coefficients cost \(O(r^{\beta-1})\). The function is independent of \(\theta\). Hence \((-\Delta+c)w\le0\) for small \(r\), and \(w\) is in the local energy space since \(\beta>0\).

On the outer section of this smaller tube, \(U\) has a positive minimum by interior positivity and compactness, so \(U\ge c_0 w\) there for some \(c_0>0\). On the two new angular sides \(U\ge0=w\). The comparison holds throughout by testing the difference with the negative part of \(U-c_0 w\). The smaller sector tube is Lipschitz and the edge has zero surface measure, so that negative part has zero boundary trace. The inequality initially on compact interior tests extends to the zero-trace space by density, or by the weak form with the nonpositive locally integrable source \(O(r^{\beta-2})\) and angular Poincaré. This gives a positive lower bound \(c_1 e^{-\beta t}\) for the constant projection on any closed angular subinterval in the smaller open sector. By (F1) on consecutive unit strips its first coefficient cannot vanish since \(\beta<\gamma\), and cannot be negative since \(U\) is positive.

## JI3. Analytic dependence on scale

Let \(Y_k\) solve the true exterior Dirichlet problem on the fixed \(D\) at frequency \(k>0\) with incident \(e^{ikz}\). At \(k=0\) take the harmonic potential with zero wall value tending to one at infinity. The map \(k\mapsto Y_k\) in the local energy space up to the wall is analytic about each real \(k\ge0\). We recall a verification also covering the zero endpoint.

Truncate at a sphere of radius \(R\) containing \(\overline D\) strictly inside. The outgoing Dirichlet-to-Neumann eigenvalue on degree \(\ell\) is \(k(h_\ell^{(1)})'(kR)/h_\ell^{(1)}(kR)\). To see the analytic behavior, the outgoing radial solution up to a nonzero constant factor is
\[
 h_\ell^{(1)}(z)=\mathrm{const}_\ell\,
      z^{-\ell-1}e^{iz}P_\ell(z),\qquad
 P_\ell(z)=\sum_{j=0}^\ell
       \frac{(-2iz)^j}{j!}
         \prod_{s=0}^{j-1}\frac{\ell-s}{2\ell-s}.
\]
The empty product is one. This formula follows by substitution into \(h''+2h'/z+(1-\ell(\ell+1)/z^2)h=0\), with a terminating polynomial and a nonzero outgoing coefficient at infinity. For real positive \(z\) the radial solution cannot vanish since the Wronskian of it and its conjugate, multiplied by \(z^2\), is constant and nonzero by the outgoing asymptotics. Also \(P_\ell(0)=1\). Since each factor is at most \(1/2\), these polynomials converge locally uniformly to \(e^{-iz}\) by termwise convergence and the exponential series. Their derivatives converge as well. On some complex neighborhood of any fixed real \(k\ge0\) all \(P_\ell(kR)\) are uniformly bounded away from zero, using also the finitely many initial orders. The eigenvalues
\[
       -(\ell+1)/R+ik+k P_\ell'(kR)/P_\ell(kR)
\]
thus define an analytic operator \(H^{1/2}\to H^{-1/2}\) there, by the uniform bounds after division by \(1+\ell\) and Cauchy estimates. At zero this is exactly the decaying harmonic exterior map.

The truncated volume and boundary forms are now analytic, including the incident functional \(\partial_r p_k-\Lambda_k p_k\) for \(p_k=e^{ikz}\) with the outer sphere map \(\Lambda_k\). At \(k=0\) the left form has gradient energy plus the positive sphere term with weights \((\ell+1)/R\), coercive by Poincaré with a boundary term. For \(k>0\) the usual Lipschitz exterior inverse applies. Analytic inversion by the Neumann series at each point proves the assertion. The constant projection \(a_1(Y_k)\) is likewise analytic. In F2 use mass coefficient \(k^2 b_0\) and the fixed coordinate map. The projected right sides are analytic in the indicated weighted norms by (F2), the cylinder inverse is fixed, and the leading coefficient is read by a fixed linear observation on a unit strip.

The harmonic potential is strictly positive in the connected exterior by the maximum principle and its limit one. For example take a large sphere where its value is positive and use its negative part as test in the truncated domain, followed by the strong interior principle. Consequently \(a_1(Y_0)>0\) by JI2. The analytic function \(a_1(Y_k)\) can have only isolated real zeros, finitely many on each compact interval including zero. Scaling space by \(k\) takes this solution at frequency \(k>0\) to the unit-frequency solution on \(kD\), with incident \(e^{iz}\) and the same outgoing convention. Under dilation the first coefficient is multiplied by \(k^{1-\nu}\), from arclength and \(r\) scaling. Its vanishing is unchanged. This proves the first assertion by F3.

## JI4. High angular orders of the one physical plane for a rotational intersection

Suppose now \(D\) is rotational as in JI1. Write \(z+iy=\rho e^{i\vartheta}\). At unit frequency the plane \(e^{iz}=e^{i\rho\cos\vartheta}\) has coefficient \(i^m J_m(\rho)\) at \(e^{im\vartheta}\) for \(m\ge0\), by expanding the two exponentials in \(e^{\pm i\vartheta}\). Let
\[
          u_m(x,\rho)=\frac{i^{-m}}{2\pi}\int_0^{2\pi}
                    Y(x,\rho,\vartheta)e^{-im\vartheta}\,d\vartheta,
      \qquad
          V_m=e^{im\vartheta}\big(u_m-J_m(\rho)\big).
\]
Rotations commute with the true exterior Dirichlet problem on \(D\). Thus \(V_m\) is the outgoing scattered projection with boundary value \(-e^{im\vartheta}J_m(\rho)\), and \(u_m e^{im\vartheta}\) has zero boundary value. These identities are projections of the prescribed physical solution, with all other modes still present.

We claim that on a sufficiently large fixed sphere \(|X|=R\), for all sufficiently large positive \(m\),
\[
            \Re u_m(x,\rho)>0\qquad(\rho>0).                          \tag{JI1}
\]
A uniform angular bound is needed even arbitrarily close to the two poles. Choose \(R_0>1\) enclosing \(\overline D\) in a smaller concentric ball and leaving room for smooth radial cutoffs. The Bessel series
\[
          J_m(\rho)=\frac{(\rho/2)^m}{m!}
               \sum_{j\ge0}\frac{(-\rho^2/4)^j m!}{j!(m+j)!}
\]
shows that \(J_m e^{im\vartheta}\) has \(H^1\) norm at most \(K L_0^m/m!\) on the ball of radius \(R_0\), for fixed \(K,L_0\). The leading product is \((z+iy)^m/(2^m m!)\), the remaining series and its first Cartesian derivatives are uniformly bounded there, and a polynomial factor in \(m\) is absorbed by increasing \(L_0\). The fixed truncated exterior inverse, using this smooth incident lift on the wall, gives the same bound for \(V_m\) in \(H^1\) on the exterior portion of that ball.

Take a smooth radial function \(\zeta\) vanishing on a smaller ball containing \(\overline D\), equal to one before reaching \(R_0\), with transition inside the ball of radius \(R_0\). Extend \(\zeta V_m\) by zero. Its free outgoing source
\[
              f_m=(-\Delta-1)(\zeta V_m)
                       =-2\nabla\zeta\cdot\nabla V_m-(\Delta\zeta)V_m
\]
is supported there and has \(L^1\) norm at most \(K L_0^m/m!\). It has pure order \(m\). By the outgoing free representation \(V_m(X)\) on large spheres is the integral of \(e^{i|X-X'|}/(4\pi |X-X'|)\) against this source. This follows by convolution and uniqueness of a homogeneous entire outgoing solution. The cutoff is only a device for estimating the existing physical projection.

On \(|X|=R\) put \(\lambda=\rho/R\), \(c=x/R\). For a source point \(X'\) write the primed cylindrical variables analogously. The squared distance is
\[
     R^2-2R c x'+|X'|^2
                 -2R\rho'\lambda\cos(\vartheta-\vartheta').
\]
For \(R\ge16R_0\) the kernel as a function of \(w=\lambda\cos(\vartheta-\vartheta')\) is holomorphic for \(|w|\le R/(8R_0)\) with bound \(K_R\) independent of the real \(c\in[-1,1]\) and source point. Indeed the squared distance there lies in a disk about \(R^2\) of radius less than \(R^2/2\), permitting the physical square root branch. Cauchy's coefficient estimate bounds the degree \(j\) coefficient by \(K_R(8R_0/R)^j\). Powers \(\cos^j(\vartheta-\vartheta')\) for \(j<m\) vanish on integration against the order \(m\) source. The remaining geometric sum gives
\[
              |V_m(X)|\le K_R \frac{L_0^m}{m!}
                            \left(\frac{8R_0}{R}\right)^m\lambda^m .
\]
On this fixed sphere the above Bessel series has sum after the leading factor within \(e^{R^2/(4(m+1))}-1\) of one. Thus for large \(m\),
\[
            J_m(\rho)\ge\frac12\,\frac{(R\lambda/2)^m}{m!}.
\]
Choose \(R\) large with \(16 R_0 L_0/R^2<1\), then \(m\) large for this \(R\). The ratio of the scattered bound to the last positive bound tends to zero uniformly for \(\lambda>0\), proving (JI1).

## JI5. Interior positivity and the fractional coefficient

Take \(m>R\) satisfying (JI1). Write \(v=\Re u_m\), regarded as a real rotationally invariant function. In the bounded exterior portion \(\Omega=G_D\cap B_R\), off the axis,
\[
                        -\Delta v+(m^2/\rho^2-1)v=0 .                  \tag{JI2}
\]
It has zero trace on the buried wall and nonnegative trace on the sphere. It is nonnegative throughout this bounded exterior portion. Here are details for the axis. The energy of \(u_m e^{im\vartheta}\) implies \(v\in H^1\) off the axis with \(\nabla v\) and \(v/\rho\) square integrable there. The same bounds hold for the negative part \(v_-\), absolutely continuous under truncation in the Sobolev sense. Cut off \(v_-\) at \(\rho<\delta\) by a smooth radial factor vanishing there and equal to one for \(\rho>2\delta\), with derivative bounded by \(K/\delta\). The cutoff converges in gradient and potential norms since the derivative error is bounded by \(K\|v/\rho\|_{L^2(\rho<2\delta)}\to0\). Its wall and sphere traces vanish. Testing (JI2) with the cutoff negative part and passing to the limit gives zero integral of
\[
                     |\nabla v_-|^2+(m^2/\rho^2-1)|v_-|^2 .
\]
The positive potential forces \(v_-=0\).

The domain \(\Omega\) is connected since \(D\) lies strictly inside a smaller ball and \(G_D\) is connected. Any path excursion beyond the sphere may be replaced by one in the surrounding obstacle-free annulus. Removing the axis preserves path connectedness, as polygonal paths in the open set can be perturbed to avoid a line in dimension three. The strong maximum principle in balls away from the axis and (JI1) give \(v>0\) throughout \(\Omega\) off the axis.

Near the seam \(\rho=b>0\), (JI2) has a bounded positive potential for this fixed \(m\), so JI2's barrier applies to \(v\). Its constant seam test gives a strictly positive coefficient. Choose the distance coordinates of F1 from rotational mirror-related continuations of the buried curves. They can be chosen locally by smooth extension of the meridian across the seam and rotation. The variables \(r,\varphi\) then depend only on \(x,\rho\), and the seam arclength is \(\theta=b\vartheta\) modulo one full turn. The constant projection of \(v\) in (F1) is exactly the real part of the projection of \(Y\) with test \(\psi(\theta)=i^{-m} e^{-im\theta/b}\). Uniqueness of the coefficient gives
\[
                        \Re a_\psi(Y)>0 .
\]
By F2 the use of these rotational coordinates does not constrain any physical exposed continuation. The argument applies at every size of the rotational intersection, choosing \(R,m\) after the size is fixed. F3 gives the all-scale exclusion and continuity gives its stated stability under small smooth perturbations of the buried geometry. This argument uses neither rotation of the whole physical obstacle nor extension of the physical wall across an unproved analytic neighborhood.

## JI6. A nonrotational one-parameter test on the proposed radial geometry

Let \(v=\omega_x\), \(f(\omega)=(\omega_y+2\omega_z+\omega_y\omega_z)/10\). Take the physical radial graph
\[
 R_\epsilon(\omega)=b\exp\left[
       \frac{P_5(v)}{1+(2v)^6}+\frac{v^7}{2}+\epsilon v^6 f(\omega)\right],
\quad
 P_5(v)=v+v^2+\frac{11}6v^3+\frac{95}{24}v^4+
                  \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5 .
\]
The material is the open radial interior, including the origin. This is a positive analytic graph on the sphere for each finite \(b>0,\epsilon\in\mathbb R\). The star-shaped material, its full boundary and its exterior are connected, and the wall is embedded and one-sided. The last term is mirror-even. For \(v>0\) the log radius difference with the mirror equals
\[
     \frac{2(v+11v^3/6+(b^2/15+1189/120)v^5)}{1+(2v)^6}+v^7>0 .
\]
The common seam is exactly \(x=0,\rho=b\). There \(R=b\) and \(\partial_v R=b\), independent of angle, so the two meridian tangents in \((x,\rho)\) are proportional to \((1,1)\) and \((1,-1)\), giving the required right angle. On each ray in \(x<0\) the interval between the smaller physical graph and the larger mirror graph forms the chamber, connected over the open hemisphere, with strictly positive volume. The common exterior is the exterior of the maximum radius, connected, and the intersection is the minimum radius. This verifies the one-room partition and the smooth joining of the actual physical wall. The common seam derivatives through order five are those of the proposed logarithmic polynomial regardless of \(\epsilon\). No spectral claim for this material is needed.

At \(\epsilon=0\) the intersection is rotational, so JI5 gives a fixed smooth seam test with \(a_\psi(Y_0)\ne0\), where the subscript here labels \(\epsilon\), not frequency. In this example the coefficient of that test depends real analytically on \(\epsilon\) through the entire real line. We give details because mere continuity would only prove an unspecified neighborhood of zero.

Near any fixed parameter the radial map scaling by \(\exp(\Delta\epsilon\,v^6 f(\omega))\) takes the old pair of faces to the new ones, hence takes the intersection to the new intersection. Cut it off smoothly in radius near the origin and outside a fixed large ball, keeping the displayed map on a neighborhood of both full walls. For instance use a fixed radial cutoff in the exponent, which gives a diffeomorphism for small parameter change by the \(C^1\) bound. It commutes with reflection, fixes the seam and has identity differential along the seam. In particular this ambient identification depends analytically on the parameter in every fixed smooth norm. The true total pulled back to the original truncated \(G_D\) depends analytically in the energy norm by the same form-inversion proof as F5, with no approximation in the scatterer. Use the original edge coordinates in this fixed chart. Since the differential of the radial identification on the seam is the identity, the new cylinder coefficients in F2 still have the form \(A_0=\mathrm{Id}+O(r)\), \(b_0=1+O(r)\), now analytic in the parameter even in the norms of \((A_0-\mathrm{Id})/r,(b_0-1)/r\). Indeed their values at the edge are fixed and the smooth Cartesian derivatives depend analytically in bounded norms. The weighted data in (F2) are therefore analytic, as are the solution of the fixed cylinder inversion and the leading projection. The resulting leading coefficient equals the one in current signed-distance coordinates. As in F2, the transverse logarithmic and angular differences are \(O(r)\) with first derivatives of the same order. If the nearest-point seam coordinate changes, the shift along the seam is \(O(r^2)\) with bounded scaled first derivatives because the ambient map fixes the seam with identity differential there. Its contribution to the strip comparison is bounded by \(K e^{-t}\|r\partial_\theta U\|_2\) on enlarged strips by the same interpolation of maps. This preserves the leading term.

The selected coefficient is thus an analytic function of the parameter, nonzero at zero. Its real zeros are discrete and finite in any bounded interval. This proves JI1's third assertion, testing **all** legal exposed continuations of each nonexceptional buried arm. For small nonzero \(\epsilon\) the buried graph itself is nonrotational about the \(x\)-axis, since \(f\) varies with azimuth at fixed \(v\in(-1,0)\). At fixed nonexceptional parameters the result remains an exclusion under sufficiently small smooth buried perturbations by F1, independent of any exposed variation. It does not locate the possible isolated zeros or infer nonvanishing at \(\epsilon=1\) from the parameter argument.
