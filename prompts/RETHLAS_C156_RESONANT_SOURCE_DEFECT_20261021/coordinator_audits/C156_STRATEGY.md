# C156 strategy assessment: actual forcing defects, with a complex-intersection veto

**Status: AUTHOR_RESEARCH / coordinator-side strategy analysis.** This is not a
native Rethlas verification, a Lean proof, a new accepted exclusion, or an
instruction to start a local activation. All proposed proof obligations below
remain obligations unless an explicit derivation is supplied here. This file
does not change the frozen C155 scope.

## 1. Recommendation

The next main task should seek a **nonzero defect of the original physical
forcing on a complete surviving shell eigenspace**. It should not ask for W/DC
again without a new operator or a new source of information.

For a complete block E and its original inner Cauchy-source germs h_j, freeze the
finite, injective moment map B_N and the unique coefficient candidate z_0 that
could match the original plane. Then prove an actual additional obstruction:

    J(h_(z_0)) != 0, although J(p)=0,

or a certified additional finite moment residual. The new theorem is the
nonzero obstruction for this *same candidate*, not the construction of a
projector, the finite rank of B_N, or the existence of some witness if
noncollision is already assumed.

I recommend a short entry gate before assigning most of the research budget to
complex monodromy: identify a concrete contact, a correct continuation of the
original inside-D germ to it, and a nontrivial linear defect formula. If these
cannot be written, use a finite real forcing/moment test rather than repeating
the unpaid source-transport program under a new name.

The attractive proposal to meet the two complex zero walls **inside the current
paid exterior-sphere domain** should be screened out first. For the explicit
intersection family considered here, there is a stronger reason than a missing
path: its inner-wall point lies on an explicit safe escape component. A genuine
physical inner-wall zero germ cannot reach that component in the paid domain.
Sections 3–7 give the detailed argument and its scope.

## 2. What is already paid, and where new information must enter

The frozen C155 proof gives, for the actual single-inner-wall normal density,

    ||M_l||_(all m) <= C sqrt(2l+1) (rho b0)^l,
    b0 = 0.8479308619792241... < 125/147.

The rotation/determinant mechanism is a **single-wall** result. Its additional
two-wall polynomial-dual formulation does not improve this exponent. In that
dual, Q=I-T*T/C has norm one; strong convergence does not supply a uniform
angular-degree rate. The identity M=A+residual together with ROT only proves
the already excluded ratio range.

The post-freeze cross-chord note is useful: a single certified rotation strip
can cover all radial scales, so the earlier crude strip of width O(1-rho) is
not an intrinsic domain loss. This does not bound the inverse as rho tends to
one, and does not provide a better moment exponent.

The C152 doubled-orbit module, including all stabilizers and the lower bound

    mult_sigma(E) >= 2 dim(sigma^H),   dim E >= 2 |Gd|,

is already proved. It must be carried as a filter, not offered as a new C156
result. Likewise the finite-column recovery of a shell coefficient vector from
enough inner moments is already in the C155 resonance notes.

New information must therefore occur **after** these reductions: the actual
candidate forced by the original plane must fail another exact physical
compatibility, with a proved nonzero margin or an exact algebraic contradiction.

## 3. Explicit complex intersections

Write r=rho^2, S_2(z)=sum z_j^2, and S_4(z)=sum z_j^4. The two complex walls are

    Q_1:   S_4+S_2-1=0,
    Q_rho: S_4+r S_2-r^2=0.

Their intersection satisfies exactly

    S_2=1+r,   S_4=-r.

Consider a conjugate-pair slice z=(a+ib,a-ib,c), with a,b,c real and
nonnegative. Put q=c^2 and t=a^2-b^2. At an intersection,

    L=1+r,
    t=(L-q)/2,
    v=a^2+b^2=sqrt(2t^2+(r+q^2)/2),
    a^2=(v+t)/2,  b^2=(v-t)/2.

For chi(z)=|Re z|-|Im z| and H=2v+q,

    chi(z)^2 = H-sqrt(H^2-L^2).

The q maximizing chi is

    q_opt=[L-sqrt((L^2+2r)/3)]/2.

The favorable endpoint margin is real, but it does not determine the connected
component of Q_rho intersected with the analytic field domain.

## 4. The radial branch problem is exact

At an intersection set theta=z/sqrt(1+r), so theta.theta=1. Then

    A(theta)=sum theta_j^4=-r/(1+r)^2.

The radial equation of K, A R^4+R^2-1=0, has the two squared roots

    R^2=1+r,   R^2=(1+r)/r.

For 0<r<1, the first is below 2 and belongs to the physical radial branch
continued from positive real directions; the second is above 2. The outer
intersection uses the first root. The inner intersection uses the second root
after scaling by rho. A common direction parameter therefore does not place
both intersection points on their physical zero germs.

Crossing or circling the radial discriminant is not paid by the fact that the
field itself is analytic near the endpoint.

## 5. An explicit inner-wall escape path

Normalize the inner wall by writing z=rho zeta. On the original quartic Q_1,
let u=S_2(zeta)>=2, and choose

    c(u)^2=u/6,
    t(u)=a(u)^2-b(u)^2=5u/12,
    v(u)=a(u)^2+b(u)^2=sqrt(13u^2+18u-18)/6,
    a(u)^2=(v+t)/2,  b(u)^2=(v-t)/2.

The square roots are positive and continuous for u>=2, and direct substitution
gives S_4(zeta)=1-u. Thus zeta(u) belongs to Q_1, and rho zeta(u) belongs to
Q_rho. At

    u_0=(1+r)/r,

rho zeta(u_0) is an intersection point from Section 3 (with q=L/6).

Let

    H(u)=sqrt(13u^2+18u-18)/3+u/6,
    h(u)=H(u)/u=1/6+sqrt(13+18/u-18/u^2)/3.

Then

    chi(zeta(u))^2 = u [h(u)-sqrt(h(u)^2-1)].

For u>=2, 13+18/u-18/u^2 is nonincreasing, so h is nonincreasing. The
function x-sqrt(x^2-1) is positive and decreasing for x>1. Consequently
chi(zeta(u))^2 is increasing. In particular,

    chi(zeta(u)) >= chi(zeta(2))
      = sqrt(T-sqrt(T^2-4)),   T=(sqrt(70)+1)/3
      = 0.851277612177361... > 125/147 > b0.

The strict comparison need not rely on decimals. Let a=(125/147)^2. Since
sqrt(70)<837/100,

    T < 937/300 < (a+4/a)/2,

where the last positive difference is exactly

    (a+4/a)/2-937/300 = 5615423/1350562500 > 0.

As x -> x-sqrt(x^2-4) decreases for x>2, this proves
T-sqrt(T^2-4)>a.

Thus, for any sphere radius s chosen with

    rho b0 < s < rho chi(zeta(2)),

the entire path rho zeta(u), u>=u_0, lies in

    Omega_s={z=X+iY: |X|-|Y|>s}.

It tends to infinity there with a strict uniform safety margin.

### The optimized endpoint has the same escape connection

At fixed u>=2, parameterize the same Q_1 slice by q=c^2. Its Hermitian
total length is

    H_u(q)=2 sqrt((q-u/2)^2+(u^2+2u-2)/4)+q.

This is convex in q. Its minimizer is the normalized version of q_opt above.
On the straight q segment from that minimizer to q=u/6, H_u is no larger than
H_u(u/6). Since chi^2=H_u-sqrt(H_u^2-u^2), chi is no smaller than at the
q=u/6 endpoint. The positive roots a,b,c remain valid along this segment.

Therefore the initially proposed optimized intersection also connects to the
safe escape path without leaving Omega_s. Optimizing chi does not remove the
branch obstruction.

## 6. Why the actual inner zero germ cannot reach this component

This argument uses the frozen C155 ROT-to-Green bridge for the **unconditional
actual single-obstacle field** U_(rho K), not a collision hypothesis.

ROT gives an outgoing continuation with a complete two-term Green formula on
any sphere of radius s>rho b0. The principal square-root kernel gives one
holomorphic total field V on Omega_s. Near a real physical inner-wall patch
whose radius exceeds s, V agrees with the physical total field and has zero
Dirichlet trace. Such patches exist near the body diagonals because
R_max>chi(zeta(2)).

Suppose a physical zero germ from one of these patches could be transported
inside Q_rho intersect Omega_s to the intersection component above. The
identity theorem on the smooth complex wall would force V to vanish along
the whole escape path rho zeta(u).

Along this path, z.z=rho^2 u, z=O(sqrt(u)), and for every source xi on the
fixed representation sphere,

    sqrt((z-xi).(z-xi))=rho sqrt(u)+O(1),

with uniformly bounded imaginary part. Both complete Green terms are
O(u^(-1/2)); hence the continued scattered field tends to zero.

For the original incident plane,

    |exp(ik d.z)| = exp[-k rho b(u)(d_1-d_2)].

Choose the conjugate branch b -> -b when needed. This makes the plane's
modulus at least one; if d_1=d_2 its modulus is exactly one. This choice is
legitimate geometrically: Q_rho and Omega_s have real coefficients, and the
component containing a real physical patch is invariant under complex
conjugation. If it contained one endpoint, it would contain its conjugate.
No reality assumption about the actual complex total field is being made.

The equality V=0 would therefore make a quantity of modulus at least one equal
to a term tending to zero, a contradiction.

**Conclusion of this derivation:** the selected optimized/fixed-q intersection
family cannot be reached from an actual inner-wall zero germ inside the current
paid Omega_s. The endpoint is safe for the field but lies on the wrong zero-wall
component. This is a narrowly stated route obstruction, not a proof that no
other complex two-wall method can work and not a counterexample to uniqueness.
It is an author derivation requiring its own independent review before any
accepted theorem label is used.

## 7. The local angle rigidity remains valid but does not repair reachability

For completeness, let S_6=sum z_j^6 at an intersection and set

    n_1=4z^3+2z,   n_rho=4z^3+2rz.

Complex bilinear products give

    A=n_1.n_1=16S_6+4-12r,
    B=n_rho.n_rho=16S_6-12r^2+4r^3,
    C=n_1.n_rho=16S_6-4r(1+r),
    AB-C^2=64(1-r)^2[(1+r)S_6-r^2].

On the explicit conjugate-pair intersection slices, S_6<0. In the remaining
C155 range r>1/3, A<0 and B<0, while AB-C^2<0. Thus C^2/(AB)>1. The
two nonisotropic tangent-hyperplane reflections have a product with distinct
positive reciprocal eigenvalues, neither a root of unity.

If a *single holomorphic Helmholtz germ* were zero on both walls at this point,
its first nonzero homogeneous Taylor term would be harmonic and zero on both
tangent hyperplanes. A harmonic polynomial zero on a noncharacteristic
hyperplane is odd under its orthogonal reflection (apply analytic Cauchy
uniqueness to the even part). It would therefore be invariant under the product
of the two reflections. Non-root-of-unity eigenvalues force equal powers in
the two transverse eigenvariables, making that polynomial even under each
reflection, a contradiction. Hence such a nonzero germ cannot exist.

This is a useful conditional local lemma. Its hypotheses have not been paid
for the physical two-wall zero germs; Section 6 explains why the proposed
paid-domain connection cannot pay them.

## 8. A concrete complete-block task

Retain the original rho,k,d and a complete shell eigenspace E that survives the
C152 doubled-orbit filter. Do not assume a survivor exists; do not replace the
whole eigenspace by a convenient eigenbranch or a simple eigenvalue.

Choose a real orthonormal basis phi_1,...,phi_m and let q_j be the inner normal
traces, with exactly the frozen source orientation. Let h_j be the resulting
single-layer germs in the physical interior of D. The complete inner Hankel
moment relation has the form

    B_infinity z=c,

where c is the original coefficient-one plane-wave vector. The signs,
conjugations, and c_n normalization must be inherited from the repaired C155
packet, not reconstructed informally.

Choose an entire degree cutoff N_0 for which B_(N_0) has full column rank.
This is old preparation. Define

    z_0=(B*B)^(-1)B*c_(N_0).

First test the exact low residual Bz_0-c_(N_0). If it is nonzero, it is already
a physical exclusion. Otherwise freeze this z_0 and seek one of the following
actual certificates:

1. An additional complete degree row with a proved nonzero component of
   B_l z_0-c_l, or a positive norm lower bound for a finite augmented residual.
2. A linear connection/monodromy/singularity defect J of the **continued
   original h_j germs**, with J(p)=0 and J(z_0) proved nonzero.
3. A finite exact test of the real outer-wall forcing mismatch, obtained from
   the same h_j continuation and the original combined-field forcing. Again,
   its value on z_0 must be proved nonzero, not merely named.

For option 2, an admissible J could be a specified principal-part coefficient,
a specified monodromy difference jet, or a rigorously derived connection
coefficient at a concrete pinch. Every source cycle, root, compensation term,
and domain used to define it must be paid. A singularity of an arbitrary
representation is not automatically a singularity of the germ.

The real Green relation between inner and outer normal traces supplies an
important legitimate bridge: in D, the inner single-layer germ equals the
corresponding outer single layer, with the frozen orientation. This extends the
germ through the real K interior. But the paired-layer cancellation holds for
every shell eigenfunction. It supplies a representation, not a new obstruction.

## 9. What would count as progress, and what would not

Strong success is a proved positive physical residual for every complete block
in a newly specified parameter regime, or a proof covering all remaining
blocks. A correct exact exclusion of a concrete surviving block also counts,
provided its existence and complete multiplicity have actually been established.

A conditional symbolic block must remain conditional. A theorem of the form
“if Jz_0 is nonzero then there is no collision” without proving that nonzero
condition is only a reduction. So are:

- the existence of a finite witness assuming noncollision;
- full column rank, positive Gram matrices, or a stable numerical least squares
  fit with no nonzero residual certificate;
- an arbitrarily small residual from the old polynomial dual;
- cancellation of the full paired layer for a shell mode;
- endpoint-safe complex geometry with no physical-germ connection;
- a numerically plotted branch or a finite list of low angular modes with an
  unbounded omitted tail;
- a frequency-independent singular radius assumed from one collision;
- iteration of scaling identities at frequencies where collision is not known.

If interval numerics are used, keep every mode in the chosen complete cluster,
certify any omitted spectral contribution, and propagate all basis, quadrature,
and operator errors into the final strict residual inequality. A finite test
does not require pretending that the whole solution is finite-dimensional in
angular degree: it only uses necessary exact finite rows of the physical
infinite system.

## 10. Suggested allocation

Within the proposed ten-hour research allocation, use a brief preliminary gate
to audit the chosen J and to exclude the complex-intersection detour above.
The bulk should be spent on one frozen physical candidate and one specified
defect construction. Keep the nonauthor verifier independent and respect the
global role/concurrency limit including nested dispatch.

If the concrete J requires a new unproved continuation domain before it can
even be defined, record that exact missing input and switch to the finite
physical-row/outer-forcing version. Do not spend the rest of the activation
relabeling local Cauchy charts as global continuation. If no actual residual
can be separated, the honest outcome is CHECKPOINT with a precise failure
certificate for the attempted method, not new exclusion or evidence for a
counterexample.

## Local source basis

- C155 `proof.md`, new Parts A–D: repaired ROT, physical bridge, full dual and
  exact remaining scope; frozen source SHA-256
  `7f930ebacd8ae1555d2e0fe6fce2313c08c7a8d25cdd73d22c38e1ae2ca409e8`.
- C155 `resonance_notes.md`, `research.md`, `dual_attempts.md`,
  `adjoint_test.md`, `scaling_test.md`, `joint_focus.md`.
- C155 post-freeze `cross_chord.md`, author-only geometric improvement.
- C152 `proof.md`, full symmetry screening and doubled physical trace orbit,
  especially its complete representation and multiplicity constraints.

