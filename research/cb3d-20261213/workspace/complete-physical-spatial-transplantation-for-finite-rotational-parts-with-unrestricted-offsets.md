# Arbitrary translation offsets in a finite point group of spatial transformations

## Statement

At a given \(k>0\), let \(A,B\) be original smooth sound-soft CB bodies and use the far-field operators \(F_A,F_B\) of their genuine exterior problems. Let
\[
 T=\sum_{g}c_gU_g,\qquad
 (U_g f)(\theta)=e^{-ik\theta\cdot b_g} f(O_g^t\theta)
\]
be a nonempty finite sum with distinct rigid motions and nonzero complex coefficients. Assume only that the **linear parts** \(O_g\) generate a finite group \(P\subset O(3)\). The translation vectors can be arbitrary real vectors, with no common fixed point, lattice or discreteness requirement. Then the following are equivalent.

1. For some positive-area measurable observation and incident apertures the restriction of \(TF_A-F_BT\) has finite rank.
2. \(gA=B\) for every motion appearing in the finite sum.
3. The full operator difference vanishes.

In particular a nontrivial combination of distinct translations has infinite rank defect for all \(A,B\), on every pair of positive-area apertures. A finite Euclidean point group does not imply that the spatial group, or the spectrum of \(TT^*\), is finite. The proof derives finite spectrum from the physical finite-rank defect. This tests a proposed spatial transplantation of the actual exterior problems at one frequency. It does not follow from equality of one incident column.

## Proof

We first recall exactly which facts about the direct problem are used. For each \(C=A,B\), write \(H_C=-\operatorname{Re}F_C,\ Q_C=|H_C|\), \(B_C:H^{1/2}(\partial C)\to Y=L^2(S^2)\) for the outgoing Dirichlet boundary-to-far-field map, and \(R_C=\operatorname{Ran}Q_C^{1/2}\). The preceding complete proof, included below, establishes
\[
 H_C-Q_C\ \text{has finite rank},\qquad
 R_C\subset\operatorname{Ran}B_C\subset R_C+E_C,\quad\dim E_C<\infty.      \tag{1}
\]
In particular every \(\phi_y(\theta)=e^{-ik\theta\cdot y}\), \(y\in C\), lies in \(R_C+E_C\). Every member of \(\operatorname{Ran}B_C\) extends holomorphically to the whole nonsingular connected complex quadric \(X=\{\zeta\cdot\zeta=1\}\), as follows from the Green formula on an enclosing sphere. All these assertions hold at interior eigenfrequencies. The same proof establishes that a finite-rank aperture defect gives a finite-rank full defect by real analyticity of the kernel and its evaluation minors, and then \(TH_A-H_BT\) has finite rank by physical unitarity.

Set \(\mathsf H=\operatorname{diag}(H_A,H_B)\), \(\mathsf Q=\operatorname{diag}(Q_A,Q_B)\) on \(Y\oplus Y\). The selfadjoint block \(\mathsf M=\left(\begin{smallmatrix}0&T^*\\T&0\end{smallmatrix}\right)\) has finite-rank commutator with \(\mathsf H\) and with \(\mathsf Q\). For every real \(t>0\) its unitary Cayley operator
\[
 V_t=(I+it\mathsf M)(I-it\mathsf M)^{-1}=2(I-it\mathsf M)^{-1}-I
\]
also commutes with \(\mathsf Q\) modulo finite rank by the resolvent identity. Thus \(V_t\mathsf Q V_t^*=\mathsf Q+K_t\), \(K_t\) selfadjoint finite rank. Positivity and the Hilbert range implication applied to \(\mathsf Q+(K_t)_+\) imply that \(V_t\operatorname{Ran}\mathsf Q^{1/2}\subset\operatorname{Ran}\mathsf Q^{1/2}+N_t\) for a fixed finite-dimensional space. By (1), for every input block \(i\in\{A,B\}\) and output block \(j\), the family
\[
                       (V_t)_{ji}\phi_y,\qquad y\in i,                    \tag{2}
\]
spans a finite-dimensional space modulo restrictions to the real sphere of entire functions on \(X\). The input/output labels here are the corresponding physical bodies; no bound on the nuisance functions' continuation is needed.

At \(\zeta\in X\) encode an angular function by \((f(h\zeta))_{h\in P}\). In a block let \(n=|P|\). The matrix of \(T\) has entries
\[
 A_{hs}(\zeta)=\sum_{g:\ s=O_g^t h} c_g e^{-ik\zeta\cdot h^t b_g},
 \qquad h,s\in P.
\]
On the real sphere the matrix for \(T^*\) is the Hermitian adjoint; on \(X\) it is \(A^\sharp(\zeta)=\overline{A(\bar\zeta)}^t\). This follows term by term from \(U_g^*=U_{g^{-1}}\); it holds for the orbit-value vectors whether or not the orbit is free. Put \(M=\left(\begin{smallmatrix}0&A^\sharp\\A&0\end{smallmatrix}\right)\). For real \(\theta\), \(I-itM(\theta)\) is invertible. The real action of \(V_t\) is given by the rational matrix
\[
 D(t,\zeta)=\det(I-itM(\zeta)),\qquad C_t(\zeta)=2(I-itM(\zeta))^{-1}-I .
 \tag{3}
\]
This can be checked on smooth input functions by equivariance of the explicit finite matrix inverse under relabelling the orbit, or by solving the block equation on every real orbit. Each coefficient of \(D\), viewed as a polynomial in \(t\), is a finite exponential sum \(\sum_b d_b e^{-ik\zeta\cdot b}\) for real \(b\). Collect distinct \(b\) globally. Write \(D(t,\zeta)=\sum_b p_b(t)e^{-ik\zeta\cdot b}\); \(p_0(0)=1\), \(p_b(0)=0\) for \(b\ne0\).

Suppose some \(p_b\) for \(b\ne0\) is not identically zero. Take an orthonormal triple of real vectors \(\eta,a,c\) and the affine complex line
\[
                   \zeta(z)=\eta+z(a+ic),\quad z\in\mathbb C,
\]
contained in \(X\). Choose \(\eta\) outside all the proper fixed-point spaces of \(h^{-1}s\), \(h\ne s\), and different from both unit directions of every nonzero difference of the finitely many \(b\)'s, including differences with zero. Then the distinct exponents restrict to distinct linear exponents on this line. The line meets the nonfree orbit loci \(h\zeta=s\zeta\) in at most finitely many points, since it is contained in none. Choose \(t>0\) sufficiently small that the constant exponent and a nonconstant exponent of \(D(t,\zeta(z))\) both have nonzero coefficient and \(D\ne0\) at every one of these finitely many collision points. Such a choice follows from the polynomial coefficients and \(D(0,\zeta)=1\).

An entire one-variable exponential polynomial with at least two distinct active exponents must have a zero. Indeed if it has no zero, it has an entire logarithm \(h\), with \(\operatorname{Re}h(z)\le C(1+|z|)\) by its exponential type. Borel–Carathéodory on growing disks and Cauchy's estimates give \(h^{(j)}(0)=0\) for all \(j\ge2\). The exponential would then have just one exponent, contrary to independence of distinct exponentials on a line. Thus \(D(t,\cdot)\) has a zero at a free orbit point of \(X\). It is not identically zero, being nonzero on the real sphere. In complex dimension two its zero set there has a local hypersurface component. On an open subset of the regular part of some such component, at least one entry of \(C_t\) has a pole of a finite positive order. For clarity, locally factor the nonzero determinant into irreducible holomorphic factors and consider their generic smooth points, away from intersections. If every cofactor quotient is regular along each component, all denominator factors are cancelled with their full multiplicities in every entry (or use the local power series unique factorization theorem). The holomorphic inverse would then multiply \(I-itM\) to the identity even at the original singular matrix. Shrinking to the open free orbit locus removes every angular collision.

Fix such a component and a row in output block \(j\) and an input block \(i\) where a genuine pole occurs. On a small regular patch \(\Sigma\) in that component take a holomorphic defining coordinate \(\rho\), and let \(s\ge1\) be the largest pole order for these entries on the patch. Their coefficients \(a_h(\zeta)=(\rho^s(C_t)_{\mathrm{row},(i,h)})(\zeta)|_{\Sigma}\) are holomorphic and are not all zero. The actual row of (2), evaluated after its output rotation \(h_0\) if necessary, has leading Laurent coefficient
\[
                    L_\zeta(y)=\sum_{h\in P} a_h(\zeta)e^{-ik(h\zeta)\cdot y}.
 \tag{4}
\]
This is a property of its unique meromorphic continuation. In fact two meromorphic functions on connected \(X\) agreeing on an open patch of the real sphere agree globally, by uniqueness on a maximally totally real real-analytic patch.

An arbitrary number of points \(\zeta_1,\ldots,\zeta_m\) can be chosen on this patch with nonzero coefficient vector, free orbits, and pairwise disjoint \(P\)-orbits. The functions \(y\mapsto L_{\zeta_\ell}(y)\) are linearly independent on any open ball contained in \(i\): all the exponential vectors in different rows are distinct, and distinct complex vector exponentials on a real ball are independent. Restrict to a generic short real line in the ball and use the Vandermonde determinant for its distinct linear exponents. On the other hand the map taking a linear combination of (2) to the list of the leading coefficients of its rotated output at these \(m\) points annihilates every combination which extends to an entire function. Hence (2) bounds its rank independently of \(m\). Equation (4) gives rank \(m\), a contradiction. This argument defines the leading-coefficient map only on the meromorphic span of the actual outputs; it does not require the finite-dimensional nuisance space itself to extend meromorphically.

It follows that \(D(t,\zeta)=p_0(t)\), independent of \(\zeta\) for every \(t\). Comparing the characteristic polynomials of the \(2n\)-dimensional Hermitian matrices \(M(\theta)\) on the real sphere shows that all have the same finite spectral set. Their common characteristic polynomial annihilates every \(M(\theta)\) by Cayley–Hamilton. It also annihilates the angular operator \(\mathsf M\) since powers act by the same orbit matrices. Thus \(TT^*\), which is a diagonal block of \(\mathsf M^2\), has finite spectrum. The finite-rank physical range and point-source theorem from the attached proof now gives \(gA=B\) for each active motion. Conversely each congruence intertwines by covariance; hence (2) of the statement implies (3) and the aperture assertion. Two distinct translations cannot carry one fixed nonempty bounded body onto the same second body, since their difference would preserve a bounded set under every integer iterate.

## Relation to the preceding result

The proof uses the actual exterior Poisson ranges and the entire continuation in observation direction; neither property holds for a generic compact normal operator. Finite rotational parts include reflection and translation schemes with an infinite spatial group. The theorem does not assume the measured plane is invariant under those transformations. All the hypotheses for the preceding finite-negative-index and point-source result are reproduced in the accompanying packet.


# Underlying range theorem at all positive frequencies

# Finite sums of rigid motions intertwining physical sound-soft scattering

## Statement

Take any preassigned \(k>0\) in \(\mathbb R^3\). Let \(A,B\) be bounded smooth sound-soft solids under the original CB hypotheses. Each material is an open connected smooth one-sided domain with connected complete wall and connected own exterior. The common exterior may have bounded components. Write \(F_C\) for the *physical* far-field operator of \(C\) at \(k\), in the outgoing \(e^{ikr}/(4\pi r)\) normalization. For distinct affine Euclidean isometries \(g:x\mapsto O_gx+b_g\) define on \(Y=L^2(S^2,dS)\)
\[
 (U_g f)(\theta)=e^{-ik\theta\cdot b_g}f(O_g^t\theta),\qquad
 T=\sum_{g\in I}c_gU_g,\quad 0<|I|<\infty,\quad c_g\ne0 .
\]
The following assertions hold, including frequencies that are interior Dirichlet eigenfrequencies.

1. \(TF_A=F_BT\) if and only if \(gA=B\) for **every** \(g\in I\). No algebraic group assumption or individual invariance of the incident plane is required.
2. Suppose that \(TT^*\) has finite spectrum. This includes any such sum whose motions belong to a finite group, every scalar multiple of a unitary sum, and every sum supported on one coset \(g_0H\) of a finite group \(H\). Then either all the stated congruences hold, or \(TF_A-F_BT\) has infinite rank even after restriction to any measurable incident and any measurable observation apertures of positive area. The zero-defect assertion in part 1 also follows from zero defect on these apertures, with no finite-spectrum assumption.
3. In particular, a proposed identification of the two physical scattering problems by a finite spatial transplantation which fixes the incident angular atom \(\delta_d\) can only involve congruent bodies. Under the exact intertwining of part 1, if \(T\delta_d=\delta_d\), some \(g\in I\) has \(O_gd=d\) and \(gA=B\). If the transplantation fixes the actual outgoing column \(F_A\delta_d\) too, the common column obeys the ordinary single-motion covariance for this \(g\). If the identity motion is in \(I\) in part 1, the two physical materials coincide.

## Proof

**Boundary and angular ranges at the given frequency.** Set \(X_C=H^{1/2}(\partial C)\), \(X'_C=H^{-1/2}(\partial C)\) with the usual anti-duality, and \(G_C^{\rm out}=\mathbb R^3\setminus\bar C\). Write \(B_C:X_C\to Y\) for the far field of the outgoing solution with given Dirichlet trace. Write \(P_C:Y\to X_C\) for the trace of \(x\mapsto\int_{S^2}e^{ikx\cdot\theta}h(\theta)\,dS\), and \(S_C:X'_C\to X_C\) for the trace of the outgoing single layer with kernel \(e^{ik|x-y|}/(4\pi|x-y|)\). Exterior well-posedness gives \(F_C=-B_CP_C\). For smooth surface densities the far field of the single layer is \(\int_{\partial C}e^{-ik\theta\cdot y}\psi(y)\,dS_y\). Continuity and outgoing uniqueness therefore give \(B_CS_C=P_C^\dagger\), with \(\dagger\) denoting the boundary-duality adjoint. These statements never invert \(S_C\). In particular
\[
 H_C=-\operatorname{Re}F_C=B_C L_C B_C^*,
 \qquad L_C=(\operatorname{Re} S_C)J_C ,
 \tag{1}
\]
where \(J_C:X_C\to X'_C\) is the Hilbert Riesz identification, \(B_C^*\) is the Hilbert adjoint and the real part of the layer uses the duality adjoint. No sign or dimensional factor is suppressed in (1).

The three-dimensional static single layer on a closed smooth surface is positive coercive as a map \(H^{-1/2}\to H^{1/2}\). One can see this by the Dirichlet energy of its interior and decaying exterior fields and ellipticity of its positive symbol \(1/(2|\xi|)\): a zero energy density gives zero exterior and interior fields and hence vanishes by the normal-derivative jump. The kernel of the difference between the real Helmholtz and static layers is \((\cos(k|x-y|)-1)/(4\pi|x-y|)\), which is of pseudodifferential order at most \(-3\) on the smooth two-dimensional surface, hence compact between these spaces. Thus \(L_C\) is a bounded selfadjoint coercive operator plus a compact selfadjoint operator. There exists a positive finite-rank \(D_C\) such that \(L_C+D_C\ge a_C I>0\), for instance by lifting the part of its spectrum below half a static coercivity bound.

Let \(Q_C=|H_C|\) and \(\mathcal R_C=\operatorname{Ran} Q_C^{1/2}\). All ranges here are actual linear ranges before closure. The negative spectral space of \(H_C\) has dimension at most \(\operatorname{rank}D_C\), since (1) is nonnegative on \(\ker(D_C^{1/2}B_C^*)\). Each vector in a basis of negative eigenvectors lies in \(\operatorname{Ran} B_C\) by its eigenvalue equation. Consequently \(Q_C=H_C+2(H_C)_-\), with the second term of the form \(B_C Z_C B_C^*\) for a bounded positive finite-rank \(Z_C\); use any boundary preimages of the finitely many orthonormal eigenvectors, weighted by the negative eigenvalue moduli. We obtain
\[
 Q_C\le C_C B_CB_C^*,\qquad
 a_C B_CB_C^*\le Q_C+B_CD_CB_C^*.                         \tag{2}
\]
We use the elementary Hilbert-space range implication \(M M^*\le c N N^*\Rightarrow\operatorname{Ran}M\subset\operatorname{Ran}N\). Indeed the rule \(N^*x\mapsto M^*x\) is bounded; extend it to the closure and by zero on the orthogonal complement, then take its adjoint. Applying this argument to (2), including the two-column map \([Q_C^{1/2},B_CD_C^{1/2}]\), yields
\[
 \mathcal R_C\subset\operatorname{Ran} B_C
 \subset \mathcal R_C+\operatorname{Ran}(B_CD_C^{1/2}).                 \tag{3}
\]
The last added space is finite dimensional. All estimates apply at interior resonances.

**Transport of the ranges.** Conservation of flux for the lossless Dirichlet direct problem gives a unitary scattering operator \(V_C=I+i\beta F_C\) for a fixed nonzero real \(\beta\) at this frequency. In the present normalization \(\beta=k/(8\pi^2)\). For example, the incoming and outgoing spherical coefficients of a smooth Herglotz density in the stationary phase expansion are \(-2\pi h(-\theta)/(ik)\) and \(2\pi h(\theta)/(ik)\), with the outgoing scattered coefficient \(F_Ch/(4\pi)\) added. Green's identity gives equality of their \(L^2\) norms. Density gives an isometry and \(I+\mathrm{compact}\) has Fredholm index zero, proving surjectivity. If \(TF_A-F_BT\) is zero or has finite rank, then \(TV_A-V_BT\) has the same property, as does
\[
 V_B^*T-TV_A^*=V_B^*(TV_A-V_BT)V_A^* .
\]
It follows that \(T H_A-H_B T\) is zero or finite rank, respectively. In the exact case \(T f(H_A)=f(H_B)T\) for every continuous function on a closed interval containing the spectra, by polynomial approximation. Taking \(f(s)=\sqrt{|s|}\) gives \(T\mathcal R_A\subset\mathcal R_B\). The adjoint residual also vanishes for the reversed problem with \(T^*\), giving the reverse-direction range assertion.

In the finite-rank case, the finite negative parts above show that \(TQ_A-Q_BT\) has finite rank. We continue this paragraph under the stated finite-spectrum hypothesis. Set \(M=TT^*\). The adjoint equation and the last finite-rank relation imply \([Q_B,M]\) has finite rank. Choose \(c>\|M\|\). On the finite spectrum of \(M\), the values of \(\sqrt{c-t}\) agree with a real polynomial. Thus \(D=(cI-M)^{1/2}\) has finite-rank commutator with \(Q_B\). In particular
\[
 TQ_AT^*+D Q_BD=c Q_B+K,\qquad K=K^*,\quad \operatorname{rank}K<\infty .
\]
Indeed the two terms, modulo finite rank, equal \(Q_B M\) and \(Q_BD^2\). Both on the left are nonnegative, so \(TQ_AT^*\le c Q_B+K_+\). Apply the range argument in (2) to \([ \sqrt c Q_B^{1/2},K_+^{1/2}]\) to conclude
\[
 T\mathcal R_A\subset\mathcal R_B+E_B,\qquad \dim E_B<\infty .        \tag{4}
\]
The adjoint scattering residual with \(A,B\) reversed has finite rank by the unitary identity. Also \(T^*T\) has finite spectrum, by polar decomposition. Applying the same argument gives \(T^*\mathcal R_B\subset\mathcal R_A+E_A\). For a finite group its unitary images span a finite-dimensional unital star algebra; hence each selfadjoint element has finite spectrum, as does a unitary conjugate thereof for a coset. In the exact case (4) has already been proved with \(E_A=E_B=0\) for arbitrary \(T\) of the stipulated form.

**Interior point sources identify every individual motion.** Write \(\phi_y(\theta)=e^{-ik\theta\cdot y}\). If \(y\in A\), the outgoing fundamental solution with pole \(y\) is smooth on \(G_A^{\rm out}\) and on its boundary, so \(\phi_y\in\operatorname{Ran}B_A\). Equations (3) and (4) give a single finite-dimensional space \(N\subset Y\), independent of \(y\), such that
\[
                   T\operatorname{Ran}B_A\subset\operatorname{Ran}B_B+N.
 \tag{5}
\]
Suppose an active motion \(g_1\) maps a point of \(A\) outside \(\bar B\). Take a ball \(W\Subset A\) whose \(g_1\)-image is outside \(\bar B\). Choose more than \(\dim N\) points \(y_j\in W\) with all the \(gy_j\) distinct and off \(\partial B\), for all \(g\in I\). For a new point, coincidence of two distinct affine isometries is confined to a proper affine subspace, the finitely many preimages of earlier image points are singletons, and the preimages of the wall are smooth closed nowhere-dense surfaces. Removing this finite union leaves a nonempty open subset of \(W\). Now
\[
                T\phi_{y_j}=\sum_{g\in I}c_g\phi_{g y_j}.
\]
By (5) the cosets of these clouds in \(Y/\operatorname{Ran}B_B\) span a space of dimension at most \(\dim N\). A linear relation modulo that range gives coefficients \(a_j\), at least one nonzero, for which the summed cloud is exactly in \(\operatorname{Ran}B_B\). There would thus be a homogeneous outgoing exterior solution on all \(G_B^{\rm out}\) with the far field of \(\sum_{j,g}a_jc_g\Phi_k(\cdot,g y_j)\). Rellich's lemma and unique continuation identify the solutions on \(G_B^{\rm out}\) minus the finite set of exterior poles; this punctured open set stays connected in three dimensions. At \(g_1y_j\) for a nonzero \(a_j\) there is a genuine uncancelled monopole singularity while the exterior solution is smooth. This contradiction proves \(gA\subset\bar B\). The open set \(gA\) is contained in \(\operatorname{int}\bar B=B\) by smooth one-sidedness.

Apply the preceding argument to \(T^*=\sum\bar c_g U_{g^{-1}}\) for the reversed problem. It gives \(g^{-1}B\subset A\). Together these inclusions give \(gA=B\) for every active motion. Conversely covariance of the direct problem under the Euclidean motion gives \(U_g F_A=F_{gA}U_g\). This follows either by transforming every Herglotz field as \(u(g^{-1}x)\), or by the translated outgoing asymptotics. Summing proves exact equality whenever the congruences hold.

**Apertures and the single incident direction.** The far kernel of a smooth sound-soft body is jointly real analytic in the two directions. For instance \(e^{ikd\cdot x}\) as a trace on its bounded wall depends analytically on local coordinates of \(d\), the direct solution operator is bounded linear, and its far field is a Green representation with observation exponentials on a fixed enclosing sphere. The same holds under all the motions and phases above. On positive-area observation and input apertures, a finite-rank kernel of rank at most \(n\) is a sum of \(n\) tensor products almost everywhere, so its \((n+1)\)-point evaluation determinants vanish almost everywhere on the Cartesian product of the apertures. Each determinant is real analytic on the connected product of \(2(n+1)\) spheres. Its zero set has positive measure there, hence it vanishes identically. The full kernel then has rank at most \(n\): choose a nonsingular evaluation matrix of the maximal size at most \(n\); every column is its corresponding linear combination of these columns by expanding the augmented determinant with one additional row and column. The identically zero kernel is included. This proves both aperture statements.

Finally \(U_g\delta_d=e^{-ik (O_gd)\cdot b_g}\delta_{O_gd}\). To obtain the coefficient one at \(d\) in \(T\delta_d\), some active motion must satisfy \(O_gd=d\). Exact intertwining acts on this distribution by its smooth kernel, so simultaneous fixing of the angular atom and its physical outgoing column implies \(F_B\delta_d=F_A\delta_d\). For the indicated motion carrying \(A\) to \(B\), the identity reads
\[
 F_B(\theta;d)=e^{ik(d-\theta)\cdot b_g}\,F_A(O_g^t\theta;d).
\]
The identity motion yields the stated equality of materials whenever it is present.

## Provenance and scope

The archived transplantation argument in SPRINT-10D, B01, secondary attempts, treats an abstract failure to fix the outgoing vector and excludes a planar-stabilizer Sunada construction under elementwise preservation of the incident wave. The conclusion above instead uses physical boundary-to-far-field ranges to identify each actual spatial motion. Equality of two physical columns alone does not supply an intertwiner. The original exceptional pair and the construction of an admissible pure-plane pair continue to require investigation.

The boundary-to-far-field factorization and the Hilbert range implication are standard. The proof above supplies the finite defect at interior eigenfrequencies and the multi-pole argument used here. See [Kirsch and Grinberg, *The simplest cases: Dirichlet and Neumann boundary conditions*](https://academic.oup.com/book/8363/chapter-abstract/154039276) and [R. G. Douglas, *On majorization, factorization, and range inclusion of operators on Hilbert space*](https://doi.org/10.1090/S0002-9939-1966-0203464-1).
