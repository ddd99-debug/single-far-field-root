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

