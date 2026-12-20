# Occupied angular directions without a fixed core

**Status.** Internal countertest and author argument, without a verification receipt. The original three-dimensional question uses one prescribed unit plane, complete complex far field, smooth connected bounded material, full connected embedded one-sided boundary, and connected own exterior. This note concerns the half-turn arrangement of smooth positive radial graphs. It does not address general geometries.

The physical argument in §2 no longer needs the positive inner radius used in waist.md. A cone with no limiting room mass need not supply either phase. On any angular pair with positive limiting mass, however, **every real projection has positive mass**. This distinction is sufficient for a strict ground-level gap on each active half. It also yields a strict radius obstruction at a single active critical half and an uncut radius obstruction without a shrinking waist.

## 1. Uniform estimates, including the small-norm alternative

Fix \(k=1,\ p=e^{iz},\ R(x,y,z)=(-x,-y,z)\). Let \(A_j,\ B_j=RA_j\) be distinct legitimate smooth radial graphs with radii in \((0,b]\) for a fixed \(b<\infty\). The individual minimum radii can tend to zero. Write \(Q_j=B_j\setminus\bar A_j,\ O_j=A_j\cup B_j\), and let \(\beta_j\) be the exterior pressure measure of the true total for \(O_j\). For the actual-match application suppose the exposed faces meet in the transverse smooth seams of waist.md. The statements for pressure fits use zero extensions and the face measures as in stress-waist-physical.md. In particular no uniform bound on radial derivatives or on the number of chambers is assumed.

Take \(w_j\in H^1_0(Q_j;\mathbb C)\) satisfying \(-\Delta w_j=w_j\), allowing zero when explicitly considering the error normalization. Extend by zero outside \(Q_j\). Set
\[
 m_j=\|w_j\|_2,\qquad
 E_j=\|\beta_j-r(w_j)\|_{\rm TV},\qquad e_j=\frac{E_j}{1+m_j}.
\]
Here \(r(w_j)\) is the chamber outward pressure on the exposed \(B_j\) faces, replicated on the other envelope faces by \(R\). For a true match \(w_j=U_{A_j}|_{Q_j}\) is such a mode with \(E_j=0\). It is nonzero: \(Q_j\) contains a nonempty open set by the two strict radial orderings related by \(R\), and vanishing there would contradict the prescribed plane in the connected own exterior.

The estimates used from stress-waist-physical.md §§2–4 are
\[
 \|\beta_j\|_{\rm TV}+\|U_{A_j}\|_{H^1(G_{A_j}\cap B_{b+1})}\le C_b,\qquad
 \|r(w_j)\|_{\rm TV}\le C_b m_j,\qquad
 \|U_{A_j}-w_j\|_{L^2(Q_j)}\le C_b E_j.                                   \tag{B1}
\]
No lower radius enters these bounds. To recall the inputs, the star-shaped outgoing multiplier gives the local \(H^1\) estimate without an interior-ball constant. Smooth radial majorants of the maximum graph satisfy it as well; weak convergence of their zero extensions at each fixed geometry and the outgoing layer identity pass it to the Lipschitz envelope. The positive parts of each real zero-trace solution and its negative have nonnegative \((\Delta+1)\) after zero extension. Consequently for a compact set \(K\), a fixed nonnegative smooth compact cutoff \(\chi\) equal to one near \(K\), and a real projection \(f\) of a mode,
\[
          |(\Delta+1)f|(K)
                   \le \|(\Delta+1)\chi\|_\infty\int_{\operatorname{supp}\chi}|f|.
                                                                            \tag{B2}
\]
This gives both pressure bounds, also with the cutoff one at the origin. For the last bound in (B1), the smooth own-wall outgoing resolvent applied to a compact \(L^2\) load \(F\) has a uniform local \(L^\infty\) bound \(C_b\|F\|_2\). Indeed its zero extension \(z_0\) satisfies \(-\Delta|z_0|\le |z_0|+|F|\) in distributions; a local Newton potential and the subharmonic mean-value bound give this estimate from the \(H^1\) bound. Pair that resolvent bilinearly with the zero-extended difference \(U_{A_j}-U_{O_j}-w_j\). The plane terms cancel at infinity, the resolvent is zero on the own wall, and the remaining source is exactly \(r(w_j)-\beta_j\) off that wall. This gives the last estimate and also the corresponding bound for the difference in every fixed larger ball. The own-wall pressure \(q_{A_j}\) likewise has uniformly bounded total variation. Thus on all of real space the zero-extended true fields satisfy
\[
          U_{O_j}=p-S\beta_j,\qquad U_{A_j}=p-Sq_{A_j},\qquad
          S\mu=\frac{e^{i|\cdot|}}{4\pi|\cdot|}*\mu .                       \tag{B3}
\]

If \(e_j\to0\), (B1) gives \(m_j\le C_b(1+E_j)\), hence \(m_j\) is bounded and \(E_j\to0\). If \(Q_j\) admits any nonzero eigenfunction at one, then
\[
          |Q_j|\ge c>0 .
\]
Indeed for such a real or complex zero extension \(v\), Sobolev and the eigen-equation give
\[
  \|v\|_2\le |Q_j|^{1/3}\|v\|_6
       \le C|Q_j|^{1/3}\|\nabla v\|_2=C|Q_j|^{1/3}\|v\|_2 .
\]
The same argument works when \(\lambda_1(Q_j)\le1\). Since \(S\beta_j=p\) inside \(O_j\), the bounded housing gives
\[
 c^{1/2}\le |O_j|^{1/2}
       \le \|S\beta_j\|_{L^2(B_b)}
       \le \sup_{|y|\le b}
                  \left\|\frac1{4\pi|\,\cdot-y\,|}\right\|_{L^2(B_b)}
                         \|\beta_j\|_{\rm TV}
       \le C_b\|\beta_j\|_{\rm TV}.
\]
Together with \(\|\beta_j\|_{\rm TV}\le E_j+C_b m_j\) this bounds \(m_j\) away from zero when \(E_j\to0\). In particular there is no small-mass alternative for a true distinct match or a sequence of **nonzero** fitted eigenfunctions.

A different proof of the same exclusion is to assume \(m_j\to0\) and normalize a nonzero eigenfunction on \(Q_j\) to unit mass. Its zero extension has gradient of norm one, hence a nonzero strongly convergent \(L^2\) subsequence. But \(\|\beta_j\|_{\rm TV}\to0\) would imply \(U_{O_j}\to p\) in local \(L^2\) by (B3) and local square integrability of the kernel. Its product with each normalized mode vanishes, making \(p\) times the nonzero limit vanish, a contradiction.

**Failure and repair when the kernel can be zero.** Take \(A_j\) a ball of radius \(\varepsilon_j\) centered at \((\varepsilon_j/2,0,0)\), \(B_j=RA_j\) and \(\varepsilon_j\downarrow0\). The smooth stars intersect transversely and are distinct. The shrinking difference has no eigenvalue one for large \(j\) by the volume test. Set \(w_j=0\). A scaled cutoff of radius \(C\varepsilon_j\) in (B2) applied to each envelope component gives
\[
 \|\beta_j\|_{\rm TV}\le
 C\varepsilon_j^{-2}
      |B_{C\varepsilon_j}|^{5/6}\|U_{O_j}\|_{L^6(B_{b+1})}
                     \le C_b\varepsilon_j^{1/2}.
\]
Here the local \(L^6\) norm is uniformly bounded by the \(H^1\) estimate on the zero extensions in a fixed enlarged ball. Hence \(e_j\to0\) is possible with no active mass if zero fits are admitted indiscriminately. This is an error-normalization example, not a collision.

Either revised error
\[
           \frac{E_j}{\|\beta_j\|_{\rm TV}},
       \qquad
           \frac{E_j}{\|\beta_j\|_{\rm TV}+m_j}                              \tag{B4}
\]
tends to zero only if \(e_j\to0\), by (B1); each equals exactly one at \(w_j=0\), since \(\beta_j\ne0\) by the core identity on each nonempty \(O_j\). Thus (B4) excludes this counterexample even when a zero kernel is allowed. A fixed positive threshold less than one excludes zero fits. If the kernel is already known to be nontrivial, no denominator replacement is needed for the limiting argument.

## 2. Independent quadratures on every occupied pair

After subselection suppose \(w_j\to w_\infty\) strongly in \(L^2(\mathbb R^3)\), weakly in \(H^1\); compactness holds by the preceding bounds and \(\|\nabla w_j\|_2=m_j\). Only \(E_j\to0\) and a uniform mode norm are needed in this section. For any fixed open angular set \(C\subset S^2\), let \(\mathcal C\) comprise the positive-radius directions in \(C\cup RC\). Then
\[
        \|w_\infty\|_{L^2(\mathcal C)}>0
            \quad\Longrightarrow\quad
        \inf_{\alpha\in\mathbb R}
          \|\Re(e^{i\alpha}w_\infty)\|_{L^2(\mathcal C)}>0 .                  \tag{B5}
\]
In fact, an equivalent uniform statement on an occupied pair follows by compactness: given \(b,C\) and a fixed lower bound \(\eta>0\) for \(\|w_j\|_{L^2(\mathcal C)}\), all sufficiently small \(e_j\) imply a lower bound for the smallest quadrature norm there depending only on \(b,C,\eta\).

If (B5) failed there would be a phase \(\alpha\) giving zero projection, by compactness of the phase circle. Equivalently one may allow varying phases and pass to a convergent subsequence. By (B2) applied locally in the open cone, the real projection of \(r(w_j)\) tends to zero in variation on every compact subset of \(\mathcal C\). For the copied term use \(R\mathcal C=\mathcal C\). In this argument one does **not** take a single angular cutoff through radius zero. One may allow a limiting source at the origin. The small pressure error makes the same local assertion true of \(\beta_j\).

Take a weak-* limit \(\beta_\infty\) of the uniformly bounded pressure measures and a weak local \(L^2\) limit \(V\) of the zero-extended envelope totals. Equation (B3) gives \(V=p-S\beta_\infty\), by testing the convolution against compact volume tests. The projection \(\Re(e^{i\alpha}V)\) solves Helmholtz on all of \(\mathcal C\), since its distributional source vanishes there. The product \(U_{O_j}w_j=0\) holds on all of real space by support. Its distributional limit is \(V w_\infty=0\), by weak-strong convergence, including for complex-valued factors. Consequently the projection of \(V\) vanishes on a subset of \(\mathcal C\) of positive volume. Some connected component of that open cone has such a subset, since there are at most countably many components. An analytic solution zero on a positive-measure set vanishes throughout that component. An open angular component contains a ray with nonzero vertical component. On that ray
\[
           \Re(e^{i\alpha}V)=\cos(z+\alpha)+O(1/|X|)
\]
at infinity by (B3), a contradiction. This proof works simultaneously for any occupied pair in the limit. One needs no countable choice of phases or uniform angular aperture across all pairs.

The use of a positive-measure zero set here is essential. Without the occupied-pair assumption, there need be no place to start continuation. In particular (B5) does not assert that both hemispheres have nonzero limiting mass. With the positive global mode lower bound, at least one of them does, since the equatorial plane has volume zero.

## 3. Strict first-level gap on one active part

This section records precisely the adaptation of waist.md §§2–5; the missing positive inner radius costs a Hardy estimate and a point-capacity cutoff. Use either of these choices:

* the whole \(D_j=Q_j\), with \(\xi_j=1\), or
* a selected half \(D_j=Q_j\cap\{z>0\}\) or \(Q_j\cap\{z<0\}\) in a shrinking-waist sequence. Use a cutoff \(\xi_j\) between zero and one vanishing near the waist in the equatorial plane, with \(\|1-\xi_j\|_{H^1(\mathbb R^3)}=o(1)\), and restrict to that half. Here \(\xi_j\) denotes the cutoff before restriction.

In the second case the waist condition can be any condition giving these cutoffs with bounded gradients individually at each index, for instance shrinking toward a fixed compact set of zero \(H^1\) capacity. The cutoff times the indicator of the chosen half has no jump in the open \(Q_j\); multiplying by it takes \(H^1_0(Q_j)\) into the cut zero-trace space and its zero extension. This follows first for approximations by compactly supported functions since the cutoff kills the plane locally within \(Q_j\), and then by the fixed-index Lipschitz bound.

Work along a subsequence with positive limiting mass on the chosen part. Let
\[
      f_{1j}=\xi_j\Re w_j,\qquad f_{2j}=\xi_j\Im w_j
\]
on \(D_j\), extending by zero. A positive mass in the limiting half is precisely the condition for (B5) with that open hemisphere; the whole space uses the full angular sphere. In particular the two limits have a positive smaller real Gram eigenvalue. The cutoff costs \(o(1)\) in \(L^2\): all \(w_j\) have a common \(L^\infty\) bound by \(w_j=2(-\Delta^{\rm Dir}_{Q_j}+1)^{-1}w_j\), and the positive Dirichlet resolvent is dominated for real loads by convolution of their absolute values with \(e^{-|X|}/(4\pi|X|)\in L^2(\mathbb R^3)\). To justify the domination on arbitrary open domains test the difference against its positive part. It belongs to the zero-trace space by compact interior approximation of the Dirichlet term and nonnegativity of the comparison term. Apply this to both signs. The same bound holds for normalized real eigenvectors with bounded eigenvalues.

Each fixed bounded combination \(f_j\) of the two cut projections has
\[
 \int_{D_j}\big(|\nabla f_j|^2-|f_j|^2\big)=o(1),\qquad
 \|(I-2T_j)f_j\|_2=o(1),\qquad
 T_j=(-\Delta^{\rm Dir}_{D_j}+1)^{-1}.                                    \tag{B6}
\]
The first error is the integral of the squared gradient of the cutoff times the original combination squared, by the weak equation. For the second, pair with a real unit vector \(g\), use \(\phi=T_j g\) and the weak equation tested with \(\xi_j\phi\) on the part. Only the integral of \((u\nabla\phi-\phi\nabla u)\cdot\nabla\xi_j\) survives, with \(u\) the original real combination. The \(L^\infty\) and \(H^1\) bounds control it by \(C\|\nabla\xi_j\|_2\). In the uncut case both errors are zero.

**Claim.** On this active sequence,
\[
                           \limsup\lambda_1(D_j)<1.                        \tag{B7}
\]
Here are details to exclude the possibility of two almost disjoint first states. Otherwise by (B6) one can pass to \(\lambda_1(D_j)\to1\). In a fixed enclosing ball only a bounded number of Dirichlet levels can lie below two by minimax, so after subselection the first \(p\) eigenvalues tend to one and the next is separated above. The first \(p\) real normalized eigenvectors have strongly converging zero extensions in \(L^2\) along a subsequence, weakly in \(H^1\), with orthonormal limits spanning \(\mathcal V\). By (B6) and the multiplier \((\lambda-1)/(\lambda+1)\), both limiting cut projections belong to \(\mathcal V\).

The finite-dimensional space \(\mathcal V\) is closed under absolute value. Indeed taking absolute values of a converging real combination preserves energy and mass; the gap after \(p\) makes its distance to the selected span tend to zero. Thus it is closed under positive part and admits a basis of nonnegative disjoint functions \(F_i\). For a proof, let \(H\) be the sum of absolute values of a basis. For each basis vector \(u\), the ratio \(u/H\) on \(H>0\) has finite essential range; otherwise \(H(u/H-t)_+\) for successively separated thresholds would be arbitrarily many linearly independent members by evaluation on the intermediate positive-measure ranges. The finite tuple of ratios has finitely many joint values modulo null sets. For each joint value \((c_u)\), the positive part of \(H-M\sum|u-c_u H|\) with \(M\) sufficiently large selects exactly \(H\) on that set and zero elsewhere, giving the basis.

Each \(F_i\) is the strong mass limit of nonnegative \(u_{i,j}\) bounded in \(H^1_0(D_j)\), with \((-\Delta-1)u_{i,j}=o(1)\) in \(H^{-1}(D_j)\): take absolute values of the corresponding combinations, then use Cauchy–Schwarz for the nonnegative form \(\int|\nabla u|^2-\lambda_1(D_j)|u|^2\). As global distributions,
\[
                                -\Delta F_i\le F_i .
\]
Indeed for a nonnegative smooth compact \(\chi\) use \(\chi\min(u_{i,j}/t,1)\) in the weak equation at fixed \(t>0\). The term differentiating the minimum is nonnegative. Pass to the limit in the other terms by weak-strong convergence, then let \(t\downarrow0\), using that a Sobolev gradient vanishes almost everywhere on its zero set.

Put
\[
             a_i(\omega)=\|F_i(r\omega)\|_{L^2(0,b;dr)}.
\]
These are in \(H^1(S^2)\), even without a lower radius. Indeed the missing \(L^2\) bound in the unweighted radial integral follows from the three-dimensional inequality
\[
       \int \frac{|F|^2}{|X|^2}\,dX\le4\int|\nabla F|^2\,dX .
\]
Integrate \(\operatorname{div}(X/|X|^2)=1/|X|^2\) against \(|F|^2\) and apply Cauchy–Schwarz and density. The angular derivative estimate is \(\int |\nabla_\omega F|^2\,dr\,d\omega\le\int|\nabla F|^2\,dX\), and taking the Hilbert norm is Lipschitz with the corresponding derivative bound. All arguments requiring strong convergence of radial norms can be made first on compact positive radial intervals. In particular \(a_i(\omega)a_l(R\omega)=0\) almost everywhere for every \(i,l\), by the disjoint radial directions of \(Q_j\) and \(RQ_j\), strong convergence on such intervals and countable exhaustion.

For distinct \(i,l\) one also has \(a_i a_l=0\) almost everywhere. To see the role of the single interval along a ray, denote the two limits by \(F,G\) with nonnegative approximants \(u_j,v_j\). If their radial masses overlapped on a positive-measure set of directions, there would be four nondegenerate compact intervals \(I_1<I_2<J_1<J_2\) strictly in \((0,b)\) with positive mass of \(F\) on both \(I\)'s and of \(G\) on both \(J\)'s for a positive-measure set of directions, after interchanging the functions if necessary. Use continuity of the disjoint radial \(H^1_{\rm loc}\) slices and countably many rational interval choices. Let
\[
 \zeta_j=\min(1,\|u_j\|_{L^2(I_1;dr)},\|v_j\|_{L^2(J_2;dr)}),
                   \qquad h_j=\eta(r)\zeta_j(\omega),
\]
where \(\eta\) is supported between \(I_1,J_2\) and is one on the entire segment from \(I_2\) through \(J_1\). Then \(h_j\) is bounded in \(L^\infty\) and \(H^1\), belongs to \(H^1_0(D_j)\), and its angular factor converges strongly in \(L^2\) to \(\zeta\) built from \(F,G\). For admissibility first approximate both mode functions at fixed \(j\) by smooth compact interior functions. On the closure of the nonzero angular set of the resulting minimum, each of the two compact outer supports meets the ray in the indicated interval. The intermediate radial segment stays entirely in \(D_j\), giving compact interior support for the product. Pass to the limit in mass with weakly bounded gradients.

Test the near-equation for \(u_j\) with \(h_j^2/(u_j+\epsilon)\), for fixed \(\epsilon>0\). This is an admissible uniformly \(H^1\)-bounded test at that fixed \(\epsilon\). The nonnegative source term has the favorable sign, giving
\[
       \int h_j^2|\nabla\log(u_j+\epsilon)|^2
                          \le 4\int|\nabla h_j|^2+o_\epsilon(1).
\]
The multipliers \(h_j/(u_j+\epsilon)\) converge pointwise almost everywhere after extraction and are bounded, so weak lower semicontinuity gives the uniform bound for the limiting weighted logarithmic derivative. On the selected rays \(\zeta>0\), \(F\) is positive somewhere on \(I_2\) and zero somewhere on \(J_1\) by disjointness and continuity. The squared radial derivative of \(\log(F+\epsilon)\) has integral diverging on the intervening segment by Cauchy–Schwarz and the fundamental theorem. Fatou contradicts the bound.

Pick a positive Lebesgue point of one \(a_i\) in the angular region of interest and off the half-turn axis, also a differentiation point for \(a_i^2\). There exist arbitrarily small circles about this point in a smooth angular chart on which the trace of \(a_i\) is uniformly positive. Indeed the squared \(L^2\) deviation from its point value on the rescaled unit annulus tends to zero by differentiation; the angular Dirichlet integral tends to zero since the angular dimension is two. Integrate the circular \(H^1\) norms over the radii and use one-dimensional Sobolev embedding. Select a good radius also satisfying the almost-everywhere disjointness and trace identities for all the functions by slicing. All other \(a_l\) then vanish on the chosen circle, and all \(a_l\) vanish on its rotated circle.

In the open narrow cone so bounded, every other \(F_l\) has zero lateral trace. This follows by Sobolev slicing on each positive radial annulus, followed by exhaustion. Truncate at \(2b\) on the outside. Cutting off at the vertex is also valid: a cutoff zero for \(r<\epsilon\), one for \(r>2\epsilon\) and with gradient \(O(\epsilon^{-1})\) has product error tending to zero in \(H^1\) by the preceding Hardy integrability of \(|F_l|^2/r^2\). Thus restriction and zero extension produces a nonnegative \(H^1_0\) test for the subsolution inequality. The energy of \(F_l\) on the cone is at most its squared mass. Angular Dirichlet Poincaré on the small angular disk of radius \(\rho\) gives the reverse bound with factor \(C b^2\rho^2<1\), so \(F_l=0\) throughout the cone. The same applies to all \(F_l\) on the rotated cone.

On this cone pair **the limiting physical field must actually have positive mass somewhere** to use (B5). To ensure this, at the outset choose \(F_i\) having a nonzero coefficient in at least one limiting physical projection, which is possible by activity. Since \(a_i\) has positive mass in every disk about the selected positive Lebesgue point and the other \(F_l\) vanish in the selected cone, that projection has positive mass there. Both physical projections are now multiples of the single \(F_i\) on the pair, contradicting (B5). This proves (B7). An arbitrary basis element unrelated to either physical projection would not suffice in this step.
## 4. Critical radii are separated by a positive margin

Fix \(a\ge0\). Here \(a=0\) means no common positive lower radius. For \(\ell\ge1\), let \(b_\ell(a)\) be the first zero after \(a\) of the solution of
\[
        u''+\left(1-\frac{\ell(\ell+1)}{r^2}\right)u=0.
\]
Use \(u(a)=0,\ u'(a)=1\) when \(a>0\), and the regular solution with \(u/r^{\ell+1}\to1\) at zero when \(a=0\). Consider either of these two threshold problems.

* In the whole-room case put \(b_*=b_2(a)\).
* Under the shrinking-waist assumption of §3 put \(b_*=b_4(a)\). It suffices that the cutoff cost tends to zero on one selected active half, subject to the multiplication property of §3.

There is **no sequence** with radii everywhere at least \(a\), everywhere at most \(b_*+o(1)\), \(e_j\to0\), and nonzero room modes \(w_j\). The same conclusion holds with (B4) tending to zero, or with \(e_j\to0\) and \(\lambda_1(Q_j)\le1\). In the half-room case with the stated cutoffs on both halves, one need not assume in advance that a specified half is active. In particular, in the whole-room case true distinct matches require an outer radius at least \(b_2(a)+\delta(a)\) for some \(\delta(a)>0\). In the half-room case there is a positive margin above \(b_4(a)\) for all sufficiently small cutoff cost. Both margins follow by taking hypothetical failures with excess at most \(1/j\), also with cutoff cost at most \(1/j\) in the half-room case. Small pressure errors can be included in the same diagonal argument, with the alternatives just specified. No effective value of either margin is given.

### Spectrum at the threshold

Let \(H\) be the open critical shell \(a<r<b_*\) in the whole case, and its intersection with the selected half-space in the half case. For \(a=0\) include the origin when taking the full ball. Take the real Dirichlet subspace odd under \(R\). Its spectrum has exactly two levels below one counted with multiplicities. The eigenspace at one consists of a single angular degree \(\ell_*=2\) or \(4\) respectively, with the first radial function. To see this, the odd azimuthal index \(m\) in the full case permits degrees \(1,2,\dots\), beginning with two real degree-one states. The half-space Dirichlet condition is incorporated by odd reflection across the equator. The parity condition \(\ell-|m|\) odd then permits degrees \(2,4,\dots\), beginning with two real degree-two states. The radial substitution \(u=r f\) gives the equation above at unit energy. The first radial level increases strictly with degree by the centrifugal term and the variational principle.

For completeness let \(\ell_0=1\) or \(2\), respectively. The second radial level at degree \(\ell_0\) is strictly above one. At the same energy the operator \(\partial_r-(q+1)/r\) takes a degree-\(q\) radial solution into one of degree \(q+1\), directly by differentiation. Apply it once to \(u_1\) or twice successively to \(u_2\), giving \(v\) of degree \(\ell_*\). At zeros of \(u_{\ell_0}\) the value of \(v\) is \(u_1'\) or \(-7u_2'/r\), respectively. For \(a>0\) these values alternate in sign at \(a\) and the next two zeros. Thus \(v\) has at least two zeros before the second zero after \(a\) of \(u_{\ell_0}\). The degree-\(\ell_*\) solution vanishing at \(a\) has a zero between two successive such zeros by separation, since their Wronskian is nonzero at \(a\). For \(a=0\) the raised solution is itself regular and nontrivial, as follows from the expansion
\[
        u_q(r)=c r^{q+1}\left(1-\frac{r^2}{2(2q+3)}+O(r^4)\right)
\]
of a regular solution with \(c\ne0\). Its signs at the first two positive zeros of the lower solution are opposite. In each case the first higher-degree zero precedes the second lower-degree zero, giving the asserted strict inequality by radial oscillation and strict monotonicity in the outer radius. The regular-at-zero assertion also follows by applying the one-dimensional variational characterization to nodal intervals, or by separation into regular spherical Bessel functions in the ball. Zeros at large radii exist by comparison with a fixed positive frequency.

### Saturation forces a physical projection

Suppose such a sequence existed. Use \(b=b_*+1\) in (B1) after discarding finitely many indices. Take a strongly convergent subsequence of \(w_j\) as in §2. The lower bound in §1 guarantees activity in the whole case, and activity on at least one half in the waist case. Use that part throughout. Let \(g_j\) be a real unit ground state on \(D_j\), extended by zero. From (B6)–(B7) and the resolvent eigenvalue on \(g_j\) one has \((g_j,f_{ij})=o(1)\), since \((\lambda_1-1)/(\lambda_1+1)\) is separated from zero. The mixed energy pairing is \(\lambda_1(g_j,f_{ij})\). Consequently the three functions have a uniformly positive smaller Gram eigenvalue.

Choose real coefficients of Euclidean norm one in
\[
           h_j=s_jg_j+t_j f_{1j}+u_j f_{2j},\qquad
           v_j=h_j-h_j\circ R
\]
so that \(v_j\) is orthogonal to the two fixed lower odd eigenvectors on \(H\), extended by zero to all of space. There are only two linear constraints. Since \(D_j\) and \(RD_j\) are disjoint, the odd extension doubles squared mass and energy. In particular
\[
      \|v_j\|_2\ge c>0,\qquad
      \|\nabla v_j\|_2^2-\|v_j\|_2^2
                =2s_j^2(\lambda_1(D_j)-1)+o(1).                            \tag{B8}
\]
Here (B6) holds uniformly for bounded real coefficients. Pass to coefficient limits and to zero-extension limits of \(v_j,h_j\) weakly in \(H^1\) and strongly in \(L^2\), denoted by \(v,h\). The function \(v\) belongs to \(H^1_0(H)\) by its vanishing outside the closed limiting housing and the Lipschitz trace characterization. At \(a=0\) no trace condition at a central point is needed. It is odd and orthogonal to both lower modes. The critical spectral inequality and weak lower semicontinuity yield
\[
               0\le\|\nabla v\|_2^2-\|v\|_2^2
                        \le\liminf_j 2s_j^2(\lambda_1(D_j)-1)\le0 .
\]
By (B7), \(s_j\to0\), and (B8) yields strong \(H^1\) convergence of \(v_j\). Thus \(v\ne0\) is a critical eigenfunction of degree \(\ell_*\). On the selected part of space,
\[
               h=t\Re w_\infty+u\Im w_\infty,\qquad t^2+u^2=1 .
\]
The disappearance of the ground-state coefficient is needed to make this a physical conclusion.

### Actual own-wall continuation to infinity

Since \(v=h-h\circ R\) and \(h(h\circ R)=0\) by strong mass convergence, choose a connected polar box \(I\times P\Subset H\), off the axis and with radius bounded below, on which \(|v|\ge c_0>0\). The ratio \(h/v\) belongs to \(H^1\) there and takes values in \(\{0,1\}\) almost everywhere. Its gradient vanishes, so it is constant. Rotate the box if needed to have \(h=v\). Because \(h_j\) vanishes off \(D_j\), convergence to \(h\) implies that the measure of the box outside \(D_j\) tends to zero. Also \(\nabla h_j=\mathbf1_{D_j}\nabla v_j\) almost everywhere, by zero extension and disjointness. Hence \(h_j\to v\) strongly in \(H^1\) on the box.

After subselection the own totals \(U_{A_j}\), extended by zero, have a weak local \(H^1\) limit \(U=p-Sq\) by (B1)–(B3) and weak-* convergence of their pressures. The estimates on any fixed larger ball follow by the same multiplier or the layer representation away from the housing. On the box,
\[
                       t\Re U+u\Im U=v .                                  \tag{B9}
\]
Indeed on \(Q_j\) the last estimate of (B1) makes \(U_{A_j}-w_j\) small in mass, and on the complement in the box its mass tends to zero by the diminishing volume and a uniform local \(L^6\) bound. Thus \(U=w_\infty\) there.

It remains to justify an open route to infinity. Convergence of the occupied volume alone does not exclude thin screens. Choose a closed positive-length \(I_0\Subset I\) with \(r_0=\max I_0\), a nonempty open patch \(P'\Subset P\), and a smooth weight \(\eta\) of integral one compactly supported inside \(I_0\). Set
\[
          \zeta_j(\omega)=\int_{I_0}\eta(r)
                      \frac{h_j(r\omega)}{v(r\omega)}\,dr .
\]
Strong convergence on the box gives \(\zeta_j\to1\) in \(H^1(P')\). By the radial graph property \(\zeta_j\) vanishes wherever the own radial function of \(A_j\) exceeds \(r_0\). For any smooth compactly supported test \(\phi\) in
\(\mathcal T=\{r>r_0,\ \omega\in P'\}\),
the product \(\phi\zeta_j\) is therefore a valid own-exterior test. Its essential support is contained in a compact subset of the exterior at each index by continuity of the individual radial function and the positive gap between \(r_0\) and the test's radial support. The tests converge strongly in \(H^1\) to \(\phi\), so the genuine weak exterior equations imply \((\Delta+1)U=0\) throughout \(\mathcal T\).

The critical function \(v\) extends from the box to all of \(\mathcal T\) by the same angular harmonic and radial ODE, without a boundary condition at \(b_*\) on its continuation. Its value is \(O(1/r)\) at infinity since the radial energy for \(u_\ell=r f_\ell\) satisfies
\[
         |(u_\ell^2+(u_\ell')^2)'|
                   \le \ell(\ell+1)r^{-2}(u_\ell^2+(u_\ell')^2)
\]
there. Equation (B9) and interior uniqueness propagate the real projection equality through the cone, taking \(P'\) connected. But (B3) gives \(t\Re U+u\Im U=t\cos z+u\sin z+O(1/r)\). This cannot decay on a ray with nonzero vertical component since \(t^2+u^2=1\). This proves the claimed separation.

The argument needs no convergence of outgoing boundary values at the limiting sphere and gives no inequality for unbounded housings. A superposition decaying on open cones in place of the unit plane could invalidate the two nondecay contradictions in §§2 and 4. At any prescribed frequency the radii here are measured after rescaling by \(k\).
