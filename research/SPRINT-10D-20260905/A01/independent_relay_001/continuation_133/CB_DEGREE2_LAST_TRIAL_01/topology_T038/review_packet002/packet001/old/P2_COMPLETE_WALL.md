# B007 — complete nonlinear budget for the source-correlated high-band trial

AUTHOR_RESEARCH. Main current interface to A003. This is a new **finite-fourmode protected family**, not B003's fixed analytic coefficient ball. It supplies exact nonlinear estimates; finite feasibility still requires the actual tangent/source hypotheses in the final section. No finite PDE solve or unknown field evaluated inside a solid.

## 1. Exact family and normalization

Use dimensionless coordinates y=kx and G_l=kF_l/(4pi). Fix a=n pi>=16, b=a+pi. The outer sphere is held fixed. Choose at most four integer degrees j_alpha with J=max j_alpha<=4sqrt(a), including degree0 if desired. All controls are REAL:

g(omega)=sum_alpha z_alpha P_{j_alpha}(d.omega), Z=sum_alpha |z_alpha|<=1/8.

The actual inner wall is r=a+g; its own full Dirichlet outgoing problem is solved independently from the outer sphere. Define H_l(z)=G_l(D_{a,g})-G_l(B_b), and the source-scaled low map

mathcal G(z)=(H_0(z), a[H_1(z)+3H_0(z)]) in C^2=R^4.

Its true anchor is (0,3pi/a+O(a^-2)), with the exact residual in B001. Coefficients z are dimensionless physical displacements; restore wall lengths by dividing by k.

For each ONCE-FIXED a and these four degrees, the closed coefficient ball Z<=1/8 is compact in C-infinity, and all its radial domains are smooth, ball-like CB/SC. It is not asserted to work unchanged when N rises. The inner radius lies in [a-1/8,a+1/8], the outer is b, and the ball B_{pi/8}((a+pi/2)d) is a fixed strict differentness witness. No high-band control is asserted to lie in B003's exp(j/4) ball.

For geometry, |grad_S g|<=10a Z<=16aZ, and ||Hess_S g||<=Z(1+J)^4. Every higher derivative has a fixed bound Z(1+J)^(2m) times the elementary chart constants. The global nearest-point argument in B003 generalizes with G1=||grad g||, G2=||Hess g|| to the positive reach lower bound

(a-Z)^2 / [(a+Z)+(pi^2/4)(G1+G2)+(pi^2/2)G1^2/(a-Z)].

This is a finite positive bound for the current fixed family. Compactness and differentness do not assume matching.

## 2. Exact low-output gain on the entire specified band

Write H_j(a)=sum_{s=0}^j [(j+s)!/(s!(j-s)!)](i/(2a))^s and t_j=1/H_j. This H_j is a Hankel polynomial; it is unrelated to the residual notation H_l(z) above. Hereafter call the polynomial scriptH_j to disambiguate it. The exact sphere shape columns are B001:

D G_0[P_j]=(-1)^(j+1)t_j,
D G_1[P_j]=3(-1)^j[j t_{j-1}+(j+1)t_{j+1}]/[(2j+1)scriptH_1].

Let lambda=j(j+1)/(2a). The polynomial coefficients have absolute bound lambda^s/s!, so |scriptH_j|<=exp(lambda), while the positive squared-Hankel formula gives |scriptH_j|>=1. Differentiation in a gives |scriptH_j'/scriptH_j|<=lambda exp(lambda)/a.

The exact Hankel recurrence/derivative identities are

scriptH_{j-1}=(1-i j/a)scriptH_j-i scriptH_j',
scriptH_{j+1}=(1+i(j+1)/a)scriptH_j-i scriptH_j'.

Set w=-i scriptH_j'/scriptH_j and D=(1+w)^2+i(1+w)/a+j(j+1)/a^2. For j>=1 they imply the EXACT cancellation

[j t_{j-1}+(j+1)t_{j+1}]/(2j+1)=t_j(1+w)/D.                    (2.1)

The order-j/a terms cancel in the numerator. This is stronger than bounding the two neighboring terms independently.

For lambda<=Lambda, put E=exp(Lambda), W=Lambda E and

C_B=9+3E[(W+1)^2+2Lambda].

Since |t_j/D|=|scriptH_j|/|scriptH_{j-1}scriptH_{j+1}|<=E, |w|<=W/a and |1/scriptH_1-1|<=1/a, (2.1) gives

|D(G_1+3G_0)[P_j]|<=C_B/a.                                     (2.2)

The j=0 case follows directly from 3(scriptH_1^-2-1), whose modulus is <=9/a. For the degrees used below, j<=2J+1 and a>=16 imply lambda<36. Hence Lambda=36 is one explicit common choice; these constants are large but independent of a.

## 3. The complete quadratic source term retains that gain

The actual normal source is Q=sum Q_s P_s, |Q_s|/(2s+1)<=1/a for EVERY s, by the exact Wronskian and |h_s(a)|>=1/a. The whole outgoing DtN satisfies

T_a P_s=[i-1/a+scriptH_s'/scriptH_s]P_s.

The second field derivative boundary is exactly

2g T_a(gQ)+2g^2 Q/a =2i g^2Q+2g S_a(gQ),
S_a P_s=(scriptH_s'/scriptH_s)P_s.                              (3.1)

This is the cancellation of the -1/a curvature term; no asymptotic sign is guessed. The full field in (3.1) retains every source degree. A fixed output l=0 or1 in its second term samples only intermediate degrees <=J+1 and source degrees <=2J+1 by exact Gaunt selection.

Legendre product coefficients are nonnegative and sum to one. Thus the coefficient l1 norm of a product of polynomials is at most the product of their coefficient l1 norms. Using the bilinear angular pairing (1/2)integral_-1^1, transpose the diagonal S_a and the two real polynomial multipliers onto P_l. The resulting test polynomial has coefficient l1 norm <=Z^2 Lambda E/a. Pairing with Q costs at most 1/a; the outgoing low factor 1/|h_l(a)| costs at most a. Consequently the second term in (3.1) contributes at most

2(2l+1)Lambda E Z^2/a

to D^2G_l. The leading term is -2i DG_l[g^2]. By (2.2) and ||g^2||_coeff-l1<=Z^2,

|a D^2(G_1+3G_0)[g,g]| <=(2C_B+12Lambda E) Z^2.                 (3.2)

This is an actual source-aligned quadratic estimate. It is not a worst-direction inverse assumption or a deleted tail.

## 4. Complete Taylor fields and finite low-output coefficients

Let U_0 be the exact sphere total field. Define complete outgoing fields u_m, m=1,...,4, recursively by their full sphere traces f_m:

f_m=-sum_{j=1}^m [g^j/j!] partial_r^j u_{m-j}(a),                (4.1)

where u_0=U_0, and for m>=1, u_m=E_a f_m with

E_a f(r,omega)=sum_{s>=0} f_s h_s(r)/h_s(a) P_s(omega).

These are the exact Taylor coefficients (without factorials) of the actual moving-wall problem once the full boundary remainder is estimated below; their definition alone does not presume convergence of an infinite shape series.

For low outputs, every expression in (4.1) is a finite polynomial test against the FULL Q. In particular, on the reference sphere

partial_r U_0=Q,
partial_r^2 U_0=-2Q/a,
partial_r^3 U_0=[-1+(s(s+1)+6)/a^2]Q_s in degree s,
partial_r^4 U_0=[4/a-(8s(s+1)+24)/a^3]Q_s in degree s.

For output l<=1 and m<=4 all transposed test degrees are <=1+mJ. On this band 1+s/a<6. The elementary ODE derivative bounds below give a safe multiplier bound 48^j j! for every order j<=4, also dominating the four displayed U_0/Q multipliers. Thus, setting R_0=1 and

R_m=sum_{j=1}^m 48^j R_{m-j}=2^(m-1)48^m (m>=1),

one obtains |(u_m farfield/(4pi))_l|<=(2l+1)R_m Z^m for l=0,1. No inverse or finite forward truncation is used: the proof transposes only a fixed output's exact full-source functional. In the scaled map, the m=3,4 terms are therefore bounded in the norm |component0|+|component1| by

7a R_3 Z^3 and 7a R_4 Z^4.                                     (4.2)

For the quadratic term combine its first-component bound R_2Z^2 with (3.2)/2. A sufficient coefficient is

C_2=R_2+C_B+6Lambda E.                                         (4.3)

## 5. Whole-source analytic norm: no finite field truncation

Set sigma=1/(4a) and for a zonal coefficient sequence define

||f||_{sigma,s,a}^2=4pi sum_{l>=0}|f_l|^2/(2l+1)
                    *exp(2sigma l)(1+l/a)^(2s).

For integer s>=0 the complete plane trace obeys ||p(a,.)||_{sigma,s,a}<=P_s, uniformly for a>=1, where the explicit constant is

P_s^2=4pi[81*9^(2s)+S_s],
S_s=sum_{l>=0}(2l+1)(1+l)^(2s)4^-l.

The sum S_s is an exact finite rational expression: apply (2D+1)(D+1)^(2s) to (1-z)^-1 at z=1/4, D=z d/dz. Proof of the bound: for l<=8a, use the exact Parseval identity sum(2l+1)j_l(a)^2=1 and the bounded weight <=e^4 9^(2s)<81*9^(2s). For l>8a, |j_l(a)|<=a^l/l! and l!>=(l/e)^l, with e<3 and exp(sigma)<4/3, give exp(sigma l)|j_l(a)|<=(1/2)^l. This controls the ENTIRE omitted source tail.

Multiplication by P_j has norm <=exp(sigma j)(1+j/a)^s on this weighted space. To see this without a dimension-dependent loss, use its nonnegative Gaunt matrix in the orthonormal Legendre basis. Its unweighted L2 norm is <=1 because |P_j|<=1. On its support |l-m|<=j the weight ratio is <=exp(sigma j)(1+j/a)^s. Entrywise domination by that constant times the nonnegative unweighted matrix gives the bound. Hence multiplication by g has norm <=M_s Z, with the explicit a-independent M_s=3*5^s for J<=4sqrt(a).

The complete outgoing radial operator satisfies, for every integer t>=0 and r>=a/2,

|partial_r^t h_l(r)| <=D_t(1+l/a)^t |h_l(r)|,
D_t=8^t t!.                                                   (5.1)

Base t=0,1 follows from h_l'=h_{l-1}-(l+1)h_l/r and |h_{l-1}|<=|h_l| (l=0 directly). Differentiating h''=-2h'/r-(1-l(l+1)/r^2)h proves (5.1) by induction: derivatives of 2/r are <=2^(j+2)j!(1+l/a)^(j+1), derivatives of the second coefficient are <=5(1+l/a)^2 for j=0 and <=2^(j+2)(j+1)!(1+l/a)^(j+2) for j>=1. Their binomial sums are dominated by 8^(t+2)(t+2)!.

For |r-a|<=1/8, positivity of the squared-Hankel polynomial gives

|h_l(r)/h_l(a)|<=exp(sigma_0(l+1)),
sigma_0=log[a/(a-1/8)]<=1/(4a)=sigma.                           (5.2)

Thus all the complete fields in (4.1) extend as EXPLICIT analytic series to a collar containing every new wall and the entire exterior beyond it. This is a constructed auxiliary Helmholtz field from known coefficients. It does not assert that an unknown physical field was already defined inside its old material.

For actual finite constants, set

B_{j,s}=2^((s+1)j)P_s+D_j P_{s+j},
C_{m,s}=sum_{j=1}^m (M_s^j/j!) *
         [B_{j,s} if j=m, otherwise D_j C_{m-j,s+j}].             (5.3)

Then ||f_m||_{sigma,s,a}<=C_{m,s}Z^m. The first term of B bounds mu^j p by the multiplication estimate; the second bounds the known outgoing sphere term. Only indices m+s<=7 are needed below. These are explicit positive finite expressions, not unspecified constants-exist assertions.

## 6. Whole moving-wall remainder and outgoing correction

Let V=U_0+u_1+...+u_4. Its complete own-wall defect at r=a+g is b_g=V(a+g,.). Taylor's formula with integral remainder and (4.1) give exactly

b_g=sum_{m=0}^4 [g^(5-m)/(4-m)!]
       *integral_0^1(1-t)^(4-m) partial_r^(5-m)u_m(a+t g,.) dt.   (6.1)

This remainder retains all source and output modes. To bound evaluation at the varying radius in L2, use F(a+tg,omega)=F(a,omega)+integral_a^(a+tg)partial_r F(r,omega)dr and Minkowski, rather than interchanging a variable radius with a fixed-radius L2 estimate. Apply the same argument to angular derivatives; the chain term is bounded by ||grad g||/a<=16Z<=2. Equations (5.1)-(5.2) imply a safe evaluation constant

E_t=8(D_t+D_{t+1}+D_{t+2})

from ||f||_{sigma,t+2,a} to the evaluated norm ||.||_L2(S2)+a^-1||grad_S .||_L2(S2). The incident term partial_r^t p evaluated on the graph has that norm <=sqrt(4pi)(t+5).

For q=5-m define K_0=sqrt(4pi)(10)+E_5 P_7, and for m>=1 define K_m=E_q C_{m,q+2}. The fully explicit constant

C_*=sum_{m=0}^4 [(1+16(5-m))/(5-m)!] K_m                       (6.2)

therefore gives

||b_g||_L2(S2)+a^-1||grad_S b_g||_L2(S2)<=C_* Z^5.              (6.3)

The factor1+16q includes differentiation of g^q, so large angular derivatives are not omitted. Surface Jacobian and inverse metric on r=a+g give

||b_g||_L2(Gamma_g)+||grad_Gamma b_g||_L2(Gamma_g)<=3a C_* Z^5.

For this entire graph family, area<=16pi a^2, R<=2a and beta>=a/4. Let e be the ACTUAL outgoing correction on its full own exterior, with boundary -b_g. The explicit B004 outgoing boundary inequality gives

||partial_nu e||_2<=72a C_*Z^5.

Its complete Green farfield then has norm <=600pi a^2 C_*Z^5. By exterior uniqueness, V+e is precisely the actual original-plane response of the graph: V has the original incident coefficient, every auxiliary u_m is outgoing, the correction is outgoing, and the total trace on every wall is zero. The scaled two-component low output of e is bounded by

1000 C_* a^3 Z^5.                                              (6.4)

The factor a^3 is kept, not renamed a uniform small constant. This is the paid whole-PDE error in A003's suggested interface.

## 7. Combined finite feasibility interface and remaining acceptance boundary

Combining (3.2), (4.2)-(4.3) and (6.4) yields for the COMPLETE actual map

|mathcal G(z)-mathcal G(0)-Dmathcal G(0)z|
 <= C_2 Z^2 +7a R_3 Z^3+7a R_4 Z^4+1000 C_* a^3 Z^5.            (7.1)

All constants in this display are given above independently of a. For a true source-aligned displacement Z<=K/a, the right side is O_K(a^-2), with its explicit coefficient. This resolves the full nonlinear-budget arrow conditionally needed by A003; it is NOT an N-uniform full matching statement.

If A003's selected four columns have an actual real inverse bounded by L uniformly for all sufficiently large a, and ||mathcal G(0)||<=K0/a, Brouwer on the REAL coefficient ball of radius2LK0/a proves a finite degree0/1 root once that radius is <=1/8 and L times the right side of (7.1) on it is <=LK0/a. The map is z -> -[Dmathcal G(0)]^-1[mathcal G(0)+nonlinear remainder]. It preserves the ball under those inequalities. No derivative-Lipschitz claim is needed for this existence argument.

This final paragraph is an interface, not an independently frozen theorem of this author: the full exact high-band tangent/source asymptotic and its sufficient a-threshold remain A/lead dependencies, and the complete assembled proof has not had fresh nonauthor review or verifier acceptance. Even an accepted finite degree0/1 pair would remain finite data; the full residual and higher-N feasibility are separate. CB and SC remain unresolved.
