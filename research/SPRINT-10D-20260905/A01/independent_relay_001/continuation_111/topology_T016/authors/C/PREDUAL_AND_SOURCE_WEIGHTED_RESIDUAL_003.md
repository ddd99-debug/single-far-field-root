# Exact real predual and source-weighted residual interface

AUTHOR calibration (M0), not carrying novelty. The current user specifically directed the support obstruction to remain a legality check. No ell2 adjoint is used. C110 B003 definitions and the fixed-Dstar C105 complete contraction are unchanged.

## 1. The actual predual, without identifying all of (l-infinity)* with l1

X=Y=l-infinity(N0;R) with supremum norm. Their Banach duals also contain non-sequence functionals, but every absolutely summable row a defines a functional a h=sum a_n h_n of norm EXACTLY ||a||_1. The upper bound is absolute summation; the bounded real sign sequence h_n=sign(a_n) attains it.

For any full matrix B with finite absolute row norm, right multiplication a->aB is bounded on l1:

    sum_j |sum_i a_i B_ij| <= sum_i |a_i| sum_j |B_ij|
                            <= ||a||_1 ||B||_(infinity->infinity).

The double sum is absolutely convergent. The actual banded T, original finite-block/identity P and K=I-P T all satisfy this property. The proved complete bounds are ||P||<5.623 and ||K||<q=.289. Hence for any row a in l1,

    a T^-1 = sum_{j>=0} a K^j P

converges in l1, has norm <8||a||_1, and pairs with every h in l-infinity as the actual inverse. Indeed finite partial sums times T equal a(I-K^(N+1)); the remainder tends to zero in l1. The full inverse is unique. Thus the needed exact adjoints are in the countably additive predual; no representation assertion about arbitrary elements of (l-infinity)* is needed.

For finite a, each partial sum is a finite legal dual trial. The error is a K^(N+1). For ell0 supported through8, the Nth partial sum has support at most31+9N. This explains why finite trials can approximate the actual adjoint although they cannot equal it. FIRST_RETURN_001's nonzero outer-band coefficient is retained in every direct residual.

## 2. Actual direct-N source binding

Use r_1=r(u,-i f), V_1=Dstar^-1 P_high r_1, L=P12 A,
R12=(r_1)_1, R22=(r_1)_2, ell0=R22 L_row1-R12 L_row2. Then

    N=R22 C12-R12 C22=ell0 T^-1 V_1

because the two raw low-source products cancel EXACTLY. For a finite trial psi,

    N=psi V_1+eta T^-1 V_1,  eta=ell0-psi T.

psi through11 generates eta through20; the later authorized recurrence trial psi through31 generates eta through40. All these coordinates enter its real l1 norm. Nothing licenses deleting those final outputs.

## 3. A possible source-weighted bound, with its unresolved input explicit

Let b=|P V_1| coordinatewise, using the actual signed P V_1 before taking absolute values, and Kabs=|I-P T| entrywise. The complete bound ||Kabs||<.289 implies that

    w=sum_{j>=0} Kabs^j b

is a finite bounded nonnegative sequence and |T^-1 V_1|<=w. Consequently

    |eta T^-1 V_1| <= sum_{l in supp eta} |eta_l| w_l.

This retains source weights and the locations of the dual residual. It does not use ||V_1||_infinity in place of the source. One can instead certify any bounded nonnegative supersolution w>=b+Kabs w; iterating the inequality proves the same bound. Such a supersolution or componentwise enclosure must actually be supplied before this is a numerical certificate. No such improved w is claimed in this file.

Equivalently an independent primal trial x gives

    N=ell0 x+psi(V_1-Tx)+eta T^-1(V_1-Tx).

The source-weighted version above can be applied to that actual residual as well. Both are standard exact identities; no M1 claim comes from writing them down.

The old G35 is an UPPER envelope, not an actual lower bound on the source or solution. Its size cannot refute a source-weighted method. In the new authorized A recurrence trial, the residual is small enough that the coarser legitimate bound 8||eta||_1 ||V_1||_infinity already fits. Therefore an improved weighted envelope is no longer a prerequisite for that candidate. Do not replace the successful actual residual estimate by an unrelated additional trial.

## Scope and reproducibility

Everything here follows by absolute summation, the complete original Neumann contraction and the exact source definitions. No free second incidence, finite physical wall or Hilbert-dual substitution is introduced. The new A certificate is checked separately in AUTHOR_C_AUDIT_OF_A_004.md; this calibration does not independently accept it. Exact verification/service: NOT_SUBMITTED.

Terminal verdict: CHECKPOINT.
