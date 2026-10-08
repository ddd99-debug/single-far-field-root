# A — exact angular calculation and current blocker

Object: J034/v1, c=2, A=L+4 mu^2, original p=exp(i y3). AUTHOR_RESEARCH only. Requested model gpt-6-astra, reasoning effort ultra; dispatch record confirms these arguments, runtime backend UNKNOWN. No descendants. Role A writes only this directory.

All four T035 task/binding inputs and all three mandatory T034 sources have been read completely, with the truncated C005 and B008 ending reread explicitly. Complete T025 review_packet005 PROOF_A, ENDPOINT_DETAIL_A, STATEMENT_A, DEPENDENCIES_AND_DELTA_A and SOURCE_BINDINGS were also read; no verdict is used.

The unnormalized ordinary Legendre matrix is rational. With w_l=2/(2l+1), its diagonal is

 D_l=l(l+1)+4[(l+1)^2/((2l+1)(2l+3))+l^2/((2l+1)(2l-1))].

Its row l+2, column l entry is B_l=4(l+1)(l+2)/((2l+1)(2l+3)); its row l, column l+2 entry is C_l=4(l+1)(l+2)/((2l+5)(2l+3)). Thus w_(l+2)B_l=w_l C_l. In particular D_0=4/3, B_0=8/3, C_0=8/15, and D_2=170/21. The next even spectral interval begins at6, whereas the ground eigenvalue is at most4; the odd ground interval is[2,6] and its next neighbor begins12. These are full-operator min-max gaps, not finite-section gaps.

Selected error mechanism, before selecting order: for ANY rational finite polynomial v of unit L2 norm and rational center m, let rho=||(A-m)v||, including the escaped degree M+2 coefficient. If rho is smaller than the separation from all other full same-parity spectral intervals, the residual theorem isolates the actual eigenvalue. If g is the distance of m to all those other intervals, the corresponding unit eigenfunction S can be signed so ||S-v||<=2rho/g. Since L(S-v)=lambda(S-v)+(lambda-m)v-4mu^2(S-v)-(A-m)v,

 |S(1)-v(1)| <= ||(1+L)(S-v)|| <= (lambda+5)2rho/g+2rho.

The endpoint bound uses sum_l (2l+1)/(2(1+l(l+1))^2)<=1. This pays the infinite endpoint and normalization error without substituting a floating eigenvector. Also |I_S(xi)-I_v(xi)|<=sqrt(2)2rho/g for each of the actual xi=5/4,3.

Implementation next: a single modest parity section through degree32/33, actual modes n=0,...,11, rational Sturm bisection and rational resolvent reconstruction anchored at u_n=1. This order follows the full residual bound above and is not a geometry/sign scan. Actual residuals, not presumed convergence, decide whether it is useful. Exact spherical-Bessel Taylor intervals will evaluate the same plane projections at z=5/2,6.

First blocker for the full phase certificate: angular data alone do not enclose the two outgoing radial denominators or the sum over all spheroidal modes. Lead owns the outgoing-series proof and B owns the complete remaining tails. This file makes no claim that Theta is signed.
