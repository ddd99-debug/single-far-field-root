Run_id: 20260908T142704Z_b63c43749fa8. Statement: # One-column time reversal closes without determining the operator

Fix the original real k>0 and d in S^2. Use the far-field convention
u^s(r theta)=exp(ikr)A(theta,eta)/r+O(r^-2) for the coefficient-one
incident plane exp(ik x dot eta). Set alpha=k/(2*pi), and define on
L^2(S^2,dS)

    (Fh)(theta)=integral_S2 A(theta,eta)h(eta)dS_eta,
    S=I+i*alpha*F,       (Jh)(theta)=conjugate(h(-theta)),
    H[h](x)=integral_S2 exp(ik x dot eta)h(eta)dS_eta.

For two original admissible sound-soft obstacles at the fixed k,d,
suppose their complete complex far-field columns agree:
A_1(theta,d)=A_2(theta,d)=a(theta). Then the known entire incident field

    q(x)=exp(-ik x dot d)-i*alpha*H[Ja](x)

has total field conjugate(U_j(x;d)) in the jth exterior and has common
far field Ja. In generalized density notation its incident density is
g=delta_-d-i*alpha*Ja. The reciprocity/unitarity data operation

    a known direct pair Sf=w gives S(Jw)=Jf

is an antilinear involution on incident data. Starting with
S delta_d=delta_d+i*alpha*a, and allowing this operation and complex
linear combinations of known direct pairs, its direct-input closure
is exactly span_C{delta_d,g}. This span contains no nonzero L^2 density.
This is a statement about the specified closure operation, not a claim
that every logical consequence of physical realizability has been listed.

Moreover, for the same k,d there exist two distinct abstract operators
F_1,F_2 on L^2(S^2) such that both are compact, normal, injective with
dense range, and have jointly real-analytic kernels obeying reciprocity
A_j(theta,eta)=A_j(-eta,-theta). Both S_j=I+i*alpha*F_j are unitary and
satisfy S_j^*=J S_j J. They have the same nonzero d-column but different
(-d)-columns. Their common-input equality space in L^2 has codimension
one, hence contains no dense incident family.

The operator construction is auxiliary and is not asserted to be the
scattering operator of any obstacle. It refutes propagation from the
listed abstract operator properties and one column to a dense incident
family. It neither supplies an original physical equal-data pair nor
proves original obstacle uniqueness.
. Proof:
# Time reversal of one measured column and an exact operator countertest

RH_MODE=RETHLAS_ONLY. This is a complete scoped derivation. No native
verifier was called by this helper. The original physical pair problem
is unresolved. The abstract operators below have no asserted obstacle
realization.

## Definitions and primary-source input

Let H=L^2(S^2,dS), with inner product (f,h)=integral f*conjugate(h),
linear in its first argument. Let Rf(theta)=f(-theta), let C be complex
conjugation, and let J=CR=RC. Thus J is an antilinear isometric
involution. Fix alpha=k/(2*pi)>0. The far-field and Herglotz conventions
are exactly those in statement.md; in particular there is no extra
4*pi factor in u^s=exp(ikr)A/r+O(r^-2).

The standard physical operator input has the following complete scope.
For a bounded sound-soft obstacle with C^2 boundary, connected exterior,
and real k>0, its plane-wave far-field operator on H has a jointly
real-analytic kernel A and satisfies

    A(theta,eta)=A(-eta,-theta),
    F-F^*=i*alpha*F^*F=i*alpha*FF^*.

It is compact and normal, and S=I+i*alpha*F is unitary. No exclusion of
interior Dirichlet eigenvalues is needed for these identities. Smooth
obstacles in the original problem meet this scope.

Source: David Colton, *Inverse Acoustic and Electromagnetic Scattering
Theory*, in Inside Out: Inverse Problems, MSRI Publications 47 (2003).
paper_id=Colton-MSRI-47-2003; arXiv id=not applicable;
theorem_id=reciprocity (3-1), Lemma 3.3, Theorem 3.4 and the following
scattering-operator identity, printed pp.80--83. The normalization is
(2-7), printed p.71; the exterior problem is (2-3).
Primary PDF: <https://library.slmath.org/books/Book47/files/colton.pdf>.
Local PDF and extracted text are in downloads/colton_msri_2003.*.
The complete proofs of Lemma 3.3 and Theorem 3.4 and their surrounding
definitions were read. They use Green identities for two arbitrary
Herglotz incidences; their total Dirichlet traces make the obstacle
boundary form zero, yielding the operator identity, not just its
single-input optical specialization. Reciprocity then gives normality.

The scalar optical equality alone in the earlier controller M6 is not
being treated as this stronger operator input. The controller's M6,
M7 realization, and M8 circulation files and actual correct reports
were read as instructed; none is a premise for the new countertest.

We also use the following exact Rellich statement in this source's
connected-exterior setting: if a Helmholtz solution on the exterior
of a bounded obstacle satisfies the Sommerfeld radiation condition
and has zero far-field pattern, it vanishes on that exterior.
paper_id=Colton-MSRI-47-2003; theorem_id=Theorem 3.1;
arXiv id=not applicable; printed p.80. Its complete spherical-harmonic
proof was read: each radial harmonic coefficient is a multiple of the
outgoing spherical Hankel function, vanishing far field makes every
multiple zero, and analyticity extends the vanishing through the
connected exterior. Consequently the homogeneous radiating Dirichlet
problem has only the zero solution. Indeed, Green's identity on the
exterior truncated by a large sphere gives zero imaginary flux; the
Sommerfeld asymptotic then gives k times the squared L^2 norm of the
far field equal to zero, and Rellich applies. This proves the uniqueness
used below without an interior spectral exclusion.

The kernel symmetry directly gives F^*=JFJ. Because J is antilinear,

    JSJ=I-i*alpha*JFJ=I-i*alpha*F^*=S^*.                 (1)

Multiplying the unitary relation using (1) gives

    SJS=J,       (JS)^2=I.                              (2)

The sign change of i under J is essential.

## Generalized plane-wave densities

The notation F delta_eta means A(.,eta); delta_eta is a distribution,
not an L^2 vector. Since F has smooth kernel, it maps distributions
continuously to smooth functions. S=I+i*alpha*F therefore acts on
distributions, and J extends there by reflection and conjugation.
Identities (1)--(2) remain valid on distributions. For example S^*S-I
is an operator with smooth kernel which is zero on L^2; its kernel is
therefore identically zero and it annihilates all distributions as well.
This justifies the use of delta_eta without pretending it lies in H.

# lemma lem:known-time-reversed-incidence

## statement

If a=F delta_d and w=S delta_d=delta_d+i*alpha*a, then

    g=Jw=delta_-d-i*alpha*Ja,
    Sg=delta_-d,             Fg=Ja.                     (3)

For two physical operators with the same column a, all quantities on
the right are common and known.

## proof

Apply SJS=J to delta_d to get S(Jw)=J delta_d=delta_-d.
Subtract g from this equality and divide by i*alpha. This gives
Fg=Ja. The calculation uses the full operator relations and nothing
about equality of columns at other directions. QED.

# lemma lem:physical-field-meaning

## statement

For a physical sound-soft field U=p_d+u^s with far field a, the total
field for the entire incident field

    q=p_-d-i*alpha*H[Ja]

is exactly conjugate(U) on its exterior. Its outgoing scattered field
has far field Ja.

## proof

For any smooth rho on S^2, integration on the sphere gives

    H[rho](r theta)
      = 2*pi/(i*k*r) [exp(ikr)rho(theta)
                     -exp(-ikr)rho(-theta)] + O(r^-2).  (4)

The expansion holds uniformly in theta, with the corresponding radial
derivative expansion. Here is a direct justification of the leading
terms and remainder. Write t=theta dot eta and average rho over the
circle with that t. This gives a smooth function b_theta(t) on [-1,1],
with b_theta(1)=2*pi*rho(theta) and
b_theta(-1)=2*pi*rho(-theta). Smoothness at the endpoints follows from
averaging the Taylor expansion of rho in tangent coordinates: odd
angular monomials vanish. Two integrations by parts in
integral_-1^1 exp(ikr*t)b_theta(t)dt give (4) with O(r^-2).
The same argument after differentiating in r gives the claimed radial
control. Uniform bounds follow by compactness of the sphere.

Since Ja(-theta)=conjugate(a(theta)), and
2*pi/(ik)=1/(i*alpha), the field

    conjugate(U)-q=conjugate(u^s)+i*alpha*H[Ja]

has its incoming exp(-ikr)/r terms cancel. Its remaining leading term
is exp(ikr)Ja(theta)/r, and the differentiated expansion proves the
Sommerfeld radiation condition. It solves Helmholtz in the original
exterior, and conjugate(U) has zero trace on the sound-soft boundary.
Thus conjugate(U) is the physical total field for q, by uniqueness of
the outgoing Dirichlet scattering problem. This also proves (3) in
physical field terms. No new boundary condition or incidence
normalization is substituted into the original target. QED.

# lemma lem:two-cycle-closure

## statement

Consider the following data operations: complex linear combinations of
known direct pairs Sf=w, and the operation Sf=w -> S(Jw)=Jf obtained
by unitary inversion and reciprocity. Starting from the single pair
S delta_d=delta_d+i*alpha*a, the direct incident densities generated
are exactly

    E=span_C{delta_d,g},    g=delta_-d-i*alpha*Ja.         (5)

This space is two-dimensional and E intersect L^2(S^2)={0}.

## proof

The map T=JS on direct inputs is antilinear and T^2=I by (2).
It takes delta_d to g and g back to delta_d. Therefore it leaves the
complex span (5) invariant and cannot generate anything outside it.
Both generators are obtained, so with complex linear combinations
the closure is exactly that span.

The two Dirac masses delta_d and delta_-d have distinct supports,
because d and -d differ on S^2. In a combination b*delta_d+c*g,
the singular terms are b*delta_d+c*delta_-d. A smooth correction
-c*i*alpha*Ja cannot cancel either mass. Hence if this combination
belongs to L^2, b=c=0. This proves both conclusions.

Reciprocity also gives an adjoint row:
S^*(J delta_d)=Jw. Unitary inversion converts precisely this pair
back to Sg=J delta_d. It is not a new independent direct column.
Applying S to w without a known response S w would be an unsupported
step; unitarity supplies S^*w=delta_d instead. This is the first
failure of a naive power-iteration argument.

The lemma describes these specified valid operations. It does not
assert that physical realization cannot supply additional information
by another argument. The next construction addresses the stronger
claim based only on the abstract operator properties. QED.

# lemma lem:finite-dimensional-reciprocal-block

## statement

There are symmetric unitary 3-by-3 matrices S_1^K,S_2^K which agree
on v=(1,i,0)^T and disagree on conjugate(v), with neither matrix
having eigenvalue one.

## proof

Let dagger denote conjugate transpose and put

    P = [[1,0,0],[0,0,1],[0,1,0]],
    h = (i,1,-1)^T/sqrt(3),
    Q = P(I-2*h*h^dagger),
    S_1^K=i*P,              S_2^K=i*Q.

The vector h has norm one. Hence I-2*h*h^dagger is a unitary
reflection, and P,Q are unitary. Since Ph=-conjugate(h),

    Q=P+2*conjugate(h)*conjugate(h)^T
      = [[1/3,-2i/3,2i/3],
         [-2i/3,2/3,1/3],
         [2i/3,1/3,2/3]].                               (6)

Thus P,Q, and both S_j^K are symmetric. Also
h^dagger*v=0 and h^dagger*conjugate(v)=-2i/sqrt(3).
Therefore Qv=Pv, whereas Q conjugate(v) differs from
P conjugate(v).

The eigenvalues of P are 1,1,-1. To find those of Q, its vector
(0,1,1)^T is an eigenvector with eigenvalue 1. On the span of
(1,0,0)^T and (0,1,-1)^T/sqrt(2), its matrix is

    [[1/3,-2*sqrt(2)*i/3],[-2*sqrt(2)*i/3,1/3]],

so the other eigenvalues are (1+2*sqrt(2)*i)/3 and
(1-2*sqrt(2)*i)/3. After multiplication by i, none of the eigenvalues
of either matrix is one. QED.

# lemma lem:analytic-sphere-embedding

## statement

The preceding blocks extend to operators S_1,S_2 on H so that
F_j=(S_j-I)/(i*alpha) are compact, normal, injective, have dense
range, and have jointly real-analytic reciprocal kernels. The d-columns
of F_1,F_2 agree and are nonzero, but their (-d)-columns differ.

## proof

Choose orthonormal real vectors e_1,e_2,d and put

    b=1/sqrt(4*pi),
    v_1=sqrt(2/3)*e_1-d/sqrt(3),
    psi_0(theta)=b,
    psi_1(theta)=i*sqrt(3/(4*pi))*(theta dot v_1),
    psi_2(theta)=sqrt(15/(4*pi))*(theta dot d)*(theta dot e_2).

These are an orthonormal triple in H. Norms follow from the sphere
moments integral(theta dot v_1)^2=4*pi/3 and
integral(theta dot d)^2(theta dot e_2)^2=4*pi/15.
Different degrees give orthogonality (or use parity and the zero mean
of the product in psi_2). Each is fixed by J: psi_0 and psi_2 are
real and even, while psi_1 is imaginary and odd.

Let K be their span, in the displayed basis. The projections of the
generalized input masses onto K have coordinate vectors

    delta_d:  b*(1,i,0)^T,
    delta_-d: b*(1,-i,0)^T.                              (7)

Let H_l be the degree-l spherical harmonic space. Let
L=(H_0 direct-sum H_1 direct-sum H_2) orthogonal-complement K
within that finite-dimensional sum. Define S_1,S_2 as follows:

- on K, use S_1^K and S_2^K from the previous lemma;
- on L, both are scalar multiplication by exp(-i/10);
- on H_l for l>=3, both are scalar multiplication by exp(i*tau_l),
  where tau_l=-exp(-(l+1)^2).

This is an orthogonal direct-sum definition. Every block is unitary,
so each S_j is unitary. On the J-fixed K basis it has a symmetric
matrix, giving S_j^*=JS_jJ. The other summands are J-invariant, and
the same relation follows there from conjugation of the scalar phase.

Consequently F_j is normal and obeys F_j^*=JF_jJ. Direct expansion of
unitarity also gives the complete optical operator identity

    F_j-F_j^*=i*alpha*F_j^*F_j=i*alpha*F_jF_j^*.

The eigenvalues of S_j on K are not one by the previous lemma. None
of the scalar phases on L or H_l is one either. Thus F_j is injective.
Its eigenvalues on H_l tend to zero, and only finitely many other
eigenvalues occur, so F_j is compact. Its range contains every finite
linear combination of its orthonormal eigenvectors, proving density.

Here is an explicit check of the analytic kernel, including the tail.
The kernels on K and L are finite sums of polynomial restrictions in
theta and eta. The kernel of the orthogonal projection onto H_l is

    (2*l+1)/(4*pi)*P_l(theta dot eta),

where P_l is the Legendre polynomial. This addition formula follows
by rotational invariance of the reproducing kernel: the unique zonal
degree-l harmonic is proportional to P_l, and the trace integral fixes
the coefficient at (2*l+1)/(4*pi). Hence the infinite tail of F_j is

    sum_(l>=3) [(exp(i*tau_l)-1)/(i*alpha)]
               *(2*l+1)/(4*pi)*P_l(theta dot eta).       (8)

For complex |z|<=M with M>=1, the Legendre recurrence gives
|P_l(z)|<=(2*M+1)^l by induction. Meanwhile
|exp(i*tau_l)-1|<=|tau_l|=exp(-(l+1)^2).
The series (8) therefore converges uniformly on every compact complex
z-set and defines an entire function of z. This proves joint real
analyticity on S^2 cross S^2. The blocks on K have symmetric matrices
in a J-fixed basis, so their kernels obey
A(theta,eta)=A(-eta,-theta); the same is immediate for the projection
kernels and (8). Thus reciprocity holds pointwise, not merely weakly.

Only the K blocks differ. Their difference is

    F_2-F_1=(2/alpha)*conjugate(h)*conjugate(h)^T          (9)

in the K coordinates, and zero on K-perpendicular. Equations (7) and
h^dagger*v=0 show that the d-columns agree. Their common K projection
is the nonzero vector

    b/(i*alpha)*(i-1,-i,-1)^T,

so the common full column is nonzero, regardless of the common tail.
For the (-d)-column, (9) gives the nonzero K vector

    -4*i*b/(alpha*sqrt(3))*conjugate(h).                 (10)

The difference operator (9) has rank one. Its equality kernel
{f in H:F_1f=F_2f} is therefore a closed codimension-one subspace,
which cannot contain a dense subset of H. All identities in this
construction are exact. No obstacle has been assigned to these
operators. QED.

## Scope and first unresolved physical implication

The physical time-reversed incidence gives conjugate(U), a familiar
second solution; it does not supply the missing column for p_-d by
itself. The exact relation is

    F delta_-d - i*alpha*F(Ja)=Ja.

Both terms on the left are unknown separately. Replacing this by a
known value for either term is unjustified. The two-cycle calculation
identifies that failure directly, and the reciprocal unitary analytic
countertest proves that the listed abstract properties cannot repair
it, even with injectivity and dense range of both F_j.

The single first open arrow for this route is: **actual complete
sound-soft obstacle realizability supplies additional constraints that
turn one-column equality into information sufficient to exclude the
original physical pair**. The constructed operators do not address
that realizability condition. No statement about trapped physical
phase, union/intersection surgery, or minimal extension circuits is
made here, and no original target is claimed solved.

## Reproducibility

The proof is symbolic. The explicit 3-by-3 matrices, sphere moments,
Legendre bound, and Gaussian coefficient bound suffice to reconstruct
the operator pair. The exact Gaussian-rational matrix check in
exact_matrix_audit.py was run successfully; its complete output is
exact_matrix_audit.json. It is supplementary and does not replace the
infinite-dimensional proof.
Primary source context and retrieval records are in SOURCE_AUDIT.md.
All new files are confined to this helper's owned directory and native
append-only memory; verification and promotion remain root-controlled.

# theorem thm:one-column-operator-boundary

## statement

Under the physical definitions and normalization in statement.md, a
common plane-wave far-field column a at the prescribed d supplies the
common incident field q=p_-d-i*alpha*H[Ja], with total fields
conjugate(U_j) and common far field Ja. The direct-input closure under
complex linear combinations and reciprocity/unitary inversion is
exactly span_C{delta_d,delta_-d-i*alpha*Ja}, contains no nonzero L^2
density, and is invariant under the antilinear involution JS.

For every k>0 and d there also exist two distinct abstract compact
normal injective far-field operators with dense ranges, jointly
real-analytic reciprocal kernels, and unitary S_j=I+i*alpha*F_j,
S_j^*=JS_jJ, whose common d-column is nonzero but whose (-d)-columns
differ. Their common-input equality space has codimension one.
These are auxiliary operators with no asserted obstacle realization;
the original sound-soft uniqueness/counterexample alternatives remain
unresolved.

## proof

Apply known-time-reversed-incidence and physical-field-meaning for the
physical formula. Two-cycle-closure gives the precisely specified
iteration conclusion. Finite-dimensional-reciprocal-block and
analytic-sphere-embedding construct the two abstract operators with
every stated property. The codimension-one equality kernel excludes
a dense family on which they agree. Nothing in that construction
asserts sound-soft obstacle realizability, so it has exactly the scope
claimed. QED.


Use AGENTS.md to verify the above proof for the statement.