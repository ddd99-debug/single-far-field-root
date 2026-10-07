# C002 — exact variable-test-phase correction on the actual whole wall

AUTHOR_RESEARCH / preparation, not a proposed terminal theorem. This calculation uses the same actual U_A=p+P_A[-p|boundary A]. No alternate geometry, incident field, source, inverse, numerical root or missing angular modes is introduced. A has not yet published its concrete object at this calculation's start; specialization is pending. The output is a full-surface source/normal compatibility test, not a replacement of complex matching by a scalar condition.

## 1. Hypotheses and orientation

Let A be a smooth bounded connected material with connected complete exterior. Let Sigma be the connected smooth boundary of a bounded material B, with closure(A) strictly inside B. The whole shell Omega=B\closure(A) is true A-fluid. U=U_A is smooth on its closure, solves (Delta+k^2)U=0 there, and U=0 on the ENTIRE inner wall. The outward shell normal equals nu_B on Sigma and -nu_A on the inner wall. U-p, not U, is outgoing.

Write Sigma as X(y)=y+h(y)nu_0(y) over a closed oriented reference Sigma_0, where nu_0 is its unit normal. Assume the graph is embedded with a valid tubular collar and alpha(y)=nu_0(y).nu_B(X(y))>0. These are additional chart hypotheses, not general CB assumptions. No passage through either solid is made.

Let eta(y)=rho(y)exp(-i psi(y)) be a smooth nonzero complex TEST multiplier. A global psi is unnecessary: a=d psi=-Im(eta^{-1}d eta) is a globally defined real one-form, even with nonzero periods. rho=|eta|>0. Assume the real-wall equation Re(eta U(X))=0 holds on the WHOLE graph. Put P=Im(eta U(X)), a_Sigma its transported tangential one-form, tau=nu_0-alpha nu_B, and

    D=Re[eta grad U(X).nu_0].

The task's sufficient real-wall construction may give D>=kappa>0. D is a directional derivative and is not the derivative in the new wall normal.

## 2. Tangential identity, including phase and amplitude

Set R=Re(eta grad U) on Sigma. Differentiate Re(eta U(X))=0 along a true tangent t. Since eta U=iP and d eta/eta=d log rho-i a,

    Re[(d eta/eta)(iP)]=P a(t).

Therefore

    R.t=-P a(t),                 R_tan=-P a_Sigma^sharp.       (C2.1)

The derivative of rho contributes only to the imaginary equation, so it cannot be silently substituted for the phase connection. Resolving nu_0=alpha nu_B+tau gives the exact normal conversion

    Re(eta partial_nuB U)=(D+P a_Sigma(tau))/alpha.              (C2.2)

This is the nonautomatic geometric term: a variable test phase on a sloping graph introduces P times its tangential phase gradient. Neither a favorable D nor a favorable old-sphere normal alone pays it.

## 3. Complete current identity with the actual source and both walls

For the actual field define j=Im(conjugate(U) grad U). Because k is real, div j=0 in true fluid. The full inner-wall flux is zero since U=0 there, including any critical normal points. On Sigma, conjugate(U)grad U=-iP eta grad U/rho^2, so

    j.nu_B=-P Re(eta partial_nuB U)/rho^2.

The divergence theorem with the correct shell orientations and (C2.2) now yields the exact whole-wall condition

    integral_Sigma [P D+P^2 a_Sigma(tau)]/(rho^2 alpha) dS=0.    (C2.3)

All surface Jacobians are retained; under pullback this has measure J_h(y)dS_0 with the ACTUAL graph Jacobian. There is no finite-mode truncation. This is a necessary condition for the actual real-component wall, not an equation sufficient for a complex zero wall.

If eta is constant, or tau=0, the quadratic correction vanishes. For arbitrary variable eta it generally remains. Treating both rotated components as homogeneous Helmholtz fields would be false, but the conserved current supplies (C2.3) without that substitution. No global phase lift was needed, so no vortex or topological period has been removed.

## 4. A quantitative conditional sign filter and its exact cost

Suppose additionally D>=kappa>0 and

    ||P||_Linf(Sigma) ||a_Sigma(tau)||_Linf(Sigma) < kappa.      (C2.4)

Then D+P a_Sigma(tau)>0 pointwise. If continuous P has one sign on the ENTIRE connected Sigma, (C2.3) implies P=0 identically: a continuous nonzero one-sign P is strictly nonzero on an open surface patch of positive measure and hence has a strict-sign integral. Critical zero points of U are not divided out.

Without (C2.4), D>0 alone does not establish the sign of the actual normal factor in (C2.3). This is a missing estimate, not a constructed physical counterexample or an impossibility theorem. A complete complex wall still requires P identically zero; sign changes and cancellations in (C2.3) leave that entire problem open.

The norms in (C2.4) concern the actual full source field and actual geometry. Smoothness, embeddedness, alpha's lower bound, rho's lower bound, D's lower bound, the complete P, and the phase-gradient/graph slope product must all be supplied. There is no uniform small-P stability assertion beyond this explicitly conditional inequality, and no nonlinear wall construction follows.

## 5. Scope, priors, first gap and reproduction

This is a C audit calculation supporting the shared real-wall setup; it does not expand M001's OLD ground-state lemma. Conservation of current and graph kinematics are standard interfaces. The exact variable-multiplier/actual-normal term is explicitly derived here; whole-corpus/world novelty UNKNOWN. No external paper or historical review verdict is a premise.

First unpaid application arrow: insert A's concrete actual field and complete graph, then establish its source-specific bounds or structure for P and a_Sigma(tau). At present neither a favorable residual nor the graph itself is asserted.

Reproduce by differentiating the full real-wall equation, decomposing the reference normal, and integrating the actual divergence-free current over the entire true-fluid shell with inner normal -nu_A. No computational certificate is used. Full original CB/SC remains unresolved; nonnested geometry is outside this shell statement and needs separate own-field bookkeeping.
