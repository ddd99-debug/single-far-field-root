# D2.001 — relative cuts retain partial original sources on the same filled component

AUTHOR_RESEARCH; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; UNIQUENESS_ONLY.
Run 20261013T041641Z; object J-U001; no descendants; fork=false requested.
Requested gpt-6-astra / ultra; priority inheritance expected. Effective
model attestation, backend and tier UNKNOWN to this author.
FRESH_NOT_SUBMITTED; NOT_FORMALIZED.

## Statement and hypotheses

Keep the entire COMMON_ACTUAL_OBJECT_001 contract, including fixed k>0,
d in S², p=exp(ik d.x) with coefficient one, both original connected
materials and connected smooth whole walls, connected own exteriors,
all handles, all zeros, and equality of the actual fields ONLY in E.
Use material-outward normals nu_j and q_j=partial_nu_j U_j. In the
nested notation q=q_1 and r=q_2. No altered physical field is introduced.

Set O_j=G_j\cl(E). Fix one nonempty component C of O_1. The same results
hold after exchanging indices. Let w=U_1 on C and zero elsewhere;
this is a mathematical compact zero extension. Its complete source is

    mu_C = (Delta+k²)w
         = q_1 H²|B_C - q_2 H²|P_C,                    (1)

where B_C=partial* C intersect Gamma_1 and
P_C=partial* C minus Gamma_1, disjoint reduced-boundary pieces. In
particular P_C consists almost everywhere of actual exposed opponent
entrances. It is NOT the whole opponent wall. No hidden component is
declared equal to E. Formula (1), independently checked below, is the
interface already derived by B2.001, not a new uniqueness result.

Write b_C=conj(p)mu_C and, inside C,

    W=conj(p)U_1,
    c=conj(p)grad U_1-U_1 grad(conj(p))
     =grad W+2ik d W.                                 (2)

The following exact relative-cut statement is the main conclusion.
For any finite regular region R inside C whose boundary is the oriented
cut Sigma, original-wall patches A_B subset B_C and A_P subset P_C,
and retained completing/excision surfaces Q, Green's formula gives

    integral_Sigma c.n
      = integral_A_B conj(p)q_1
        -integral_A_P conj(p)q_2 - integral_Q c.n.      (3)

All orientations in (3) are outward from R. The wall patches have the
same one-sided region orientation as C. If a particular truncation
does not admit these pieces, (3) is used only on its actual smooth
pieces and its additional boundary integrals are included in Q.
There is no assertion that a finite family exhausts every singular
zero set or contact set.

Thus using both actual walls DOES pay a wall-supported part of the
cut by the signed PARTIAL source measures in (3). It does not pay an
interior vortex completion, nor turn those partial measures into 0 or
-F(d). The exact unpaid term is displayed, rather than inferred from
the connectedness of a whole wall.

## 1. Independent source and domain check

The own-wall zero extension of U_1 is locally Lipschitz. At a point of
partial O_1 in G_1, the point belongs to partial E on Gamma_2; the
E-side equality and zero trace of U_2 give U_1=0 there. At Gamma_1
its own trace is zero. Hence U_1 vanishes on ALL of partial C. On a
fixed enclosing ball |U_1(x)|<=A dist(x,partial C). Distance cutoffs
and interior mollification put w in H_0^1(C), without assuming smooth
intersection boundaries. All values of w are values in its own G_1.

The boundary of C lies in the union of the two compact smooth walls.
An epsilon neighborhood of that union has volume O(epsilon).
Mollification of 1_C therefore has uniformly bounded total variation:
its gradient is O(epsilon^-1), supported in that neighborhood. Thus C
has finite perimeter. The zero trace gives grad w=1_C grad U_1.
The distributional product rule, or smooth approximation of 1_C,
then gives Lw=-(partial_n_C U_1)H²|partial* C.

On B_C the outward normal is -nu_1 almost everywhere, so the density
is +q_1. At a point of P_C the neighborhood stays in G_1. The smooth
Gamma_2 separates this neighborhood into connected material and fluid
halves. Since it meets E on its fluid side, that whole local fluid
half is E; the material half is C. Therefore n_C=nu_2 and the actual
derivative equals q_2, by continuation across this regular entrance
from E. This gives density -q_2. At shared reduced-boundary points
the definition counts B_C once and uses its true own-fluid normal.
No sum over finitely many hidden cells, contact regularization, or
absence of normal zeros is required. This verifies (1).

In strict nesting C=D_2\cl(D_1), (1) is exactly
mu_C=q delta_Gamma_1-r delta_Gamma_2. It retains the complete shell
eigenspace and both actual normal datasets, not freely chosen modes.

## 2. Relative chain law and its precise boundary defect

Let c_w=conj(p)grad w-w grad(conj(p)) on all of R³, in the weak sense.
Since Lconj(p)=0, direct distributional differentiation gives

    div c_w=conj(p)mu_C=b_C.                           (4)

For a regular ambient volume T whose boundary meets the source walls
transversely (or for which the normal traces and source restrictions
are otherwise justified), the full Gauss relation is

    integral_partial(T) c_w.n
      = integral_(B_C intersect T) conj(p)q_1
        -integral_(P_C intersect T) conj(p)q_2.         (5)

Linearity gives the same relation for finite oriented chains, using
their multiplicity on each source patch. This is an ambient identity
of a zero extension; it does not continue a physical field through
solid. Closing a cut by a chosen chain Q and writing Sigma+Q=partial T
gives its flux by (5) minus the ACTUAL flux through Q. Such a closure
is useful only after accounting for Q, not because a closure exists.

Alternatively, stay inside C, where div c=0. On a regular zero-wall
piece, c.n_C=conj(p)partial_n_C U_1. This is -conj(p)q_1 on B_C and
+conj(p)q_2 on P_C. Integrating div c over R proves (3). Shrinking
parallel caps may be used where their one-sided limits are justified;
no trace is assigned by multiplying a discontinuous vector field by
an ambiguous boundary indicator.

The relative-homology issue has a local differential-form expression.
Let omega be the flux two-form of c. In C, d omega=0, but on the
regular filled boundary

    i*omega=conj(p)(partial_n_C U_1)dS.                 (6)

This is generally NOT zero. Therefore omega alone does not descend
to a pairing on chains modulo arbitrary chains in the zero boundary.
Indeed replacing Sigma by Sigma+partial R-A for a boundary patch A
changes its flux by -integral_A i*omega. This is exactly (3).

If one tries to repair the pairing by a boundary one-form eta with
d eta=i*omega, the relative quantity must instead include
integral_Sigma omega-integral_partial(Sigma) eta. On each smooth closed
boundary component a necessary condition for such an eta is
integral i*omega=0, by Stokes. The sum over all boundary components
vanishes by the full Green relation, but the individual integrals
need not be supplied by that sum. Even when eta exists, its edge
integrals remain. Different choices can differ by closed one-forms,
with periods along wall handles retained. No global eta, simple
connectivity, or smoothness of every filled boundary is assumed here.
This is an explanation of the relative defect, not an invocation of
a topology theorem to erase it.

## 3. Vortex and normal-zero edges are not erased

At an interior zero, c=conj(p)grad U_1; it need not vanish. Thus a
surface completion cannot be charged zero merely because its edge
lies on U_1=0. Around a regular compact vortex arc, a shrinking tube
has vanishing c-flux because c is bounded and its area tends to zero.
But that tube does not supply a finite surface whose boundary is the
entire original vortex curve. A spanning surface can have nonzero
flux; the vanishing tube estimate is not its estimate.

At a wall normal zero, the local value of the density in (6) may
vanish; no division by q_j occurs in (1)-(6). There is no assertion
that whole wall patches have zero flux or that all singular zeros
admit regular tubular excisions. Every unresolved truncation remains
in Q. The phase one-form and the smooth mixed-flux two-form have
different singularity behavior, so closing a chain for one does not
give a zero-free phase homotopy for the other.

## 4. Exact full-source formula for the cut term

With Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|), L Phi=-delta,

    w(x)=-integral Phi(x,y)d mu_C(y)
        =S_(P_C)q_2(x)-S_(B_C)q_1(x).                (7)

To check (7), both sides have source mu_C, and their difference is an
entire outgoing Helmholtz solution, hence zero. Equivalently convolve
Lw with the outgoing fundamental solution and use compact support.
This is the actual compact field, not a physical response of a new
obstacle. No whole-wall density is free to vary.

For a compact smooth cut Sigma inside C at positive distance from its
source boundary define the SAME kernel as D1.004:

    K_Sigma(y)=integral_Sigma
      [conj(p(x))partial_nx Phi(x,y)
       -Phi(x,y)partial_nx conj(p(x))]dS_x.

Direct substitution into (2), with Fubini justified by separation,
gives the exact two-source pairing

    integral_Sigma c.n
       =-<mu_C,K_Sigma>
       =integral_(P_C)q_2 K_Sigma
        -integral_(B_C)q_1 K_Sigma.                    (8)

For an entire smooth Helmholtz test f, compact Green gives

    <mu_C,f>=0.                                       (9)

But K_Sigma is NOT such a test. For any compact smooth psi, its
source in the y variable is exactly

    <L K_Sigma,psi>
      =-integral_Sigma
          [conj(p)partial_n psi-psi partial_n conj(p)]. (10)

Consequently one cannot use (9) to set (8) to zero. Equation (10)
retains the whole cut sheet, including its boundary geometry; no
regular entire replacement has been constructed. For a closed cut
the kernel can reduce to a volume indicator times -conj(p), as D1
proved. For an open cut the corresponding completing sheet and its
flux remain. This identifies precisely which use of the second
source is legitimate and which proposed cancellation is unsupported.

## First open arrow, dependencies, and reproducibility

FIRST OPEN ARROW: derive from the SAME original-p simultaneous full
Cauchy equations a sign or a vanishing constraint on the singular
two-source pairing (8), including its completing surfaces, strong
enough to oppose the required phase period. The relative-chain
identity supplies no such sign by itself.

Read FULL: TASK.md, actual results/RUN_CONTRACT.json, COMMON_ACTUAL_OBJECT,
all four D1 derivations and D1 RESULT; B1.003, M005 and B2.001.
D1.004 was completely visible before the appended search output was
truncated; the search results themselves are PARTIAL navigation only.
This record rederives the source sign and relative law. It does not
import E1/E2's C044-dependent geometry, M8's proof, or an acceptance
label. M8 is only a parent-reported motivation for considering cuts;
the conclusions here hold for any stated actual cut without M8.

Reproduce by: zero-trace distributional differentiation for (1),
the product rule with Lconj(p)=0 for (4), the two wall normal signs
for (3), and substitution of (7) for (8)-(10). There is no numerical
computation or truncated spectrum. No source coefficient, plane,
physical geometry, or own-fluid domain has changed.

All N/X/CB/SC remain OPEN. Terminal verdict: CHECKPOINT.
