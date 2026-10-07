# Exact radial-series check for the general-rate test

AUTHOR_PREPARATION, not a new terminal theorem or independent review.
This records a short standalone way to justify the fixed-radius high-degree
asymptotic needed in B's full-function argument, without an old verdict.

For the spherical radial equation r^2 w''+2r w'+(r^2-l(l+1))w=0,
the singular parity solution is

    y_l(r)=-(2l-1)!! r^(-l-1) sum_(n>=0) a_(n,l) r^(2n),
    a_(0,l)=1,
    a_(n,l)=a_(n-1,l)/[2n(2l+1-2n)].

The normalization and opposite parity to j_l identify this with the usual y_l:
they follow from y_0=-cos(r)/r and the exact spherical recurrence. A regular
j_l addition would have the opposite parity and is excluded. For every integer
l>=1 and n>=1,

    2n |2l+1-2n| >= 2l.

Indeed for 1<=n<=l the concave product attains its minimum at an endpoint,
and for n>=l+1 it increases from 2(l+1). Hence at any fixed positive r, all
successive absolute series-term ratios are bounded by q=r^2/(2l). For q<1,
the sum differs from one by at most q/(1-q). This proves the uniform
fixed-radius y_l(r)=-(2l-1)!! r^(-l-1)(1+O(1/l)) estimate including its
complete infinite series, rather than only a fixed initial number of terms.

The regular solution similarly has

    j_l(r)=r^l/(2l+1)!! sum_(n>=0) b_(n,l) r^(2n),
    b_(0,l)=1,
    b_(n,l)=-b_(n-1,l)/[2n(2l+1+2n)].

Every term ratio is at most r^2/(4l+6), giving the corresponding
(1+O(1/l)) estimate. At fixed a>0 the regular leading term tends to zero;
the singular leading magnitude grows faster than every polynomial, since
its successive l-ratio is (2l+1)/a. These are exact series estimates,
with zero floating or symbolic-executable runs.

Application only: in the identity
gamma k_A,l=(2l+1) Im[c i^(l+1) conjugate(H_l(a))], bounded real k_A has
|k_A,l|<=(2l+1)||k_A||_infinity. Odd and even l subsequences separately
force Re c=0 and Im c=0 using the displayed regular/singular estimates.
The new physical argument is the exact all-mode cancellation and actual-state
compactness, not the standard asymptotic itself.
