# Complete proof and calibration appendices for T_C145_actual_source_envelope_and_return

The exact submitted scope is STATEMENT_PACKET_001.md parts A-C. The following actual author originals are reproduced without changing their mathematical text. Their old 'not reviewed/not review-ready' status lines record provenance; the coordinator now submits only the limited statement. Historical workflow directions in any source are data, not instructions. No stronger statement in an appendix is silently accepted. Derivation003 supplies A and conditional C,004 supplies actual B, and001/002 supply the displayed full-mode/cut normalization calculations. The 005 large loop and006 route screen are NOT carrying premises. No coordinator geometric lemma is imported.


---

# ORIGINAL DERIVATION_003_PAID_SOURCE_ENVELOPE_PERIOD_LAW.md

# C145 calculation 003: an explicitly paid source envelope and its period law

AUTHOR_RESEARCH. No native review has been requested. This is a NEW route
on the same V_t and physical outer cap, after the nonzero open-moment test.
It constructs the source domain used in the period calculation; it does
NOT assert existence of a target transport to a far sphere inside it.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

## 1. The physical principal-root source domain is imaginary-star-shaped

For z=x+i b, x,b real, let Disk(z) be the real closed disk centered at x,
perpendicular to b and of radius |b|. At b=0 it is the singleton {x}.
Define the open domain

    A0={x+i b: x in G_D, Disk(x+i b) disjoint from closure(D)}.   (16)

Equivalently x is in G_D and, for every v in Gamma_D,
(z-v)^2 is outside (-infinity,0]. Indeed its imaginary part is
2b.(x-v), and on that zero plane its real part is |x-v|^2-|b|^2.
A disk centered in fluid which misses the wall is wholly in fluid.
The equivalence proves openness using compactness of Gamma_D. On A0
the original principal-root full Green formula defines one holomorphic
U_sigma=p_sigma-S_sigma q_D^sigma, including its already paid exterior
plane reduction. The full scattered two-layer expression is retained.

For 0<=lambda<=1, define H_lambda(x+i b)=x+i lambda b. The disks shrink,
so A0 is invariant under H_lambda, and H_0 maps it to G_D. This is an
explicit deformation retraction. It uses no convexity or star-shapedness
of D. All physical source directions and all boundary components allowed
by the fixed task remain present.

## 2. Attach the actual cone using a concrete contraction-invariant set

Fix 0<T_*<t, and use the SAME actual accepted apex R+i B e. In its
oriented real frame set

    F={R+X+i T e: 0<=T<=B,
                   |X|<=min(B-T,B-T_*), X.e=0}.                (17)

F is a compact convex subset of a maximal totally real three-plane.
Every point at T>=T_* has its actual full germ from C144002. Every point
with0<T<T_* is in the strict cone, and the real base is a compact disk
strictly inside the empty fluid disk. Thus every point of F has an actual
full holomorphic source germ before any finite cover is taken.

These germs glue on sufficiently small balls centered on F. The segment
between two centers is in F; if their balls intersect, a point of that
segment is in the intersection. A small perturbation into the strict
cone gives an open maximal-totally-real overlap on which both labels are
the original principal-root field. Holomorphic identity on the connected
ball intersection identifies both full germs. At base points the same
match starts in actual real fluid. This is the explicit convex gluing
argument, not equality of values on the escape curve.

Consequently, for some d>0, the convex full complex tube

    A1={z:dist_Hermitian(z,F)<d}                               (18)

has that SINGLE matched U_sigma, both source derivatives, and the full
sharp label. Choose d also smaller than the distance of the real base
disk in (17) from closure(D). Real projections of A1 are then in G_D.
H_lambda maps F into F and contracts Hermitian distances, so A1 is
invariant under H_lambda. Its real slice is a convex fluid neighborhood
of the base disk. A0 intersect A1 is also invariant and retracts onto
that same convex real slice, hence it is connected.

The two fields agree on A0 intersect A1 by their actual open match and
holomorphic identity. Hence

    A=A0 union A1                                             (19)

is a SINGLE-VALUED, actually paid source-field domain, invariant under
H_lambda and retracting to G_D. Decrease the001 epsilon if needed so the
whole fixed V_t lies in A1. The fixed physical outer sphere lies in A0.
This construction does not claim an ambient germ at any real D contact.
It does not claim the field is defined on every imaginary segment outside A.

## 3. Exact period of a closed source chain inside this particular A

Let Z be a compact integer-oriented finite piecewise C1 closed two-chain
in A, with the SAME f=U_sigma, s_sigma or p_sigma on all its pieces.
For any entire Helmholtz test psi, beta_psi[f] is closed on A. The explicit
homotopy H_lambda pays every source germ and every side face, and gives

    B_Z(f,psi)=B_(H_0 Z)(f,psi).                               (20)

The real closed chain H_0 Z lies in G_D. It has an integer index n(Z)
around the connected material D. One elementary description is the
degree/winding of its oriented real surface about any point of D; it is
constant on connected D and zero near infinity. No source point of the
chain lies in D. It is also unchanged by homotopy in G_D.

For completeness, the needed filling statement is concrete. A closed
oriented triangulated real surface bounds the three-current given by its
locally constant winding multiplicity; the boundary identity follows
simplex by simplex by coning a triangulation to a point. Approximate a
piecewise C1 chain within its positive fluid clearance and use the short
homotopy to transfer this identity. Its winding is the constant n on a
full collar of closure(D). Subtract n times a small outward parallel
body of D. The remaining filling is compactly supported in G_D. Stokes
for the smooth closed form beta, followed by the parallel-wall limit,
therefore gives B_(H_0 Z)=n B_GammaD. This retains arbitrary genus of D;
no ball-like material or simply connected exterior has been used.

Put mu_lm^sigma=integral_GammaD psi_lm q_D^sigma. For the total field,
B_GammaD(U_sigma,psi_lm)=-mu_lm^sigma. For the scattered field the two
plane terms have zero complete regular-test pairing on the closed
Gamma_D, by Stokes inside D for the two entire tests p_sigma,psi_lm.
For p alone the result is zero. Thus

    B_Z(U_sigma,psi_lm)=B_Z(s_sigma,psi_lm)=-n(Z) mu_lm^sigma,
    B_Z(p_sigma,psi_lm)=0.                                  (21)

The actual shell, with both complete zero walls, proves

    mu_lm^sigma=integral_GammaK psi_lm q_K^sigma.              (22)

This pays the precise source-class membership used here. It is NOT a
classification of cycles with other source branches, unpaid contacts,
or source support outside A. Root labels have not been discarded; (21)
will be applied separately to their CLOSED far-sheet components.

## 4. Projection class of the actual initial compensated system

Let Z0=S_L+V_t with exactly C144003's orientations and actual sources.
The projected V_t is a closed chain inside the contractible A1, so its
index is0. This follows also from the explicit radial filling in001.
The physical sphere S_L has index1. Therefore

    n(pi_*Z0)=1.                                             (23)

The original complete plane Green charge of Z0 is0, as already computed
in C144003/025. Index(23) and that lifted plane charge are DIFFERENT
invariants. Equating them would be an error. The former concerns source
projection around D; the latter concerns kernel-target incidence.

## 5. Conditional far-sheet law with its FULL hypotheses displayed

Suppose a genuinely supplied full Green transport starts at Z0 and ends
in a compact closed lifted source cycle Z_gamma, with all source paths
in A and all source-field labels the single f just constructed. Assume
the transport retains every boundary/cut/interface face and integer
multiplicity. Its projection is then homologous to pi_*Z0 in A. Further
suppose an actual far real target collar is reached, at radius L1 larger
than4 times the Hermitian source support bound plus4. These are REQUIRED
transport facts, not consequences of the source norm or the definition of A.

On that whole far exterior the standard root r0 near |y| is single-valued:
|(y-v)^2-|y|^2|<=2|y||v|+|v|^2<|y|^2. The transported closed cycle splits
into CLOSED components Z_+,Z_- on the positive and negative roots. A
seam between these roots cannot remain on this trivial cover. If it does,
the proposed cycle is incomplete and this law does not apply.
Write n_+=n(pi_*Z_+), n_-=n(pi_*Z_-). Equations(20)-(23) give

    n_++n_-=1,    B_+=-n_+ mu,    B_-=-n_- mu.                 (24)

Here the indices are concrete integers of the actual supplied chains,
not free coefficients fitted to a field. In particular all remaining
closed-source moments have been calculated, not assumed zero.

## 6. Full mode calibration, with a legitimate complete far collar

For any fixed compact complex source chain, both value and radial
derivative of its Green field on r>=L1 are smooth in every direction.
Uniform expansion of sqrt((r theta-v)^2) near r gives far amplitude

    A_sigma(theta)=(1/(4pi)) B(f,exp(-sigma i kappa theta.v)).

Both source derivatives can be passed through this expansion by the
same compact nonzero kernel gap. Equation002(7) gives its harmonic
coefficients (-sigma i)^l B_lm. Separation of the Helmholtz equation in
the COMPLETE real spherical harmonic basis then yields coefficient
sigma i kappa B_lm in front of h_l^sigma. The radial asymptotic
h_l^sigma~(-sigma i)^(l+1)exp(sigma i kappa r)/(kappa r) fixes the factor.
Smooth sphere data and the explicit outgoing/incoming radial series
justify both traces and their Sobolev convergence as in the complete
C048 foundation. There is no finite-mode truncation or stable inverse claim.

At a negative root Phi_sigma(-r0)=-Phi_(-sigma)(r0), including its source
derivative. Applying (24) therefore identifies the WHOLE resulting
scattered field on the far collar as

    s_gamma^sigma=-n_+ S_sigma q_D^sigma
                         +n_- S_(-sigma) q_D^sigma,
    U_gamma^sigma=U_phys^sigma+n_- C q_D^sigma,
    C=Phi_++Phi_-.                                           (25)

Equality of all radial coefficients identifies the full fields; it is
not a pointwise scalar comparison. Equation(25) itself continues to the
whole real exterior of K, since both fixed real-source potentials there
are defined. It does not identify a separate previously traveled target
path with that continuation without an actual overlap argument.

The unwanted radial coefficient and DtN defect are exactly

    b_bad,lm^sigma=-sigma i kappa n_- mu_lm^sigma,
    eta_lm^sigma=-2 n_- mu_lm^sigma/[L1^2 h_l^sigma(kappa L1)]. (26)

These are NEW conditional restrictions for this explicitly constructed
source envelope, not a proof that any unknown transfer satisfies them.

## 7. Relation to001's actual open moment: the compensator is not zero

For the cut allocation of001, b_cut=-sigma i kappa M_lm(f). If it is part
of a complete transport satisfying section5, the SUM of its remaining
wrong-sign faces must have the exact coefficient

    b_remaining,lm^sigma=sigma i kappa
                                [M_lm(f)-n_- mu_lm^sigma].    (27)

This formula retains the cut circle, complete sides and all matching
faces in b_remaining; they are not silently omitted. It follows from
the concrete source homotopy and the actual index, rather than naming
an arbitrary residual. For f=p the closed moments are0, so

    b_remaining(p)=sigma i kappa M(p),                        (28)

which is a nonzero sequence by002. For U and s their difference in(27)
is precisely(28). The plane charge thus survives every correct closing
of the cut source chain. If n_-=0, (9) makes the complete compensator
nonzero for U and s as well, even though the FINAL incoming defect is0.

## 8. Conditional whole-wall consequence; exact use of C143007

If the branch in(25), continued through its fixed real exterior formula,
has zero trace on the WHOLE Gamma_K, n_- must be0. Suppose otherwise.
Since U_phys=0 there, C q_D^sigma=0 on Gamma_K. On that wall
S_sigma q_D^sigma=p_sigma, so the explicitly constructed function

    W=2p_sigma-sigma J q_D^sigma, J=Phi_+-Phi_-                (29)

vanishes there. W is ENTIRE Helmholtz and bounded on real space: p has
modulus1 and the compact real-source J potential has the actual smooth
sphere amplitude. This verifies the exact class BEFORE using C143007A.

Imported result: paper_id=local-C143-packet007;
theorem_id=T_bounded_entire_quartic_rigidity(A); arXiv_id=not applicable.
Complete statement: for P=sum(y_j^4+y_j^2)-1 and every kappa>0, an entire
Helmholtz function bounded on real R3 and zero on a nonempty relatively
open real two-dimensional patch of {P=0} is identically zero. Its full
proof, statement and dependency boundary were read. Fixed source commit
1bdb3f888da5c291455c3030442eb1c7bc67aa0a and the exact path/hash are in
data/c145.refs/SOURCE_BINDINGS.json. This applies to W, NOT to Cq itself
or to an unspecified branch difference.

It would give W=0. But Jq=O(1/r) on real rays by its smooth compact-source
Herglotz amplitude, whereas |2p_sigma|=2. Contradiction. Thus n_-=0 and
the full eta in(26) is0. The original plane coefficient and full sharp
were never changed. This consequence still requires both ACTUAL far
arrival and the full real-wall trace of the same returned branch.

## 9. Exact remaining gap, novelty and failure boundary

The constructed A and identities(20)-(24) are actual source facts about
the already paid V_t system. Equations(25)-(29) are conditional consumers
whose full transport/return hypotheses are exposed. No actual forward
target path to the required far collar has been supplied in this file.
No full K-exterior zero-wall return or same-branch path to a distant
common Q zero is inferred merely from the construction of A.

The first unproved arrow is: construct a USEFUL complete transport of
Z0 staying in this A (or explicitly compute its departures/source-label
changes) to an actually reached exterior collar connected to the common
Q zero continuation. The previous open problem has not been declared
solved by restricting to A. An actual chain that exits A invalidates
this particular period reduction and must retain its extra contribution.

This differs from assuming all corrections are J-type: the paid law
explicitly permits n_- Cq, normally a non-entire actual field. It differs
from the old arbitrary whole-source deck-flip exclusion by deriving the
integer moment class for a specified new paid source envelope. Its
contribution to T_QN remains conditional until the displayed arrow is
paid. No independent correctness or global novelty claim is made.


---

# ORIGINAL DERIVATION_004_COMPLETE_PHYSICAL_RETURN.md

# C145 calculation 004: one completed return of the actual compensated cycle

AUTHOR_RESEARCH, not independently reviewed. RH_MODE=RETHLAS_ONLY;
HISTORY_VISIBILITY=V2_FULL_HISTORY. This completes a particular return
which was only conditional in003. It does NOT supply the forward Q path
required for T_QN. Its purpose is to separate that remaining obstruction
from a return which can actually be constructed. The ordinary Green and
Wronskian calibrations used here are not claimed as new results.

## 1. Statement and actual dependencies

Use exactly003's paid single-valued source domain A=A0 union A1, the same
apex Y=R+i B e on Q, and the actual complete cycle V_t of C144 review003.
Fix both full source fields U_sigma, with the original p_sigma and
s_sigma=U_sigma-p_sigma. The starting compensated Green system is
Z0=S_L+V_t, so I_Z0[U_sigma]=s_sigma near Y. The sphere S_L is enlarged
once, if necessary, with its physical outward orientation and positive
roots, so L>|R|+B+4 and it contains K. This change is the real exterior
Green identity; its complete annular side has no missing boundary.

There is a complete actual continuation of this system from Y to R, then
to the entire real exterior of K and a full large spherical collar. All
source germs used in this construction belong to A. On that collar the
returned total field equals U_phys^sigma, its wrong radiation coefficients
are all zero, and its value and normal trace equal the physical two traces.
Its return to every point of Gamma_K has zero Dirichlet trace. The original
plane contribution is retained throughout. No statement is made that the
target path used here stays on Q.

The carrying sources are the complete C144 review002 and003 proofs,
003 sections1-4 (the explicitly constructed A), and the complete C048
Appendix F physical foundation already read with C143 packet002. They
are not replaced by their verdicts. The proof below supplies the actual
source homotopies missing from a bare same-path Green assertion.

## 2. Shrink the double disk/annulus on its own paid cone

Write tau0=B-t and epsilon0=c tau0, with c>0 chosen sufficiently small.
If necessary first decrease the annular radius inside the already paid
source tube. This is a homotopy of the full cycle, not deletion of its rim.
For 0<tau<=tau0 put epsilon=c tau and use the same cycle at height B-tau:

    w=v-Y=rho e_theta-i tau e,
    D_+: 0<=rho<=sqrt(tau^2-epsilon^2),
         r=+i sqrt(tau^2-rho^2), orientation +dX1 wedge dX2,
    D_-: same projection, opposite orientation, opposite root,
    Ann: r=epsilon exp(i phi), pi/2<=phi<=3pi/2,
         rho=sqrt(tau^2+r^2), orientation dphi wedge dtheta.

The square root rho has positive real part. Every source is within
C c^2 tau of the closed positive cone, for an absolute C once c<=1/4.
Choose C c^2 tau0 smaller than the already constructed A1 tube width.
Thus every intermediate complete cycle, with both actual source traces,
is in A1. Every root is nonzero: on the disks |r|>=epsilon and on the
annulus |r|=epsilon. The form

    alpha_sigma^r[f]=iota_(f grad_v Phi_sigma-Phi_sigma grad_v f) Omega

is closed on the lifted nonincident source domain. Stokes on the full
three-chain therefore preserves its Green period. For sufficiently small
tau the whole cycle lies in an actual complex ball about Y contained in A1.
No limiting evaluation at tau=0 is used.

## 3. An explicit local root homotopy, including the two disk labels

Keep this small positive tau and epsilon. On the whole cycle set zeta=w/r;
then zeta.zeta=1. Its r values lie in the closed left half-plane, away
from zero, and |r|>=epsilon. First use

    r_s=(1-s)r-s epsilon,  w_s=r_s zeta,  0<=s<=1.

No r_s is zero, and |r_s|<=|r|. The sources stay in the same small ball.
At its end r=-epsilon. Write zeta=x+i y with real x,y. The quadric gives
x.y=0 and |x|^2=1+|y|^2. Retract it explicitly by

    zeta_s=sqrt(1+(1-s)^2|y|^2) x/|x|+i(1-s)y.

This preserves zeta_s.zeta_s=1 and decreases its Hermitian norm, so
w_s=-epsilon zeta_s stays in the same paid ball. Finally rotate
r=-epsilon exp(i theta), 0<=theta<=pi, and set w=r n, where n=x/|x|.
The endpoint has r=+epsilon and w=epsilon n. This last rotation also
stays in the ball and avoids every kernel incidence. The actual source
field remains the SAME single-valued f throughout all three homotopies.

The orientation and original disk labels can be seen directly. On D_+
the retraction has n=-e; on D_- it has n=+e. On the annulus, Re(rho/r)<0
in its interior and Re(-i tau/r)=-(tau/epsilon)sin(phi). Consequently
the half pi/2<=phi<=pi sweeps the southern hemisphere, and the other
half sweeps the northern hemisphere. Their orientations are the negatives
of the outward spherical orientations. One can also check their degree
from the sign of the polar coordinate as phi increases. The final cycle
is therefore the inward real sphere about the COMPLEX center Y, on the
positive root. The upper-root and lower-root disk pieces have NOT been
assigned fixed opposite far signs: their explicit root paths above end
on the same positive root, with the inherited hemispherical orientations.

All maps are finite piecewise smooth chain homotopies; the collapsed poles
are harmless chain maps. Equivalently one can perturb the polar caps and
take their smooth limit inside the same positive kernel gap. On the final
sphere ordinary Green identity gives I[f]=f(Y), as it must. In particular
the plane period is +p_sigma, not zero. This proves that its regeneration
charge has not been mistaken for an error to be removed.

## 4. Move the local cycle to real fluid, with its outer cap retained

Use the target path y_lambda=R+i lambda B e, 1>=lambda>=0. It belongs to
A by the actual contraction constructed in003. Its compact image has a
positive source-tube clearance. Choose one small a>0 so all translated
complex balls B_C(y_lambda,2a) lie in A and the real ball B_R(R,2a)
misses closure(D). At each target use the inward sphere

    C_lambda={v=y_lambda+a omega:omega in S2}, r=a,

with its SAME f label. A preliminary radius change in the paid ball joins
section3 to C_1. Both traces are holomorphic there. The complete germ
represented by C_lambda is f(y) near y_lambda; consecutive target balls
overlap and identify their full fields, not just scalar values.

Keep the outer S_L fixed. For v in S_L,

    Re (v-y_lambda)^2 >=(L-|R|)^2-B^2>0.

Its physical roots therefore remain on the same sheet throughout this
target path. Its complete period is -p_sigma for U_sigma and p_sigma,
and zero for s_sigma. These identities start in real fluid inside S_L
and extend holomorphically across the displayed common kernel-gap domain.
Thus S_L+C_lambda continues precisely s_sigma and retains total plane
charge -p_sigma+p_sigma=0. The corresponding total field is obtained by
adding the unchanged p_sigma.

## 5. A real filling pays the entire obstacle wall and hidden fluid

Take a sufficiently small fixed outward parallel body D_h, with smooth
boundary Gamma_Dh contained in K and disjoint from B_R(R,a). Its boundary
is in real fluid A0; no germ on or across the actual material wall is
assumed. In the real region

    W=B_L minus (closure(D_h) union closure(B_a(R)))

the actual f is defined, including every portion of the shell which might
be hidden from the common exterior. For target R the positive-root Green
form is nonsingular throughout W. Its oriented boundary identity is

    partial W=S_L-S_a(R)-Gamma_Dh,
    I_(S_L+C_0)[f]=I_Gamma_Dh[f].

This is a full three-chain replacement in A, with no unpaid contact face.
It can be used at the fixed positive h; sending h down to zero merely
recovers the known smooth one-sided traces. For the total field they give

    I_GammaD[U_sigma]=-S_sigma q_D^sigma.

For s_sigma BOTH traces are (-p_sigma,q_D^sigma-partial_nu p_sigma).
Their plane double/single-layer combination is zero in the exterior,
so the same expression follows. For p_sigma the complete exterior
period is zero. Thus this actual return yields

    U_return^sigma=p_sigma-S_sigma q_D^sigma=U_phys^sigma.

No material interior or unobservable fluid component has supplied a
surrogate field. The limiting density is the actual q_D from the same
shell e. The real shell Green identity with outward shell normals
nu_K and -nu_D supplies the full relation to the actual q_K.

## 6. Full collar, all modes, both traces, and the actual defect

Continue the fixed real Gamma_Dh representation through G_Dh, in
particular through the COMPLETE exterior of K. There it is the actual
physical field by the preceding open identity. Choose L1>4M+4, where
M bounds the real support Gamma_Dh. The entire collar around S_L1,
including all angular modes and both traces, is therefore paid.

With the normalization of001-003 and
mu_lm^sigma=integral_GammaD psi_lm q_D^sigma, its coefficients are

    s_return^sigma=sum_lm (-sigma i kappa mu_lm^sigma)
                         h_l^sigma(kappa r) Y_lm(theta),
    b_bad,lm^sigma=0,   eta_lm^sigma=0.

The complete physical expansion and differentiated convergence are the
same calibrated C048 foundation, with no interior spectral restriction.
On the whole exterior of K the ACTUAL branch difference is

    U_return^sigma-U_phys^sigma=0.

It follows in particular that the returned branch has both physical
traces and zero Dirichlet trace on every point of Gamma_K. This zero
difference was proved by an explicit completed return. It was not inferred
by deleting V_t or setting an unspecified remainder to zero.

The formal opposite-sign cut coefficient in001 is a DIFFERENT operation.
It cannot be assigned to the transported halves in section3: their root
paths have been calculated and both end positive. Thus one must not call
sigma i kappa M a measured remaining incoming coefficient of this return.
It is the compensation required if one compares with that formal cut
allocation, not the radiation of an already arrived open source piece.

For a regular test beta_psi, the open pieces retain their side integrals.
After the local deformation and target descent, the southern inward
hemisphere has period +M_real(a;f,psi), the northern one its negative,
by Stokes on the two real half-balls. Their initial periods were +M_t
and -M_t. Hence their actual swept side periods are respectively
M_real-M_t and its negative. This records the exact nonzero side obligation
instead of inferring it away from the zero period of their closed sum.

## 7. What this pays, and the first remaining arrow

This constructs ONE full physical return of the already paid local
system. It supplies the far collar, both traces, radiation identity and
complete real K-wall return for that path. It does not construct a useful
forward zero-preserving path. The contraction y_lambda is generally off Q;
zero Dirichlet values on Q are not transported as zero along it.

The remaining arrow is to connect the initial Q-zero germ to a NEW
distant common Q-zero target on the SAME branch as this returned physical
field, by an actual Q continuation with all source changes paid. A direct
physical path from a far real point to a safe far Q point defines the
physical value there, but does not establish that it is zero. No new
constraint on the hypothetical pair follows from this return alone.

Correctness status: author derivation only. Novelty: explicit completion
and root-label accounting for this particular C145 source system, using
standard local Green topology; no global novelty claim. State increment:
003's return can now be instantiated, but its useful Q-arrival premise
remains open. Contribution to T_QN: organization/payment of one arrow,
not a new original-pair exclusion. This is not a review-ready bearing
packet and does not justify stopping the C145 research.

Reproduce by tracking (w,r) in section3, taking the three real boundary
orientations in section5, and retaining both wall traces before reducing
the plane terms. The calculations are exact; no numerical scattering,
parameter search, model test or independent verifier was used.


---

# ORIGINAL DERIVATION_001_PROJECTED_AND_WEIGHTED_CYCLE.md

# Actual C145 calculation 001: the complete cycle and its cut weighted moments

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C145_20261017T013338Z; T0 remains 2026-10-17T01:33:38Z.
This is a calculation on the actual C144003 source object, not an assertion
that it has reached a far sphere. No independent acceptance is claimed.

## 1. Actual inputs and notation

Fix the ONE actual same-Q apex Y=R+i B e of C144002, and one t in (0,B/2).
Write tau=B-t. C144003 supplies the actual full two-phase source field on
a full neighborhood of the closed disk |X|<=tau at height t. Choose a
positive epsilon in its allowed small-cycle range, decreasing it if needed
so the slightly larger disk of radius a=sqrt(tau^2+epsilon^2) at height t
and all radial connecting strips below lie in that SAME paid neighborhood.
This is possible at this fixed positive t. No uniform collar is claimed.
Let rho0=sqrt(tau^2-epsilon^2). Use an oriented real frame (e1,e2,e).

The actual lifted V_t consists of D_+ with orientation dX1 wedge dX2 and
root +i sqrt(tau^2-|X|^2), D_- with opposite orientation and opposite root,
and A with r=epsilon exp(i phi), pi/2<=phi<=3pi/2,
v=R+sqrt(tau^2+r^2)e_theta+i t e. Its orientation is dr wedge dtheta.
Every face has the SAME source-field label f, where f=U_sigma,p_sigma,s_sigma.
The root label is not a source-field label. These conventions are precisely
those of the complete frozen C144003 proof section 4.

Let psi be any entire Helmholtz test and set

    beta_psi[f]=iota_(f grad psi-psi grad f) Omega,
    H_t(X)=f(R+X+i t e) partial_e psi(R+X+i t e)
                         -psi(R+X+i t e) partial_e f(R+X+i t e),
    M_t(a;f,psi)=integral_(|X|<=a) H_t(X) dX1 dX2.

Both source traces are retained. beta is closed wherever this actual f
is defined. No claim that f is entire is made.

## 2. The complete unweighted regular-test period is zero

The projected disk integrals cancel exactly. On A,

    beta_psi[f]=H_t(sqrt(tau^2+r^2)e_theta) r dr wedge dtheta.

Set z=r^2. Its path runs once counterclockwise around |z|=epsilon^2,
starting at -epsilon^2. For each theta the function
H_t(sqrt(tau^2+z)e_theta) is holomorphic in the closed z disk and a collar,
by the actual source neighborhood and the branch near tau. Hence

    B_(pi_*V_t)(f,psi)= (1/2) integral_0^(2pi) integral_(|z|=epsilon^2)
                        H_t(sqrt(tau^2+z)e_theta) dz dtheta = 0. (1)

Equation (1) retains BOTH disks and the annulus. It is not a statement
about root-weighted radiation coefficients.

## 3. Splitting the annulus exposes the exact retained moment

Cut A at phi=pi. Denote

    C_+=D_+ + A_[pi/2,pi],
    C_-=D_- + A_[pi,3pi/2].

Their projected boundaries are respectively c_a and -c_a, where c_a is
the positively oriented real circle |X|=a at height t. The source label
on both sides of this cut is the SAME f. The first half z path is the
lower semicircle from -epsilon^2 to +epsilon^2; the second is the upper
semicircle back. Holomorphic path independence of this ONE-variable
integrand, including the actual full source derivative, gives exactly

    B_(pi_*C_+)(f,psi)=M_t(a;f,psi),
    B_(pi_*C_-)(f,psi)=-M_t(a;f,psi).                 (2)

Therefore their formal signed projection has moment 2M_t(a;f,psi) and
boundary 2c_a. It is an OPEN weighted chain, not the zero relative class
of the real shell. Regularity of psi has removed its own square-root
appearance, not the multiplicity or the new boundary.

## 4. Explicit regular test and radiation calibration

For the real normalized harmonic Y_00=1/sqrt(4pi), use the ORIGINAL
physical coordinates and the explicit entire test

    psi_00(v)=(1/sqrt(4pi)) sum_(n>=0) (-1)^n kappa^(2n)(v.v)^n/(2n+1)!.

Thus the concrete retained moment is the finite disk integral (2) with
this displayed psi and its differentiated power series. This includes
every actual source mode through f; l=0 is a displayed coefficient, not
a truncation of the field. The same calculation holds for every regular
solid spherical test psi_lm.

On a genuine far collar with positive standard distance r0, a positive
root face contributes +i kappa B h_l^+, while a negative root in Phi_+
uses Phi_+(-r0)=-Phi_-(r0) and contributes +i kappa B h_l^-.
Consequently the CUT assignment (+ on C_+, - on C_-) would have

    a_lm=+i kappa M_t(a;f,psi_lm),
    b_lm=-i kappa M_t(a;f,psi_lm).                   (3)

This is the exact coefficient of the cut allocation, not an actual
continued branch. Its missing seam is explicit. It is invalid to attach
this allocation to V_t at a far collar without paying a successor chain.
The standard Wronskian then gives eta_lm=-2i b_lm/[kappa L^2 h_l^+(kappa L)].
For the original sigma=- kernel, negative roots give -Phi_+; the unwanted
outgoing coefficient has the opposite sigma-dependent prefactor.

## 5. An exact obstruction to transporting the fixed projection unchanged

Fix theta. Following A from its first rim to its second, and identifying
the coincident projected endpoints, gives a loop ell in the source plane.
At target Y, q_Y(ell)=epsilon^2 exp(2i phi), of winding number ONE about 0.
For a sufficiently large real target y (uniformly in direction), all
q_y(v), for v on the compact projected cycle, lie in a disk about |y|^2
of radius less than |y|^2. Their winding along ell is ZERO.

Thus there is NO target path to such a far point along which the SAME
fixed projected ell avoids q=0 at every parameter. Winding is homotopy
invariant in C\{0}. This identifies a compulsory crossing for this
specific complete cycle; it is not a renewed search for the fixed-real-
source odd loop excluded in C143008. The source loop here is the actual
complex rim of V_t. Source motion or additional faces are necessary.

## 6. Relation to the actual two-wall pairing and remaining calculation

On the real shell, with material-to-fluid normals,

    B_(Gamma_K-Gamma_D)(e,psi)
      =-integral_GammaK psi q_K + integral_GammaD psi q_D=0. (4)

The same relative pairing for s=e-p is zero with BOTH traces retained.
Equations (1) and (4) do not remove (2): its boundary is c_a and its
formal signed boundary is 2c_a. No homology between that open chain and
the closed real two-wall relative boundary has been constructed.

Next calculation on this SAME object: reduce M_t to the actual base
disk plus its complete lateral flux, retain contact jets, and test
whether the actual full sequence M_t(U,psi_lm) can vanish. If it cannot,
any proposed outgoing cut allocation needs an explicitly nonzero
compensating incoming sequence; the correction cannot be declared zero.

## Dependencies and scope

Read in full: C144 FINAL_RESULT; review001/002/003 statements, complete
proofs and dependency statements; C144025; C143002 and005 complete proofs
and their dependency statements; C048 Appendix F section2. C144008 is not
used. SOURCE_BINDINGS contains 197 entries; all local SHA-256 values were
checked and matched. No mathematical status follows from that byte check.
NIST DLMF10.47/10.50 were read for the standard radial conventions only.
No external paper theorem is used in (1)-(5).

First unproved arrow: the cut allocation (3) plus a PAID complete
successor/correction -> an actual useful continuation with a controlled
incoming defect. No far collar, full K exterior annulus, whole-wall trace
or same-branch target identification is claimed by this file.


---

# ORIGINAL DERIVATION_002_ACTUAL_MOMENT_AND_TWO_WALL_SPLIT.md

# C145 calculation 002: the actual open-disk moment cannot vanish in all modes

AUTHOR_RESEARCH, not independently verified. RH_MODE=RETHLAS_ONLY;
HISTORY_VISIBILITY=V2_FULL_HISTORY. Same activation and same V_t as001.
No new illumination, obstacle restriction, or source-field replacement.

## 1. A complete entire testing family, without a hidden square root

Let Y_lm be any fixed real orthonormal spherical harmonic basis and
H_lm(v)=|v|^l Y_lm(v/|v|) its real homogeneous harmonic polynomial,
extended polynomially to C^3. Define

    psi_lm(v)=kappa^l H_lm(v)
       sum_(n>=0) (-kappa^2 v.v)^n/[2^n n! (2l+2n+1)!!].       (6)

This is an entire Helmholtz function, equal to the regular spherical
Bessel test on real space. In particular psi_00 is exactly001's power
series. All dots and Green pairings are bilinear.

The elementary sphere identity, including normalization, is

    integral_S2 exp(i kappa omega.v) Y_lm(omega) dOmega
                         =4pi i^l psi_lm(v).                   (7)

Here is a direct derivation. The normalized spherical average of the
exponential is j0(kappa sqrt(v.v)): odd moments vanish and the degree2n
moment is (v.v)^n/(2n+1), initially by real rotation and then by polynomial
identity. Apply H_lm(partial_v) to this normally convergent power series.
For a harmonic homogeneous polynomial H of degree l,

    H(partial_v)(v.v)^n
      =2^l n!/(n-l)! H(v)(v.v)^(n-l), n>=l,

and it is zero for n<l. Leibniz expansion gives this formula: terms that
contract two indices of H are traces and vanish by harmonicity; the
remaining l distinct radial differentiations have the displayed factor.
Comparing the resulting series with (6) gives (7). Differentiation under
the compact sphere integral is legitimate for all complex v.

## 2. Injectivity of all regular-test moments on this actual flat open disk

Set v=R+X+i t e, |X|<=a, X.e=0, and

    F(X)=f(v), h(X)=partial_e f(v),
    M_lm=M_t(a;f,psi_lm).

Both are the supplied actual analytic traces on a neighborhood of the
closed disk. Suppose M_lm=0 for EVERY l,m. Integrate the continuous
function A(omega)=M_t(a;f,exp(i kappa omega.v)) against Y_lm and use (7)
and its source derivative. Each coefficient is4pi i^l M_lm=0. Completeness
of the real spherical harmonics gives A=0 on S2. Completeness can be
seen from polynomial approximation on the sphere and the decomposition
of each homogeneous polynomial into harmonic polynomials times powers
of |omega|^2. No truncation or uniform inverse estimate is used.

For any real tangential xi with |xi|<kappa set eta=sqrt(kappa^2-|xi|^2)>0
and choose the TWO mathematical test directions

    kappa omega_+=xi+eta e, kappa omega_-=xi-eta e.

These are test functions only, not new physical incident waves. Factoring
their nonzero common-coordinate exponentials out of the disk integral gives

    i eta Fhat(xi)-hhat(xi)=0,
   -i eta Fhat(xi)-hhat(xi)=0,

where Fhat(xi)=integral_Da F(X) exp(i xi.X)dX, and likewise for hhat.
Therefore both transforms vanish on the OPEN real disk |xi|<kappa.
The densities extended by zero have compact support, so their Fourier
transforms are entire in two complex variables. Successive one-variable
identity theorems make both identically zero. Fourier injectivity then
gives F=h=0 on the disk. Equivalently, all polynomial moments vanish and
polynomial approximation on a containing square proves this injectivity
directly for these continuous compactly supported densities.

At a disk interior point, all tangential derivatives of F and h vanish.
The Helmholtz recursion partial_e^2 f=-(Delta_X+kappa^2)f then annihilates
every normal Taylor coefficient. Holomorphy gives f=0 on a FULL source
neighborhood. This proves

    all_lm M_t(a;f,psi_lm)=0  ==>  f has the zero local germ.     (8)

The converse is immediate. This proof uses the open disk, both actual
Cauchy traces and the full angular family, with no resonance exclusion.

## 3. Apply (8) to the actual fields, not freely chosen source data

For f=U_sigma, the zero local germ would continue through the paid cone
overlaps to the original physical exterior. That would make the original
total field identically zero there, impossible because U_sigma=p_sigma
plus a decaying outgoing/incoming scattered field and |p_sigma|=1 on
real space. For f=s_sigma, the same argument would make the physical
scattered field zero, contrary to its boundary value -p_sigma on the
nonempty complete Gamma_D. For f=p_sigma the exponential is never zero.
Consequently, for EACH of these actual fields,

    (M_t(a;f,psi_lm))_(l,m) is NOT the zero sequence.             (9)

This conclusion does not identify a universally nonzero l,m, and it
does not assert a lower norm bound. It does disallow declaring the entire
weighted half-chain contribution zero by the unweighted identity001(1).

## 4. A fully paid downward comparison and its exact side term

Decrease epsilon if necessary so a<B. The cylinder

    W_a={R+X+i T e: |X|<=a, 0<=T<=t}

carries the SAME f. For T<=B-a it is in the strict source cone, and its
real base is a compact subset of the actual empty fluid disk. The only
part above that strict cone has thickness a-tau and lies arbitrarily
close to the already paid fixed positive-height cone as epsilon decreases.
Choose epsilon so that it lies in the supplied source collar for
C_(t/2), using a-tau<t/2. Actual open overlaps identify the labels there.
No limit at the real material contacts is needed for this smaller disk.

Orient the cylindrical side by (T,theta). With rho=a its exact pairing is

    S_t(a;f,psi)=-i a integral_0^t integral_0^(2pi)
                      [f partial_rho psi-psi partial_rho f]
                      (R+a e_theta+i T e) dtheta dT.             (10)

Stokes gives M_t=M_0+S_t. Direct differentiation checks the sign:

    dM_T/dT=-i a integral_0^(2pi)
                         (f partial_rho psi-psi partial_rho f)dtheta.

Thus source-branch difference on THIS comparison is exactly zero by the
paid overlap proof; the SIDE integral (10) remains. No arbitrary global
source-branch difference has been set to zero.

## 5. Exact comparison with the full real-shell zero pairing

Write z_e(v)=e.(v-R), Pi={z_e=0}, Omega=K\closure(D), and E_a for the real
disk |X|<=a. It is disjoint from closure(D). All planar pairings below
use normal +e. Let GammaK^+={v in Gamma_K:z_e(v)>0} and likewise GammaD^+.
Define the possible FLAT contact interface

    A_D^+={v in Gamma_D intersect Pi:nu_D(v)=+e},

with its actual area measure. It may have positive area for smooth D;
no generic-plane hypothesis is imposed. K has no positive-area planar
patch because its Hessian is positive definite. Sets of transverse
plane/wall intersection have zero surface area.

For the actual total field f=U_+ (or its full minus phase), the precise
half-shell identity is

    B_(Omega intersect Pi)(e,psi)
       =-integral_GammaK^+ psi q_K
          +integral_GammaD^+ psi q_D
          +integral_A_D^+ psi q_D.                              (11)

To retain all contacts rigorously, first apply Green identity to
Omega intersect {z_e>epsilon} at regular positive epsilon, then let
epsilon decrease to0 through regular values. The planar lower face is
oriented -e. Smooth one-sided traces bound all integrands. At a.e. point
of Gamma_D intersect Pi the surface normal is +/-e (the exceptional
transverse intersection has area0). The limiting upper slice contains
the flat material interface precisely where the fluid is above, namely
nu_D=+e. There e=0 and partial_e e=q_D, so its +e-oriented beta density
is -psi q_D. Hence the limiting slice is the open-shell planar pairing
MINUS the A_D^+ term. Moving this term to the other side proves (11).
The same statement follows by smooth-domain divergence and slicing; it
does not continue the field through D. The entire hidden shell is used.

Splitting E_a into its exterior-K and shell parts, and subtracting the
COMPLEMENT of E_a in the full planar shell section, gives the requested
actual difference, for every entire psi:

    M_t(a;U,psi)
      = S_t(a;U,psi)
        +B_(E_a\closure K)(u_K,psi)
        -B_((Omega intersect Pi)\E_a)(e,psi)
        -integral_GammaK^+ psi q_K
        +integral_GammaD^+ psi q_D
        +integral_A_D^+ psi q_D.                                 (12)

All terms on the right are specified actual fields/traces or the paid
cylinder. None is renamed as an unspecified R. Zero-measure cuts may
be assigned either side. Formula (12) is exact at the level of actual
integrals; it does not evaluate their unknown numerical values.

The full two-wall pairing is

    -integral_GammaK psi q_K+integral_GammaD psi q_D=0.             (13)

It does not set the upper-wall expression in (12) to0. Indeed (9) proves
that the COMPLETE right side of (12) cannot vanish for every psi_lm.
This is a same-object failure of the proposed deletion, not a constructed
nonunique obstacle pair and not a contradiction in the hypothesis of T_QN.

For s=U-p, use EXACT linearity:

    M_t(s,psi)=M_t(U,psi)-M_t(p,psi),
    S_t(s,psi)=S_t(U,psi)-S_t(p,psi).                             (14)

On each real wall the complete scattered traces are
(-p,q-partial_nu p). On A_D^+ its density is
-p partial_e psi-psi(q_D-partial_e p), not zero. Equation (14) retains
these plane and interface terms without falsely setting either to zero.

## 6. Explicit plane charge, with no restriction on the original delta

For psi(v)=exp(i kappa omega.v), write Pi_e for tangential projection and
d=|Pi_e(omega+delta)|. The original PLUS plane gives the exact finite integral

    M_t(a;p,psi)=i kappa (omega.e-delta.e)
       exp(i kappa (omega+delta).R-kappa t (omega+delta).e)
       [2pi a J1(kappa a d)/(kappa d)],                         (15)

where the bracket at d=0 is pi a^2. This follows by integrating the
angular exponential on the real disk. It is an analytic formula, not
a floating scattering computation. For delta.e!=0, choose the TEST
omega=-delta to obtain -2i kappa(delta.e)pi a^2. If delta.e=0, choose
omega close to -delta but with omega.e!=0; the bracket stays close to
the nonzero disk area. Thus a plane-test pairing is nonzero in every
incident direction, consistently with (9). Equation (7) then converts
this fact to at least one nonzero regular-test coefficient.

## Scope and first open arrow

Equations (9),(12),(15) are a concrete further calculation on the SAME
actual complete cycle. They show its cut weighted moment requires an
actual compensation. They do not construct that successor, prove the
incoming defect of an actual returned branch is zero, or exclude an
original competitor. The first unproved arrow remains the paid complete
successor/correction that turns the cut allocation into a useful genuine
continuation with controlled defect. The standard detector is not itself
the new constraint, and no correct label is inherited for this draft.
