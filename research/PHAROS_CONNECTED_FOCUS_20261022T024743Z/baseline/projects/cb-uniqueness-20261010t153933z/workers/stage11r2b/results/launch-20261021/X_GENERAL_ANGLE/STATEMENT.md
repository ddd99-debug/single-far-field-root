# First rational-angle resonance of the complete actual two-wall jet

Fix k>0 and d in the unit sphere in R^3, and retain the coefficient-one incident plane p_0(z)=exp(ik d dot z). For j=1,2 let D_j be nonempty bounded open obstacles with path-connected material, connected complete compact embedded one-sided C-infinity boundaries Gamma_j, and connected own exteriors G_j=R^3 minus closure(D_j). Let U_j=p_0+s_j be the actual sound-soft fields, smooth up to their own walls, with (Delta+k^2)U_j=0 on G_j, U_j=0 on Gamma_j, and outgoing s_j. Use the complete complex far-field convention s_j(R omega)=exp(ikR)F_j(omega)/(4 pi R)+O(R^-2). Let E be the unbounded component of G_1 intersect G_2. Suppose F_1=F_2.

Assume Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth embedded closed curve C of length L. At every point of C assume that the tangent normal sector of the actual common fluid has the constant opening alpha=pi*p/q, where p,q are integers, 0<p<q, gcd(p,q)=1, and q>=2. Write nu_j for the normal from D_j into G_j. Thus nu_1 dot nu_2=-cos(alpha); the angle of these normals is pi-alpha. Orient arclength s in R/(L Z) by T=gamma'=nu_1 cross nu_2/sin(alpha). Define the periodic normal frame and its real coefficients by

 e_2=nu_1,  e_1=(nu_2+cos(alpha)nu_1)/sin(alpha),
 T'=kappa_1 e_1+kappa_2 e_2,
 e_1'=-kappa_1 T+tau e_2,  e_2'=-kappa_2 T-tau e_1.

A prime means d/ds. In the tube Phi(s,x,y)=gamma(s)+x e_1(s)+y e_2(s), put z=(x,y), ell_1=(1,0), ell_2=(cos(alpha),sin(alpha)), eta_j=J ell_j, where J(x,y)=(-y,x). The two original walls have smooth periodic exact graph descriptions

 z=t ell_j+f_j(s,t)eta_j,  f_j(s,0)=partial_t f_j(s,0)=0.

Set g_j(s,z)=eta_j dot z-f_j(s,ell_j dot z). Locally G_1 is g_1>0 and G_2 is g_2<0. The common-fluid part g_1>0,g_2<0 belongs to E. The other two fluid parts have respectively g_1>0,g_2>0 and g_1<0,g_2<0; the remaining part g_1<0,g_2>0 is common material. Their tangent sector widths are alpha, pi-alpha, pi-alpha, alpha. No field is assigned to common material and no equality in hidden common fluid is assumed.

Here are finite operations defining every coefficient used in the conclusion. Write r_perp^2=x^2+y^2, H_m=Im(x+iy)^m and C_m=Re(x+iy)^m for nonnegative integers m, and let J_rot=-y partial_x+x partial_y. Put

 rho=kappa_1 x+kappa_2 y, h=1-rho, D=partial_s-tau J_rot,
 beta=D rho, K_2=kappa_1^2+kappa_2^2.

The tube is chosen small enough that h>0. All differential products act on everything to their right. For each integer j>=0 define a homogeneous-degree-raising operator

 B_j=(j+1)rho^j D^2+j(j+1)rho^(j-1)beta D
       +1_{j=0}k^2+(j+1)K_2 rho^j/4
       +j(j+1)rho^(j-1)(D beta)/4
       +5(j-1)j(j+1)rho^(j-2)beta^2/24.                 (1)

Terms with a zero prefactor and a negative power of rho are omitted; no division by rho is intended. Multiplication operators in (1) are distinguished from D. For m>=2 and a homogeneous polynomial Q of degree m-2, expand Q=sum_{a+b=m-2}Q_ab (x+iy)^a(x-iy)^b, and define

 I_m Q=sum_{a+b=m-2} Q_ab (x+iy)^(a+1)(x-iy)^(b+1)/[4(a+1)(b+1)].       (2)

This is a real operator on real polynomials and Delta_perp I_m Q=Q, where Delta_perp=partial_x^2+partial_y^2.

For any finite preceding sections W_0,...,W_{m-1}, homogeneous of their indicated degrees with smooth coefficients in s, define

 F_m=-sum_{l=0}^{m-2} B_{m-2-l}W_l,   P_m=I_m F_m,
 b_{j,m}=-sum_{l=0}^{m-1}sum_{a=1}^{l}
       ([t^(m-l+a)] f_j(s,t)^a)/a! * (partial_{eta_j}^a W_l)(s,ell_j),
 u_m=b_{1,m}-P_m(s,ell_1),
 R_m=b_{2,m}-P_m(s,ell_2)-cos(m alpha)u_m.              (3)

Here [t^v] means a finite Taylor coefficient, with factorial denominators included. In particular (3) is a finite operation on the original wall jets, not an unspecified remainder. The reconstruction at degree m is

 W_m=P_m+u_m C_m+R_m H_m/sin(m alpha)  if q does not divide m;             (4)
 W_m=P_m+u_m C_m+a_m(s)H_m,  R_m=0    if q divides m,                     (5)

where every a_m is retained as a smooth function. Start with W_0=W_1=0.

For a positive integer n divisible by q and a smooth scalar function a, define Q_{n,n}[a]=a H_n, set every section below n to zero, and apply (3)--(4) at the successive degrees n+1,...,n+q-1. Define the real scalar differential operator

 L_{n,p,q}a=R_{n+q}                                                   (6)

from these preceding sections by (3). This definition includes both walls and the entire Euclidean tube operator. It uses B_0,...,B_{q-2} and f_j through degree q+1.

The following conclusions hold.

(A) The actual fields have the same full one-sided jet on C. Multiplying it by sqrt(h) defines the actual sections W_m used in (3)--(5). Every nonzero element of V=span_R{Re U_1,Im U_1}, interpreted on G_2 by applying the same real linear combination to U_2, has a finite least normal degree as a section on C or on any nonempty open subarc. Its least degree n belongs to q N={q,2q,...}, and its section is a(s)H_n with real nonzero-as-a-section a. It necessarily satisfies L_{n,p,q}a=0. Complex leading sections satisfy the same equation. These are necessary finite-jet conditions, with no assertion that every multiple of q is physically realizable.

(B) Write (n+1)_j=product_{v=1}^j(n+v), with empty product 1, sigma=cos(n alpha), epsilon=(-1)^p and epsilon_N=sigma epsilon. The order of L_{n,p,q} is at most q-1. Its coefficient of partial_s^(q-1) is exactly

 q=2t:  (-1)^(t-1) epsilon_N n tau/[4^(t-1)(n+1)_(q-1)],                  (7)

 q=2t+1: (-1)^t epsilon_N n A_q/[2*4^t(n+1)_(q-1)],                      (8)

 A_q=c_1-epsilon c_2-epsilon sin(alpha)kappa_1
                         -(1-epsilon cos(alpha))kappa_2,
 c_j=partial_t^2 f_j(s,0).

Thus the highest coefficient vanishes exactly on {tau=0} in the even case and on {A_q=0} in the odd case. There is no division at those sets. All lower coefficients l_{n,v}(s), 0<=v<=q-1, are exactly specified by (1)--(6): carry formal derivative symbols a_0,...,a_q with partial_s a_v=a_{v+1} whenever that derivative is used, and read the coefficient of a_v. No derivative beyond a_q occurs, and the coefficient of a_q cancels in the even case. This gives, in particular, an explicit finite definition of every lower-order degeneracy set

 Z_{n,r}={s:l_{n,v}(s)=0 for every v>r},  0<=r<q-1,
 Z_{n,-1}={s:l_{n,v}(s)=0 for all 0<=v<=q-1}.                           (9)

The formula is not a claim of fixed order on a singular set.

(C) Equations (3)--(5) also define the complete forced system at every later resonance. Precisely, at a resonant degree n with an actual compatible preceding state, set a_n=0 in (5) and advance to degree n+q-1 by (3)--(4), keeping the entire preceding state. Let G_n be R_{n+q} of that column. Then the actual next row is exactly

 L_{n,p,q}a_n+G_n=0.                                                    (10)

The current column a_n H_n and all earlier resonant functions are retained. The newly available a_{n+q} is not determined by (10). The definition of G_n is (1)--(5) with that one coefficient set to zero; it includes every inherited PDE and wall term. On a connected interval where L has fixed positive order r and l_{n,r} is nowhere zero, the solutions of (10) have the complete companion-system form Y=Phi(c+integral Phi^(-1)f), with Y=(a_n,...,a_n^(r-1)), companion matrix determined by l_{n,v}/l_{n,r}, f=-e_r G_n/l_{n,r}, Phi a real fundamental matrix, and every constant vector c retained. Here e_r is the last coordinate vector. If the interval is a whole periodic circle and Phi(0)=I, periodicity requires (I-Phi(L))c=Phi(L)integral_0^L Phi^(-1)f. At singular points only the undivided equation (10) is asserted. No finite-dimensional monodromy for the infinite tower is asserted.

For the actual phase space define V_m={v in V:W_l[v] is identically zero on C for all l<m}. The only possible strict drops are at m in q N, V_m eventually equals zero, and

 sum_{n in q N}dim_R(V_n/V_{n+1})=2,
 V_n/V_{n+1} injects into ker_per L_{n,p,q}.                              (11)

Here ker_per denotes real smooth L-periodic solutions. Each leading coefficient on original wall 1 is n a(s)t^(n-1), and on wall 2 it is -n sigma a(s)t^(n-1), for their respective material-outward normal sources. Formula (11) is a consumer of proved kernel bounds, not a universal such bound. Later amplitudes of a fixed field obey (10), not an unforced replacement.

(D) There is a uniform actual-pair exclusion for every p,q in the statement. Suppose a nonempty open subarc I of C satisfies

 kappa_1=kappa_2=tau=0,
 f_j(s,t)=d_j(s)t^(q+1)+O(t^(q+2)),  j=1,2,                             (12)

where all Taylor coefficients of degrees 2,...,q vanish identically on I and d_j are smooth real functions. Remainders in (12) mean the corresponding finite smooth Taylor remainders. On this subarc the exact first operator for every n in q N is

 L_{n,p,q}a=n sigma[epsilon d_1-d_2]a.                                  (13)

Consequently the original equal-data pair necessarily has d_2=epsilon d_1 throughout I. A violation at even one point excludes F_1=F_2. This is a family for every denominator q, with arbitrary functions d_j and arbitrary higher jets; the violating condition is relatively open within the stated straight-frame/lower-jet class. It is not claimed open among unrestricted geometries or that arbitrary jets admit a global physical realization. The condition is applied only to the unchanged original walls.

If d_2=epsilon d_1 in (12), the first row is identically zero. The next possible independent row for that origin is degree n+2q, with all sections and a_{n+q} retained by (3)--(5); it is not eliminated here. In the exactly straight, fixed, flat-wall local geometry all resonant compatibility rows vanish, as witnessed coefficientwise by the radial formula in the proof. This diagnostic is local and is not a closed-loop scattering pair.

The conventions calibrate q=2 to e134fee5ad2d6fa8 and the full forced-row definition in 5c672a0e2a039ba2; q=3 in the planar frame kappa_1=-K, kappa_2=tau=0 calibrates to f240adcc527d81d1, and its matched subcase to 9f9202935386ed39. No general X-to-orthogonal reduction, analytic wall, Taylor convergence, material PDE extension, hidden-fluid equality, nonresonance, simple spectrum, new incidence, or general CB/SC uniqueness is asserted.
