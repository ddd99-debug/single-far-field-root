# Independent audit of the M02 finite certificate

Run: `20260910T130925Z_e83e41a12cd7`.

RH_MODE=AUDIT_RH. History used: the supplied current packet, its exact
current-run `prompt.md`, repository instructions, and fresh verifier outputs.
Requested mathematical role: gpt-6-astra / ultra; effective backend identity
is UNVERIFIED. No prior mathematical verdict, other lane result, package
installation, frozen author-file mutation, or canonical-state edit was used.

## Finding

All finite mathematical certificate values reproduce exactly with the
supplied unmodified code. Its source binding does not reproduce: the raw
certificate names a different SHA-256 than the source provided in this packet.
This is a provenance gap, not an interval-arithmetic counterexample.

The source fence extracted from the current prompt, excluding Markdown fences,
is 8,853 bytes with CRLF line endings and SHA-256
`9045a7f46bc231b3d5a378ec3c34a8457788754dc9a4d4c470a69781a09994a8`.
The supplied certificate claims
`6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94`.
The LF form is 8,666 bytes with SHA-256
`e8cbf5846641ff2e9f36102abc7026654be57519cb51b7802bb7ccdc406ee3b9`.
Neither convention, with zero through three terminal newline removals, has
the claimed digest. These variants were considered only to diagnose ordinary
Markdown newline serialization. The executable actually run was the exact
raw extracted fence, including all supplied terminal newlines. No source
operation or comment was edited to search for a matching digest.

The exact extracted source was run once in the new verifier-owned tree with
argument `02`. Exit status was zero, stderr was empty. The full fresh JSON was
compared recursively against the full raw supplied JSON, preserving numeric
versus string types, dictionary key sets, array lengths and order. There were
1,311 scalar leaves: 1,310 matched exactly and the sole differing leaf was
`$.source_sha256`. Every root interval and endpoint-function interval, every
LU pivot and multiplier, every inverse row bound, every rational, every
integer-as-string and every other certificate value matched. Python metadata
also matched exactly:

`3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]`.

## Fixed-integer arithmetic

1. Every represented real interval is `[lo/Q,hi/Q]` with `Q=10**110`.
   `Fraction` input conversion uses integer floor and integer ceiling. Integer
   addition and negation are exact. No binary floating-point or Decimal
   operation is present in the certificate.
2. The four-corner product bounds contain the product of any two points in
   the input intervals; dividing endpoint products by Q with floor/ceiling
   rounds outward. Reusing an interval as both operands is an overestimate,
   still an enclosure. In particular `v.r*v.r` can have a negative lower
   bound if the interval straddles zero, but cannot exclude the true square.
3. Real division rejects any interval containing zero. For a positive
   denominator interval, corner extrema and outward integer division enclose
   the quotient. A negative denominator is reduced to the positive case by
   exact negation of numerator and denominator. `ceildiv(a,b)=-((-a)//b)`
   is ceiling for b positive; all actual uses satisfy that sign condition.
4. Complex rectangles use exact algebra for multiplication and conjugation.
   Division encloses `(z*conj(w))/(Re(w)^2+Im(w)^2)` and first requires a
   strictly positive lower endpoint for the denominator. Thus each division
   that completes proves the exact divisor nonzero.
5. `mag()` returns the exact upper bound `max(abs(lo),abs(hi))/Q`; it is used
   as an upper bound, not as an enclosure of every possible absolute value.
   `norm1()` therefore supplies a valid coefficient-l1 upper bound. Real
   products of positive bounds remain outward enclosures.
6. No mutable alias changes a previously computed interval: arithmetic
   creates new objects. Chained assignments in the Taylor evaluators are safe.

## Elementary-function and root enclosures

The sine evaluator retains powers through r^361/361!, and cosine through
r^360/360!. The next sine term has magnitude at most
`|st|*64/(362*363)` and the next cosine term at most
`|ct|*64/(361*362)` for |r|<=8. All later absolute ratios are smaller than
1/2. Multiplying these next-term upper bounds by two and adding the symmetric
interval encloses the entire omitted tail. Rounding during both sums and
remainder evaluation remains outward.

For degree l, the regular spherical-Bessel Taylor term ratio is
`-r^2/[2m(2l+2m+1)]`. `lead` is r^l/(2l+1)!!, by induction from lead=1 at
l=0 and multiplication by r/(2l+1). The retained indices are m=0,...,180.
The first omitted absolute ratio is bounded by
`64/[362(2l+363)]`, exactly the denominator used in the remainder. Its later
ratios decrease and are below 1/2. This proves the code's regular-function
enclosures directly from the supplied normalization.

The irregular spherical-Bessel functions use y0 and y1 as defined in the
packet and their exact recurrence. Interval dependence can widen these
enclosures; it cannot invalidate them.

Each root prefix has 70 fractional digits. The certificate tests the exact
two rational endpoints, with a right endpoint 10^-70 above its left endpoint.
The first root function enclosure is strictly positive then negative; the
second is strictly negative then positive. The intervals lie on the stated
tangent branches. For a direct first-two-root argument let
f(r)=sin(r)-r cos(r), so f'(r)=r sin(r). It is positive on (0,pi), since
f(0)=0 and its derivative is positive there. It then decreases strictly on
(pi,2pi), going from pi to -2pi and crossing once in (pi,3pi/2). It increases
strictly on (2pi,3pi), crossing once in (2pi,5pi/2). These sign and monotonicity
facts exclude an earlier or intervening positive root. The interval roots
are therefore precisely a and b. Setting j1(a)=j1(b)=0 uses their defining
equation and is legitimate, rather than discarding interval uncertainty.

## Matrix and norm correspondence

For argument `02`, order=0, start=2, and the code's kap[j] is exactly
j(j-1)/(2(2j+1)). Its q, delta, d, p and t definitions coincide with the
current M02 equations. In particular

`Im(q_j)=(y_j(b)j_j(a)-j_j(b)y_j(a))/(j_j(a)^2+y_j(a)^2)`.

Thus the directly computed delta is q_j-conj(q_j), including its sign.
Computing p and t for j=0,...,131 actually divides by every d_j in this
range; the complex positive-denominator check certifies them nonzero. The
q computation also checks every h_j(a) divisor for j=0,...,133.

The two lists `2,4,...,128` and `3,5,...,129` are exactly the two parity
principal blocks on degrees 2 through 129. Their diagonal entries are
1-t[n-2]+p[n], lower entries -p[n-2], and upper entries t[n]. Deleting the
last upper entry is the principal-block operation, not a terminal condition
for the later infinite argument.

The tridiagonal LU recurrence computes interval enclosures of the exact
successive Schur pivots. A reciprocal is actually evaluated for every pivot,
including the final one. Therefore no exact pivot is zero and the finite
principal matrix is nonsingular.

For a right side bounded by one in the sup coefficient-l1 norm, forward
substitution obeys Y_0=1 and Y_i<=1+|m_i|_1 Y_(i-1). Back substitution obeys
X_i<=|1/v_i|_1 (Y_i+|U_i|_1 X_(i+1)). The complex coefficient-l1 norm is
submultiplicative, so these are valid bounds even though they need not equal
the true operator norm. Every bound is evaluated outward. The largest
stored numerator divided by Q is strictly less than 13, as tested exactly,
and therefore also less than the conservative bound 10^6.

## Rational tail checks and analytic boundary

The code constructs E128=2*8^257/(255!!257!!) as a Fraction and checks
10^5 E128<10^-100 by exact rational comparison. It also checks the stated
rational margins 64/130+81/512<2/3, 18/25<3/4, and
64/(257*259)<1/1000. These are finite rational comparisons, not sampled
statements about every degree.

The all-degree facts are separate analytic arguments: positivity of the
finite Hankel modulus-square polynomial supplies the upper/lower Hankel
bounds; the regular series supplies the j bound. For j>=128 they give
|q_(j+2)/q_j|<(9/25)exp(2/3)<18/25 and hence |d_j|>|q_j|/4. The estimate
|delta_j|/|q_j|<=4 E_j then implies |p_j|<=4j E_j and
|t_j|<=4(j+6)E_(j+2). The exact formula for E_(j+1)/E_j makes the tail
decrease uniformly. For n>=130, the coefficient modulus row sum of A-I is
bounded by 32(n+6)E_(n-2), hence by 64(n+6)E_(n-2) in coefficient-l1 norm.
This is at most 64*136 E128<10^5 E128. The head rows n=128,129 have only
the omitted upper couplings t128,t129. They obey the same larger bound.
The lower couplings from tail rows n=130,131 back to the head are already
included in the n>=130 row calculation. Thus neither joining direction is
omitted. The finite certificate alone would not establish this paragraph.

These analytic estimates combine with the finite bound to give
||A0^-1(A-A0)||<10^-94<1. The convergent geometric operator series supplies
the inverse on bounded sequences. The forcing estimates and reconstruction
at infinity, whole-wall identities, smooth convergence and polar factors
remain mathematical obligations beyond the executable; no executable exit
status is used as their proof.

## Reproduction and retained artifacts

Use only the installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/20260910T130925Z_e83e41a12cd7/certificate_audit/extract_artifacts.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/20260910T130925Z_e83e41a12cd7/certificate_audit/verifier_root/results/relay001/continuation_016_tail_attack/certify_blocks.py 02
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/20260910T130925Z_e83e41a12cd7/certificate_audit/compare_certificates.py
```

The verifier tree preserves both required results and logs relative paths;
`parents[3]` resolves to this verifier-owned root, never the author root.
`extraction.json` records byte provenance; `comparison.json` includes every
matched scalar path and the one mismatch; stdout/stderr are retained.

Repair the provenance gap by supplying the original byte artifact whose hash
is 6b87f6a..., or by freezing the supplied source together with its actual
digest and a regenerated certificate. The fresh run here already provides
independent evidence for the finite inequalities with the supplied source.

This bounded audit does not decide QTAIL, QTAIL4, the nonlinear mismatch, or
either original fixed-plane inverse-obstacle alternative.
