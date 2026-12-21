# Exact pressure jets and actual trace jets at interior sites on the same all-order approximation

## UF1. Statement

Use the physical geometry, the complete doublet and the simultaneous all-order pressure approximation of U. Write \(J(x,y,z)=(x,-y,z)\) and \(M(x,y,z)=(-x,y,z)\). Use the limit exposed face \(\Sigma\) from U2 and the actual faces \(\Sigma_j\) with the smooth convergent identifications in U. The identifications can and will be \(J\)-equivariant. Take the common direction of differentiation into the unbounded exterior \(E_j\). Write
\[
       \chi_j=U_{A_j}|_{\Sigma_j},\qquad
       R_j=q_j-\partial_\nu(v_{1j}+i v_{2j}),\qquad
       \Delta F_j=F_{A_j}-F_{MA_j}.
\]
Thus \(R_j\) is the negative of the complex form of (U.1) for the basis actually chosen on the actual chamber. Use the same single coefficient-one plane throughout.

In addition to U one can prescribe the following countable lists. At the \(j\)-th member the conditions for the first \(j\) entries of **every** list below hold exactly.

* At any specified sites of the open \(\Sigma\), the full tangential jets through any prescribed finite orders of **both** \(R_j\) and \(\chi_j\) vanish. Sites and orders can vary along the list. In particular every running finite sublist may use the same sites for the two tests.
* For distributions \(\ell\) on \(S^2\), \(\ell(\Delta F_j)=0\). For smooth compactly supported functions \(b\) on the open face, the pairing with the pullback of \(\chi_j\), using \(b\,dS\) on the reference face, is zero.
* For smooth seam tests \(\psi\), the first projected reentrant coefficient \(a_\psi(Y_j)\) of the true total of \(A_j\cap MA_j\), defined in YP1, is zero.

The prescribed jets are at the transported sites in the actual open face. Vanishing through a finite order is independent of the choice of smooth local coordinates. The countable lists may be dense, with orders tending to infinity. The conclusions of UC and the arbitrarily large distortion threshold in BF can be kept on these same members. In particular no finite member so selected has identically zero \(R_j\), \(\chi_j\) or \(\Delta F_j\). The results concern finite lists increasing along distinct members. They give no solution with all these equations on one geometry.

We prove the assertion using the simultaneous construction U, the finite-parameter port argument Z7, the transmission and reentrant identities YP and FO, and a local independence argument for the two kinds of point observations. For clarity, we give the parameter and varying-domain arguments as well as the latter independence calculation.

## UF2. Continuous finite-parameter approximation in U

Fix a closed Euclidean parameter ball and an affine family \(H(c)\) in \(C^\infty_c(\Sigma;\mathbb C)\) of \(J\)-even data with common compact support, taking real affine dependence on the parameters. Choose a small number \(\epsilon>0\). We need a continuous family through the all-order endpoint of U with
\[
                    R_j(c)=\epsilon H(c)+o(\epsilon)               \tag{UF1}
\]
on the reference charts. At a fixed list stage we may take \(\epsilon\downarrow0\) and require this in any fixed \(C^s\) norm, and even successively increasing finite norms. All the convergence statements for geometries, modes, exterior data and gaps in U are required uniformly in the parameter. The real components of the affine target are approximated together. The parameter here changes actual shapes.

We verify this variant. Freeze the U2 solution of the preliminary selection once. In particular the Brouwer choices of the preliminary cells and the low-order normalization in U2 are made before the present parameters exist. In U4 choose \(a\) small so the support of \(H\) is outside \(r\le 4a\). Replace the remote target \(h\) of that proof by
\[
                     h(c)=h-\epsilon H(c),
\]
with \(h\) the same interpolation from the local comparison pressure to \(q\). For prescribed finite \(s\) the difference \(h-q\) can be made smaller than any given fraction of \(\epsilon\) in \(C^s\), by the flat discrepancy of the preliminary pair. In (U.3) use the constant pair \((w,h)\) and the finitely many parameter coefficients with first entry zero. Each latter coefficient is compatible since its second entry vanishes near \(V_a\). The dual argument (U.4) thus gives uniform approximation of this affine family by affine combinations of smooth input data. Average with \(J\) to preserve parity. All accuracies at this stage may be chosen arbitrarily small after fixing \(a,s,\epsilon\).

Use the common positive kernel offset of Z7 in the three-direction representation of U5. The real and imaginary parts together form the two-dimensional real vector to be represented in each upper disk, with identical reflected weights. On a compact disk containing the inputs the offset can be a common positive bump, strictly positive on those supports. In the finite quadrature use only sites where the weights are strictly positive for every \(c\), discarding any zero outer sites of the cutoff and taking the approximation sufficiently fine. The bounds and continuity on this fixed parameter ball now give a common layout and window multipliers in compact positive intervals, the same for reflected pairs. The norm of approximation in U5–U6 is \(L^2(V_a)\times C^s(K_a)\). The kernel continuity and the normalized limits in (U.6) are in that norm, so the argument over finitely many parameter coefficients in Z7 still applies. The port sizes, small windows, removal of screens, joining web and smooth roundings can all be chosen uniformly. Indeed at each fixed layout the windows and their mirrored partners vary by the protected radial maps of Z7. At the subsequent smaller scales take any parameter subsequence converging in the ball. Identification by the preceding maps reduces the compact-interior and weak-limit argument of U6 to that same limit. The fixed-collar homogeneous estimates give convergence in the required remote norms. The three-control retuning uses the uniformly invertible even block and the full gap of U6. Projection of the reference modes and positive mass Gram normalization give continuous frames. Thus the common \(\alpha\) may be chosen independent of \(c\), with continuous actual solutions of (U.7) as accurate as required.

For the corrections through U10 we specify why no discontinuous choices of solutions are needed. In U7 the border tests can be fixed on the reservoir, and the moments of the initial frames depend continuously on \(c\). The inverse bounds, the small contraction for the three end controls and the local estimates (U.9)–(U.10) are uniform as proved there. In particular the fixed target set for the remote pressures is now bounded at this fixed \(a,s,\epsilon\) and the initial seam data are all arbitrarily close to the same U2 data. All bounds of U8 and the fixed finite-grade corrections of U9 use the same supports and uniform constants. The Fourier truncations and the moment and jet tables act continuously. The low pivots of J and M1 are in the same strict neighborhoods, and U2 supplies the common choices of L3 through the required fixed grade by taking the initial accuracy high enough. The finite principal solves and the truncated iterations of M3 are continuous operations there. In particular they use the explicit endpoint, primitive and real linear inverse formulas on the invertible sets. Their residual and correction bounds are uniform with a common initial angular index and ensuing sequence of indices. The limits are continuous by uniform summability in each prescribed norm. This yields (U.12) continuously with the remote targets changed as indicated. Shrink the allowed comparison errors in U9 to an arbitrarily small fraction of \(\epsilon\). The exterior pressure after pullback converges to the fixed reference pressure, and the comparison in U9 is on the whole closed face with the same derivatives because the near and remote portions overlap.

At U10 a **fixed finite family** has already been selected, meaning a continuous compact family at fixed positive geometric scales. One may take common finite chart and inverse bounds over this family. The replacement of the rotational starting surface is independent of the parameter. The scalar approximations of V4 by truncation and Gaussian convolution on common collars are continuous, with uniform errors since their smooth inputs vary in compact sets. Cutoffs on the negative side are made at common scales. The same nonrotation witness can be inserted at the common unchanged tube position. The end corrections are on the buried side only. Choose the accuracy and the next finite-grade correction by the uniform estimates of V and M3, retaining the required strict errors in U9. For the complex neighborhoods in V3 the finitely many initial analytic formulas have common neighborhoods after the scales are fixed, since all real denominator margins are uniform and the real charts are in compact families.

For each further fixed grade the L3 tests at the current backgrounds need not be selected globally by one formula. The strong inequalities of the tests at a background persist on a neighborhood in the finite coefficient norms. Take a finite cover of the parameter ball by such neighborhoods with a smaller cover inside them and use a continuous partition of unity. Use the local solutions of the smooth **linear** control equation (N.2) at each parameter, averaged with this partition. They solve that same equation since the background is unchanged in the average. In subsequent principal right inverses use the identical procedure for the linear increments. Only controls for the same linearized equations at the same current background are averaged, before applying the updates. The fixed neighborhoods may be used throughout the grade by keeping the low-norm changes within their finitely many strict margins. The weights are constants in all space variables. They cost no angular derivatives, bandwidth or pressure accuracy. Bounds for the right inverses are obtained from the finitely many original bounds, since all the test formulas are continuous on those smaller neighborhoods. All earlier fixed pivots can also be kept by the summable tolerances in N5. Thus one may take common indices and a common stopping index in N3–N5, then use the uniform final finite iteration of M3. At each grade the new inputs are again continuous in every fixed smooth norm by uniform convergence. For the limit over grades, the allocations in \(C^{m-7}\), in the finitely required low-field norms, and in the indicated complex neighborhoods on compact positive charts can all be made common with summable bounds. This proves continuity of the actual smooth endpoint, without a smallness assumption uniform in grade.

These substitutions prove (UF1), using a diagonal decrease of all errors for the indicated \(\epsilon\) and approximation norms. For the added conclusions of BF and UC take the same extra precision in U10. In BF this is uniform for the fixed family at U9. Indeed if the threshold in (BF2) were to tend to zero along this compact parameter family, take a converging parameter subsequence. Compose with the nearby smooth reference identifications tending to identity, and apply (BF2) at the limiting reference with, for instance, twice the distortion bound. The departure patch is unchanged in U9. This gives a common strictly positive threshold. One may prescribe the distortion budget independently of the parameter, arbitrarily large after the fixed finite layout and normalization have been determined. In particular the final correction does not undo the error or observation tolerances from any of these choices.

## UF3. Transfer to the physical measurements

Use the trace space \(\mathcal V\) of FO2, restricted from now on to the \(J\)-even subspace. Thus a trace on the exposed side has an energy lift in the layer \(S\) of U4 with zero trace on the other walls. The norm is the infimum of the \(H^1\) lift norm. The convergent smooth collars, including their quadrant charts, give uniformly equivalent norms on the varying faces by the lift and cutoff arguments in YP2 and U11. Use \(g_1=\Re q,\ g_2=\Im q\) for the limiting exterior. Put
\[
 \mathcal V_0=\{f\in\mathcal V:\int_\Sigma f g_i=0,\ i=1,2\}.
\]
At the limit let \(T_0\) be the outgoing exterior conormal derivative on \(\Sigma\) for trace \(f\) on that face and zero on its mirror. The derivative points into the exterior. Let \(\Lambda_S\) be the room-outward derivative of the homogeneous solution in the layer with trace \(f\) and zero on the other walls. There is no eigenvalue one in \(S\) by U4. As in (FO3), \(f=K H\) is the unique trace in \(\mathcal V_0\) for which
\[
                 (\Lambda_S-T_0)f+\sum_i d_i g_i=H.               \tag{UF2}
\]
This is a bounded map \(\mathcal V'\to\mathcal V_0\) with bounded multipliers \(d_i\), onto \(\mathcal V_0\). Indeed the unrestricted inverse in FO2 commutes with \(J\) by uniqueness since all data and the two rows are even, and one can take \(H=(\Lambda_S-T_0)f\) for any prescribed even \(f\in\mathcal V_0\). Here and below the prime denotes the dual with complex bilinear action. Equivalently use conjugated tests when taking energies. Let \(\mathcal F f\) be the far field of the same outgoing solution minus its reflection under \(M\).

We need the following limits on the families in UF2 as \(\epsilon\to0\), uniformly in \(c\):
\[
 \Delta F_j/\epsilon-\mathcal F K H(c)\to0,\qquad
 \chi_j/\epsilon-KH(c)\to0.                                     \tag{UF3}
\]
Use any fixed finite number of sphere derivatives in the first limit. For the second, use weak convergence in the trace space after identification, and all prescribed fixed derivatives on compact subpatches of the **open** face, increasing the norm in (UF1) as needed.

Here are details including the extra differentiations. The two actual mode pressures \(p_{i,j}=\partial_\nu v_{ij}\) converge strongly in \(L^2\) to \(g_i\) and smoothly off the seam, by U and the exterior convergence. The scaled basis of (U.13) need not be orthonormal. The pressure span and the volume-orthogonal remainder in the complete eigenspace decomposition do not depend on orthonormality. Write \(v_\chi\) for the remainder of \(U_{A_j}|_{Q_j}\) after \(L^2\)-projection off the two modes. Then
\[
  \int_{\Sigma_j}\chi_j p_{i,j}=0,\qquad
      (\Lambda_{Q_j}-T_{0,j})\chi_j+\sum_i d_{i,j}p_{i,j}=R_j.       \tag{UF4}
\]
The notation for the maps is as in (FO2). By U11 the trace, room remainder and exterior correction are bounded in their energy norms by \(C\|R_j\|_2\). Testing against the two fixed transported smooth face functions of U11 gives the same bound for \(d_j\). Uniformity follows also by its contradiction proof along any sequence of parameters, using the uniform geometry and spectral convergence in UF2. The equation uses the true traces and hence the true outgoing field for each parameter.

Divide by \(\epsilon\) and take a converging subsequence of parameters. For the room remainder, subtract the transported lift from a fixed collar and extend the zero-boundary difference by zero. Weak energy limits are supported on the closures of \(S,\Omega\) by the volume convergence and strong volume compactness. The two sets are separated. The part on \(S\), after adding back the limiting lift, is precisely its Helmholtz solution with limiting trace by interior tests and the gap in \(S\). Pairing with fixed collar lifts gives the weak conormal convergence as in (FO5). For the exterior, the identifications and the outgoing inverse of U11 give convergence of the forms on traces and of the solution operators on a fixed truncation. Thus (UF4) gives (UF2) at the limit and determines the limiting trace and multipliers. Interior estimates at the enclosing sphere with the Green representation give the first limit of (UF3). These arguments apply along every parameter subsequence.

For open-face convergence on a smaller fixed patch, join the divided exterior correction to \(v_\chi/\epsilon\). The value jump is zero and the common-normal derivative jump is
\[
                        (R_j-\sum_i d_{i,j}p_{i,j})/\epsilon .
\]
The joined function is bounded in local energy. This jump is bounded in any required finite smooth norm by UF2 and the smooth open-face convergence of the mode pressures. Thus the common trace is precompact in the required fixed derivatives locally. For example, in a smooth normal chart on one side subtract a polynomial in the normal coordinate times a cutoff, with zero boundary value and prescribed jump of the normal derivative. Determine the higher normal coefficients recursively so the forcing under \(-\Delta-1\) of the polynomial vanishes through any prescribed finite degree at the interface. The normal second derivative has nonzero coefficient in the equation and all chart bounds are uniform in the required finite orders. The modified function has no jumps and a volume right hand side with uniformly bounded prescribed Sobolev norms on the whole smaller patch by zero extension. Interior estimates and embedding give the assertion for the trace. The same argument gives local continuity in fixed derivatives of the limiting trace under strong convergence of inputs in \(\mathcal V'\) and local smooth convergence of those inputs on the selected patches. This proves (UF3) including the asserted differentiations.

## UF4. Joint independence of pressure jets, trace jets and global observations

At a finite stage merge jets at repeated sites, take representatives of the \(J\) orbits and discard the odd derivatives in the reflected coordinate at any sites fixed by \(J\), using equivariant coordinates. These are all automatic dependencies among the jet coordinates of arbitrary even functions. Replace the compact face tests by their \(J\)-even parts and the sphere distributions by their parts even under \(J\), odd under \(M\). Delete complex linear dependencies among each list. The projected far field is exactly the original difference because the entire geometry has the stated symmetries. Write \(\mathcal B H\) for the joint vector of

* the prescribed point jets of \(H\) on the face,
* those of \(K H\), the compact moment tests of \(K H\), and the sphere tests of \(\mathcal F K H\).

Then
\[
      \mathcal B:C_c^\infty(\Sigma;\mathbb C)^{J}
                          \longrightarrow\mathbb C^q
                 \quad\text{is onto} .                          \tag{UF5}
\]
We prove this directly. Suppose a complex combination of the observations vanishes for every such \(H\). Test it on \(H=(\Lambda_S-T_0)f\) for an arbitrary \(J\)-even \(f\in\mathcal V_0\) smooth near all the sites. This is allowed. The distribution belongs to \(\mathcal V'\) and is smooth near those sites by the local Dirichlet estimates. It can be approximated strongly in \(\mathcal V'\) with equality on smaller neighborhoods of the sites by smooth compact data. Indeed such data are dense by the annihilator argument of FO2, also after averaging in \(J\). Split off the local smooth pieces by compact cutoffs and multiply approximations of the remainder by a cutoff zero on smaller neighborhoods, equal to one on the remainder support. Multiplication is bounded on the trace space by extending the cutoff into the collar. The convergence of the \(K\)-images then holds in the required local smooth norms by UF3. This proves the testing assertion, with \(K H=f\).

Fix one site \(P\). Use orthonormal tangent coordinates \(y\) centered there on the actual limit face, with reflection acting by a linear reflection on the chart if the site is fixed by \(J\). Take a test function \(\varphi\in C_c^\infty(\mathbb R^2)\), even in the reflected coordinate in this latter case. Use \(f_\tau(y)=\varphi(y/\tau)\) and its reflected copy if the orbit has two sites. Correct the two moments against \(g_i\) by subtracting fixed even bumps away from all sites with coefficients \(O(\tau^2)\). Such bumps exist by the two-phase independence on any open patch of UC2, averaging with \(J\). Thus \(f_\tau\in\mathcal V_0\). A lift at the same three-dimensional scale has norm \(O(\tau^{1/2})\), including the moment corrections.

For every fixed tangential derivative \(\partial^\beta\), we have
\[
 \lim_{\tau\downarrow0}\tau^{1+|\beta|}
       \partial^\beta((\Lambda_S-T_0)f_\tau)(P)
                    =2\,\partial^\beta |D_y|\varphi(0) .          \tag{UF6}
\]
Here \(|D_y|\) is the multiplier with symbol \(|\xi|\) on the tangent plane. To see this, both homogeneous solutions have local energy norm \(O(\sqrt\tau)\) on their sides, by the fixed layer and exterior inverses. In coordinates scaled by \(\tau\) about the site their gradients have bounded \(L^2\) norms and their values bounded \(L^6\) norms on the increasing half-neighborhoods, by the unscaled local Sobolev embedding and scaling. Local smooth compactness up to the flattened plane follows from the scaled Dirichlet estimates with fixed data \(\varphi\). The scaled equation tends to the Laplace equation. Either limiting half-space solution has finite gradient energy and belongs to \(L^6\). The Poisson extension, with Fourier transform \(e^{-s|\xi|}\hat\varphi(\xi)\) at inward distance \(s\), has these bounds and the required trace. Uniqueness follows by odd reflection of the difference and the mean-value bound for a harmonic \(L^6\) function on the full space. Thus the layer derivative into the exterior gives \(+|D_y|\) and the exterior derivative in that same direction gives \(-|D_y|\). This proves (UF6), since the chart metrics tend smoothly to the orthonormal ones. The contributions at sites off this orbit, measured there in any fixed derivatives, are \(O(\sqrt\tau)\) by local homogeneous estimates and vanishing boundary values there. The sphere and smooth integral observations are \(O(\sqrt\tau)\) by boundedness on \(\mathcal V\).

For the chosen site let \(m\) be the largest order of any remaining point test there, counting a pressure derivative of order \(k\) as \(k+1\) and a trace derivative of order \(k\) as \(k\). Multiply the relation by \(\tau^m\) and pass to the limit. The terms of this highest order give for every test \(\varphi\)
\[
                 2 P_{m-1}(D_y)|D_y|\varphi(0)
                                  +P_m(D_y)\varphi(0)=0
\]
for homogeneous polynomials of the indicated degrees, with the first polynomial absent if \(m=0\). In the reflection-fixed case the distributions are themselves even, so testing even functions suffices. Reflection \(y\mapsto-y\) gives opposite parities of the two terms. Both therefore vanish separately. The Fourier transform gives zero polynomials, since the symbol \(|\xi|\) is nonzero off zero. Repeat at the lower orders and at each orbit. This removes all point observations.

For the remaining compact moments and sphere rows the proof of (FO6) applies. In detail the even restriction loses no relation, by testing the even part of any trace in the unrestricted \(\mathcal V_0\). For an odd-in-\(M\) sphere distribution \(\ell\), Green's bilinear identity realizes the row as the conormal of \(2Z_\ell\) paired with \(f\), where \(Z_\ell\) is the superposition of exterior totals for \(e^{-i\omega\cdot X}\) tested by \(\ell_\omega\), with the FF4 convention. Smooth dependence on direction follows from the fixed exterior inverse. An annihilator on \(\mathcal V_0\) is a combination of \(g_1,g_2\). Outside the compact support of the moment functions, the corresponding difference of \(2Z_\ell\) and the combination of \(\Re Z,\Im Z\) has zero Cauchy data. It vanishes in the entire connected exterior. Parity under \(M\) separates the two sides, so \(Z_\ell=0\). Its incident entire plane superposition is outgoing and thus zero by the imaginary flux identity and Rellich. Fourier inversion of the compactly supported distribution on the sphere implies \(\ell=0\). Independence on the patch gives zero coefficients on \(g_i\), and then the moment combination is zero. This proves (UF5). The auxiliary directions were used only in this dual calculation.

## UF5. Reentrant coefficients on the varying collars

Use the first projected coefficient of YP1 with the signed-distance coordinates of its proof, using the true seam and actual pair of smooth walls at each parameter. The angle of the exterior of \(A_j\cap MA_j\) is \(3\pi/2\), with interface angles \(\pi/2,\pi\). The circle and its arclength coordinate are fixed. The charts and Jacobians converge smoothly on a fixed small collar by U. In these coordinates \(J\) reflects the seam parameter and preserves the two transverse distances. Replace the seam tests by their even parts and delete complex linear dependencies.

The estimate needed is
\[
   |a_\psi(Y_j)-\mathcal T_{\psi,j}(R_j)|\le C_\psi\|R_j\|_2,\quad
   \mathcal T_{\psi,j}(H)=\frac2\pi\int_{\Sigma_j}
             \zeta(r) r^{-2/3}\sin(2\varphi/3)\psi(\theta) H\,dS.  \tag{UF7}
\]
Here \(\theta\) denotes seam arclength and \(\zeta\) is a smooth cutoff equal to one near zero, supported inside the collar. For clarity, (YP5)–(YP6) use a fixed envelope but the constants here remain bounded. To see this replace the one-sided exterior solve in (UF4) by that with the trace on the face and its reflection on the other face. The total \(Y_j\) of the intersection has exactly this form in \(E_j\) after subtracting \(Z_j\). The two room restrictions are reflections. The energy and trace estimates of U11 apply verbatim with one half of the full exterior flux and energy terms in the pairing over \(\Sigma_j\), giving the bounds \(C\|R_j\|_2\) for the trace norm, exterior correction, projected-off room solution and multipliers. In fact the normalization argument uses only the nonnegative exterior flux, the real upper bound by the squared \(L^2\) trace norm, the uniform collar lift, spectral convergence and the full doublet. Each is unchanged with the reflected data, and the last coefficient bound follows by the same two test functions. The conormal pressures \(p_{i,j}\) are uniformly bounded even in \(C^0\) on the closed face, from the convergent local exterior expansions, (U.1)–(U.2) and smooth convergence away from the seam. Alternatively their \(L^4\) bounds, sufficient for this step since \(r^{-2/3}\in L^{4/3}(dS)\), follow for the exterior from uniform right-angle local \(H^2\) and gradient trace estimates as in YP1, using (U.2) for their differences.

Join the two projected-off room solutions and the exterior correction as \(V\) in (YP5). The derivative jump on the first face is \(R_j-\sum d_i p_{i,j}\) with the reflected jump on the second. For the singular test \(W_0\) in the integral in (UF7), \(|(-\Delta-1)W_0|\le C_\psi r^{-1-2/3}\), uniformly by the smooth charts. The cutoff computation of (YP5) gives
\[
          \pi a_\psi(Y_j)
             =2\int_{\Sigma_j} W_0(R_j-\textstyle\sum_i d_i p_{i,j})
                   -\int V(-\Delta-1)W_0 .
\]
The strip limit in that computation takes the cutoff to zero **at each fixed member**, before any port or parameter limit. The subtracted pieces are \(H^2\) on their own right-angle sectors and their finite coefficients need no uniform bound for this strip limit. The volume term is at most \(C_\psi\|R_j\|_2\) by angular Poincaré on the \(3\pi/2\) sector, applied to \(V/r\) in the volume norm, and square integrability of \(r^{-2/3}\) there. This proves (UF7). The same formula proves continuity at each finite member as a function of the parameter. In the common charts the singular volume tail is uniformly small by that Poincaré estimate and the integrable power. The surface terms are continuous by the same integrability and pressure continuity. Away from the edge this is the ordinary continuous dependence of the actual solutions and projections on smooth chart variations and the fixed finite spectral gap.

Write \(\mathcal T\) for the limiting vector of these integrals. Then
\[
         \epsilon^{-1}\mathcal T_j(R_j)=\mathcal T H(c)+o(1)
\]
uniformly by (UF1), smooth collar convergence and integrability of \(r^{-2/3}\) against face measure. The interval cutoffs may be fixed throughout. If there are \(m\) independent even seam tests, (YP7) gives a linear family of even profiles \(H_\delta(u)\), \(u\in\mathbb C^m\), supported on the limiting open face where \(\delta<r<2\delta\), with
\[
              \mathcal T H_\delta(u)=u,\qquad
                    \|H_\delta(u)\|_2\le C_m\delta^{1/6}|u|.        \tag{UF8}
\]
Indeed use a smooth radial bump there of height \(\delta^{-1/3}\) divided by the smooth area density, with angular multipliers dual to the test list, and normalize its \(r^{-2/3}\) integral including the constant \(\sqrt3/\pi\). The reflected collar has the same density. We have also
\[
                         |\mathcal B H_\delta(u)|
                                      \le C\delta^{1/6}|u|.        \tag{UF9}
\]
The first point jets vanish by support for all sufficiently small \(\delta\). All the smooth sphere and moment observations obey the estimate by boundedness of \(K\) on \(L^2\) into \(\mathcal V\). The trace jets obey it by the fixed local transmission estimate of UF3 on neighborhoods of the sites disjoint from the support, since the multipliers \(d_i\) of (UF2) are then the only sources there and satisfy the same bound. Constants may depend on the chosen finite lists.

## UF6. Common restoration at one finite member

Choose a complex-linear right inverse \(H_1\) for (UF5) with values in even compactly supported smooth profiles, using preimages of the \(q\) coordinate vectors. On the closed unit ball in \(\mathbb C^m\times\mathbb C^q\) put
\[
                      H(u,v)=H_\delta(u)+\eta H_1(v) ,
                   \qquad \eta>0 .
\]
Apply UF2 to this family. Let \(\mathcal B_j^{\rm true}\) denote the vector in UF4 using \(R_j,\chi_j,\Delta F_j\) in place of \(H,K H,\mathcal F K H\) and using the transported coordinates and tests. The actual seam vector is \(a(Y_j)\). By (UF1), (UF3) and (UF7)–(UF9),
\[
 \begin{split}
  |\mathcal B_j^{\rm true}/(\epsilon\eta)-v|
                &\le C\eta^{-1}\delta^{1/6}+o(1),\\
  |a(Y_j)/\epsilon-u|
                &\le C'\delta^{1/6}+C''\eta+o(1).
 \end{split}
\]
The constants can be fixed before \(\eta,\delta\) by the limiting bounds, the fixed lists and the uniform estimates of UF5. The little-oh terms are for each such fixed choice. First take \(\eta\) sufficiently small, then \(\delta\) sufficiently small, and finally take a sufficiently accurate member with \(\epsilon\) sufficiently small to make both bounds less than \(1/3\). Delete empty lists and their coordinates when needed. All the actual observation maps are continuous by the continuous family construction and continuity of the actual finite-geometry boundary value problems. For trace jets use ordinary interior estimates for the actual \(U_A\) near the selected sites, each of which is in its own fluid, together with continuity of the smooth face charts. The dependence of the singular coefficient was checked separately.

Subtract the vector of normalized observations, ordered first by the seam coordinates and then by the others, from the identity on the closed ball. It is a continuous self-map, so Brouwer gives a common zero. Restore the dependent rows by linearity and parity. Using successively increasing finite lists with the required decreasing tolerances in U gives UF1, including the simultaneous optional selections in BF and UC. For example take a dense list of sites and include increasingly many derivatives there. All equations are on the actual finite members, although the number prescribed goes to infinity. At those members (BF1)–(BF3) still give positive errors for the full tests. This shows explicitly how the sampled pressure and physical data can agree even when the motion needed for exact matching at a fixed envelope exceeds an arbitrarily large preassigned metric budget.
