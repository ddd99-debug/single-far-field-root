# Exact candidate audit, round 10

Status at freezing: PREPARED, NOT_SUBMITTED. This is an author audit,
not native verification or a fresh nonauthor reconstruction.

The round9 statement, proof and payload were copied byte for byte. No
mathematical change, scope expansion, deletion or repair has been made.
The original round9 files are untouched. The only consumed native
predecessor is 9186596065d1c965, whose complete statement and proof were
retrieved in this round and saved as PREDECESSOR_READBACK.json.
Targeted fact_search found no accepted complete-formal/Gevrey theorem
duplicating this candidate. Recent verification and dead-end findings
were checked. C075/C076 algebra is background, not claimed as new.

## Exact candidate hashes

- STATEMENT.md: a931dff247bef91d120a0e272d07d04ff5112c08c2c13d15c25c0b6d6a60159f
- PROOF.md: cf9218805fe8222ea81e611a7e070d06be6ed4acadfd80de1033245f1cab800c
- CANDIDATE.json: eb2d0b63daa77ed3f77111c8ca607e177fdda6b0cde0665fc5f0533126fdb750

## Scope and all kernels

The two walls are the EXACT polynomial graphs printed in the statement.
The leading degree is n in 3N, mu(n) is an integer, and the strict
derivative inequality mu'(x)>=r/3+delta holds for ALL x>=n. These
conditions have not been weakened. In particular the earlier diagnostic
n=3,b=3/80,r=1 is not covered.

At l=n+3j, the complete residual at l+3 uses only V through l+1.
V_(l+2), although affected by A_l, cannot enter that residual. The
variation in the residual is exactly K_l T_l A_l, with nonzero K_l.
The harmonic convention is the pure-monomial-free inverse I_d in z,w;
thus the seed parameter is unambiguous. Both complex Fourier phases
are retained in the complete coefficientwise seed product.

For p wall displacements containing a fifth factors, the degree cost is
3p+a and the angular shift is at most ar. At residual degree 3j+3,
the shift count is j+1-p-ceil(a/3)+a<=j for all 0<=a<=p. This includes
arbitrarily many displacement factors. Both actual periodic zero modes
are outside the forcing cone; their forcing vanishes BEFORE choosing
zero amplitudes in a normalized seed. The unrestricted solution space
restores both parameters at every admissible later degree.

## Constants and the complete majorant

In the coefficient l1 norm, ray evaluation, multiplication by X and
the norms of H_d,C_d are at most one. The inverse I_d has norm at most
1/[4(d-1)]. The wall majorant uses the full binomial identity
sum_h binom(a,h)binom(c,p-h)=binom(a+c,p), not just a linearized wall.
Centered angular weights cost exp(tau r) per fifth factor. Theta
derivatives are bounded on the actual cone by M_q<=C(q+1)^2; there is
no analytic-width loss hidden in this finite-frequency step.

The multiplier gap and K_l give

  2 |K_l|^(-1)/(3 kappa^2 delta j mu(l))
  <=16/(kappa^3 zeta delta sqrt(b) j),

because mu(l)>=sqrt(b)(l+1), l>=3 and (l+2)/(3l)<=1.
Thus B_* in (P18) is independent of n and j.

For N=n+1, B=C_tau N^2, all wall sums in the induction are bounded
by exp(N(A+E)/B^3)-1. In (P23), the denominator uses (s-1)! and
h-1>=p. In the resonant residual, the p=1,a=0 wall term uses W_(n+s)
and p=1,a=1 uses V_(n+s-1), with their actual separate bounds. For
p>=2, h=3p+a obeys h-3>=p, and the remaining entire wall sum is at most

  sum_(p>=2) N^(p-2)(A+E)^p B^(4-3p)/p!
  <= C(A+E)^2/B^2

when N(A+E)/B^3<=1. No multiplicity is omitted. The h=2 residual PDE
term uses the sharper V_(n+s+1) estimate; this is why its cost is
N^2 B^(s-1)(s+1)!, rather than an uncontrolled later coefficient.
Division by j=s/3 leaves (s+1)/s<=4/3. Enlarging C_tau once closes
the induction, uniformly in the allowed n.

The resulting bound is on ORDINARY transverse coefficients and still
contains s!. The printed inverse radius belongs only to the factorially
divided series. No analytic convergence or actual-germ existence is
claimed. The unrestricted formal divergence example uses independent
seed parameters and is not a physical counterpair. The compact-space
consequence is conditional on infinitely many admissible degrees and
uses only assertion 5 of the declared native predecessor.

## Separation from the new synthesis work

The midrun TASK, MATH_REVIEW and X_PROPAGATION_REVIEW were read in full.
The operator and MAIN_10 notes were read as UNVERIFIED author-exposed
advice. Their fixed-order-shift whole-row estimate and full background
calculation are being reconstructed in round10_synthesis. They are not
added to this frozen submission. No external convergence theorem is
invoked, so external_refs stays empty.

The exact release marker was absent at the initial check. This worker
will not call fact_submit until the stage control file explicitly
allocates the turn; elapsed time is not release. No helper is used.
