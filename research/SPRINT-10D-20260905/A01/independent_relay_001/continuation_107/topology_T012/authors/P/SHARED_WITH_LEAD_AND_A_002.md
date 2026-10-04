# P shared checkpoint 002 — bounded whole-wall attempt completed

This supersedes the pending wording of shared001; it does not overwrite it. Same actual a=12,h1=4,h2=8 object, actual p, and all real full-wall controls. R=0/R!=0 remains UNDECIDED for this starting pair. No P1/P2/new D or novelty is asserted.

## Tested mechanism

For ANY real smooth inner velocity rho, set H=T+K rho with K=-E M_a1. Choose the full outer real velocity by the pointwise regularized least-squares rule

 r_lambda=-Re(conj(b)H)/(|b|^2+lambda), lambda>0,
 e_lambda=H+b r_lambda=P_lambda H.

Here b=normal U2 on its WHOLE wall, not normal U1 there. The rule is globally smooth at b zeros and uses the exact field/source; lambda is a regularization parameter, not a new incident amplitude. No numerical optimization was run.

Regard complex functions as a real Hilbert space. Pointwise P_lambda fixes the direction perpendicular to b and multiplies the direction parallel to b by lambda/(|b|^2+lambda). Thus P_lambda is invertible for every fixed lambda>0, with

 ||P_lambda^-1||_(L2->L2) <= 1+||b||_infty^2/lambda.

The complete old source annihilator is
 psi=i(q-Lambda2* T), q=normal U1 on B.
Green identities give (psi,K rho)_R=0 and (psi,T)_R=-M, where
 M=Im int_B conj(T)Lambda2 T>0 IF AND ONLY IF R!=0.

Therefore, without truncating any mode and for all smooth REAL inner velocities,

 ||e_lambda||_L2(B) >= [lambda/(lambda+||b||_infty^2)] M/||psi||_L2(B) >0
 whenever R!=0.

The numerator and denominator are actual fields, not evaluated numerical constants. Exact full far-field Newton cancellation is impossible for this particular fixed-positive-lambda rule, since G2 is injective and DR+R=G2 e_lambda. This is an OLD_COROLLARY source-specific failure test, not a new obstruction to all full-wall control. A positive boundary-trace bound is NOT a quantitative lower bound for its far field through the compact G2 map.

## Zero-regularization and nonlinear gap

At lambda=0, exact cancellation requires the whole analytic/smooth phase equation Im(conj(b)(T+K rho))=0, and the STRONG divisibility condition -(T+K rho) in b C-infinity(B;R); pointwise zero tests at zeros of b do not imply smooth division. No real full-mode preimage or bounded rho/r has been found for THIS actual source.

As lambda decreases, the denominator bounds for C^(2,alpha) derivatives of r_lambda may diverge. The preceding lower bound tends to zero, so it does NOT exclude a bounded feasible zero-regularization sequence; such a sequence has not been proved. It also does not exclude a finite nonlinear root or a convergent regularized iterative scheme. No actual correction cost or quadratic remainder is small compared with the legal disjoint-collar and positive-gap margins.

The genuine researched boundary is therefore reached for this one bounded attempt. First open arrow remains: actual full source -> smooth real joint preimage WITH controlled nonlinear legal cost. No claim that the source is unreachable by unrestricted whole-wall changes.

The loop-local outer-support diagnostic is also confirmed: if r vanishes on an open subset of connected analytic B, exact Newton cancellation makes H analytic and zero on that patch, hence zero on all B, reducing to the old impossible inner-only correction when T!=0. This is a prior-derived diagnostic, not new D.

Requested model gpt-6-astra/ultra; backend UNKNOWN; no descendants; no reviewer/verifier requested. Parent retains join/close authority.

