# Exact closure with a complete unit-modulus wall and recovery of its phase error

## Statement

Fix the original positive \(k\), direction \(d\), unit plane \(p=e^{ikd\cdot x}\), and \(b=k/(16\pi^2)\). Fix smooth connected CB solids \(\bar K\Subset B\) with the three room balls strictly in \(K\) as in the accompanying full construction. Write \(\Gamma=\partial B\) and \(T_Bg\) for the FF4 of the exterior outgoing Dirichlet solution on the fixed smooth \(B\) with scattered trace \(g\); bounded measurable traces are understood by the Poisson operator. Consider the following class of sequences, with *all* finite-index scatterers in the original class:
\[
 \bar A_j\Subset K,\quad \bar B\subset B_j,\quad
 \bar B_j\subset B^{+\delta_j},\quad \delta_j\downarrow0,\qquad
            |s_{A_j}(x;p)|=1\quad(x\in\partial B_j).
\]
The outer trial walls can in addition be required to be real analytic, and each reference \(A_j\) individually identifiable for the prescribed plane. No uniform bound on derivatives or topology of the varying walls is imposed. Then the set of all far-field limits \(F_{A_j}\) in \(C^\infty(S^2)\), or in distributions on \(S^2\), is exactly
\[
 \left\{T_B g:\quad g\in L^\infty(\Gamma),\quad |g|\le1\ {\rm a.e.},
               \quad \Im(T_Bg)(d)=b\|T_Bg\|_2^2\right\}.                \tag{1}
\]
Each limit has a unique such \(g\). The positive widths may be prescribed as any decreasing sequence by taking thinner offsets.

There is an exact phase test for the special point \(F_B(p)\) of (1). Take a large fixed enclosing sphere \(S\), an observer \(x\) in the connected annulus \(D=\operatorname{int}S\setminus\bar B\), and the positive boundary measure \(\omega_j^x\) on \(\partial B_j\) for \(-\Delta+1\) in \(D_j=\operatorname{int}S\setminus\bar B_j\), with value zero on \(S\). Thus integration computes the modified harmonic Dirichlet extension at \(x\), for all sufficiently large \(j\). Use \(\omega^x\) for the fixed \(B\). For any sequence in the class,
\[
 F_{A_j}\longrightarrow F_B(p)\ {\rm in\ distributions}
 \quad\Longleftrightarrow\quad
     \int_{\partial B_j}|p+s_{A_j}|^2\,d\omega_j^x\longrightarrow0 .    \tag{2}
\]
One fixed \(x\) suffices. Whenever the far fields converge to \(T_Bg\), let \(a,\psi\) be continuous ambient functions on the closed housing, with \(\psi\) real. Then at every such fixed observer,
\[
 \lim_j\int_{\partial B_j}\psi\,|s_{A_j}-a|^2\,d\omega_j^x
   =\int_\Gamma\psi\big(1+|a|^2-2\Re(\bar a g)\big)\,d\omega^x .       \tag{3}
\]
In particular the zero column gives the limiting measure \(2\,d\omega^x\) for the squared residual against \(-p\), on every macroscopic test patch. At the actual column of \(B\), the full phase cost vanishes on all such tests. That endpoint can be approached by strictly nested genuine pairs at positive inner clearance with exact outer unit modulus and *different* complete columns at every finite index.

## Proof

**Closure on the fixed exterior from an arbitrary sequence.** Suppress the index on the illumination. Write \(s_j=s_{A_j}\) and \(g_j=s_j|_{\Gamma_j}\), \(\Gamma_j=\partial B_j\). The proof of necessity below uses only \(|g_j|\le1\) up to the variance identity, where its exact unit modulus is used. Let \(H_j\) be the inner Dirichlet Poisson operator for \(-\Delta+1\) with zero outer data, and put \(h_j=H_jg_j\). Positivity gives \(|h_j|\le1\). On the fixed annulus \(D\) extend \(h_j\) by zero in \(D\setminus D_j\) for purposes of \(L^2\), without assigning Sobolev traces across \(\Gamma_j\). On compact subsets of \(D\) a subsequence converges smoothly to a modified harmonic \(h\) with \(|h|\le1\). The outer boundary is fixed, with zero data and a fixed free collar, giving convergence smoothly up to \(S\) in a smaller collar. The bounded extensions converge strongly in \(L^2(D)\) by compact exhaustion and the uniform bound.

There is a unique \(g\in L^\infty(\Gamma)\), \(|g|\le1\), with \(h=H_Bg\), where \(H_B\) denotes this same modified harmonic operator on \(D\). Here are details for the boundary representation. Restrict \(h\) to inward boundaries of its domain at distance \(\epsilon\) *outward from* \(B\), parametrized by \(y+\epsilon\nu_B(y)\). The traces have modulus at most one and admit a weak-star subsequence on the fixed smooth \(\Gamma\). Their limit \(g\) has the same bound. The Poisson kernels at any fixed interior point on these parallel annuli, pulled back with surface Jacobians, converge uniformly to the fixed kernel on \(\Gamma\): the Dirichlet Green function with its fixed interior pole subtracted in a small interior ball solves a coercive smooth boundary problem; pull back by smooth collar diffeomorphisms and use boundary elliptic regularity. The exterior boundary data are zero. Passing to the limit gives \(h=H_Bg\). To see uniqueness, test the Green representation against \((-\Delta+1)\phi\) for smooth \(\phi\) vanishing on both boundaries, supported off \(S\). Up to orientation this recovers \(\int_\Gamma g\,\partial_\nu\phi\); smooth normal derivatives are arbitrary. The representation and transposition identity extend from smooth to bounded measurable data by bounded weak-star approximation.

Set \(v_j=s_j-h_j\) on \(D_j\) and zero-extend \(v_j\) across the inner wall; this time the inner trace is zero. With the exact outgoing Dirichlet-to-Neumann map \(T^+\) at \(S\) it solves
\[
 (-\Delta-k^2)v_j=(1+k^2)h_j,\qquad
 (\partial_\nu-T^+)v_j=-\partial_\nu h_j\ \text{ on }S .
\]
The zero-inner-trace spaces Mosco converge to that of \(D\) with the same free outer trace. Inclusion in the fixed Dirichlet space gives the weak limit condition, and smooth tests vanishing near \(\bar B\) give recovery. The exact spherical exterior forms obey a uniform Gårding bound; its principal boundary term is the nonnegative one of the negative exterior Laplace Dirichlet-to-Neumann map. Compact lower-order trace terms cause no loss on this fixed outer sphere. Were \(v_j\) unbounded in \(H^1\), divide by their norms, take a weak \(H^1\) and strong \(L^2\) subsequence, and test with recovery sequences. The limiting homogeneous outgoing Dirichlet problem has only the zero solution. The normalized energy equality and Gårding bound then contradict norm one. Thus \(v_j\) has a weak \(H^1\) subsequential limit \(v\) with zero inner trace, solving the displayed fixed-domain problem. Local regularity in the fluid and the outer collar, or the outgoing continuation into a larger common housing, gives smooth convergence on compact fluid sets of the totals \(s_j=h_j+v_j\) to \(u=h+v\). One can use an interior common sphere strictly inside \(S\) and outside the bodies for all far-field representations.

The limit \(u\) is outgoing Helmholtz with boundary trace \(g\) in the Poisson or transposition sense, and has FF4 \(T_Bg\). Indeed the preceding splitting on the fixed smooth domain constructs this Dirichlet solution for bounded traces by approximation with smooth bounded data. It is unique; if its far field vanishes, Rellich and continuation give \(h+v=0\), so \(h=-v\) is \(H^1\) with zero inner trace and zero outer Dirichlet value for \(h\). Coercivity gives \(h=0\) and then \(g=0\). This also proves injectivity for differences of two such traces. The enclosing sphere representation gives subsequential compactness of the far fields in every \(C^n\). Any distributional limit fixes the unique \(g,h,u\) and gives actual convergence in \(C^\infty\). Every term satisfies the pure unit-plane optical theorem, which thus passes to the limit. This proves necessity in (1).

**The second moment of the complex trace.** For continuous ambient \(\psi\), \(H_j(\psi|_{\Gamma_j})\to H_B(\psi|_\Gamma)\) at each \(x\in D\). For smooth data evaluate the fixed modified harmonic solution on the moving wall and use the maximum principle on \(D_j\); its boundary mismatch with \(\psi\) tends to zero uniformly by the offset bounds. Continuous data follow by uniform approximation.

For smooth ambient \(\psi\) also
\[
               H_j(\psi g_j)(x)\longrightarrow H_B(\psi g)(x).
\]
To prove the multiplication assertion with only bounded traces, let \(r_j=H_j(\psi g_j)-\psi h_j\). It has zero values on both boundaries. On \(D_j\),
\[
          (-\Delta+1)r_j=2\operatorname{div}(h_j\nabla\psi)-h_j\Delta\psi .
\]
In the zero-trace variational spaces the right sides, interpreted by testing the divergence, converge strongly in the ambient \(H^{-1}(D)\) using the \(L^2\) extensions of \(h_j\). No boundary derivative of \(g_j\) appears. Coercivity and the same offset recovery give convergence to the zero-trace solution \(r\) on \(D\). The identity \(r=H_B(\psi g)-\psi H_Bg\) follows first for smooth fixed traces and then by bounded weak-star approximation, interior smooth and strong \(L^2\) convergence of their modified harmonic extensions. Interior regularity on compacts gives the pointwise claim. Continuous multipliers again follow by positivity and uniform approximation. Uniqueness of the limiting \(g\) removes subsequences when the far fields converge.

Using \(|g_j|=1\), expand \(|g_j-a|^2\) and apply these two convergence results to \(\psi(1+|a|^2)\) and \(\psi\bar a\). This proves (3). If \(F_{A_j}\to F_B(p)\), uniqueness gives \(g=-p|_\Gamma\), and (2) follows with \(a=-p,\psi=1\). Conversely take any convergent subsequence from the compactness proved above. If the cost at one observer tends to zero, then
\[
        \int_\Gamma (2+2\Re(\bar p g))\,d\omega^x=0 .
\]
The integrand is nonnegative, \(|g|\le1, |p|=1\), and the inner Poisson measure of this observer has strictly positive density on the entire smooth wall by the maximum principle and Hopf lemma for the Green function on the connected annulus. Thus \(g=-p\) almost everywhere. Every subsequential far limit equals \(F_B(p)\), proving (2) in both directions.

**Attainment of all the limits in (1).** First let \(g\) be smooth, \(\|g\|_\infty<1\), and \(F=T_Bg\) satisfy the optical identity. If \(F=0\) then \(g=0\), and the accompanying large-amplitude construction gives the required sequence. Otherwise let \(u\) be the outgoing \(B\)-field with trace \(g\). Near the wall on its outer side \(|u|\) stays below one by a strict margin. At any fixed approximation stage choose an outer parallel offset thinner than the requested width, in this collar. Select a Morse height \(v\cdot x\) on \(\Gamma\). To the target trace add \(M e^{iNv\cdot x}\) with \(M>4\) fixed and \(N\) arbitrarily large. Its outgoing response tends to zero in all required exterior compact and far-field seminorms by weak convergence of its traces and compactness of the fixed Poisson evaluation away from \(\Gamma\). In particular it tends to zero on the chosen outer offset. At \(\Gamma\) the new modulus exceeds two. As in the included proof, approximate the full smooth trace by finite outgoing sources in a ball in \(K\). Their exterior continuation approximates \(u\) on the outer offset and in the designated compact tests, and the FF4 \(G\) approaches \(F\). Restore the exact physical flux condition by scaling the *outgoing* field by the real number
\[
                   {\Im G(d)\over b\|G\|_2^2},
\]
which tends to one because \(F\ne0\) satisfies the identity. This keeps strict high amplitude on \(\Gamma\), strict low amplitude on the offset and any required far accuracy. The incoming plane is still the given \(p\).

Apply the complete three-room compact-near-field construction to this source field and its zero total flux at the wall of \(K\). It produces actual \(\bar A_j\Subset K\) realizing the inequalities and far accuracy. Small genuine smooth perturbations ensure level one is regular on the compact collar, and the original fixed-plane singleton property can be imposed at the same time as in the accompanying proof. The outer level component gives a connected real analytic enclosing \(\partial B_j\) in that collar with exactly unit scattered modulus everywhere. This proves the claimed approximation for a smooth strict trace. All smallness choices are made after the finite offset and target have been fixed.

Finally consider bounded measurable \(g\), \(\|g\|_\infty\le1\), with optical \(F=T_Bg\ne0\). There are complex \(t_\ell\to1\), \(0<|t_\ell|<1\), for which \(t_\ell F\) also satisfies the optical identity: for \(t=r e^{i\alpha}\) it is the real equation \(\Im(e^{i\alpha}F(d))=r\Im F(d)\). The last imaginary part is positive. For \(r<1\) close to one a solution \(\alpha\to0\) exists by the ordinary sine function, also when the initial angle is a point of maximum. Fix such a strict contraction first. Approximate \(t_\ell g\) weak-star on the smooth surface by smooth traces of sup norm at most \(|t_\ell|\), for instance by its positive heat kernel. The smooth Poisson far-field kernel gives convergence of all angular derivatives to \(t_\ell F\). The real scalar flux correction just displayed tends to one along this fixed approximation and therefore keeps the corrected traces strictly inside the unit disk. Now approximate each such smooth corrected trace by genuine exact unit-modulus configurations and take the diagonal. This yields (1) with the stated choices of geometry and uniqueness. In particular apply it to \(g=-p\). Every \(B_j\) contains \(B\) and \(K\), whereas the uniquely identifiable true \(A_j\) is compactly inside \(K\). Their full patterns are different at each finite index. The smooth offset squeeze gives \(F_{B_j}(p)\to F_B(p)\) by the Dirichlet Mosco argument in the accompanying proof; (2) simultaneously gives the exact limiting phase cost. Thus these limiting configurations provide no exact distinct pair under the original conditions.
