# Herglotz curvature: the exact modified central defect and its sharp growth envelope

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Bounded test at the auxiliary complex-dipole two-sphere base.
No sector asymptotic is extrapolated to the imaginary ray.
No native verdict is a mathematical premise.

## 1. Fixed data, complete boundary equations, and topology

Normalize k=1,d=e_z. Let a<b be the first two positive zeros of j_1.
Put Psi(theta)=theta_x+i theta_y, t=theta_z, U_0=j_1(r)Psi,
p=e^(ix_z), kappa_R=j_1'(R), h_l=j_l+i y_l, and

    tau_l=h_l(b)/h_l(a), sigma_l=Im tau_l, xi=a/b.

The positive m=1 angular basis is

    Psi P_l'(t)=exp(i phi)sqrt(1-t^2)P_l'(t), l>=1,
    N_l=||Psi P_l'||^2=4pi l(l+1)/(2l+1).                (1.1)

Use the complete canonical first-order construction W_p=p+V_p,
with real velocities f_p,R and W_p(R)=-kappa_R Psi f_p,R.
The actual canonical quadratic load is Q_p,R=f_p,R W_p'(R).
Let q_R,l be its imaginary m=1 coefficient in (1.1), and define
the exact existing defect, without replacing any multiplier,

    n_l=Re(tau_l)q_a,l-q_b,l,
    N(t)=sum_(l>=2)n_l P_l'(t).                         (1.2)

The complete first-order, range, and homogeneous-kernel proofs are
carrying sources. In particular sigma_l>0 for every l>=2,
tau_1 is real, and the only all-mode outgoing first-order freedom
is W_p+c i h_1 Psi, c real. These statements use the complete
finite inverse certificate and its analytic infinite tail.

Allow a second incident coefficient v_2, so that the incident path is

    (1-epsilon)U_0+epsilon p+epsilon^2 v_2+o(epsilon^2). (1.3)

At first one may simply assume the common smooth first/second
Eulerian fields and their whole boundary equations. For genuine
radial obstacle paths C^2 in each C^m norm and an incident path
C^2 in local smooth field topology, these equations follow from
the fixed outer-sphere DtN differentiation proof. If the actual
scattered far fields differ by o(epsilon^2), the two outgoing
first coefficients and the two outgoing second coefficients
coincide by Rellich on r>b and extend as common fields on r>=a.
The second common total coefficient is now Z=v_2+Z^s, not a
purely outgoing field.

Writing W^+=p+V for the common additive first field and
r_R=R+epsilon f_R+epsilon^2 g_R+o(epsilon^2), the exact equations are

    W^+(R)=-kappa_R Psi f_R,
    Z^s(R)+v_2(R)+Q_R+kappa_R Psi h_R=0,
    Q_R=f_R (W^+)'(R), h_R=g_R-f_R-f_R^2/R real.         (1.4)

The shift by -f_R in h_R is the interpolation shift from
W=W^+-U_0. Thus (1.4) does not silently use an additive illumination.

Equivalently, if z is the full inner spherical trace of Z^s,
the complete paired boundary system is

    z+v_2(a)+Q_a=-kappa_a Psi h_a,
    diag(tau)z+v_2(b)+Q_b=-kappa_b Psi h_b,              (1.5)

with z smooth and h_a,h_b real smooth on the entire sphere.
For azimuthal amplitudes F_m of either left side, the phase
condition away from the poles is F_m=overline(F_(2-m)); the
quotient by Psi must additionally extend smoothly at both poles.
No sufficiency for the whole paired system is inferred from the
central m=1 equations below. Those equations are necessary and
cannot be cancelled by other azimuthal sectors.

The entire incident v_2 has m=1 part

    v_2^(1)(r,theta)=Psi sum_(l>=1) A_l j_l(r)P_l'(t),
    a_l=Im A_l,
    H_R(t)=sum_(l>=1)A_l j_l(R)P_l'(t),
    I_R(t)=Im_# H_R(t)=[H_R(t)-H_R#(t)]/(2i),           (1.6)

where H#(t)=overline(H(overline(t))). The normalization A_l is
the coefficient in the positive basis (1.1), not an orthonormal
harmonic coefficient.

## 2. The exact incident-to-defect identity

Write the inner m=1 coefficients of Z^s as z_l=C_l+i D_l^z.
Then the central imaginary parts of (1.5) are exactly

    Im z_l=-(q_a,l+j_l(a)a_l),
    Im(tau_l z_l)=-(q_b,l+j_l(b)a_l).                  (2.1)

For l>=2 this is equivalent to

    sigma_l C_l
       =n_l+[Re(tau_l)j_l(a)-j_l(b)]a_l
       =n_l+y_l(a)sigma_l a_l.                        (2.2)

The last identity is exact. Indeed, with j,y at a and J,Y at b,

    Re(tau)=(Jj+Yy)/(j^2+y^2),
    Im(tau)=(Yj-Jy)/(j^2+y^2),

so Re(tau)j-J=y Im(tau). No approximation by y_l(b)/y_l(a)
has been made, and no division by a possibly zero y_l(a) is
needed in (2.2).

Let the completed real diagonal operator R act on the derivative
Legendre expansion by R(P_l')=Re(tau_l)P_l'. The modified defect is

    N_H(t)=sum_(l>=2)[n_l+y_l(a)sigma_l a_l]P_l'(t)
           =N(t)+R I_a(t)-I_b(t).                     (2.3)

There is no missing l=1 term on the right: j_1(a)=j_1(b)=0,
so both its incident traces vanish. The l=1 equation remains

    q_b,1=tau_1 q_a,1,

and Re z_1 is free. More generally the regular incident has zero
degree-one traces at both radii, so it changes none of the finite
annular resonance conditions.

If Z^s is smooth on r>=a, its inner coefficients z_l, and hence
C_l, are rapidly decreasing. The full all-degree bound is

    |sigma_l|<=C (ab)^l/[(2l-1)!!(2l+1)!!], l>=2.       (2.4)

Consequently (2.2), |P_l'(t)|<=l 3^l(1+|t|)^l, and
sum x^l/(l!)^2<=exp(2sqrt(x)) give

    |N_H(t)|<=C_0 exp(C_1 sqrt(1+|t|)), t in C.          (2.5)

This is the exact modified E2 necessity. In particular N itself
need not be E2 when a second incident coefficient is allowed.

Conversely, for the isolated m=1 block the exact smooth outgoing
criterion is that the real numbers

    C_l=n_l/sigma_l+y_l(a)a_l, l>=2,                   (2.6)

are rapidly decreasing, together with the l=1 condition.
The imaginary coefficients are already rapidly decreasing when
the data and v_2 are smooth. The ordinary outgoing spherical
extension then gives Z^s with smooth quotient by Psi in that
block; the remaining real quotient defines its real axial h_R.
This is a statement about the isolated central block only.

## 3. Real-direction Herglotz distributions and the exact coefficient bound

A real-direction distribution Herglotz field here means

    v_2(x)=<mu(omega), exp(i omega.x)>, omega in S^2,    (3.1)

where mu is an arbitrary complex distribution of finite order M
on the real unit sphere. A finite complex measure is the case M=0.
The word real refers to the directions, not to a requirement
that mu itself be real.

Take an order bound

    |<mu,phi>|<=C_mu max_(|w|<=M)||L_w phi||_infinity,   (3.2)

where L_w ranges over words in the three real rotation generators.
These derivatives control the ordinary C^M topology on the compact
sphere, so every finite-order distribution has such a bound after
choosing M and its constant.

Every derivative of exp(i omega.x) in (3.2) is a polynomial in x
of degree at most M, times that same exponential, with bounded
coefficients on S^2. Therefore the exact Paley-Wiener-type estimate
needed here is elementary:

    |v_2(x)|<=C_mu,M(1+||x||)^M exp(||Im x||), x in C^3. (3.3)

The same argument locally uniformly in x, or termwise power-series
differentiation, proves that v_2 is entire on C^3 and solves
(Delta+1)v_2=0. For a measure the stronger estimate is

    |v_2(x)|<=||mu||_TV exp(||Im x||).                  (3.4)

Let Yhat_l1=Psi P_l'/sqrt(N_l), the positive orthonormal m=1
basis. The plane-wave expansion gives exactly

    A_l=(4pi i^l/sqrt(N_l))<mu,overline(Yhat_l1)>.       (3.5)

A uniform all-degree bound is

    |A_l|<=C_mu,M(1+l)^M.                              (3.6)

To verify it without assuming pointwise derivative asymptotics,
on the degree-l harmonic space each rotation generator has
L2 operator norm at most sqrt(l(l+1)), by
-Delta_S=-sum L_j^2. A word of length M has norm at most
[l(l+1)]^(M/2). The addition formula bounds evaluation on that
space by sqrt((2l+1)/(4pi)) times the L2 norm. Thus the C^M
rotation norm of Yhat_l1 is at most C_M(1+l)^(M+1/2).
In (3.5), sqrt(N_l) is comparable to sqrt(l), giving (3.6).
For a finite measure one even has

    |A_l|<=||mu||_TV (2l+1)/sqrt(l(l+1))
                         <=(3/sqrt(2))||mu||_TV.       (3.7)

No analyticity of the density is assumed. The estimates apply
to every finite-order distribution, not only smooth Herglotz
densities.

## 4. The sharp outer mapping bound on the physical complex ray

Let

    theta_T=(sqrt(1+T^2),0,iT), T>=0.                   (4.1)

Then theta_T.theta_T=1,
||theta_T||=sqrt(1+2T^2), and ||Im(R theta_T)||=RT.
The azimuthal projector is the exact real-rotation average

    (P_m v)(x)=(1/(2pi))int_0^(2pi)
                                  exp(-im phi)v(Rot_phi x)dphi.

Real rotations preserve both the Hermitian norm and the norm
of the imaginary part. At the point R theta_T, the m=1
projection equals sqrt(1+T^2) H_R(iT). Thus (3.3) gives

    |H_R(iT)|+|H_R(-iT)|
       <=C_mu,M (1+T)^M exp(RT)/sqrt(1+T^2).            (4.2)

Both signs are included. In particular

    I_R(iT)=[H_R(iT)-overline(H_R(-iT))]/(2i)

and hence

    |I_R(iT)|<=C_mu,M (1+T)^M exp(RT)/sqrt(1+T^2).       (4.3)

The same bound holds at -iT and after taking the even part.
For a measure, each individual H_R bound and (4.3) have the
constant ||mu||_TV in place of C_mu,M and M=0.

This is a bound for Im_# on the completed analytic function.
It is not the numerical imaginary part of H_R(iT).
The real-rotation average is also why the bound remains valid
for arbitrary Herglotz azimuthal content, rather than just an
incident field already restricted to m=1.

## 5. The inner completed transfer has a strict smaller linear type

The inner term in (2.3) is treated as its exact completed
derivative-Legendre series. From the full Hankel bound,

    |tau_l|<=xi^(l+1) exp(b^2/(l+1))<=C xi^l,
    |j_l(a)|<=a^l/(2l+1)!!.

Use (3.6), (2l+1)!!>=2^l l!, and the complete polynomial
coefficient bound |P_l'(t)|<=l3^l(1+|t|)^l.
It follows that, with c=(3/2)a^2/b,

    |R I_a(t)|
       <=C sum_(l>=1)(1+l)^(M+1)[c(1+|t|)]^l/l!
       <=C_M(1+|t|)^(M+1) exp(c|t|).                  (5.1)

The last estimate follows by applying powers of x d/dx to e^x,
or by expressing l^q in falling factorials; the resulting
polynomial has fixed degree M+1. All degrees and finite
exceptions are included in the constant.

This c is strictly smaller than b: a<3pi/2 and b>2pi imply
a/b<3/4, and therefore c/b<(3/2)(3/4)^2=27/32<1.
The estimate is deliberately not advertised as a sharp type.
Its strict gap is all that is needed.

No output multiplier has been passed through a product.
No standing approximation nu_l has replaced Re tau_l.
Equation (5.1) bounds the exact operator that occurs in (2.3).

Combining (2.3), (2.5), (4.3) and (5.1) proves the necessary
physical-ray envelope

    |N(iT)| <= C (1+T)^M exp(bT)/sqrt(1+T^2)
             +C(1+T)^(M+1)exp(cT)
             +C exp(C sqrt(1+T)).                     (5.2)

The same holds at -iT and for Ev N(iT), where Ev F=(F(t)+F(-t))/2.
For T>=1 the strict-gap terms can be absorbed into the first
envelope by changing its constant:

    |Ev N(iT)|+|N(iT)|
                       <=C' (1+T)^(M-1) exp(bT).       (5.3)

For a finite measure M=0 this reads C' exp(bT)/(1+T).
Constants may depend on the particular distribution and the
smooth outgoing second coefficient. Nothing in (5.3) provides
a uniform constant over distributions of unbounded order.

Thus a proved sequence T_n tending to infinity for the ACTUAL
canonical defect with

    exp(-bT_n)|Ev N(iT_n)|

larger than every fixed power of T_n would exclude every
finite-order-distribution Herglotz second coefficient. A mere
positive linear exponential rate, N not in E2, or an open-sector
asymptotic is not enough. No such ray lower bound is proved or
assumed in this interface proof. The separate complete file
ACTUAL_HERGLOTZ_OBSTRUCTION.md applies the newly proved ray
lower bound and states the resulting actual nonexistence theorem.

## 6. An exact coefficient criterion for the isolated central block

The Herglotz restriction has a precise sequence version.
Choose L large enough that y_l(a)!=0 for l>=L; this follows
from the complete normalized y_l(a) tail. Define the real tail

    b_l^H=-n_l/[y_l(a)sigma_l], l>=L.                   (6.1)

Assume the l=1 resonance condition and smooth central data.
Then the isolated m=1 block has a finite-order-distribution
Herglotz second coefficient and a smooth outgoing correction
if and only if b_l^H is bounded by some polynomial in l.

For necessity, (2.6) gives
b_l^H=a_l-C_l/y_l(a). The first term is polynomial by (3.6).
The second is rapidly decreasing: C_l is rapid, and the
all-tail lower bound
|y_l(a)|>=(1/2)(2l-1)!!a^(-l-1) tends to infinity.
Thus b_l^H is polynomially bounded.

For sufficiency choose A_l=i b_l^H for l>=L and arbitrary
finite values, for instance zero, below L. This is the m=1
coefficient sequence of a finite-order distribution Herglotz
field: prescribe its harmonic distribution coefficients by
(3.5), namely sqrt(N_l)A_l/(4pi i^l), and set all other
azimuthal coefficients zero. These coefficients grow at most
polynomially; pairing them with the rapidly decreasing harmonic
coefficients of a smooth test function defines a distribution.
A weighted Cauchy-Schwarz estimate in a sufficiently high
Sobolev norm gives a finite-order bound (3.2).

For l>=L equation (2.6) now gives C_l=0. The imaginary trace
coefficient is -(q_a,l+j_l(a)a_l), which is rapidly decreasing.
All low degrees contribute finitely many coefficients; if a
low y_l(a) is zero no division was used there. The usual
outgoing spherical solution is therefore smooth. The central
phase equation defines real smooth h_R with smooth pole
behavior by the convergent P_l' quotient. This proves the
isolated-block criterion.

It is not a criterion for the whole paired system (1.5).
In particular no assertion that the other m pairs are solved
is hidden in this sufficiency direction. For finite measures,
polynomially bounded coefficients alone do not characterize
measures; only the necessary bounds (3.7),(5.3) are claimed.

## 7. Exact sharpness countertest: a genuine distribution Herglotz repair with non-E2 N

To show why the bT threshold cannot be omitted, consider the
explicit entire Helmholtz field

    v_*(x)=i(x_x+i x_y)exp(ix_z).                       (7.1)

The Helmholtz equation follows directly because the transverse
linear factor is harmonic and its gradient is perpendicular to
e_z. It is a real-direction Herglotz field of order one.
In local coordinates omega(u,v)=(u,v,sqrt(1-u^2-v^2)) near the
north pole, define

    <mu_*,phi>=(partial_u+i partial_v)
                                      (phi(omega(u,v)))|_(0,0).

Then <mu_*,exp(i omega.x)>=(i x_x-x_y)exp(ix_z)=v_*(x),
fixing the sign and normalization exactly.

Its complete m=1 quotient and imaginary analytic part are

    H_R^*(t)=iR exp(iRt), I_R^*(t)=R cos(Rt).            (7.2)

Now prescribe the explicitly NONCANONICAL test loads

    Q_R^*=-v_*(Rtheta), h_R^*=0.

The whole second-order boundary equations in (1.4), with the
prescribed test loads Q_R^*, are solved exactly by Z=v_* and
Z^s=0. No realization Q_R^*=f_R(W^+)' is asserted. These loads
are smooth, analytic, and have every shell
resonance compatibility; in particular their degree-one traces
vanish because j_1(a)=j_1(b)=0.

Their unmodified central defect is nevertheless

    N_*(t)=b cos(bt)-R[a cos(at)],                      (7.3)

and is even. Equation (5.1), now M=1, gives a strict smaller
type for its inner term. Therefore

    N_*(iT)=(b/2)exp(bT)[1+o(1)], T->infinity.           (7.4)

It is not E2 and has positive linear growth on the actual
imaginary ray, while its modified defect is exactly zero.

This is a sharp forcing/interface countertest, not the actual
canonical quadratic load and not an original obstacle pair.
It proves that using N not in E2, or even an exp(bT) imaginary
ray lower bound alone, as a Herglotz obstruction would be false.
A superpolynomial excess over exp(bT), as in the criterion
following (5.3), is the relevant comparison for arbitrary
finite-order distributions.

## 8. Every allowed smooth first velocity has the same necessary defect

The second incident coefficient changes no first-order equation.
For any smooth first solution with the same first incident
p-U_0, the complete all-mode kernel proof gives

    W^+=W_p+c i h_1(r)Psi,
    f_R=f_p,R+c y_1(R)/kappa_R, c real.

Its additive quadratic load differs from Q_p,R by

    c[f_p,R i h_1'(R)Psi
             +(y_1(R)/kappa_R)W_p'(R)]
       +c^2(y_1(R)/kappa_R)i h_1'(R)Psi.                (8.1)

The bracket has only m=0,2, and the last term is entirely
(l,m)=(1,1). Hence every imaginary central coefficient of
degree l>=2, and therefore the entire N in (1.2), is exactly
unchanged. The interpolation shift in (1.4) also has real
central coefficients and does not alter them.
The l=1 imaginary increment is c^2 y_1(R), which satisfies
the resonance relation automatically.

The complete kernel argument is not merely a canonical ansatz:
the m=0/2 homogeneous commutator is excluded by the actual
infinite first-order inverse; the signs
Im tau_0<0, Im tau_1=0, Im tau_l>0 for l>=2 and the real
pairing m<->2-m then exclude all remaining modes except
c i h_1 Psi. Its full proof, full certificate and analytic
tail are carrying sources. No historical PASS substitutes
for them.

Accordingly (2.3), (5.2)--(5.3), and the necessary direction
of (6.1) apply to arbitrary real smooth first velocities of
an actual two-jet far-field agreement path at this base,
provided its second incident coefficient v_2 itself belongs
to the specified distribution Herglotz class.

## 9. The incident-path topology restriction and exact scope

The assumption is on the second coefficient v_2, not merely
on each nonzero-parameter incident field separately.
It applies, for example, to the fixed polynomial path (1.3)
with such a v_2, or to a density path having a second derivative
in the strong distribution topology on S^2 and the stated
first jet. The Herglotz map is continuous into local smooth
field topology by testing its kernels and all x derivatives
on compact sets, so that distribution derivative supplies
a distribution Herglotz second field coefficient.

A path whose individual nonzero-parameter fields are Herglotz
but is only C^2 in local FIELD topology need not have a
distribution Herglotz second coefficient. No exclusion of
that larger class is claimed. In particular the constants
and distribution order in (3.2) may not be taken uniform
without an explicit hypothesis.

The existing open-sector actual contrast theorem has carrier
exp(bT cos(theta)) on t=T exp(i(pi/2+theta)), theta>0.
A real-direction Herglotz field on the associated complex
sphere has an exp(bT) envelope to leading linear order.
Consequently that sector theorem alone does not contradict
Herglotz mapping. This packet neither extrapolates it to
theta=0 nor assumes the two Stokes contributions do not cancel.
The independent real-ray calculation is a separate carrying proof,
used explicitly in ACTUAL_HERGLOTZ_OBSTRUCTION.md.

The result here is the exact modified full/central system,
all-degree Herglotz mapping bounds, a sharp finite-distribution
countertest, and a precise sequence criterion for the isolated
central block. It supplies a complete necessary obstruction
interface; by itself it does not prove that the actual canonical
second-order load violates it. The separate actual corollary
supplies that comparison using the complete new two-saddle proof.
There is no original fixed
coefficient-one plane uniqueness or counterexample conclusion.

No new numerical experiment, native call, Git/GitHub operation,
Goal/B action, installation, or recursive worker was performed.
