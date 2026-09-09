# Independent author-side review of the spectral repair candidate

RH_MODE=RETHLAS_ONLY. Problem id: `relay001/continuation_009_third_pass`.
Role: independent mathematical reviewer, inherited GPT-6 Astra / ultra.
Visibility: the third-pass input and permitted complete proofs, the newly
written Borel and spectral packets, and public primary literature. This is
an author-side review within the same lane, not a final nonauthor audit or
the whole-original verification service.

Reviewed file: `../SPECTRAL_REPAIR_ATTACK.md`.
Reviewed SHA256:
`16c3193b501e2ad8c9b2782c3d78c6e0211695022df2424bbe7f6a263b8b7a48`.
No edits to that file were made by this reviewer. A final recheck of the
three root-authored clarifications is recorded in the addendum below.

The conditional bounded-shell repair and the flat-dilation obstruction
survive independent reconstruction. The first unsupported implication is
the one stated in the candidate: global entire-plus-outgoing realization
of the repaired exact shell field. The reviewed proof does not take that
step. Three presentation clarifications below would make the supporting
estimates and references easier to audit; they do not require a change of
the claimed scoped mathematical result.

## 1. Hypotheses and what is actually repaired

The hypothesis is one actual smooth real family of nested shells, plus one
actual complex Helmholtz family on a fixed neighborhood containing those
shells, with dipole initial field and flat traces on both moving boundaries.
No analytic parameter series or spectral simplicity is assumed. These are
precisely the relevant conditional conclusions of the Borel packet.

The output is a flat inner graph correction preserving all formal jets,
and two independent real Dirichlet eigenfunctions at exactly eigenvalue 1
on the corrected shell. Combining them yields the claimed exact complex
field. This is a bounded-shell statement. The proof does not construct
incident or outgoing parts for that field on all of space.

I checked the base eigenspace independently against the supplied main
retained allorder argument: the determinant vanishes only in angular degree
one. At its inner j1 root the irregular coefficient is zero, hence the
three real basis functions are exactly c j1(r)theta_i. Their normalization
constant is positive and their cross products integrate to zero. Thus the
rank-three cluster and the real/imaginary initial independence have the
required base.

## 2. Smooth cluster and high spatial norms

Under the unitary transformation u->sqrt(J)(u composed with T), the
Dirichlet domain is the fixed H2 intersect H10. Smooth coefficients give
a smooth operator family from that domain into L2. On a base spectral
contour the resolvent inverse persists by a Neumann series, uniformly
around the compact contour. The Riesz projection is therefore smooth in
L2 operator norm; reality, orthogonality and rank three follow from
self-adjointness and spectral separation. There is no need to choose
individual eigenvalue branches.

Here is an explicit version of the candidate's high-Sobolev smoothing
sentence. Use R(z)=(z-L)^(-1), a fixed point c, and any integer N>=1.
Spectral calculus and residues give

    P=(1/(2pi i)) integral_Gamma (z-c)^(N-1) R(z)^N dz.              (R1)

On a scalar eigenvalue inside the contour the residue is
(N-1)!^(-1) times the (N-1)-st derivative of (z-c)^(N-1), hence one;
outside it is zero. Smooth boundary elliptic estimates show that R(z)
maps Hs into H^(s+2) for each finite nonnegative integer s. These estimates
are uniform for parameters in a sufficiently small compact neighborhood,
because ellipticity, boundary charts and coefficient norms are uniformly
controlled. Differentiated resolvent identities have factors R (dL) R,
with dL of order two, and the same fixed finite estimates apply. Formula
(R1) therefore makes P smooth from L2 to H^(2N) for arbitrary finite N.
It justifies the smooth frame in every finite spatial norm. Using simply
the unweighted contour integral of R(z)^N for N>1 would give zero; the
weight in (R1) is a useful explicit safeguard.

Projecting the initial basis and applying the positive Gram inverse square
root is valid near the base. All matrices involved are finite, smooth and
nondegenerate. Compression is a real symmetric smooth matrix.

## 3. Bilinear Hadamard identity and five controls

At the base every frame vector satisfies (-Delta-1)phi_i=0 and zero
Dirichlet trace. Differentiating its physical zero trace gives the
Eulerian boundary derivative u_i'=-h partial_nu phi_i. In the derivative
of the bilinear energy minus mass, two integrations by parts give
the two terms -h(partial_nu phi_i)(partial_nu phi_j), while the moving
boundary supplies one term of the opposite sign. The sum is

    -integral_boundary h partial_nu phi_i partial_nu phi_j.

Unitary/frame derivatives introduce no base compression term because
the compressed L-1 is exactly zero there. This reconstruction checks the
candidate's sign independently.

For an inner *radial* displacement h, shell outward velocity is -h and
partial_nu phi_i=-c kappa_a theta_i. The derivative is therefore positive:

    c^2 a^2 kappa_a^2 integral_S2 h theta_i theta_j.

For A=(5M-tr(M)I)/2, one has tr A=tr M. The fourth moment gives

    integral_S2 (theta^T A theta)theta_i theta_j
       =(4pi/15)(tr A delta_ij+2A_ij)=(4pi/3)M_ij.                 (R2)

Thus the five stated matrices control precisely entries 11,22,12,13,23,
with the displayed nonzero common factor gamma. Both off-diagonal
entries of a symmetric basis matrix must be one; the candidate uses
that convention. The resulting derivative in the five scalar controls
is the identity. No unproved density or approximate rank argument occurs.

## 4. Flat quasimodes and aligned frame

The unitary pullbacks of Re U and Im U solve the transformed Helmholtz
equation exactly. Their boundary values are flat. A fixed collar extension
of those traces is continuous in every smooth norm. Subtracting it gives
real Dirichlet w_i with residual (L_t-1)w_i flat, and changes the fields by
a flat amount.

On the complementary spectral space the distance from 1 is uniform.
The candidate's identity

    (1-P)w=(L-1+P)^(-1)(1-P)(L-1)w

is correct: on the complement it is ordinary inversion of L-1, and the
right side has no cluster component. On the cluster, L-1+P=L, whose
three eigenvalues remain close to 1, so this augmented operator is
invertible on the whole space. Elliptic estimates for its inverse and
the smoothing P give flatness in every fixed Sobolev norm.

The projected w_1,w_2 remain independent. Their Gram–Schmidt coefficients
are smooth and bounded near zero, so their normalized frame vectors
retain flat residuals. Symmetry then makes both first matrix rows and
columns flat. The third vector can be selected from projected phi_z
after subtracting the first two components. This step does not require
the two small cluster eigenvalues to be individually differentiable.

## 5. Flat finite-dimensional IFT and exact two-dimensional kernel

After adding eta controls, the candidate projects the already aligned
frame into the new cluster and orthonormalizes. At eta=0 the frame stays
exactly the aligned one, so F(t,0) is flat. At the base the frame derivative
terms vanish and (R2) gives D_eta F=Id. Ordinary finite-dimensional smooth
IFT therefore gives a smooth eta(t).

The written proof of flatness is valid without an analytic assumption:

    F(t,eta(t))=F(t,0)+B(t)eta(t),
    B(t)=integral_0^1 D_eta F(t,s eta(t))ds,
    eta(t)=-B(t)^(-1)F(t,0).

B is smooth and invertible near zero. Every derivative of the right side
is flat by Leibniz's rule. The corrected compressed matrix is exactly
diag(0,0,A33). Since the spectral cluster is invariant, this gives two
exact eigenfunctions, not only two zero Rayleigh quotients. The candidate
correctly allows the total multiplicity to remain three.

The smooth coefficient matrix expressing the two original projected
quasimodes in the aligned frame is invertible. Retaining it while
replacing the frame by the corrected first two eigenvectors reconstructs
the original Re U and Im U jets. A smooth function of a flat eta changes
by a flat amount, including in every fixed Sobolev norm. The same holds
for the corrected reference map/Jacobian. This proves the comparison
under reference pullbacks claimed in the theorem. Spatial Sobolev
embedding then gives every fixed smooth norm. Reality and independence
persist. No loss of a formal jet was found.

## 6. Incidence kernel and flat-dilation countertest

The kernel lemma is correct under its stated nested, connected-shell and
connected-exterior hypotheses. Equal farfields give equality of the
scattered fields in the outer exterior; the common incident makes the
total fields equal there too. The inner total field consequently has
zero trace on both shell boundaries and is a Dirichlet eigenfunction.
If that eigenfunction vanishes, unique continuation in the inner exterior
makes the entire incidence equal to an outgoing field outside a ball.
Its globally regular Green flux is zero, forcing zero farfield and then
zero field. Thus the map to the finite-dimensional eigenspace is injective.

The dilation obstruction is exact. At every chosen t_n, dilation by c
multiplies all shell eigenvalues by c^(-2). The excluded c form the
countable set sqrt(lambda_j(t_n))/k, leaving arbitrarily close allowed
values on either side of 1. The bump intervals with radius t_n/8 are
disjoint. The chosen amplitudes give, for each fixed q,N,

    |a_n| delta_n^(-q)t_n^(-N)
         <=2^(-n^2)delta_n^(n-q)t_n^(n-N) ->0.                      (R3)

For large n the two extra exponents are nonnegative, and the estimate
implies smooth flat gluing at zero. Positivity can be enforced while
choosing the amplitudes by also requiring |a_n| ||beta||_infinity<1/2.
Multiplying both graphs by this positive flat scale preserves their jets
and geometry. Smooth direct scattering dependence preserves the flat
farfield contrast. At t_n the exact nonresonance and kernel lemma exclude
every nonzero entire incidence, rather than only the original realized one.

This really excludes a universal *incidence-only* exact correction for
arbitrary realizations of the jets. It is compatible with the preceding
theorem, which changes the inner graph to restore a double shell
eigenvalue. It does not exclude a successful specially chosen graph-and-
incidence correction or resolve the original plane-wave problem.

Two small textual clarifications are advised:

1. Start t_n=2^(-n) at n>=n0, choosing n0 so all bump supports lie in the
   stated common interval. This only discards finitely many indices.
2. Cite `lem:actual_smooth_scattering_transfer` in the Borel packet for
   the flat graph-perturbation transfer. The Borel packet uses the primary
   analytic direct-scattering theorem plus a fixed-sphere Green map;
   calling it an exact-DtN proof is an inaccurate cross-reference.

The normalization y=kQ^T x, Qe_z=d was checked: exp(iy_z) becomes exactly
exp(ikx·d), and the outgoing exp(ir)/r normalization multiplies farfields
by k^(-1) with observation rotation Q^T. All displayed geometrical
properties survive that rigid map and positive scaling.

## 7. Retrieval, limitations, and disposition

The native search was called on the cluster/Hadamard claim and returned
Haddad–Montenegro arXiv:1505.02453, Theorems 1 and 3, plus unrelated
spectral material. I read the existing newly downloaded extracted
definitions, Theorem 1 and the proof of Theorem 3. The simple-real-root
condition prevents using that theorem to preserve a double eigenvalue;
the candidate explicitly recognizes this. The review above instead
reconstructs the entire-cluster resolvent argument and the bilinear
shape derivative. No eigenbranch theorem with missing hypotheses is
used. The actual native response is retained in
`logs/.../borel/spectral_review_search.json`.

No numerical computation or verification service was performed. No
canonical state, original target, other workspace or root proof file
was changed. This author-side reconstruction is evidence for a fresh
controller review, not final certification.

First open arrow: the repaired exact shell eigenfield with all original
formal jets admits a globally entire incident plus outgoing exterior
realization in the required incidence class.

## Final recheck of the root-authored clarifications

The root preserved the initial source as
`../versions/SPECTRAL_REPAIR_ATTACK.v1.md` and incorporated precisely the
three clarifications identified in this review. I compared the full lines
of that preserved version against the new current file and read each
changed paragraph. The differences are confined to:

* the weighted repeated-resolvent contour formula for arbitrary finite
  Sobolev smoothing and parameter derivatives;
* an explicit starting index n0 placing all flat-dilation bump intervals
  inside the common parameter neighborhood;
* the correct reference to the Borel packet's actual smooth direct
  scattering transfer.

The formula, quantifiers and revised reference are correct. No new
mathematical gap was introduced. Final reviewed spectral packet SHA256:

`4e1ace7c661e28ba8d7e62910297a4670cdf02f0ef9028f0ee171aa2f035e98f`.

I also read the fresh `../CAUCHY_REALIZATION_BOUNDARY.md` to understand the
root's sharpened remaining arrow. Its outward-normal convention gives
`C_b v=partial_nu v-T_b(v|Gamma)` and the spherical multiplier
`-i/[R^2 h_l(R)]`; the matching-traces gluing argument uses that sign
consistently. Its hostile local Cauchy data are explicitly not claimed to
be the correlated two-zero-boundary eigenfield. This brief consistency
check is not a replacement for the separate requested review of that
packet.

Terminal verdict for the original task: **CHECKPOINT**.
