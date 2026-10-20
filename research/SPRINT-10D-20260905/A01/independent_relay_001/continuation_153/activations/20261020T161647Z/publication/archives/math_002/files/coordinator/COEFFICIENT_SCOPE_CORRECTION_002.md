# C153 coefficient scope correction before freezing

Status: author-level scope correction, not a mathematical rejection.

The coordinator note ACTUAL_SOURCE_AND_POINTWISE_CLOSURE_001.md contains
the numerical simplification of the three-dimensional Dirichlet coefficient
to -1/2. That simplification is not needed by the candidate proof and is not
to be carried into the frozen statement merely on that note's authority.
The source scan, its exact physical convention mapping, and the nonzero
Dirichlet coefficient suffice.

The source-faithful expression to retain is

    a(theta) = curvature(y(theta))^(-1/2)
               conjugate(R_D(-theta,-delta)),

where R_D is the Dirichlet reflection coefficient in Majda's original
Theorem 1 and its immediately preceding definition. Its defining nonforward
direction factors have finite nonzero norm; the normal factor is nonzero
because, in the original directions,

    n.(alpha) = -|omega-alpha|/2 < 0.

The Dirichlet limit of the impedance quotient is 1. Thus the coefficient
is real, smooth and nonzero on every relatively compact nonforward patch.
No numerical simplification, comparison of an OCR exponent, uniform
angular remainder, quantitative residual gap or computed frequency cutoff
is required for the qualitative theorem.

The phase conversion is independently checked and unchanged:

    A(theta;k,delta)=conjugate(s(-theta,-delta,k)),
    phi(theta)=(delta-theta).y(theta)=-h_K(theta-delta).

The frozen author packet, not either coordinator working note, will set
the submitted scope. All original bytes are preserved. No earlier
acceptance is altered.
