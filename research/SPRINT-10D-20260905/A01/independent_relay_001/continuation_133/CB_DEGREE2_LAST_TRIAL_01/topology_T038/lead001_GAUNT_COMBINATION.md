# M001: exact central moments and a NONCERTIFIED next-output coefficient

AUTHOR_RESEARCH. Same immutable FAMILY_FREEZE sha256 500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009. No family change or exclusion claim.

Let c_j=j(j+1)/2, u=1/a, lambda=c_j/a, and E_l denote the positive Gaunt coefficients in P_j P_l. The exact fixed algebra check calculations/GAUNT_CENTRAL_MOMENTS_001.json is reproduced by scripts/gaunt_moments001.py, using only rational polynomial arithmetic (all j, not samples). The proof uses K=-Delta_S/2, t=mu-1, K=(t+t^2/2)partial_t^2+(1+t)partial_t and the exact endpoint Taylor coefficients prod_(q<m)(2c_j-q(q+1))/(2^m(m!)^2). Applying (K-c_j)^r to P_j P_l at 1 yields E_l(c_s-c_j)^r. No field truncation is performed.

For l=1, moments r=1..4 are 1, 1+2c_j, 1+4c_j, 1+6c_j+4c_j^2. For l=2 they are 3, 9+6c_j, 27+48c_j, 81+246c_j+48c_j^2. The calculation also saves r=5,6.

Define C_out=H2+5H1+10H0. On EVERY Z1 point it equals H2. The exact physical first derivative is

    DC_out[P_j]=-5(-1)^j [t2 E2(t_s)-3t1 E1(t_s)+2t_j].

Here t_s=1/scriptH_s(a), with the full original-plane Wronskian source and actual outgoing transfer. The displayed identity follows directly by adding the three complete Gaunt columns; it is not yet an estimate.

Formal second-order expansion of the bracket, using the signed moments and a common smooth reciprocal expansion, gives

    bracket = exp(-i lambda) a^-2 [-12+12i lambda+(3/2)lambda^2] + remainder.

At j=0 the coefficient -12 is checked independently by the exact t2^2-3t1^2+2. The UNKNOWN point is a sufficiently strong uniform remainder; an O(a^-2) remainder for each reciprocal separately does not prove this coefficient. Common higher-order terms cancel only after their smooth degree dependence is proved, or by an exact recurrence.

The exact anchor C_out(0) has formal coefficient 60i*pi/a^3. The old leading actual Newton controls a z_N -> (1,0,1,0), together with the signed column formula, give formal linear coefficient (-60i*pi-(15/2)pi^2)/a^3. Their sum is -(15/2)pi^2/a^3. This is NOT an actual H2 sign: all quadratic/higher terms, all-root displacement and complete wall correction remain.

The old fourth-order comparison leaves a full-field error of order a^2|z|^5=O(a^-3), exactly this scale. It cannot be discarded. A new proof must either gain in the correlated output or extend the full-wall comparison and pay the fixed-radius constants. The real nonlinear quadratic term f S_a(fQ), with S_a=scriptH'/scriptH, might also contribute at order a^-3 under the coarse bound; it must be reconstructed before any sign claim. The leading  i f^2 Q term is tied to the same output derivative, rather than bounded independently.

First open arrow: a uniform, fully paid expansion of C_out on the entire old root enclosure, including correlated nonlinear source terms and the actual outgoing wall correction. No mathematical decision yet.
