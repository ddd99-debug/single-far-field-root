# R014 R — first independently developed challenge report

Verdict: **CHECKPOINT**.

This is R's first substantial author/participating report, developed before receipt of P/C first drafts. It is not a final independent audit of those authors, and it does not stop the round.

RH_MODE=RETHLAS_ONLY; MODE=TERMINAL_DUAL_TRACK. Allowed history: supplied targeted references only. Original fixed \(k,d\) and coefficient-one plane retained. Requested Astra/ultra policy; backend UNKNOWN.

## Main finding

The proposed derivative \(DT[h,g]=W_h|_\Sigma+gb\) is correct in the specified smooth normal-graph chart, with the **actual** outgoing \(W_h|_\Gamma=-hq_D\). The phase equation is equivalent to the full linear equation only where \(b\ne0\); critical points require smooth real divisibility, not division by zero.

For the complex outgoing trace map \(E\), the exact actual adjoint is
\[
 E^*(b-\Lambda_{\rm in}T)=q_D.
\]
Therefore \(\phi_0=i(b-\Lambda_{\rm in}T)\) annihilates all real inner-shape responses, while
\[
 \Re(T,\phi_0)=-\|F_D-F_\Sigma\|^2/(8\pi).
\]
If the trial wall is fixed and \(T\ne0\), an exact real Euler correction \(W_h|_\Sigma=-T\) is impossible. With both walls moving, the necessary cost is instead
\[
 \int_\Sigma g\,\Im[b\overline{\Lambda_{\rm in}T}]
       =-\|F_D-F_\Sigma\|^2/(8\pi).
\]
This scalar condition is not a general joint-motion obstruction or an inverse theorem.

## What is already forced

Every complete annular Dirichlet-kernel moment of \(T\) vanishes by Green's identity. The total current flux vanishes too. A proof cannot reuse those as newly violated source conditions. At a true zero wall the mean phase cokernel is forced; off the root its derivative has a \(T\)-dependent term.

## Physical calibrations

* The exact original disk field includes every integer Hankel mode. For any proposed second concentric radius \(R>a\), each order \(n>kR\) is ruled out by a positive radial energy identity. The complete radius Newton equation also fails in its high tail.
* The actual circle residual has a smooth **complex** preimage through propagation, yet no real inner-shape preimage with the trial wall fixed. This distinguishes physical realness from mere smoothing.
* The full phase defect near \(R=a+\delta\) first appears as
  \(\delta^3(3a^2)^{-1}\partial_\theta\Im(\bar q q_\theta)\), and that coefficient is not identically zero. Its mean is zero; a small phase defect near the diagonal is not a second-wall certificate.
* A plane plus one core monopole has no whole Jordan zero wall. This is only a one-source exclusion.
* A fixed finite collection of remote planar disks contributes \(O(R^{-1/2})\) local illumination, unlike the order-one torus device in the supplied three-dimensional argument. The separated-disk topology is also not the original class.

Full derivations, assumptions, source locators, limitations and keep/drop tests are in [TARGETED_CHALLENGE_001.md](TARGETED_CHALLENGE_001.md).

## Status and first open arrow

U=not obtained; B=not obtained; N=not certified; P=no general original branch promotion; D=the scoped calculations above. General N2/X2/X0/M remain UNPROVED. R013 finite fibers and old R005/R007/R008/R010/R011 findings retain their original scope. R009/R012 failures remain failures; C023/C093/C095 are not planar acceptance.

The first open arrow is actual joint real correction with complete tails, nonlinear cost and positive non-diagonal geometry safety. No whole-proof verifier was called. The absent historical C095 inverse was not used and was not requested.
