# Author self-audit addendum: full radial bounds and parameter dependence

This is additive carrying detail for ZERO_TENSOR_PROOF.md, not a changed statement or a response to a verifier. No proof version has been rejected by a verifier.

## A. All-degree outgoing multiplier bounds

The exact C080 REQ4 Appendix S Section2 and the C081 REQ1 opening foundational repair Lemma1 were read for this bound. They contain the complete following elementary derivation, independent of their old numerical scope.

Let h_l be the outgoing spherical Hankel solution and put v(t)=t h_l(t), L=l(l+1), S=v conjugate(v). The radial ODE gives v''+(1-L/t^2)v=0 and direct differentiation yields

    S'''+4(1-L/t^2)S'+4L S/t^3=0.

The terminating outgoing formula shows S is an even polynomial in t^-1 with constant1. Writing S=sum c_m t^-2m gives

    c_0=1,
    c_(m+1)=[(2m+1)(L-m(m+1))/(2(m+1))] c_m.

Consequently c_m=(l+m)!/(l-m)! binom(2m,m)/4^m for 0<=m<=l, all positive. This proves the amplitude identity in Section7, not merely a finite-l test. Let W(t)=sum c_m t^-2m. Since W has nonnegative coefficients,

    -(l+1)/t <= Re[h_l'(t)/h_l(t)] <= -1/t,
    0<Im[h_l'(t)/h_l(t)]=1/W(t)<=1.

For t=kR this supplies |lambda_l|<= (l+1)/R+k and Re lambda_l<=-1/R. It proves both boundedness of the full sphere DtN and the Garding estimate used in the thin-tube inverse argument. No finite angular restriction appears.

## B. Uniform scaled single-layer inverse

The regular Frobenius series is

    j_l(t)=t^l/(2l+1)!! sum_(s>=0)
          (-1)^s t^(2s)/[2^s s! product_(r=1)^s(2l+2r+1)].

For a fixed sufficiently small |t|, the factor after the leading monomial differs from1 by at most C|t|^2 uniformly in l. The positive amplitude polynomial has last coefficient ((2l-1)!!)^2, and its successive lower-to-higher coefficient ratios are at most1; consequently for 0<t<t0<1,

    (2l-1)!! t^(-l-1) <= |h_l(t)|
       <= (1-t0^2)^(-1/2)(2l-1)!! t^(-l-1).

Together these give fixed positive upper and lower multiples of 1/(2l+1) for |i t j_l(t)h_l(t)|. At l=0 the same conclusions follow directly from h0=-i exp(it)/t. Thus the exact diagonal S_t inverse is uniformly bounded H^(s+1)->H^s. Each multiplier has a removable analytic extension at t=0; the convergent series and the same uniform estimates on a smaller complex disk give operator-valued analytic dependence there. Equivalently one can differentiate the kernel's exponential series in the H^s->H^(s+1) norm.

Every off-diagonal satellite/background kernel is smooth and real analytic jointly in the small radii and sphere variables because all centers and the background wall remain positively separated. The block inverse is therefore a norm-convergent analytic Neumann series. This justifies the actual parameter differentiability required by the six-dimensional implicit-function theorem, including all feedback.

In the wall quadratic Q_i, the possible constant terms after writing q_i=r_i^-1 A_i+regular terms vanish exactly by odd spherical integration; the only potentially negative power has zero tangential derivative. The remaining expression is analytic and divisible by r_i. Hence dividing the total tensor at r_i=a t_i by a has a genuine analytic extension at a=0. No illicit derivative of an O(a^2) estimate is used to justify the IFT.

## C. Smoothing and continuity boundaries

The connecting curve and all centers are fixed before epsilon is varied. The smooth squared-radius maximum can be chosen to be >=max(t,epsilon^2), to equal t for t>=2epsilon^2, to equal epsilon^2 for t<=epsilon^2/2, and to be <=max(t,epsilon^2)+Cepsilon^2. All changes outside a ball therefore lie within radius C'epsilon of the fixed curve. This gives both inclusions in equation(7), which are exactly what the Mosco proof uses. No estimate on pointwise tube normal density is needed or asserted; the fixed-enclosure Cauchy convergence carries the COMPLETE tube contribution to Q.

For each positive epsilon, the whole material family is smooth in its six radii and has no touching components or self-intersection. Its exterior scattering map is continuous by the fixed-space argument used in Section7, or by pullback through the corresponding smooth near-identity diffeomorphisms. The proof only uses continuity in the Brouwer step; a uniform shape derivative as epsilon decreases is neither assumed nor required.

The final construction does NOT preserve background normal density. Its background GEOMETRY C and exact original incident plane are fixed, and the true background density changes through the fully retained feedback. This is sufficient for the diagnostic counterattack requested here; it would not meet the full same-data hypothesis of the original problem.
