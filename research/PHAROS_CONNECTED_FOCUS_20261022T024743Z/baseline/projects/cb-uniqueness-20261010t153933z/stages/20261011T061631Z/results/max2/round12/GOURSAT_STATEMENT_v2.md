Let k,kappa>0, let theta belong to T=R/(2pi Z), and regard z=X+iY and
w=X-iY as independent complex variables. Put

 P V=4 partial_z partial_w V+
 [k^2+kappa^2(1-kappa(z+w)/2)^(-2)(partial_theta^2+1/4)]V.

A formal transverse series has smooth complex periodic coefficients in
theta. Its pure projection pi keeps exactly the monomials for which
at least one of the z,w exponents is zero, counting the constant once.
Write its pure data as

 H=h_0(theta)+sum_(q>=1)[h_q^+(theta)z^q+h_q^-(theta)w^q].

For a Taylor/Fourier series F=sum f_(a,b,ell)z^a w^b exp(iell theta),
with a,b nonnegative integers and ell an integer, define

 ||F||_(rho,tau)=sum |f_(a,b,ell)| rho^(a+b) exp(tau|ell|),
 rho>0, tau>=0.

A finite norm defines the corresponding coefficient l1 Banach space;
its pure subspace is closed. Let

 I(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)],
 c_ell=k^2+kappa^2(1/4-ell^2)(1-kappa(z+w)/2)^(-2),
 K_ell F=I(c_ell F),
 (T H)_ell=sum_(j>=0)(-K_ell)^j H_ell.                 (1)

The notation T in (1) is a synthesis operator, not the theta circle.
For 0<rho<1/kappa set

 A_rho=(1-kappa rho)^(-2),
 sigma_rho=kappa rho/(1-kappa rho).

The following assertions hold.

1. The sum (1) is well-defined formally, pi T H=H, and P T H=0.
Every formal solution of P V=0 equals T(pi V). For tau>sigma_rho,

 ||T H||_(rho,tau-sigma_rho)
 <=exp(k rho+sigma_rho/2)||H||_(rho,tau).               (2)

The constants are independent of any leading transverse order and of
all truncation degrees. The two variables are both integrated at every
step; no wall-preserving projection is used. A formal PDE solution
converges as a jointly holomorphic germ along T times {(0,0)} if and
only if its pure data do, after smaller positive radii and strip widths.
Here a germ along the circle means one represented on a product of a
positive theta strip and a positive transverse polydisc.

2. Fix alpha in {pi/3,2pi/3}, real a_1,a_2,epsilon, and a positive
integer r. Set g(theta)=epsilon cos(r theta), phi_1=0, phi_2=alpha,
g_1=0, g_2=g, and f_i(theta,t)=a_i t^4+g_i(theta)t^5. The complete
local walls in complex coordinates are

 z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i), i=1,2.

If tau'=tau-sigma_rho>0 and s>0 satisfies

 s+|a_1|s^4<=rho,
 s+|a_2|s^4+|epsilon| exp(r tau')s^5<=rho,              (3)

then the exact wall maps M_i H=(T H)(theta,z_i,w_i) satisfy

 ||M_i H||_(s,tau')<=exp(k rho+sigma_rho/2)||H||_(rho,tau). (4)

Their simultaneous kernel is closed in the specified pure-data Banach
space. At the level of germs, this kernel parametrizes exactly the
analytic full-PDE germs with both complete zero wall traces, with the
radii chosen as above. At the formal level the same equations are
exactly equivalent, without deleting any later compatibility equation
or homogeneous periodic kernel. The explicit coefficient equations are
(9)-(10) below.

3. Now impose precisely the additional hypotheses of fact
c3b12ad171482057. Namely eta=cos(3alpha), zeta=sin(alpha),
D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
mu(x)=sqrt(1/4+b(x+1)(x+2)), and n is a positive multiple of three
such that mu(n) is a positive integer. Suppose delta>0 and
mu'(x)>=r/3+delta for every x>=n. Let V be ANY complete compatible
formal solution vanishing below degree n, including arbitrary later
seed coefficients of both signs. Let H=pi V. For every degree d>=n,
all angular frequencies in V_d, and hence in h_d^+,h_d^-, obey

                         |ell|<=mu(d).                 (5)

Put beta=sqrt(b), c_b=3beta/2+1/2, and

 chi_rho=b sigma_rho^2/4,
 D_(rho,n)=k^2 rho^2/[4(n+1)]+sigma_rho^2/[8(n+1)]+2chi_rho.

For every tau>=0 and 0<rho<1/kappa, whenever its right side is finite,

 ||T H||_(rho,tau)
 <=exp(D_(rho,n)+c_b tau)
       ||H||_(rho exp(chi_rho+beta tau),0).             (6)

In fact (6) holds for arbitrary pure data vanishing below n whose
degree-q frequencies obey |ell|<=mu(q), whether or not those data
satisfy the wall equations. Applying it to the wall kernel uses (5).
Thus on the reachable data space, exponential transverse coefficient
growth at real theta already controls positive angular strips; no
separate a priori Fourier analyticity assumption is needed. The effective
transverse radius change is rho -> rho exp(chi_rho+beta tau).

4. Here is a quantitative short-arc consequence. Retain all hypotheses
of assertion 3 and let J be a closed angular interval of length
0<L<=pi, contained in a nonempty open arc of the real circle. Suppose
there are M,R>0 such that, for every d>=n,

 sup_(theta in J)|h_d^+(theta)|+
 sup_(theta in J)|h_d^-(theta)|<=M R^(-d).              (7)

Define A_J=2pi exp(1)/L, Q_J=A_J^(2beta). For any rho,tau satisfying
0<rho<1/kappa, tau>=0 and

 x=Q_J rho exp(chi_rho+beta tau)/R<1,

the full solution converges and obeys the explicit estimate

 ||V||_(rho,tau)
 <=M A_J^(2c_b) exp(D_(rho,n)+c_b tau) x^n
   [(2beta n+2c_b+1)/(1-x)+2beta x/(1-x)^2].           (8)

There always exist rho>0 and tau>0 satisfying this inequality.
Consequently a complete formal jet in this strict-cone regime that has
an analytic pure-data representative on ANY nonempty angular arc has
a jointly analytic representative around the entire circle, at a
smaller transverse radius. A full analytic PDE representative on an
arc is sufficient, because its pure data satisfy (7) on a smaller arc
and polydisc. The global representative agrees with that local one
where both are defined. The bound applies to the entire compatible
series, retaining every seed parameter; it does not assume finitely
many resonances or Fourier modes overall.

If an actual analytic PDE field is given on a connected, safe full-circle
fluid sector and already agrees with the arc representative on a nonempty
open part of that sector, its equality with the constructed germ extends
through their connected common sector. This is an equality only on that
explicit common fluid set; no values in material or hidden fluid are
identified by the assertion.

5. In assertion 4 the interval J may be replaced by ANY compact set E
contained in a closed interval of length at most pi and having positive
Lebesgue measure |E|. In (7) take the two suprema over E; in (8) replace
L by |E|, A_J by A_E=2pi exp(1)/|E|, and Q_J by A_E^(2beta).

In particular define the pointwise pure-data convergence set

 C(H)={theta in T: both sum_(d>=n)h_d^+(theta)z^d and
                    sum_(d>=n)h_d^-(theta)w^d
                    have a positive ordinary radius of convergence}.

This set is measurable. There is a dichotomy: either the full compatible
formal solution V has a jointly analytic full-circle germ, in which case
C(H)=T, or C(H) has Lebesgue measure zero. Positive radii need not be
uniform in theta in the hypothesis; positive measure of C(H) suffices.
This is a restriction on the convergence of the complete reachable data,
not a proof that either alternative holds for an individual normalized
seed. It also does not prescribe the coefficients of any physical field.

This is a radius-losing analytic lifting result. It is NOT a fixed
L2 short-arc lower bound, a closed restriction range in L2, automatic
convergence of every normalized formal seed, a common radius for an
uncontrolled infinite family, or a relation on general smooth X geometry.
The required initial arc estimate (7) has not been deduced from the
physical hypotheses of general CB uniqueness.

