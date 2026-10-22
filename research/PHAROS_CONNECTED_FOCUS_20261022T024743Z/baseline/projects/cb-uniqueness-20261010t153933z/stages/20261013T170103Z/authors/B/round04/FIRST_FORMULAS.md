# First exact B04 formulas and the unpaid step

PHAROS. AUTHOR_UNVERIFIED. No native call authorized.

For the full local Q3 source, put I=A1^{-1}(d1-d2+B), J=A1^{-1}R,
Lambda=(a^2-e^2)/2 and V=V_aux, with the COMPLETE accepted first-row
geometric B,R,V. The entire first forced state is

 Z1=-n^2(n+3)Lambda/(n+2)-n(n+3)I/(n+2)
       -2n J/((n+1)(n+2))-n V/(n+2).

The complete second load has denominator (n+1)(n+2)(n+3)(n+5).
Its actual inverse multiplier (n+5)/(n+4) therefore gives Z2 a
squarefree denominator dividing (n+1)(n+2)(n+3)(n+4).
Rebuilding both full states gives a pointwise denominator

 Dstar=(n+1)(n+2)(n+3)(n+4)(n+5)(n+7)

for f(n)=E3/(n h_n). The factor n is removable pointwise.

For m=-n-8 the actual moving-wall Green current gives BEFORE the
local t residue

 f(m)-f(n)=A3 Z(n),
 Z(n)=Res_R[R integral_(theta1(t,R))^(theta2(t,R))
           h^(-2)(G D F-F D G)dtheta]
           /[n m sign(kappa(0)) t^(-P)exp(6M)].

Both columns F,G contain both full unique inverse states. This is
an explicit certificate for the entire even-pole terms as A3
images, not a deletion of either lower state. It gives

 C(n)=P(lambda)+C9/(lambda-9)+C1/(lambda-1),
 lambda=(n+4)^2,
 C9=-Res_t[w L(-1)]/24,
 C1=-Res_t[w L(-3)]/24,
 L(n)=Dstar(n)E3/h_n.

The degree and possible nonzero coefficients of the polynomial
P still need the complete high-coefficient calculation. Finite-field
Laurent checks of two full geometric jets (P=1,5) have no growing
terms; this is evidence only. Even a constant P leaves three
coefficients whose sign/correlation is not yet forced by the
original source. No uniqueness conclusion is inferred from the
smaller denominator.

Full written argument and normalization audit:
DENOMINATOR_AND_GREEN_AUDIT.md and WHOLE_Q3_DEVELOPING.md.
Distinct preserved cubic exclusion:
STATEMENT.md, PROOF.md, PREPARED_PAYLOAD.json, source fc74ff93bc6aca90.
