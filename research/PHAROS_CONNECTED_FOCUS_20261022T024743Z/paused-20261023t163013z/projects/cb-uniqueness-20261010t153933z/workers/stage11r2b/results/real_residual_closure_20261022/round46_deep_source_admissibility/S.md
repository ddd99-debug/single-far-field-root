# R46 — Conditional actual deep-torus source admissibility

execution_backend: PHAROS. Worker stage11r2b. AUTHOR_UNVERIFIED.
One complete conditional source-data proposition, with internal proof P.md.
No native fact_submit is authorized or performed in this round.

## Fixed objects and the sole deep-domain hypothesis

Fix k>0 and a unit vector d before choosing geometry. Use only the
coefficient-one incident plane p(x)=exp(ik d·x). Choose an orthonormal
frame (e1,e2,e3) with e3=d. A legal CB material is a nonempty
bounded path-connected open set with compact connected embedded
one-sided smooth complete boundary and connected own exterior.
All finite vectors have Euclidean norms and matrix norms are
the induced operator norms. Write rho_cyl=(x1²+x2²)^(1/2),
R0=32/k, a=8/k, r(x)=((rho_cyl-R0)²+x3²)^(1/2), and

 B={r<a}, C_b={r<b}, Gamma_b=boundary C_b, G_Cb=R³\closure C_b,
 c_deep=237/(50k), I0=(949/(200k),951/(200k)).
                                                        (S1)

The surfaces are parametrized by z=(theta,phi) in (R/2pi Z)²:
 Y_b(theta,phi)=((R0+b cos theta)cos phi,
                 (R0+b cos theta)sin phi,b sin theta),
 J_b(theta)=b(R0+b cos theta), dS=J_b dtheta dphi.
The material-outward normal is
 nu_b=(cos theta cos phi,cos theta sin phi,sin theta).
In particular partial_b Y_b=nu_b. Let U_B=p+s_B be the actual
sound-soft field of B, with the complete outgoing scattered field s_B.

(HW) There is ONE single-valued C-infinity solution W of
(Delta+k²)W=0 on all G_Cc_deep, equal to U_B on G_B.

This is an explicit conditional input, not a conclusion of this packet.
Interior ellipticity makes W real analytic. It is uniquely determined
if it exists. No unaccepted closuredeep result is a predecessor.

For any b>c_deep put V_b=U_Cb for the actual sound-soft field with the
same p, and let P_b be the complete outgoing Dirichlet Poisson
operator on G_Cb, using physical surface area. Its point kernel is
P_b,y. Let Lambda_b be its DtN with normal nu_b. For outgoing v,
v^infinity denotes the ordinary far field; its complete FF4 is
4pi v^infinity, so v(R omega)=exp(ikR)v^infinity(omega)/R+O(R^-2).

Use the fixed squared-sum norms
 X=H²({50/k<|x|<52/k}) direct-sum H²(S²),
 Y_plus=H²({46/k<|x|<54/k}) direct-sum H²(S²).
The sphere component is the COMPLETE complex FF4, with ordinary
area on S². Cartesian multiindices through order two occur once in
the annular norm. On S² use covariant derivatives through order two.
Set calP_b,y=(P_b,y,4pi P_b,y^infinity) in Y_plus. For an outgoing
field the same notation suppresses the ordered pair. No finite
angular sampling or averaged observer is used.

## Conditional source-data conclusion

There exist b0 in I0, eta>0, and a compact interval
I=[b0-eta,b0+eta] contained in I0, together with the constants and
source data below. The conclusions hold on a neighborhood of I after
possibly decreasing eta once.

1. Complete shell spectral selection. For Omega_b=B\closure C_b,
let lambda_j(b), j=1,2,..., be ALL Dirichlet eigenvalues of -Delta,
ordered with multiplicity. Every lambda_j is continuous and strictly
increasing in b. The set of b in any compact subinterval of (0,a)
with k² in the Dirichlet spectrum of Omega_b is finite. The choice
of I can be made with
 delta_sp=min_(b in I) dist(k²,spectrum(-Delta_D,Omega_b))>0.   (S2)
There is no restriction to axisymmetric eigenfunctions, no omitted
multiplicity, and no need to continue eigenvalue branches analytically.
This does not assert nonresonance of the whole shallow-to-deep corridor.

2. Actual traces and one persistent phase witness. Set
 g_b(theta)=W(Y_b(theta,phi)),
 f_b=(Re g_b,Im g_b,cos phi).
Then g_b is independent of phi, and its real and imaginary parts
are linearly independent over R on every b in I. The three real
profiles in f_b are linearly independent. Also
 W=V_b+P_b g_b throughout G_Cb.                             (S3)
There are an angle theta0, an open theta-neighborhood T0, and
positive constants j_*,a_*,a_opp,omega_* such that, for b in I
and theta in T0,
 |Im(conjugate(g_b) partial_theta g_b)|>=j_*,
 |g_b(theta)|>=a_*, |g_b(theta+pi)|>=a_opp,
 |Im(partial_theta g_b/g_b)|>=omega_*.                      (S4)
The current has one fixed sign on this product. The opposite entry
at (theta0+pi,pi) includes the nonzero complex value
J_b(theta0+pi)g_b(theta0+pi); it is not inferred from a reflection
or complex-conjugation symmetry.

These are actual target-trace statements. They are not nondegenerate
conormal charts of a drilled material and do not instantiate 0344
on a new housing.

3. Full outgoing Gram and original passive law. Define
 H_b^0=(P_b f_b,1,P_b f_b,2,P_b f_b,3),
 F_b^0=(H_b^0)^infinity,
 G_b^0=(F_b^0)^*F_b^0,
 boldb_b^0=4pi F_b^0(-d), c0=(1,i,0)^t.                    (S5)
The adjoint uses the complete L²(S²) Hermitian inner product.
Every G_b^0 is real symmetric and positive definite. Its entries
are the actual full integrals
 G_b,ij^0=int_S² conjugate(F_b,i^0)F_b,j^0.
Only after proving rotational covariance does one have
G_b,13^0=G_b,23^0=0 and boldb_b,3^0=0. The generally nonzero
G_b,12^0 is retained.

Here is a quantitative positive margin in actual source data:
 gamma0=min{(G_11^0(b0)G_22^0(b0)-G_12^0(b0)^2)/
                 (G_11^0(b0)+G_22^0(b0)),G_33^0(b0)}>0.
I may be chosen so that
 G_b^0>=gamma_* Id, gamma_*=gamma0/2>0, for all b in I.       (S6)
The proof gives eta in terms of actual fixed-order bounds and the
displayed positive values; this is not a numerical evaluation of
gamma0 or a uniform lower bound over freely chosen target fields.

The original load and optical equality are exactly
 boldb_b,j^0=int_Gamma_b f_b,j partial_nu_b V_b dS,
 Im(c0^* boldb_b^0)+k c0^*G_b^0 c0=0.                      (S7)
There is a smooth real symmetric 3 by 3 matrix A_b^0, explicitly
constructed in P6, with
 (A_b^0-ikG_b^0)c0=boldb_b^0.                              (S8)
All three rows hold. The third row is not deleted because c0,3=0.
The full passive inverse has norm at most 1/(k gamma_*).

4. Uniform fixed-order source and kernel bounds. For every fixed
integer r>=0 there are finite constants M_W,r, M_src,r, K_r and
M_Lambda,r, on the SAME interval I, such that the pulled-back
g_b,f_b,q_b^W=partial_nu_b W,q_b^C=partial_nu_b V_b and their
mixed b/theta/phi derivatives through order r are bounded, and
 max_(ell+|alpha|<=r) sup_(b,z)
 ||partial_b^ell partial_z^alpha calP_b,Y_b(z)||Y_plus<=K_r. (S9)
The pulled-back Lambda_b:H^(s+1)(T²)->H^s(T²), for every fixed
nonnegative integer s, and all its fixed parameter derivatives
have finite operator bounds.

For every fixed positive separation epsilon_sep, the full conormal
kernel K_b(x,y)=partial_nu_b,x P_b,y(x) and every fixed mixed source,
observation and b derivative are uniformly bounded on the compact
wall product |x-y|>=epsilon_sep, with coordinate changes included.
The singular diagonal is not assigned a finite bound. The complete
weak outgoing inverse, with all sphere modes and all physical
background terms, is used to obtain these estimates. No normalized
thin-channel derivative, rate in h, or bound across changing
finite designs is asserted.

5. Finite real source inputs and all three passive equations.
For every prescribed small source tolerance epsilon>0, one may
choose a finite smooth physical-area quadrature and arbitrarily
small smooth real row perturbations so that
 H_b=sum_(p=1)^m P_b,y_p(b) a_p(b)^t,
 sup_(b in I)||H_b-H_b^0||_(C³->Y_plus)<=epsilon.             (S10)
Every a_p is real and nonzero. After a possible restriction to one
positive compact subinterval I_epsilon about b0, the normalized
directions a_p/|a_p| are distinct, avoid the two cavity poles, and
have positive separation. The outer endpoints are distinct smooth
paths with positive separation. The source accuracy holds on I
even if these geometric row conditions require I_epsilon.
No complete route path is constructed here.

Put F_b=H_b^infinity, G_b=F_b^*F_b,
boldb_b=4pi F_b(-d), E_b=c0^*G_b c0, and
 rho_b=-Im(c0^*boldb_b)/(kE_b), c_b=rho_b c0.                (S11)
For epsilon satisfying the explicit inequalities in P7,
 G_b>=gamma_* Id/2, 3/4<=rho_b<=5/4,
 Im(c_b^*boldb_b)+k c_b^*G_b c_b=0.
There is a smooth real symmetric A_b such that
 (A_b-ikG_b)c_b=boldb_b, ||(A_b-ikG_b)^(-1)||<=2/(k gamma_*).
Every original load equals
 boldb_b,j=sum_p a_pj q_b^C(y_p)=4pi H_b,j^infinity(-d).
For u=Re boldb_b and v=Im boldb_b the THREE complex row equations are
 rho_b[A_11+kG_12+i(A_12-kG_11)]=boldb_b,1,
 rho_b[A_12+kG_22+i(A_22-kG_12)]=boldb_b,2,
 rho_b[A_13+kG_23+i(A_23-kG_13)]=boldb_b,3.                 (S12)
In particular finite quadrature is not allowed to set G_13,G_23 or
boldb_3 to zero. All six symmetric entries of A are specified,
with A_33=0 as one allowed free choice.

The entire source bias satisfies
 ||V_b+H_b c_b-W||Y_plus
 <=(5sqrt(2)/4)epsilon+|rho_b-1| ||P_b g_b||Y_plus,          (S13)
uniformly, with |rho_b-1| explicitly bounded in P7. Every fixed
parameter derivative of these finite source data is bounded.
This supplies admissible source data, not a physical net decrease.

## Geometry, conditionality and downstream boundary

Every C_b in I0 is a legal solid torus, lies inside |x|<44/k and has
gap from partial B equal to a-b>=649/(200k). The original degree-one
cavity K0=B_(z1/k)((32/k)e1), with z1 the first positive zero of j1,
satisfies
 dist(closure K0,G_Cb)>=b-z1/k>43/(1400k).                  (S14)
This is only an enclosure statement for this screened deep band.
It does not assert enclosure at all smaller radii. A previously
frozen cavity-control collar must separately fit within this margin.

Relative to accepted 428d11a65fe08077, the proposition supplies the
deep housing/cavity/nesting geometry of I1/I6, the actual sealed
bounds I4, and, after the finite source selection, the full source,
load, Gram and A portions of I5 on one interval. It supplies part
of I2 (rows and endpoints), not the actual complete disjoint route
family or the literal junction/defining-function data of I2/I3.
It does not certify compatibility with an already frozen control
collar or exact same-start affc instance.

Still required are the actual route/rounding/control data; comparison
of their positive-h physical transfer error with the true source
recovery/net-improvement budget; actual exposed source charts when
needed; and the independent complete class/handoff and first-return
conditions. A local deep interval does not bridge every intervening
shell resonance or produce a shallow-to-deep migration corridor.
HW itself remains conditional unless an exact accepted theorem
supplies it. No H, general obstruction, or original exact CB pair
is established by this author packet.
