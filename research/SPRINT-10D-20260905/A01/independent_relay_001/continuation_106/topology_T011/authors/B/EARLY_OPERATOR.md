# B early actual geometry and operator — AUTHOR_RESEARCH

Requested gpt-6-astra / ultra; fork_context=false; backend UNKNOWN. No descendants. Same T011 memory and Goal link; author does not control Goal. This is an unreviewed author derivation, not P1 or a terminal result.

## Selected competing geometry

Normalize only x=Oy/k, Oe3=d, so the actual incident is exactly p(y)=exp(i y3). Fix focal half-length c>0. Prolate coordinates are

    rho=c sqrt((xi^2-1)(1-eta^2)), z=c xi eta, phi in S1.

For 1<s<t<infinity use the WHOLE solid spheroids

    D_s={rho^2/[c^2(s^2-1)]+z^2/(c^2 s^2)<1}, D_t similarly.

Each is an ellipsoid, hence ball-like with connected whole boundary and exterior. Closure(D_s) lies in D_t; boundaries share no points. E=G_t, while the shell s<xi<t is real fluid for D_s and material for D_t. Never evaluate U_t there. No ports or artificial caps occur. Both pole caps are part of the complete ellipsoid wall. This is distinct from A's Gaussian annular-web and from lead's screen test.

## Source-dependent complete response

Let A_c S_n= -[(1-eta^2)S_n']'+c^2 eta^2 S_n=lambda_n S_n be the regular self-adjoint angular problem, with real L2[-1,1]-orthonormal complete eigenfunctions. The coefficient-one plane has exact angular projections

    P_n(xi)=integral_-1^1 exp(i c xi eta) S_n(eta) d eta.

Integration by parts gives

    [(xi^2-1)P_n']'+(c^2 xi^2-lambda_n)P_n=0.

Each P_n is NONZERO: if identically zero, all polynomial moments of S_n vanish, contradicting polynomial density and ||S_n||=1. The real angular eigenfunction has definite parity, so P_n has a fixed real or imaginary phase. This proves that every separated degree is physically excited; no finite truncation is used.

Let H_n be the outgoing radial solution normalized by H_n(xi)~exp(i c xi)/xi. Its conserved imaginary flux is c, hence H_n(s) never vanishes for real s>1. Projecting the actual unique sound-soft solution gives in every degree

    (U_s)_n(xi)=P_n(xi)-[P_n(s)/H_n(s)]H_n(xi).

Its incoming coefficient is nonzero and fixed by P_n. The outgoing/incoming reflection factor is -conj(H_n(s))/H_n(s), modulus one. Real geometry cannot assign arbitrary complex loads. Interior resonances are not deleted.

The complete boundary area is c^2 sqrt((s^2-eta^2)(s^2-1)) d eta d phi; physical normal is sqrt(s^2-1)/(c sqrt(s^2-eta^2)) partial_xi. These weights must not be dropped from conormal or energy identities.

## First nonautomatic test

If U_s also vanished on the whole xi=t wall, each nonzero radial projection would have two zero endpoints. Its exact energy identity is

    integral_s^t [(xi^2-1)|u_n'|^2+(lambda_n-c^2 xi^2)|u_n|^2] d xi=0.

The min-max bound lambda_n>=n(n+1) makes this impossible for every n with n(n+1)>c^2 t^2. Because the actual unit plane excites all such degrees, this is a strict fixed-p mechanism test, not an eigenvalue tuning or finite-mode residual test. Full derivation and convergence accounting are being completed.

## Feedback diagnostic and exact gap

For any actual outgoing w source-free throughout G_s, the whole-device Dirichlet response satisfies S_Ds[w]=-w there by uniqueness. Thus replacing the remote-only response by the whole connected-device response in p+w+S_Ds[p+w] cancels w exactly; it does not create a small feedback operator. The remaining response is the actual U_s[p], tested above.

This excludes a double-confocal-wall design only. It does not exclude a different second wall, nonconfocal spheroids, or A's nonseparable Gaussian-web response. The first extension gap is a source-dependent estimate for coupled infinite angular degrees after loss of confocal separation. No such estimate is claimed.

Previous handle/plate seed-trace screening is retained as preparation only because the lead is independently covering X_L and annular-screen trace costs. No numerical scattering, scan, model test, verification request or descendants were used.
