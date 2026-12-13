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
