# M31 coverage of the actual two-hemisphere chart repair

This is an author-side read and applicability comparison, not an
additional fresh independent verification of M31. The complete retained
M31 input was read, including all sections of its proof and both complete
finite algebra programs and their retained outputs. The programs were
not rerun. The prior proof's cited Ax source is used in precisely its
stated one-variable form; its primary pages were not fetched again in
this bounded comparison. No verdict is substituted for a mathematical
premise.

## 1. Exact materials and read coverage

The source binding records the bytes and SHA-256 hashes of:

1. `continuation_005/finite_complex_sources/STATEMENT.md`;
2. its complete `FINITE_COMPLEX_POINT_JETS_NO_SURFACE.md`;
3. `continuation_005/verification/M31_finite_complex_point_jets_v1/proof.md`
   (the full 53059-byte submitted proof, all 1386 lines);
4. `continuation_005/complex_source_probe/SINGLE_AXIAL_COMPLEX_SOURCE_NO_SURFACE.md`;
5. `.runtime/c011_gluing_attack/PROOF.md` (the complete 13553-byte actual
   two-chart construction), and its identical public copy
   `continuation_011/hidden_overlap/PROOF.md`.

The complete M31 input was read in successive nontruncated portions;
the actual two-chart proof and the old single-axial diagnostic were
each read in full. The source-binding script checks whether the complete
author M31 proof is included in the submitted input after newline
normalization. Any earlier author-source `NOT_RUN` wording is preserved
as historical source text; this note makes no new receipt claim.

## 2. The exact theorem being applied

M31 fixes k>0 and any real unit incident direction d, finitely many
complex centers a_j, and a connected real open domain Omega containing
the exterior of a ball. For every center it assumes a single-valued,
nonzero, complex-valued real analytic root satisfying

    r_j^2=(x-a_j) dot (x-a_j),
    r_j(R theta)=R-theta dot a_j+O(R^-1)

uniformly at infinity. The dot product is complex bilinear. Under
these hypotheses the exact field

    exp(ik d dot x)
       + sum_(j,alpha) c_(j,alpha) partial_x^alpha
                         [exp(ik r_j)/r_j]

has no nonempty embedded C^1 two-dimensional zero patch contained
in Omega. In particular, one center and a zero-order jet with any
coefficient gamma are included. The domain need not be simply
connected or semialgebraic. The theorem does not require several
separately specified domains or their selected roots to glue together.

The complete retained proof contains the following carrying steps:
finite-derivative algebraic amplitudes and outgoing decay; regularization
of a C^1 zero surface to an analytic subpatch; algebraic-exponential
independence on a Nash patch; exclusion of an incident-phase class for
a nonreal center; the positive-branch unbounded-paraboloid argument for
a real center; the zero and conjugate phase equations on affine planar
slices; their two independent algebraic constraints, including missing
conjugate centers; one-variable Ax (SF) and countable synchronization
across slices; independent local monodromy of the complex quadratic
radicals; and the final Nash reduction. All of those sections were read.
No domain condition in those arguments forces the two chart roots to
agree in a bounded overlap, nor does the proof continue a physical field
through an obstacle. The monodromy step concerns algebraic radicals on
a complex auxiliary domain and is explicitly separated from that claim.

For the present single nonreal center ia e, the conjugation-completed
center set is {ia e,-ia e}; it is the missing-conjugate-center case
explicitly treated by the complete proof. It is not the exceptional
single completed real-center case. No restriction d=e enters M31.

## 3. The actual chart geometry supplies an open boundary neighborhood

Here is the full hypothesis check for the observed actual construction.
It fixes a>0, a real unit axis e, z=x dot e, r=|x| and t=z/r, and takes

    delta=a/8, eta=1/4,
    F_+=(r-a)^2/delta^2+(1-t)/(1+eta),
    F_-=(r-a)^2/delta^2+(1+t)/(1+eta),
    D_+={r>0:F_+<1},   D_-={r>0:F_-<1}.

Its compact cuts Sigma_+ and Sigma_- are respectively the closed
northern and southern hemispheres of r=a. Their common equator is
the real zero ring C of

    q=r^2-a^2-2ia z=(x-ia e) dot (x-ia e).

On Sigma_+, F_+=(1-t)/(1+eta)<=4/5, and on Sigma_-,
F_-=(1+t)/(1+eta)<=4/5. Thus each compact cut is strictly inside the
corresponding open obstacle. In particular the distance from that cut
to the corresponding compact boundary is strictly positive.

Use the full branch domains

    Omega_+=R^3\Sigma_+,    Omega_-=R^3\Sigma_-.

These domains are open and contain {r>a}. They are connected. For
Omega_+, the ball interior is connected and can be joined to the ball
exterior along the negative e-axis, crossing the omitted-cut-free
southern hemisphere. The region r>a is connected. Any remaining point
of r=a outside Sigma_+ has a small neighborhood joining these regions.
The same argument reflected in z proves connectivity of Omega_-.

The construction explicitly defines roots R_+ and R_- on these whole
domains, not merely on the exteriors G_+ and G_-. The principal root
R_0 is used outside r=a. In the interior, its sign is changed on the
upper half for R_+ and on the lower half for R_-. At an interior disk
point z=0, rho<a, the opposite principal-root limits are reconciled:
R_+ has the common disk value +i sqrt(a^2-rho^2), whereas R_- has
-i sqrt(a^2-rho^2). Since q!=0 there, the local analytic implicit
function theorem makes these genuine analytic extensions. Across the
uncut open hemisphere the original expressions agree. The only real
zeros of q are on C, which is excluded by either cut. Therefore each
R_+ or R_- is single-valued, nonzero and real analytic on its whole
connected Omega_+ or Omega_-.

At infinity both are the principal outgoing root, with the same uniform
expansion

    R_±(R theta)=R-ia(theta dot e)+O(R^-1).

Finally, because Sigma_± are strictly inside D_±, the full closed
exterior R^3\D_± and, in particular, every point of boundary(D_±)
lie in Omega_±. The positive compact cut-to-boundary distance supplies
an actual open collar across the entire boundary on which the root is
analytic and nonzero. No assertion about a boundary trace alone is
being mistaken for an interior zero-surface hypothesis of M31.

## 4. Consequence for every amplitude and every axis

Fix any k>0, any unit real d and e (independently), any a>0, and any
complex gamma!=0. On each domain Omega_± set

    U_±=exp(ik d dot x)+gamma exp(ik R_±)/R_±.

This is precisely M31 with the one complex center ia e, the one
multiindex alpha=0, and coefficient gamma. Every hypothesis has just
been checked. Therefore neither U_+ nor U_- can vanish on any nonempty
embedded C^1 two-dimensional patch contained in its Omega_±. In
particular neither can vanish on any nonempty open piece of its own
smooth obstacle boundary, let alone on that entire boundary. Gamma=0
would give the nowhere-zero plane wave directly.

The actual chart proof separately gives |U_±|>=1/2 at every boundary
point for its explicit small-amplitude range. M31 supplies a different
conclusion for arbitrary amplitude: the field cannot vanish on a whole
two-dimensional boundary patch. It does not assert pointwise
nonvanishing on the boundary for every gamma. The local axial
calculation indeed permits nodal circles for some gamma.

The two roots agree near infinity and are opposite in their hidden
overlap. This is not a loophole: M31 is applied separately on each
connected branch domain. It never asks for a root on the union agreeing
with both. Likewise, the alignment d=e used by the elementary
meridional calculation is unnecessary for the M31 application.

## 5. Real outcome and limits

The proposed constant-amplitude single-complex-source repair is already
excluded by retained M31, including the actual full-boundary
neighborhoods and arbitrary axis relative to the incident direction.
No new fresh verification or new physical exclusion claim is called
for by this test. The saved `WORKED_REDISCOVERY.md` preserves what was
actually derived before recognizing the full prior coverage: a direct
axial modulus-phase proof and its local treatment of either branch,
stationary Jacobian points, and u=0.

This comparison does not cover arbitrary continuous source distributions,
unrestricted infinite expansions, arbitrary physical scattered fields,
or roots with no stipulated outgoing branch domain. It does not supply
a physical equal-far-field pair. It does not prove the original
unrestricted fixed-plane obstacle uniqueness statement. The genuine
two-chart auxiliary example still tests gluing when the complete
Dirichlet requirement is omitted; its missing Dirichlet requirement
cannot be restored by choosing gamma in this ansatz.
