# Independent mathematical audit of M2_finite_fiber_v2

Terminal verdict: **CHECKPOINT**.

RH_MODE = RETHLAS_ONLY. Astra/ultra inherited. The auditor did not author
this geometric result. Allowed material read: the complete frozen candidate
statement and blueprint. The candidate supplies its standard PDE and
variational inputs directly; no historical A/B proof or verifier report was
read during this audit. No native verifier was called, because the root
already has an active request. No candidate or control file was edited.

**Finding: no unsupported implication was identified within the scoped
candidate and its stated hypotheses.** The audit independently reconstructs
the delicate implications below. This is not native verification or root
promotion, and the original inverse-obstacle alternatives remain open.

## Frozen inputs and reproduction

These SHA256 hashes identify the exact reviewed bytes:

```text
49e6a399d6607378faa646dd74f6080ab80a582b3734b6534eb6e42386d70ca4  results/relay001/main/continuation_001/candidates/M2_finite_fiber_v2/statement.md
eed73916fba15a8edc742cf064e24051be3697054a66775605bd1ece33f010e8  results/relay001/main/continuation_001/candidates/M2_finite_fiber_v2/blueprint.md
```

Read the full files in that order to reproduce the audit. The calculations
below are exact symbolic and variational arguments; there is no numerical
certificate, executable mathematical computation, or formal proof.

## 1. Physical phase independence and localization

The independence lemma is valid. A real constant relation between Re U_D
and Im U_D on an exterior open set propagates throughout the connected
exterior. Along x=t d at large positive t, outgoing decay leaves
a cos(kt)+b sin(kt)=O(1/t). The two stated sequences isolate a and b.
The argument uses the exact nonzero coefficient-one plane wave. It is not
a general theorem about arbitrary incident fields.

The localization argument needs only the unbounded common-exterior
component and therefore does not silently require pairwise connectivity.
If a nonempty competitor reaches radius r0>=R, compactness supplies a
maximal-radius boundary point x0. The entire ray beyond x0 lies outside
both closed obstacles and connects to infinity. Thus equality of fields
holds along that ray. The reference obstacle lies strictly inside B_R,
so its field is regular at x0. The competitor's exterior boundary limit
is zero there. This contradicts |U_*(x0)|>=1-|u_*^s(x0)|>0. The strict
inequality handles the endpoint r0=R as well. If the competitor is empty,
the localization assertion is automatic.

This part proves a common enclosing ball for an equal-data family. It does
not show that intersections of exteriors inside that ball are connected.

## 2. Mutual zero traces and weak zero extensions

The trace lemma is valid under the explicit connectedness of each G_i
intersect G_j. At x in boundary(D_i), either x is in closure(D_j), in which
case W_j=0 by its definition, or a neighborhood of x lies in G_j. In the
second case, approach x from G_i within that neighborhood. Equality of
physical fields in the connected common exterior and the zero Dirichlet
limit of U_i force W_j(x)=0.

Smooth one-sided boundary and zero trace imply that W_i has no first
distributional derivative supported on its boundary. On every bounded
set it is H1, with gradient equal to the exterior gradient on G_i and zero
inside D_i. Local boundary charts also give continuous, locally Lipschitz
representatives. A second derivative can have an interface measure;
the proof explicitly avoids claiming otherwise.

For a compactly supported difference test psi equal to Re v_j or Im v_j,
the established mutual trace statement makes psi vanish on every
boundary(D_i). Its restriction to G_i is an admissible H1_0 test. One
explicit density argument is

```text
psi_epsilon = (psi-epsilon)_+ - (-psi-epsilon)_+.
```

Within G_i, this is supported at positive distance from the boundary,
because psi is continuous, compactly supported, and zero on the boundary.
It converges in H1 as epsilon decreases to zero; the Sobolev gradient
vanishes almost everywhere on the zero level set. Interior mollification
then supplies smooth compactly supported tests. This justifies testing
the weak equation without requiring the intersection or symmetric
difference of two obstacles to have a regular boundary.

## 3. The energy form vanishes on the entire real span

For every i,j and each choice of real or imaginary component, weak testing
in G_i gives

```text
integral grad(component W_i) dot grad(component v_j)
    = k^2 integral (component W_i)(component v_j),
```

with the second component choice arbitrary. The replacement of exterior
integrals by whole-space zero-extension integrals is legitimate because
first weak gradients have the stated form. Subtracting the corresponding
identity for i=0 gives q(Re v_i,Re v_j)=0 and all three other component
pairings. Bilinearity therefore gives q(f,g)=0 for every f,g in E, the real
span of all Re v_i and Im v_i.

This is stronger than checking each generator's Rayleigh quotient
separately, and it is exactly what the min-max argument needs. Conversely,
it is weaker than asserting that the differences are global Dirichlet
eigenfunctions. The candidate correctly uses the former statement and
rejects the latter. There is no hidden cancellation of interface measures
against tests that fail to vanish on an interface.

The compact-support hypothesis puts the differences in H1_0(C), not merely
H1(C). The later ball and collar arguments supply this hypothesis with a
positive margin from boundary(C).

## 4. Real dimension doubling is justified

Let v_(i_1),...,v_(i_n) be a real basis of V. The potential failure would
be a mixed real relation between their real and imaginary parts. To test
it, take a small ball disjoint from the finite union of obstacle boundaries.
All membership indicators are constant on that ball. If every point is
inside every obstacle, all differences vanish there. Otherwise choose the
physical field U of an obstacle whose exterior contains the ball.
Connected pairwise common-exterior equality makes every exterior value
equal to this U. Hence each v_i=c_i U with c_i in {-1,0,1}, constant on the
ball.

A relation

```text
sum alpha_a Re v_(i_a) + sum beta_a Im v_(i_a) = 0
```

then becomes a real constant relation between Re U and Im U. Physical
phase independence forces the alpha and beta coefficients separately to
vanish on that ball. The resulting complex functions
sum alpha_a v_(i_a) and sum beta_a v_(i_a) therefore vanish off the finite
union of boundaries. That complement is dense; continuity makes both
functions zero everywhere. Real basis independence forces every alpha_a
and beta_a to be zero.

Thus dim_R E=2n is correct. No complex-linear independence was assumed,
and no genericity or nonvanishing of U at each point was needed. The
independence on open sets suffices even if U has zeros. This also explains
why a constant-phase standing-wave incident field cannot support the
same dimension-doubling inference.

## 5. Min-max and binary point evaluation

Every nonzero f in E has Rayleigh quotient exactly k^2. The Dirichlet
min-max principle therefore gives dim_R E<=N_C(k^2), including eigenvalues
equal to k^2 and their multiplicities. An equivalent direct check is to
suppose dim E>N_C and select a nonzero f in E orthogonal to the first N_C
real eigenfunctions. Its spectral expansion then forces its Rayleigh
quotient to exceed k^2, contradicting the zero form. Compact embedding for
bounded open C follows by zero extension into a containing ball; no
regularity of a difference-region boundary is required.

The point-evaluation count is also valid. V is a real vector space of
specified continuous complex-valued representatives. If a common kernel
of selected evaluations is nonzero, some function in it is nonzero at a
point; adding that evaluation strictly decreases the real dimension of
the kernel. A complex evaluation may remove two real dimensions, but at
least one is enough. Thus at most n evaluations suffice for injectivity.

At each selected point all W_i have at most two possible values, namely
zero and one common complex value. Subtracting the fixed W_0 still leaves
at most two possibilities. Hence the finite collection of evaluation
vectors of the v_i has at most 2^n members. Injectivity on V proves the
same bound for distinct differences. This argument does not claim that
every function in V itself has binary point values.

Distinct admissible obstacles have distinct differences. Smooth
one-sided domains are regular open: D=int(closure(D)). If neither
D_i minus closure(D_j) nor its reverse were nonempty, both closures,
and hence both domains, would agree. Otherwise a nonempty open difference
has one zero extension identically zero and the other equal to a physical
field, which cannot vanish on that open set. This validates injectivity
from obstacles to differences, including the n=0 case.

Combining these exact statements gives

```text
number of obstacles <= 2^n <= 2^floor(N_C(k^2)/2).
```

## 6. Uniform ball bound and arbitrary families

For a finite subfamily in B_R, equality on every pairwise common exterior
puts each difference's support inside the finite union of closed
obstacles. That union is a compact subset of the open ball B_R. No
uniform boundary distance across an infinite family is needed, because
the energy argument is first applied to each finite subfamily.

The right-hand spectral bound is the same finite integer for every such
subfamily. If the whole family exceeded it, selecting one additional
member beyond that bound would give a contradiction. Thus the transition
from finite subfamilies to the possibly arbitrary family is exact and
does not require compactness of the shape space.

## 7. Normal-graph topology and collar support

The collar homeomorphism is valid without any derivative bound on h.
For continuous b in (-rho,rho), each displayed affine piece has positive
slope, fixes its outer endpoint, and maps 0 to b(q). The inverse depends
continuously on q. Fibers stay disjoint by the assumed tubular
diffeomorphism, and the map glues to the identity on t=+/-2rho. It is
therefore an ambient homeomorphism sending the reference domain to the
height-b domain and its exterior to the corresponding exterior.

For smooth h, the map q -> Phi(q,h(q)) is a smooth embedding even when
its derivatives are large: the graph in Gamma times R is an embedded
submanifold, and Phi is a diffeomorphism. The region t<h(q) is one-sided.
The deformation is confined to a bounded collar, so boundedness and
connectedness of the exterior are preserved. The auxiliary homeomorphism
need not itself be smooth for these conclusions.

The finite union D_h union D_g is exactly the domain of graph height
max(h,g). This maximum is continuous, which is sufficient for the same
homeomorphism construction. Its exterior is
R3 minus closure(D_h union D_g)=G_h intersect G_g and is connected.
No differentiability of the maximum is asserted or needed.

For equal data, the zero extensions agree where both points are exterior
and vanish where both are interior. Outside the closed strip
Phi(Gamma times [-rho,rho]), the two memberships coincide. Thus their
difference is supported in that strip, which is compactly contained in
C=Phi(Gamma times (-2rho,2rho)). The margin is uniform over the entire
chart; no gradient or higher-derivative control is hidden here.

## 8. Continuity and the cube count

A fixed-data fiber in the chart is a finite subset of the Hausdorff space
C(Gamma). Any continuous graph family from a connected parameter space
has connected image, and a finite Hausdorff space has only singleton
connected subsets. Hence the family is constant. Local normal-graph
representations on an interval give local constancy; connectedness of the
interval gives global constancy. The statement does not cover arbitrary
Hausdorff-continuous shape changes that fail to admit the stipulated local
normal-graph representation.

Zero extension from H1_0(C) into H1_0(Q) gives Dirichlet domain
monotonicity and therefore N_C(k^2)<=N_Q(k^2). The cube eigenvalues and
multiplicities are precisely those obtained from integer triples with
each n_i>=1. Equality at k^2 is retained in the lattice count, as required.

## 9. Auxiliary test and exact scope boundaries

The standing-spherical-wave calculation was independently checked:
j_0(t)/h_0^(1)(t)=(1-exp(-2it))/2, so the stated far field is
i(1-exp(-2ika))/(2k), has period pi/k, and has derivative
-exp(-2ika), which never vanishes. The stated total field has the fixed
phase exp(-ika) times a real radial function. It therefore fails the
plane-wave phase-independence hypothesis used by the proof. This is a
valid explicitly auxiliary test of the logical inference from finite
fibers to global uniqueness; it is not a counterexample to the scoped
physical theorem.

Pairwise common-exterior connectivity is load bearing in both mutual
zero traces and the two-value property. Without it, a neighborhood used
at another obstacle's boundary could lie in a bounded common-exterior
component where equal far fields have not established equal total
fields. Uniform localization does not resolve that problem. The candidate
states this limitation correctly.

Finite ambiguity can still leave two isolated physical competitors if
the upper bound exceeds one. The auxiliary example does not establish
that such competitors exist for the prescribed plane wave. Conversely,
the finite-fiber theorem does not exclude them. Neither alternative of
the original full inverse problem is proved here.

## Minor presentation clarifications

No mathematical repair is required by this audit. Two optional
clarifications would remove avoidable conventions from the standalone
statement:

- Specify that continuity of graph families means at least continuity in
  the C0 norm on Gamma; the proof uses this topology, and stronger usual
  C-infinity continuity implies it.
- Write n_i>=1 in the cube-count formula itself, rather than relying on
  the convention for N. The proof already makes the positive-index
  convention explicit.

## First unsupported implication and audit boundary

**No first unsupported implication was found within the stated scoped
theorem.** The original first open arrow remains the one stated by the
candidate: finite ambiguity and its compatibility conditions imply
absence of a second admissible coefficient-one-plane-wave competitor,
including configurations with hidden common-exterior components.

Native arXiv theorem search was called for the joint-energy/dimension
claim. It returned unrelated far-field-operator, Maxwell, and polyhedral
grating results; none was used. The audit instead reconstructs the
candidate's exact argument at the explicitly stated standard PDE and
variational level. No favorable search result or model consensus is
treated as mathematical evidence.
