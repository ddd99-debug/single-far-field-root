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
