# Global spatial reconstruction attempts and their exact boundary

This is an author research derivation, not an accepted proof of either original alternative. The complete original target is reproduced at the end of the assembled PROOF.md. All k and d below are the prescribed ones, with incident coefficient exactly one.

## Conventions and foundational dependencies

Write p(x)=exp(ik d·x), U_D=p+s_D, q_D=∂νU_D, where ν points from D into its connected exterior. Normalize s_D(rθ)=exp(ikr)F_D(θ)/r+O(r⁻²). Ordinary surface area is used. Replacing this normalization by a common nonzero factor changes constants, not any equality assertion.

The foundational PDE facts used are the following. At real k>0, the outgoing exterior Dirichlet problem for a bounded smooth obstacle with connected exterior is uniquely solvable for smooth boundary data, including disconnected obstacle components; its solution is smooth up to each original boundary. A distributional solution of the constant-coefficient Helmholtz equation on an open set is smooth and real analytic there; a solution zero on an open subset of a connected open set is zero throughout. A zero far field for an outgoing solution outside a ball implies zero there: project onto spherical harmonics, whose outgoing radial factors are h_l^(1)(kr), and use their nonzero leading outgoing coefficients. These are standard foundations, not an imported obstacle-uniqueness theorem. The input itself prescribes the physical solution.

We also use the elementary Fourier inversion identity on Schwartz functions and the one-variable holomorphic identity theorem. Their particular compact-distribution application is proved below. No theorem from the staged angular constructions is a premise.

# lemma root:physical-ball-expansion

## statement

Let 0<x≤1 and a=x/k. For D=B_a(0), put t=k|y| and z=(y/|y|)·d. The exact physical expansion is

\[
U_a(y)=e^{ikd\cdot y}-\sum_{l=0}^{\infty}(2l+1)i^l
\frac{j_l(x)}{h_l^{(1)}(x)}h_l^{(1)}(t)P_l(z),\qquad |y|>a.
\tag{R1}
\]

The far field extends to the complex quadric Q={ζ∈C³:ζ·ζ=1} by

\[
F_a(\zeta)=\frac{i}{k}\sum_{l=0}^{\infty}(2l+1)
\frac{j_l(x)}{h_l^{(1)}(x)}P_l(\zeta\cdot d).
\tag{R2}
\]

The dot product in Q is bilinear. The functions in (R2) are entire functions of the scalar ζ·d. These are infinite identities, not finite-mode matching.

## proof

The regular radial functions have the convergent series

\[
j_l(t)=t^l\sum_{m=0}^{\infty}
\frac{(-t^2/2)^m}{m!(2l+2m+1)!!}.
\tag{R3}
\]

The second real radial solution is determined by y_0(t)=−cos(t)/t, y_1(t)=−cos(t)/t²−sin(t)/t and y_{l+1}=(2l+1)y_l/t−y_{l-1}; h_l^(1)=j_l+i y_l. These functions solve t²f''+2tf'+(t²−l(l+1))f=0. Substitution of the series, or induction using the recurrence, verifies the assertions. The exact finite outgoing formula is

\[
h_l^{(1)}(t)=(-i)^{l+1}\frac{e^{it}}{t}
\sum_{m=0}^{l}\frac{(l+m)!}{m!(l-m)!}\left(\frac{i}{2t}\right)^m.
\tag{R4}
\]

For completeness, after writing h=e^{it}Q_l(t), its ODE is Q_l''+2iQ_l'+2Q_l'/t+2iQ_l/t−l(l+1)Q_l/t²=0. Adjacent powers in (R4) cancel using the factorial coefficient ratio. Its leading large-t term is (−i)^(l+1)e^{it}/t, which fixes the outgoing normalization. The standard-library exact-arithmetic script checks these cancellations for degrees 0–16; the factorial-ratio argument proves every degree.

These displayed special-function identities agree with the official NIST DLMF formulas: paper_id=NIST_DLMF, theorem_id=10.53.1 (R3), theorem_id=10.49.1 and 10.49.6 (R4), theorem_id=10.51.1 (the three-term recurrence), arXiv id=not applicable. The complete identities and their domains are stated here, with derivations above. References: https://dlmf.nist.gov/10.53.E1, https://dlmf.nist.gov/10.49.E6, https://dlmf.nist.gov/10.51.E1. Web formula pages were read; direct local TeX retrieval failed with HTTP 403, which is recorded rather than described as a successful download.

Expanding e^{itz} in Legendre polynomials gives Σ(2l+1)i^l j_l(t)P_l(z). One derivation uses Rodrigues' formula for P_l and integrates ∫_{−1}¹e^{itz}P_l(z) dz by parts l times; expanding the exponential then gives the coefficient 2i^l j_l(t). Smooth harmonic convergence justifies the expansion. On t=x, each coefficient in (R1) cancels, so the trace is zero. Each scattered mode is outgoing. The estimates in the following lemma justify convergence on and outside the sphere and the extraction of its far field; alternatively apply the fixed enclosing-sphere representation after solving the convergent boundary series. Exterior uniqueness identifies (R1) with the physical field. Since −i^l(−i)^(l+1)=i, (R4) gives the sign in (R2).

For ζ on Q, the boundary representation gives F(ζ)=−(4π)⁻¹∫∂D e^(−ikζ·y)q_D(y)dS. This is holomorphic. Equality with (R2) for real ζ determines equality on Q: in a complex chart around a real sphere point, its real sphere is an open real two-dimensional slice, and the one-variable identity theorem applied in each coordinate proves local equality; connected analytic continuation on Q gives global equality. The estimates below also directly give an entire scalar series in (R2).

# lemma root:ball-growth-and-continuation

## statement

For the actual physical ball B_(1/k)(0), there is a constant C such that, for A=1+2|ζ·d|,

\[
|kF(\zeta)|\le C(1+A)e^{2\sqrt A}\quad(\zeta\in Q).
\tag{R5}
\]

For every 0<x≤1, the physical scattered field of B_(x/k)(0) has a single-valued real-analytic continuation to R³\{0}, and its only real nonremovable singular point is 0.

## proof

For 0<x≤1, the terms in (R3) alternate and strictly decrease in magnitude; the ratio is x²/[2(m+1)(2l+2m+3)]≤1/6. Thus 0<j_l(x)≤x^l/(2l+1)!!. Also y_0(x)<0 and y_1(x)<y_0(x)<0. If y_l,y_{l-1}<0 and |y_l|>|y_{l-1}|, the recurrence gives

\[
|y_{l+1}(x)|=\frac{2l+1}{x}|y_l(x)|-|y_{l-1}(x)|
>2l|y_l(x)|\quad(l\ge1).
\]

Therefore |y_l(x)|≥c_x 2^(l−1)(l−1)! for l≥1, where c_x=|y_1(x)|>0. In particular, the denominator in (R1) never vanishes.

The Legendre recurrence implies |P_l(z)|≤(1+2|z|)^l. Indeed with A=1+2|z|, 2|z|/A+1/A²≤1, and P_0=1, |P_1|≤A starts the induction. At x=1 we also have (2l+1)!!≥l!, so

\[
(2l+1)\left|\frac{j_l(1)}{h_l^{(1)}(1)}P_l(z)\right|
\le C\frac{(l+1)^2 A^l}{(l!)^2}.
\]

The l=0 term is absorbed in C. Let S(A)=Σ A^l/(l!)². Since binom(2l,l)≤4^l, S(A)≤exp(2√A). Also Σl²A^l/(l!)²=A S(A), and (l+1)²≤2(l²+1). Summing proves (R5), including uniform convergence on compact complex sets.

To continue the spatial field, reverse the finite sum in (R4). The ratio of the absolute coefficient with m=l−s to the one with m=l, including the t powers, is

\[
\frac{(2l-s)!l!}{(l-s)!s!(2l)!}(2t)^s\le\frac{(2t)^s}{s!}.
\]

It follows for t>0 that

\[
|h_l^{(1)}(t)|\le e^{2t}(2l-1)!!\,t^{-l-1}.
\tag{R6}
\]

For l=0 the same bound follows directly. Combining (R6) with the preceding bounds cancels (2l+1)(2l−1)!!/(2l+1)!! and bounds the absolute l-th term of the scattered series on a real annulus ε≤t≤M by

\[
\frac{C_x e^{2M}}{\epsilon}
\frac{(x/(2\epsilon))^l}{(l-1)!},\qquad l\ge1.
\tag{R7}
\]

On a real sphere |P_l(z)|≤1. Fixed-order angular derivatives grow at most polynomially in l; this follows either from the spherical harmonic eigenvalue equation or from the differentiated polynomial formulas in smooth sphere charts. Radial derivatives in (R4) introduce only polynomial factors in l and fixed powers of ε⁻¹, with a constant depending on the derivative order and annulus. Thus the series and all derivatives converge uniformly on each such annulus. It solves Helmholtz there and hence is real analytic. It agrees with the original exterior field by (R1), and defines its single-valued continuation on the entire punctured real space.

The spherical average of the continued scattered field is exactly

\[
-\frac{j_0(x)}{h_0^{(1)}(x)}h_0^{(1)}(t)
=\frac{i j_0(x)}{h_0^{(1)}(x)}\frac{e^{it}}{t}.
\]

Its coefficient is nonzero because 0<x≤1. The average is unbounded as t→0, so the center is not removable. There are no other real singular points by the annular convergence.

To justify the radiation limit and the far-field extraction used in (R1)–(R2), fix t_0>0. Formula (R4) gives, uniformly for t≥t_0, |t e^(−it)h_l^(1)(t)|≤Σ_(m=0)^l (l+m)!/[m!(l−m)!(2t_0)^m]≤e^(2t_0)(2l−1)!!t_0^(−l). The same coefficient bound as in (R7) is summable after multiplying by the scattered coefficients. Dominated convergence therefore permits the outgoing leading-term limit term by term. For the Sommerfeld derivative, differentiating the finite polynomial gives an extra factor at most l+1 and a factor 1/t; the corresponding dominating series is still summable. Thus the summed scattered field is outgoing with precisely (R2), independently of any finite truncation.

# proposition root:physical-adversarial-tests

## statement

Neither a linear exponential support indicator on the complex observation quadric nor the real singularity locus of the full continued physical scattered field determines an unrestricted physical obstacle. These failures occur within the actual smooth sound-soft class, with the original k,d and incident coefficient.

## proof

Choose real orthonormal e_1,e_2 perpendicular to the given d and set ζ_t=d+t(e_1+i e_2). Then ζ_t·ζ_t=1, Im ζ_t=t e_2 and ζ_t·d=1. For the ball B_(1/k), (R2) is constant on this entire line. The constant is nonzero since

\[
\operatorname{Im}F(d)=\frac1k\sum_{l=0}^{\infty}(2l+1)
\frac{j_l(1)^2}{j_l(1)^2+y_l(1)^2}>0.
\]

Consequently (kt)⁻¹log|F(ζ_t)|→0, while the support function of that ball in direction e_2 is 1/k. More generally (R5) gives sublinear exponential growth along every path with |ζ_t|=O(t). Thus changing the transverse direction or taking their supremum does not repair a linear-rate support formula.

This is not an artifact of the special complex line. On the usual path ζ_t=√(1+t²)d+i tω, ω⊥d, the Legendre argument is real ≥1. The identity P_l(1+s)=Σ_(m=0)^l binom(l,m)binom(l+m,m)(s/2)^m shows P_l≥1. Every real coefficient of i j_l/(j_l+i y_l) is negative, so the real part of F on this path has magnitude bounded below by its nonzero degree-zero term. Combining that lower bound with (R5) gives exactly lim t⁻¹log|F(ζ_t)|=0.

For the singularity-locus claim, take the two physical balls with radii 1/k and 1/(2k). The preceding lemma gives precisely the same real singularity locus {0} for both. Their far fields are different: their degree-zero Legendre coefficients have imaginary parts sin²(1)/k and sin²(1/2)/k, respectively, and sin is strictly increasing on [0,1]. Thus this is a counterexample to recovering a boundary from singularity locations, not an equal-far-field obstacle pair. The complete singular germ contains more information than its location.

No coordinate transformation of the target was used. Dimensionless x=ka and t=kr are notation for evaluating exact formulas at the prescribed k. The basis e_1,e_2,d is chosen at the already fixed direction, and the coefficient-one plane wave is unchanged.

# lemma root:nonvanishing-boundary-cauchy-data

## statement

For a nonempty original admissible obstacle, q_D cannot vanish identically on any nonempty relatively open subset of ∂D. In particular the set where |q_D|>0 is dense in ∂D.

## proof

If q_D=0 on a boundary patch, use a smaller ball meeting only that original smooth patch. Extend U_D by zero to the obstacle side inside the ball. Both its Dirichlet value and its normal derivative vanish there, so integration by parts against compactly supported test functions has no surface term. The extension solves Helmholtz distributionally throughout the ball. Elliptic regularity and unique continuation make it zero on both sides. Unique continuation on the connected original exterior then makes U_D identically zero there, contradicting U_D=p+O(1/r), |p|=1. This uses smoothness of the original boundary, not analyticity of that boundary. Continuity of q_D and the just-proved absence of an open zero patch imply density.

# lemma root:traction-support

## statement

Define the compactly supported vector measure and scalar distribution

\[
M_D=\nu|q_D|^2\,dS|_{\partial D},\qquad L_D=\operatorname{div}M_D.
\]

Then supp L_D=∂D. For the empty obstacle both supports are empty.

## proof

By definition ⟨L_D,φ⟩=−∫∂D |q_D|²∂νφ dS, so its support is contained in the boundary. Given any boundary point and any neighborhood, the preceding lemma provides a smaller patch in it where q_D is nonzero. In a tubular neighborhood of this patch use signed distance ρ increasing in the ν direction and take φ=ρ χ(ρ)ψ(s), where ψ≥0 is a nonzero smooth function compactly supported on the patch and χ=1 near 0 with small compact support. Then φ is a smooth compactly supported ambient test function, φ|∂D=0 and ∂νφ=ψ. Hence ⟨L_D,φ⟩=−∫|q_D|²ψ<0. Every neighborhood of every boundary point is detected, proving equality of supports. Possible isolated or complicated zero subsets of q_D do not remove boundary points from the support.

# proposition root:global-traction-family-recovery

## statement

For each original admissible D define

\[
B_D(\tau,\omega)=\int_{\partial D}
e^{\tau\omega\cdot x}(\omega\cdot\nu)|q_D|^2\,dS,
\quad \tau>0,\quad\omega\in S^2.
\tag{R8}
\]

If two such obstacles have identical B_D for all these parameters, then D_1=D_2. This proposition does not claim that (R8) is given by the original measurements.

## proof

The compact support of L_D makes H_D(z)=⟨L_D,e^(z·x)⟩ entire on C³: the exponential power series and its finite number of derivatives converge uniformly on compact x,z sets. At z=τω,

\[
H_D(\tau\omega)=-\tau B_D(\tau,\omega).
\]

Equality of B therefore gives equality of H on R³\{0}, and at 0 by continuity. Fixing two coordinates real and applying the one-variable identity theorem in the third, then repeating in the other coordinates, proves equality on C³. In particular the Fourier transforms of the two distributions agree on real frequencies.

Here is the needed injectivity in this particular setting. L=L_1−L_2 is the divergence of a compact finite vector measure and has order at most one. For φ∈C_c^∞(R³), Fourier inversion gives φ(x)=(2π)⁻³∫exp(iξ·x)φ̂(ξ)dξ. The integral and its first derivatives converge absolutely and uniformly on the compact support of L because φ̂ decays faster than every polynomial. Thus the distribution may act under the integral. If ⟨L,exp(iξ·x)⟩=0 for all ξ, then ⟨L,φ⟩=0 for all φ. Hence L_1=L_2.

The traction-support lemma yields ∂D_1=∂D_2=S. In R³\S, each exterior G_j is both open and relatively closed: its boundary is S, using the original one-sided smooth boundary. It is connected, contains all sufficiently distant points, and is therefore precisely the unbounded component of R³\S. Thus G_1=G_2, so closure(D_1)=closure(D_2). A smooth one-sided open obstacle is regular open, D_j=int closure(D_j); hence D_1=D_2. This also covers disconnected obstacles and boundaries. If either is empty, the empty-support conclusion forces the other boundary empty; boundedness then forces that obstacle empty as well.

# Original-target attempt: extracting the traction family from one far field

The preceding proposition would finish alternative A if the original equality F_1=F_2 implied equality of every B in (R8). Unlike a conditional statement with an added geometric hypothesis, it identifies a precise information-recovery step still required from the original measurements. The family B is not substituted for those measurements.

The unweighted stress derivation and the full weighted subtraction are given in the accompanying complete stress proof, incorporated into PROOF.md. Define V_j=U_j in G_j and zero in closure(D_j). For a hypothetical equal-data pair, differences of the following integrands have compact support. The exact identity is

\[
B_{D_1}(\tau,\omega)-B_{D_2}(\tau,\omega)
=-2\tau\int_{\mathbb R^3}
\left\{\left|\partial_\omega(e^{\tau\omega\cdot x/2}V_1)\right|^2
-\left|\partial_\omega(e^{\tau\omega\cdot x/2}V_2)\right|^2\right\}dx.
\tag{R9}
\]

The braces mean a pointwise difference before integration. This is valid in the full original class through the separate smooth original boundaries, with no smooth-mismatch assertion. Equality of the far fields cancels the outer terms, but does not establish that the right-hand side is zero.

We tested the suggested central shortcut 'equal outer fields plus Helmholtz and zero walls make that compact bulk term vanish' by taking a nonzero Dirichlet eigenfunction in a ball, zero-extending it, and comparing it with zero. The outer germs agree exactly. Yet the exponential stress equals 4π(s cosh s−sinh s)/s²>0, s=τπ/k. This is an exact countermodel to the reduced cancellation step. Its exterior field is zero, so it does not satisfy the coefficient-one plane-wave condition and is explicitly not an original counterexample. The helper also gives a smooth complex ball eigenfunction with nonconstant phase, ruling out a repair based merely on excluding constant-phase cavity fields.

A direct attempt to construct a radiation-preserving weighted adjoint also fails at an explicit equation. For a constant complex vector ζ and any Helmholtz solution W,

\[
(\Delta+k^2)(e^{\zeta\cdot x}W)
=e^{\zeta\cdot x}\{2\zeta\cdot\nabla W+(\zeta\cdot\zeta)W\}.
\tag{R10}
\]

Even when ζ·ζ=0 and ζ·d=0 so the incident part of W=bar U has zero error, its scattered part leaves 2e^(ζ·x)ζ·∇bar s. This is not an outgoing homogeneous solution supplied by the original data. Removing it requires a further PDE construction whose boundary values are not fixed by the one measured field. It cannot be silently replaced by the response to new complex incident waves or by a full Dirichlet-to-Neumann operator. No small-error or high-τ argument has been established: the error in (R10) grows with ζ.

Finally, retaining just singularity locations was already refuted by the two physical balls. Retaining a complete germ avoids that counterexample, but analytically continuing an exterior layer expression is not the same as using the literal interior layer integral. The primary-paper audit in SOURCES.md locates this precise obstruction in Ramm's equation-(4) continuation. No retrieved complete proof repairs (R9) or constructs a physical violation of the original statement.

The first open arrow for the final route is therefore exactly

\[
F_{D_1}=F_{D_2}\text{ for the original fixed }k,d
\quad\Longrightarrow\quad
B_{D_1}(\tau,\omega)=B_{D_2}(\tau,\omega)
\text{ for every }\tau>0,\omega\in S^2.
\tag{OPEN}
\]

All original smooth obstacles, including nonnested pairs and possibly disconnected common exterior, remain within this unresolved arrow. It has not been verified or disproved. The sufficiency of its conclusion is a global scoped result, not the original endpoint.
