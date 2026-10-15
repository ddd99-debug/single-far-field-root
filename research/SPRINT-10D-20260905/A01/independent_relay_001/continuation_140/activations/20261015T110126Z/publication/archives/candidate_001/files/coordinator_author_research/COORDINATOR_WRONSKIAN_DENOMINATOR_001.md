# Actual denominator: Wronskian plus the fixed physical DtN quotient

Unaccepted coordinator bridge for independent author checking. It may avoid proving a sign-dominant Hankel sum at xi0.

The coarse P1 coefficient bound alone is not enough for the desired global angular exponential type. Even |I_n|<=C^n/n! combined only with a polynomial 1/|R_n^+(xi0)| may lose that factorial against outgoing Hankel polynomial growth. A second factorial can come from an EXACT radial Wronskian.

Let I_n(xi)=integral_-1^1 exp(i kappa xi eta) S_n(eta)d eta, with S_n(-1)=(-1)^n S_n(1). For each fixed n, two integrations by parts at real xi->infinity identify its incoming coefficient:

    I_n(xi)=[S_n(1)e^(i kappa xi)-S_n(-1)e^(-i kappa xi)]/(i kappa xi)+O_n(xi^-2).

Let R_n^+~e^(i kappa xi)/xi, with the corresponding differentiated asymptotic. Since both solve the same radial ODE, their conserved bilinear Wronskian obeys

    (xi^2-1)[I_n (R_n^+)' - I_n' R_n^+] = -2 S_n(-1).

Please check the sign; its modulus is 2|S_n(1)|. Fixed-n asymptotics here identify an exact identity for each n; they are NOT used as an all-n tail bound.

Put L_n=(R_n^+)'(xi0)/R_n^+(xi0). The actual fixed-boundary DtN estimate gives |L_n|<=C(n+1) at this fixed geometry, without division by I_n. Then

    2|S_n(1)| = (xi0^2-1)|R_n^+(xi0)| |I_n(xi0)L_n-I_n'(xi0)|,

so

    1/|R_n^+(xi0)| <= (xi0^2-1)[C(n+1)|I_n(xi0)|+|I_n'(xi0)|]/[2|S_n(1)|].

If your stronger banded estimates prove |I_n|+|I_n'|<=C_0 C_1^n (n+1)^q/n! and an endpoint lower bound |S_n(1)|>=c C_2^-n (a polynomial lower bound is stronger), this supplies the needed factorial outgoing-amplitude bound. The actual scattering coefficient I_n(xi0)/R_n^+(xi0) then has TWO factorials. This uses the physical DtN quotient, not a free loading or an unproved uniform denominator.

For the endpoint bound, a possible direct banded route is to orient the dominant Legendre coefficient positive. The eigenvalue gap O(n) and bounded V give the central coefficient 1+O(kappa^4/n^2). Low/high factorial coefficient tails weighted by e_l(1)=sqrt((2l+1)/2) may give |S_n(1)-e_n(1)|<=C kappa^2/sqrt(n), hence |S_n(1)|>=c sqrt(n) for large n; finite remaining n are nonzero by the regular-singular initial recursion. Do not assume this from mere L2 closeness: pay the weighted endpoint tails.

Once the normalized outgoing Bessel transform is bounded by C C_3^n n!/|xi| after extracting e^(i kappa xi), uniformly for |xi|>=R_* in the full exterior annulus, the two factorials and the angular bound M^n exp(C M) give

    |e^(-i kappa xi)S_out(xi,eta)| <= C/|xi| exp(C(1+|eta|)).

The same actual coefficient-reflected bound must hold for the sharp companion. This would give BOTH local fiber compactness via the product=1 and the linear phase bound, then enable the compact-segment comparison. All uniform Bessel-transform estimates, endpoint lower bounds, DtN norm assumptions and sharp-domain statements still require complete proof; this note is not acceptance.
