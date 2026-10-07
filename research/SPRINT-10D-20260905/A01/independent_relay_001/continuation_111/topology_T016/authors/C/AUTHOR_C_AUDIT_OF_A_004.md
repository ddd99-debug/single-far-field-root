# C111 C: hostile author audit of the actual signed-N trial

Role: AUTHOR, not independent reviewer. Requested gpt-6-astra/ultra, actual backend UNKNOWN. User explicitly authorized this exposure after A's candidate became available. No peer or verifier verdict is a mathematical premise. This report cannot count as one of the two fresh nonauthor reviews.

## Finding and exact audited bytes

No blocking mathematical gap was found in the scoped operator/arithmetic audit below. The exact frozen A recurrence candidate returns

    108.707909 < N(u) < 145.810426, 2/25 <= u <= 9/100,

using a complete real l1 dual residual and the OLD full infinite inverse bound. A byte-identical replay inside C's own output directory returned the same JSON, SHA256

    c339002d14754b02b2c878c070ed2180c48c1f3d0668b7e752822f8996025f7e.

The frozen inputs and replay are in audit_snapshot_003: trial_core_002.js, recurrence_trial_002.js, A_RETURN_FROZEN.json, RECURRENCE_TRIAL_002.json. C_CHECK.json records full-residual sums, all recorded 12 head pivot ranges, a separate whole-I interval check of the 20 recurrence denominators, and the finite source bound. It also records byte equality. The replay uses A's implementation: it is not a code-independent arithmetic certificate. The mathematical identities were reconstructed in this report rather than taken from A's self-check. No old 201-dimensional seed solve was run.

## 1. Correct source, row and phase

All coefficients are in the unnormalized Legendre basis. The imported a,b,alpha,beta,gamma are the original directed seed intervals; the mathematical constants remain the exact seed constants. The implementation uses

    H_l(r)=(-i)^(l+1) exp(ir) S_l(r)/r,
    S_l(r)=sum_{m=0}^l (l+m)!/[m!(l-m)!] (i/(2r))^m,
    E_l=(a/b)S_l(b)/S_l(a),

because b-a=2pi. It installs the EXACT real E0,E3 and f0=f3=0. Its plane load obeys

    exp(ia) f_l=(2l+1)(-1)^l Im(E_l) conjugate(S_l(a))/a.

This follows directly from Im(E_l)=-phi_l(b)/|H_l(a)|² and the Wronskian plane mismatch. Multiplication by cos(a)-i sin(a) recovers the ORIGINAL f, not a rotated substitute source. The 80-term sine/cosine enclosure has remainder <=1/80! since 0<a<1.

rhs defaults to g=-i f, explicitly (Im f,-Re f). Thus rhs(1,u)=R12 and rhs(2,u)=R22. The implemented row is

    ell(c,u)=R22 A[1,c]-R12 A[2,c].

Consequently the direct center targets precisely

    N=R22 C12-R12 C22=ell T^-1 V1,
    V1=Dstar^-1 P_high r(u,-i f).

The two raw R products cancel, without any appeal to det R or its sign. The original phase convention, gamma, and real control space are retained.

## 2. Matrix completeness and all band outputs

Ac implements the three u coefficients of the ACTUAL polynomial A. It includes v² beta M ei M in its constant coefficient, the two one-M imaginary terms in its linear coefficient, and the full beta M ei M quadratic coefficient. The intermediate j loop ranges from c-3 to c+3; skipping j>40 is harmless for the calls used here: physical rows are at most34, so M[r,j]=0 whenever j>37. No nonzero intermediate term is omitted.

The 32 supported dual rows are n=0,...,31, physical rows3,...,34. Their complete possible input columns reach n+9<=40. rhs for these rows needs plane degrees at most37; the core constructs degrees through40. Columns above40 of psi T vanish EXACTLY. The low target ell ends at8. All output coordinates0,...,40 therefore form the entire residual. This is consistent with, not an evasion of, FIRST_RETURN_001's nonzero last-band obstruction.

For n<32, the original Dstar_n is A[n+3,n](0), independently of the midpoint notation for the tail. The implementation's D[n] uses exactly this value. No tail denominator is used inside the finite trial. The infinite inverse and source estimates use the same full Dstar convention via the original rescaling proof.

## 3. Exact symbolic trial versus interval approximants

The mathematical trial is defined by exact Gaussian elimination of the 12-column head equations, followed by exact ascending equations for columns12,...,31, followed by two exact signed corrections. All entries in these equations are the exact functions of the actual constants and u. The decimal intervals and degree-eight Taylor models enclose that symbolic trial. They are NOT the trial's rounded midpoint coefficients.

Define Q on the finite 32 by32 row matrix to equal T except that entries T[n,c] with n>=12 and c<n are deleted in Q only. Q retains the entire head block and every ascending contribution. solveQ solves psi Q=row: the first12 columns involve only the first12 rows in Q, then column c determines psi_c by its nonzero T[c,c]. The deleted matrix B=T32-Q has exactly the lower entries enumerated by innerDefect.

Let psi0 Q=ell, r0=-psi0 B; psi1 Q=r0, r1=-psi1 B; psi2 Q=r1. Then the full interior residual of psi=psi0+psi1+psi2 is

    ell-psi T32=-psi2 B.

This is exactly the innerDefect(last) used in the code. It does not discard the lower band: its effect is retained algebraically and the final defect is paid. The nine exterior residual coefficients32,...,40 are separately evaluated using the total psi and complete T. The interior cancellation identity would be invalid for arbitrary rounded midpoint vectors. Any exported proof must retain this exact symbolic definition; if rounded vectors are substituted later, their full direct residual must be recomputed.

## 4. Interval arithmetic, Taylor division and pivots

All enclosure endpoints are integers scaled by10^110. floor and ceil handle signed numerators and denominators; products use all four endpoint products. Reciprocal division explicitly rejects zero-containing denominator intervals. All Number-valued algebra in M and integer loop indices is within exact integer range; physical arithmetic uses BigInt intervals. No floating scattering value enters the bounds.

For x=200(u-.085) in [-1,1], a TM encloses a polynomial through degree8 plus a symmetric remainder. Its range correctly treats even powers in [0,1] and odd powers in [-1,1]. Product terms above8 are put into the remainder, as are both polynomial-remainder products and the remainder-remainder product.

For division, let q be the polynomial from formal coefficient division by the denominator's nonzero constant coefficient. The code bounds the ENTIRE residual a-bq, including both prior remainders, and divides that residual by the proved nonzero full range of b. Thus

    a/b=q+(a-bq)/b

justifies the returned TM; this is not an unproved truncated quotient. Interval widening of the polynomial coefficients is retained in the residual computation. Gaussian elimination uses fixed row choices selected from interval magnitudes; all actual pivots over I remain nonzero in their logged ranges. Setting an eliminated entry to zero and a normalized pivot to one is justified by exact symbolic elimination, not by interval narrowing of unrelated numbers. The left-block pivots are independent of the right-hand side, so the same checked pivots apply to both correction passes.

C_CHECK.json additionally checks T[c,c](I) for EVERY recurrence c=12,...,31 by direct interval evaluation. Every range excludes zero. A successful TM division also enforces that condition, but the additional explicit recorded ranges remove any reliance on an implicit success flag.

## 5. Full source envelope and complete inverse error

For either actual phase source, the frozen radial proof bounds the original normalized tail by

    G_n=20000*70^n/(2n-1)!!, n>=32.

Its successive ratio is70/(2n+1), so the maximum over n>=32 is G35. The fixed-denominator conversion gives

    |D_n(u)/Dstar_n-1|<.055*10^-18=55*10^-21.

Thus the tail of V1 is bounded by (1+55*10^-21)G35. The finite coordinates0,...,31 are each explicitly bounded on uI; their maximum is below G35 in C_CHECK.json. This justifies the global source envelope used in the code. G35 is an upper envelope; no claim that the actual source is that large is made.

For eta=ell-psi T, the EXACT real dual norm is sum_{c=0}^{40}|eta_c|. Summing the magnitudes of the displayed enclosing intervals bounds it. Both recorded l1 sums match that complete sum. Then

    |N-psi V1| <= ||eta||_1 ||T^-1|| ||V1||_infinity
                < 8 ||eta||_1 (1+55*10^-21)G35.

The whole-I residual is <1.630328*10^-22 and the resulting error is <.029289. The signed center is in (108.737198,145.781137); the complete widened enclosure is the one at the start. Large but legitimate source envelopes do not invalidate a sufficiently small ACTUAL residual. The existing all-tail inverse supplies the entire field of high coefficients, not T32^-1.

## 6. Consequence and excluded promotions

If the exact frozen candidate survives the required independent reviews and service gate, its direct consequence is C_seed(u)!=0 throughout I. Every actual determinant zero is therefore rank one, including an existing finite odd-order sign-changing zero. No root is asserted simple. No quadratic projected coefficient is evaluated. It is a source-specific M1 candidate, not M2 or M3 and not an original-plane endpoint.

There is a useful phase-elimination consequence, derived explicitly in FULL_OPERATOR_PHYSICAL_COUNTERTEST.md: the nonzero projected phase direction has an actual uniform seed lower bound. This still leaves one scalar parameter equation and does not prove its derivative is nonzero at a positive-t zero.

First open arrow for a full transverse claim: establish a nonzero remaining scalar derivative with quantitative bounds at an ACTUAL positive zero, using the actual simple-root or signed nonlinear coefficient data rather than rank one alone. Fresh nonauthor review and service submission are lead-owned and remain separate from this author audit.

Terminal verdict: CHECKPOINT.
