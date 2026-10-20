# R015 R_001 — first independent interface findings

Verdict: CHECKPOINT. RH_MODE = AUDIT_RH. This is a targeted reconstruction
plus new author research, not final nonauthor acceptance of the new additions.
History visibility: the supplied current task packet, original problem, and
fixed local reference files only. No current P/C/main draft has been received.
No claim of total historical blindness. Requested model/effort:
gpt-6-astra/ultra; backend weights UNKNOWN. The original deadline remains
2026-10-21T01:14:23Z. This stage does not stop the round.

## 1. Reconstructed standard interfaces

Let D be a legal inner material and let Sigma bound a legal outer material
Omega with closure(D) strictly inside Omega. Put T = U_D restricted to Sigma,
b = partial_nu U_D there. Let P_Sigma be the outgoing exterior Dirichlet
solution operator, Lambda_Sigma its outgoing normal trace, and B_Sigma its
full far-field operator in the ORIGINAL two-dimensional normalization.
Both fields use the same fixed coefficient-one plane p.

The outgoing difference U_D - U_Omega has boundary trace T. Therefore, exactly,

    U_D - U_Omega = P_Sigma T in G_Omega,
    R := F_D - F_Omega = B_Sigma T,
    q_Omega = b - Lambda_Sigma T.

Exterior uniqueness and Rellich make T = 0 equivalent to R = 0 for this
strictly nested configuration. They do not identify hidden fluid components
for arbitrary nonnested pairs. Mere placement of Sigma in G_D is not enough:
the enclosure hypothesis must also be checked.

For REAL normal velocities h on Gamma_D and g on Sigma, the actual inner
Eulerian derivative W_h has complete boundary data -h q_D and is outgoing.
The two derivatives are

    DT[h,g] = W_h|Sigma + g b,
    DR[h,g] = B_Sigma(W_h|Sigma + g q_Omega)
             = B_Sigma(DT[h,g] - g Lambda_Sigma T).

This also independently identifies the derivative of the geometry-dependent
operator B_Sigma at fixed pulled-back Dirichlet data as

    (D B_Sigma[g])T = -B_Sigma(g Lambda_Sigma T).

Thus root equivalence is exact; off-root Newton equations differ by an actual
term. It has no automatic quadratic bound in a far-field residual norm.
The equations stay complex and unprojected at every zero of b or q_Omega.
The scalar condition Im(conj(b)z) = 0 alone loses the equation z = 0 where
b = 0 and does not supply bounded smooth division near those points.

## 2. Radiation and body terms

On a circle of radius R, outgoing trace f has coefficients
f_n H_n^(1)(kr)/H_n^(1)(kR). The original far-field multiplier is

    (B_R f)_n = -4 i (-i)^n f_n / H_n^(1)(kR).

The outgoing DtN multiplier is k H_n'(kR)/H_n(kR), with imaginary part
2/[pi R |H_n(kR)|^2]. Consequently

    Im integral_Sigma conj(f) Lambda_Sigma f ds
      = (1/(8 pi)) ||B_Sigma f||^2_{L2(S1)}.

All integers n occur. There is no 3D constant, finite-output replacement,
division by an interior eigenvalue, or loss of a resonant kernel.

At an exact second zero wall, with A = Omega \ closure(D), the mathematical
zero extensions obey

    W_D - W_Omega = 1_A U_D,
    (Delta+k^2)(1_A U_D) = q_D delta_Gamma - q_Omega delta_Sigma.

Equivalently S_Sigma q_Omega - S_Gamma q_D = 1_A U_D. The body field in A
is nonzero. Equal far fields do not set it to zero. For a nonhomogeneous test
phi, the source difference is integral_A U_D (Delta+k^2)phi.

## 3. Personal nonlinear counterattack selected

I am developing an exact shell spectral reduction with its volume metric
terms retained, rather than another 2/6 linear certificate. At a hypothetical
strictly nested same-data pair, the two real parts of U_D on A are linearly
independent Dirichlet eigenfunctions at k^2: a constant-phase relation in A
would continue through the actual connected exterior and contradict the
unit plane at infinity. Thus dim_R ker(-Delta_A-k^2) >= 2.

For a real C^1-small diffeomorphism Theta = id+V of the whole shell, set

    J = det(I+DV),  A_V = J (I+DV)^(-1)(I+DV)^(-T).

The exact pulled-back equation is a_0(w,z)+E_V(w,z)=0, where

    E_V(w,z) = integral_A [(A_V-I) grad w . grad z
                          - k^2 (J-1) w z].

No term in this volume equation is declared zero because the physical
Helmholtz operator had constant coefficients before pullback. The planned
finite-dimensional Schur complement keeps the ENTIRE resonant kernel and
the inverse only on its orthogonal complement. In particular a double shell
eigenvalue requires a full symmetric 2 by 2 reduced matrix to vanish, not
merely one determinant or one scalar phase equation.

This is presently new author work. Its precise remainder estimate and the
separate full outer Cauchy matching condition will be derived in the main
targeted challenge. Spectral multiplicity by itself is not physical closure.

## 4. Reading and scope boundary at first freeze

The full supplied C001 and C002 have been read, including C002's correction
of the missing plus sign in C001 (6.12), the actual b/q distinction, and the
nonlinear failure of its very small disk trial. The normalized interface
identities above have been reconstructed directly; I have not rerun or
adopted its full small-radius numerical constants as new certification.
R014 REPORT/REVIEW_SCOPE/PROOF_INVENTORY and supplied R013 MAIN002 were read;
only R013 section 9's interface is carrying and was independently rederived.
The finite-fiber proof is not rerun or promoted. R001 FULL_SOURCE and ERRATA
were read; the outgoing flux constant above was recalculated directly.
MAIN005 has not been used. P005/P006 do not accept MAIN005's additions.

## 5. First open arrow and useful next attack

First open arrow: an exact all-mode spectral reduction and actual outer
Cauchy matching must be closed simultaneously for a legal non-diagonal
geometry, or shown incompatible. A linear range equation or a double
Dirichlet eigenvalue alone does not do this.

Next attack: derive the Schur complement and an explicit same-space bound
for its nonlinear remainder, then recover the real two-phase boundary
constraints from its linear term and test them against translations and
sign-definite shell motions. No whole-problem verifier is applicable.

U/B/N: not established. P: no complete general original branch established.
D: exact standard interface reconstruction, with nonlinear author work in
progress. General N2/X2/X0/M remain open. No terminal claim is promoted.
