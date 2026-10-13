# F1 derivation 005 — the opposite plane column is not recovered

## Narrow implication under test

Equation B Delta_{-d}=i c B(Tv) cannot be split into two zero equations,
even for analytic reciprocal unitary full angular operators with
injective infinite-rank farfield operators. This strengthens the earlier
operator test by allowing the opposite plane column itself to differ.

Again this is ONLY a logical operator test. It is not a material
configuration or an assertion that any of these operators is physically
realizable by an obstacle.

## Exact angular construction

Write a_0=1/sqrt(4 pi). Choose a unit vector a with a.d=1/sqrt(3);
for example a=d/sqrt(3)+sqrt(2/3)b for any unit b perpendicular to d.
Set

    f_0(alpha)=a_0,
    q(alpha)=sqrt(3/(4 pi)) a.alpha,
    f_1(alpha)=i q(alpha).

The pair f_0,f_1 is orthonormal. Both are fixed by the physical
time-reversal conjugation T f(alpha)=conjugate(f(-alpha)).
Moreover f_0(d)=a_0 and f_1(d)=i a_0. The coefficient vector of Delta_d
projected onto their span is therefore (a_0,-i a_0), whereas that of
Delta_{-d} is (a_0,i a_0).

In this two-dimensional coefficient space put

    u=(1,-i)/sqrt(2), z=(1,i)/sqrt(2), r=sqrt(2)a_0.

These are Hermitian-orthonormal vectors. For any unit-modulus lambda
different from 1 define

    S(lambda)=z u^*+lambda u z^*.

It maps u to z and z to lambda u. Thus it is unitary. Also
u^*=z^T and z^*=u^T, so

    S(lambda)=z z^T+lambda u u^T

is symmetric in the T-real basis. Hence T S(lambda)T=S(lambda)^*.

Take lambda_1=i and lambda_2=-1. On the T-stable orthogonal complement
of span{f_0,f_1}, choose a full harmonic basis of T-real functions and give
BOTH operators the same nonzero phases theta_l=-exp(-(l+1)^2).
Complete the remaining degree-one harmonics in the usual way; for each
other degree, multiply real harmonics by i^l to make them T-real.

Let S_j have the displayed two-dimensional block S(lambda_j) and this
common full infinite tail. Set A_j=(S_j-I)/(i c), c=k/(8 pi^2).

As in derivation 003, the tail makes A_j compact with jointly analytic
kernels. All basis modes have nonzero farfield eigenvalues: in the special
block the eigenvalues of S(lambda) are the two roots of lambda, neither
equal to 1 since lambda is not 1. Thus each A_j is injective, infinite rank,
and has dense range. Full reciprocity and optical unitarity hold exactly.

## The actual tested columns and Herglotz response

Let B=A_2-A_1 and Delta lambda=lambda_2-lambda_1, which is nonzero.
B vanishes on the tail and on the special block is

    B=(Delta lambda/(i c)) u z^*.

Since the Delta_d block is r u,

    B Delta_d=0.

The common measured column has special-block part

    v_block=r(z-u)/(i c).

It is nonzero, and the common tail is retained. Since T acts as ordinary
coefficient conjugation here, T v_block=v_block.

But the opposite plane distribution has block r z, so

    B Delta_{-d}=r Delta lambda u/(i c) != 0,
    B(Tv)=r Delta lambda u/(i c)^2 != 0.

They obey EXACTLY

    B Delta_{-d}=i c B(Tv),

as required by physical time-reversal algebra. The common generalized
illumination h=Delta_{-d}-i c Tv lies in the kernel of B even though neither
of its two pieces does.

This calculation checks the original fixed direction and its antipode
as distributions, rather than replacing the plane wave with an arbitrary
L2 incident vector.

## Consequence and next boundary

Even obtaining a second independent PLANE-WAVE column from the first by
unitarity/reciprocity is not a valid deduction. Equal norms of opposite
responses, when extracted from their common forward amplitudes, do not
repair the missing equality.

The next mathematical input would have to distinguish actual obstacle
realization from these exact operator completions. In the actual source
representation the untouched quantity is the signed real interaction
in derivation 004, not a missing angular mode or an overlooked
time-reversal iteration.

No new physical data, source, scatterer, eigenvalue simplicity assumption,
or smallness estimate has been introduced. This is an exact algebraic
proof with the full angular tail; no numerical calculation is needed.
FRESH_NOT_SUBMITTED; NOT_FORMALIZED; N/X/CB/SC OPEN.

