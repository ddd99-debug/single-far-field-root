# B round2 early checkpoint: actual two-wall source work without symmetry

RH_MODE=RETHLAS_ONLY. Branch C097-B-round2-source-work. Same author/Goal, requested gpt-6-astra/ultra, backend UNKNOWN. First packet is immutable. Read ROOT_CONTRIBUTION_CORRECTION.md and the complete pinned C033 proof; E/T/exposed rational-angle rigidity are historical, not new mechanisms here.

## A concrete finite pair, defined before its actual response is considered

For the fixed k>0 and arbitrary fixed d, let

    c1=(3,0,0)/k,   a1=(1,2,3/2)/k,
    c2=(-1,1,1/2)/k, a2=(10,12,15)/k,
    Dj={x: sum_i ((x_i-cj_i)/aj_i)^2 <1}.

These are smooth triaxial ellipsoid interiors, hence SC. D1 lies in the ball of radius5/k about0, while D2 contains the ball of radius8.5/k and lies in the ball of radius16.5/k. Thus closure nesting has gap at least3.5/k; all walls are real, disjoint and complete. There is no common nonidentity rigid symmetry: any symmetry preserves each center and each distinct principal-axis eigenspace, and the center difference (-4,1,1/2)/k has all components nonzero.

The pair is NOT assumed matched. Let Uj=p+sj be its actual whole-own-exterior field for p=exp(ik d·x), coefficient one, with qj=partial_nu_j Uj. No qj is chosen freely.

## Correct field for an unmatched physical test

Let Vj equal Uj in Gj and zero in Dj, and put w=V1-V2. Since every real wall has zero total trace, Vj and w belong to H1 locally. Globally,

    (Delta+k²)w=q1 delta_Gamma1-q2 delta_Gamma2=:S.

In the shell w=U1. In G2, w=s1-s2, so w is outgoing at infinity. On Gamma2, w=F=U1|Gamma2, which need not vanish. Thus the compact zero-shell extension from round1 must NOT be applied to this unmatched pair. If full data were equal, w would reduce exactly to that compact extension by Rellich.

Fix rotations Q through2pi/N about the z axis, now only an analysis operator, not a geometry symmetry. Let P_r be the exact cyclic projection on R³ and W=P_r w. Its source is P_rS, including every rotated copy of BOTH real walls. Set R=17/k and v=W|Sigma_R. The complete outgoing sphere DtN gives the exact complex work identity

    B_r := int_Gamma2 q2 conj(W)-int_Gamma1 q1 conj(W)
         = int_BR (|grad W|²-k²|W|²) - <Lambda_R_out v,v>.

Every residue-class angular mode m=r+ell N is retained. On BR the angular energy is at least mu_r²/R² ||W||², where mu_r=min|r+ellN|.

## First nonautomatic sign calculation being completed

For real k>0, every spherical Hankel DtN multiplier obeys

    Re[k h_l'(kR)/h_l(kR)] <= -1/R.

This follows from the exact positive-coefficient expression for |z h_l(z)|², and will be derived rather than taken from an unchecked sign convention. Hence

    Re B_r >= (mu_r²/R²-k²)||W||²_L2(BR)+(1/R)||v||²_L2(Sigma_R).

Choose N=64,r=32. Then the first coefficient is (735/289)k²>0. The finite rotated inner ellipsoid surfaces are distinct; an open patch of the original inner wall avoids every other rotated wall. The actual q1 cannot vanish on an entire open patch by zero-Cauchy continuation. Therefore P_32 S is nonzero and W is nonzero. This should give STRICTLY POSITIVE real source work for this admissible nonsymmetric actual pair.

The imaginary identity is Im B_r=-k||f_W||²/(16pi²), so radiation controls a different component of work. A positive real work does not itself settle equality/non-equality of the original full data.

## Scope and first open arrow

The candidate outcome is a strict physical failure of an unconditional nonpositive-work estimate beyond common symmetry. It is not a new CB/SC uniqueness theorem and not a counterexample to uniqueness. A hypothetical estimate that uses full data equality as an additional hypothesis is NOT refuted merely by testing an unmatched pair. The open arrow is an independent original-plane compatibility relation that rules out the positive real work while the radiative imaginary work vanishes. No such relation has yet been established.
