# Counterattacks and exact hypothesis boundaries

These are author-side attacks on the abstract theorem, not actual
signed-source lower bounds and not a verifier verdict.

## 1. The same-cutoff polynomial-error trap occurs for a real input

Take a_n=1/(n+1), P=0, K(t)=exp(-t). This is strong, with exact
epsilon_n(T)=exp(-(n+1)T)/(n+1). Multiplying just this input error
by n^2 produces a quantity asymptotic to n exp(-T)exp(-Tn), which
is NOT O_T(exp(-Tn)). Thus the naive same-cutoff error argument
fails even on an actual strong input.

The true output is
  n^2/(n+1)=n-1+1/(n+1),
with pair (n-1,exp(-t)), exactly as B_(x^2)[K]=x-1 predicts.
Its correct final error is again exp(-(n+1)T)/(n+1).
The proof uses the stronger input cutoff T+1 rather than making
an invalid bound or weakening the target exponential.

## 2. A finite zero does not refute eventual reciprocals

Take a_n=1-1/n for n>=1. Its strong pair is (1,-1), but a_1=0.
On n>=2 its reciprocal is
  n/(n-1)=1+1/(n-1).
Formula (D) gives L(t)=exp(t), since K^{*j}=(-1)^j t^(j-1)/(j-1)!.
This is the correct entire kernel. Its cutoff error is
exp(-(n-1)T)/(n-1)=O_T(exp(-Tn)).
The theorem is about eventual sequences; an arbitrary finite head
may be assigned without asserting that division at a zero is defined.

## 3. Zero constant alone is not the right obstruction

The sequence 1/n has zero polynomial part and kernel 1. Its
reciprocal n is strong. The fixed Laurent normalization is essential
to express this within the nonzero-constant inversion theorem.
Conversely exp(-n^2) has zero polynomial AND zero entire kernel,
is everywhere nonzero, and its reciprocal exp(n^2) cannot be strong.
Thus nonzero-constant inversion cannot be naively extended to every
eventually nonzero zero-pair sequence.

## 4. Entire is not globally Laplace-integrable

Let K(t)=exp(t^2) and define the actual sequence
  a_n=integral_0^(n/4) exp(-nt+t^2)dt.
For any fixed T>0 and n>=4T, the difference from L_T[K] is the
integral over [T,n/4]. The real phase f(t)=-nt+t^2 has derivative
at most -n/2 on [0,n/4]. Therefore
  0<=a_n-L_T[K]
    <=(2/n) exp(-nT+T^2)
    =O_T(exp(-Tn)).
This proves that a is strong with pair (0,exp(t^2)).
But integral_0^infinity exp(-nt+t^2)dt diverges for every n.
Our multiplication and resolvent proof never uses that integral.

The sequence 1+a_n has nonzero constant part, so its reciprocal
is covered by the entire-resolvent theorem despite this divergence.
Moreover K^(2j)(0)=(2j)!/j!, so the formal Laurent series
sum_(j>=0) (2j)!/[j! n^(2j+1)] diverges for each fixed finite n:
successive nonzero terms have ratio (2j+2)(2j+1)/[(j+1)n^2],
which tends to infinity. The proof is not an inversion of a
convergent inverse-n series.

## 5. Local germs do not imply the all-cutoff hypothesis

For fixed 0<q<1 the sequence q^n has zero asymptotic jets of every
inverse power. If it were strong, uniqueness/expansion (13) would
force P=0 and K=0. But for any T> -log(q),
q^n/exp(-Tn)=exp((T+log(q))n) is unbounded.
It is therefore NOT strong, even though the zero pair works at
every fixed cutoff T< -log(q). The quantifier EVERY fixed T and
one entire kernel cannot be replaced by a small interval of cutoffs.

## 6. Infinite operations need new estimates

Each sequence a_n^(j)=n^j is strong. The pointwise absolutely
convergent infinite sum sum_(j>=0) a_n^(j)/j! equals exp(n), which
is not strong because it is not polynomially bounded.
Thus finite algebra closure does not establish arbitrary infinite
sum closure. No uniform statement for growing polynomial degrees,
growing shift sizes, or growing reciprocal powers is asserted.

## 7. Reciprocal kernel signs and normalization

For constant c and constant kernel k, formula (D) sums explicitly to
  L(t)=-(k/c^2) exp(-(k/c)t).
Indeed the actual globally integrable model a_n=c+k/n has reciprocal
  1/(c+k/n)=1/c - (k/c^2)/(n+k/c)
whenever defined. This matches the kernel, including its minus sign
and BOTH powers of c in the leading coefficient.
The finite-T proof works for complex c,k as well: for large positive
n any finite exponential rate is harmless on [0,T], and finite
poles in n do not affect the eventual sequence.

## 8. Scope of the conclusion

Nothing here proves that the complete physical signed source,
its commutators or its radial symbols belong to this strong class.
A zero germ can coexist with a nonzero supergeometric sequence.
Even a proven strong nonzero symbol theorem would still need the
appropriate whole-function transfer and noncancellation premises
before any endpoint statement. No such endpoint is asserted here.

