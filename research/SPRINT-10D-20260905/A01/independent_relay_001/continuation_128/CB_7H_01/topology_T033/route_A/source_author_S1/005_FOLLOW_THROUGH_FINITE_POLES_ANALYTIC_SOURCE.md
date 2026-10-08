# 005. Substantive follow-through: all finite-pole quotients for analytic sources

Author derivation after M's follow-through steering. Files 001 and 002 are preserved without edits. No review or author agreement is inherited.

## Frozen steering received

M read 001/002 in full and asked for a bounded follow-through on the actual sphere growth/zero arrow, rather than exit by polishing the rational class. Common divisors are not constructed, finite-Sobolev L2 sources do not give the smooth actual residual, and no coprimality, solid continuation, radius scan, or finite-mode replacement is permitted. This file records the resulting stronger but still scoped deduction.

## Statement

Let D=B_R(0) and q be its actual complete response normal to the original coefficient-one p=exp(ik x_3), with z=kR>0. Let g be a zonal source whose full Legendre moments obey

    |G_l| <= C rho^l, for some 0<rho<1.                    (1)

Let a=N_D g be its complete normal. If Re(q a)=0 on the whole wall and the meromorphic quotient beta=a/(i q^*) has only finitely many poles, then g=0.

Thus a nonzero source satisfying (1) and the exact wall identity REQUIRES infinitely many actual poles of beta. Every such pole is a common complex zero of q and q^*, with its appropriate multiplicity. In particular finite common-zero sets suffice for zero-kernel rigidity in this source class; coprimality is not required.

Condition (1) includes zonal real-analytic densities, but does not include every smooth density. This is an all-mode result and allows an otherwise arbitrary transcendental quotient. It is not a theorem that the actual q has finitely many common zeros.

## Dependencies

The exact radial response, factorial estimates, and positive imaginary-ray sum from 001–003 are used, not their status labels. The required bounds and complex-analysis argument are repeated below. No external paper, verdict, or continuation through the material is used.

## Proof: actual source type deficit

For the complete normal series

    a(t)=sum_l (2l+1)(-i)^l Q_l G_l P_l(t),

the fixed-z bound |Q_l|<=C_z z^(l-1)/(2l-1)!! and

    |P_l(t)| <= (|t|+sqrt(1+|t|^2))^l

give, by summing the factorial series with (1),

    |a(t)| <= C (1+|t|)^2
       exp{(rho z/2)(|t|+sqrt(1+|t|^2))}.                 (2)

Consequently a has exponential type at most rho z, strictly below z. The complete original-plane normal has type at most z by the same calculation without rho.

On t=i tau, put R_l=i^(-l)P_l(i tau)>0 and b_l=k z^(l-1)/(2l-1)!!. From the exact fixed-order tail calculation,

    conjugate(Q_l)/b_l=1+O(1/l).

The positive comparison sum W=sum_l(2l+1)b_l R_l satisfies

    W >= (k/z)(2z tau+1)e^(z tau).

Discarding only a fixed initial polynomial contribution therefore gives

    |q^*(i tau)| >= c (1+tau)e^(z tau)                    (3)

for sufficiently large tau. This is a lower bound for the actual full q, not its leading harmonic alone.

Equations (2)–(3) imply beta(i tau) decays exponentially. The undivided wall identity gives beta^*=beta, hence beta(-i tau) has the same decay. If S clears the finitely many poles of beta, the entire function B=S beta still satisfies

    |B(i tau)| <= C exp(-delta |tau|), tau real,          (4)

for some delta>0; polynomial factors are absorbed by reducing delta. Possible zeros on the physical wall were never divided out in the wall identity.

## Proof: finite exponential type of the entire quotient

B=S a/(i q^*) is entire. Remove any common zero power at t=0 so the denominator C has C(0)!=0, and write B=A/C. Numerator and denominator have finite exponential type, by (2) and the analogous q bound. For circle means,

    mean log^+|B|
      <= mean log^+|A|+mean log^+|C|-mean log|C|
      <= O(r)-log|C(0)|.

The final inequality is the subharmonic mean-value inequality. The Poisson bound on a disc of radius 2r gives log max_{|t|=r}|B(t)|=O(r). Thus B has finite exponential type. This step does NOT incorrectly identify that type as zero.

## Elementary lemma: a finite-type entire function cannot have (4)

Suppose B is entire, |B(t)|<=C exp(T|t|), and (4) holds. Fix T'>T. B is bounded on the imaginary axis. In each right quadrant the function B(t)exp(-T't) is bounded on the two boundary rays and has growth exp(O(|t|)). The quadrant maximum principle gives

    |B(x+iy)| <= C_{T'} exp(T' x), x>=0.                 (5)

For completeness that version of the principle follows by multiplying by

    exp[-epsilon exp(-ip pi/4) t^p], 1<p<2,

in the upper right quadrant, using the analytic branch there. The real part of exp(-ip pi/4)t^p is positive throughout the closed quadrant away from the origin, so its r^p growth dominates the possible exp(O(r)) growth on large arcs. Apply the maximum principle and let epsilon decrease to zero. The lower quadrant is reflected. This supplies (5) without a quoted Paley–Wiener theorem.

Define

    psi(x)=(1/(2pi i)) integral_{iR} B(t)/(t+1)^2 exp(-x t) dt.

Equation (4) makes psi holomorphic for |Im x|<delta. For real x, shift the contour to Re t=L>0. There are no poles in this half-plane. Horizontal integrals vanish, by (5) and the quadratic denominator. The shifted integral is bounded by

    C exp[-(x-T')L]/(L+1).

Hence psi(x)=0 for every real x>T'. Holomorphic uniqueness gives psi identically zero throughout its strip. Uniqueness of the ordinary Fourier transform of the integrable function B(i tau)/(1+i tau)^2 then gives B(i tau)=0 and thus B=0. Fourier uniqueness here can equally be checked by Gaussian convolution and its approximate identity, so it supplies no unexamined scattering premise.

Applying the lemma to (4) gives beta=a=0. Since every Q_l is nonzero, all G_l vanish. This proves the statement.

## Precise scope of the progress

This excludes all finite-pole transcendental quotients for the exponentially decaying angular-source class (1), not merely rational quotients. It does not establish the absence of infinite common factors for the actual q. For merely smooth nonanalytic sources, 003 gives superalgebraic decay rather than (4), and a finite-type entire function can have that weaker decay without vanishing.

A density coming from an actual two-obstacle residual must independently satisfy its own exact source formula. This author has not identified such a density or promoted this conditional analytic-source obstruction to a two-obstacle result. The result is potentially relevant to an analytic residual density, but that application and the common-zero condition both require their own proof.

## First open arrow

The actual sphere q and q^* must still be analyzed to exclude or construct the infinite common-zero divisor required by a nonzero analytic-source solution; no finiteness, coprimality, or canonical-product cancellation estimate is available here. For the larger smooth-source class, a finite-pole positive-type quotient also remains to be tested against the exact coefficient range.

## Reproducibility

All estimates hold for arbitrary fixed z>0. The proof uses the complete harmonic response and elementary complex analysis. No radius selection, numerical scan, exterior/solid continuation, literature request, or service call occurred.
