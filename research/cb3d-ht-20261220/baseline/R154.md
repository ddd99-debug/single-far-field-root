---
fact_id: 97a3c2ad3e87809a
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, e134fee5ad2d6fa8, 352e15c5acb74e86, 5c672a0e2a039ba2, f240adcc527d81d1, 9f9202935386ed39]
glossary_introduces: {}
external_refs: []
---

## statement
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

## proof
# Proof

Execution backend: PHAROS. This is one complete candidate. Its mathematical dependencies are the accepted facts 2c98210dc59fde04, e134fee5ad2d6fa8, 352e15c5acb74e86, 5c672a0e2a039ba2, f240adcc527d81d1, and 9f9202935386ed39. The first supplies actual smooth-wall nonflatness and the two real physical phases; the other facts fix the calibrated conventions and already accepted special rows. The arbitrary-angle calculation below is proved directly. No unverified general-angle draft or computational output is a premise.

## 1. Actual domains and finite normal sections

By fact 2c98210dc59fde04, the two fields agree on E, are smooth on their own fluid closures near the curve, and have common full one-sided jets at an exposed transverse curve. The fact also states that every nonzero real phase of the original unit-plane field has a nonzero finite full boundary jet at every original wall point, and that V has real dimension two. We explain the geometric and finite-section uses of these assertions precisely.

The intersection of the positive sides of two nonparallel normals in a two-dimensional normal plane has opening pi minus their mutual angle. In the prescribed frame, nu_1=e_2 and nu_2=sin(alpha)e_1-cos(alpha)e_2. The first fluid tangent half-plane is y>0. The second is sin(alpha)x-cos(alpha)y>0. Writing (x,y)=r(cos(theta),sin(theta)), their common part is 0<theta<alpha. The other fluid sectors are alpha<theta<pi and pi+alpha<theta<2pi. The remaining sector is pi<theta<pi+alpha. This establishes the normal-angle conversion and the four widths in the statement.

The formulas for e_1,e_2 are periodic and smooth because sin(alpha)>0 and nu_1,nu_2 are periodic smooth fields along the embedded circle. They form an orthonormal pair perpendicular to T. Differentiating their mutual scalar products gives exactly the three frame equations in the statement. This does not require the triple (T,e_1,e_2) to be positively oriented; indeed with the stated T it is negatively oriented. The metric and Laplacian calculations use the frame equations, not that orientation.

The differential of Phi is nonsingular on the zero section. Local inverse-function neighborhoods together with compactness give a single sufficiently small embedded tube: if injectivity failed at arbitrarily small radii, two colliding points would have subsequences limiting to the same point of the embedded curve, contradicting injectivity in a local inverse-function neighborhood. The wall implicit-function derivatives in the eta_j direction are nonzero at t=0, so their exact fiber graphs exist after reducing this tube. Their fluid signs are the ones printed in the statement. The two defining functions give local transverse coordinates; the common-fluid sector in a small coordinate box is connected. Since the curve is exposed, that sector meets E, and hence belongs to E. The rest of the own-fluid union is not identified between the fields.

Take Taylor derivatives of either own-fluid field at the curve, for example by using any smooth extension through that one wall merely to name the jet. Equality of all derivatives on the common fluid and their boundary limits identifies these jets. The extension is not assumed to solve Helmholtz in material. The actual wall traces give both Taylor substitutions; the actual differentiated PDE gives its coefficient equations. Multiplication by sqrt(h), which is a real nonzero smooth unit, preserves these zero traces and the first nonzero degree.

If a nonzero v in V had every normal section zero as a function on a nonempty open arc, all s derivatives of those sections would vanish there. The smooth coordinate change would then give a zero full boundary jet at any point of that arc, contradicting 2c98210dc59fde04. A finite first normal section therefore exists on every such arc and on the whole loop. This argument allows tangentially flat lower section germs and pointwise changes of normal order; none are discarded.

## 2. Exact operator and finite reconstruction

From the frame equations,

 Phi_s=h T+tau(x e_2-y e_1), Phi_x=e_1, Phi_y=e_2.

The metric is h^2 ds^2+(dx-tau y ds)^2+(dy+tau x ds)^2 and its volume density is h. Substitution of its inverse into h^(-1)partial_i(h g^{ij}partial_j) gives

 Delta=Delta_perp-h^(-1)(kappa_1 partial_x+kappa_2 partial_y)
                    +h^(-1)D h^(-1)D.

Since D h=-beta, its final term is h^(-2)D^2+h^(-3)beta D. Set W=sqrt(h)v, so v=h^(-1/2)W. Differentiation gives

 D(h^(-1/2))=beta h^(-3/2)/2,
 D^2(h^(-1/2))=(D beta)h^(-3/2)/2+3beta^2 h^(-5/2)/4.

The transverse first derivatives cancel under this substitution, leaving K_2/(4h^2). The complete gauged equation is consequently

 [Delta_perp+D(h^(-2)D)+k^2+K_2/(4h^2)
                   +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.                 (14)

This reproduces the exact tube operator of 352e15c5acb74e86 by direct calculation in the present general frame. In the finite normal Taylor expansion, h^(-2) has degree-j coefficient (j+1)rho^j, h^(-3) has degree-j coefficient (j+1)(j+2)rho^j/2, and h^(-4) has degree-j coefficient (j+1)(j+2)(j+3)rho^j/6. These identities follow by differentiating the geometric series finitely at rho=0. Inserting them in (14) gives every term of (1), including both beta D and the scalar D beta. Terms of degree j outside Delta_perp raise a normal polynomial's degree by j. Thus degree m-2 of (14) is exactly Delta_perp W_m=F_m in (3).

In complex transverse coordinates z_+=x+iy,z_-=x-iy one has Delta_perp=4 partial_{z_+}partial_{z_-}; applying it term by term proves (2). The kernel on homogeneous degree m polynomials is exactly span{C_m,H_m}, since the same monomial identity forces all coefficients with both exponents positive to vanish. Real polynomials are preserved because conjugation exchanges the two exponents and preserves their real denominators.

For a homogeneous section W_l, finite Taylor substitution in a wall is

 W_l(t ell_j+f_j eta_j)=sum_{a=0}^l t^(l-a)f_j^a
                          (partial_{eta_j}^a W_l)(ell_j)/a!.

For l<m the a=0 term has no degree-m coefficient. All the other contributions are precisely the double sum defining b_{j,m}. Since f_j has order at least two, only finitely many of its coefficients occur, and the largest needed coefficient in this term has degree m-l+1. This proves that the formula includes all graph shifts and factorials.

The first wall sets the C_m coefficient to u_m. The second wall sets the H_m coefficient as in (4), unless sin(m alpha)=0. Because p and q are coprime, this sine vanishes exactly when q divides m. In that case the remaining condition is R_m=0 and the H_m coefficient is free at this degree, giving (5). There are no other polynomial homogeneous freedoms. At degrees zero and one the two zero traces force W_0=W_1=0.

For a first nonzero section n, the equation is Delta_perp W_n=0 and both tangent-ray values vanish. The first value removes C_n, and the second requires q|n; n=0 is already zero. This proves n in q N and W_n=a H_n. There are no intermediate resonances at n+1,...,n+q-1. The reconstruction therefore defines a real linear differential operator (6) and forces its value to vanish for an actual leading section. It needs f_j only through degree q+1 and B_j only through j=q-2. This proves (A) and the finite definition in (B).

## 3. Derivative order and the only paths to the principal coefficient

For the isolated leading column Q_{n,n+r}[a], induction in r through (3)--(4) gives derivative order at most 2 floor(r/2). In the PDE sum the contribution of B_j to gap r acts on gap r-j-2 and increases s derivative order by at most two. The wall sum uses gaps at most r-1 and adds no s derivative. These two bounds give the claimed induction; multiplication, I_m, and ray evaluation do not increase derivative order.

Write

 c_h=(-1)^h/[4^h h!(n+1)_h], h>=0.                                    (15)

At every even gap 2h before the first resonance the coefficient of a^(2h) is c_h r_perp^(2h)H_n. Indeed the only way to reach that order is to use the principal partial_s^2 of B_0 at every step. The identity

 Delta_perp(r_perp^(2h)H_n)=4h(n+h)r_perp^(2h-2)H_n

follows from (2), and gives (15). This polynomial vanishes on both rays, so no harmonic correction is needed for its highest derivative. At an even final gap q=2t, the same candidate for a^(2t) has zero ray difference; boundary shifts have at most 2t-2 derivatives. Hence the a^(q) term cancels from (6).

We now calculate the next coefficient uniformly. An s derivative falling on a smooth geometric coefficient decreases by one the number of derivatives falling on a. At an even gap 2t, all paths yielding 2t-1 field derivatives must use exactly one cross term -2tau J_rot partial_s in D^2 and otherwise the pure partial_s^2 terms. A positive-degree metric term costs at least one additional normal degree; an accompanying boundary shift or another positive-degree term needed to restore even parity would cost a second lost derivative. Such paths cannot reach 2t-1. Wall shifts alone likewise have order at most 2t-2. Therefore the coefficient in question can be computed with tau frozen and the other positive-degree geometric/wall terms set to zero, keeping exactly one power of tau. The term -tau'J_rot and any derivative of tau has two rather than one lost field derivatives, so does not enter this coefficient.

At an odd gap 2t+1, the maximum order 2t arises from exactly one quadratic-wall shift (cost one) or exactly one degree-one principal metric term 2rho partial_s^2 (cost three instead of two), with all other steps pure partial_s^2. No tau term can enter: it loses a field derivative without changing the normal parity, so an additional odd-cost insertion would lower the order below 2t. Terms containing beta D or scalar potentials also have smaller field derivative count. Derivatives of kappa_j or quadratic wall coefficients lower the count. These observations allow those coefficients to be frozen in the following finite angular computations. They are an accounting of principal terms only; the full un-frozen lower terms remain in (1)--(6).

For any homogeneous degree-d polynomial with angular restriction u(theta), Delta_perp restricts to u''+d^2 u. For N=n+q let e_N=cos(N alpha)=epsilon_N. If f is twice differentiable on [0,alpha], integration by parts gives the exact identity

 integral_0^alpha sin(N theta)(f''+d^2 f)dtheta
 =N[f(0)-e_N f(alpha)]+(d^2-N^2)integral_0^alpha sin(N theta)f(theta)dtheta. (16)

In particular, if a final source has angular projection J_F and prescribed final boundary values b_1,b_2, its compatibility projection is

 J_F-N(b_1-e_N b_2).

The ray-difference residual (6) is e_N/N times this expression, because the chosen particular polynomial has that projection by (16). This fixes the normalization used below.

## 4. Even denominators: the uniform twist coefficient

Let q=2t, so p is odd. Put N=n+2t. At gap 2r, 1<=r<t, let z_r(theta) be the angular coefficient of tau a^(2r-1). Its two boundary values are zero by the derivative count in Section 3. Put z_0=0. The PDE coefficient is

 [partial_theta^2+(n+2r)^2]z_r=-z_{r-1}+2n c_{r-1}cos(n theta).          (17)

The first term comes from -partial_s^2 of the preceding cross-term coefficient; the second comes from +2tau J_rot partial_s of (15). Define

 J_0=integral_0^alpha sin(N theta)cos(n theta)dtheta
       =N/[2t(n+t)].                                                  (18)

To verify (18), use sin N cos n=(sin((N+n)theta)+sin((N-n)theta))/2. Both endpoint cosines are -1 because p is odd and n alpha is an integer multiple of pi. Thus the integral is 1/(2n+2t)+1/(2t), giving (18).

For 1<=r<t put D_r=(n+2r)^2-N^2=-4(t-r)(n+t+r). Projecting (17) by (16) gives D_r integral sin(N theta)z_r=-integral sin(N theta)z_{r-1}+2n J_0 c_{r-1}. It follows by successive substitution that the final projected source at r=t is

 K_even=2n J_0 sum_{j=0}^{t-1}
             (-1)^(t-1-j)c_j/product_{r=j+1}^{t-1}D_r.                 (19)

An empty product in (19) is 1, including t=1. Its sum is

 (-1)^(t-1)t(n+t)/[4^(t-1)(n+1)_(2t-1)].                              (20)

Here is an explicit finite-difference verification. Substitute (15) and D_r into the summand. The two signs from the product of the negative D_r's cancel the external sign, leaving

 [1/4^(t-1)] sum_{j=0}^{t-1}
 (-1)^j/[j!(t-1-j)!(n+1)_j(n+t+j+1)_(t-1-j)].

Factoring 1/(n+1)_(2t-1), the remaining numerator in the summand is (n+j+1)_t. For a rising factorial (x)_m, direct subtraction gives Delta(x)_m=m(x+1)_(m-1), where Delta f(x)=f(x+1)-f(x). Induction gives Delta^r(x)_m=m!/(m-r)!*(x+r)_(m-r). The alternating binomial sum of order t-1 applied to (n+j+1)_t is therefore (-1)^(t-1)t!(n+t). Division by (t-1)! gives (20).

Combining (18)--(20) yields K_even=(-1)^(t-1)nN/[4^(t-1)(n+1)_(2t-1)]. Multiplying by e_N/N from (16) and restoring tau proves (7).

## 5. Odd denominators: quadratic-wall and curvature terms

Let q=2t+1, t>=1, and N=n+2t+1. Put b_j=c_j/2 for this section only, and M=b_1-epsilon b_2. Denote by f_r(theta), 0<=r<=t, the angular coefficient of a^(2r) at the odd gap 1+2r in the principal-term calculation. For r=t this denotes the sought final polynomial only if compatibility holds. The quadratic shift of the pure radial even column (15) prescribes

 f_r(0)=-n b_1 c_r,
 f_r(alpha)=-n sigma b_2 c_r.                                          (21)

The derivative of H_n in eta_j at ell_j is n times 1 or sigma; the derivative of the radial factor multiplies H_n and vanishes on either ray. This proves (21). At r=0 the angular equation has zero source. At r>=1 the principal terms in Section 3 give

 [partial_theta^2+(n+1+2r)^2]f_r
   =-f_{r-1}-2c_{r-1}(kappa_1 cos(theta)+kappa_2 sin(theta))sin(n theta). (22)

Define J_kappa as the integral of the product of sin(N theta) with the last angular factor in (22), excluding -2c_{r-1}. Put

 D_r=(n+1+2r)^2-N^2=-4(t-r)(n+t+1+r),  0<=r<t.

If I_r=integral sin(N theta)f_r, (16) and (21) give

 D_0 I_0=nN M,
 D_r I_r=-I_{r-1}-2c_{r-1}J_kappa+nN M c_r, 1<=r<t.

The final compatibility projection is

 K_odd=-I_{t-1}-2c_{t-1}J_kappa+nN M c_t.                              (23)

The coefficient of nN M in (23) is

 sum_{j=0}^t (-1)^(t-j)c_j/product_{r=j}^{t-1}D_r
              =(-1)^t/[4^t(n+1)_(2t)].                              (24)

The coefficient of -2J_kappa in (23) is

 sum_{j=0}^{t-1}(-1)^(t-1-j)c_j/product_{r=j+1}^{t-1}D_r
 =(-1)^(t-1)t(t+1)(n+t)(n+t+1)
                                  /[2*4^(t-1)(n+1)_(2t)].           (25)

For (24), factoring the denominators exactly as in Section 4 leaves the alternating order-t sum of (n+j+1)_t, divided by t!, and hence (-1)^t. For (25) it leaves the alternating order-(t-1) sum of (n+j+1)_(t+1), divided by (t-1)!; the difference formula in Section 4 evaluates this as (-1)^(t-1)t(t+1)(n+t)(n+t+1)/2. This proves both finite identities also at t=1.

The remaining integrals are

 integral sin(N theta)cos(theta)sin(n theta)dtheta
  =-epsilon sin(alpha)nN/[8t(t+1)(n+t)(n+t+1)],
 integral sin(N theta)sin(theta)sin(n theta)dtheta
  =-(1-epsilon cos(alpha))nN/[8t(t+1)(n+t)(n+t+1)],                    (26)

where all integrals are from 0 to alpha. For a direct verification, first write sin N sin n=[cos(q theta)-cos((2n+q)theta)]/2. The cos(theta) integral becomes

 epsilon sin(alpha)/2*[1/((2n+q)^2-1)-1/(q^2-1)],

and the sin(theta) integral becomes the same bracket multiplied by (1-epsilon cos(alpha))/2. Substituting q=2t+1 and subtracting the two rational fractions gives (26).

Insert (24)--(26) into (23). The result is

 K_odd=(-1)^t nN/[4^t(n+1)_(2t)]
    *[M-(epsilon sin(alpha)kappa_1+(1-epsilon cos(alpha))kappa_2)/2].    (27)

Finally multiply (27) by e_N/N as in (16), and replace 2M by c_1-epsilon c_2. This is exactly (8). The prefactors in (7) and (8) are nonzero for every permissible n,p,q. Their stated top-coefficient degeneracy sets follow. All lower coefficients remain the explicitly defined finite ones. Coefficientwise differentiation with independent symbols a_v proves the lower extraction rule and (9); it makes no division by a geometric function or an actual amplitude.

## 6. Complete forcing, constants, and the actual phase filtration

The equations and reconstruction are linear in all preceding sections. For an actual compatible state at a resonant n, (5) writes its section uniquely as the part with zero H_n coordinate plus a_n H_n. The response of the latter part at the next q-1 degrees is exactly the isolated column Q_{n,l}[a_n] in (6): the same linear equations apply, and the degrees below n of this difference are zero. The response of the former part is the old column defined in (C), including the entire original lower state. Taking the linear residual at n+q proves (10). Every source term is a term of the finite sums (1)--(3). No old harmonic is set to zero in the actual state. The split only defines coordinates for the forcing.

If l_{n,r} is nowhere zero on a regular interval, solving (10) for a_n^(r) gives the printed companion matrix, with superdiagonal ones and last row (-l_{n,0}/l_{n,r},...,-l_{n,r-1}/l_{n,r}). Differentiation verifies Y=Phi(c+integral Phi^(-1)f), and every solution has this form because differentiation of Phi^(-1)Y gives Phi^(-1)f. Thus no homogeneous constant is omitted. The periodicity identity follows by substituting s=0,L with Phi(0)=I. This discussion is only for one regular finite row with its actual forcing. It asserts neither invertibility nor a finite-dimensional model for the whole infinite tower. A zeroth-order row is simply l_{n,0}a_n=-G_n; if the operator vanishes, the equation is G_n=0 and imposes no condition on a_n at this row. Singular points always retain the undivided relation.

The sequence V_m is a descending sequence of subspaces of the actual two-dimensional V. Its intersection is zero: an element in that intersection has all normal sections zero along C, hence a zero full boundary jet at every curve point, contrary to the nonflatness statement of 2c98210dc59fde04 unless the element is zero. A descending sequence in a finite-dimensional vector space eventually has constant dimension and therefore is eventually constant as a subspace. Its intersection being zero, it eventually equals zero. The dimensions of its successive quotients sum to two.

For a v in V_n, all lower sections vanish. The argument in Section 2 says its degree-n section is zero if q does not divide n. If q divides n, that section is a_n[v]H_n and its next residual is L_{n,p,q}a_n[v]=0, even when a_n[v] is zero. The kernel of this leading-coefficient map on V_n is V_{n+1}, proving the injection in (11). Applying the same reasoning to a later real phase after a constant linear elimination is legitimate precisely because its earlier sections actually vanish. It does not make a later coefficient of the original complex field satisfy a homogeneous equation; that coefficient still obeys (10).

The leading physical source is computed by taking the normal derivative of h^(-1/2)aH_n. At the curve the multiplier equals one, and its differentiated contribution has normal order n, not n-1. The leading normal direction is eta_1 on wall 1 and -eta_2 on wall 2. Since partial_eta_j H_n(ell_j)=n or n sigma, the two source coefficients are n a and -n sigma a as claimed. Normal-direction corrections away from the curve have order at least one and affect higher powers only. This ties the amplitudes in (11) to the two original normal sources.

## 7. An all-denominator physical consumer and its exact degeneracy

Suppose (12) holds on I. Every derivative of kappa_j and tau also vanishes there. The gauged operator (14) is then exactly Delta_perp+partial_s^2+k^2. Put A_s=partial_s^2+k^2. There are no wall shifts before degree n+q because a first shift of a degree-n polynomial by t^(q+1) has degree n+q. Induction using the polynomial identity in Section 3 gives, within the first gap,

 W_(n+2h)=c_h r_perp^(2h)H_n A_s^h a,
 W_(n+2h+1)=0,                                                       (28)

whenever the indicated degree is less than n+q. All the ray values in (28) vanish, so the unique nonresonant harmonic corrections are zero. At n+q the PDE particular is either the next radial term of (28), for even q, or zero, for odd q. Its two ray values vanish in both cases.

At this degree the only lower wall shifts are those of W_n, with values n d_1 a and n sigma d_2 a. Any section of larger degree incurs degree greater than n+q under a first wall shift. More than one shift of W_n also has degree greater than n+q. Thus (3) reduces to

 R_(n+q)=-n sigma d_2 a+epsilon_N n d_1 a
                 =n sigma(epsilon d_1-d_2)a,

which proves the full formula (13), including the case of even q with a nonzero radial particular.

If epsilon d_1-d_2 is nonzero at a point, continuity supplies a nonempty connected smaller open arc J where it is nowhere zero. Choose any nonzero real v in V. It has a finite first normal section on J by Section 1, of some n in q N. Its leading amplitude a is not identically zero on J, but (13) forces it to vanish at every point of J. This contradiction proves the exclusion and the necessary equality throughout I. This argument can be read as local dimension zero for every possible leading degree, and it also applies to the complete two-phase filtration. It uses actual nonflatness, not a freely prescribed formal amplitude.

The class in (12) is parametrized locally by arbitrary smooth d_1,d_2 and arbitrary higher graph coefficients: the two displayed graph surfaces remain transverse because their linear tangent rays do not change. Nonzero epsilon d_1-d_2 at a fixed point persists under small changes of those functions in the stated class. A smooth embedded closed curve can contain a straight subarc, so the local hypothesis is not contradicted by closedness. These observations establish the asserted nonisolated local geometric family; they do not claim a global equal-data completion or general geometric coverage.

If d_2=epsilon d_1, formula (13) is the zero operator. The next resonant degree is n+2q. The unknown a_{n+q} and all intervening unique nonresonant sections enter its full forced row via (3)--(5). Nothing here sets its forcing to zero. In the special exactly flat straight local geometry, for any smooth a the coefficientwise expression

 sum_{h>=0} c_h r_perp^(2h)H_n A_s^h a                               (29)

satisfies every finite PDE row and both flat-wall traces. Equation (29) is only notation for compatible finite coefficients; convergence is not asserted. Taking sums of such columns for different n in q N includes every subsequent harmonic freedom, up to a triangular choice of its coordinate. Consequently all residual rows of this exactly flat local model vanish. This explains both the zero first row and why no universal finite next nonzero row or general phase-nullity bound follows solely from local recurrence. The straight axis in this diagnostic is not a closed curve in R^3, and no outgoing physical pair is constructed.

## 8. Exact calibration against the accepted cases

For q=2, p=1, the present frame is e_1=nu_2,e_2=nu_1 and T=nu_1 cross nu_2. It is precisely the frame of 5c672a0e2a039ba2. Write f_1=a_2 t^2+b t^3+..., f_2=e_2c t^2+f t^3+..., where a_2 and e_2c denote scalar coefficients rather than the frame vectors. Put delta_3=b+f. Formula (3) at degree n+2 evaluates to

 L_(n,1,2)A=-sigma n/[2(n+1)]
                *[2tau A'+tau' A+2(n+1)delta_3 A].                   (30)

For an explicit check, the degree n+1 harmonic is -nA[a_2 C_(n+1)+e_2c H_(n+1)]. The degree n+2 particular is r_perp^2(P H_n+Q C_n), where

 P=-[A''+(k^2+K_2/4-n^2 tau^2)A]/[4(n+1)],
 Q=n(2tau A'+tau' A)/[4(n+1)].

The required ray values are n[-b+(n+1)a_2 e_2c]A and sigma n[-f-(n+1)a_2 e_2c]A. Their resonant difference is -sigma n(b+f)A. The particular ray difference is 2sigma Q. Their difference is (30). Thus the quadratic-wall terms cancel without being omitted.

To compare with e134fee5ad2d6fa8, whose frame is (nu_1,nu_2), its twist tau_old is -tau, its third-wall derivative difference is Delta_old=6(b+f), and its leading amplitude a_old relates to the present one by A=-sigma a_old. Substitution of these equalities into (30) yields 2tau_old a_old'+tau_old' a_old=(n+1)Delta_old a_old/3, exactly that fact.

The complete next forced row uses B_0,B_1,B_2 in (1), which are respectively the L_0,L_1,L_2 of 352e15c5acb74e86 and 5c672a0e2a039ba2. At r=n+4 put S_j=[t^r]sum_{l<r}W_l on wall j. With sigma=(-1)^(n/2), that accepted raw angular residual is

 integral_0^(pi/2)sin(r theta)F_r(theta)dtheta+r(S_1-sigma S_2)
                         =r sigma R_r,                              (31)

by (16) and b_j=-S_j. The polynomial right inverse (2) has the same radial representatives at n+2 as those in the accepted formulas; the H_(n+2) coefficient is retained, and its whole n+3 wall response is included by (3). Thus the finite definition of the forced row, including its normalization and all old amplitudes, agrees with that fact. Applying its stated nowhere-zero-twist hypotheses recovers its integral obstruction; no recomputation or new assertion about its simultaneous-zero case is made.

For q=3 in the planar frame of f240adcc527d81d1, use kappa_1=-K, kappa_2=tau=0, zeta=sin(alpha), eta=cos(3alpha)=epsilon, c_j=f_j''(s,0), beta_j=f_j'''(s,0), lambda_j=f_j''''(s,0). Put

 R_1=(c_2+eta c_1/2)/zeta, R_2=(-eta c_2/2-c_1)/zeta,
 delta=(c_2-eta c_1)/zeta, P=K-delta,
 Lambda=lambda_2-eta lambda_1+2(beta_2 R_2-eta beta_1 R_1)
                                  -3(c_2^3-eta c_1^3).

The definitions (1)--(6) give exactly

 L_(n,p,3)a=-sigma n zeta/[8(n+1)(n+2)]
 *{P a''+[K'+2(n+1)delta']a'
    +[(P K^2+K'')/4-k^2 delta+(n+1)delta''
                      +(n+1)(n+2)Lambda/(3zeta)]a}.                  (32)

This is not a new q=3 algebra claim: f240adcc527d81d1 gives the same isolated two nonresonant polynomials, PDE particular, and both required wall values. Its displayed difference (particular value on ray 2 minus eta sigma times ray 1) minus the required difference is sigma n zeta/[8(n+1)(n+2)] times the expression in braces. Definition (3) takes the opposite difference, giving the sign in (32). The lower polynomials are unique by the nonresonant trace map, so no harmonic choice can alter this comparison. Independently, (8) has A_q=eta zeta P here, and gives the exact top coefficient of (32).

When c_2=eta c_1, delta=0 and Lambda becomes lambda_2-eta lambda_1-2sqrt(3)c_1(beta_1+beta_2). Formula (32) then reduces to the leading equation of 9f9202935386ed39. If the chosen actual fluid normals require reversing either wall ray or the normal-plane orientation, perform that constant coordinate/ray change first and transform the f_j accordingly; the finite operations (2)--(3) transform with the same traces. No inference that all planar third-angle source configurations have the positive-curvature/spectral/sign hypotheses of those facts is made.

## 9. Scope of the advance

The theorem provides one uniform finite first-resonance operator for every rational common-fluid angle, an explicit principal coefficient for both parities, a complete forced continuation definition, and an all-denominator actual-source mismatch restriction in (12). The latter supplies a new exclusion family for the previously untreated denominators, rather than a mere list of finite computations. Its straight-subarc and vanishing-lower-wall-jet assumptions are substantive restrictions.

The theorem gives no reason that an arbitrary hypothetical equal-data pair contains a subarc satisfying (12), that its first operator has small total periodic nullity, or that its later complete source system is inconsistent. These remain the first unpaid general arrows. In particular, the existence of the recurrence and its principal coefficient does not close general X, N, CB, or SC. All references to actual fields in this proof are in their own fluids or their own one-sided derivative limits. Neither a material extension nor Taylor convergence is used.

## intuition
The first rational-angle resonance is the first failure of the two-ray harmonic trace map. The entire Euclidean tube and both actual walls determine its finite residual. Angular Green identities extract its principal derivative uniformly for both denominator parities. Actual boundary nonflatness turns a pure wall mismatch in a straight-subarc class into an all-origin physical exclusion.
