# M006: analytic unitary scattering algebra does not regularize a single incoming atom

R005 AUTHOR_RESEARCH; exact abstract stress test of a proposed global operator inference. This is NOT a physical obstacle pair, not a new physical illumination, and not a counterexample to CB2D or M. It reuses the fixed R002 heat-kernel diagnostic and adds precisely unitarity, reciprocity and nonzero common scattering of the chosen atom.

## Tested arrow

The attempted sufficient inference is: two unitary operators I plus analytic smoothing, obeying the usual simultaneous antipodal and transpose reciprocity symmetries, with finite-dimensional relative distributional kernel and a nonzero common scattered column at the prescribed atom, cannot agree on that single atom.

This inference is false. Thus an actual two-wall proof must use more than these scattering-algebra properties. The missing original PDE/source structure cannot be replaced by them.

## Construction and spaces

Use the circle with normalized measure dtheta/(2pi), complex Hilbert space L2 and distributions D'. Write delta_alpha for the evaluation distribution normalized by <delta_alpha,phi>=phi(alpha). Let 1 be the constant unit vector and P0 its orthogonal projection; P0 delta_alpha=1. Fix the prescribed alpha.

Let f(theta)=sin(theta-alpha), and E e_n=exp(-n^2)e_n for e_n=exp(in theta). E has the entire periodic kernel sum_n exp(-n^2)exp(in(theta-beta)); this converges normally for complex theta,beta on every compact set. Let P_f be orthogonal projection onto span{f} and set
  E0=E-exp(-1)P_f,
  K=M_f E0 M_f.
E0 is positive self-adjoint, has norm at most one, and has kernel exactly span{f} even on distributions. The last assertion follows directly from Fourier coefficients: the sine combination at n=±1 is its sole removed mode, the cosine combination and every other multiplier remain nonzero.

K has a real analytic (indeed entire periodic) symmetric kernel, is positive self-adjoint on L2, and has norm at most one. It commutes with the antipodal map Jg(theta)=g(theta+pi), since M_f anticommutes with J while E0 commutes with it. These statements follow from the displayed finite-rank subtraction and multiplication, with no PDE surrogate assumed.

## Exact distributional kernel

Claim:
  ker_D' K = span{1,delta_alpha,delta_(alpha+pi)}.       (1)

If Kg=0, put v=E0(fg). This is analytic, since a distribution has polynomially growing Fourier coefficients and the heat factors decay faster than any exponential; the finite-rank subtraction is analytic too. The relation f v=0 forces v=0 on the open complement of two points and hence everywhere. Thus fg=c f for a scalar c. Therefore f(g-c)=0. At each simple zero of f, a distribution annihilated by f is a scalar point mass: reduce to xT=0 and use x delta^(j)=-j delta^(j-1). This proves (1); the converse is immediate.

In particular ker_L2 K=span{1}. The distributional kernel has finite dimension three but contains the single prescribed atom. Unlike the original R002 test, it also has one smooth direction that will permit NONZERO common scattering at that atom.

## Unitary operators with actual algebraic scattering symmetries

Choose 0<epsilon<pi and define the bounded unitary
  U=exp(i epsilon K).
Its extension to distributions is defined by U=I+(U-I), with the convergent analytic smoothing series
  U-I=sum_(j>=1) (i epsilon)^j K^j/j!.

This series has an analytic kernel. For a fixed complex compact set of theta,beta, the first term is analytic. For j>=2, write the kernel as the product of its two analytic exterior K factors and the L2 operator K^(j-2); Cauchy-Schwarz bounds it uniformly there by C_B^2 ||K||^(j-2). The factorial series converges normally. Thus no unproved preservation of analytic smoothing under functional calculus is required.

Since K is positive with spectrum in [0,1], exp(i epsilon lambda)-1 vanishes in that interval only at lambda=0. Therefore ker_L2(U-I)=span{1}. On distributions the kernel remains exactly (1). To see this without a distributional spectral theorem, factor
  U-I=K h(K), h(lambda)=(exp(i epsilon lambda)-1)/lambda,
  h(0)=i epsilon.
If (U-I)g=0 for g in D', then u=Kg is analytic and lies in L2. The series identity gives h(K)u=0. The continuous h has no zero on [0,1], so the ordinary L2 spectral theorem makes h(K) invertible and u=0. Conversely Kg=0 gives Ug=g. This proves the assertion.

K has a symmetric kernel under transpose and commutes with J; hence every power and U have the same transpose and antipodal symmetries. Also K1=0 and self-adjointness imply KP0=P0K=0.

Take a=pi/4, set V=exp(i a P0), and define
  S1=V^2=exp(2ia P0),
  S2=V U V=S1 U.
These commute where indicated because K and P0 annihilate each other. S1,S2 are unitary, I plus analytic smoothing, transpose-symmetric and antipodally invariant. For their smoothing kernels s_j this implies
  s_j(theta,beta)=s_j(beta,theta)
                =s_j(beta+pi,theta+pi),
the usual algebraic reciprocity form after the harmless convention for the free angular identification. No claim is made that an obstacle realizes either operator.

## Single-atom agreement with nonzero common scattered column

By (1), U delta_alpha=delta_alpha. Therefore
  S2 delta_alpha=S1 delta_alpha
               =delta_alpha+(exp(2ia)-1)1
               =delta_alpha+(i-1)1.                         (2)
The common scattered column is the nonzero smooth constant (i-1)1. This is not the transparent composite-standing-wave mechanism of the physical R002 diagnostic.

Since S1 is invertible and S2-S1=S1(U-I),
  ker_D'(S2-S1)=span{1,delta_alpha,delta_(alpha+pi)},           (3)
while its L2 kernel is exactly the constants. Thus finite compatibility dimension, analytic smoothing, positivity of the generating K, unitarity, antipodal reciprocity and nonzero common scattering still do not exclude an individual incoming atom.

The time-reversed input generated by conjugation and S1 likewise lies in this three-dimensional distributional compatibility space; it is not a reason for an infinite-dimensional kernel. This addresses the attempt to get unlimited independent inputs from the two physical phases using only unitary algebra.

## Scope and first unsupported line

The exact refuted statement is the operator-algebra implication preceding the construction. It is not the claim that an ACTUAL nested obstacle kernel contains the atom. K, S1 and S2 were not derived from a material or from original source q; no geometry, matching calculation, physical scattering simulation or alternative illumination was created.

The actual two-wall Cauchy/Calderon range constraints may rule out this algebraic model. Those are precisely the extra conditions that a successful route must exhibit. The first unpaid line remains a source-specific exclusion of the prescribed atom in the actual range intersection, not a general kernel regularity assertion. In particular, this stress test does not weaken the original target or change p.

## Dependencies and reproduction

The base heat diagnostic is the fully read fixed R002 N2b/ANGULAR_REGULARITY_FAILED_STEP_005.md. The fixed R002 A/PHYSICAL_REGULARITY_BOUNDARY_002.md was read in full: it disproves blanket regularity by a finite atomic standing-wave physical pair while excluding every single atom; its source is not changed or rerun here. The present additional construction pays the unitary/nonzero-column conditions explicitly and is abstract only.

Reproduce the Fourier kernel of E0, the simple-zero distribution calculation, the norm-convergent exponential series, the ordinary L2 spectral factorization and (2)-(3). This is an exact symbolic failed-route certificate, not numerical evidence or independent acceptance.

