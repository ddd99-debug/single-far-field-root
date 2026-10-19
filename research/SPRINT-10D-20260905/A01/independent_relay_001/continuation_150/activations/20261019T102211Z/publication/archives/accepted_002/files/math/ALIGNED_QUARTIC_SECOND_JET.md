# Original quartic: aligned points cannot have both second derivatives zero

AUTHOR_RESEARCH. Exact algebra on the original quartic; no sampling or genericity.

## Statement

At a point of the original Q with P_a=P_s=0 in a frame nu=e1, t=(0,t2,t3) real unit and l=(0,-t3,t2), one cannot have P_aa=P_as=0. In particular every aligned endpoint with a-contact order 3 or 4 has P_as!=0.

## Proof

Put g_j=f'(z_j) and H_j=f''(z_j)=12z_j^2+2. The aligned conditions give

(g1,g2,g3)=lambda(1,i t2,i t3), lambda=P_b!=0,

because Q is smooth and Pa=Ps=0. Direct differentiation gives

4P_aa=H1-t2^2 H2-t3^2 H3,
2P_as=i t2 t3(H3-H2).

If t2 t3!=0 and P_as=0, then H2=H3. If also P_aa=0, H1=H2=H3. Hence z_j^2=z1^2 for j=2,3. Since lambda=g1!=0, z1!=0; therefore z_j=+/-z1 and g_j=+/-g1. This contradicts g_j/g1=i t_j, which is purely imaginary for real nonzero t_j and cannot equal +/-1.

If t2 t3=0, one of t2,t3 has absolute value one. Denote that index by j. P_aa=0 gives H_j=H1, so again z_j=+/-z1 and g_j/g1=+/-1, contradicting g_j/g1=i t_j. These cases exhaust all real unit t. Thus the simultaneous vanishing is impossible.

## Source consequence and limitation

This pays the mixed-derivative hypothesis of ALIGNED_MIXED_HIGHER_CONTACT.md for every actual higher aligned contact of the original quartic. That field theorem remains author work; the algebra does not inherit a native verdict or supply a field by itself. If the mixed corridor is independently accepted, no order-3 or order-4 aligned endpoint remains in the source gap. The remaining aligned class would be folds P_aa!=0 with the non-strict Schur critical-value condition.

All original support feet and both C0 cases remain included in this classification. Nothing here changes Xi, any Green root or the accepted carrying interval.
