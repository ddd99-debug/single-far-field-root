# B2-W: actual nonsymmetric rotation-source work and a strict sign countertest

Complete scoped author candidate. Nonauthor review and verifier NOT_SUBMITTED. This diagnoses a failed sign route; it is not a uniqueness or nonuniqueness result for CB/SC. The first packet remains unchanged.

## Physical hypotheses and exact definitions

Fix k>0, d in S², and p(x)=exp(ik d·x), coefficient one. Let D1,D2 be bounded smooth one-sided materials with connected own exteriors, with cl(D1) compactly contained in D2. All of their actual walls are sound soft. Let Uj=p+sj be the actual Helmholtz fields in Gj, sj alone outgoing, with sj(t theta)=exp(ikt)fj(theta)/(4pi t)+O(t^-2). Define qj=partial_nu_j Uj on Gamma_j, nu_j outward from material. No far-field equality is assumed in the following statements.

Let Vj equal Uj on Gj and zero on Dj, and w=V1-V2. Choose an origin, a rotation Q by2pi/N about an axis through that origin, an enclosing sphere Sigma_R with cl(D2) inside B_R, and r in {0,...,N-1}. Geometry need not be Q-invariant. Write

    P_r=(1/N)sum_{j=0}^{N-1} exp(-2pi i rj/N) (pullback by Q^j),
    mu_r=min_{ell in Z}|r+ell N|,  W=P_r w,
    B_r=int_Gamma2 q2 conj(W)-int_Gamma1 q1 conj(W).

B_r is complex. Its real and imaginary parts must be distinguished.

## statement

1. The exact global distribution equation is

       (Delta+k²)w=q1 delta_Gamma1-q2 delta_Gamma2.

   It retains both physical source densities and every rotated wall after projection. The field w is outgoing outside the outer material, where it equals s1-s2.

2. With v=W|Sigma_R and the complete outgoing sphere DtN Lambda_R_out,

       B_r=int_BR(|grad W|²-k²|W|²)-<Lambda_R_out v,v>,
       Re B_r >= (mu_r²/R²-k²)||W||²_L2(BR)+(1/R)||v||²_L2(Sigma_R),
       Im B_r = -k ||P_r(f1-f2)||²_L2(S²)/(16pi²).

   There is no angular truncation and no omitted resonance. In particular Re B_r>0 if mu_r>kR and P_r(q1delta_Gamma1-q2delta_Gamma2) is nonzero inside B_R.

3. For EVERY prescribed k>0 and d, the following exact finite nonsymmetric SC pair satisfies that strict inequality with N=64, r=32 and R=17/k:

       c1=(3,0,0)/k,       a1=(1,2,3/2)/k,
       c2=(-1,1,1/2)/k,    a2=(10,12,15)/k,
       Dj={x:sum_i ((x_i-cj_i)/aj_i)^2<1}.

   The pair has no common nonidentity rigid symmetry. The full walls have gap at least3.5/k. Their ACTUAL fixed-plane fields obey

       Re B_32 >= (735/289)k² ||P_32 w||²_L2(B_(17/k))
                         +(k/17)||P_32 w||²_L2(Sigma_(17/k)) >0.

   This is an admissible physical countertest to the unconditional claim that nesting and fixed-plane loading force nonpositive real rotation-source work. No qj is freely chosen. It is not an assumed equal-data pair, and the theorem makes no far-field equality/non-equality decision for this pair.

4. Exactly summing all N character works gives

       sum_r B_r=int_Gamma2 q2 conj(F),  F=U1|Gamma2.

   If the original complete far fields agree, F=0 and every B_r is real; their sum is zero. For the displayed geometry every rotated-source sector is nonzero, so the29 sectors with mu_r>17 have strictly positive real work. Hypothetical data equality would require their exact cancellation by the remaining35 sectors. This is a compatibility requirement, not a contradiction.

## Scope and first open arrow

The false unconditional sign shortcut is rejected. A theorem asserting an additional opposite sign ONLY under data equality is not refuted by this unmatched physical test. The one open arrow is to bound the total low-sector work under original-plane data equality strongly enough to prevent its negative compensation of the positive high-sector work. No such estimate is supplied.

All claims are analytic, not numerical. Standard outgoing-sphere identities are derived in PROOF.md and checked against DLMF10.49. Neither C033 contact rigidity, E, C096 T, nor known continuous-axis uniqueness supplies a new mechanism here. CB and SC remain UNRESOLVED.
