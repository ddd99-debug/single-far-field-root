# C1: a fixed, actual-intensity interaction

AUTHOR_RESEARCH; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Run 20261013T041641Z; same J-U001. Requested gpt-6-astra / ultra / priority; actual child tier and backend UNKNOWN. No descendants. This is a mathematical proof attempt, not a cold review or service acceptance.

## Exact hypotheses and physical source

Fix k>0, d in S^2, p(x)=exp(ik d.x) with coefficient one. Each D_j is a nonempty bounded open path-connected material with complete smooth compact embedded one-sided connected boundary Gamma_j and connected own exterior G_j. U_j=p+s_j solves (Delta+k^2)U_j=0 on G_j and vanishes on ALL Gamma_j. The outgoing s_j have equal complete complex FF4 far field F. No geometry, frequency, multiplicity, mode, or hidden-fluid hypothesis is added. Material-outward normal is nu_j, and q_j=partial_nu_j U_j. E is the common unbounded fluid component; equality of the fields is used only there.

Let W_j be the mathematical zero extension of U_j into its own material. It is not a physical continuation through either material. The exact distributional source is L W_j=q_j delta_Gamma_j, L=Delta+k^2. Equivalently U_j=p-S_j q_j in its own exterior, with Phi=exp(ik|x-y|)/(4pi|x-y|), L Phi=-delta. Densities are the actual normal data; they cannot be varied separately. A trace of W_2 on Gamma_1 means U_2 only where that wall lies in G_2, and zero where it lies in its own solid, with its continuous zero trace at its own wall.

Define the real compactly supported intensity difference and gradient tensor

    rho=|W_1|^2-|W_2|^2,
    A=Re(grad W_1 tensor grad conjugate(W_1)
          -grad W_2 tensor grad conjugate(W_2)).

These are zero on E, including outside an enclosing ball. The densities use all actual angular modes. On M_1=D_2 intersect G_1 they are |U_1|^2 and A(U_1); on M_2=D_1 intersect G_2 they are -|U_2|^2 and -A(U_2); on H=(G_1 intersect G_2) minus closure(E) they are their two actual differences. No hidden-fluid equality is assumed. The relative stress in M001 is A-(tr A-k^2 rho)I/2.

## One fixed interaction, without a distant rescaling

Freeze the actual pair and set

    phi(x)=integral_R3 |x-y| rho(y)dy,
    X=grad phi, alpha=Delta phi,
    K(x-y)=D^2_x|x-y|=(I-e tensor e)/|x-y|,
    e=(x-y)/|x-y|.

The kernel is locally integrable, and Delta^2|x|=-8pi delta_0. Thus

    D^2 phi=integral K(x-y)rho(y)dy,
    alpha=2 integral rho(y)/|x-y|dy,
    Delta alpha=-8pi rho.

This weight is tied to the actual source through U_j=p-S_jq_j. It is not an extra illumination, a changed material, or an independent free density. A smooth approximation gives all formulas below; the source intensity is C^{1,1} on bounded sets since each own-wall value is zero. The positive and negative signs of rho are retained.

For doubled stress T_2(u)=2Re(grad u tensor grad conjugate u)-(|grad u|^2-k^2|u|^2)I set

    J(u)=T_2(u)X+alpha Re(conjugate u grad u)
                       -|u|^2 grad alpha/2.

Direct differentiation, without a sign estimate, gives

    div J(u)=2 Re(grad conjugate u .D^2 phi grad u)
                                       +4pi rho |u|^2.       (C1.1)

At every own wall J(U_j).nu_j=(X.nu_j)|q_j|^2. The fluid normal is -nu_j. Subtract the two smooth own-exterior truncations at any common enclosing sphere. Their sphere currents are exactly equal, so cancel BEFORE any limit. The complete result is

    4pi integral rho^2 + 2 Q[rho,A] + P[rho,q]=0,             (C1.2)
    Q=integral A(x):D^2 phi(x)dx
      =double_integral rho(y) A(x):K(x-y)dxdy,
    P=integral_Gamma1 (X.nu_1)|q_1|^2
                       -integral_Gamma2 (X.nu_2)|q_2|^2.

All kernels are integrable against the bounded compact volume coefficients; the complete wall integrals are finite. Overlaps/contact of the original walls require no cellwise divergence theorem. P uses each own normal and source even on overlapping patches.

The entire differential commutator is also explicit. With B=X.grad+alpha/2,

    [L,B]u=2 D^2 phi:D^2u+2 grad alpha.grad u
                                             +(Delta alpha)u/2.

For compact smooth u, -Re integral conjugate u [L,B]u is exactly the bulk in (C1.1); integration on own exteriors additionally pays the stated wall terms. The field dependence of phi is frozen here: no derivative of the scattering map or geometry has been taken.

## Tails and fixed plane

Each individual current contains the original incident wave and all scattered terms. If m=integral rho, then X=m x/|x|+O(|x|^-1), alpha=2m/|x|+O(|x|^-2), and grad alpha=O(|x|^-2). Individual outer terms must not be called zero. They cancel exactly because both actual fields and their derivatives agree on the common enclosing sphere. This uses no limit, spectral truncation or discarded incident term.

## First unsupported arrow

If D_1 differs from D_2, rho cannot vanish identically: a nonempty open material discrepancy lies in the other own connected exterior; there rho is the signed square of that actual field, which cannot vanish on an open set by continuation and the unit plane at infinity. Consequently the first term of (C1.2) is strictly positive. This interaction would prove uniqueness if an INDEPENDENT physical argument gave

    2 Q[rho,A] + P[rho,q] >= 0.                             (C1.GAP)

No such argument has been derived. In particular K>=0 does NOT give Q>=0: rho is signed and A is a difference. Even on strict nesting, where both rho and A are nonnegative, the entire wall pressure P is negative, exactly paying the two positive bulk terms. One cannot omit P or replace it by equal total force from fixed-k far-field equality.

## Minimal logical test and precise next deduction

At a fixed point x, signed source mass concentrated smoothly in a small region near x+2e_1 with negative sign makes e_2.D^2phi(x)e_2 negative. This is only a logical test of the inference 'convex kernel implies convex convolution with a signed density'; it is NOT an actual obstacle pair or a physical counterexample. It supplies no disproof of an estimate exploiting the actual source correlation.

Next deduction in this same interaction: expand Q into all M_1, M_2 and H cross terms and compute the exact original-wall nonlinear pressure. Then test whether the full-source force identities give a sign after subtracting its constant-vector part. Do not start a second multiplier family.

## New versus reused; dependencies and reading

Reused: actual-source convention, filled entrance, complete hidden-fluid accounting; round33 statement/proof read fully (a truncated first display was repaired by two bounded complete proof reads). Round34 statement/proof read fully, including scalar stress identity, remote-profile exclusions and the CONDITIONAL collar entrance. M001 read fully. No accepted label is a premise. No collar, optical inequality, spectral compression estimate, or public theorem from those records is imported into (C1.1)-(C1.2). Their stress algebra is rederived here. The specific fixed quartic interaction and its precise unpaid inequality are this role's test, without a world-novelty claim.

Verification: FRESH_NOT_SUBMITTED. Formalization: NOT_FORMALIZED. N/X/CB/SC remain OPEN. Terminal research status is pending the chosen-chain evaluation.
