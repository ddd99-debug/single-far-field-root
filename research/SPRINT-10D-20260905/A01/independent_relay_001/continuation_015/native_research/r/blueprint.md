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


# theorem thm:original-fixed-plane-target

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

Not established. This working blueprint preserves scoped candidate proofs and the exact original target. The first original open arrow is: for distinct admissible physical obstacles, the complete exterior Dirichlet boundary equations exclude delta_d from their distributional common-data space. No original counterpair was constructed. No verified blueprint is authorized.
