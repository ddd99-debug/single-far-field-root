# A3 first actual-source calculation

AUTHOR_RESEARCH, J033-N, conditional on an actual stationary pair. No such
nonzero stationary pair is constructed or assumed unconditionally. Only the
assigned third_author directory is written. Requested gpt-6-astra / ultra;
backend UNKNOWN; FAST_UNCONFIRMED. No descendants or model tests.

Fix the full actual B operators, q=q_B, f=U_A|Gamma_B, K=K_B,
c=k/(16pi^2), and use <v,w>=integral conjugate(v)w. Initially assume q
is nowhere zero, solely to make the following whole-wall controls smooth.
Define the ANTILINEAR involution Rf=(q/conjugate(q))conjugate(f) and

    s=Re(f/q), t=Im(f/q), z=q s=(f+Rf)/2.

Both s and t are actual admissible real wall velocities. The complete
source identity a_B=K conjugate(f)/c and stationarity give

    Re <f,K(q s)>=Re <f,K(q t)>=0.

Because qt=(f-Rf)/(2i), these TWO equations, with no omitted imaginary
part, give the exact complex cancellation

    <f,K Rf>=-<f,K f>=-c||F||^2.                    (1)

Consequently

    ||T_B(Rf)||^2-||F||^2=4||T_B(q s)||^2 >=0.     (2)

There is no contradiction in (1) from positivity of K: the phase-reflected
trace has exactly the radiation norm needed for this cancellation. Strict
inequality in (2) holds if s is not identically zero, by full exterior
Dirichlet far-field injectivity. If s=0, then Rf=-f and (1) holds with
equality. This is a necessary identity at stationarity, not evidence that
the actual hypothetical stationary pair exists.

The full Hessian to be tested still contains

    H(0,s)=||T_B(qs)||^2
          -(2/c)Re integral (K conjugate(f))s Lambda_B(qs).

Equation (1) does NOT give a sign for the second term. The actual A
identity Qq_B=q_A and conjugate-source defect must be included before
claiming anything about a coupled negative direction. That is the next
substitution, together with the possible equality case s=0 and normal-zero
extensions. No Schur criterion, K contraction, shell nonresonance, or
stationarity-preserving generic perturbation is assumed.

Input exposure: full TASK, SESSION_BINDING (at T033 root, not input_binding),
MECHANISM_COMPARISON_090MIN, A2 DERIVATION, A004, M phase-cycle note,
T032 candidate002 statement/proof/dependencies, B005, M010 and M006.
D012 and D2_007 read as context only; their array results are not premises.
Initial batched A2 display was truncated; A2 was reread alone in full.
The initially attempted input_binding/SESSION_BINDING.json did not exist;
the actual T033/SESSION_BINDING.json was then read in full.

This checkpoint makes no independent-review or service-acceptance claim.
