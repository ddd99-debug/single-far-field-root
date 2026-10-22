# C110 B003 — continued actual seed test

AUTHOR / HISTORY_AWARE / RETHLAS_ONLY. Requested gpt-6-astra/ultra; backend UNKNOWN. This record supersedes the readiness-to-return state of the earlier B AUTHOR_REPORT and STATE_DELTA, without changing those historical files. Human steering requires a new actual seed calculation. B002 is retained as an OLD_SECTION consequence only. No review or acceptance is inferred from lead discussion.

## Object, frozen dependencies, and exact interface

The object is the original complete C095 spherical seed core, not the moving core at positive t. Frozen definitions and proofs: inputs/c108/C095/manuscript/appendices/infinite_inverse.tex and certificate.tex. Full original precursor records, read in this continuation: results/c018_topology/T010/authors/B/COMPLETE_SEED_AND_DERIVATIVE.md and SHARP_CHORD_COMPARISON_002.md. The C107 copies were also read; they are duplicate exposure, not new results. Full old CERT output: inputs/c107/corpus_text/edeab0b345048d2121f72d57f61c235d389b51f7.txt. All these paths are relative to the current generation workspace, and are read-only.

Put a=-pi+sqrt(pi^2+(-15+sqrt(160pi^2-375))/4), b=a+2pi, gamma=-a^-2, alpha=-(ab)^-1, beta=-1/(b^2 E3), v=1/10. H_l=j_l+i y_l, E_l=H_l(b)/H_l(a), er=diag Re E_l, ei=diag Im E_l. M is the full unnormalized Legendre multiplication matrix of P3, with all four entries per column specified in the frozen appendix. The real parameter is u in I=[2/25,9/100].

    A=alpha ei+v(alpha er M-beta M er)
      +u(alpha ei M+beta M ei)+(u^2+v^2)beta M ei M,
    f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)], g0=f, g1=-i f,
    r_j=gamma^-1[alpha Im g_j+u beta M Im g_j-v beta M Re g_j].

With the old nonzero row denominators frozen at u=17/200, T=Dstar^-1 P_high A, V_j=Dstar^-1 P_high r_j, L=P12 A, h_j=T^-1 V_j, the actual core is C_j=L h_j-P12 r_j. P_high selects ALL rows l>=3. No infinite backward/forward feedback is deleted; row zero vanishes only by the seed's proved exact identity. Phase chi uses C(u)(cos chi,sin chi).

Derivatives are computed through the complete inverse:

    A'=alpha ei M+beta M ei+2u beta M ei M; A''=2beta M ei M;
    r_j'=gamma^-1 beta M Im g_j; r_j''=0;
    h_j'=T^-1 Dstar^-1 P_high(r_j'-A'h_j);
    h_j''=T^-1 Dstar^-1 P_high(-A''h_j-2A'h_j');
    C_j'=P12(A'h_j+Ah_j'-r_j');
    C_j''=P12(A''h_j+2A'h_j'+Ah_j'').

These are a computable interface, not a new sign or root-order result. The old endpoints are exact enclosures of the complete C, not enclosures of its derivatives.

## Predecessor boundary; explicitly no novelty claim

T010 B already proves the derivative tail 64rho_n/300rho_n/3G_n, radius .001 seed analyticity, finite-order sign-changing roots, the failure 8.61184e9>1.89092e9 of the uniform entry curvature bound, and the exact signed whole-inverse chord test. None is new in B003.

Let x=u-.085, h=.005, r=h^2-x^2, hbar_j the chord of the TRUE endpoint high solutions, hslope_j its slope, and T=T0+xT1+x^2T2. Then W_j=T1 hslope_j+T2 hbar_j, K_j=L T^-1W_j-L1 hslope_j-L2 hbar_j, and C=Cbar+rK. Put G=det(K0,Cbar1)+det(Cbar0,K1), D=det(K0,K1). The unresolved signed derivative correction is -2xG+rG'-4xrD+r^2D'. Its magnitude below 7,000,000 would imply F'= (det C)'<0. The tail of the differentiated source W above row35 already has the old tiny bound; the signed low pairing through the WHOLE inverse remains.

## Current bounded test

Investigate a physical signed structure of this actual pencil, and whether rank C=1 at an odd-order root can be established without asserting simplicity. Any new result must include actual low-mode algebra and retain T^-1. The old endpoint arrays/preconditioner are defined by the old source but not serialized in CERT; that fact does not make the mathematical object undefined. No numerical solve, scan, interval exhaustion, or new variant is authorized or initiated.

NATIVE_MEMORY_UNAVAILABLE remains as recorded in EXECUTION_RECEIPT_000. No new memory request or bypass. This continuation is ordinary append-only author text in B.
