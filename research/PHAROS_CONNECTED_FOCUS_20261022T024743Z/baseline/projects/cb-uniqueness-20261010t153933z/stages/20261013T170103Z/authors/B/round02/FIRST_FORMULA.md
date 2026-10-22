# Finite-order twist zeros: first formula and first unpaid arrow

Stage11 author stage11b, round02. Execution backend PHAROS.
Final status: finite-order whole theorem native ACCEPTED as
fact352e15c5acb74e86 after one released call; Q=3 extension unverified.

Use the actual exposed orthogonal tube of accepted e134fee5ad2d6fa8,
in the swapped-frame convention of 5c672a0e2a039ba2. Put delta=b+f for
the sum of the two signed cubic wall coefficients and

    T_j z=tau z'+[tau'/2+(j+1)delta]z,
    K_j=j(j+2)/(j+1), j positive even.

For EVERY even transverse degree j, the full two-wall tower has a row

    K_j T_j z_j + F_j(all lower sections)=0.

The complete lower load preserves flatness at the selected curve point.
If ord(delta)<ord(tau)-1, formal multiplication by delta is the unique
lowest term of T_j. Induction forces every section flat, contradicting
the actual finite boundary order in fact 2c98210dc59fde04(1).
The same argument forces delta flat when tau is flat.

At a finite zero tau=t^h b0(t), h>=1, b0(0)!=0, equality of the actual
far fields therefore requires EXACTLY delta=t^(h-1)d0(t), d0(0)!=0.
Division of the homogeneous equation by t^(h-1) leaves smooth
coefficients and yields the indicial restriction

    alpha_n=-h/2-(n+1)d0(0)/b0(0) in Z_{>=0}.

Writing lambda=-2d0(0)/b0(0)=P/Q in lowest terms gives P>0, Q odd,
P congruent h modulo2, Q|(n+1), and P(n+1)/Q>=h. This includes the
accepted odd/odd simple-zero test and does not bound the number of
possible origins.

When Q=1, put mu=delta/tau+P/(2t), M=int_0^t mu,

    h_n=t^alpha_n |b0|^(-1/2) exp(-(n+1)M),
    w=t^(-P)exp(2M)=h_n/h_(n+2).

The COMPLETE first forced row then requires

    J_h+2R_h/[(n+1)(n+3)]=0,
    J_h=Res_0 [(w/tau)(d_1-d_2+B)],
    R_h=Res_0 [(w/tau)R].

B,R are the full pointwise expressions in STATEMENT.md; their pole
orders are at most2, and P+h+2 is a valid common residue pole bound.
Two different actual real origins force J_h=R_h=0. If h>1 this is only
necessary: the smooth raw forcing must also be divisible by t^(h-1),
equivalently its excess negative powers must vanish before the residue
is tested. Residue vanishing alone is never used as sufficiency.

First delayed arrow beyond this accepted whole theorem: when the reduced ratio
has Q=3, the intermediate n+2,n+4 equations determine unique smooth
forced germs, and the next new resonant load is at total degree n+8.
Its complete evaluated physical source and two-origin effect are the
separate delayed-block task, not premises of this finite-order result.
Simultaneously flat tau and delta remain uncovered.

The separate Q3_EVALUATED_GERM.md now gives, on its stated finite-jet
class through order P+13, the candidate all-origin formula

    Ob_n=S/(P kappa0^2)
              [-6D5+18k^2 xi/((n+1)(n+7))], n=6r+2.

With S!=0 and (xi,D5)!=(0,0), at most one actual origin can satisfy it,
contradicting the two-phase requirement. This new Q=3 body is outside
the native release and remains AUTHOR_UNVERIFIED. Controlling the
complete functional without these finite-jet conditions is still open.
