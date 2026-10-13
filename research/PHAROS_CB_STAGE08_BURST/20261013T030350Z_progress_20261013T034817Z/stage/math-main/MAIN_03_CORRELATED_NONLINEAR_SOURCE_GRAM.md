# Correlated finite angular source tests in the full nested shell

Main derivation, 2026-10-13T03:48UTC. UNVERIFIED advice. E2's current
whole nonlinear angular-load manuscript is the exposed entrance; its
amplitude-measure, H^-1 and full-shell annihilation claims must stand in
their own complete proof. No accepted or novel theorem is asserted here.

Fix the original strictly nested pair, k,d,p=exp(ik d.x), its actual
inner-exterior field U, shell Omega, complete q,r and entire complex
Dirichlet eigenspace E. Put rho=|U| and alpha=Im(dU/U) where U is nonzero.
The finite positive measure is dA=rho|alpha|^2 dx, with its integrable
zero-set interpretation supplied by E2's amplitude calculation. Its
total mass is A0. Weighted pairings use int conjugate(f)g dA.

For odd integers m with |m|>=3 define g_m=exp(im arg U) off U=0;
its values on the zero set do not affect these pairings. E2 gives

  f_m=rho g_m |alpha|^2,  int conjugate(e)f_m=0 for every e in E,
  b_m=int conjugate(p)g_m dA=B_m/(m^2-1),                 (M3.1)

where the complete boundary moment is

  B_m=int_Gamma- conjugate(p)|q|exp(im arg q)
       -int_Gamma+ conjugate(p)|r|exp(im arg r).

The minus sign includes the outer shell conormal and odd parity.
No q/r density is freely chosen. All shell modes are retained.

## 1. The whole finite Gram inequality

Let P_E^A be the weighted projection onto the entire E, define
p0=p-P_E^A p and C_p=||p0||_A^2>0, and take any finite set I of distinct
odd integers of absolute value at least three. Form

  H_mn=int conjugate(g_m)g_n dA, m,n in I.

For coefficients c, use g_c=sum c_m g_m. Orthogonality in (M3.1) gives
int conjugate(p0)g_c=sum c_m b_m. Therefore, for every scalar z,

  ||z p0+g_c||_A^2
    =|z|^2 C_p+2 Re(conjugate(z) sum c_m b_m)+c*Hc >=0.   (M3.2)

This keeps EVERY cross moment H_mn; replacing H by A0 times an identity
would discard actual correlations. Let b be the row with entries b_m.
Whenever H is positive definite, minimizing (M3.2) over c at z=1 gives

                         b H^-1 b* <= C_p.              (M3.3)

H is indeed positive definite. There is an open subset of Omega on
which U is nonzero and alpha is nonzero. Otherwise the actual U would
have locally constant phase on a fluid open set; real analytic
continuation in the connected original exterior would contradict the
unit plane at infinity. On that subset dA has positive smooth density
and arg U has an interval of values. A finite nonzero Laurent polynomial
cannot vanish on an interval of the unit circle. Thus c*Hc=0 implies c=0.

## 2. Strictness for every finite set, without continuing shell modes

Equality in (M3.3) would give p=e+sum c_m g_m on a nonempty fluid open
set, with e in the full E. Apply L=Delta+k^2 there: Lp=Le=0, hence

                         sum c_m Lg_m=0.                 (M3.4)

Only this nonlinear identity in the actual U is continued; a shell
eigenfunction is NOT presumed to extend to the entire original exterior.
Let M=max_{m in I}|m|, an odd integer. For positive m,
g_m=U^m/(U conjugate(U))^(m/2); for negative m use conjugate(U)^|m|
in the numerator. After two derivatives, multiplication of (M3.4) by
rho^(M+4) clears all denominators. Every remaining power of rho is
even because M and all |m| are odd. The resulting expression is a
real analytic expression in U, conjugate(U) and their derivatives on
the WHOLE original connected exterior, including its zeros. Since it
vanishes on a nonempty open set, real analytic continuation makes it
zero everywhere in that exterior.

At large radius rho is bounded away from zero, and the actual outgoing
layer estimates imply, with derivatives through order two,

             Lg_m=k^2(1-m^2)p^m+O(1/|x|).

Set x=t d and send t to infinity along sequences with kt fixed modulo
2pi. Equation (M3.4) then forces the finite Laurent polynomial
sum c_m(1-m^2)exp(im theta) to vanish for every theta. All coefficients
are zero since |m|>=3. Equality would now give p in E in the weighted
space, contradicting C_p>0. Consequently the COMPLETE finite constraint is

                         b H^-1 b* < C_p.                (M3.5)

This proof uses the unchanged coefficient-one plane, not an extra
incident measurement. The exclusion of m=+/-1 is essential: their
far-field factors 1-m^2 vanish. It also explains why a finite angular
test cannot absorb the physical plane into a full shell mode.

## 3. What has and has not been reduced

(M3.5) is stronger than listing separate |b_m|<sqrt(A0 C_p), because
it retains the exact non-diagonal angular moments and the full resonant
projection. It is still a necessary inequality obeyed by the hypothetical
actual pair. No independent lower bound violating it is available.

Strictness is proved for each FINITE set only. No lower bound uniform
in |I|, no infinite-family inverse bound, and no positive distance to
the closed infinite angular span follow from this argument. Introducing
such a bound would reopen an unpaid analytic/closure arrow. General N,
X, CB and SC remain OPEN. This belongs in the complete nonlinear-source
body if the entrance and strictness withstand review, not a separate
small fact submission or a substitute for original-pair exclusion.
