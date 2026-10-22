# Complete right reduction, its cubic method obstruction, and exact scalar branch organization

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, omega=exp(-2i alpha). Let a,a2,epsilon
be real numbers, r>=1 an integer, theta in R/(2pi Z), and put

    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    g(theta)=epsilon cos(r theta),
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Assume an EXISTING positive integer n divisible by3 has mu(n) a positive
integer, and mu'(x)>=r/3+delta for every real x>=n, for some delta>0.
Let A_n={q>=n:q is divisible by3 and mu(q) is a positive integer}.
An origin is (q,sigma) with q in A_n and sigma in {+1,-1}.
No infinitude of A_n is assumed.

Here is the complete formal model and the operators used in the conclusion.
For independent complex transverse variables z,w, consider

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g(theta)t^5),
             e^(-i alpha)(t-i a2 t^4-i g(theta)t^5))=0.

Every solution in the statement vanishes in total transverse degree below n.
Define Phi_+(x)=x+i a x^4 and Phi_-(y)=y-i a y^4, with inverse germs
Psi_+,Psi_-. Write

    Acal=k^2 Phi_+'(x)Phi_-'(y),
    Bcal=Phi_+'(x)Phi_-'(y)[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R0 F=(1/4) integral_y^x ds integral_0^y dt F(theta,s,t),
    S h=sum_(j>=0)[-R0(Acal+Bcal L)]^j[h(theta,x)-h(theta,y)],
    xi2(theta,t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    ups2(theta,t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g(theta)t^5)),
    beta_wall(theta,z)=ups2(theta,xi2(theta,.)^(-1)(z)),
    Cwall h=h(theta,beta_wall(theta,z)),
    Jwall h=[R0(Acal+Bcal L)S h](theta,z,beta_wall(theta,z)),
    E=I-Cwall-Jwall.

All angular derivatives act BEFORE wall evaluation; the entire potential
and wall series are used. Every formal inverse and sum below is
coefficientwise finite. P keeps axis degrees divisible by3, Q=I-P keeps
BOTH other degree characters, and

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    N=-gind(z partial_z)^(-1)z^(-3),
    N^(-1)=-z^3 gind(z partial_z).

The inverse of QEQ is the triangular inverse with nonzero diagonal
1-omega^p on Q. N is only defined on the resonant range shifted upward
by three degrees. Define the accepted common joint change (fact
11da2d95328e9c19)

    C0=kappa^3(b-1)/8-20eta zeta a,
    u(theta)=-C0/6-2epsilon(6b-r^2)cos(r theta)
                              /[kappa eta zeta(9b-r^2)],
    v(theta)=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4),
    T h=h composed with phi, T_P=T restricted to P,
    E'=TET^(-1), U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),
    Dcal=diag(T_p), Dcal-Braw'=N Sigma'.

The slope assumption gives 9b-r^2>0. The last equation defines the strictly
lower differential matrix Braw'. These maps and the canonical columns
are the full maps of accepted facts652aba28e912217b,c3b12ad171482057,
11da2d95328e9c19. The canonical plus-axis column h^(q,sigma) of E has
leading z^q exp(i sigma mu(q)theta)/(2i), and all later independent kernel
coordinates zero. Its primed version is h'^(q,sigma)=T h^(q,sigma).
All canonical columns have degree-d frequency support
|ell-sigma mu(q)|<=r floor((d-q)/3). In the complete solution space BOTH
kernel coordinates at every later admissible degree remain independent
inputs.

For a Fourier series F, define ||F||_tau=sum_ell |Fhat(ell)|exp(tau|ell|),
tau>=0. For an axis series h=sum h_d z^d put
||h||_(rho,tau)=sum rho^d||h_d||_tau. For a scalar series in two transverse
variables use the sum of absolute coefficients times rho^(total degree).

Then the following is one proposition about the exact reduced system.

1. **All-gap differential right reduction with the full forcing.**
For W=sum_(m=0)^M w_m(theta)partial_theta^m define

    Rem_p W=sum_j(-mu(p)^2)^j w_(2j)
              +[sum_j(-mu(p)^2)^j w_(2j+1)]partial_theta,
    Quo_p W=kappa^(-2)sum_(m>=2)w_m
              sum_(j=0)^(floor(m/2)-1)
                    (-mu(p)^2)^j partial_theta^(m-2-2j).

At each finite cutoff and in decreasing p<d, all indices divisible by3,
define, with products meaning ordered differential composition,

    W_(d,p)=Braw'_(d,p)+sum_(p<s<d)Z'_(d,s)R'_(s,p),
    Z'_(d,p)=Quo_p W_(d,p), R'_(d,p)=Rem_p W_(d,p).

Then Dcal-Braw'=(I-Z')(Dcal-R'). R' is the unique strictly lower
matrix with angular order at most1 in every entry that occurs with a
unit lower differential left factor and diagonal Dcal. Thus it is
unchanged if the complete residual and its forcing are multiplied on
the left by any unit lower differential matrix. A state change still
has to be conjugated and right-reduced. Every derivative of every
lower coefficient in the displayed ordered products is retained.

For arbitrary complete forcing f' vanishing below n, the equation
E'h'=f' is exactly equivalent to the following conditions. Every
coefficient of Gamma'f' below n+3 vanishes; and, with Pi_shift keeping
resonant degrees at least n+3 and F'=N Pi_shift Gamma'f',

    (Dcal-R')a'=(I-Z')^(-1)F',
    h'=H'a'+U'f', a'=Ph'.

Forcing below n, if initially supplied, must vanish separately.
A normalized final row of degree M requires the unnormalized residual
through M+3. No last compatibility condition or source is dropped.

For an origin let d_j=q+3j, e_(q,sigma) have sole degree-q coefficient
exp(i sigma mu(q)theta)/(2i), and let
K_red'_(j,i)=T_(d_j)^(-1)R'_(d_j,d_i), j>i, only on its cone.
Define K_raw' with Braw' in place of R'. Then

    h'^(q,sigma)=H'(I-K_red')^(-1)e_(q,sigma)
               =H'(I-K_raw')^(-1)e_(q,sigma).

The inverse is never taken at an origin or on a later actual kernel.

2. **A cubic obstruction in the ACTUAL right-reduced rows.**
In the subfamily a=0, alpha=2pi/3, retain arbitrary fixed k,kappa>0,
b,r,n,delta satisfying the preceding existing-origin and slope hypotheses,
and set a2=-kappa^3 zeta b/8. At epsilon=0 the entries are scalar and

    R'_(p+9,p)=-9 kappa^11 b^3(b-1)p^3/64+O_(k,kappa,b)(p^2),
    R'_(p+3,p)=kappa^5 p b[12pb+20b+16+3(k/kappa)^2]/[8(p+3)]>0

as p tends to infinity through positive multiples of3.
An existing origin implies b!=1. The fixed-frequency cubic coefficient
therefore contradicts any all-gap estimate

    ||R'_(p+3h,p)F||_tau <= C A^h(p+1)^2 ||F||_tau

with fixed C,A for every h>=1 and every input F in the corresponding
origin cone. One may hold F=exp(i sigma mu(q)theta) fixed at ANY existing
origin and let p=q+3i increase. No new periodic origin is asserted.

More generally, at every fixed set of these parameters the same-frequency
gap9 coefficient is a rational function of p of the form
A0(p)+epsilon^2 A2(p), independent of the input frequency. Its Laurent
coefficient of p^3 is
-9 kappa^11 b^3(b-1)/64+epsilon^2 c(k,kappa,b,r)
for some finite real c. Thus for all but at most TWO real epsilon the
quadratic bound fails. Higher powers of p are permitted in this generic
statement. No classification or success assertion is made for the
exceptional epsilon values.

For each such nonexceptional epsilon, including epsilon=0, and each
existing origin of either sign, the absolute sum of reduced path weights
diverges at every positive transverse radius. More precisely, there is a
finite nonzero bridge of gap3, zero-frequency-shift edges from q to some
p0=q+3i0, followed by repeated zero-shift gap9 edges, whose absolute weight
after j gap9 steps is at least c0 c1^j j!, with c0,c1>0 depending on
the fixed data and origin. A path is the product of the corresponding
Fourier coefficients of T_d^(-1)R'_(d,p). All other paths remain in the
system. This is NOT divergence of a signed canonical column: it takes
absolute values before summing paths with the same endpoint.

3. **The finite complete-column cancellation and the exact scalar log.**
In the same subfamily with epsilon=0 put Z=kappa z,W=kappa w,
K=(k/kappa)^2, G(Z,W)=(1-(Z+W)/2)^(-2), and
u0=-(b-1)/48. Normalize the leading coefficient of one scalar plus-axis
column to Z^p. For symbolic p with the angular eigenvalue substituted
as -b(p+1)(p+2), let the complete primed scalar axis after
Z->Z+u0 Z^4 be Z^p(1+sum_(s>=1)c_s(p)Z^s).
This is an algebraic coefficient calculation; at an existing origin
p=q it is the actual normalized canonical column. Both nonresonant
characters are included. For arbitrary fixed K>0 its coefficients obey

    c1=c2=0, c3=b/4+O(1/p), c4=(b/8)p+O(1),
    c5=-b(b-1)p/16+O(1),
    c6=-(108b^3+11b^2-382b+5)p/9216+O(1),
    c7=b(15b^2-43b+7)p/384+O(1),
    c8=b^2 p^2/128+O(p), c9=-b^2(b-1)p^2/128+O(p).

Consequently the formal scalar logarithm has
[Z^8]Log(1+sum c_s Z^s)=c8-c3c5-c4^2/2=O(p) and
[Z^9]Log(1+sum c_s Z^s)=c9-c3c6-c4c5+c3^3/3=O(p).
The degree4 and5 terms belong to the two different nonresonant
characters; their product is part of this complete calculation.

For each EXISTING q and either sign, rescale the entire original column
by kappa^q, use Z=kappa z,W=kappa w, and remove the factor
exp(i sigma mu(q)theta)/(2i). Call the resulting dimensionless UNPRIMED
plus axis h_q(Z)=Z^q+... . Let lambda_hat_q=-b(q+1)(q+2) and define

    I0 B=(1/4) integral_0^Z ds integral_0^W dt B(s,t),
    Y_q=sum_(j>=0)[-I0(K+lambda_hat_q G)]^j h_q(Z),
    chi_q=q^(-1)Log(Y_q/Z^q).

The logarithm is the formal series Log(1+B)=sum_(j>=1)(-1)^(j+1)B^j/j
for a positive-degree B. The quotient is a formal unit and chi_q(0,W)=0.
The ENTIRE dimensionless canonical field is exactly

    exp(i sigma mu(q)theta)/(2i)
       [Z^q exp(q chi_q(Z,W))-W^q exp(q chi_q(W,Z))].

With t now the dimensionless wall parameter, set
a20=-zeta b/8,
Z(t)=e^(2pi i/3)t(1+i a20 t^3),
W(t)=e^(-2pi i/3)t(1-i a20 t^3).
The exact finite-q PDE and full second-wall identity are

    4(1+Z chi_Z)chi_W-bZG
      +(4Z/q)chi_ZW-(3b/q)ZG+(Z/q^2)(K-2bG)=0,
    Log[(1+i a20 t^3)/(1-i a20 t^3)]
       +chi_q(Z(t),W(t))-chi_q(W(t),Z(t))=0.

No finite-q term is omitted. In particular
[ZW]chi_q=[b(q+1)(q+2)-K]/[4q(q+1)].
This log organization is formal and asserts no common analytic
zero-free branch, q-independent phase, or convergence.

4. **The exact analytic target remains conditional.**
If fixed R>0,M<infinity bound the COMPLETE scalar axis logs
||chi_q(Z,0)||_R<=M uniformly over all existing q, then
||h_q||_R<=R^q exp(qM). This alone, using the accepted first-wall and
inverse-coordinate estimates, implies the complete canonical bound

    sum_(d=q)^Mcut s0^d
       ||[H'(I-K_red')^(-1)e_(q,sigma)]_d||_(tau')
         <= C R0^q exp(tau mu(q))

for suitable fixed s0,R0>0, tau>=tau'>=0, C<infinity, uniformly in q,
both signs and every finite cutoff Mcut, in this scalar subfamily.
A separate bulk-log bound is unnecessary. The uniform axis-log premise
is sufficient, not asserted necessary and NOT proved here. In the full
cosine model the same displayed complete signed-column norm is still
the unresolved target; all paths must be summed BEFORE its norms.
The full forcing uses assertion1, not a homogeneous source deletion.

This proposition is confined to the stated exact circular model. It
constructs no scattering field, obstacle pair, new origin, frequency,
radius, donor or physical incident wave. It proves neither convergence
nor divergence of an individual canonical column and no general
N/X/CB/SC uniqueness theorem.
