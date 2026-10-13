# Full-source two-origin comparison: first formula

Stage11 B03, 2026-10-13. PHAROS. AUTHOR_UNVERIFIED.

The reference and exact finite-jet class has the complete necessary
functional, for every n in {2,8,14,...},

    C_n=S/(P kappa0^2)[-6D5+18k^2 xi/((n+1)(n+7))].

Its paid divided difference is

    (C_n-C_m)/(n-m)
      =-18k^2 xi S/(P kappa0^2)
        *(n+m+8)/[(n+1)(n+7)(m+1)(m+7)].

The common wall terms cancel only AFTER the full forced responses and
residue have been included. The evaluated-plus-finite-jet proof is
being frozen as ONE whole candidate in STATEMENT.md and PROOF.md.

For general simple-zero Q=3 geometry set h_n=t^alpha_n/m_n,
A_l=tau partial_t+2l delta, I_l=A_l^(-1), l=1,2, and
R(g)=Res_0[t^(-P)exp(6M)g/tau]. The inverses are the unique inverses
on finite Laurent-smooth germs. Let B_lj(n) be the complete linear
source column from a free sine at degree n+2j to row n+2l+2, with
every intervening zero-coordinate particular section propagated.
The fully eliminated load has the exact four-word form

    n C_n=R{B_30 1-r1 B_31 I1 B_10 1-r2 B_32 I2 B_20 1
                      +r1 r2 B_32 I2 B_21 I1 B_10 1},
    r1=(n+3)/(n+2), r2=(n+5)/(n+4).

The next body specifies every B column as a finite sum of explicit
wall/bulk operator paths, then separates their rational n factors.
This first formula is not by itself a two-origin exclusion.

Original-pair chain: equal far fields -> two actual distinct origins
and C_n=C_m=0 -> desired nonzero divided difference. The first unpaid
general arrow is a sign or other nonvanishing constraint on the FULL
last expression. The planned finite coefficient sign test must cover
every coefficient, including high powers of n; a small finite-jet
error alone is not a uniform all-origin bound.
