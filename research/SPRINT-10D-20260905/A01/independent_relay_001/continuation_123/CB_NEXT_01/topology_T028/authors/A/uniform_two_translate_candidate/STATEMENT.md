# Uniform nearby-wall test for all complex two-translate weights

Fix k>0, d in S^2 and a nonzero REAL vector a with a.d=0. Set R=7/k and p(x)=exp(ik d.x), with coefficient one. Let

U(x)=sum_(l=0)^infinity (2l+1)i^l
 [j_l(k|x|)-j_l(7)h_l^(1)(k|x|)/h_l^(1)(7)]
 P_l(d.x/|x|),  x!=0,

where j_l,y_l are the real spherical Bessel functions, h_l^(1)=j_l+i y_l, and P_l(1)=1. This is the complete actual sound-soft response of B_R(0) on its exterior, with its explicit mathematical continuation to punctured real space. All angular degrees are retained.

For epsilon real and c complex define

W_(epsilon,c)(x)=c U(x+epsilon a)+(1-c)U(x-epsilon a)

where both summands are defined. Since a.d=0, the incident term remains exactly p; only the scattered term is outgoing.

**Claim.** There exist delta in(0,R/4) and epsilon0>0, depending on k,d,a and this exact U but NOT on c, such that the following holds. For every real epsilon with0<|epsilon|<epsilon0, every c in C, and every bounded connected C^2 material E containing0, with connected entire boundary and connected exterior, if

boundary(E) is contained in {x:R-delta<|x|<R+delta}

and W_(epsilon,c)=0 on ALL of boundary(E), then c is0 or1.

Conversely c=1 and c=0 admit, respectively, the complete translated sphere walls |x+epsilon a|=R and |x-epsilon a|=R, with their ball interiors satisfying the same geometry requirements for this uniform epsilon interval.

The quantifier over c includes arbitrary epsilon-dependent weights, even those approaching0 or1 arbitrarily quickly; no regularity of such a choice is required. The constants are existence constants, not numerical certificates.

**Scope.** This is a restricted first-wall source-generator test near the current sphere. It does not exclude distant walls, classify arbitrary complex source generators, construct or exclude a second wall for the seed U, or establish general CB/SC uniqueness. It does not claim uniqueness of every zero wall for the two translation exceptions. Correctness status at author freeze: AUTHOR_CANDIDATE; independent review and proof service NOT_SUBMITTED.
