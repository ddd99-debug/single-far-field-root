# Fifth-wall coupling in the C076 circular collar

Author max2; stage 20261011T061631Z, round 7. Execution backend PHAROS.
Status: UNVERIFIED AUTHOR DERIVATION, not a fact or a uniqueness theorem.
No verifier turn has been assigned. The fixed CB target and all original
physical walls, sources, hidden fluid and resonant kernels are retained.

## Exact diagnostic and scope

Use precisely C076's inward radial circular chart:
gamma(theta)=o+R(cos(theta)e_x+sin(theta)e_y), e_1=-e_r,
e_2=a, s=R theta, kappa=1/R, h=1-kappa X>0. The actual
common-fluid sector is between v_1=(1,0) and
v_2=(cos(alpha),sin(alpha)), alpha=pi/3 or 2pi/3, and its entire
small collar is exposed to the common unbounded exterior. The two
local sheets are the only sheets in this tube, with their original
one-sided material/fluid labels. Put w_i=Jv_i,
eta=cos(3 alpha), zeta=sin(alpha)>0. The diagnostic changes the exact
rotational-sheet hypothesis, not the circle, tangent planes or first
resonance:

f_i(theta,t)=a_i t^4+g_i(theta)t^5+c_i t^6+d_i t^7+O(t^8),

where a_i,c_i,d_i are real constants, D=a_2-eta a_1<0, and
g_i(theta)=epsilon_i cos(r theta), r a positive integer. The remainder
is smooth and may depend on theta; it does not enter the calculation
below. All second and third wall coefficients vanish. Coefficients
are Taylor coefficients, not un-divided derivatives. No matching pair
or global obstacle construction is claimed. A robust smaller sector
still gives actual full circular fluid orbits, but Fourier averaging
no longer preserves zero trace on either varying wall.

Let V=h^(1/2)U and suppose its common smooth formal normal jet has
least nonzero degree n, a positive multiple of 3. Write V_n=A(theta)H_n,
H_j=Im(X+iY)^j, C_j=Re(X+iY)^j, and T=X^2+Y^2. Put
sigma=cos(n alpha), L=partial_s^2+kappa^2/4 and
c_n=8(n+1)(n+2)/(kappa zeta). The exact conjugated PDE is

Delta_perp V+k^2 V+(1-kappa X)^(-2) L V=0.

Its COMPLETE coefficient recurrence is

Delta_perp V_j=-k^2 V_(j-2)
 -sum_(ell=0)^(j-2-n) (ell+1)kappa^ell X^ell L V_(j-2-ell).

The other half of the recurrence is, for each i separately,

V_j(v_i)=-[t^j]sum_(l<j)V_l(theta,t v_i+f_i(theta,t)w_i).

These equations are finite Taylor identities, not convergence or
existence assertions. This is the specialization of the complete
C075 coefficient extraction, and will also be proved directly in
the final candidate by expanding h^(-2) and both actual zero traces.

## First resonance and free coefficient

The first equations give V_(n+1)=0,
V_(n+2)=-(k^2+L)A T H_n/[4(n+1)], and

L A=c_n D A=:lambda A.

Set J_n=k^2+lambda and

P_3=-kappa lambda [T H_(n+1)/(4(n+2))
                     +T^2 H_(n-1)/(8(n+1))]-n a_1 C_(n+3).

Then V_(n+3)=A P_3+B(theta)H_(n+3). This DEFINES the gauge for B;
it differs from the zero-linear-Y convention by a multiple of A.
At this stage B is a free smooth periodic coefficient. It is not
free in the complete recurrence.

For nonzero periodic A, b=-8D/(kappa^3 zeta)>0 and

A=A_+ exp(im theta)+A_- exp(-im theta),
m^2=1/4+b(n+1)(n+2), m a positive integer.

This relation constrains the leading coefficient only. Without exact
rotational sheets it does not constrain every angular coefficient of U.

## First actual coupling, at degree n+4

For Q_4 below, Delta_perp Q_4=J_n^2 T H_n/[4(n+1)]
-3 kappa^2 lambda X^2 H_n and Q_4(v_1)=Q_4(v_2)=0:

Q_4=J_n^2 T^2 H_n/[32(n+1)(n+2)]
 -3 kappa^2 lambda [T H_(n+2)/(16(n+3))
                     +T^2 H_n/(16(n+2))
                     +T^3 H_(n-2)/(48(n+1))]
 -kappa^2 lambda n H_(n+4)/[8(n+1)(n+3)].

Both zero-wall conditions are exactly

V_(n+4)(v_1)=-n g_1 A,
V_(n+4)(v_2)=-n sigma g_2 A.

Consequently the unique coefficient is

V_(n+4)=A Q_4-n A[g_1 C_(n+4)
                  +(g_2+g_1/2)H_(n+4)/(eta zeta)].

No B occurs here: the PDE uses degrees at most n+2, and the first
wall displacement raises normal degree by three. For g_1=0,
g_2=epsilon cos(r theta), the new H_(n+4) coefficient at frequency
m+q is exactly -n epsilon A_m/(2 eta zeta), q=+r or -r.
If input frequencies collide, their contributions are added.

## Next resonance: where B is actually constrained

The nonresonant degree n+5 is uniquely solved by the displayed full
recurrence. It does not enter either the PDE or wall equations at
degree n+6, because f_i starts at degree four. Set

t_1=partial_(w_1)P_3(v_1)
   =-kappa lambda n(3n+5)/[8(n+1)(n+2)],
partial_(w_2)P_3(v_2)=sigma cos(alpha)t_1.

At degree n+6, BOTH exact wall values are

b_1=-n d_1 A-a_1[t_1 A+(n+3)B]+n g_1 J_n A/[4(n+1)],
b_2=-n sigma d_2 A
    -a_2[sigma cos(alpha)t_1 A+(n+3)eta sigma B]
    +n sigma g_2 J_n A/[4(n+1)].

The quadratic substitution from the leading coefficient is zero
because partial_(w_i)^2 H_n(v_i)=0. The sixth wall jet multiplies
V_(n+1)=0. There is no missing g_i derivative in a zero-wall value;
those derivatives enter through L in the PDE.

Let T_j=L-c_j D. The residual caused by B is exactly

eta sigma (n+3)kappa zeta/[8(n+4)(n+5)] * T_(n+3)B.

Put g=g_2-g_1. The additional residual caused by the fifth jets is

R_g=n sigma/4 [g J_n A/(n+1)-(k^2+L)(g A)/(n+5)].

Indeed the new part of V_(n+4) is harmonic, so a particular solution
at degree n+6 is -T(k^2+L)delta V_(n+4)/[4(n+5)]. Its two ray
values are n sigma_i (k^2+L)(g_i A)/[4(n+5)], whereas the required
new values are n sigma_i g_i J_n A/[4(n+1)]. This proves the
formula with both walls, including derivative terms.

Thus the exact B equation takes the form

T_(n+3) B=F_0 A+
 2n(n+4)/[kappa eta zeta(n+3)]
 *[g'' A+2g' A'-4g J_n A/(n+1)],

where primes mean s derivatives and the rotational background scalar
F_0 will be recorded explicitly, rather than silently set to zero.
At degree n+6 a NEW harmonic coefficient C(theta)H_(n+6) is free;
it faces the degree n+9 condition. Homogeneous periodic solutions of
T_(n+3)B=0 must also remain in B.

For an input A_m exp(im theta), a fifth-jet coefficient g_q exp(iq theta)
forces the output B_(m+q), whenever its denominator is nonzero, by

B_(m+q) = g_q A_m * 2n(n+4)/[kappa eta zeta(n+3)]
 *[-2m q-q^2+4b(n+2)-4(k/kappa)^2/(n+1)]
 /[6b(n+3)-2m q-q^2].

This is the coupling contribution; background and homogeneous terms
are retained separately. If the denominator is zero, the numerator
times g_q A_m is part of the periodic solvability condition, NOT an
allowance to divide. Multiple coincident forcings must first be summed.

## First unpaid bound

The early recurrence already has unbounded-in-n shifted jet
coefficients. This by itself is NOT a refutation of every deformed
restriction space: derivatives of bounded composition operators can
be unbounded, and Fourier support alone is insufficient. Nor does a
formally free B imply existence of a convergent germ with arbitrary B.
The precise remaining question is a fixed angular synthesis map for
ACTUAL convergent germs, with uniform operator estimates across all
admissible n and all meridian slices, retaining later resonance kernels.
Main's compact/analytic-smoothing consumer is an unverified conditional
argument; these equations have not supplied its producer hypothesis.

## Source reading performed

C075 SUBMITTED_PROOF_REQ2: new dependent-forcing and finite-zero sections,
the carried statement, actual-common-jet/operator proof, and COMPLETE
general recurrence (lines 207-285). Other orthogonal branches are not
carrying this calculation. C076 SUBMITTED_STATEMENT and complete proof
new sections 1-7 plus BOTH carrying appendices read. C084 exact Part I
statement and COMPLETE proof module I (sections 0-8) read for comparison.
Accepted fact 9f9202935386ed39 retrieved with proof and its local algebra
read; no assertion that C075/C076/C084 historical text is a current fact.
Current task packet and all four ordered companions, PROBLEM verbatim,
LIVE_STAGE, guidance and both operator notes read. No external theorem
or historical verdict is used as a black box in this algebraic probe.
