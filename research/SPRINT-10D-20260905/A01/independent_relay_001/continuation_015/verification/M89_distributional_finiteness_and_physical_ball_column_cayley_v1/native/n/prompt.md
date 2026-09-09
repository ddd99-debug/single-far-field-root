Run_id: 20260909T161610Z_e047879c9156. Statement: # Full distributional reduction and stronger physical-column operator countermodel

This combined theorem has two independent parts with their COMPLETE statements
and proofs below. Part A is the actual C015 native theorem (both its full-class
physical finite-dimensional necessary reduction and its weaker abstract model).
Part B is the stronger root Cayley construction completed by an independent
mathematical auditor. No former PASS or candidate hypothesis is a premise.

Both fix the same original k>0,d in S2. In the physical reduction g=delta_d is
EXACTLY the coefficient-one plane wave. Part A's auxiliary operator example
uses normalized area mu=dS/(4pi); Part B uses ordinary area dS. They are
separate explicit constructions; their operators, constant-density symbols
and Hilbert inner-product conventions are not identified across parts. Delta_d
always means evaluation at d, independent of a reference measure. Neither
abstract construction is asserted to be a second obstacle. Part B's common
column is the true sound-soft radius1/k ball column with its displayed exact
operator normalization k/(2pi). This reference radius is a property of this
auxiliary construction, not an assumption replacing the original obstacle
class in Part A or in the Goal. No optional retained M86 result is used.

## Part A: complete native statement

# Distributional common-data spaces and an exact regularity obstruction

RH_MODE=RETHLAS_ONLY. This is a scoped author candidate for the controller's separate fresh verifier. It does not resolve original alternative A or B. The required model/effort is gpt-6-astra / ultra; effective backend identity is UNVERIFIED.

Fix exactly the original k>0 and d∈S². An admissible obstacle is a bounded open subset of R³ with C-infinity one-sided boundary and connected exterior G_D=R³\closure(D). Neither the obstacle nor its boundary is required to be connected.

For an arbitrary complex distribution g∈D'(S²), define the auxiliary entire incident field
\[
H_g(x)=\langle g(\omega),e^{ikx\cdot\omega}\rangle .
\]
Let U_{D,g}=H_g+u^s_{D,g} be the unique sound-soft total field with outgoing scattered part. This extension of illumination is an analysis device only. The exact original incident field is H_{\delta_d}(x)=e^{ikx\cdot d}, with coefficient one.

## Claim I: a full-class finite-dimensional necessary structure

For any two distinct admissible obstacles D_1,D_2, define
\[
\mathcal K(D_1,D_2)=
\{g\in\mathcal D'(S^2):
u^\infty_{D_1,g}(\hat x)=u^\infty_{D_2,g}(\hat x)
\text{ for every }\hat x\in S^2\}.
\]
Let E be the unbounded component of G_1∩G_2. There is an index j and a nonempty bounded connected component C of G_j\closure(E). For any such choice the linear map
\[
g\longmapsto U_{D_j,g}|_C
\]
injects \(\mathcal K(D_1,D_2)\) into the complex weak Dirichlet eigenspace
\[
\mathcal E_{k^2}(C)=
\{v\in H^1_0(C;\mathbb C):
\int_C\nabla v\cdot\nabla\bar\phi
=k^2\int_Cv\bar\phi\quad(\phi\in H^1_0(C;\mathbb C))\}.
\]
Consequently \(\dim_{\mathbb C}\mathcal K(D_1,D_2)
\leq\dim_{\mathbb C}\mathcal E_{k^2}(C)<\infty\).
No smoothness of ∂C, common-exterior connectivity, nesting, simplicity, size bound, or additional measured incidence is assumed.

In particular, the original equality hypothesis for this fixed pair is exactly
\(\delta_d\in\mathcal K(D_1,D_2)\).
Finite dimensionality alone does not exclude this membership.

## Claim II: exact counterexample to the proposed abstract regularity bridge

For this same prescribed d, there exist different unitary operators S_1,S_2 on \(L^2(S^2,d\mu)\), where \(d\mu=dS/(4\pi)\), with all of the following properties:

1. Each \(S_j-I\) has a real-analytic complex-valued integral kernel on \(S^2\times S^2\), has infinite rank, and is injective on \(L^2\).
2. Each kernel is symmetric under transposition and invariant under simultaneous antipodal reflection. In particular its kernel A obeys \(A(\theta,\omega)=A(-\omega,-\theta)\).
3. The extensions to distributions satisfy
\[
\ker_{\mathcal D'}(S_2-S_1)
=\operatorname{span}_{\mathbb C}\{\mu,\delta_d,\delta_{-d}\}.
\]
Here \(\mu\) also denotes the distribution defined by normalized area, equivalently the constant function one.
4. Both have the same nonzero response to the prescribed delta input:
\[
(S_1-I)\delta_d=(S_2-I)\delta_d=(e^i-1)\mu .
\]
The same identity holds for \(\delta_{-d}\). Every delta direction has a nonzero response under either \(S_j-I\).
5. The operators are constructed from a nonnegative self-adjoint real-analytic smoothing generator T of norm less than one and the constant projection P:
\(S_1=e^{iP}e^{iT}\), \(S_2=e^{iP}e^{2iT}\), with \(PT=TP=0\).

Thus a finite-dimensional distributional common-data kernel, analytic smoothing, unitarity, this reciprocity identity, infinite rank and individual \(L^2\) injectivity still do not imply smoothness of its nullvectors or exclusion of \(\delta_d\).

These are auxiliary angular operators. No admissible obstacles realizing them are constructed. They are not an original-target counterexample.

## First open original implication

For two distinct admissible physical sound-soft obstacles, the complete physical boundary conditions must imply
\[
\delta_d\notin\mathcal K(D_1,D_2).
\]
The candidate proves the finite-dimensional reduction and refutes an abstract shortcut to this implication. It does not prove the implication or construct a physical violation.



## Part B: complete stronger Cayley statement

# Cayley countermodel with an exact physical ball column

Complete author-side theorem for independent verification, 2026-09-10. This is an abstract operator construction. It does not assert a second physical obstacle, an inverse-obstacle uniqueness theorem, or completion of the original Goal.

Fix arbitrary k>0 and d in S2. All sphere integrals use ordinary area measure, of total 4pi. Distributions are complex-linear functionals on smooth test functions, with a regular density f acting by integral f phi. A kernel acts on distributions in its second variable; delta_d therefore represents the coefficient-one plane exp(ik x·d). Let Y_lm be area-orthonormal spherical harmonics and let j_l,y_l be the standard real spherical Bessel and Neumann functions.

Define the real spectral operator R1 by

    r_l=-j_l(1)/y_l(1),   R1 Y_lm=r_l Y_lm.

Let T have explicit kernel exp(eta·omega-1)/(4pi). Define f_±=(I+iR1)^(-1)delta_(±d) on distributions, using the inverse whose existence is part of the theorem. Set

    e1=Re f_+, e2=Re f_-, e3=Im f_+, e4=Im f_-,
    Jc=sum_{a=1}^4 c_a e_a,
    J*u=(e1(u),e2(u),e3(u),e4(u)) on smooth u,
    B=J*TJ,
    E=span_C{e1,e2,e3,e4},
    K=T-TJB^(-1)J*T.

For every t>0 define

    R2=R1+tK,
    C_j=(I+iR_j)^(-1),
    S_j=(I-iR_j)C_j,
    A_j=(S_j-I)/i=-2R_j C_j,        j=1,2.

**Theorem.** All these definitions are well posed and have the following properties.

1. Every r_l is strictly positive. R1 and R2 are bounded positive self-adjoint real operators on L2 with jointly real-analytic kernels. For every nonzero f in D'(S2), the well-defined quadratic form conjugate(f)(R_j f) is strictly positive; hence both R_j are injective on D'. Strict positivity here is not a coercive lower bound.
2. The four real distributions e_a are complex-linearly independent. The matrix B is real symmetric positive definite. K is real, positive on all distribution quadratic forms, jointly analytic, antipodally invariant, and infinite rank, with exact kernel ker_D'K=E. Its L2 kernel is span_C{e3,e4}.
3. Both (I+iR_j) and (I-iR_j) are continuous automorphisms of D'. Their inverses equal identity plus analytic smoothing. Each A_j is an analytic smoothing operator on D', injective on that entire space, compact and infinite rank on L2. Each S_j is unitary on L2; A_j is normal there and satisfies

       A_j-A_j*=i A_j*A_j.

   The full kernels of S_j and the resolvents include the identity-delta term; only their smoothing corrections have analytic kernels. Their unitarity is not being attributed to A_j.
4. The analytic kernels satisfy

       A_j(eta,omega)=A_j(omega,eta)=A_j(-omega,-eta),

   so exact reciprocity holds. No assertion that A_j is real is made.
5. The exact ordered identity, without assuming R1 commutes with K or R2, is

       A2-A1=-2t (I+iR2)^(-1) K (I+iR1)^(-1)

   on all D'. The operators A1 and A2 are distinct; their difference has infinite rank and exactly the four-dimensional distribution kernel

       ker_D'(A2-A1)=(I+iR1)E.

   This space contains delta_d and delta_-d. Its L2 intersection is the two-dimensional analytic span of (I+iR1)e3 and (I+iR1)e4. In particular its finite dimension does not force its elements to be smooth densities, despite the individual operators being injective on D'.
6. Let F_ball(eta,omega) be the complete physical far field of the sound-soft ball B_(1/k)(0), with unit incident exp(ik x·omega) and normalization s(r eta)=e^(ikr)F_ball(eta,omega)/r+O(r^-2). Then the entire operator A1 is exactly

       A1=(k/(2pi))F_ball,

   and

       A2 delta_d=A1 delta_d=(k/(2pi))F_ball(·,d),
       A2 delta_-d=A1 delta_-d.

   The common columns are nonzero. Indeed every individual column A_j delta_omega is nonzero, by injectivity on D'. Define F_j=(2pi/k)A_j if the unnormalized far-field convention is desired: F1 is the complete physical ball operator and F2 has the exact same physical coefficient-one d-column.

These assertions give an explicit counterexample to the inference that joint analyticity, reciprocity, normality with unitary optical structure, individual distribution injectivity, and a finite-dimensional distributional difference kernel exclude equality for a singular plane-wave density. The common measured column is a genuine physical ball column. Realization of the whole second operator F2 by an admissible obstacle is not asserted or established. No optional M86 theorem or nonrealizability corollary is included. The original unrestricted inverse-obstacle problem remains unresolved by this theorem.
. Proof:
# Full distributional reduction and stronger physical-column operator countermodel

This combined theorem has two independent parts with their COMPLETE statements
and proofs below. Part A is the actual C015 native theorem (both its full-class
physical finite-dimensional necessary reduction and its weaker abstract model).
Part B is the stronger root Cayley construction completed by an independent
mathematical auditor. No former PASS or candidate hypothesis is a premise.

Both fix the same original k>0,d in S2. In the physical reduction g=delta_d is
EXACTLY the coefficient-one plane wave. Part A's auxiliary operator example
uses normalized area mu=dS/(4pi); Part B uses ordinary area dS. They are
separate explicit constructions; their operators, constant-density symbols
and Hilbert inner-product conventions are not identified across parts. Delta_d
always means evaluation at d, independent of a reference measure. Neither
abstract construction is asserted to be a second obstacle. Part B's common
column is the true sound-soft radius1/k ball column with its displayed exact
operator normalization k/(2pi). This reference radius is a property of this
auxiliary construction, not an assumption replacing the original obstacle
class in Part A or in the Goal. No optional retained M86 result is used.

## Part A: complete native proof

# Definitions and exact dependency boundary

This proof establishes Claims I and II in STATEMENT.md. It does not establish the original terminal theorem.

Distributions act complex-linearly on smooth test functions. We identify an \(L^2(S^2,\mu)\) function f with the distribution \(\phi\mapsto\int f\phi\,d\mu\). The conjugate distribution is \(\bar g(\phi)=\overline{g(\bar\phi)}\). The measure \(\mu=dS/(4\pi)\) is identified with the constant function one. All Sobolev zero-boundary spaces are defined as closures of compactly supported smooth functions, not by a trace assertion on a possibly irregular boundary.

We use these classical foundations with the exact indicated scopes.

- For a bounded smooth obstacle with connected exterior, any smooth Dirichlet data admit a unique outgoing exterior Helmholtz solution at each real k>0. This holds for disjoint obstacle components and requires no interior nonresonance. The solution is smooth up to each original boundary on compact sets. Interior homogeneous constant-coefficient Helmholtz solutions are real analytic and satisfy unique continuation on connected open sets.
- An outgoing Helmholtz solution outside a ball with zero full complex far field is zero outside that ball. A proof is given below by radial separation.
- Smooth functions on S² have real spherical-harmonic expansions converging in every \(C^N\) norm; distributions have harmonic coefficients of at most polynomial growth. The real harmonics \(Y_{\ell m}\) can be orthonormalized for \(\mu\), with \(Y_{00}=1\), parity \((-1)^\ell\), and addition formula
\(\sum_mY_{\ell m}(\theta)Y_{\ell m}(\omega)=(2\ell+1)P_\ell(\theta\cdot\omega)\).
Here \(P_\ell(1)=1\). The addition formula follows from rotational invariance of the degree-\(\ell\) projector and its trace. Smooth convergence follows by applying powers of \(1-\Delta_{S^2}\) to obtain arbitrarily rapid coefficient decay. Derivatives of each degree grow only polynomially on the real sphere.
- Lipschitz composition obeys the weak Sobolev chain rule. Functions in \(H^1\) with compact support inside an open set can be approximated there by smooth mollifications. Zero extensions of \(H^1_0(C)\) functions to a containing cube belong to \(H^1_0\) of that cube, by their defining approximants.
- A bounded nonnegative compact self-adjoint operator has an orthonormal spectral decomposition, with real nonnegative eigenvalues tending to zero. Continuous functions of such an operator are defined by this decomposition; bounded self-adjoint exponentials are unitary.

A public source for the exact ball-exterior Rellich statement is Colton–Kress, *Looking Back on Inverse Scattering Theory*, paper_id=OWP-2017-24, theorem_id=Lemma 2.1, DOI 10.14760/OWP-2017-24, arXiv id not used. In its standing notation, a local \(H^1\) outgoing Helmholtz solution outside a bounded domain with connected \(C^2\) boundary, at real k>0, whose complete far field vanishes is zero in that exterior. Its only imported instance here has the domain equal to a ball; no connectedness restriction on our original obstacle boundaries is imported. The fresh helper downloaded and read the definitions and proof context; its files are in helper_geometry/. We also prove the needed instance directly.

The smoothing fact consulted is Semyon Dyatlov, *Lecture notes for 18.155: distributions, elliptic regularity, and applications to PDEs*, December 10, 2022, paper_id=Dyatlov-18.155-2022, theorem_id=Proposition 7.10, arXiv id not applicable. Complete statement: for open Euclidean U,V, a sequentially continuous \(A:C^\infty_c(V)\to\mathcal D'(U)\) with distributional Schwartz kernel K extends sequentially continuously to \(\mathcal E'(V)\to C^\infty(U)\) if and only if \(K\in C^\infty(U\times V)\). The displayed proof of the smooth-kernel-to-smooth-range direction and surrounding definitions were downloaded and read. This concerns the output \(Ag\), not regularity of g when \(Ag=0\). Our kernel construction and its distributional action below are checked directly, so no converse regularity theorem is assumed.

The selected M8 phase theorem was independently rediscovered before reveal; M75's staged arithmetic was reproduced exactly. They informed the choice to leave the phase-recurrence route, but neither is a premise of the new angular-operator construction or of Claim I. A prior author PASS is not used as a mathematical premise.

# lemma lem:distributional-incidence

## statement

For every \(g\in\mathcal D'(S^2)\), \(H_g(x)=\langle g,e^{ikx\cdot\omega}\rangle\) is entire real analytic in x and solves \((\Delta+k^2)H_g=0\). It supplies smooth boundary data on every original obstacle. If H_g is outgoing outside a ball, then g=0.

## proof

On the compact sphere every distribution has finite order. Differentiation in x may therefore be passed through the distributional pairing; the exponential and all its angular derivatives have uniformly convergent power series on compact complex x sets. This proves analyticity, and \(|\omega|=1\) gives the Helmholtz equation directly. Restriction to a compact smooth boundary is smooth. Thus the original smooth exterior Dirichlet theory defines \(u^s_{D,g}\) for boundary data \(-H_g\).

We justify the outgoing assertion without a decay assumption on H_g. Project an entire Helmholtz solution onto a spherical harmonic of degree \(\ell\). Smoothness at the origin selects a multiple of the regular radial solution \(j_\ell(kr)\). Outside a ball, the two fundamental radial solutions are \(h_\ell^{(1)}(kr)\) and \(h_\ell^{(2)}(kr)\), with leading terms proportional to \(e^{ikr}/r\) and \(e^{-ikr}/r\), respectively. The outgoing condition eliminates the second coefficient. Since \(j_\ell=(h_\ell^{(1)}+h_\ell^{(2)})/2\), the coefficient of \(j_\ell\) must vanish. Harmonic completeness gives H_g=0.

Finally derivatives at x=0 give \(\langle g,\omega^\alpha\rangle=0\) for every multi-index \(\alpha\), since k>0. Restrictions of polynomials include every spherical harmonic. Their smooth expansion convergence and continuity of g then give \(g=0\). This proves injectivity of the angular incident-field map.

# lemma lem:common-exterior-and-geometry

## statement

For distinct admissible \(D_1,D_2\), E and C in Claim I exist, and for every \(g\in\mathcal K(D_1,D_2)\), \(U_{D_j,g}|_C\) is continuous on \(\overline C\), is zero on all of \(\partial C\), and belongs to \(H^1_0(C)\).

## proof

Outside a sufficiently large ball the common exterior is connected. It belongs to the unique unbounded component E. A point of \(\partial E\) cannot be in either obstacle interior, because it is a limit of exterior points. It cannot lie inside \(G_1\cap G_2\), since a small connected ball there meeting E would be contained in E. Hence
\[
\partial E\subset\partial D_1\cup\partial D_2.
\]
The open sets \(\Omega_j=G_j\setminus\overline E\) are bounded. Smooth one-sided obstacles are regular open. If both \(D_1\setminus\overline D_2\) and \(D_2\setminus\overline D_1\) were empty, their closures, and then their regular interiors, would agree. Thus after swapping labels, an open part of \(D_2\setminus\overline D_1\) is nonempty and lies in \(\Omega_1\). Choose a nonempty connected component C of a nonempty \(\Omega_j\). Components of an open subset of Euclidean space are open. A boundary point of C cannot lie in \(\Omega_j\): a small connected ball there meeting C would be contained in C. It follows that
\[
\partial C\subset\partial\Omega_j
\subset\partial D_j\cup(G_j\cap\partial E).
\]
No bounded component of the common exterior was removed: each such component lies in both \(\Omega_j\).

For \(g\in\mathcal K\), the outgoing scattered-field difference has zero far field outside a containing ball. To check Rellich here, its degree-\(\ell\) harmonic projection is \(c_{\ell m}h_\ell^{(1)}(kr)\). Its far-field coefficient vanishes, whereas \(h_\ell^{(1)}(kr)\) has a nonzero leading outgoing coefficient. Thus every \(c_{\ell m}\) is zero. The fields agree outside the ball and by unique continuation on E; their common entire incident H_g cancels exactly.

At a point of \(\partial C\cap\partial D_j\), the physical trace is zero. Any other boundary point lies in \(G_j\cap\partial E\) and therefore on the other obstacle's boundary. Approach it by points of E, where total fields agree, and use continuity up to the other original boundary. This again gives zero. This reasoning does not assert equality in a bounded component of the common exterior.

Smooth regularity up to the original boundary of \(D_j\), and interior regularity elsewhere, bound the field and its first derivatives on the bounded relevant part of \(\overline G_j\). Therefore its restriction lies in \(H^1(C)\cap C(\overline C)\).

For clarity, zero continuous boundary values imply the required \(H^1_0\) membership here without a trace theorem for \(\partial C\). For each real component v use
\(T_\epsilon(v)=\operatorname{sign}(v)\max(|v|-\epsilon,0)\).
Its support lies in the compact set \(\{|v|\ge\epsilon\}\subset C\), so it is in \(H^1_0(C)\) by interior mollification and the chain rule. It converges to v in \(L^2\), and its gradient is \(\mathbf1_{\{|v|>\epsilon\}}\nabla v\) almost everywhere. Also \(\nabla v=0\) almost everywhere on \(\{v=0\}\): where its gradient is nonzero, that zero set is locally a regular hypersurface and hence null, using a countable cover. Dominated convergence gives convergence in \(H^1\). Apply the argument to the real and imaginary components.

# lemma lem:finite-dimensional-restriction

## statement

The restriction map in Claim I is injective and has finite-dimensional range.

## proof

The preceding lemma supplies \(H^1_0(C)\) membership. The classical Helmholtz equation on C, tested first against \(C^\infty_c(C)\) and then by density against all \(H^1_0(C)\), places every restriction in \(\mathcal E_{k^2}(C)\).

If a restriction is zero, unique continuation on the connected original exterior \(G_j\) gives \(U_{D_j,g}=0\) throughout \(G_j\). Thus \(H_g=-u^s_{D_j,g}\) there. The entire field H_g is consequently outgoing outside a ball, and the distributional-incidence lemma implies g=0. Linearity then proves injectivity.

Here is the needed finite-dimensionality even for irregular C. Extend \(H^1_0(C)\) functions by zero into a fixed cube Q containing \(\overline C\). These extensions belong to \(H^1_0(Q)\) by compactly supported approximants. The embedding into \(L^2(Q)\) is compact: in the sine-series basis of the cube, a uniform gradient-energy bound makes the \(L^2\) coefficient tail uniformly small, while any finite set of coefficients has a convergent subsequence. A diagonal argument gives an \(L^2\)-convergent subsequence. Restriction gives compactness on C.

If the eigenspace were infinite-dimensional, Gram–Schmidt would give an infinite \(L^2(C)\)-orthonormal sequence in it. Testing its equation against itself gives gradient energy \(k^2\) for every vector, so the sequence is bounded in \(H^1_0(C)\). Compactness contradicts pairwise \(L^2\) distance \(\sqrt2\). This proves the finite dimension and Claim I. Taking \(g=\delta_d\) gives exactly the original coefficient-one plane wave, without an approximation or a change in measured data.

# lemma lem:analytic-generator-with-singular-kernel

## statement

There is a nonnegative compact self-adjoint real-analytic smoothing operator T, of norm strictly less than one and infinite rank, such that
\[
\ker_{\mathcal D'}T=\operatorname{span}_{\mathbb C}\{\mu,\delta_d,\delta_{-d}\},
\qquad TP=PT=0,
\]
where \(P f=\int f\,d\mu\) is the constant projection. T commutes with antipodal reflection.

## proof

Write \(t(\omega)=\omega\cdot d\), \(h_o=t\), and \(h_e=(3t^2-1)/2\). Both h functions have mean zero. Their values at d and -d are respectively \(1,-1\) for \(h_o\), and \(1,1\) for \(h_e\).

For \(\phi\in C^\infty(S^2)\), put \(m=\int\phi\,d\mu\), \(a=\phi(d)\), \(b=\phi(-d)\), and define
\[
L\phi=\phi-m-\frac{a+b-2m}{2}h_e-\frac{a-b}{2}h_o.
\]
This is a continuous projection onto
\[
\mathcal Z=\{\phi:\mu(\phi)=0,\ \phi(d)=\phi(-d)=0\}.
\]
Indeed the three displayed constraints hold by substitution, and if they already hold then \(L\phi=\phi\). The formula also shows that L commutes with antipodal reflection.

For a real orthonormal spherical-harmonic basis set \(\psi_{\ell m}=LY_{\ell m}\) and \(w_\ell=e^{-(\ell+1)^2}>0\). Define
\[
K_0(\theta,\omega)=\sum_{\ell,m}w_\ell
\psi_{\ell m}(\theta)\psi_{\ell m}(\omega),\qquad
T_0g(\theta)=\langle g(\omega),K_0(\theta,\omega)\rangle .
\]
All differentiated series converge uniformly on the real product sphere, and distributional pairings may be taken term by term: derivatives and distributional coefficients grow at most polynomially in \(\ell\), whereas \(w_\ell\) decays superexponentially.

We also justify real analyticity, rather than inferring it merely from smooth convergence. Before applying L in each variable, the kernel equals
\[
\sum_{\ell\ge0}e^{-(\ell+1)^2}(2\ell+1)
P_\ell(\theta\cdot\omega).
\]
The Legendre recurrence bounds \(P_\ell(z)\) by \(C_K^{\ell+1}\) on any compact complex set K. Thus this polynomial series extends holomorphically on compact complex coordinate sets. The finitely many evaluation, mean and polynomial-subtraction operations making up \(L_\theta L_\omega\) preserve that property; integration for the mean is over a fixed compact real sphere and is justified term by term. Hence \(K_0\) is real analytic.

The kernel is real and symmetric, so \(T_0\) is self-adjoint. For \(f\in L^2\),
\[
\int\bar f\,T_0f\,d\mu
=\sum_{\ell,m}w_\ell|\langle f,\psi_{\ell m}\rangle|^2\ge0.
\]
Its finite positive trace is
\(\tau=\sum_{\ell,m}w_\ell\|\psi_{\ell m}\|_{L^2}^2\).
Thus \(T=T_0/(1+\tau)\) is nonnegative and has norm at most \(\tau/(1+\tau)<1\).

The same positive sum detects its full distributional kernel. If \(T_0g=0\), pair with \(\bar g\) and use the convergent differentiated kernel series to obtain
\[
0=\langle\bar g,T_0g\rangle
=\sum_{\ell,m}w_\ell|\langle g,\psi_{\ell m}\rangle|^2 .
\]
Every coefficient is zero. The span of the \(\psi_{\ell m}\) is dense in \(\mathcal Z\) for its \(C^\infty\) topology: approximate a member by its harmonic expansion, then apply the continuous projection L. Hence g annihilates \(\mathcal Z\).

The explicit decomposition
\[
\phi=L\phi+m+\frac{a+b-2m}{2}h_e+\frac{a-b}{2}h_o
\]
shows that every such annihilator is a linear combination of \(\mu,\delta_d,\delta_{-d}\). Conversely all three annihilate every \(\psi_{\ell m}\), so all three are in the kernel. They are linearly independent: a smooth test supported away from the two points detects the coefficient of \(\mu\), and disjoint small tests at the two points then detect the delta coefficients.

The \(L^2\) kernel of T is exactly the constants, since a nonzero point mass cannot equal an \(L^2\) distribution. Therefore T has infinite rank: a finite-rank operator on infinite-dimensional \(L^2\) has infinite-dimensional kernel. The zero means of the \(\psi_{\ell m}\) give TP=PT=0. Each \(\psi_{\ell m}\) has parity \((-1)^\ell\), because L preserves parity. Hence \(K_0(-\theta,-\omega)=K_0(\theta,\omega)\) and T commutes with the antipodal map.

# lemma lem:unitary-counterpair

## statement

The operators in Claim II have all five asserted properties.

## proof

Use the preceding T and P and define
\[
S_1=e^{iP}e^{iT},\qquad S_2=e^{iP}e^{2iT}.
\]
The bounded self-adjoint commuting generators make both products unitary. Since PT=TP=0,
\[
S_j-I=(e^i-1)P+(e^{ijT}-I),\qquad j=1,2.
\]
The exponentials of T minus the identity have real-analytic kernels. To check this directly, expand in the series \(\sum_{n\ge1}(ij)^nT^n/n!\). For complex coordinates in a fixed compact neighborhood of the real spheres, the n-fold composed kernel is bounded by \(M^n\), with intermediate integrations over normalized real area. The factorial therefore gives normal convergence of holomorphic kernels. This proves analyticity of the sum. Every \(T^n\) is transpose-symmetric (it is a power of the same symmetric operator) and antipodally invariant. The same is true of the constant projection and thus of each scattered kernel A. These two identities imply
\(A(\theta,\omega)=A(-\omega,-\theta)\).

We prove the distributional kernel assertion carefully, avoiding an inference from the \(L^2\) kernel. The exponential \(e^{iT}\) is an invertible map on distributions: it is the identity plus a smoothing operator, with inverse given by \(e^{-iT}\); the power-series identities hold after pairing with a distribution because one factor of T already gives a smooth function. The same is explicit for \(e^{iP}\).

For any distribution g put \(h=Tg\in C^\infty\). Then
\[
(e^{iT}-I)g=R(T)h,\qquad
R(t)=\begin{cases}(e^{it}-1)/t,&t\ne0,\\ i,&t=0.\end{cases}
\]
This identity follows term by term in the exponential series. Since the spectrum of T lies in \([0,\|T\|]\subset[0,1)\), the continuous scalar R has no zero there. The bounded \(L^2\) operator \(R(T)\) is invertible by its spectral decomposition. Therefore the displayed expression vanishes if and only if h=0, even when g is a distribution. It follows that
\[
\ker_{\mathcal D'}(S_2-S_1)
=\ker_{\mathcal D'}\bigl(e^{iP}e^{iT}(e^{iT}-I)\bigr)
=\ker_{\mathcal D'}T.
\]
The two operators are different because T has a positive eigenvalue and no positive spectral value reaches \(2\pi\).

The same spectral argument with \(R_j(t)=(e^{ijt}-1)/t\), \(R_j(0)=ij\), applies for j=1,2 since \(0\le jt<2<2\pi\). If \((S_j-I)f=0\) for \(f\in L^2\), take its mean to get
\((e^i-1)Pf=0\), so Pf=0. The remaining equation gives Tf=0, whence f is constant; its zero mean makes it zero. Thus each scattered operator is injective on \(L^2\). Its rank is infinite, because it acts nontrivially on each of the infinitely many positive spectral modes of T. No finite-mode representation is being substituted for either operator.

Both deltas \(\delta_d,\delta_{-d}\) lie in the kernel of T, and \(P\delta_\omega=\mu\) for every \(\omega\). Consequently
\[
(S_j-I)\delta_{\pm d}=(e^i-1)\mu\ne0.
\]
For an arbitrary \(\omega\), the term \((e^{ijT}-I)\delta_\omega\) has mean zero, while the displayed constant term remains \((e^i-1)\mu\). Hence no delta direction is transparent under either scattered operator.

These arguments prove Claim II exactly, without numerical computation. No assertion has been made that these angular operators arise from obstacle boundary-value problems.

# First unsupported physical implication and attempted repair

For distinct physical obstacles, Claim I leaves open the presence of the exact original \(\delta_d\) in their finite-dimensional common-data space. A proposed sufficient bridge was
\[
\mathcal K(D_1,D_2)\subset C^\infty(S^2).
\]
It would exclude a delta, but no such physical theorem has been proved. Claim II refutes deriving it merely from finite dimension, analytic kernels, reciprocity and unitarity, even with infinite rank, \(L^2\) injectivity and no transparent plane columns.

The failure is specifically at the zero spectral value. If one had a second-kind equation \(g=Rg\) with R smoothing, regularity would follow immediately. The actual common-data equation is \(Bg=0\) with B smoothing, which smooths its output and says nothing of that kind about its nullvector.

The full physical boundary equations were also retained in the attempted repair. With \(\nu\) pointing from D into G_D, \(q_{D,g}=\partial_\nu U_{D,g}\), \(V_{D,g}=U_{D,g}\) on G_D and zero inside D, Green's identity gives
\[
(\Delta+k^2)V_{D,g}=q_{D,g}\delta_{\partial D}.
\]
For \(\Phi_k=e^{ik|x|}/(4\pi|x|)\), \((\Delta+k^2)\Phi_k=-\delta\), so entire outgoing uniqueness gives
\[
V_{D,g}=H_g-Sq_{D,g},\qquad Sq_{D,g}=H_g\quad\text{on all of }D\text{ and }\partial D .
\]
An equal-data pair therefore has a nonradiating surface-source difference while satisfying both complete boundary equations. Dropping those equations is invalid. For example the strictly positive constant density \(k/\pi\) on the sphere of radius \(\pi/k\) has identically zero far field, since its Fourier integral is proportional to \(\sin(kR)/(kR)=0\). It does not satisfy \(Sq=p_d\) on that sphere. The detailed physical-source and concentric-sphere construction attacks were frozen independently in pre_reveal/PROOF.md.

No step above upgrades a necessary condition, an auxiliary operator, or the retained M75 physical vortex to an original equal-data obstacle pair.

# theorem thm:c015-scoped-distributional-result

## statement

# Distributional common-data spaces and an exact regularity obstruction

RH_MODE=RETHLAS_ONLY. This is a scoped author candidate for the controller's separate fresh verifier. It does not resolve original alternative A or B. The required model/effort is gpt-6-astra / ultra; effective backend identity is UNVERIFIED.

Fix exactly the original k>0 and d∈S². An admissible obstacle is a bounded open subset of R³ with C-infinity one-sided boundary and connected exterior G_D=R³\closure(D). Neither the obstacle nor its boundary is required to be connected.

For an arbitrary complex distribution g∈D'(S²), define the auxiliary entire incident field
\[
H_g(x)=\langle g(\omega),e^{ikx\cdot\omega}\rangle .
\]
Let U_{D,g}=H_g+u^s_{D,g} be the unique sound-soft total field with outgoing scattered part. This extension of illumination is an analysis device only. The exact original incident field is H_{\delta_d}(x)=e^{ikx\cdot d}, with coefficient one.

## Claim I: a full-class finite-dimensional necessary structure

For any two distinct admissible obstacles D_1,D_2, define
\[
\mathcal K(D_1,D_2)=
\{g\in\mathcal D'(S^2):
u^\infty_{D_1,g}(\hat x)=u^\infty_{D_2,g}(\hat x)
\text{ for every }\hat x\in S^2\}.
\]
Let E be the unbounded component of G_1∩G_2. There is an index j and a nonempty bounded connected component C of G_j\closure(E). For any such choice the linear map
\[
g\longmapsto U_{D_j,g}|_C
\]
injects \(\mathcal K(D_1,D_2)\) into the complex weak Dirichlet eigenspace
\[
\mathcal E_{k^2}(C)=
\{v\in H^1_0(C;\mathbb C):
\int_C\nabla v\cdot\nabla\bar\phi
=k^2\int_Cv\bar\phi\quad(\phi\in H^1_0(C;\mathbb C))\}.
\]
Consequently \(\dim_{\mathbb C}\mathcal K(D_1,D_2)
\leq\dim_{\mathbb C}\mathcal E_{k^2}(C)<\infty\).
No smoothness of ∂C, common-exterior connectivity, nesting, simplicity, size bound, or additional measured incidence is assumed.

In particular, the original equality hypothesis for this fixed pair is exactly
\(\delta_d\in\mathcal K(D_1,D_2)\).
Finite dimensionality alone does not exclude this membership.

## Claim II: exact counterexample to the proposed abstract regularity bridge

For this same prescribed d, there exist different unitary operators S_1,S_2 on \(L^2(S^2,d\mu)\), where \(d\mu=dS/(4\pi)\), with all of the following properties:

1. Each \(S_j-I\) has a real-analytic complex-valued integral kernel on \(S^2\times S^2\), has infinite rank, and is injective on \(L^2\).
2. Each kernel is symmetric under transposition and invariant under simultaneous antipodal reflection. In particular its kernel A obeys \(A(\theta,\omega)=A(-\omega,-\theta)\).
3. The extensions to distributions satisfy
\[
\ker_{\mathcal D'}(S_2-S_1)
=\operatorname{span}_{\mathbb C}\{\mu,\delta_d,\delta_{-d}\}.
\]
Here \(\mu\) also denotes the distribution defined by normalized area, equivalently the constant function one.
4. Both have the same nonzero response to the prescribed delta input:
\[
(S_1-I)\delta_d=(S_2-I)\delta_d=(e^i-1)\mu .
\]
The same identity holds for \(\delta_{-d}\). Every delta direction has a nonzero response under either \(S_j-I\).
5. The operators are constructed from a nonnegative self-adjoint real-analytic smoothing generator T of norm less than one and the constant projection P:
\(S_1=e^{iP}e^{iT}\), \(S_2=e^{iP}e^{2iT}\), with \(PT=TP=0\).

Thus a finite-dimensional distributional common-data kernel, analytic smoothing, unitarity, this reciprocity identity, infinite rank and individual \(L^2\) injectivity still do not imply smoothness of its nullvectors or exclusion of \(\delta_d\).

These are auxiliary angular operators. No admissible obstacles realizing them are constructed. They are not an original-target counterexample.

## First open original implication

For two distinct admissible physical sound-soft obstacles, the complete physical boundary conditions must imply
\[
\delta_d\notin\mathcal K(D_1,D_2).
\]
The candidate proves the finite-dimensional reduction and refutes an abstract shortcut to this implication. It does not prove the implication or construct a physical violation.

## proof

The distributional-incidence, geometry and finite-dimensional-restriction lemmas prove Claim I with exactly the original obstacle class and with \(\delta_d\) representing the fixed coefficient-one plane wave. The analytic-generator and unitary-counterpair lemmas prove all parts of Claim II. The explicit scope statements follow because Claim II constructs angular operators only and has no obstacle-realization assertion. The first original-target implication stated above remains unproved. No part of this scoped theorem asserts either original alternative.



## Part B: complete independently completed Cayley proof

# Complete proof of the physical-ball-column Cayley countermodel

Fix the k>0, d in S2, sphere measure, kernels and distributions of STATEMENT.md. Every construction and claimed property is proved below. The only physical object invoked is the direct sound-soft ball solution; no inverse theorem or realization of the second abstract operator is assumed. No root exploratory assertion, earlier audit or prior PASS is a mathematical premise.

## 1. Pairings and basic distribution facts

Let M=S2 with ordinary area measure, and use orthonormal complex spherical harmonics Y_lm. Distributions act complex-linearly on smooth test functions; a density f acts by integral f phi. Thus f_lm=f(conjugate(Y_lm)). Write conjugate(f)(phi)=conjugate(f(conjugate(phi))). The Hilbert inner product is (u,v)=integral conjugate(u)v, linear in its second entry. For a real symmetric smooth kernel R define

    Q_R(f)=conjugate(f)(Rf).

This is well-defined for every distribution. For regular f it is the usual Hermitian quadratic form integral conjugate(f)Rf. An analytic kernel acts by Rf(eta)=f(R(eta,·)); a delta gives its actual plane column without an extra conjugation or antipodal substitution.

Every distribution on the compact sphere belongs to H^-s for some s: finite distribution order plus Sobolev embedding into C^N gives such an s. Spherical harmonic truncations f_N converge to f in H^-s. A smooth kernel acts continuously H^-s -> H^m for every m. A multiplier with factorial decay, or its positive square root, sends every H^-s into every H^m. More explicitly, for a nonnegative rapidly decaying multiplier b_l and f in H^-s,

    sum_lm b_l |f_lm|^2
      <= sup_l[b_l(1+l(l+1))^s] ||f||_(H^-s)^2 < infinity.

Applying this with additional polynomial weights proves the claimed smoothing and square-root mapping properties. These facts justify both distribution quadratic forms and the approximation steps below. They also imply that a distribution with all harmonic coefficients zero is zero: smooth test-function harmonic sums converge in every C^N norm.

## 2. All-l positivity and an explicit decay estimate for the ball reactance

At argument 1 the exact series is

    j_l(1)=sum_{n>=0} (-1)^n/[2^n n! (2l+2n+1)!!].

The ratio of successive absolute terms is

    1/[2(n+1)(2l+2n+3)] < 1.

Therefore the alternating sum lies strictly between its first term minus its second and its first term. In particular, for every l>=0,

    0 < j_l(1) < 1/(2l+1)!!.

Let a_l=-y_l(1). The initial values are a0=cos(1)>0 and a1=cos(1)+sin(1)>a0. For l>=1, the recurrence gives

    a_(l+1)=(2l+1)a_l-a_(l-1).

If a_l>a_(l-1)>0, this implies a_(l+1)>2l a_l>a_l. Induction proves every a_l>0 and

    a_l >= 2^(l-1)(l-1)! a1,  l>=1,

with equality in this displayed lower bound only at its initial l=1 step. Hence r_l=j_l(1)/a_l>0 and, using (2l+1)!!=(2l+1)!/(2^l l!),

    0 < r_l < 2l/[a1(2l+1)!],  l>=1.                   (1)

The remaining coefficient is r0=tan(1)>0. No finite truncation or numerical sign test is needed. In particular R1 is bounded, positive, self-adjoint, compact and injective on L2.

The kernel is

    R1(eta,omega)=sum_{l>=0} (2l+1)r_l/(4pi) P_l(eta·omega).

For each finite M, Legendre polynomials have an exponential bound |P_l(z)|<=C_M q_M^l for |z|<=M. One direct derivation uses their generating function (1-2zu+u^2)^(-1/2) on a sufficiently small u-circle and Cauchy's coefficient bound. Estimate (1) dominates every such exponential. Consequently the kernel series converges locally uniformly for eta,omega in ambient C3, so it is jointly entire there; restriction gives joint real analyticity on the spheres. Termwise derivatives follow from holomorphic convergence.

The same decay proves R1^(1/2) maps D' into L2, and

    Q_R1(f)=sum_lm r_l |f_lm|^2>0 for every nonzero f in D'.   (2)

The series is finite in value because the distribution coefficients have polynomial weighted growth. Strictness follows from r_l>0 and harmonic completeness. Thus R1 is injective on D', not merely on L2. None of these positive operators has a uniform spectral gap on its infinite-dimensional space; compactness leaves zero in the spectrum even though it is not an eigenvalue here.

## 3. Physical ball normalization checked without interchanging limits

For radius a=1/k, the coefficient-one plane expansion is

    exp(ik r eta·omega)=sum_l (2l+1)i^l j_l(kr)P_l(eta·omega).

For each fixed degree l the sound-soft boundary condition at kr=1 selects outgoing radial coefficient -j_l(1)/h_l^(1)(1). Because y_l(1)<0, this denominator never vanishes. The outgoing spherical Hankel factor at fixed l satisfies

    h_l^(1)(kr) ~ (-i)^(l+1)e^(ikr)/(kr).

To avoid an unsupported exchange of the infinite angular sum and the r-limit, compute the far-field **operator eigenvalue** separately on each harmonic Herglotz incident density Y_lm. Its incident wave is 4pi i^l j_l(kr)Y_lm(eta), and its scattered wave is exactly

    -4pi i^l [j_l(1)/h_l^(1)(1)] h_l^(1)(kr)Y_lm(eta).

Taking the fixed-l far-field limit gives

    F_l=(4pi i/k) j_l(1)/h_l^(1)(1).                    (3)

The direct exterior Dirichlet problem on the smooth ball is unique under Sommerfeld radiation and depends continuously on its smooth boundary data. Linearity therefore identifies the response to each harmonic Herglotz density with the integral of the plane responses. The plane boundary data depend smoothly on their incident direction, so the physical far-field kernel is continuous in that direction and in observation. Thus harmonic completeness identifies the whole physical kernel, with pointwise equality once its convergent continuous expansion below is supplied. This uses direct-problem well-posedness only, including its standard continuous dependence, and no inverse uniqueness. The resulting kernel series is analytic and absolutely convergent: |j_l/h_l|=r_l/sqrt(1+r_l^2)<=r_l, and (1) applies. The addition formula therefore gives

    F_ball(eta,omega)=(i/k)sum_l (2l+1)[j_l(1)/h_l^(1)(1)]P_l(eta·omega).

Thus its delta_d column is exactly the coefficient-one plane-wave far field, not an average or a change of incident amplitude. With j=-r y and h=j+iy,

    1-2j/h = (1-ir)/(1+ir),
    2i j/h = -2r/(1+ir).

Equations (3) imply

    S1=I+(ik/(2pi))F_ball=(I-iR1)(I+iR1)^(-1),
    A1=(S1-I)/i=(k/(2pi))F_ball=-2R1(I+iR1)^(-1).      (4)

A low-mode sign check is exact: r0=tan(1), S1 on the constant mode is e^(-2i), and A1 there is -sin(2)+i(1-cos(2)). This matches the direct l=0 sphere computation. The physical far-field column is F_ball; A1 is its explicitly fixed normalization. Multiplying both abstract A_j by 2pi/k returns the unnormalized far-field convention.

## 4. The four real distributions are independent

Define C1=(I+iR1)^(-1) first by its harmonic multiplier (1+ir_l)^(-1). Since

    (1+ir)^(-1) = 1/(1+r^2) - i r/(1+r^2),

set the real analytic smoothing multipliers

    V=R1^2(I+R1^2)^(-1),  Q=R1(I+R1^2)^(-1).

Their coefficients r_l^2/(1+r_l^2) and q_l=r_l/(1+r_l^2) have the same needed factorial decay. With p=d or -d,

    Re(C1 delta_p)=delta_p-V delta_p,
    Im(C1 delta_p)=-Q delta_p.                          (5)

All these are real distributions; the correction terms extend analytically. In the listed order, e1,e2 have point singularities at the two different poles, and e3,e4 are analytic functions.

If sum c_j e_j=0 with complex c_j, inspection in disjoint neighborhoods of the two poles forces c1=c2=0. An analytic function cannot cancel a nonzero delta. To test c3 e3+c4 e4=0, first use the constant test function, giving q0(c3+c4)=0. Then use the degree-one test function omega -> omega·d, giving q1(-c3+c4)=0. Since q0,q1>0, c3=c4=0. This proves complex independence and real independence without assuming any asymptotic genericity.

The subspace E=span_C{e1,e2,e3,e4} is invariant under conjugation and under antipodal pullback: that pullback exchanges e1/e2 and e3/e4. Its L2 intersection is exactly span_C{e3,e4}, a useful check on what the four-dimensional kernel means.

## 5. Rebuild the Gram construction and its distribution positivity

This step does not import a prior audit. Let T have kernel exp(eta·omega-1)/(4pi). Funk-Hecke and Rodrigues give

    t_l = 1/(2e) integral_-1^1 e^u P_l(u)du
        = 1/(2e 2^l l!) integral_-1^1 e^u(1-u^2)^l du,
    0<t_l<=1/(2^l l!).                                (6)

In the integration-by-parts proof, endpoint derivatives of (u^2-1)^l below order l vanish; the two signs cancel. Thus T is injective on D' and positive in the distribution quadratic form by exactly the coefficient argument of (2). T^(1/2):D' -> L2 is defined by its positive multipliers and continuous from every H^-s. Its kernel is analytic. The elementary Schur bound ||T||<=1 suffices.

For real e_j define Jc=sum c_j e_j and J*u=(e1(u),...,e4(u)) on smooth u. This is a complex-linear formal adjoint pairing; J itself is not being asserted to map C4 into L2. Set W=T^(1/2)J:C4 -> L2. The reality conventions and self-adjoint spectral square root imply

    W*W=J*TJ=B.

Because the four e_j are independent and every t_l>0, B is real symmetric positive definite. The operator Pi=W B^-1 W* is the L2 orthogonal projection onto ran W. Consequently

    K=T-TJB^-1J*T=T^(1/2)(I-Pi)T^(1/2) on L2.

For a distribution f the sharper form identity is

    Q_K(f)=||(I-Pi)T^(1/2)f||2^2 >=0.                 (7)

One rigorous justification is to apply the L2 identity to harmonic truncations f_N -> f in H^-s. T^(1/2)f_N converges in L2. Meanwhile Kf_N -> Kf in H^s, so the distribution pairings converge. This proves (7) on all of D', not only on the four chosen distributions or on measures.

All finite-rank correction kernels consist of products of the entire functions Te_j with entries of B^-1. Thus K is jointly analytic, real and symmetric. Its exact distribution kernel follows algebraically:

    Kf=0 => T[f-JB^-1J*Tf]=0 => f in ran J,
    KJ=0,
    ker_D' K=E.                                      (8)

K is nonzero and infinite rank; a finite-rank map on L2 could not have the finite two-dimensional L2 kernel found above. Antipodal invariance of T and ran W implies that Pi and K commute with antipodal pullback. No basis-dependent condition on B is needed.

## 6. General analytic smoothing resolvent lemma on D'

The following lemma proves the distributional resolvent assertions used in the construction. Let R be any bounded self-adjoint operator on L2 whose real symmetric kernel has a holomorphic extension to a complex neighborhood of S2 x S2. Both R1 and R2 here have the stronger entire ambient extension already proved. For sigma=+1 or -1 put

    C_sigma=(I+sigma i R)^(-1) on L2.

The spectral theorem gives ||C_sigma||<=1, with no smallness assumption on ||R||. Define the smoothing operator

    Q_sigma=R-sigma i R C_sigma R.                    (9)

This has a jointly analytic kernel. To verify it, let r(z,u) and r(u,w) be analytic endpoint kernels on fixed complex neighborhoods and write the second kernel as the continuous bilinear pairing

    integral r(z,u) [C_sigma r(·,w)](u)dS_u.

The endpoint functions are locally bounded holomorphic L2-valued maps; the middle operator is bounded. A continuous bilinear pairing preserves their joint holomorphy and has bound ||r(z,·)||2 ||C_sigma|| ||r(·,w)||2. Expanding the two endpoint maps into their locally convergent L2-valued power series and applying the bounded bilinear map term by term proves joint holomorphy directly. The pairing is bilinear, not a sesquilinear pairing introducing a hidden conjugate variable. Thus (9) extends continuously D' -> analytic functions, and in particular H^-s -> H^m for every s,m.

On L2, R commutes with its own resolvent, so Q_sigma=C_sigma R=R C_sigma. Now define explicitly on D'

    C_sigma^D f=f-sigma i Q_sigma f.                  (10)

It agrees with the L2 inverse. All factors in

    (I+sigma i R)C_sigma^D=I,
    C_sigma^D(I+sigma i R)=I                          (11)

are continuous H^-s -> H^-s. Prove these equalities on L2 and pass through harmonic truncations for each f in H^-s. Hence (10) is the genuine two-sided continuous inverse on all D'. This proves both surjectivity and injectivity of the resolvent extension; no compact Fredholm assertion on D' or illegal evaluation of an L2 operator at a delta is needed.

Equivalently C_sigma^D f=f-sigma i C_sigma(Rf), where R is explicitly applied first; (9) shows that this second term is analytic, not merely L2. The extension commutes with real conjugation after switching sigma. It is **identity plus analytic smoothing**, not an operator with an analytic full kernel.

## 7. R2 and the individually distribution-injective scattering operators

For every fixed t>0 let R2=R1+tK. It is bounded, self-adjoint and positive on L2, with real symmetric jointly analytic kernel and antipodal invariance. From (2) and (7),

    Q_R2(f)=Q_R1(f)+t Q_K(f)>0 for every nonzero f in D'.

If R2 f=0, pairing with conjugate(f) contradicts this strict inequality. Thus R2 is injective on D'. This argument depends essentially on the distribution version of (7), now proved.

Apply the resolvent lemma to R1 and R2. Write C_j=(I+iR_j)^(-1), including its distribution extension. Define

    S_j=(I-iR_j)C_j=2C_j-I,
    A_j=(S_j-I)/i=-2R_j C_j
       =-2R_j+2iR_j C_j R_j.                         (12)

The last formula establishes the analytic kernel and its distribution extension. If A_j f=0, then R_j C_j f=0. Distribution injectivity of R_j gives C_j f=0, and invertibility of C_j gives f=0. Thus

    ker_D' A1=ker_D' A2={0}.                          (13)

This rules out every zero plane column as a special case. It is much stronger than merely excluding L2 nullvectors, but it does not make a smoothing A_j surjective onto D'.

The spectral theorem makes S_j unitary on L2 and A_j normal there. Expansion of S_j*S_j=I gives i(A_j-A_j*)+A_j*A_j=0, hence

    A_j-A_j*=i A_j*A_j.

The scalar check is -2r/(1+ir)=-2r/(1+r^2)+2i r^2/(1+r^2), so the imaginary part is positive and equals half the squared modulus. No sign change is required.

For precision, define the bilinear transpose of a bounded L2 operator by B^t=conjugation B* conjugation. Since R_j^t=R_j, one has (I+iR_j)^t=I+iR_j and (C_j)^t=C_j. Also R_j and its own C_j commute. Therefore A_j^t=A_j. Its analytic kernel satisfies A_j(eta,omega)=A_j(omega,eta). Antipodal commutation then yields

    A_j(eta,omega)=A_j(-omega,-eta).

This argument uses only each resolvent's commutation with its own generator. It never assumes that R1, K, or R2 commute with one another.

## 8. Noncommuting difference identity and exact four-dimensional kernel

The ordinary inverse identity has the order

    C2-C1=C2[(I+iR1)-(I+iR2)]C1=-it C2 K C1.

Using S_j=2C_j-I and A_j=(S_j-I)/i gives

    A2-A1=-2t C2 K C1.                               (14)

All factors act continuously on every H^-s, with K smoothing in the middle. The L2 identity therefore extends to D' by the same approximation argument as (11), or directly by the two-sided inverse algebra on D'. In particular, the order of the two inverses is correct even when they do not commute.

Both C_j are injective and surjective on D', so (8) and (14) imply

    ker_D'(A2-A1)=C1^(-1)E=(I+iR1)E,
    dim_C ker_D'(A2-A1)=4.                           (15)

Because f_+=e1+i e3=C1 delta_d and f_-=e2+i e4=C1 delta_-d belong to E, this kernel contains both deltas. Therefore

    A2 delta_d=A1 delta_d=(k/(2pi))F_ball(·,d),
    A2 delta_-d=A1 delta_-d.

Both common columns are nonzero by (13). All equalities are exact infinite-dimensional identities, not finite harmonic matching or limiting data. Since K!=0, t>0 and the resolvents are invertible, (14) also proves A2!=A1.

The kernel's regular/singular structure is worth making explicit. Images of e1,e2 under I+iR1 still contain their respective point masses plus analytic functions. Images of e3,e4 are analytic and independent. Thus the L2 intersection of the four-dimensional kernel is exactly the two-dimensional analytic span of (I+iR1)e3 and (I+iR1)e4; the full kernel also contains the two singular deltas. Equivalently, one may write

    ker_D'(A2-A1)
      =span_C{delta_d,delta_-d,S1^(-1)delta_d,S1^(-1)delta_-d}.

Here S1^(-1)=(I+iR1)(I-iR1)^(-1), and the last two vectors equal their deltas plus analytic corrections. Independence follows from (15), not from pretending that four different singular supports exist.

## 9. Infinite rank and exact scope of the theorem

Each A_j is an integral operator with a smooth kernel on the compact sphere, so it is Hilbert-Schmidt and compact on L2. By (13) it is injective on infinite-dimensional L2, hence has infinite rank. The difference is also compact. Its L2 kernel is the two-dimensional space identified in Section 8, so it cannot have finite rank: a finite-rank linear map on an infinite-dimensional space has an infinite-dimensional kernel. In particular the distinction A1!=A2 is not a mere finite-rank change disguised as a new complete operator. K likewise has infinite rank by Section 5.

Equations (13)-(15) prove simultaneously that each individual operator has zero kernel on every distribution, while their exact finite-dimensional difference kernel contains the singular coefficient-one plane density delta_d. Equations (3)-(4) identify the common column with the actual physical ball column in the fixed normalization k/(2pi). Scaling both by 2pi/k yields exactly the stated unnormalized physical column. All statements hold for every fixed t>0; no smallness or finite-mode assumption has been used.

The theorem is an abstract countermodel to the listed operator-only regularity inference. It supplies no second admissible obstacle and no theorem about physical realization or nonrealization of A2. No optional retained ball-uniqueness result, separate native Claim I, or original inverse-obstacle endpoint is used or concluded. Direct ball well-posedness, the standard special-function formulas, Sobolev smoothing and the bounded self-adjoint spectral theorem are the standard dependencies identified in SOURCES.md; their instantiated estimates and domain identities have all been supplied above.

This is a complete author-side proof for fresh independent verification. No new native verifier, Lean formalization or external model service was used to produce it.


# Complete accompanying file: PUBLIC_SOURCES.md

```text
# Source and retained-dependency record

## Public primary material

- **Ikehata, arXiv:1912.05139**, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*, DOI 10.1088/0266-5611/28/3/035007. URL: https://arxiv.org/abs/1912.05139. Downloaded PDF and complete extracted text are in the current reference directory. Definitions, Theorem 1.2, Lemma 2.1, Proposition 1.1 and their proofs were read. Diagnostic only: positivity of a real supersolution gives the quotient maximum principle under additional domain/frequency constraints. The unrestricted target does not provide that function. No restricted uniqueness theorem is imported.
- **Colton–Kress, OWP-2017-24**, *Looking Back on Inverse Scattering Theory*, DOI 10.14760/OWP-2017-24. The fresh geometry helper downloaded the paper and read its definitions, Lemma 2.1 and full Theorem 2.2 proof. Copies are in helper_geometry/. The imported Rellich instance is only outside a ball, and its complete statement and a direct radial proof are supplied in PROOF.md. The source's connected-boundary standing hypothesis is not added to the original obstacle class.
- **Dyatlov-18.155-2022**, *Lecture notes for 18.155: distributions, elliptic regularity, and applications to PDEs*, December 10, 2022. URL: https://math.mit.edu/~dyatlov/18.155/155-notes.pdf. PDF downloaded and text extracted in the current reference directory. Proposition 7.10, its proof of the smoothing direction, and surrounding kernel definitions were read. Complete used scope is restated in PROOF.md. It gives smooth outputs from smooth kernels, not smoothness of a nullvector. The new counterexample is proved directly.
- **Liu, arXiv:1610.03237**, https://arxiv.org/abs/1610.03237. The current v8 page says withdrawn and reports a gap in the main proof; the current PDF returned404. No theorem from it was imported. Indexed abstract claims were not accepted.

Native theorem-search queries were issued for all substantive branches: discrepancy/current, phase lifting, physical sphere vortices, sphere-mode matching, nonradiating surface sources, distributional Herglotz common data, and analytic smoothing nullvectors. Results were mostly different equations, additional data, approximation rather than equality, or unrelated operator theorems. No such hit is a load-bearing premise. Public fallback and exact local derivations followed; raw search outputs are in the lane log directory.

## Staged selected proofs

The controller supplied complete byte-frozen M8 and M75 proofs only after the initial judgment. They were opened only after the pre_reveal/ snapshot was hashed.

- **M8_pair_circulation**: the complete phase-lift proof and exact monopole-ring proof overlap work independently rederived here. This is retained work, not a new C015 result. No historical route or status is taken as authority.
- **M75_physical_recurrence**: complete mathematical derivation, interval sources, exact multipole inputs, infinite-tail sources and raw records supplied in one markdown proof. Its embedded source was extracted to staged_m75_reproduction/original_sources; copies changed only the BASE directory for execution in C015. All generated mathematical JSON matched the supplied parsed JSON exactly. Actual logs are in logs/relay001/continuation_015/m75_reproduction. The three checks are computational evidence, not a native proof-verifier response.

No old paths mentioned inside those staged proofs were followed. The external continuous Euclidean-symmetry recovery investigation was not duplicated. Neither M8 nor M75 is used as a premise of the final distributional-operator construction.


```


# Complete accompanying file: SOURCES.md

```text
# Standard-source and dependency ledger

The proof is complete for this explicit construction and does not adopt the root candidate, a previous review, or a prior PASS as a hypothesis. Source formulas below were read on their official equation-bearing NIST DLMF pages. They fix conventional special-function definitions and normalizations; the actual positivity, decay, operator identities and scope conclusions are proved in PROOF.md.

| Source actually read | Precisely used |
| --- | --- |
| [DLMF 10.53.1](https://dlmf.nist.gov/10.53#E1) | Spherical j_l power series; specialization at argument 1 gives the explicit alternating-term ratio |
| [DLMF 10.51.1](https://dlmf.nist.gov/10.51#E1) | Unmodified-function recurrence f_(l-1)+f_(l+1)=(2l+1)f_l/z for l>=1; applied to y_l at z=1 |
| [DLMF 10.49.3 and 10.49.5](https://dlmf.nist.gov/10.49) | Initial j0,j1,y0,y1 trigonometric values; signs follow since 0<1<pi/2 |
| [DLMF 10.49.6](https://dlmf.nist.gov/10.49#E6) and [10.52.4](https://dlmf.nist.gov/10.52#E4) | Outgoing Hankel finite formula and its fixed-order positive-real-radius asymptotic; no claim of uniformity in l is imported |
| [DLMF 10.60.7](https://dlmf.nist.gov/10.60#E7) | Plane-wave expansion with coefficient (2l+1)i^l j_l and ordinary Legendre P_l |
| [DLMF 14.7.13](https://dlmf.nist.gov/14.7#E13), [14.7.19](https://dlmf.nist.gov/14.7#E19) | Rodrigues formula for nonnegative integer degree and Legendre generating function; used respectively for T's exact positive eigenvalues and a compact-complex-set exponential bound |
| [DLMF 14.30.8 and 14.30.9](https://dlmf.nist.gov/14.30) | Area-orthonormal spherical harmonics and the addition formula, including the 4pi/(2l+1) factor |

The Chapter 10 pages were retrieved and read during this audit on 2026-09-10. The cited Chapter 14 formulas were read during the immediately preceding bounded operator review and are used here only as standard identities; T's full calculation is repeated, rather than imported as a prior result. The complex-variable Legendre bound follows locally from the generating-function identity by analytic continuation/Cauchy coefficients, and is stated with the required compact-set restriction.

The remaining standard tools, with their actual hypotheses, are:

- The spectral theorem for bounded self-adjoint operators on complex L2. A real spectral value lambda makes |1+i lambda|>=1, so the resolvent exists without a small-norm condition. This is not used to define its action on distributions without proof; PROOF.md constructs that extension explicitly.
- Sobolev embedding and spherical harmonic approximation on the compact smooth sphere. A finite-order distribution belongs to some H^-s; smoothing maps H^-s into every H^m, allowing the stated quadratic-form and inverse-identity limits.
- Continuous bilinear pairings of holomorphic Banach-space-valued maps. PROOF.md supplies the endpoint-kernel bound and a local power-series justification, including the absence of unintended complex conjugation.
- The direct exterior sound-soft problem for a smooth ball and its uniqueness under Sommerfeld radiation. This is direct well-posedness, not inverse uniqueness. Each harmonic incident component has the explicitly supplied separated outgoing solution, from which the physical far-field eigenvalues are computed one degree at a time.

No matrix numerical test, finite spectral truncation, interval certificate, Lean theorem, new native verification, arbitrary physical realization theorem, or M86 result is a dependency. No novelty claim is made. The source-input hash and author-side verification status are recorded separately in SOURCE_BINDING.json; that record is provenance, not a proof premise.

```


# Complete accompanying file: RESEARCH_NOTES.md

```text
# Actual independent attack and completion record

The root's entire stronger candidate was read before derivation. The first checks were the physical ball normalization and the all-degree signs of j_l(1), y_l(1), since a sign change would invalidate the positive reactance perturbation. The calculation confirmed both and sharpened the qualitative decay assertion to r_l<2l/[(sin1+cos1)(2l+1)!]. A separate l=0 calculation gives S1=e^(-2i), confirming the Cayley phase. In particular R1 is not being assigned the earlier exponential T's norm bound: r0=tan1 is larger than one, which the Cayley argument fully permits.

Next, the real/imaginary resolvent components were written as delta minus analytic correction and a purely analytic smoothing image. This made the two singular-support constraints and two low-degree independence tests exact. The Gram argument was rebuilt with the actual four distributions, not assumed from the earlier three-vector example. The critical positivity question on all D' was discharged by a square-root projection norm and an H^-s approximation limit.

The most delicate candidate sentence concerned the general R2 resolvent on distributions. An L2 inverse cannot simply be applied to a delta. The proof now constructs Q_sigma=R-sigma i R C_sigma R as an analytic smoothing kernel and defines C_sigma^D=I-sigma i Q_sigma; both inverse identities are then proved by approximation. This simultaneously proves the analytic regularity of the smoothing correction. The noncommuting difference formula was checked from the ordered inverse identity, rather than by commuting the two generators.

No load-bearing error was found. The wording “all kernels” was narrowed to smoothing kernels: S_j and resolvents have an identity term. Strict positivity was also distinguished from coercivity, and injective smoothing A_j from an automorphism of D'. These are clarifications of the genuine construction, not assumptions added to evade a failure.

FULL_AUDIT.md was written as the actual independent audit. The root then requested an independent submission packet; STATEMENT.md, PROOF.md and SOURCES.md make the same complete derivation directly readable without treating the root's exploratory file as a theorem. The final proof also makes infinite rank of each A_j and their difference explicit. Earlier weak-model audit files were not changed.

The optional M86 physical consequence was intentionally omitted. Its full proof was not reread, no old PASS was used, and neither physical realization nor nonrealization of A2 is included here. The root is responsible for combining this packet with any separate native Claim I proof. No such proof was read or merged in this bounded task.

Only this new private directory was written. No new native/model service, subprocess model call, installation, subagent, Git, B, public file or Goal operation occurred. The configured inherited model was used; no claim of independently verified backend identity is made. Hash freezing covers actual source/file bytes and author-side status only, never an invented future verifier result.

```


# Fresh complete verification boundary

Verify ALL of both complete statements and proofs from scratch, including the native physical Claim I, weaker abstract Claim II, and stronger Cayley theorem. Do not assume the original full uniqueness or a counterpair. In Claim I, justify a nonempty bounded component C of Gj minus closure of the unbounded common exterior, zero values on every possibly irregular boundary point and H1_0 membership via actual approximation; do not assume common exterior connectivity, Lipschitz intersections, simple eigenvalues, nesting, connected obstacles or boundary, or size bounds. Verify distributional Herglotz incidence is entire and injective, and entire-outgoing forces g=0 by fixed-mode radial separation; this supplies actual injectivity into a finite-dimensional weak Dirichlet eigenspace on rough C. Part A's auxiliary angular example uses mu normalized area and its own constant projection. Part B uses ordinary area and a separate generator; do not identify their normalizations or inner-product conventions. Every original fixed-d input remains exactly delta_d. In Part B independently check all-l j_l/y_l signs at1 and factorial estimates, genuine physical ball far-field operator normalization through fixed-degree solutions and continuous direct scattering, four real distributions' complex independence, strict distribution positivity, Gram projection and exact distributional kernel, holomorphic analytic-endpoint formulas, BOTH distribution inverse identities, infinite rank, transpose/antipodal reciprocity, normality and unitary optical sign. Check the ORDER of the noncommuting identity A2-A1=-2t C2 K C1 for all t>0, its exact four-dimensional kernel and two-dimensional L2 intersection, individual full-D' injectivity, and equality of the ACTUAL physical ball d-column with coefficient one. Identity-plus-smoothing operators do not have an analytic full identity kernel. Strict form positivity is not coercivity, and A injectivity does not mean surjectivity on D'. No numerical mode matching, added physical obstacle assumptions, changed measurement, or optional M86 inverse theorem is used. The complete source notes and research notes are supplied for scope and instantiated primary statements; historical provenance claims are not mathematical premises. A proof of the stated abstract inference failure and necessary physical reduction does not prove or refute the original obstacle uniqueness. Report actual mathematical errors/gaps irrespective of author-side confidence; this is a fresh full-candidate check, not just checking a selected formula.


Use AGENTS.md to verify the above proof for the statement.