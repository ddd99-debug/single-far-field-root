# A001: exact physical derivative and the first unpaid bound

AUTHOR, HISTORY_AWARE, RH_MODE=RETHLAS_ONLY. Same parent mathematical object c018_topology/T020. This is an early research draft, preserved before subsequent repair. No service, peer, or verifier acceptance is asserted.

The common frame is results/c018_topology/T020/ACTUAL_RESIDUAL_AND_FRAME.md, read completely. Work in its uncentered chart; the denominator zeta_* is fixed. Define the actual normalized field

    V_s = exp(-i chi_s) U_{A_s}[I_s] / zeta_*,
    f_s = [(1-t_s)(m+zeta_s h)+t_s exp(-i chi_s)p]/zeta_*.

Linearity of the current actual exterior solver gives V_s=U_{A_s}[f_s]. Thus Rpred(s)=V_s(b_s), with b_s the complete current outer embedding. This absorbs the varying diagnostic phase exactly; it does not freeze it. The scattered part alone is outgoing, and (partial_r-Lambda_out)V_s=(partial_r-Lambda_out)f_s on a fixed enclosing sphere.

For a REAL linear chart predictor, t_s=t0+s, u_s=u_*+alpha s, chi_s=chi_*+omega s, the complete source derivatives are

    f1 = [-m-zeta_s h+(1-t_s)alpha h
                      +exp(-i chi_s)(1-i omega t_s)p]/zeta_*,
    f2 = [-2 alpha h+exp(-i chi_s)(-2i omega-omega^2 t_s)p]/zeta_*,
    f3 = exp(-i chi_s)(-3 omega^2+i omega^3 t_s)p/zeta_*.

The zero third derivative of the auxiliary polynomial is an exact source-specific cancellation. It does not remove any moving-field derivative below.

Let a_s,b_s be the actual inner/outer parametrizations. At the CURRENT s write A_j=d_s^j a_s, B_j=d_s^j b_s, and V_j the Eulerian s derivatives of the actual V_s. All boundary spatial derivatives use their own fluid-side traces. With P=P_{A_s}, W=U_{A_s},

    V1 = W[f1]+P[g1],  g1=-grad V.A1,
    V2 = W[f2]+P[g2],
    g2=-2 grad V1.A1-D^2 V[A1,A1]-grad V.A2,
    V3 = W[f3]+P[g3],
    g3=-3 grad V2.A1-3 D^2 V1[A1,A1]-3 grad V1.A2
        -D^3 V[A1,A1,A1]-3 D^2 V[A1,A2]-grad V.A3.

These follow by differentiating the exact inner identity V_s(a_s)=0 three times; they retain current P, complete harmonic tails, source mixes, tangential transport and chart acceleration. On the outer wall the exact third derivative is

    Rpred''' = Tr_B V3+3 grad V2.B1+3 D^2 V1[B1,B1]
        +3 grad V1.B2+D^3 V[B1,B1,B1]
        +3 D^2 V[B1,B2]+grad V.B3.                 (A001.1)

Consequently, on any common positive-width domain where these derivatives are continuous into Y=A_H^(1/4)(C), regarded as REAL,

    Rpred(s)=s^2 Q2+s^3 Q3(s),
    Q3(s)=(1/2) integral_0^1 (1-r)^2 Rpred'''(rs) dr. (A001.2)

This is an exact integral, not a declared O(s^3) bound. The old graph yields Rpred(0)=Rpred'(0)=0 and Q2=-J_* a_*/2. No new state follows.

FIRST UNPAID PHYSICAL BOUND: a useful uniform positive-width bound for the full expression (A001.1), including P_{A_s}g3, on the specific finite predictor segment and its lawful geometry neighborhood. Old SECTION parameter derivatives do not supply such a bound off that section. In particular a third source derivative bound alone is insufficient. Next test: reconstruct a fixed-domain forward resolvent and separated-fluid-collar estimate, and compare its actual domain and constants with the old coverage; no delta^-15 or delta^-40 inheritance is assumed.

This draft has no finite interval claim beyond a local differentiability hypothesis. Complete source and boundary scope will be specified in the subsequent full derivation. True centering will be applied once after this calculation, using the exact finite translation map, with its derivatives retained.
