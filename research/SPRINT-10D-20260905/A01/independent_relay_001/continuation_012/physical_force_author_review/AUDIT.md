# Complete independent review of the exact physical force-free satellite

This is an author-side mathematical review, not a native verifier result,
HTTP receipt, or claim that the original inverse-obstacle problem is
complete. No verifier was called and no arithmetic program was rerun.

The complete observed native proof has 23525 bytes and SHA-256
`6c03ccb3521e549e0a1713418738687e50979eb8d3c79eeedea9982bcc311da5`.
The immutable review copy is `snapshots/NATIVE_PROOF.md`. Exact original
paths, observation times, byte lengths and hashes are in
`SOURCE_BINDING.json`. The native statement, source audit and finite
algebra program were also read completely and snapshotted. The complete
retained M66 proof was read, not just its statement or verification
status; its byte-exact copy is `DEPENDENCY_M66_PROOF.md`.

## 1. Finding and exact review boundary

No substantive mathematical gap was found in the complete native
satellite theorem or its carrying Lemmas 1--5. The proof establishes a
fixed original-plane background ball and arbitrarily remote, but fixed
before epsilon, rear-axis intervals on which every sufficiently small
satellite radius admits an exact zero of the whole satellite force and
all satellite torques. Its far field remains separated from the
background far field by positive constants times epsilon.

The force is computed with the entire multiple-scattering total field.
The construction uses the actual coefficient-one plane p=exp(ikd dot x),
not a standing-wave or prescribed-background substitute. Two ball
components are permitted by the original admissibility conditions.

The theorem is a countertest to componentwise force nonvanishing. It
does not construct an equal-data pair, prove uniqueness, or turn every
longitudinal zero in an arbitrary background into a whole-vector zero.
The native statement also mentions a separate whole-obstacle momentum
identity and points to `momentum_identity/PROOF.md`; that statement is
not a premise of its satellite proof and is not a new theorem reviewed
in this packet. No review of that separate proof is claimed here.

My independent proof was first written before reading the native full
proof. It also proves the compact-center force formula and a broader
longitudinal sign/zero test for arbitrary nonempty backgrounds. Its
torque paragraph was then added after reading the native statement.
The broader test remains separate from the native theorem's scope.

## 2. Exact stress convention and source-free flux

For the displayed tensor,

    partial_j T_ij
      =Re(partial_i U conjugate(Delta U+k^2 U))=0.

The Hessian-gradient terms cancel exactly. Symmetry of T also gives
zero divergence of its angular-momentum tensor. These facts hold on
the actual source-free shell between the satellite and a concentric
scaled sphere. The normals on the two spheres both point away from the
satellite center; the annulus divergence theorem therefore equates
their outward-from-center stress fluxes. The mechanical force is minus
that common flux. This is the sign used consistently by the native
proof.

For a zero-Dirichlet boundary all tangential derivatives vanish and
T nu=|partial_nu U|^2 nu/2. If a closed zero surface encloses only a
regular Helmholtz field, force and torque vanish by integration over
the whole enclosed solid. The native Lemma 1 keeps that solid-domain
hypothesis. It never applies the interior theorem through a preexisting
obstacle. Its later dilation formula uses

    integral_E trace T
        =-integral_E|grad U|^2/2+3k^2 integral_E|U|^2/2
        =k^2 integral_E|U|^2,

so the dilation identity supplies positive mass, not another zero
resultant. No star-shapedness or hidden geometric sign is imported.

## 3. Background Green function and spectral robustness

The native Lemma 2 reproduces the complete combined-layer argument from
M66. For eta>0, B=I/2+K-i eta S is Fredholm of index zero on C(Gamma).
Smoothing of a homogeneous density permits all jump identities and
Green's formula. If B phi=0, exterior uniqueness gives the combined
potential zero on the connected exterior. Its interior traces are

    v^-=-phi,          partial_nu v^-=-i eta phi.

Therefore the interior first Green identity gives

    i eta integral_Gamma|phi|^2
        =integral_D(|grad v^-|^2-k^2|v^-|^2),

whose imaginary part proves phi=0. I independently checked these jump
signs. This removes an interior-eigenvalue exclusion rather than
assuming it. Smooth compact Gamma has finitely many components because
a finite cover by connected manifold charts covers every component;
the interior identity may thus be summed over them. Off-diagonal layer
kernels are smooth. The final application only needs a single
background sphere, but the wider Green lemma is also justified.

The inverse on the old boundary is fixed as the source varies. On a
compact exterior neighborhood, the boundary datum -Phi(.,y) and all
needed source derivatives are uniformly smooth. Applying that inverse
and differentiating smooth off-boundary observation kernels proves
joint regularity of H_D(x,y), including at x=y; only Phi has the source
singularity. This does not assert continuation through the obstacle.

If G_D^infinity(.,y)=0, Rellich and continuation on G_D minus {y} would
give G_D=0 there. Removing one point leaves this connected open
three-dimensional domain connected, by detouring a path in a small
ball contained in G_D. This contradicts the 1/(4pi|x-y|) singularity.
The nonzero far-field assertion is therefore valid for every center,
not a genericity assumption.

The imported classical layer and regularity facts are stated explicitly
in both full proofs. The native source audit identifies Serranho's
specific local layer theorems and accurately notes that some proofs
refer outward. I read that supplied coverage declaration, but did not
newly download or claim to read the dissertation PDF in this review.
No source author's verdict or hidden all-frequency single-layer
invertibility is used.

## 4. Uniform inverse and complete scaled error

The Newton multiplier on degree l is 1/(2l+1), hence S_0 maps H^s
isomorphically to H^(s+1). The exact full Helmholtz kernel has expansion

    exp(itq)/(4pi q)=1/(4pi q)+it/(4pi)+t^2 q F(tq).

Here q=|omega-eta| and its first weak tangential derivative is bounded.
The last kernel consequently has operator norm O(t^2) from L^2 to H^1.
It is zonal and commutes with rotations, so commuting arbitrary
rotation words onto the input gives the full H^s to H^(s+1) bound.
This is a bound for the infinite operator, not a finite harmonic
truncation or merely a pointwise kernel estimate.

For centers in one fixed compact K contained in G_D, choose a slightly
larger compact exterior neighborhood. The Green regular part and all
needed derivatives of U are uniformly bounded there. The exact sphere
equation is consequently a uniformly small norm perturbation of S_0:

    T_(epsilon,z)=S_0+epsilon beta(z) M+O(epsilon^2),
    beta(z)=ik+4pi H_D(z,z).

Taking epsilon so the perturbation after S_0^-1 has norm below 1/2
gives a common bounded Neumann inverse. This justifies a single
epsilon threshold for every center of the chosen interval and gives
actual density and field expansions. It does not move the interval
toward infinity while keeping that threshold fixed.

The density is

    mu=U_0+epsilon(3g dot omega-beta U_0)+O_(H^s)(epsilon^2).

The free layer of its leading two modes and the regular Green layer
give, on each fixed compact set |y|>1,

    U_epsilon(z+epsilon y)
      =U_0(1-r^-1)
       +epsilon[(r-r^-2)g dot omega-beta U_0(1-r^-1)]
       +O_(C^1_y)(epsilon^2).

The coefficient beta includes both the free ik term and 4pi H_D.
I checked these terms and their cancellation against the subtracted
background Taylor expansion. The proof never asks the shrinking
boundary's normal derivative to have an unproved uniform remainder.

The equation is solved exactly, so the field is zero on the whole new
boundary. The Dirichlet Green function preserves zero trace on the
whole old boundary, and the added field is outgoing. Removing the
small closed ball leaves the exterior connected by an explicit
detour along a slightly larger sphere lying inside the exterior.
Exterior uniqueness thus identifies the constructed field with the
actual original-plane physical solution. Resolvent continuity in z,
followed by evaluation on |y|=2, gives exact force continuity.

## 5. Force coefficient and every integrated remainder

At fixed r>1, the physical gradient is epsilon^-1 times the scaled
gradient. Write

    grad_x U_epsilon=v+b+b_0+O(epsilon),
    v=U_0 omega/(epsilon r^2),
    b=(1-r^-3)g+3r^-3(g dot omega)omega,
    b_0=-beta U_0 omega/r^2.

For v=A omega the cross-stress traction with b is exactly

    Re(v tensor conjugate(b)+b tensor conjugate(v))omega
               -Re(v dot conjugate(b))omega
      =Re(conjugate(A)b).

The first and third radial terms cancel, fixing both the factor and
the sign. The pure-v flux and the v--b_0 flux integrate to zero since
each is a scalar independent of omega times omega. The complex beta
does not alter this cancellation. The elementary full-sphere moment
integral omega_i omega_j=(4pi/3)delta_ij gives integral b=4pi g.
After area scaling epsilon^2 r^2 and taking the negative flux,

    F_epsilon=-4pi epsilon Re(conjugate(U_0)g)+O(epsilon^2).

The O(epsilon) physical-gradient remainder multiplied by v=O(1/epsilon)
is O(1) in stress. All bounded-gradient squares and the mass term
k^2|U_epsilon|^2 are O(1) as well. Their area-scaled integrals are
O(epsilon^2), uniformly over K. Thus there is no missing order-epsilon
remainder or unexplained disposal of a radial correction.

I read the complete accompanying Fraction program. It checks the
same finite sphere-moment calculation for five rational r values and
three coordinate vectors, together with radial and torque algebra.
I did not rerun it or inspect a fresh execution output. The proof's
general-r identity above is exact without any finite test, and the
program supplies no proof of the operator bounds or the force-free
existence theorem.

## 6. Backscatter, physical endpoint signs and the exact zero

The native Lemma 5 uses the empty-background version only to construct
one small but positive-radius background ball. The exact sphere
inverse gives mu_a=1+O(a), so its exact far field is uniformly

    f_(B_a)(theta)=-a+O(a^2).

This is enough to choose and fix a with f_(B_a)(-d) nonzero. My
independent expansion retains the next term,
f_(B_a)(theta)=-a+ika^2+O(a^3), using the same full inverse; its sign
agrees and no stronger estimate is required by the native theorem.

Writing b=f_D(-d), the exact rear-axis expansion is

    U_D(-td)=exp(-ikt)+b exp(ikt)/t+O(t^-2).

A fixed-sphere outgoing representation controls the derivative of the
remainder; it is not obtained by differentiating an arbitrary big-O
assertion. Consequently

    I'(t)=-(4k/t)Im[b exp(2ikt)]+O(t^-2).

For the displayed t_- and t_+ the sine factors are respectively +1
and -1. At a sufficiently large fixed pair of endpoints the leading
terms dominate the O(t^-2) error. The entire interval has |U_D|>=1/2.
The interval is selected before the small added radius. With the force
normal convention above,

    F_(epsilon,-td) dot d=2pi epsilon I'(t)+O(epsilon^2).

This sign matches the native endpoint conclusion. The common epsilon
threshold follows from compact-center uniformity. Exact continuity,
not a zero of a truncated expression, gives a longitudinal zero in the
open interval for each sufficiently small fixed epsilon.

Every proper rotation fixing d preserves both balls and the original
plane. Exterior uniqueness gives invariance of the exact field. Its
stress covariance implies the exact satellite force is fixed by those
rotations, hence is parallel to d. This promotes the longitudinal zero
to the whole-vector zero. Axial symmetry is used here and nowhere
silently granted to arbitrary backgrounds.

The theorem's 'beyond every prescribed distance' is supported by
arbitrarily large integers in the endpoint construction. Constants are
allowed to depend on the resulting fixed interval. It does not mean
one global uniform epsilon threshold at all distances.

## 7. Torque and strict detectability

On the actual sphere x-z=epsilon nu and Tnu is a scalar times nu.
The center torque therefore vanishes pointwise for every center and
radius. The exact relation

    Tau_o=Tau_z+(z-o) cross F

then proves zero torque about every origin at the exact zero-force
center. No approximate symmetry or force-only moment approximation is
used.

The actual far-field difference is uniformly

    -4pi epsilon U_D(z)G_D^infinity(.,z)+O_(C^m)(epsilon^2).

Over the fixed compact interval both |U_D| and the continuous norm of
the nonzero Green far field have positive minima. The leading L^2
coefficient thus has a positive uniform lower bound. Reverse triangle
inequality survives the O(epsilon^2) remainder, including after the
center has been selected by IVT. This rules out any inference that the
force-free satellite is invisible. Upper and lower bounds are for
complete complex far fields with one common normalization.

## 8. Separate general-background extension and first unsupported inference

My PROOF.md also uses a direction theta != d for which f_D(theta) != 0.
Such a direction exists for every nonempty background: a zero far field
would leave the nonvanishing plane on its whole zero boundary, and
continuity excludes support at the single point d. With
eta=1-theta dot d>0,

    partial_d |U_D(r theta)|^2
       =(2k eta/r)Im[f_D(theta)exp(ik eta r)]+O(r^-2).

This is the derivative in direction d evaluated on that ray, not the
radial derivative along theta. It supplies fixed far endpoint centers
with opposite longitudinal forces and an exact longitudinal zero.
The same uniform nonzero data estimate holds. Without axial symmetry
the other two force components are not controlled. This is a precise
boundary on the extension, not an unresolved step within the native
two-ball theorem.

The decisive failed original-problem inference is componentwise
nonzero integrated force, even after adjoining torque. Whole-obstacle
positive drag does not imply that assertion for each separate
component under multiply scattered illumination. No equality on an
unknown added boundary, no same-data pair, no arbitrary-pair reduction,
and no global inverse theorem follow from the exact zero force.

## 9. Provenance and reproduction limits

All native files were observed read-only at the paths and times in
SOURCE_BINDING.json; copied bytes are verified against their sources.
The whole native proof was read from its definitions through its
reproduction boundary. The complete M66 proof and statement were also
read. Native RESULT.md and PUBLIC_SOURCES.md were read only for scope
and source provenance, not as independent mathematical certification.
No full paper, extraction, image, memory or private native log is copied
into this review packet. No external primary-source reading is claimed
beyond the coverage actually described above.

The review and independent extension required no new numerical
experiment. There was no native verifier call, arithmetic replay,
installation, branch/Git operation, publication, B action or Goal edit.
No mathematical repair to the observed native proof is requested.
