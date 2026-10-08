# B005 — retain the outer actual source in the inner adjoint test

AUTHOR_RESEARCH. This is a direct both-source input to B002's paired polar.
It is classified as an exact representation followed by an unclosed sign
test, not a new physical mechanism. It prevents an illegal symmetric reuse
of M006 inside B's solid.

## 1. Legal full operators at the same nested pair

Use c=k/(16 pi^2), Phi=exp(ik|x-y|)/(4 pi|x-y|), L Phi=-delta.
S_j denotes the mathematical whole-wall single layer. For ACTUAL q_j,

    S_j q_j=p in D_j, U_j=p-S_j q_j in G_j.

These are the complete Green representations of each actual solution,
including its own zero extension. They require no inverse of a resonant
interior single-layer operator. Values of S_j in material are mathematical
potentials, never physical total fields evaluated in the opponent's solid.

Let P_A be the complete outgoing Dirichlet operator on G_A. For a density
eta on Gamma_B define the outgoing A-Dirichlet Green layer

    R_A^B eta=S_B eta-P_A((S_B eta)|Gamma_A),
    Q_AB eta=partial_nuA(R_A^B eta)|Gamma_A.              (5.1)

The source wall Gamma_B lies strictly in G_A; Q_AB is a smooth cross-wall
kernel. R_A^B has zero entire A trace but has the retained source jump at B.
It is NOT a source-free physical total field across Gamma_B.

For the actual eta=q_B, its A boundary datum before subtraction is exactly
p. Also P_A(p|Gamma_A)=S_A q_A on G_A. Consequently

    W=R_A^B q_B=S_B q_B-S_A q_A,
    W=U_A in Omega, W=U_A-U_B in G_B,
    Q_AB q_B=q_A.                                      (5.2)

This pays the inner-source provenance without evaluating U_B on Gamma_A.
The operator Q_AB and both q's change with their actual geometries; (5.2)
does not supply independent density controls.

## 2. Exact conjugate-source completion with the actual residual

The complete far field of W in G_B is F=F_A-F_B. The elementary identity

    Phi-conjugate(Phi)
       = i k/(8 pi^2) integral_S2 exp(ik theta.(x-y)) dtheta

and the two actual far-field source integrals imply

    S_B conjugate(q_B)-S_A conjugate(q_A)
       =conjugate(W)+2ic H_F.                          (5.3)

On Gamma_A, W=0. Subtract the actual outgoing P_A solution of the A trace
in (5.3). The left side becomes R_A^B conjugate(q_B), since the A layer's
own exterior solution cancels. The right side becomes
conjugate(W)+2ic V_A, with V_A the actual response to H_F on G_A. Thus,
piecewise across B and as smooth identities near A,

    R_A^B conjugate(q_B)=conjugate(W)+2ic V_A,
    a_A=i/(2c)(conjugate(q_A)-Q_AB conjugate(q_B)).       (5.4)

All incoming terms in conjugate(W) are retained. Its jump at B is exactly
balanced by the B source on the other side; (5.4) does not treat it as a
homogeneous outgoing field on all of G_A.

At full real A-stationarity, a_A=i beta_A conjugate(q_A) on each nonzero-q_A
patch. The actual source condition is therefore

    Q_AB conjugate(q_B)=(1-2c beta_A) conjugate(q_A),
    Q_AB q_B=q_A.                                      (5.5)

The same nonlocal Q_AB acts on both phases of the ACTUAL outer normal.
In particular beta_A cannot be supplied by an independently selected shell
eigenfield or multiplier. This is the precise inner counterpart to M006.

## 3. Substantive sign test and its exact failure

Insert (5.5) into B002's A polar, and M006's K_B f=-ic beta_B q_B into its
B polar. This retains the whole actual source correlation. To force a
corrugation descent one would still have to show that these exact equations
cannot simultaneously obey

    grad beta_A=mu_A grad arg(q_A), mu_A>=0,
    grad beta_B=mu_B grad arg(q_B), mu_B<=0.

There is no positive-k pointwise sign or order property of the COMPLEX
cross-wall Helmholtz operator Q_AB furnished by (5.1). Its conjugation
difference is a radiation response, not a positive real transport kernel.
Thus replacing (5.5) by a positive averaging of phases would be an unsupported
new hypothesis. We have not proved such an averaging property or its failure
on a constructed stationary pair. Missing evidence is not a physical
counterexample.

The attempted implication from complete two-source return to exclusion of a
variable monotone lock remains unproved. This source-return calculation
does not escape the old polar, but it identifies the exact nonlocal quantity
that a successful escape must control. No arbitrary trace, eigenfield or
new geometry is offered as a substitute.

## 4. Complementary two-phase moment retained from B003

When the GLOBAL beta_B representation is legitimate, the full complex
pairing of K_B f=-ic beta_B q_B is stronger in form than its imaginary part:

    integral beta_B conjugate(q_B) f=-i||F||^2.

In addition to B003's integral beta_B b=-||F||^2, it retains

    integral beta_B Re(conjugate(q_B) f)=0.

This extra real moment is also an identity, not a sign estimate on phase
gradients. At normal zeros one must keep the undivided equations instead
of assuming this global representation.

## Dependencies and reproducibility

Reproduce (5.2) from the exact internal-p Green representation. Reproduce
(5.3) by integrating the displayed Phi difference and using BOTH full source
far fields; then subtract the complete A Dirichlet return before taking its
normal. The analogous conjugate-source identity was read in full in T031
B003; its historical incident-amplification failure is unchanged. Only its
algebraic kernel identity is used here, rederived with the present signs.

Correctness: author derivation of an exact source-return identity and scoped
failed sign closure. Novelty: no new obstruction or inverse claimed.
Physical state/range and CB/SC terminal contribution: NONE. NOT_SUBMITTED;
NOT_FORMALIZED.
