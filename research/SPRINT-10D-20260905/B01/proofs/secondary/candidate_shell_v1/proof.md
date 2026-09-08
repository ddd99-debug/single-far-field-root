# Scope and external-result boundary

This candidate proves a quantitative obstruction to deforming a radial nonuniqueness example toward the required plane wave. It treats two explicitly separated spherical bands, not alternative A of the original problem.

The following standard results are used with these exact hypotheses.

1. **Exterior scattering and Rellich.** For a bounded smooth sound-soft obstacle with connected exterior and a smooth entire Helmholtz incident field, there is a unique outgoing scattered solution. In three dimensions it is \(O(r^{-1})\) uniformly at infinity. Two outgoing Helmholtz fields whose full complex far fields agree coincide on the unbounded connected component where both are defined. Primary source: Rainer Kress, *Uniqueness and numerical methods in inverse obstacle scattering*, Section 1, equations (1.1)–(1.4) and the named Rellich lemma (citing [7, Theorem 2.13]). paper_id: Kress, Uniqueness and numerical methods in inverse obstacle scattering; theorem_id: Section 1, named Rellich lemma; arXiv id: not applicable. Source: https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/kress-sapporo1.pdf. The extracted local text was read. Here all fields are scalar acoustic fields, all boundary conditions are Dirichlet, and the relevant exteriors are connected.
2. **Unique continuation.** A solution of \((\Delta+k^2)v=0\) on a connected open set is real analytic and, if zero on a nonempty open subset, zero everywhere. This follows from real analyticity of harmonic functions applied to \(e^{ks}v(x)\), which is harmonic in one additional real coordinate \(s\).
3. **Variational Dirichlet spectrum.** On a bounded open set \(O\), the Dirichlet form with domain \(H^1_0(O)\) has discrete eigenvalues counted with multiplicity. Its second eigenvalue is the infimum, over two-dimensional subspaces, of the largest Rayleigh quotient on that subspace. Extension by zero proves \(\lambda_2(O)\ge\lambda_2(A)\) when \(O\subset A\). Equivalently it is the infimum of the Rayleigh quotient on the orthogonal complement of a first eigenfunction when that first eigenvalue is simple. Compactness follows from zero extension into a ball and compact Sobolev embedding there.
4. **Spherical and interval eigenvalues.** For \(f\in H^1(\mathbb S^2)\) with spherical mean zero, \(\int_{\mathbb S^2}|\nabla_{\mathbb S^2}f|^2\ge2\int_{\mathbb S^2}|f|^2\). The spherical harmonic eigenvalues are \(\ell(\ell+1)\), so 2 is the first nonconstant value. The Dirichlet interval eigenvalues for length \(L\) are \(n^2\pi^2/L^2\).

Items 2–4 are elementary standard facts, stated at the strength used. No universal single-incidence uniqueness theorem is assumed.

# definition def:illumination

## statement

For fixed \(k>0\), \(d\in\mathbb S^2\), and \(t\in[0,1]\), define
\[
q_t(x)=(1-t)j_0(k|x|)+t e^{ikx\cdot d},
\qquad j_0(s)=\sin s/s,\quad j_0(0)=1.
\]
These are smooth entire Helmholtz fields. For an admissible obstacle \(D\), write \(U_{D,t}=q_t+w_{D,t}\), with \(w_{D,t}\) outgoing and \(U_{D,t}=0\) on \(\partial D\).

# lemma lem:phase-independence

## statement

For \(t>0\), the real and imaginary parts of \(U_{D,t}\) are real-linearly independent on every nonempty open subset of the connected exterior of \(D\).

## proof

Suppose \(a\operatorname{Re}U_{D,t}+b\operatorname{Im}U_{D,t}=0\) locally, with \(a,b\) real. Unique continuation extends this throughout the exterior. Along \(x=s d\), as \(s\to+\infty\), the spherical incident term and the outgoing field are \(O(s^{-1})\), so
\[
t(a\cos(ks)+b\sin(ks))=O(s^{-1}).
\]
The sequences \(s=2\pi n/k\) and \(s=(2\pi n+\pi/2)/k\) give \(ta=tb=0\). Since \(t>0\), \(a=b=0\). ∎

# lemma lem:annular-second-eigenvalue

## statement

If \(0<a<b\) and \(A_{a,b}=\{x\in\mathbb R^3:a<|x|<b\}\), then
\[
\lambda_2(A_{a,b})\ge
\min\left\{\frac{4\pi^2}{(b-a)^2},
\frac{\pi^2}{(b-a)^2}+\frac2{b^2}\right\}.
\]

## proof

Use the unitary change \(v(r,\omega)=r f(r,\omega)\) to \(L^2((a,b)\times\mathbb S^2,dr\,d\omega)\). Integration by parts, first on smooth compactly supported functions and then by density, gives
\[
\int_{A_{a,b}}|\nabla f|^2=
\int_a^b\int_{\mathbb S^2}
\left(|\partial_r v|^2+r^{-2}|\nabla_{\mathbb S^2}v|^2\right)d\omega\,dr,
\qquad \|f\|_2^2=\|v\|_2^2.
\]
The first interval Poincare inequality gives the ground eigenvalue \(\pi^2/(b-a)^2\), attained by \(v_0(r,\omega)=\sin(\pi(r-a)/(b-a))\). Equality requires angular constancy and the first interval eigenfunction, so this eigenvalue is simple.

For \(v\perp v_0\), split \(v=\bar v+v^\perp\) into the spherical average and a function of zero spherical mean at every radius. Norms and energies split orthogonally. The radial function \(\bar v\) is orthogonal to the first interval eigenfunction, so its quotient is at least \(4\pi^2/(b-a)^2\). For \(v^\perp\), the first interval inequality and the spherical inequality give
\[
\int\left(|\partial_r v^\perp|^2+r^{-2}|\nabla_{\mathbb S^2}v^\perp|^2\right)
\ge\left(\frac{\pi^2}{(b-a)^2}+\frac2{b^2}\right)\|v^\perp\|_2^2.
\]
The variational characterization on the orthogonal complement of the ground eigenfunction proves the bound. ∎

# lemma lem:explicit-shell-gap

## statement

For \(k>0\) and \(\varepsilon=1/100\), put
\[
A=\left\{x:\frac{\pi-\varepsilon}{k}<|x|<
\frac{2\pi+\varepsilon}{k}\right\}.
\]
Then \(\lambda_2(A)>k^2\).

## proof

Scaling the preceding bound reduces this to
\[
\frac{4\pi^2}{(\pi+2\varepsilon)^2}>1,\qquad
\frac{\pi^2}{(\pi+2\varepsilon)^2}+\frac2{(2\pi+\varepsilon)^2}>1.
\]
Since \(3<\pi<4\), \(\pi/(\pi+2\varepsilon)>150/151\) and \(2\pi+\varepsilon<9\). The first expression exceeds \(4(150/151)^2>1\). The second exceeds
\[
(150/151)^2+2/81>1,
\]
where the last inequality is \(2\cdot22801>301\cdot81\), or \(45602>24381\). ∎

# theorem thm:radial-shell-isolation

## statement

Fix any \(k>0\) and \(d\in\mathbb S^2\), and let \(\varepsilon=1/100\). Suppose \(D_1,D_2\) are bounded open sets with \(C^\infty\) boundaries and connected exteriors satisfying
\[
B_{(\pi-\varepsilon)/k}\subset D_1\subset B_{(\pi+\varepsilon)/k},
\qquad
B_{(2\pi-\varepsilon)/k}\subset D_2\subset B_{(2\pi+\varepsilon)/k}.
\]
No connectedness of the obstacles or their boundaries is assumed. For every \(t\in(0,1]\), their physical sound-soft scattered fields for the same incident field
\[
q_t(x)=(1-t)\frac{\sin(k|x|)}{k|x|}+t e^{ikx\cdot d}
\]
(with the continuous value at \(x=0\)) have different full complex far fields. This includes the coefficient-one plane wave at \(t=1\).

In contrast, at \(t=0\) the particular obstacles \(D_1=B_{\pi/k}\) and \(D_2=B_{2\pi/k}\) have exactly the same, identically zero, far field for that common spherical incident wave.

## proof

The radius inequalities imply \(\overline{D_1}\subset D_2\), with positive distance between their boundaries. The common exterior is therefore exactly the connected exterior \(G_{D_2}\). Suppose the far fields agree for some \(t>0\). Rellich gives \(U_{D_1,t}=U_{D_2,t}\) on \(G_{D_2}\).

Put \(O=D_2\setminus\overline{D_1}\), a nonempty bounded open set with smooth boundary because the two smooth compact boundaries are disjoint. It may be disconnected. The total field \(U_{D_1,t}\) solves the homogeneous Helmholtz equation in \(O\). It vanishes on \(\partial D_1\) by its boundary condition and on \(\partial D_2\) by continuity from the common exterior. Its real and imaginary parts therefore belong to \(H^1_0(O)\) and solve the Dirichlet eigenvalue equation at \(k^2\).

They are independent by Lemma lem:phase-independence, since \(O\) is a nonempty open subset of the connected exterior \(G_{D_1}\). Their real span has dimension two and Rayleigh quotient \(k^2\) on every nonzero member. The variational principle gives \(\lambda_2(O)\le k^2\).

The assumed containments imply \(O\subset A\) for the annulus of Lemma lem:explicit-shell-gap. Thus
\[
\lambda_2(O)\ge\lambda_2(A)>k^2,
\]
a contradiction.

For \(t=0\), \(q_0=j_0(k|x|)\) vanishes on both spheres of radii \(\pi/k\) and \(2\pi/k\). The outgoing field \(w=0\) solves either exterior problem, hence is the physical scattered field by uniqueness. Both far fields are identically zero. These balls are distinct and admissible, but their incident wave in this last assertion is spherical, not the terminal plane wave. ∎
