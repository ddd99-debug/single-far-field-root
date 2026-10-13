# D2 continuation03 — complete hidden-component source and a coercive forced test

AUTHOR / UNVERIFIED. Same sub20, same Stage08. This resumes the transport-interrupted continuation02; it does not replace the objective or start a new stage. No native submission, descendants, mathematical computation, or physical counterpair search.

The exact old partial proof is preserved verbatim in `CARRIED_C2_PROOF.md`. It carries C2.1–C2.13, including the preliminary geometry argument, and is part of the recovery record. The present body restates the needed equations and completes/audits them. Corrections or strengthened justifications below take precedence over the old draft, without editing it.

## Early formulas saved before completing the response analysis

For each actual bounded connected component C of G1 intersect G2, set w=U1-U2, m=(U1+U2)/2, and qj=partial_nu_j Uj. The outward component normal on an exclusive wall-j face is -nu_j. Keep every hidden component; equality of the two fields is used only on the unbounded common component E.

With Q_C(f,g)=integral_C(grad f dot grad bar(g)-k^2 f bar(g)),

\[
A_C=\int_{B_{1,C}}q_1\overline{U_2}
    =\int_{B_{2,C}}U_1\overline{q_2}
    =-Q_C(U_1,U_2),\qquad
Q(h)=2\Re\sum_C A_C,
\tag{C3.1}
\]

where h=1_G1 U1-1_G2 U2 is the actual compact H^1 relative field. Write Vj=Sj qj for the original full single-layer source. Then

\[
A_C=\int_{B_{1,C}}q_1\bar p-\int_{B_{1,C}}q_1\overline{V_2}
   =\int_{B_{2,C}}p\overline{q_2}-\int_{B_{2,C}}V_1\overline{q_2}.
\tag{C3.2}
\]

The coefficient of p is exactly one. These are evaluations on the original physical fields, not equations for free densities.

Here is the distinct nonconserved test, fixed for the rest of this continuation. For any tau>0 let A_C^D be the variational Dirichlet Laplacian and

\[
s_\tau=k^2+\tau^2,\quad R_\tau=(A_C^D+\tau^2)^{-1},\quad
z_C=R_\tau w,\quad v_C=w-s_\tau z_C.
\tag{C3.3}
\]

The inverse is of a strictly positive operator constructed by its coercive form, not a nonresonance assumption at k. The test has zero weak Dirichlet trace and the full actual forcing

\[
Lz_C=s_\tau z_C-w.
\tag{C3.4}
\]

For a_tau(f,g)=integral_C(grad f dot grad bar(g)+tau^2 f bar(g)), v_C is the unique a_tau-harmonic lift of the actual full trace of w. Orthogonality gives the exact positive identity

\[
\mathcal E_{\tau,C}(w):=a_\tau(w,w)
=a_\tau(v_C,v_C)+s_\tau^2\langle R_\tau w,w\rangle
\ge \tau^2\|w\|_{L^2(C)}^2.
\tag{C3.5}
\]

All k-resonant coefficients are retained in the positive term. The complete spectral, boundary-source, mixed-current and material-region accounting follows below; positivity alone is not a separating source bound.

## 1. Fixed inputs, actual geometry, and lawful boundary formulas

Inner products in this body are linear in the first argument: <f,g>_C=integral_C f bar(g). The notation A_C always denotes the cross-source scalar; A_C^D denotes the Dirichlet operator. The fields, walls, material-outward normals and fixed unit plane are exactly those of PROBLEM.md. Assume the two original complete complex far fields agree. Accepted fact **4cd51a75ed22d09d**, statement parts 1 and 6 and proof Sections 0, 1 and 7, was freshly obtained by native fact_get(with_proof=true) and the cited proof sections actually read. It gives equality on E, bounded filled open sets O_j=G_j minus closure(E), their actual eigenfields u_j in H_0^1(O_j), and the compact relative field and full wall source. Accepted **edce6d1507222d53**, proof Sections 0 and 2 actually read, gives smoothness up to each own wall and

\[
V_j(x)=\int_{\Gamma_j}\frac{e^{ik|x-y|}}{4\pi|x-y|}q_j(y)\,dS_y,
\quad U_j=p-V_j\ (x\in G_j),\quad
Lh=\mu=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}.
\tag{C3.6}
\]

No source inverse, freely selected q_j, or continuation of a physical field through material is used. Let M1=G1 intersect D2, M2=G2 intersect D1, and H be the union of all bounded common-fluid components. Up to original wall sets of volume zero, O_j=M_j disjoint union H. The components C are at most countable, by choosing a distinct rational point in each. All lie in a fixed enclosing ball.

### 1.1 Finite perimeter proved in the actual geometry

The boundary of each C is contained in S=Gamma1 union Gamma2. A point outside S has a ball in one material/fluid cell; if that ball meets C in common fluid, it is connected common fluid and belongs to C. Thus it cannot contain a boundary point of C. S has finite surface area and a uniformly bounded tubular-neighborhood volume: for sufficiently small epsilon,

\[
|\{x:\operatorname{dist}(x,S)<\epsilon\}|\le c_S\epsilon.
\tag{C3.7}
\]

To see this directly, cover each compact smooth embedded wall by finitely many normal charts. Their normal-coordinate Jacobians are bounded on a fixed two-sided collar. Integration over a thickness 2epsilon, and summation of this finite cover, proves the bound. The union bound handles intersections of the two collars.

Put rho_epsilon(x)=min(1,dist(x,C^c)/epsilon) on C and zero off C. This is a globally Lipschitz compactly supported function, tends to 1_C in L1, and its gradient is supported in the epsilon-strip of boundary(C). Its total gradient integral is at most c_S, by C3.7. For every compactly supported C1 vector field F, integration by parts for rho_epsilon and passage to the L1 limit give

\[
\left|\int_C\operatorname{div}F\right|\le c_S\|F\|_\infty.
\tag{C3.8}
\]

The distributional derivative of 1_C is therefore a finite Radon measure: C has finite perimeter. This supplies the required hypothesis without assuming that C is Lipschitz, piecewise smooth, has finitely many faces, or has transverse intersections.

The precise external Gauss–Green input now used is Chen–Torres, *Divergence-measure fields: Gauss-Green formulas and normal traces*, author PDF, printed pp.3–4, equations (2)–(4). Formula (4) applies to Lipschitz vector fields on finite-perimeter sets. Their normal points inward; our n points outward. The local PDF from continuation02 was reopened as text, including these pages and printed p.7 Theorem 2. Theorem 2 is a consistency check on the old draft; C3.7–C3.8 give our independent perimeter proof. Source URL: https://www.math.purdue.edu/~torresm/pubs/Notices_20190429.pdf . Only the stated finite-perimeter theorem is imported; its general divergence-measure trace theory is not presumed to identify arbitrary Sobolev traces here.

The actual fields and all finite derivatives used are smooth up to their own original walls and bounded on the enclosing closed own-exterior pieces. For the finite-perimeter theorem they admit finite-order C^r extensions as functions near closure(C). For example, in a smooth normal coordinate t>=0 on the fluid side, define for t<0 the extension sum_(ell=1)^(r+1) c_ell U(y,-ell t), where the constants solve sum c_ell(-ell)^m=1 for 0<=m<=r. The Vandermonde system is invertible, and derivatives through order r match at t=0. A partition of unity and a collar cutoff complete the extension. Take r>=6 here. This is solely a function extension for integration; no Helmholtz equation in material is asserted. Apply Gauss–Green to the resulting C1 vector fields with an outer cutoff equal to one on closure(C). Their divergence is evaluated in C, where both actual equations hold.

### 1.2 All wall types and multiplicities

Decompose the reduced boundary, modulo surface-null sets, into B1,C on Gamma1 minus Gamma2, B2,C on Gamma2 minus Gamma1, and B12,C on both walls. On Bj,C the outward component normal is -nu_j. At a transverse wall intersection the intersection is locally a smooth curve and has H2 measure zero; a countable chart cover treats all such points. At a tangent point with opposite fluid normals, the common fluid is trapped between two graphs with a common first jet. Its volume in a ball of radius r is o(r^3), so it has density zero and cannot belong to the reduced boundary of C. At a tangent point with the same fluid normal, common fluid is locally the epigraph of the maximum of the two smooth graph functions. In a sufficiently small cylinder it is connected, and its blow-up is that same fluid halfspace. Thus at almost every shared reduced face,

\[
n=-\nu_1=-\nu_2,\qquad U_1=U_2=0.
\tag{C3.9}
\]

The same local connectivity at every exclusive or same-side shared reduced face shows that it is incident to at most one common-fluid component. Consequently the reduced faces of different C do not overlap in positive surface measure. In particular sum_C H2(partial-star C)<=H2(S), and all face integrals below are absolutely summable. The integrands consist of bounded actual finite derivatives on S. Disjointness also gives absolute convergence of volume sums. Opposite-side tangencies are handled by the finite-perimeter theorem, not by adding or removing an unproved corner term.

For arbitrary eta in H1(C), homogeneous f in H1(C) has the **weak** conormal

\[
\mathcal N_C(f)[\eta]=Q_C(f,\eta).
\tag{C3.10}
\]

It vanishes on H_0^1(C), hence depends only on the full quotient H1(C)/H_0^1(C). A face formula is claimed only when eta is an actual smooth restriction or an explicitly smooth test, where the preceding extension and Gauss–Green argument applies. In particular we do **not** infer a classical surface trace for every H1 function, spectral eigenfunction, or resolvent output on a possibly cuspidal C. This qualifies the overly broad possible reading of the face-representation sentence following C2.5. Every later rough-domain spectral boundary pairing uses C3.10 or its inhomogeneous counterpart, so no such extra trace theorem is needed.

## 2. Complete original Cauchy data and the evaluated cross-source

On the three face types the actual difference data are

\[
\begin{array}{c|cc}
 &w&\partial_n w\\ \hline
B_{1,C}&-U_2&-q_1+\partial_{\nu_1}U_2\\
B_{2,C}& U_1&q_2-\partial_{\nu_2}U_1\\
B_{12,C}&0&r_1-r_2
\end{array}
\quad r_j=\partial_n U_j=-q_j\ \hbox{on }B_{12,C}.
\tag{C3.11}
\]

Thus these are not zero Dirichlet data on a hidden component. For the individual fields the conormals are: U1 has -q1 on B1 and -partial_nu2 U1 on B2; U2 has -partial_nu1 U2 on B1 and -q2 on B2; both have r_j on B12. Green in C, justified above, gives

\[
Q_C(U_1,U_2)=-\int_{B_{1,C}}q_1\overline{U_2}
            =-\int_{B_{2,C}}U_1\overline{q_2}=-A_C.
\tag{C3.12}
\]

The shared face vanishes in this particular pairing because it contains an undifferentiated zero field. It will not be deleted from differentiated fluxes. Expanding Q_C(U1-U2) now gives the full real identity

\[
Q_C(w)=Q_C(U_1)+Q_C(U_2)+2\Re A_C.
\tag{C3.13}
\]

Substitution of C3.6 into C3.12 gives C3.2, the promised explicit cross-source with its entire unit-plane term. In particular the two terms in either expression in C3.2 cannot be bounded independently and then declared to have a favorable relative sign. Their correlation belongs to the actual original pair.

Let N_j=integral_Oj |U_j|^2 and P_H=sum_C integral_C U1 bar(U2). The accepted filled equations give Q_Oj(Uj)=0. Therefore the complete material-plus-hidden sum is

\[
\begin{split}
\|h\|_2^2&=N_1+N_2-2\Re P_H,\\
Q(h)&=Q_{M_1}(U_1)+Q_{M_2}(U_2)+\sum_C Q_C(w)
     =2\Re\sum_C A_C.
\end{split}
\tag{C3.14}
\]

No term from M1, M2 or H was set to zero separately. As a sign check, the compact source equation gives

\[
Q(h)=-\Re\langle\mu,\bar h\rangle
=\Re\int_{\Gamma_1}q_1\overline{W_2}
 +\Re\int_{\Gamma_2}q_2\overline{W_1},\quad W_j=\mathbf1_{G_j}U_j.
\tag{C3.15}
\]

On an E-adjoining exclusive face the other field is zero by equality on E and continuity; inside the other material its zero extension is zero. At a shared wall both are zero. Only the hidden exclusive-face terms survive, yielding exactly 2 Re sum A_C. This is H1 trace duality on the original smooth walls, not an H2 claim for h.

## 3. The whole C1.24 mixed load, with its source and all faces

Retain precisely P=K^2T, T=d dot grad-ik and K=(a cross x) dot grad, with fixed unit a perpendicular to d. This is the old C1 operator, not a new incidence. Both K and T commute with L, and Pp=0. Put z_j=PU_j=-PV_j and

\[
\mathcal J(f,g)=\overline{Pg}\nabla f-f\nabla\overline{Pg},\qquad
J_j=\mathcal J(U_j,U_j).
\]

With m=(U1+U2)/2 and w=U1-U2, exact polarization, not a positivity claim, yields

\[
J_1-J_2=\overline{Pm}\nabla w-w\nabla\overline{Pm}
       +\overline{Pw}\nabla m-m\nabla\overline{Pw}.
\tag{C3.16}
\]

Every quantity is explicitly source matched:

\[
w=V_2-V_1,\quad m=p-\tfrac12(V_1+V_2),\quad
Pw=PV_2-PV_1,\quad Pm=-\tfrac12(PV_1+PV_2).
\tag{C3.17}
\]

Although p cancels from w, it remains in m and its gradient. For each real smooth compactly supported chi define

\[
I_C(\chi)=-\int_C\nabla\chi\cdot(J_1-J_2).
\tag{C3.18}
\]

Its complete boundary evaluation is minus the integral of chi times these densities:

\[
\begin{array}{ll}
B_{1,C}:&-q_1\bar z_1+(\partial_{\nu_1}U_2)\bar z_2
                    -U_2\partial_{\nu_1}\bar z_2,\\
B_{2,C}:&-(\partial_{\nu_2}U_1)\bar z_1
                    +U_1\partial_{\nu_2}\bar z_1+q_2\bar z_2,\\
B_{12,C}:&r_1\bar z_1-r_2\bar z_2.
\end{array}
\tag{C3.19}
\]

In particular the shared-face differentiated flux remains. For completeness the old own-wall expressions needed here are restated. For X=a cross x, delta=d dot nu, kappa=X dot nu, H_Gamma=div_Gamma nu, set

\[
\mathsf A=X_T\cdot\nabla_\Gamma,\quad
\mathsf B=-\operatorname{div}_\Gamma(\kappa\nabla_\Gamma)-k^2\kappa,
\quad \mathsf C=\mathsf A-H_\Gamma\kappa.
\]

Starting with f0=delta q and g0=d_T dot grad_Gamma q-H_Gamma delta q-ikq, the full own-wall pair (z,partial_nu z) is

\[
\binom{f_2}{g_2}
=\begin{pmatrix}\mathsf A&\kappa\\\mathsf B&\mathsf C\end{pmatrix}^{\!2}
 \binom{\delta q}{d_T\cdot\nabla_\Gamma q-H_\Gamma\delta q-ikq}.
\tag{C3.20}
\]

Each operator differentiates every coefficient to its right. This is C1.14–C1.17, whose complete proof was reread; it has no division by q and retains curvature and density zeros. Cross-wall derivatives in C3.19 are the actual derivatives of p-V_j on that other wall, from within C, and are not replaced by own-wall values.

Whenever a derivative of V_j is taken at a wall, it means the limit of the actual fluid derivative, justified by U_j=p-V_j in the interior and smoothness of U_j up to its own wall. No unjustified differentiation under a singular boundary layer integral is being used.

The entire body source of a cutoff test is also explicit. Let

\[
C_{\chi,j}=L(\chi z_j)=2\nabla\chi\cdot\nabla z_j+(\Delta\chi)z_j.
\]

The product rule and Gauss–Green give the exact component equality

\[
I_C(\chi)=\int_C\bigl(U_1\overline{C_{\chi,1}}-U_2\overline{C_{\chi,2}}\bigr)
-\int_{\partial^*C}\bigl(U_1\bar z_1-U_2\bar z_2\bigr)\partial_n\chi.
\tag{C3.21}
\]

The last boundary term is generally nonzero on exclusive faces. It is not lawful to keep the cutoff body and omit that term on C. Finally the whole original comparison, restating C1.24, is

\[
\begin{split}
\mathcal L(\chi)&=\int_{\Gamma_1}\chi q_1\bar f_{2,1}
                 -\int_{\Gamma_2}\chi q_2\bar f_{2,2}\\
&=-\int_{M_1}\nabla\chi\cdot J_1
  +\int_{M_2}\nabla\chi\cdot J_2+\sum_C I_C(\chi).
\end{split}
\tag{C3.22}
\]

This is an exact cross-source object for E1 to consume. It is not a cross-interface layer-matrix analysis. Everything canceled in E is common there; no bounded C was identified with E.

## 4. A distinct nonconserved coercive pairing and its entire Green work

Fix tau>0, and write s=s_tau=k^2+tau^2. One may take **tau=k** throughout, so no independent parameter selection is needed. This is a mathematical elliptic test, not another physical frequency or measurement. On each actual C let

\[
a_{\tau,C}(f,g)=\int_C(\nabla f\cdot\nabla\bar g+\tau^2 f\bar g),
\qquad \mathcal E_{\tau,C}(f)=a_{\tau,C}(f,f).
\tag{C3.23}
\]

This is an inner product equivalent to H1(C). Its restriction to H_0^1(C) constructs the positive operator A_C^D+tau^2 by the Riesz theorem. For f in L2(C), R_tau f is the unique element of H_0^1(C) satisfying a_tau(R_tau f,eta)=<f,eta> for all eta in H_0^1(C). It belongs to Dom(A_C^D), and the inverse has L2 norm at most tau^-2. This construction never inverts A_C^D-k^2 on its kernel. Compact resolvent and the full eigenbasis on an arbitrary bounded open C are exactly the variational construction in accepted 4cd51a75ed22d09d, proof Section 0.

For any actual homogeneous field f on C (in particular w,m,U1,U2,Pw,Pm), define

\[
z_f=R_\tau f,\qquad v_f=f-sz_f.
\tag{C3.24}
\]

Because Q_C(f,eta)=0 for eta in H_0^1(C), a_tau(f,eta)=s<f,eta>. Hence a_tau(v_f,eta)=0 and f-v_f is in H_0^1(C). The quotient trace [v_f]=[f] is the **actual full** trace in H1(C)/H_0^1(C). Thus v_f is the unique minimum-a_tau-energy lift of that trace. Its construction does not assume that reduced-face values characterize the whole quotient. The test z_f has zero full weak trace and

\[
(-\Delta+\tau^2)z_f=f,\qquad Lz_f=sz_f-f,\qquad Lv_f=sv_f.
\tag{C3.25}
\]

Both terms sz_f and -f in its forcing are retained. The first is the response to the second; neither may be deleted to produce a sign. Orthogonality to H_0^1(C) gives

\[
\boxed{\mathcal E_{\tau,C}(f)
=\mathcal E_{\tau,C}(v_f)+s^2\langle R_\tau f,f\rangle_C.}
\tag{C3.26}
\]

Here <R_tau f,f>=a_tau(z_f,z_f)>=0, and it is strictly positive for f nonzero. This executes the promised coercive pairing; it is not another conserved K,T flux. It gives a positive component contribution for every actual nonzero w, including any pure Dirichlet-resonant part.

For completeness, define the weak conormal of any y in H1(C) with Ly in L2(C) by

\[
\mathcal B_C(y)[\eta]=Q_C(y,\eta)+\langle Ly,\eta\rangle_C.
\tag{C3.27}
\]

It annihilates H_0^1(C) by the distributional equation and density. It agrees with the outward normal flux when the smooth-face formula is justified, but that representation is not assumed for z_f. Since Q_C(f,z_f)=0, Hermitian symmetry gives Q_C(z_f,f)=0. The **entire** Green body and boundary work of the forced test is consequently

\[
\mathfrak b_C(f):=\langle Lz_f,f\rangle_C
=\mathcal B_C(z_f)[f]
=s\langle R_\tau f,f\rangle_C-\|f\|_2^2.
\tag{C3.28}
\]

No term containing the original conormal is secretly discarded: z_f has exactly zero weak trace, so its pairing with the conormal of f is zero. The remaining trace is the original nonzero [f]; for f=w it is precisely C3.11, hence source matched through C3.2 and C3.17. The full conormal data of f re-enter Q_C(f) as follows. Since [v_f]=[f],

\[
\begin{split}
\mathcal N_C(f)[v_f]&=\mathcal N_C(f)[f]=Q_C(f),\\
Q_C(f)&=\mathcal E_{\tau,C}(v_f)+s\mathfrak b_C(f).
\end{split}
\tag{C3.29}
\]

To check the second line, a_tau(f,v_f)=E_tau(v_f), while <f,v_f>=||f||^2-s<R_tau f,f>=-b_C(f). Thus the positive lift contribution is accompanied by the explicitly evaluated signed source work s b_C(f). This is the precise cost that a sign argument must still pay.

## 5. Complete Dirichlet response, every resonance, and the actual cross term

Let e_n be a complete L2-orthonormal Dirichlet eigenbasis on C, with all multiplicities, A_C^D e_n=lambda_n e_n. Write f_n=<f,e_n>, v_n=<v_f,e_n>. Let Pi_C be the projection on the **entire** eigenspace lambda=k^2, and a_f=Pi_C f. The test and lift have exact expansions

\[
z_f=\sum_n\frac{f_n}{\lambda_n+\tau^2}e_n,\qquad
v_n=\frac{\lambda_n-k^2}{\lambda_n+\tau^2}f_n.
\tag{C3.30}
\]

The first series converges in the graph norm of A_C^D. At every k-resonant index v_n=0, while f_n is retained unchanged in a_f.

Here is the full compatibility statement, including its converse. For any prescribed full quotient trace g, let v be its a_tau-harmonic lift. This lift exists for every quotient class: H_0^1(C) is closed in the equivalent a_tau Hilbert norm, so orthogonal projection of any representative onto its complement gives the unique minimizing representative. A homogeneous f in H1(C) with [f]=g exists if and only if

\[
\Pi_C v=0
\quad\Longleftrightarrow\quad
\mathcal N_C(e)[v]=0\quad\hbox{for every }e\in\ker(A_C^D-k^2).
\tag{C3.31}
\]

Indeed Q_C(e,v)=a_tau(e,v)-s<e,v>=-s<e,v>. Necessity also follows by testing the actual homogeneous f against every e in H_0^1(C). For sufficiency set

\[
R'_C=(A_C^D-k^2)^{-1}(1-\Pi_C),\qquad
f=v+sR'_C v+a,\quad a\in\ker(A_C^D-k^2).
\tag{C3.32}
\]

The notation R'_C denotes only the complementary spectral sum; it exists because g_C=dist(k^2,spec(A_C^D) minus {k^2})>0 on this fixed bounded C. It is never a whole-space nonresonant inverse, and no uniform g_C over components is assumed. The complement series converges in the graph norm, since lambda/|lambda-k^2| is bounded on that fixed complement. As Lv=sv and L(R'_C v)=-v, C3.32 solves Lf=0 and has the required trace. Conversely f-v belongs to the Dirichlet domain and satisfies (A_C^D-k^2)(f-v)=sv, proving that these are all solutions. This proves necessity and sufficiency for every resonant vector, not just one compatibility scalar.

The remaining a is **not freely reset for the physical solution**. Its full conormal equation is

\[
\mathcal N_C(f)[\eta]
=Q_C(v,\eta)+sQ_C(R'_C v,\eta)+Q_C(a,\eta)
\quad(\eta\in H^1(C)).
\tag{C3.33}
\]

For U_j the left side has precisely the original Cauchy values listed after C3.11, tested against smooth restrictions, and the full weak extension C3.10. For any f that occurs here its actual a is simply Pi_C f from those original fields. In particular

\[
(a_{U_j})_n=\int_C(p-V_j)\bar e_n,
\quad (a_w)_n=\int_C(V_2-V_1)\bar e_n,
\quad (a_m)_n=\int_C\bigl(p-\tfrac12(V_1+V_2)\bigr)\bar e_n
\quad(\lambda_n=k^2).
\tag{C3.34}
\]

The kernel conormal map is injective: if a in the full kernel has Q_C(a,eta)=0 for every eta in H1(C), its H1 zero extension solves L a_tilde=0 on all R3. It is compactly supported. Its continuous Fourier transform vanishes off |xi|=k by (k^2-|xi|^2) hat(a_tilde)=0, hence also on that sphere by continuity; thus a=0. Therefore the full Cauchy equations retain and determine any compatible resonant coefficients. No classical conormal of an individual rough-domain eigenfunction was assumed in this argument.

### 5.1 Actual signed and positive component values

The complete nonconserved body from C3.28 is the absolutely convergent signed sum

\[
\boxed{\mathfrak b_C(f)=\sum_n
\frac{k^2-\lambda_n}{\lambda_n+\tau^2}|f_n|^2.}
\tag{C3.35}
\]

The coefficient has both signs when the spectrum straddles k^2. Its resonant value is zero, with no deletion of that vector. A gap-free bound is

\[
-\|f\|^2\le\mathfrak b_C(f)
\le\frac{k^2-\lambda_1(C)}{\lambda_1(C)+\tau^2}\|f\|^2,
\quad |\mathfrak b_C(f)|\le\max(1,k^2/\tau^2)\|f\|^2.
\tag{C3.36}
\]

The upper coefficient can itself be negative; no favorable spectral location is imposed. At tau=k, the last bound is |b_C(f)|<=||f||^2. Meanwhile C3.26 evaluates the **positive** full contribution as

\[
\boxed{\mathcal E_{\tau,C}(f)
=\mathcal E_{\tau,C}(v_f)
+s^2\sum_{\lambda_n\ne k^2}
 \frac{\lambda_n+\tau^2}{(\lambda_n-k^2)^2}|v_n|^2
+s\|a_f\|^2.}
\tag{C3.37}
\]

This displays every kernel contribution, every complementary response, and every actual trace cost. In particular for f=w the last term is s||Pi_C(U1-U2)||^2; it is not zero merely because Green's real-frequency form vanishes on a Dirichlet eigenfunction. The direct lower estimate E_tau,C(w)>=tau^2||w||^2 also holds, and E_tau,C(w)=0 forces w=0 on C. These conclusions require no corner regularity, no nonresonance and no missing wall value. They do not say that equal exterior data force this positive number to be zero.

One may, on a fixed C only, bound the complementary response by

\[
\mathcal E_{\tau,C}(f)
\le\mathcal E_{\tau,C}(v_f)
+s^2(g_C^{-1}+s g_C^{-2})\|v_f\|^2+s\|a_f\|^2.
\tag{C3.38}
\]

The estimate follows from (lambda+tau^2)/(lambda-k^2)^2 <=1/g_C+s/g_C^2. We do not sum this bound over infinitely many C with an unproved uniform gap; the exact positive values and the gap-free bounds below are summable directly from the actual fields.

### 5.2 Explicit full Green response for A_C

Let v_j=v_(U_j) be the lifts of the two **original** quotient traces. Their face values are respectively zero on B1 and U1 on B2, and U2 on B1 and zero on B2, with zero values on the shared face; the full quotient is retained at contact sets. Both obey all of C3.31. For any two compatible homogeneous fields f,g, C3.32 and a_tau-orthogonality give

\[
Q_C(f,g)=a_{\tau,C}(v_f,v_g)-s\langle v_f,v_g\rangle_C
-s^2\langle R'_C v_f,v_g\rangle_C.
\tag{C3.39}
\]

For an explicit check, put eta_f=f-v_f and eta_g=g-v_g. They lie in H_0^1, Q_C(eta_f,eta_g)=s<v_f,eta_g>, and the remaining cross terms reduce to -s<eta_f,v_g>. The resonant term <a_f,v_g> is zero by C3.31. This proves the formula without taking an illicit eigenbasis expansion of the H1 energy of a nonzero-trace lift.

Therefore the promised **evaluated cross-source** is

\[
\boxed{A_C=-a_{\tau,C}(v_1,v_2)
+s\langle v_1,v_2\rangle_C
+s^2\sum_{\lambda_n\ne k^2}
\frac{(v_1)_n\overline{(v_2)_n}}{\lambda_n-k^2}.}
\tag{C3.40}
\]

The signed series is absolutely convergent on each fixed C, bounded by g_C^-1||v1||||v2||. Both low and high eigenvalues remain. It agrees with the original unit-plane expressions C3.2, not with a freely chosen pair of lift data. The homogeneous resonant coefficients disappear from this bilinear scalar exactly because both complete boundary traces satisfy every compatibility condition. They remain in C3.33–C3.34 and in the positive energy C3.37; they were not set to zero. This is the componentwise PDE/Green interface handed to E1, without duplicating E1's cross-interface layer matrix.

For later summation a bound requiring no spectral gap is stronger operationally than estimating each term of C3.40:

\[
|A_C|=|Q_C(U_1,U_2)|
\le c_\tau\sqrt{\mathcal E_{\tau,C}(U_1)\mathcal E_{\tau,C}(U_2)},
\qquad c_\tau=\max(1,k^2/\tau^2).
\tag{C3.41}
\]

It follows by Cauchy–Schwarz applied to the gradient and mass pairs. This provides a concrete actual-source norm bound, but not a favorable sign on Re A_C.

## 6. Sum of all components, material costs, and the complete mixed bound

Write E_tau,A(f)=integral_A(|grad f|^2+tau^2|f|^2) for any of the actual bounded regions. The positive norm of the compact relative field decomposes without an interface regularity assumption:

\[
\begin{split}
\mathcal E_\tau(h)
&=\mathcal E_{\tau,M_1}(U_1)+\mathcal E_{\tau,M_2}(U_2)
  +\sum_C\mathcal E_{\tau,C}(w)\\
&=\mathcal E_{\tau,M_1}(U_1)+\mathcal E_{\tau,M_2}(U_2)
+\sum_C\left[\mathcal E_{\tau,C}(v_w)
+s^2\sum_{\lambda_n\ne k^2}\frac{\lambda_n+\tau^2}{(\lambda_n-k^2)^2}|(v_w)_n|^2
+s\|a_w\|^2\right]\\
&=s\bigl(N_1+N_2-2\Re P_H\bigr)+2\Re\sum_C A_C.
\end{split}
\tag{C3.42}
\]

The second line is a sum of positive actual values, including every resonance; the last line retains the signed full cross-source and every material contribution through N1,N2. Each equality follows from C3.14 and C3.37. Finite total energy proves summability of all the positive spectral terms, even if C are infinite and g_C tend to zero. Also E_tau,Oj(Uj)=sN_j by the filled eigen-equation. Thus C3.41 gives the finite gap-free estimate

\[
\sum_C|A_C|\le c_\tau\sqrt{\mathcal E_{\tau,H}(U_1)\mathcal E_{\tau,H}(U_2)}
\le c_\tau s\sqrt{N_1N_2}.
\tag{C3.43}
\]

At tau=k this is sum|A_C|<=2k^2 sqrt(N1 N2). The signed Green version of the same accounting is

\[
2\Re\sum_C A_C=Q_{M_1}(U_1)+Q_{M_2}(U_2)
+\sum_C\left[\mathcal E_{\tau,C}(v_w)+s\mathfrak b_C(w)\right].
\tag{C3.44}
\]

Here the entire nonconserved source is the evaluated C3.35, not an unnamed defect. Material real-frequency energies are not presumed positive. The resonant mass remains in the positive version C3.42 even though its contribution to C3.44 is zero. If there is no hidden fluid, the empty sums are zero and C3.42 reduces to E_tau(h)=s(N1+N2); this makes no claim that those filled masses vanish.

There is also a direct complete bound for the mixed load C3.22. For any H1 fields f,z on C, Cauchy–Schwarz, then the two-dimensional vector inequality, give

\[
\begin{split}
\left|\int_C\nabla\chi\cdot(\bar z\nabla f-f\nabla\bar z)\right|
&\le\|\nabla\chi\|_\infty
(\|z\|\|\nabla f\|+\|f\|\|\nabla z\|)\\
&\le\frac{\|\nabla\chi\|_\infty}{\tau}
\sqrt{\mathcal E_{\tau,C}(f)\mathcal E_{\tau,C}(z)}.
\end{split}
\tag{C3.45}
\]

Applying this to the two terms of C3.16 and then summing by Cauchy–Schwarz over C gives

\[
\boxed{\left|\sum_C I_C(\chi)\right|
\le\frac{\|\nabla\chi\|_\infty}{\tau}
\left[\sqrt{\mathcal E_{\tau,H}(w)\mathcal E_{\tau,H}(Pm)}
+\sqrt{\mathcal E_{\tau,H}(m)\mathcal E_{\tau,H}(Pw)}\right].}
\tag{C3.46}
\]

All four energies have the full Dirichlet/Green response C3.24–C3.37 on each C: P commutes with L, so no exception is needed for Pw or Pm. Their actual input is exactly C3.17, with the original unit p present in m. No uncontrolled corner trace occurs in this volume estimate. The energies are finite because these are bounded restrictions of the smooth actual fields and their fixed finite derivatives. A version with energies restricted to support(grad chi) is also immediate from the same inequality; no omitted transition region is intended.

Finally applying C3.45 to the two material terms in C3.22 gives the **whole** mixed-load bound

\[
\boxed{\begin{split}
|\mathcal L(\chi)|\le\frac{\|\nabla\chi\|_\infty}{\tau}\bigl[&
\sqrt{\mathcal E_{\tau,M_1}(U_1)\mathcal E_{\tau,M_1}(PU_1)}
+\sqrt{\mathcal E_{\tau,M_2}(U_2)\mathcal E_{\tau,M_2}(PU_2)}\\
&+\sqrt{\mathcal E_{\tau,H}(w)\mathcal E_{\tau,H}(Pm)}
+\sqrt{\mathcal E_{\tau,H}(m)\mathcal E_{\tau,H}(Pw)}\bigr].
\end{split}}
\tag{C3.47}
\]

Every quantity is a specified functional of original p,q1,q2 and the actual regions, via C3.6 and C3.17. For example E_tau,Mj(Uj)=integral_Mj(|grad(p-Vj)|^2+tau^2|p-Vj|^2), while PUj=-PVj. This finite estimate does not import extra Cauchy measurements. It is not asserted to be small enough for the original-pair exclusion target. Equality of the given far fields supplies no upper bound here that can be replaced by zero, and the constant positive energy in C3.42 is not a contradiction.

## 7. Exact frontier and next executable input

This continuation completes C2 rather than restarting it. The new mathematical work is: a direct finite-perimeter and face-incidence proof in the actual two-wall geometry; the full source evaluation C3.2 and full mixed load C3.16–C3.22; a different forced coercive test with fully evaluated signed body C3.35; the complete Dirichlet compatibility and response including every resonant conormal C3.31–C3.34; its positive actual component value C3.37; and the summed cross-source and whole mixed bounds C3.40–C3.47. These are author derivations, not accepted facts.

The first unpaid implication is an **independent original-pair restriction strong enough on the combined signed source** in C3.40/C3.44 or on the full right side of C3.22. Positivity of E_tau(w), the compatible Dirichlet response, and the finite bound C3.47 do not provide that restriction. In particular the signed source b_C(w) in C3.35 is already exactly the cost of this nonconserved test; its negative spectral part and both material terms cannot be discarded. We have not obtained a source upper bound by a strict separating threshold, and have not proved that equal far fields force h=0.

The concrete unused next input is E1's full original cross-interface Cauchy relation for q1,q2. It can be inserted into **this specified scalar**, not an unspecified A_C: the right side of C3.40 with v_j=U_j-s R_tau U_j and U_j=p-S_jq_j, together with C3.33 for the actual resonant coefficients. For the higher mixed test the exact consumer is C3.22 using the four source fields C3.17, with C3.46 as a gap-free bound for its hidden part and C3.47 for the whole load. E1 must retain correlation with the two material terms; a bound on an isolated positive component does not close the original-pair comparison. That layer-matrix substitution is deliberately left to the separately assigned E1 role.

No general impossibility theorem for other pairings is claimed. N, X, CB and SC remain OPEN. This is a substantive proof boundary for the assigned componentwise test, not a wall-clock or quota stopping decision. All new output remains AUTHOR/UNVERIFIED and needs the existing main/worker acceptance process before it may be used as a fact.

Scope/novelty check: a fresh follow-up fact_search returned cebbd3205314890e. Its full accepted statement was read solely for overlap assessment: it concerns a polynomial test in an exact cosine/strict-slope collar and its complete filled resonant/complementary compensation. This body does not reprove or resubmit that accepted conditional result. Positive shifted resolvents, trace lifts, the Fredholm alternative and Cauchy–Schwarz are standard mechanisms, not claimed new principles. The output here is their complete evaluated use on each actual hidden nonzero-trace component and its original-source sum, beyond the stopped C2 derivation. This yields no new uniqueness restriction by itself.
