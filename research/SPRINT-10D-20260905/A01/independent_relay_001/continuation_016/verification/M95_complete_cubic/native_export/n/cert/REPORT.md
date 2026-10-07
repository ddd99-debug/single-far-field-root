# Independent audit of the four M95 block certificates

Run: `20260910T124101Z_41af890810ad`.

RH_MODE: `AUDIT_RH`. Allowed visibility: only the current submitted `prompt.md`, local agent/skill instructions, and this audit's outputs. Configured mathematical role: gpt-6-astra / ultra; effective backend identity remains UNVERIFIED. No author workspace, other run, external author log, control state, branch, installation, or publication was accessed or changed.

This report verifies the exact computational premises for blocks 02, 13, 24 and 35. It does not adjudicate the whole submitted proof or the original inverse problem. No critical error or gap was found in this bounded certificate task.

## Statement and hypotheses checked

Let a and b be the first two positive zeros of j1, with j_l, y_l and h_l=j_l+i y_l defined by the submitted radial series and recurrences. Set q_j=h_j(b)/h_j(a), delta_j=q_j-conjugate(q_j), and d_j=conjugate(q_(j+2))-conjugate(q_j). For m in {0,1,2,3}, use the submitted kappa, p and t coefficients, and restrict matrix (Am) to degrees m+2 through 129, retaining both parities. The finite claims are:

1. d_j is nonzero for every integer j from 0 through 131.
2. Each finite principal matrix is invertible in the supremum norm of the complex coefficient l1 norm, with inverse bound strictly below 13, 523/125, 7/4 and 1173/1000, respectively.
3. The supplied root brackets isolate the designated first two roots.
4. The exact rational 10^5 E128 is less than 10^-100.

The relation of this rational to an infinite operator uses the analytic estimates in PROOF Lemmas 1 and 2. Those estimates were checked here insofar as they justify the claimed tail constants; the root auditor retains responsibility for the full analytic reconstruction and downstream claims.

## Source integrity and execution

The entire accompanying `certify_blocks.py` was read before execution. Its content was extracted from the CODE attachment, without parsing the mathematical proof into statements by utility code. Markdown transport uses CRLF while the source uses LF; endpoint newline variants were accepted only upon matching the supplied digest. The saved executable is exactly 8,671 bytes, with SHA256:

`a2be3d3d92ab4ca24a957beed23229958e3d090ffbd5db90b33a8f578d32d4ae`.

The four compact submitted certificates were also recovered with their claimed exact byte lengths and compact hashes. `extraction_receipt.json` records the packet digest, byte positions, output paths, sizes and hashes. No failed newline-wrapper candidate was executed. The source remained unchanged before and after every run.

The only interpreter used was the existing `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`. Source and output directories were recreated beneath `certificate_audit/root`, preserving the source's `parents[3]` routing:

```
root/results/relay001/continuation_016_quadratic_continue/certify_blocks.py
root/logs/relay001/continuation_016_quadratic_continue/
```

Four independent subprocesses ran with arguments 02, 13, 24 and 35. All returned zero; all stderr files are empty. Their complete stdout bytes, certificate JSON files, argument vectors, working directories, times and source hashes are retained. This execution result is used together with the code proof below, not as a substitute for it.

## Sequential code audit

### Rational representation and real interval operations

Every endpoint integer denotes that integer divided by Q=10^110. `Fraction` receives integers or decimal strings, never a binary float. Decimal root prefixes and their increments are therefore exact rationals. All kappa and sharp-bound inputs are also rational.

The constructor rounds a rational numerator times Q downward with integer floor division and upward with `ceildiv`. Negation swaps and negates endpoints; addition is exact. For multiplication, extrema of a bilinear product on two real intervals occur among the four endpoint products; flooring the smallest product/Q and ceiling the largest product/Q is inclusive for both signs. Integer floor division handles negative numerators correctly. `ceildiv(a,b)=-((-a)//b)` is valid for every positive denominator used here.

Real division rejects an interval containing zero. For a negative denominator interval, simultaneous negation of numerator and denominator reduces to the positive case. On a positive denominator rectangle all quotient extrema occur at endpoints; each quotient is independently rounded outward. General interval multiplication to form a square can produce a negative lower endpoint when the input straddles zero, but it still encloses the actual nonnegative square. This loses sharpness, not validity.

Nonnegative integral powers are built from inclusion-preserving products; the negative-power branch uses the already checked reciprocal. `mag` returns an exact endpoint magnitude upper bound. `widen` adds the symmetric interval determined by the upper endpoint of its majorant, so overestimation propagates safely.

### Complex operations and denominator positivity

Complex rectangles use componentwise addition and the exact Cartesian product formula for multiplication. Division encloses z*conjugate(w)/(Re(w)^2+Im(w)^2). The denominator's interval lower endpoint must be strictly positive. Thus cancellation, component dependency and a component crossing zero cannot silently justify a division.

The source uses this test for h_j(a) divisions, every d_j denominator, and every LU pivot, including the last pivot in each parity. Computing all p_j for j=0,...,131 already performs every d_j division even if its numerator happens to vanish. The t_j construction tests the same denominators again.

As a separate receipt, `supplemental_exact_checks.json` records the actual d_j rectangles and the outward squared-modulus intervals for all 132 d_j, each with a strictly positive lower endpoint. It also reconstructs the squared-modulus lower bound from all 506 saved pivot rectangles and verifies its strict positivity. No denominator is accepted merely because a sampled complex value looks nonzero.

### Sine, cosine and spherical Bessel remainders

The sine sum retains x^(2n+1)/(2n+1)! through n=180; cosine retains x^(2n)/(2n)! through n=180. For |x|<=8, the first omitted/last retained absolute ratios are at most 64/(362*363) for sine and 64/(361*362) for cosine. Every later ratio is smaller and below 1/2. Twice the first omitted absolute-term upper bound therefore bounds the complete remaining series. The interval operations already enclose every retained term.

For j_l the initial coefficient is x^l/(2l+1)!!, generated exactly by successive multiplication by x/(2l+1). The recurrence for the mth series term has factor -x^2/[2m(2l+2m+1)], matching the stated radial definition. After m=180, the first omitted/last retained ratio is at most 64/[362(2l+363)], again decreasing thereafter and less than 1/2. The source's factor-two widening is consequently a full tail bound. The y_l initial formulas and three-term recurrence are exact identities and are evaluated outward.

Setting j1=0 is legitimate only at the selected exact roots. That is the actual use here: the entire radial table encloses evaluation at an unknown but fixed root within each bracket, and its known exact j1 value can be intersected with {0}. The code does not claim that j1 vanishes at every real point of the bracket.

### Root existence and designation

Each printed left endpoint has 70 decimal places and each right endpoint is greater by 10^-70. The retained sine/cosine enclosures give strictly opposite signs of sin(x)-x*cos(x) at the two endpoints of each bracket. Continuity gives a root in each bracket.

The supplemental rational check independently encloses pi using the alternating arctangent series in the Machin identity pi=16 arctan(1/5)-4 arctan(1/239). The underlying rational tangent addition identity is also checked. It certifies that the entire first bracket lies in (pi,3pi/2) and the second in (2pi,5pi/2).

On each of these tangent branches, tan(x)-x has derivative tan(x)^2 and increases strictly from a negative value to positive infinity. It thus has exactly one zero. There is no positive zero on (0,pi/2), where tan(x)>x; the intervening branches with negative tangent contain none. Tangent poles and positive multiples of pi are not zeros of sin(x)-x*cos(x). These are therefore exactly the first two positive zeros of j1. This also justifies the exact j1 assignment above.

### Matrix coefficients, parity heads and LU norm

The computed q_j is the required complex quotient, and its delta formula is exactly

`2i*(y_j(b)*j_j(a)-j_j(b)*y_j(a))/(j_j(a)^2+y_j(a)^2)`.

The code's d_j is conjugate(q_(j+2))-conjugate(q_j). For the selected order m, kappa_j=(j-m)(j-m-1)/[2(m+1)(2j+1)], p_j=kappa_j delta_j/d_j and t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j. These formulas, including all signs, match PROOF (Am).

For each parity, the code uses lower entry -p_(n-2), diagonal 1-t_(n-2)+p_n and upper entry t_n. `range(start+parity,130,2)` covers every principal-head degree m+2,...,129 exactly once. Omitting the first lower and last upper entries is precisely principal restriction; it does not assert that the infinite couplings vanish.

Complex tridiagonal LU uses multiplier=lower/previous pivot and pivot=diagonal-multiplier*previous upper. Positive denominator checks prove that this elimination is well-defined and all pivots are nonzero. With |z|_1=|Re z|+|Im z|, multiplication is submultiplicative. A right-hand side of supremum |.|_1 norm at most one has forward solution bounded by Y_0=1, Y_i=1+|multiplier_i|_1 Y_(i-1), and backward solution bounded by X_i=|1/pivot_i|_1 (Y_i+|upper_i|_1 X_(i+1)). These are exactly the source recurrences. Their outward upper endpoints bound the inverse operator norm. Taking the maximum over both parity heads bounds the full finite principal inverse.

The exact inverse-bound numerators and strict rational comparisons are in `comparison_receipt.json`. Their approximate sizes are 12.9089596380, 4.1834445344, 1.7495263564 and 1.1720064894. These decimals are descriptive only; all accepted comparisons use the stored integers divided by Q.

### Positive Hankel formula and uniform tail constants

For z=r*h_l, its radial equation implies K'''+4(1-l(l+1)/r^2)K'+4l(l+1)K/r^3=0 for K=|z|^2. Formula (H) makes K a finite even polynomial in 1/r with constant term one. Substitution gives the submitted recurrence C_(v+1)=(2v+1)[l(l+1)-v(v+1)]C_v/[2(v+1)], proving the positive coefficient formula (HP) and C_l=((2l-1)!!)^2.

For the descending positive terms, their exact ratio is

`2v*r^2 / [(2v-1)(l-v+1)(l+v)]`.

This is at most `2*r^2/[(l+1)(l-v+1)]` because the needed numerator difference is (v-1)(l+2v)>=0. Summing the resulting factorial majorant gives the stated Hankel upper bound; retaining its top term gives the lower bound. The j_l series gives its bound by replacing subsequent odd denominators by 2l+3.

The root brackets imply a/b<3/5. The submitted bound on |q_(j+2)/q_j| follows from the Hankel bounds. For j>=128, its exponential argument is below 64/130+81/512<2/3. The exponential sum through degree three plus the fourth term divided by 1-2/15 is an exact upper bound below 2. Thus the ratio is less than 18/25<3/4, and |d_j|>|q_j|/4. Expanding delta_j and using the j_l/Hankel estimates gives |delta_j|/|q_j|<=4E_j; the exponential factor in each j_l/Hankel estimate is also below 2. The exact ratio E_(j+1)/E_j=64/[(2j+1)(2j+3)] is decreasing and less than 1/1000 starting at j=128.

For all four m, kappa_j<=j/4 in the relevant range. These estimates imply |p_j|<=4jE_j and |t_j|<=4(j+6)E_(j+2). The complex coefficient l1 norm is at most twice the modulus, so a tail row n>=130 of A-I is bounded by the submitted 64(n+6)E_(n-2). Its successive-degree ratio is at most (137/136)/1000<1; its largest coefficient is therefore 64*136=8704 times E128.

The two final head rows retain omitted upper couplings t128 and t129. Their l1 norms are at most 8*135*E128, a deliberately looser bound than available. The tail rows already include the lower couplings back to degrees 128 and 129. Thus both directions of head/tail coupling fit the common bound 10^5 E128. The exact rational is reconstructed with integer double factorials and satisfies the strict comparison to 10^-100. This is a uniform analytic tail argument, not extrapolation from the finite table. Combining it with the common finite inverse bound 10^6 yields the stated perturbation product below 10^-94, subject to the root auditor's wider infinite-operator proof review.

## Exhaustive certificate comparison

| Block | Exact leaf values compared | Parsed values identical | Fresh full JSON SHA256 |
|---|---:|---|---|
| 02 | 1311 | Yes | f3c295dde7d0ebf22154fee2e247705efb8d267ce5d3fac7cab6ce6ad79a8564 |
| 13 | 1301 | Yes | c70cd6ee8dc0d4eb3685efc57ebdacff1d118c0b89099c274dbc8cc530fa8538 |
| 24 | 1291 | Yes | bd7c84a8071ac41e3e79d573bac9f96698315dd438657dce13ab9e21cbd0a0e3 |
| 35 | 1281 | Yes | 5c4b69dc867c61c8eb0a9f79b1e56643d20c3d27a4a2c45045b2e961045c0475 |

Every key, type, list length, scalar value and list entry was recursively compared. This includes root enclosures, signs, every pivot and multiplier endpoint, all inverse-row bounds, exact tail rational, scale, source hash, and scope. Interpreter metadata was separately classified but also matched exactly: Python 3.12.14, MSC v.1944, AMD64. Compact submitted files contain one CRLF; fresh pretty files use CRLF throughout. The fresh full file sizes and hashes additionally match the original full certificates' supplied bindings. Equality is not merely a selective comparison of a few headline bounds.

## Historical supplied linear dependency

At the root auditor's request, the complete accompanying `certify_linear.py` and `06_linear_certificate.json` were read from the same packet. The 8,082-byte source matches SHA256 `cf7b7c7916e1dafd6f2ce98f1df48f251573b750fd49a5b84f49c23362bfbcd5`; the compact certificate matches its supplied SHA256 `1a4cb7e5714f98cd96cc0eb6f45f934972af078f1318b9d166493eda0df2e9fb`.

All non-main functions and classes have identical syntax trees in the two sources. Manual inspection of main confirms that the current m=0 setting gives exactly the historical kappa, start degree, matrix, parity LU, norm recurrences and tail checks. The current source additionally selects four modes, suppresses bytecode, records its hash and mode, checks the sharper bound, and changes output routing/scope text. None changes the m=0 arithmetic.

Every shared certificate field agrees, including all LU arrays, inverse numerator, roots, tail rational and interpreter metadata, except the descriptive `scope` string. The current-only keys are `block`, `source_sha256`, and `sharper_inverse_bound_rational`. The historical source was not rerun or used as an acceptance premise. The observed exact agreement is documented in `historical_linear_receipt.json` and the source differences in `historical_to_current_code.diff`.

## Dependencies, findings and limits

This bounded audit imports no external-paper theorem. The required sequential-check, reference-check and report-synthesis skills were read in that order; reference retrieval was unnecessary for this code/finite-bound task because the relevant formula derivations are supplied locally and checked above. No absence of tool evidence was classified as falsity.

Critical errors: none. Gaps: none within the stated certificate-audit boundary. First unsupported or false line in that boundary: none detected. The certificates do not decide QTAIL, QTAIL4, nonlinear integration, inward extension of merely rapid traces, an exact obstacle pair, or the original fixed-incidence inverse problem. This report supplies no global verification verdict.

## Reproduction

From the verification workspace, use only the existing interpreter to run, in order:

```
results/20260910T124101Z_41af890810ad/certificate_audit/extract_attachments.py
results/20260910T124101Z_41af890810ad/certificate_audit/reproduce.py
results/20260910T124101Z_41af890810ad/certificate_audit/audit_supplement.py
results/20260910T124101Z_41af890810ad/certificate_audit/check_historical_linear.py
```

Pass each path as a script argument to the interpreter. These scripts use only the standard library. The first recreates the exact sources and submitted compact certificates; the second runs the four unchanged certificate programs and compares all values; the third records denominator/pivot and rational analytic checks; the fourth checks the historical dependency without executing it. All resulting files stay under this audit directory.
