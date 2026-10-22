# D2 continuation02 — actual hidden-fluid difference and complete cross-source

AUTHOR-UNVERIFIED working derivation. Same Stage08, original model/account/Goal; the old time stop is cancelled by the current direct human instruction. No native submission, descendants, physical counterpair, or mathematical computation. Earlier bodies are preserved.

## First actual formulas

Let C be ANY bounded connected component of G1 intersection G2, and put

\[
w=U_1-U_2\quad\hbox{on }C,\qquad Lw=0,\qquad L=\Delta+k^2.
\tag{C2.1}
\]

On an original wall-1 face B1 of its boundary, w=-U2; on a wall-2 face B2, w=U1. Both original fields vanish on shared wall points. The component-outward normal on an exclusive wall-j face is n=-nu_j. Consequently the exact full energy identity is

\[
\begin{split}
Q_C(w)&:=\int_C(|\nabla w|^2-k^2|w|^2)\\
&=\Re\int_{B_1}(\overline{U_2}q_1-\overline{U_2}\partial_{\nu_1}U_2)
 +\Re\int_{B_2}(\overline{U_1}q_2-\overline{U_1}\partial_{\nu_2}U_1)\\
&=Q_C(U_1)+Q_C(U_2)+2\Re A_C,
\qquad A_C:=\int_{B_1}q_1\overline{U_2}
              =\int_{B_2}U_1\overline{q_2}.
\end{split}
\tag{C2.2}
\]

The last equality is the complete mixed Green identity. In nonsmooth component geometry all boundary expressions are initially the weak conormal forms defined by their volume Green formulas; a face representation and all shared-wall terms will be audited below. Nothing identifies U1 and U2 inside C. The real cross-source 2 Re A_C is not omitted or presumed positive.

For the compact actual zero-extension difference h=1_G1 U1-1_G2 U2, the same candidate pairing gives

\[
Q_{\mathbb R^3}(h)=2\Re\sum_C A_C.
\tag{C2.3}
\]

The material-difference contributions remain in the left side. Their cancellation against the two separate component self-energies is paid by the actual filled-domain eigenfield identities below, never by equality in hidden fluid.

## 1. Scope and complete component boundaries

Keep exactly the original obstacles and the coefficient-one p=exp(ik d.x) of PROBLEM.md. Write nu_j for the material-outward normal and qj=partial_nu_j Uj. Assume equality of the complete complex far fields.

Accepted fact **4cd51a75ed22d09d**, statement parts 1 and 6 and proof Sections 0, 1, 7, supplies the following entrance: U1=U2 on the unbounded common fluid E; Oj=Gj minus closure(E) is bounded; uj=Uj|Oj belongs to H_0^1(Oj) and solves Luj=0 variationally; Wj=1_Gj Uj is locally Lipschitz; and h=W1-W2 is compactly supported H^1 with Lh=q1 delta_Gamma1-q2 delta_Gamma2. Accepted **edce6d1507222d53**, proof Section 2, supplies the actual original-source representations used in Section 7 below. Neither fact supplies the hidden-source sign sought here. The binding of 84c2acee94fbc236 was read for scope only; that theorem/proof is not a premise of this continuation.

Put M1=G1 intersection D2, M2=G2 intersection D1, and let H be the union of ALL bounded common-fluid components C. Up to wall sets of volume zero, Oj=Mj disjoint union H. There are at most countably many C, since each contains a rational point. No finite-component hypothesis is made.

Boundary(C) is contained in Gamma1 union Gamma2. Indeed, a ball away from the two walls lies entirely in one material/fluid cell; if it meets C in common fluid, the connected ball lies in C. Thus H^2(boundary C) is finite. We use finite-perimeter Gauss-Green on the reduced boundary partial-star C with OUTWARD normal n, without asserting smoothness or Lipschitz regularity of the whole C.

The precise standard input is Chen--Torres, *Divergence-measure fields: Gauss-Green formulas and normal traces*, author PDF, printed pp.3--4, formula (4), and p.7, Theorem 2: the latter gives uniformly perimeter-bounded interior approximations under H^2(boundary C minus C^0)<infinity. Passing to the distributional variation bound gives finite perimeter of C. Formula (4) applies to Lipschitz vector fields; the PDF's inward normal accounts for its opposite sign. These statements and hypotheses were actually read. Source: https://www.math.purdue.edu/~torresm/pubs/Notices_20190429.pdf . A local copy is in sources/CHEN_TORRES_GAUSS_GREEN.pdf.

The vector fields used below extend smoothly as FUNCTIONS to a neighborhood of closure(C), by the smooth own-wall extensions of U1 and U2. No PDE is asserted for these auxiliary extensions in material. A cutoff outside an enclosing ball supplies the compactly supported Lipschitz fields for Gauss-Green; their divergence is evaluated only within C, where both original PDEs hold.

Decompose partial-star C modulo surface-null sets into

\[
B_{1,C}=\partial^*C\cap(\Gamma_1\setminus\Gamma_2),\quad
B_{2,C}=\partial^*C\cap(\Gamma_2\setminus\Gamma_1),\quad
B_{12,C}=\partial^*C\cap\Gamma_1\cap\Gamma_2.
\tag{C2.4}
\]

On Bj, n=-nu_j. On B12 both Uj vanish. Almost everywhere there, n=-nu1=-nu2: transverse intersections have surface measure zero; at a common tangent point with opposite own-fluid halfspaces, the common fluid has density zero by the first-order graph expansions, and hence has no reduced boundary there. With the same own-fluid side the local common fluid is an epigraph of the maximum of two smooth graphs. It is locally connected and has the stated outward normal. Thus a shared face is counted ONCE; its later Rellich pressure is not deleted.

The same local argument shows that a reduced face is incident to at most one common-fluid component, up to surface-null sets. All sums of face integrals below are therefore absolutely convergent: the original fields and the finite orders of derivatives used are bounded on a fixed compact part of their own closed exteriors, and the original walls have finite area. Volume sums converge by disjointness. No component or critical zero is removed.

For a formulation independent of the auxiliary smooth extensions, if Lf=0 on C define the weak conormal form for eta in H^1(C) by

\[
\mathcal N_C(f)[\eta]
=\int_C(\nabla f\cdot\nabla\overline\eta-k^2f\overline\eta).
\tag{C2.5}
\]

It vanishes on eta in H_0^1(C), so it descends to the full trace quotient. For the actual smooth restrictions, Gauss-Green represents it by integral_partial-star-C (partial_n f) bar(eta), with the faces in C2.4. This preserves any rough contact set through the complete weak formulation, rather than postulating a smooth component boundary.

## 2. Ordinary Green pairing and the actual cross-source

Use forms linear in the first entry and set

\[
Q_C(f,g)=\int_C(\nabla f\cdot\nabla\bar g-k^2 f\bar g),
\qquad P_C=\int_C U_1\overline{U_2}.
\tag{C2.6}
\]

The two full Green integrations give

\[
Q_C(U_1,U_2)
=-\int_{B_1}q_1\overline{U_2}
=-\int_{B_2}U_1\overline{q_2}=-A_C,
\qquad \int_{B_2}q_2\overline{U_1}=\overline{A_C}.
\tag{C2.7}
\]

The shared-face integrands vanish HERE because each has an undifferentiated zero field. The complete actual difference data are

\[
\begin{array}{c|cc}
 &w&\partial_n w\\ \hline
B_1&-U_2&-q_1+\partial_{\nu_1}U_2\\
B_2& U_1&q_2-\partial_{\nu_2}U_1\\
B_{12}&0&r_1-r_2
\end{array}
\qquad r_j=\partial_n U_j.
\tag{C2.8}
\]

Substitution in Q_C(w)=Re integral bar(w) partial_n w proves C2.2. There is no inverse of a Dirichlet operator and no division by a field or a density. If this actual w has zero complete boundary trace and a nonzero component in ker(-Delta_C,D-k^2), that component has Q_C=0 and remains present. Consequently this energy cannot be credited with coercivity on the allowed resonant channel without a further argument. This is a test of the inference, not a physical counterpair construction.

U2 on B1 is the actual second own-exterior trace, not a free Dirichlet datum. C2.7 provides conjugate symmetry but no sign on Re A_C. Neither U2=0 on B1 nor U1=0 on B2 may be inserted.

Let Nj=integral_Oj |Uj|^2. Testing each accepted filled equation by uj gives Q_Oj(Uj)=0 and integral_Oj |grad Uj|^2=k^2 Nj. Combining ALL regions gives

\[
\begin{split}
Q(h)&=Q_{M_1}(U_1)+Q_{M_2}(U_2)+\sum_C Q_C(w)\\
&=Q_{O_1}(U_1)+Q_{O_2}(U_2)+2\Re\sum_C A_C
=2\Re\sum_C A_C.
\end{split}
\tag{C2.9}
\]

This proves the early C2.3. Directly testing the compact distributional source gives the independent sign check

\[
Q(h)=-\Re\langle\mu,\bar h\rangle
=\Re\int_{\Gamma_1}q_1\overline{W_2}
 +\Re\int_{\Gamma_2}q_2\overline{W_1}.
\tag{C2.10}
\]

The other field is zero on exposed E faces by equality and continuity, zero in its own material as a zero extension, and zero on shared walls. Only the hidden B1/B2 faces survive. H^1 trace duality justifies this test; global H^2 regularity of h is not used.

## 3. The specific hidden current in C1.24

Retain the previous P=K^2T, K=(a cross x).grad, T=partial_d-ik, with fixed unit a perpendicular to d. On C define

\[
m=(U_1+U_2)/2,\quad w=U_1-U_2,\qquad
\mathcal J(f,g)=\overline{Pg}\nabla f-f\nabla\overline{Pg}.
\tag{C2.11}
\]

Exact polarization gives J1-J2=J(w,m)+J(m,w), so the complete hidden term is

\[
I_H(\chi)=-\sum_C\int_C\nabla\chi\cdot
\{\overline{Pm}\nabla w-w\nabla\overline{Pm}
 +\overline{Pw}\nabla m-m\nabla\overline{Pw}\}.
\tag{C2.12}
\]

This is a mixed expression in mean and difference, not Q_C(w) or a difference-field square. With fixed chi, exchanging labels reverses it. That algebra rules out reading a sign directly from the formal expression; it does not establish a no-go theorem for signs on the actual constrained physical class.

For completeness write Pj=PUj. Since div(J1-J2)=0 in C, I_C(chi)=-integral_partial-star-C chi (J1-J2).n. Its full face densities are

\[
\begin{array}{ll}
B_1:&-q_1\overline{P1}+\partial_{\nu_1}U_2\overline{P2}
                   -U_2\partial_{\nu_1}\overline{P2},\\
B_2:&-\partial_{\nu_2}U_1\overline{P1}
                   +U_1\partial_{\nu_2}\overline{P1}+q_2\overline{P2},\\
B_{12}:&r_1\overline{P1}-r_2\overline{P2}.
\end{array}
\tag{C2.13}
\]

Prior C1.14--C1.17 supplies the own-wall Pj traces. Cross traces on the OTHER wall are genuine smooth traces of its own solution and remain in C2.13. Applying P distributionally to the zero extension h would additionally differentiate its wall sources; it cannot be replaced silently by these piecewise classical derivatives. All P uses here are within the actual fluid.

The ordinary sign attempt stops at the actual cross-source A_C and the full mixed load C2.12. The next test is a different, nonconserved full pairing.
