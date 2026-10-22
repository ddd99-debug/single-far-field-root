# R008 B002 — Actual open P=0 continuation by a two-row history matrix

RH_MODE = RETHLAS_ONLY. Same native author B, same problem
`cb2d/CB2D-R001-20261016`, same activation
`CB2D-R008-20261019T012024Z-5719b519`. Requested model/effort:
gpt-6-astra/ultra; independently exposed backend identity: UNKNOWN.

Evidence level: AUTHOR_RESEARCH. This is a complete local proof candidate,
personally reconstructed from the unreviewed coordinator input. It is not an
independent review and not a proof of M, N2, X2 or the original problem.
The old 001 artifacts are unchanged.

## 1. Statement, actual hypotheses and dependency boundary

Fix an actual regular mixed collar of the original two-phase zero surface,
with its original source wall, fixed source cut, prescribed arriving integer
and complete original source fields. Write the original positively oriented
arclength parameter as b(t), its unit tangent as tau=b_t, and its exterior
holomorphic graph as g(t)=phi(b(t)). The graph and all boundary traces are
smooth up to the source arc. Put v=phi', X(z)=(z,phi(z)). Fix t0 in an OPEN
source interval I on which

    P(t)=F_{1,1}(t;X(b(t)))=0.                                      (1.1)

All field derivatives in this paper hold the history endpoint t fixed.
Assume q(t0), A(t0)=F_{1,2}(t0;X(b(t0))), v(b(t0)) and
rho(t0)=g(t0)-bar b(t0) are nonzero. Shrink I so these stay nonzero.
Here q is the original actual normal density, and rho is nonzero at a
genuine mixed point because g lies strictly in the other exterior.

The actual histories on one fixed bidisk satisfy the complete source
formula (2.1) below and both zero identities F(t;X(b(t)))=0 on I. These are
the original collar/source hypotheses, not adjustable analytic data.

**Local theorem.** Under these hypotheses the original wall is real analytic
near b(t0); the specified arriving graph phi extends holomorphically through
b(t0); the endpoint histories extend holomorphically in z=b(t); both complete
actual phase germs extend to a full mixed bidisk; the original physical
field has an analytic continuation through b(t0); and q and its conjugate
boundary trace have analytic arclength extensions there. All actual source
terms and prescribed layer corrections are retained.

No condition Delta=0 on I, h'=0 or h'!=0 is used. In particular, no
positive-measure or accumulating zero set is substituted for (1.1).
The theorem is local, with constants depending on the point and fixed lift.

Bearing full texts: R007 final A002 (specified complete reference), A001
(two-arm physical transport), B002 (full-state strategy), A004 (fixed-end
forcing and older restricted open-arc argument), and the original R002
N2b characteristic jumps / I product-source body. The directly relevant
arguments are reconstructed below. The old R1 B and C004 first reports
cover only their fixed old objects. No old acceptance label covers this
new theorem. Exact paths/hashes and report availability are in
READ_LEDGER_002.json and ANTECEDENTS_AND_SCOPE_002.md.

## 2. Complete source histories and all signs

Let kappa=k^2/4>0 and

    J(u)=sum_{m>=0}(-kappa*u)^m/(m!)^2,
    J(0)=1, J'(0)=-kappa, J''(0)=kappa^2/2.

For f_1=q and f_2=bar q, the complete frozen-end histories are

    F_j(t;xi)=Xcal_j(xi)
      -(i/2) integral_t^T J((xi_1-b(r))(xi_2-bar b(r))) f_j(r) dr
      +(i n/2) B_j(xi).                                           (2.1)

T is the ORIGINAL fixed upper cut endpoint, B_j is the whole-wall J
integral, and n is the actual fixed arriving integer. Xcal_j is the
specified ie reference, with p or p^{-1}, E or E^c, and BOTH source logs.
In particular it is not an arbitrary right side. It solves the field
Helmholtz equation, and each F_j does as well:

    F_{j,12}=-kappa F_j.                                           (2.2)

For completeness, the reference bidisk follows from the original interior
zero without assuming an analytic wall. Split each full source into the
entire regular part C_f and its z-log and w-log parts Z_f^i,W_f^i.
C_f+Z_f^i=-W_f^i on D x D*. The left side is holomorphic on D x C and the
right side on C x D*. At an interior center, Cauchy's coefficient bounds
on polydisks (r,R) and (R,r) give

    |a_mn| <= sqrt(M_1(R) M_2(R)) (r R)^(-(m+n)/2).

For any desired compact polydisk choose R sufficiently large. The Taylor
series therefore extends this common function T_f to all C^2. Thus
Xcal_f=T_f+W_f^e is holomorphic in the full first coordinate and along each
specified finite exterior path of the second coordinate. This is the
specified ie reference, with the actual logs; it is not the ee field.
The original z-face jump is

    U_{j,n}^{ee}(b(t),w)=F_j(t;b(t),w).                            (2.3)

It follows by integrating ell_z^e-ell_z^i=-2 pi i 1_{r>t} in the full
source kernel. The reflected phase uses E^c and bar q, with the same
arriving integer. Formula (2.3) holds for every w in the local exterior
disk, not merely at w=g(t). Compactly contained field bidisks can therefore
be fixed for all nearby t. Uniform bounds for the entire kernel in (2.1)
give smooth endpoint dependence in their sup norms.

Differentiate the LOWER endpoint in (2.1), before field evaluation:

    partial_t F(t;xi)=(i/2) J((xi_1-b)(xi_2-bar b)) (q,bar q)^T.

Let dot denote tau^{-1} d/dt along the real arc; it does not assert that
t or the wall is already analytic. Differentiating F(t;X(b(t)))=0 gives

    L=DF(X)(1,v)^T=(q,bar q)^T/(2i tau).                         (2.4)

BOTH components have the SAME denominator tau. Define coefficient
reflection, with no exchange of the field coordinates, by

    C_t(eta)=overline(F_t(bar eta)),
    Y(t)=(bar b(t),bar g(t)),  Pi=[[0,1],[1,0]].

This auxiliary C is different from the physical phase operation #, which
exchanges characteristic coordinates. Actual density conjugacy, the real
coefficients of J, and conjugation of i give exactly

    dot F(xi)=-J((xi_1-z)(xi_2-Y_1)) L,
    dot C(eta)=+J((eta_1-Y_1)(eta_2-z)) Pi L.                    (2.5)

For example partial_t C=-(i/2) J (bar q,q)^T, and substituting
(q,bar q)^T=2i tau L proves the plus sign and the swap in (2.5).
Also C(Y)=0 in BOTH components. On the actual trace, with
Q=bar tau/tau, one has bar L_1=-L_2/Q. It is incorrect to identify
L_2 with bar L_1.

## 3. Fixed-END P derivative and the candidate determinant

Using (2.5), the endpoint derivative of the first field derivative at X is

    (dot F_1)_{,1}(X)=-J'(0)(g-Y_1)L_1=kappa rho L_1.

The derivative of the evaluated fixed-end P also moves X. Thus

    dot P=F_{1,11}(X)+v F_{1,12}(X)+kappa rho L_1
         =F_{1,11}(X)+kappa rho L_1.                            (3.1)

The last equality uses the first actual zero AND the field PDE. Hypothesis
(1.1) is now used on the whole interval, not inferred from a density point:

    F_{1,11}(X)=-kappa rho L_1 !=0.                             (3.2)

Since C is coefficient reflection of the complete original history,

    C_{1,1}(Y)=bar P=0,      C_{1,2}(Y)=bar A,
    C_{1,11}(Y)=overline(F_{1,11}(X)),
    C_{1,12}(Y)=-kappa C_1(Y)=0.

Introduce the FULL matrix and right side, also off the constraint set:

    M(C,Y) = [[C_{1,1}(Y),  C_{1,2}(Y)],
              [C_{1,11}(Y), C_{1,12}(Y)]],
    r(z,F,C,Y)=(-L_2, kappa (Y_2-z)L_2)^T.                     (3.3)

At the actual initial point its determinant is

    det M=-bar A * overline(F_{1,11}(X)) !=0.                  (3.4)

Conjugating (3.2) produces -kappa bar rho bar L_1, not
-kappa rho L_2. The second component of r contains Y_2-z=bar rho
on the actual trace. These two different occurrences are essential.

At fixed eta, the first component of (2.5) and its eta_1 derivative at Y are

    dot C_1(Y)=L_2,
    (dot C_1)_{,1}(Y)=-kappa(Y_2-z)L_2.                       (3.5)

Consequently differentiating C_1(Y)=C_{1,1}(Y)=0 gives M dot Y=r.
This verifies the proposed two rows, including their signs. The entry
C_{1,12} is NOT removed from M on a general state neighborhood.

As an independent on-trace check, put s=C_{1,11}(Y), a=C_{1,2}(Y).
At P=0 the candidate velocity is

    Y_1'=kappa bar rho L_2/s=Q,
    Y_2'=-L_2/a=Q bar v.                                      (3.6)

Here s=-kappa bar rho bar L_1 and L_1=vA, so both equalities use the
actual conjugacy in (2.4), not pointwise conjugation of the mixed phases.

## 4. Analytic full-state ODE on FIXED field bidisks

Take fixed bounded bidisks B_x,B_y=overline(B_x) on which the initial full
histories are bounded, and use

    E=H^infinity(B_x;C^2) x H^infinity(B_y;C^2) x C^2.

Restrict X(z) and Y to smaller bidisks with distance at least d>0 from the
field-domain boundary. For any multi-index alpha, Cauchy's formula gives

    |partial^alpha f(x)| <= alpha! d^{-|alpha|} ||f||_infinity.  (4.1)

In particular second-derivative EVALUATIONS are bounded. To compare two
evaluation points use a segment in a still smaller convex bidisk and the
third-derivative bound. Thus

    |D^2 f(x)-D^2 g(y)|
       <= C_d ||f-g||_infinity+C_d ||g||_infinity |x-y|.        (4.2)

Taylor series on the fixed margin show joint holomorphy in the function
state and the point. This does not assert that differentiation as a map
H^infinity(B) to itself is bounded. No sequence of shrinking state spaces
or unbounded derivative operator is used.

With X(z) and v(z) the already existing exterior holomorphic coefficients,
define G by

    F'=-J((xi_1-z)(xi_2-Y_1)) L,
    C'=+J((eta_1-Y_1)(eta_2-z)) Pi L,
    Y'=M(C,Y)^(-1) r(z,F,C,Y).                                (4.3)

The full entire J kernels are bounded in the indicated sup norms, together
with their state derivatives, on the fixed bounded sets. Equations
(4.1)-(4.2), (3.4) and continuity put |det M| above a positive constant on
a sufficiently small full state ball. Matrix inversion is analytic there.
Thus G is holomorphic and locally Lipschitz in E, bounded uniformly on that
ball; it is holomorphic in exterior z and continuous up to the smooth edge.

The initial state is EXACTLY (F_{t0},C_{t0},bar X(b(t0))). It includes the
remote source histories, regular remainders, unit planes and actual n.
These initial data have not been replaced by local jets.

The equations preserve F(X)=0 in both components because its derivative is
-L+DF(X)X'=0. They preserve C_1(Y)=0 and C_{1,1}(Y)=0 by (3.3)-(3.5).
Each field PDE is preserved because the J kernels solve that PDE; this
argument is pointwise on compact sub-bidisks and follows by differentiating
the convergent integral equation. It requires no bounded full-domain
second derivative operator. Preservation of C_2(Y) is addressed only after
actual boundary matching, below.

## 5. Boundary-initial Picard and REAL trace uniqueness

Rotate and translate real coordinates so the smooth source edge near b0 is
y=h(x), with h(0)=h'(0)=0. On its exterior side choose a small cap bounded
by this graph and three straight segments. It is simply connected and
locally quasiconvex: any two points are joined in its closure by paths of
length at most C times their distance. For example use short vertical
segments to a level above the intervening graph and a horizontal segment;
the small uniform Lipschitz bound on h controls their length. The analogous
construction works if the exterior is the lower side. In particular paths
from b0 have length at most C r when the cap has diameter O(r).

A bounded holomorphic E-valued function continuous to the cap has a
primitive vanishing at b0: form an interior primitive and take its limit
to b0. Path independence follows in the simply connected interior and
the quasiconvex length bound gives continuous extension and

    ||Primitive(f)||_infinity <= C r ||f||_infinity.           (5.1)

For a state ball of radius eps, let K and L_G bound G and its Lipschitz
constant. On the Banach space of holomorphic state functions continuous to
the closed cap, the map

    Z -> Z0 + Primitive(G(z,Z(z)))

maps the eps ball into itself and contracts when C r K<eps and
C r L_G<1. Uniform Picard convergence constructs a holomorphic interior
state, continuous to the edge. Equation (4.3) then gives a continuous first
derivative. No coefficient has been evaluated through the unknown wall.

On the edge its trace solves the ordinary real-parameter equation

    dZ(b(t))/dt = tau(t) G(b(t),Z(b(t))).                     (5.2)

This follows by integrating the continuous derivative along the smooth
edge, or by the limit of offset paths. The actual complete F_t, C_t and
Y(t) solve EXACTLY (5.2) throughout the assumed open P=0 interval, by
(2.5), (3.1)-(3.5). Their initial values equal Z0. The bounded locally
Lipschitz constant in (4.2) and Gronwall uniqueness, in both t directions,
therefore imply

    Z(b(t))=(F_t,C_t,bar b(t),bar g(t)).                       (5.3)

This is where an entire interval is indispensable. It cannot be replaced
by a positive-measure zero set or by all jets at one point.

**Second reflected phase.** The function z -> C_2(z;Y(z)) is holomorphic
on the cap, continuous up to its smooth edge, and zero on the open edge
by (5.3) and the original SECOND phase. Extend it by zero to the other
side. Splitting small triangles along offset arcs and cancelling the
continuous boundary traces proves Morera's condition. The glued function
is holomorphic and zero on an open set; hence it is identically zero.
Therefore C_2(Y)=0 on the cap. We have not claimed that the two-row
equations preserve this third constraint for arbitrary initial states or
arbitrary exterior coefficients. It is recovered for these actual data.

## 6. Correct-side Schwarz gluing and the original graph

Let sigma_0(z)=Y_1(z) on the cap. Equation (5.3) gives

    sigma_0(b(t))=bar b(t),
    sigma_0'(b(t))=bar tau(t)/tau(t) !=0.                     (6.1)

After shrinking, sigma_0' is uniformly close to its nonzero value at b0.
Integration along the quasiconvex joining paths yields

    |sigma_0(z)-sigma_0(zeta)-sigma_0'(b0)(z-zeta)|
      <= C sup|sigma_0'-sigma_0'(b0)| |z-zeta|.

Make the right coefficient smaller than |sigma_0'(b0)|. This proves local
injectivity up to the edge. The real antiholomorphic map r_0=bar sigma_0
fixes the source edge. Its derivative takes the tangent tau to tau and
the normal i tau to -i tau. Thus it maps the exterior collar to the
interior collar. The local inverse up to a C^1 edge follows also by
flattening that edge and applying the real inverse function theorem;
after shrinking around b0, its image contains an interior-side collar.

The holomorphic inverse of sigma_0 consequently defines on that side

    sigma_i(z)=overline(sigma_0^{-1}(bar z)).                  (6.2)

Both traces are bar z. The same triangle/Morera gluing across the smooth
arc gives a full holomorphic sigma. With tau0=tau(t0), the full holomorphic
coordinate

    W(z)=1/2 [(z-b0)/tau0+(sigma(z)-bar b0)/bar tau0]

is real on the actual wall and has W'(b0)=1/tau0. Its local inverse
therefore parametrizes precisely that wall by a real interval. The wall
is real analytic; no analyticity premise was used in constructing it.

On the interior side r(z)=bar sigma(z) lies on the exterior side. Define

    phi_i(z)=overline(Y_2(overline(sigma(z)))).                (6.3)

This is holomorphic: its two conjugations surround the composition of
holomorphic functions with an antiholomorphic map. Its trace is phi(b(t))
by (5.3). Morera gluing therefore extends the ORIGINAL arriving graph,
with its original layer, to a full disk. It does not choose another zero
root at a crossing.

## 7. Endpoint analyticity, actual densities and both mixed fields

After (6.3), X and v are holomorphic on a full disk. The same fixed-space
ODE (4.3), with the same initial state, has a full-disk Picard solution.
Its exterior restriction equals the cap solution by uniqueness. Thus the
entire function-valued histories, not just Y, are holomorphic in the
endpoint coordinate z.

Choose the analytic square root T(z)=(sigma'(z))^{-1/2} with T(b0)=tau0.
On the actual edge it equals tau. Then

    q_an(z)=2i T(z) L_1(z),
    qbar_an(z)=2i T(z) L_2(z)                                (7.1)

extend the original q and bar q boundary traces. The second expression
does not mean pointwise conjugation at complex z. The primitive
u(z)=integral_b0^z d zeta/T(zeta) satisfies u(b(t))=t-t0; its holomorphic
inverse gives analytic arclength. Cauchy's formula now supplies actual
point-dependent factorial derivative bounds. Those bounds are conclusions.

There is a direct construction of BOTH full mixed fields from the newly
continued histories. To distinguish endpoint and field variables, write
the full-disk state as F^z(xi_1,xi_2), and set

    Ucal_j(z,w)=F_j^z(z,w).                                   (7.2)

This is jointly holomorphic on a smaller full product disk. On every
boundary point and every local w, (5.3) and the full source jump (2.3)
identify its trace with U_{j,n}^{ee}. The difference is holomorphic on
the exterior half-disk and zero on its open smooth edge. The preceding
Morera zero-extension argument proves equality on the genuine exterior
overlap, for each w, hence jointly. Thus (7.2) extends the ACTUAL two phases.

Its PDE can also be checked without any boundary identity. In differentiating
Ucal_{j,zw}, the extra endpoint term is

    (partial_z^{endpoint} F_j^z)_{,2}(xi)|_{xi_1=z}
      =-J'((xi_1-z)(xi_2-Y_1))(xi_1-z)L_j|_{xi_1=z}=0.

Hence Ucal_{j,zw}=F_{j,12}^z(z,w)=-kappa Ucal_j. Both complete phases are
zero at w=phi(z) because F^z(X(z))=0. This diagonal evaluation is a standard
consequence of the just-proved endpoint continuation, not a new global
source estimate. It retains (2.1), including its original initial history.

## 8. Both actual arms to the physical corner; no interior-zero substitution

For clarity the last transport step is reconstructed. If u_zw+kappa u=0,
with horizontal data g(z)=u(z,c) and vertical data h(w)=u(z1,w), then

    u(z,w)=h(c)J((z-z1)(w-c))
       +integral_z1^z J((z-zeta)(w-c))g'(zeta) d zeta
       +integral_c^w J((z-z1)(w-eta))h'(eta) d eta.            (8.1)

The J equation u J''+J'+kappa J=0 verifies the PDE and both traces.
Zero characteristic data give zero solution by
(m+1)(n+1)a_{m+1,n+1}=-kappa a_mn. Thus (8.1) is unique locally and matches
on overlapping path charts. Entire J and compactness of any fixed finite
path let one retain a smaller horizontal disk throughout that path.

Transport the first mixed extension (7.2) in w from g(t0) to an exterior
w1 close to bar b0. It supplies a horizontal datum through z=b0. Reflect
the SECOND actual phase using the full physical relation

    U_ell^#(z,w)=overline(U_{bar ell}(bar w,bar z)),

with the exchanged, conjugated actual log lift. This supplies a vertical
extension through w=bar b0 near z=bar g(t0). Apply the coordinate-exchanged
version of (8.1) along a fixed finite path in the original exterior to a
z1 near b0. The paths can be chosen with w1=bar z1 at their final exterior
overlap. Each transported arm differs there from the physical lift by its
determined whole-wall entire multiple -i m H/2 (or its companion before
reflection). Correct by THAT determined multiple, retaining it in the data.
The two corrected arms agree on the physical exterior overlap and at
(z1,w1). Formula (8.1) fills a full physical product neighborhood and agrees
with the original physical field there by uniqueness.

No integer was chosen to force a zero. No field on a remote fluid component
was silently identified with another field. In particular the continued
inner exterior field is not p-S_+q_+=0 inside the outer wall. The actual
annular field, its resonance, the two original densities and all sheet
corrections remain as in the original source. This completes the local proof.

## 9. Novelty, limitations, first unproved line and reproduction

The new finite constraint is C_1=0 together with C_{1,1}=0. Its full matrix
is (3.3). R007 A004 used an open Delta=0 identity involving h, then a
different equation in its P=0 case. The present argument removes that
additional open Delta=0/h' premise from this open-P=0 sector. Boundary
Picard, Schwarz gluing, density recovery and physical transport are fully
reconstructed standard consequences of that new invertible matrix; they
are not registered as new source estimates.

The FIRST unsupported extension beyond this theorem is the replacement
of the actual neighborhood equation

    M dot Y=r+(0,dot bar P)^T

by M dot Y=r when P vanishes only on a measurable/nonisolated set. The
missing term is examined, with both phases, in
SINGULAR_REACH_RESIDUAL_002.md. Nothing in this theorem proves that such a
zero set contains an interval, or that the leftover original-mu arrival
class is null. Analytic continuation of a local germ also does not change
the original S or its disk angular mu and does not exclude an old end.

Reproduce by: (i) differentiating the original lower endpoint before field
restriction; (ii) conjugating both density components with the SAME tau;
(iii) computing (3.1), (3.5) and the full determinant; (iv) checking second
and third evaluation bounds on fixed bidisks; (v) matching actual traces
on the WHOLE assumed interval before recovering the second phase;
(vi) checking the side-reversing normal and both physical arms. No
numerics, truncation, auxiliary incident wave or external paper theorem
is needed. No whole-problem verifier has been called.

Terminal verdict: CHECKPOINT.
