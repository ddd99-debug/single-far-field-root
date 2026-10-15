# Full common-zero continuation: two correlated phases

AUTHOR_RESEARCH. This tests the remaining unrestricted curve problem; it is not T_sph and is not part of a frozen review until explicitly incorporated.

With exactly the a_l of COMPLEX_ESCAPE_OBSTRUCTION_001, set

    B(t,z)=sum a_l Q_l(i/t) P_l(z/t),
    Bsharp(t,z)=sum conjugate(a_l) Q_l(-i/t) P_l(z/t).

The holomorphic conjugate field is Vsharp(t,z)=conjugate(V(conjugate(t),conjugate(z)))=exp(-iz)-i exp(-it)Bsharp(t,z)/t. A real common-zero wall germ is consequently a complex curve on which BOTH V and Vsharp vanish; this is stronger than V alone. The two source functions are correlated by the same actual sphere coefficients, not freely chosen.

On such a continued germ, with t nonzero,

    exp(i(z-t))=-i B/t,
    exp(-i(z-t))= i Bsharp/t,
    B Bsharp=t^2.

Let T=|t| and M=2|z/t|+1. The already proposed all-mode estimate separately gives

    |B|, |Bsharp| <= K_A(T,M)
      := A exp(A^2/6) [exp(2 sqrt(2) A sqrt(M))
                        +exp(2 e A^2 M/T)].

Thus every point of a common-zero curve satisfies the nonasymptotic constraint

    T exp(|Im(z-t)|) <= K_A(T,M).

In particular, along a common-zero curve, T cannot tend to infinity while z/t stays bounded. This conclusion uses both actual phases and needs no meromorphic parametrization. It does not prove a general curve has such an escape, that t stays away from zero, or that all possible ends are algebraic. Ends with unbounded z/t or t tending to zero remain unexcluded.

One possible actual follow-through is to exploit this bound in a bounded complex-mu chart of a candidate meridian, while retaining possible failure of a radial graph, branching, and the central essential singularity. No compactness or extension through t=0 has been proved. The equality B Bsharp=t^2 alone is only a necessary modulus relation and does not replace the two exponential equations. This note must not be counted as a new exclusion until a genuine class of previously uncontrolled common-curve ends is eliminated.
