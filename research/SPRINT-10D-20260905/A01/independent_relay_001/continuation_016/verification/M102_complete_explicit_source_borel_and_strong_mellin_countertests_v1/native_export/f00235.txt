# A fixed-cutoff Mellin counterexample to tangential Borel main-term stability

Status: independent AUTHOR result, not fresh verified. This is an auxiliary entire-function counterexample, not a counterexample for the actual forced source or for the original obstacle problem.

Fix real numbers b>0, tau>0 and 0<T<log(2). Put q=exp(-T) and lambda=sqrt(q)>1/sqrt(2). For every integer n>=0 define

    epsilon_n = q^n cos(pi n/2),
    a_n = 1 + integral_0^T exp(-ns) ds + epsilon_n,
    A(w) = sum_{n>=0} tau^n a_n w^n/(n!)^3,
    F(w) = exp(bw) A(-w) + exp(-bw) A(w).

The integral at n=0 is T, so a_0=2+T. For n>=1,

    a_n = 1 + (1-q^n)/n + q^n cos(pi n/2).

All a_n are real and strictly positive. They are bounded, and A and F are entire. F is even. These coefficients have exactly the stated form with polynomial P=1, the nonzero entire Mellin germ K=1, and |epsilon_n|<=exp(-Tn). Moreover, the SAME polynomial and SAME kernel give such a representation for every fixed cutoff 0<S<=T:

    a_n = 1 + integral_0^S exp(-ns) ds + epsilon_n^(S),
    |epsilon_n^(S)| <= (1+T-S) exp(-Sn).

Thus the example satisfies all sufficiently small fixed cutoffs with a common analytic germ, not merely a single cutoff. Also a_n=1+1/n+O(exp(-Tn)) as n tends to infinity, so its complete inverse-power expansion is unchanged by epsilon_n.

For an entire H(w)=sum h_N w^N, use the Borel convention

    B H(zeta) = sum_{N>=0} N! h_N zeta^(-N-1).

The series for F converges for |zeta|>b and has the explicit continuation proved below to C minus {b,-b}. If y is real and nonzero, set

    R = 2 sqrt(tau/|y|),    z = R exp(i sign(y) pi/4).

Let F_0 be the same function with epsilon_n removed, retaining P=1 and the full integral with K=1. Then, as y tends to zero through either sign,

    B F_0(b+iy) = I_0(z)/(iy) (1+O(R^(-1))),

whereas the complete counterexample satisfies

    B F(b+iy)
      = exp(lambda R)/(2iy sqrt(2 pi lambda R)) (1+O(R^(-1))).

All constants may depend on b,tau,T, but not on the sign of y. In particular,

    lim_{y->0+ or 0-} sqrt(|y|) log|B F_0(b+iy)| = sqrt(2 tau),
    lim_{y->0+ or 0-} sqrt(|y|) log|B F(b+iy)| = 2 exp(-T/2) sqrt(tau),

and the second constant is strictly larger. The modulus of B F_0/B F tends to zero. The reflected summand exp(-bw)A(w) is included throughout and is holomorphic at zeta=b; it cannot remove this conclusion. Arbitrary changes to finitely many a_n do not change either conclusion about the leading exponential scale. At the opposite endpoint, evenness gives B F(-b+iy)=-B F(b-iy).

For example T=log(3/2), q=2/3 gives the new constant sqrt(8 tau/3), in place of sqrt(2 tau). No numerical test is needed.

The failure is specifically of the proposed relative leading term and its exact tangential logarithmic growth constant under arbitrary fixed-cutoff exponential errors. This example has positive, larger tangential growth. It does NOT disprove a weaker positive-growth lower bound, the one-carrier Mellin endpoint theorem, or an exact positive-interval Mellin representation with no arbitrary remainder. It is not an actual Psi_1 result.

For this same base P=K=1, a complementary sufficient boundary is immediate: if a valid error bound has T>log(2), every |epsilon_n|<=C exp(-Tn) is exponentially smaller than the displayed base Borel main term. No universal claim at T=log(2) is made. Availability of arbitrarily large valid cutoffs is stronger than availability of all sufficiently small ones. The present example does not supply the former with its prescribed kernel K=1.

First open arrow: an application to an actual forced source must still prove appropriate control of its complete Borel remainder in the relevant complex sectors, or a representation allowing a sufficiently deep cutoff, or another direct noncancellation argument. A germ plus all sufficiently small fixed-cutoff bounds alone does not establish the claimed relative tangential main term. Whether those assumptions imply some weaker universal lower bound is not resolved here.
