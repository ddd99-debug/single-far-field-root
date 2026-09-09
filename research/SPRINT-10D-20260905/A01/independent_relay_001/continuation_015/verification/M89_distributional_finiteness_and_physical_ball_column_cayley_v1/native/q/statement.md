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
