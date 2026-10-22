Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha),
theta in R/(2pi Z), v_1=(1,0), v_2=(cos(alpha),sin(alpha)). Let x,y be
real transverse coordinates, z=x+iy, w=x-iy, T_0=x^2+y^2, and
C_d=(z^d+w^d)/2, H_d=(z^d-w^d)/(2i). These extend as polynomials in
independent complex z,w. Let Delta=partial_x^2+partial_y^2 and
J=k^2+kappa^2(partial_theta^2+1/4).

For d>=2 and a homogeneous polynomial F of degree d-2, define the
linear operator I_d by
I_d(z^a w^e)=z^(a+1)w^(e+1)/[4(a+1)(e+1)], a+e=d-2, and set
tau_d(F)=I_dF(v_2)-cos(d alpha)I_dF(v_1).
If d is not divisible by3, define
G_dF=I_dF-I_dF(v_1)C_d-tau_d(F)H_d/sin(d alpha).
If d is divisible by3, define
E_d=4(d-1)H_(d-2)/[cos(d alpha)eta zeta],
Q_dF=F-tau_d(F)E_d, and
G_dF=I_dQ_dF-I_dQ_dF(v_1)C_d.
For nonresonant d also write Q_d=I. On a formal series in x,y, let
(GF)_d=G_dF_(d-2), with degrees below2 zero. All these operators act
coefficientwise in theta and retain the stated projection at every
resonant degree.

Set P_4=(T_0 C_2-C_4)/12. Given tau>0, choose an integer L>=1 so that
k^2+kappa^2/4-kappa^2 ell^2<=-kappa^2 ell^2/2 for all ell>=L, and put
a(theta)=sum_(ell>=L)exp(-tau ell)exp(iell theta),
F(theta,x,y)=a(theta)P_4(x,y).
This input is periodic and holomorphic in theta on every closed strip
of width less than tau, polynomial in x,y, and zero on both complete
straight lines through v_1,v_2.

The unique formal solution of
(I+GJ)U=F is U=sum_(h>=0)(-GJ)^hF. Each coefficient is smooth periodic,
and every homogeneous coefficient has both zero wall values. However
U is NOT the Taylor series of a jointly holomorphic germ near
(theta,x,y)=(0,0,0). In particular no positive transverse and angular
radius loss makes this specified complement inverse an operator taking
arbitrary analytic zero-wall data to analytic germs.

More explicitly, let R=(Delta+J)U-a(theta)C_2 and evaluate it on the
second wall (x,y)=t v_2. Its degree-(6j+4) coefficient r_j(theta) is
(9/8)4^(-3j)v_j J^(3j+1)a(theta)/(6j+4)!, where the rational sequence
v_j is defined by
v_j+sum_(s=1)^j (6j-6s+5)_(3s)v_(j-s)/(3s+1)!=j+1.
Here (q)_h=q(q+1)...(q+h-1), (q)_0=1. It satisfies
6^j(j!)^3<=(-1)^jv_j<=11^j(j!)^3 for every j>=0.
For some c,A>0 and all sufficiently large j,
|r_j(0)|>=c A^j(j!)^3/(j+1)^2, so its ordinary normal Taylor series
diverges on every positive ray radius.

This statement concerns the specified projected inverse. The input is
not asserted to satisfy the remaining compatibility equations of the
full curved-wall Helmholtz problem, or to lie in its reachable forcing
range. It does not establish divergence of a normalized complete formal
seed, nonexistence of actual fluid germs, or a physical counterpair.

