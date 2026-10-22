# Operator derivation: quantitative cost of separating the two complete actual wall sources

STATUS: UNVERIFIED_INTERMEDIATE_DERIVATION / no native acceptance / no general N, X, CB or SC theorem.
Targeted historical comparison: FULL C125 candidate002 STATEMENT.md and PROOF.md at 35219379611d7b9d278a77239e939e99072511fc were read. Its section8 proves exact REAL scalar localization rigidity, with general chi, and explicitly does not claim an approximate commutator bound. The estimate below uses wall-constant (or uniformly near-wall-constant) chi, possibly complex. It is elementary whole-source Fourier testing; wider novelty is UNKNOWN. Do not repeat it as a new two-wall matching constraint.

## Actual geometry and retained sources

Keep the actual distinct same-unit-plane CB pair at fixed k,d. Extend U_j by zero only in its OWN material and call the resulting mathematical H1loc field W_j. Set V=W1-W2. Rellich on the common unbounded exterior gives compact support of V, without declaring equality in any hidden common fluid. With L=Delta+k^2 and material-outward q_j,
    L V = q_1 delta_Gamma1 - q_2 delta_Gamma2.
The full outgoing mathematical field W_j-p=-S_j q_j equals its physical scattered field only on G_j. In the convention s_j(r theta)=e^(ikr)F_j(theta)/(4 pi r)+O(r^-2), define
    A_j(theta)=int_Gammaj e^(-ik theta.y) q_j(y)dS_y=-F_j(theta).
Identical complete complex far fields imply A_1=A_2=A. Moreover ||A||_L2(S2)>0: otherwise outgoing Rellich and continuation in the connected own exterior force s_j=0 there and hence p=0 on the nonempty wall, contrary to |p|=1.

For chi in C_c^infinity(R3;C), retain the entire volume commutator
    C_chi=L(chi V)-chi LV
          =2 grad chi.grad V+(Delta chi)V.
It is an L2 compactly supported function. Let B be ANY fixed ball containing supp V in its interior. No bound on derivatives of chi and no shell nonresonance is assumed.

## Exact identity and lower bound

If chi|Gammaj=b_j for constants b_1,b_2, then for every theta in S2,
    int_B e^(-ik theta.x) C_chi(x)dx=-(b_1-b_2)A(theta).      (1)
Proof: the distribution L(chi V) is compactly supported. Testing it against the entire homogeneous solution e^(-ik theta.x), using a compact cutoff equal1 near its support, gives zero by integration by parts. The remaining two COMPLETE source terms are b_1 A_1-b_2 A_2. This uses all angular directions and the actual source normals, not separated arbitrary densities.

The integral operator T_B h(theta)=int_B e^(-ik theta.x)h(x)dx satisfies
    ||T_B h||_L2(S2) <= sqrt(4 pi |B|)||h||_L2(B)
by Cauchy-Schwarz and integration over the full sphere. Therefore
    ||C_chi||_L2(B) >= |b_1-b_2| ||A||_L2(S2)/sqrt(4 pi |B|). (2)
For a fixed hypothetical pair and b_1!=b_2 the right side is strictly positive. This blocks a sequence of scalar cutoffs with those fixed wall constants from having commutator tending to zero in L2, even if the transition layer shrinks or the multiplier derivatives become large. It makes no geometry-uniform lower claim as obstacles vary or supports escape.

If the walls intersect, continuity already forces b_1=b_2, so the nontrivial wall-separation specialization concerns disjoint walls, including N. There is no attempted construction of a new physical pair.

## Near-constant wall traces; all error terms

For arbitrary constants b_j, put epsilon_j=||chi-b_j||_L-infinity(Gammaj) and Q_j=||q_j||_L1(Gammaj). Then the exact identity is
    T_B C_chi=-(b_1-b_2)A-E_chi,
    E_chi(theta)=int_Gamma1 e^(-ik theta.y)(chi-b_1)q_1
                -int_Gamma2 e^(-ik theta.y)(chi-b_2)q_2.
Consequently
    ||C_chi||_L2(B) >=
    max(0, |b_1-b_2| ||A||_2 - sqrt(4 pi)(epsilon_1 Q_1+epsilon_2 Q_2))
      / sqrt(4 pi |B|).                                     (3)
No source sign or cross-wall interference has been deleted; E_chi is explicitly retained. Smoothness of q on compact walls makes Q_j finite. This is an analytic estimate, with no numerical experiment.

A weaker Sobolev norm also detects the defect if one fixes a slightly larger ball B' and eta in C_c^infinity(B') equal1 near closure B:
    ||T_B C_chi||_2 <= sqrt(4 pi) M_eta,k ||C_chi||_H^-1(B'),
    M_eta,k=sup_theta ||eta exp(-ik theta.x)||_H0^1(B') < infinity.
Thus the right side numerator of(3), divided by sqrt(4 pi)M_eta,k, is a lower bound in H^-1(B'). The dual pairing is bounded because the SAME eta equals1 on every retained source/commutator support. No bare plane is incorrectly used as an H0^1 test.

## What this pays and what it does not

This is a quantitative obstruction to approximate inherited-source separation by a multiplier, at fixed geometry and fixed separation of its wall values. It refines one method boundary of C125; it does not contradict the uncut actual V, for which chi constant on both walls gives zero separation. It does not produce coercivity of the original matching operator, a new restriction on its physical kernel, a positive bridge width, or uniqueness. It allows complex chi only under the stated wall-control hypotheses; it does not extend C125's unrestricted exact real-localization theorem to arbitrary complex chi.

The physical full-source premise already implies(1). Therefore this is a consumer/method limitation, not the new nonautomatic producer sought by the main N route. Its possible use is to price a suggested localization operation BEFORE spending another round on it. Main/worker should search existing facts and sources before considering any scoped submission, and should not inflate fact counts with a duplicate identity.

Dependencies: exact physical representation and compact own-zero-extended difference; full far-field Rellich/own-exterior continuation; elementary Fourier testing and Sobolev duality. C125's finite-boundary-order and whole-support connectedness modules are NOT needed for(1)-(3). No dependence on an unverified general extension of those modules is hidden.
