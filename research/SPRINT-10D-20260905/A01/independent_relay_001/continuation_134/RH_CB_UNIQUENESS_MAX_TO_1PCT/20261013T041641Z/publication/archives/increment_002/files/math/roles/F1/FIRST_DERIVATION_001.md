# F1 — first actual derivation, version 001

Date: 2026-10-13. Role: independent AUTHOR F1, no descendants.
Object: J-U001, fixed original unit plane wave, FF4 normalization.
RH_MODE=RETHLAS_ONLY; HISTORY_AWARE within the explicitly read scope.
Requested model/effort: gpt-6-astra / ultra; effective model, effort and backend UNKNOWN.
Requested priority tier: inheritance expected, effective UNKNOWN.
Acceptance: FRESH_NOT_SUBMITTED. Formalization: NOT_FORMALIZED.
This is an author derivation, not a general CB uniqueness claim.

## Hypotheses and definitions

Use exactly the lawful sound-soft CB pair in COMMON_ACTUAL_OBJECT_001.md.
For each obstacle separately, its auxiliary plane-incidence farfield is
F_j(alpha,beta), with s_j(r alpha;beta)=e^(ikr)F_j(alpha,beta)/(4 pi r)+O(r^-2).
Only v(alpha)=F_1(alpha,d)=F_2(alpha,d) is measured/given.
Auxiliary incidence means mathematical testing, not additional data.
The own-fluid outward-material normal is nu_j and q_j=partial_nu_j U_j
on the entire own wall. Its outgoing layer is H_j=S_j q_j, with H_j=p
in material as a mathematical potential, H_j=-s_j in own fluid.

On H=L2(S2,dS), set (A_j g)(alpha)=integral F_j(alpha,beta)g(beta)dS(beta).
Let c=k/(8 pi^2), Jg(alpha)=g(-alpha), Tg(alpha)=conjugate(g(-alpha)).
T is antiunitary. Delta_d is the incident direction distribution, not an L2
density. A_j Delta_d=v is legitimate evaluation of its smooth kernel.
Write S_j^sc=I+i c A_j, distinguishing this scattering operator from layers.

## First actual equation: exact time-reversed illumination

Define the entire Herglotz field
P_{Tv}(x)=integral exp(i k beta.x) conjugate(v(-beta)) dS(beta),
and generalized incident density / entire incident field

    h = Delta_{-d} - i c Tv,
    p_h = conjugate(p) - i c P_{Tv}.                         (1)

For BOTH actual obstacles, the unique total field for this same p_h is
conjugate(U_j), and its outgoing farfield is Tv. Thus

    A_1 h=A_2 h=Tv,
    (A_1-A_2)h=0.                                          (2)

This is stronger than merely stating a standard optical theorem in that it
identifies the complete same incident field and its own-fluid response.
It is nevertheless forced by the original common column.

## Complete proof of (1)-(2), with sources and signs

Let Phi^+(z)=exp(i k|z|)/(4 pi |z|), Phi^-=conjugate(Phi^+).
The exact whole-sphere identity is

    Phi^+(x-y)-Phi^-(x-y)
      = i k/(8 pi^2) integral exp(i k beta.(x-y))dS(beta).    (3)

Indeed the integral is 4 pi sin(k|x-y|)/(k|x-y|), including the
removable value at x=y. No angular truncation is involved.
The original farfield-source relation in the stated FF4 convention is

    v(alpha)=-integral_Gamma_j exp(-i k alpha.y) q_j(y)dS(y).

Conjugating at -beta gives
Tv(beta)=-integral_Gamma_j exp(-i k beta.y) conjugate(q_j(y))dS(y).
Integrate (3) against conjugate(q_j). It gives the entire identity

    S_j^+ conjugate(q_j) - S_j^- conjugate(q_j) = -i c P_{Tv}.

In G_j, conjugating U_j=p-S_j^+q_j yields

    conjugate(U_j)
      = conjugate(p)-S_j^- conjugate(q_j)
      = conjugate(p)-i c P_{Tv}-S_j^+ conjugate(q_j)
      = p_h-S_j^+ conjugate(q_j).                           (4)

Every original wall is zero after conjugation. The last term in (4) is
outgoing, has farfield Tv, and solves the homogeneous equation in G_j.
Exterior Dirichlet outgoing uniqueness therefore identifies (4) with the
actual forward solution for the auxiliary incident p_h. Its normal
derivative is conjugate(q_j), in the SAME material-outward orientation.

This proof uses only each obstacle's own exterior and its own complete
surface source. No physical U_j is evaluated inside its solid; layer values
there are mathematical potentials. Equality of U_1,U_2 is needed only in E,
and is not asserted on hidden common-fluid components. The integral in (3)
retains every incoming/outgoing angular mode. There is no inversion of an
interior boundary operator and no discarded resonance kernel.

## Nonautomatic implication being attempted

Could reciprocity/unitarity, iterated on the known original column v, force
A_1=A_2, or otherwise create an independent common total field whose
zero-wall constraints exclude distinct D_1,D_2?

The first gap is:
    common original column plus (2) -> additional independent information
    about the unmeasured incident columns or about the geometry.

Equation (4) shows that the second total field is only conjugate(U_j).
It has exactly the same full zero set in each own exterior. It does not
supply a new wall exclusion. A claimed geometric contradiction from (2)
alone has no proof here.

## Precise next executable deduction

Derive flux unitarity and reciprocity with the above c, show that the
antiunitary map T S_j^sc has order two, and compute the entire orbit of
Delta_d under the equal-column closure. Then give a minimal reciprocal
unitary operator test, with smooth full angular kernels, to decide whether
this closure can imply full-operator equality. Such a test is only a
logical countertest to that implication, never a physical obstacle pair.

## Dependencies, limitations and reproduction

Dependency inputs fully read: current TASK.md, RUN_CONTRACT.json and
COMMON_ACTUAL_OBJECT_001.md. No foreign accepted label is a premise.
Standard exterior uniqueness is the outgoing Dirichlet uniqueness used
already in the forward scattering model. Equation (3) and every subsequent
sign can be checked directly from the displayed formula.
No external theorem retrieval or mathematical MCP request was made:
current instructions prohibit retrying the known refusals. Local numbered
records substitute for that unavailable persistence within the role scope.

N/X/CB/SC remain OPEN. This record contains neither an independent final
audit nor a submission to a verifier.

