# Mechanism U: actual general-geometry transport test

AUTHOR_RESEARCH. This is a direct test of a proposed bridge, not original uniqueness and not yet a fresh accepted theorem. All k>0 and the original unit plane are fixed. Let H=Delta+k^2.

## 1. What would have to replace the old rotational action

The exact059 chamber argument uses an action on the COMPLETE Dirichlet k^2 eigenspace and a differential generator commuting with H on the actual exterior. A smooth vector field tangent to arbitrary whole walls certainly generates a boundary-preserving flow, but tangency alone says nothing about preserving H. The proposed new input is a weighted first-order operator Q=X dot grad+b, with real smooth X and complex smooth b. To transport the full solution space without changing the PDE, Q must send every local Helmholtz solution to a local Helmholtz solution. This is stronger than a condition on one unknown actual field and is precisely the attempted universal replacement of the geometric symmetry. We test it instead of assuming it.

## 2. Complete coefficient calculation at positive frequency

Direct differentiation gives

[H,Q]u=2 S_ij partial_i partial_j u+(Delta X_j+2 partial_j b)partial_j u+(Delta b)u,
S_ij=(partial_i X_j+partial_j X_i)/2.                         (U1)

At any fixed x insert the EXACT entire plane solutions exp(ik theta dot x) for arbitrary real unit theta. They are only tests of the UNIVERSAL operator assertion; the physical incidence remains the original single d. Dividing by the nonzero plane gives

-2k^2 theta^T S theta+ik(Delta X+2 grad b) dot theta+Delta b=0. (U2)

Subtract theta and -theta to obtain Delta X+2 grad b=0. The remaining quadratic form is constant on the sphere, so S=sigma I and Delta b=2k^2 sigma. The identity S=sigma I gives div X=3sigma. Taking a divergence of its indexed equation gives Delta X=-grad sigma. Taking another divergence gives -Delta sigma=3Delta sigma, hence Delta sigma=0. It follows grad b=(1/2)grad sigma, so Delta b=0. Since k>0, sigma=0. Therefore b is constant and partial_i X_j+partial_j X_i=0.

Differentiate the last identities and cyclically combine them to obtain partial_i partial_j X_l=0. On a connected open set, X(x)=W x+v with W a constant real skew matrix; b is constant. Conversely such Q commutes with H. Thus a first-order weighted operator preserving the complete local Helmholtz solution space is exactly a Euclidean Killing generator plus a constant weight. No external classification theorem was used.

At k=0 the step sigma=0 is unavailable. This is an exact positive-frequency restriction and cannot be repaired by importing massless conformal covariance. The calculation does NOT classify higher-order/nonlocal operators, or operators tailored to one particular field.

## 3. Whole-wall implication of that classification

For a smooth Dirichlet field u, Q u on a wall equals (X dot nu)partial_nu u; b u vanishes there. If a nonzero Dirichlet eigenfunction is preserved as a zero-wall function, X dot nu must vanish on the dense set where partial_nu u is nonzero. The normal derivative cannot vanish on an open wall patch together with u: local zero extension across that patch has no value/normal jump, solves H distributionally, and analytic continuation would make u identically zero. Continuity then makes X tangent everywhere.

A complete Euclidean Killing flow tangent to the entire compact smooth boundary preserves the bounded domain. A nonzero translation cannot preserve a nonempty bounded domain. For W nonzero in three dimensions, write the field after shifting its axis as omega a cross(x-o)+t a. Its flow is a screw motion; boundedness forces t=0. Thus a nontrivial first-order universal transport preserving a bounded whole chamber reduces to actual continuous rotational symmetry. This reaches no general comparison geometry beyond the old exact-symmetry input. It is a restriction on THIS attempted mechanism, not a proof that general pairs have symmetry.

## 4. The proposed volume-source repair on an ACTUAL field

Let D be ANY actual original-admissible nonempty obstacle (or the empty obstacle where admitted) and U=p+s_D its exact response. Choose arbitrary smooth real X and smooth b which have compact support in a fixed bounded region of the closure of G_D, and set q=Q U. Then q is compactly supported in that exterior,

Hq=f=[H,Q]U,
q|boundary D=g=(X dot nu)alpha, alpha=partial_nu U.             (U3)

Both terms f and g must be retained. If one repairs q by an outgoing w satisfying

Hw=-f in G_D, w|boundary D=-g,

then w=-q is already an exact compactly supported solution of that problem. Forward uniqueness implies it is the ONLY solution, hence q+w=0 identically. The correction does not yield a new nonzero homogeneous zero-wall field or a constraint on a second wall. When g is nonzero, the exterior zero-extension formula contains BOTH g and the actual normal density; neither disappears in this argument. If q is constructed from a hypothetical pair, its common-component traces must also enter g.

The same reasoning holds when q is merely outgoing rather than compactly supported, for example when Q coincides far away with a Euclidean generator/constant weight that annihilates the original plane. If instead the far-away generator gives a nonzero entire incidence q_inc, then the fully corrected homogeneous field is the actual response for q_inc, when that response is defined. It is not the prescribed unit-plane response. An artificial target trace of this correction is not free: imposing it in addition is a new unsolved compatibility condition.

## 5. Exact hostile test using an original-plane physical field

For every fixed D, the derivative asymptotic of its actual scattering field gives partial_d U=ik p+O(1/|x|), so partial_d U(x0) is nonzero at a sufficiently remote point x0. Choose a smooth compactly supported cutoff eta equal to1 near x0 in a ball disjoint from every actual wall, and set

chi(x)=|x-x0|^2 eta(x)/6, X=chi d, b=0.

At x0, chi=0, grad chi=0, Delta chi=1. Thus the EXACT source is

f(x0)=[H,X dot grad]U(x0)=partial_d U(x0) !=0.                 (U4)

This uses an actual complete unit-plane field, not a formal jet or surrogate source. X is zero near all obstacle boundaries, so the flow preserves those boundaries and q vanishes on any chosen bounded chamber where X=0. Nevertheless q is not a homogeneous Helmholtz field globally. The attempted unique-continuation step from that chamber fails at its nonzero volume source. Including the entire actual repair gives exactly -q as in(U3), not a new contradiction. This test refutes the omitted-source bridge, not original uniqueness.

## 6. Finite coordinate change and the altered-metric escape

For an orientation-preserving diffeomorphism y=Phi(x), let v(y)=U(Phi^-1(y)), J=det D Phi. Change variables in the weak Helmholtz equation. On the image fluid one obtains

div_y(A grad_y v)+k^2 n v=0,
A=(D Phi D Phi^T)/J, n=1/J,                                (U5)

with all coefficients evaluated at Phi^-1(y). A compactly supported change of coordinates can preserve the exterior field and move a wall, but(U5) is generally an ANISOTROPIC medium equation, not the original homogeneous Euclidean equation. Requiring A=I and n=1 forces J=1 and D Phi orthogonal; a smooth local Euclidean isometry is rigid on a connected region. A compactly supported one is the identity. The original problem disallows this metric change. A field-specific Phi need not preserve the full solution sheaf, so(U5) alone does not exclude such a nonlinear construction; that is the next repair to test, not a reason to declare all geometric methods impossible.

## Current first unsupported implication and decision

The universal first-order boundary-flow route cannot supply the missing general-geometry action: its exact permitted generators are the old Euclidean symmetries. Restoring the omitted actual forcing does not rescue that action. I therefore do not submit this classical classification as a new original advance and do not stop the stage at it. The field-specific nonlinear repair still requires an actual diffeomorphism producing a distinct Euclidean whole-wall solution, not just an anisotropic image. That repair and the complementary discrete-transplant construction must be tested before a researched stopping decision.
