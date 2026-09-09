# Testing an exponential-carrier shortcut

Controller exploration, 2026-09-09. This is not a submitted native theorem,
not a test of the actual canonical coefficients, and not an original-target
counterexample. It records why one proposed asymptotic diagnostic is
insufficient before using it on the new highest-channel recurrence.

Hypothesis to test: if the n-th entire incident jet has exponential type
growing linearly in n, that growth alone forces zero common global parameter
radius. This is false. The amplitudes in n cannot be discarded.

Let q_n=(sqrt(1+n^2), i n, 0), n>=0, using the positive real square root.
The bilinear identity q_n dot q_n=1 is exact. Hence

    v_n(x)=exp(i q_n dot x)

is an entire solution of (Delta+1)v_n=0 on C^3. Its exponential growth on
the real line x=(0,-X,0) is exactly exp(n X). On any fixed complex spatial
compact K, |v_n| and any fixed spatial derivative are bounded by
C_K exp(A_K n) times a fixed polynomial in n.

First take F(t,x)=sum t^n v_n(x)/n!. The preceding majorant proves normal
convergence with all fixed derivatives on every compact of C x C^3.
Thus F is jointly entire and solves Helmholtz, despite the linear growth
of each nonzero coefficient's spatial exponential type. The factor 1/n!
cannot be treated as a harmless constant when taking the n-th root.

In contrast G(t,x)=sum t^n v_n(x) is a genuine analytic Helmholtz family
on a fixed bounded spatial neighborhood and a sufficiently small common
parameter disk. At x_1=x_3=0 its sum is exactly

    G(t,(0,x_2,0))=1/(1-t exp(-x_2))

where the defining geometric series converges. For any fixed real 0<t<1,
an entire continuation would, by the one-variable identity theorem on
this spatial line, continue that expression through its pole at x_2=log t.
This is impossible. All finite jets are entire, and no positive common
entire spatial radius in the parameter exists for this second family.

The two examples have the same carrier directions and the same linear
sequence of exponential types; their amplitude dependence on n decides
the different outcomes. They have neither the canonical seed nor two zero
boundaries. This calculation therefore rejects only a shortcut based on
carrier growth. To apply the actual canonical highest-channel recurrence,
one still needs a uniform upper bound or a noncancellation lower bound
including its full n-dependent amplitudes, complete radial derivatives,
both boundary loads, factorial normalization and all angular tails.
