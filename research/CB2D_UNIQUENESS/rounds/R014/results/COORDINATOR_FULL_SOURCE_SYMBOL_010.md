# R014 coordinator 010 — a full-source principal-symbol test at the 2/6 trial

2026-10-20 UTC. New coordinator AUTHOR result, not independent acceptance.
This develops the actual two-field formulation after full reading of frozen
C002 and R002. It was not included in the 003 role dispatches. The initial
numerical observation is in coordinator_probe_010; the subsequent authored
contour certificate is in coordinator_certificate_012. These are not U/B/N.

## 1. Exact actual equation; no division by a normal

Normalize only coordinates to the original k=1,d=e1, amplitude-one plane.
Let a=2,b=6, rho=a/b=1/3 and L=log3. These are the two actual disk fields,
not independently chosen surface densities. For every integer n,

    q_r,n = −2i i^n/[πr H_n^(1)(r)],
    e_n = H_n^(1)(6)/H_n^(1)(2),
    E = diag(e_n),             P = diag(rho^|n|).

The exact full far-field Newton equation, pulled to the outer wall, is

    E(h q_2) − g q_6 = T,       h,g real,       T=U_2|r=6.       (1)

It uses q_6, not the nonroot bfield=∂rU_2(6). Since g is real, (1) implies

    A h = f,
    A=P^(-1) Im[M_(bar q6) E M_q2],
    f=P^(-1) Im[bar q6 T].                                    (2)

Here (2) is initially an equation on real functions; its natural complex
linear extension is

    A=(1/(2i)) P^(-1)
        [M_(bar q6) E M_q2 − M_q6 bar(E) M_(bar q2)].             (3)

The bar on E conjugates its even Fourier multipliers. All bars on q mean
the analytic extension of their pointwise real-circle conjugates. For these
disk data q_r,n=q_r,−n, so the latter extension has coefficients bar(q_r,n).
No conjugation of a nonreal argument is silently substituted.

This avoids division by q_6. If q_6 has real zeros, actual reconstruction of
g still requires the original complex equation and smooth real divisibility.
Thus (2) remains a necessary condition; it does not falsely solve those zeros.
The fixed plane coefficients and all Fourier orders remain in q and T.

## 2. A bounded order-zero operator and its actual two symbols

All q_r have factorial Fourier tails. In particular, for every finite L,
sum_j exp(L|j|)|q_r,j| is finite. For such a v the conjugated multiplier

    C_v=P^(-1) M_v P

is bounded on l², since its (n,m) entry is
rho^(|m|−|n|) v_(n−m), bounded in modulus by
exp(L|n−m|)|v_(n−m)|. This is a convolution bound for the COMPLETE operator.
The actual f in (2) belongs to l²: the disk T has factorial tails too.

Write E=P M_m. The fixed-positive-argument integer Hankel series give

    m_n=rho^(−|n|) e_n →1       as |n|→∞.                       (4)

Indeed H_n(r)=−i(n−1)!(2/r)^n/π times [1+O(1/n)] for fixed r,
with its real regular series smaller than every power relative to the
displayed term. The same defining series and nonzero real-axis Wronskian
used in C002 justify (4); no simultaneous large-radius limit is used.
Thus M_m−I and its conjugate are compact diagonal operators.

Let P_+ project onto n≥0 and P_- onto n<0. Directly from matrix entries,

    C_v = M_(v(theta−iL)) P_+ + M_(v(theta+iL)) P_- + compact.   (5)

For entries with n,m of the same sign, equality of the relevant entries is
exact. In opposite-sign blocks, the difference is Hilbert-Schmidt: each
Fourier difference j occurs at most |j| times and the squared sum is bounded
by a constant times sum_j |j| exp(2L|j|)|v_j|². This converges for our
factorial data. Commuting P_± past a smooth multiplication is likewise
Hilbert-Schmidt, by the same argument without the exponential.

Substituting (4)–(5) into (3) therefore gives the precise compact equivalence

    A = M_(a_+) P_+ + M_(a_-) P_- + compact,                    (6)

where

    a_+(theta) =
      [q6^sharp(theta−iL) q2(theta)
       −q6(theta−iL) q2^sharp(theta)]/(2i),
    a_-(theta)=conjugate(a_+(theta))       for real theta.      (7)

The symbol contains both FULL actual source sequences; it is not determined
by the first Taylor coefficients, a finite far-field projection, or a freely
chosen q. At a different trial it must be recomputed.

## 3. What a verified nonzero winding implies

If a_+ is nowhere zero and has winding w on the real circle, then the complex
extension of A is Fredholm with

    index A = −2w.                                            (8)

Here is the elementary operator argument. For
B=M_(a_+)P_++M_(a_-)P_-, the formal inverse with reciprocal symbols is a
two-sided parametrix modulo compact commutators. A bounded operator with
a two-sided compact-error parametrix has finite kernel/cokernel and closed
range: compactness excludes an orthonormal kernel sequence, and excludes a
unit sequence perpendicular to the kernel on which the operator tends to
zero; the adjoint argument supplies the cokernel. This proves Fredholmness.

Write a_+=exp(iw theta) exp(g(theta)), with a smooth periodic complex g;
one obtains g by integrating the logarithmic derivative after removing the
integer winding. The path exp(iw theta) exp(t g), and its conjugate, never
vanishes. Each corresponding B_t has the same parametrix property. The
Fredholm index is constant on this path: split domain into kernel plus an
invertible complementary block and codomain into range plus its finite
complement. For a sufficiently small perturbation that invertible block
remains invertible; its Schur complement is a finite matrix whose kernel
minus cokernel dimension is the fixed difference of those finite spaces.
Covering the parameter interval proves constancy, without assuming onto.

At t=0 the operator is

    exp(iw theta) P_+ + exp(−iw theta) P_- .

For w≥0 it has zero kernel and misses exactly the 2w modes −w,...,w−1.
For negative w the overlap instead supplies a 2|w|-dimensional kernel and
there is no missing mode. This proves (8). Compact perturbations preserve
the same index by the parametrix and finite-block argument.

The actual A commutes with pointwise conjugation. Its complex kernel and
cokernel are complexifications of the corresponding real spaces, so (8)
also gives the real Fredholm index for the REAL control equation.

## 4. The specific 2/6 source and the actual certificate boundary

The first independent-precision finite diagnostic gave w=6 and an apparent
positive minimum modulus. That alone was not a proof: its crude global
first-derivative grid bound was negative and it had no rounding enclosure.
Those initial results are preserved as UNcertified.

The subsequent script `runtime/certify_symbol_012.py` evaluates exact
rational intervals for the actual source coefficients, bounds every
unretained coefficient, and compares the complete symbol contour with an
exact dyadic polygon under an explicit IEEE binary64 evaluation-error
budget. Its author certificate reports:

    retained source orders: |n|≤40,
    full-circle polygon vertices: 32768,
    winding of z^80 a_+(theta): 86,
    winding of the COMPLETE a_+: 6,
    strict minimum nonzero comparison-ball margin: >2.0146.

See `COORDINATOR_SYMBOL_CERTIFICATE_012.md` for the entire mathematical
certificate argument, including gamma, Hankel tails, polynomial degree and
the interpretation of the arithmetic model. The failed 011 implementation
is preserved; it produced no certificate. This is an authored
computer-assisted claim requiring actual nonauthor reconstruction, not a
service/Lean result or inherited acceptance.

Subject to that explicitly documented certificate, (8) gives

    index_real A = −12,
    dim_real coker A = dim_real ker A +12 ≥12.                 (9)

Thus a universal right inverse for this desmoothed real phase operator
cannot exist at the specified original 2/6 trial. In particular the
tiny-radius Neumann inverse cannot be transferred to this seed just by
substituting larger radii.

## 5. The remaining actual-source step is not deleted

Equation (9) does NOT say that the particular actual f is outside the range.
The genuine next test is a full cokernel pairing with the SAME actual
f=P^(-1)Im(bar q6 U_2|r=6), or a complete solution on its compatible
subspace followed by real g reconstruction and nonlinear geometry control.
An arbitrary target, finite least-squares residual or unpaired index
cannot substitute for that test.

The original nonlinear far-field problem is still open at this seed. No
second same-data material, non-diagonal near-root, complete N2/X2/X0/M
exclusion or general uniqueness is obtained. The result is a source-specific
obstruction to an unrestricted LINEAR inverse and a concrete whole-function
range test, not a terminal theorem or a new family of physical counterexamples.
