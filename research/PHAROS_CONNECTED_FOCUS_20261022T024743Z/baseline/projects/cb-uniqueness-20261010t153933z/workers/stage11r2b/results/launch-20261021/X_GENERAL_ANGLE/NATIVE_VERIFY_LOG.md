started_at_utc: 2026-10-21T10:53:44.273218+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15e18-7bec-7352-8aa9-825a88e4a932
--------
user
Run_id: 20261021T105344Z_ba1164a1f46d. Statement: # First rational-angle resonance of the complete actual two-wall jet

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, read the cited facts, and write the verdict to the specified JSON file.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat AGENTS.md ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.
# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 项目先使用两名研究角色；工人或原生pharos sub如何分配由main依据承重问题决定。初始同时最多四个模型角色（main、研究工人/助手、正在运行的verifier合计），每项目最多一个在途验证。七名/八名登记worker不要求全部启动；禁止整批恢复旧任务、过期deadline或旧roundcap。上述并行限制是本次谨慎运行配置，不冒充用户逐字指令。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新论文；指定历史仓库与本项目已固定材料。原论文/定理必须按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

exec
/bin/bash -lc 'cat ../fact_graph/facts/2c98210dc59fde04.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.

## 3. The complete original source jet and compactness

In a smooth fluid normal collar the Euclidean metric is
dt^2+g_t, with
 g_t(v,w)=g((Id+tS)v,(Id+tS)w).
Writing H_t=partial_t log(sqrt(det g_t)), the real collar equation is
 U_tt+H_t U_t+Delta_(g_t)U+k^2 U=0.                      (3.1)
At t=0 its value is zero and U_t=q.

Fix y and theta and suppose every tangential derivative at y of
Im(exp(-i theta)q) is zero. Every tangential derivative of w_theta
itself at t=0 is already zero, from the entire Dirichlet trace.
We prove by induction on normal order that
partial_y^alpha partial_t^j w_theta(y,0)=0 for every multiindex alpha.
Orders j=0,1 are the two data just stated. For j>=2, differentiate
(3.1) j-2 times in t and arbitrarily in y. The coefficient of
partial_t^j is one. Every other term is a smooth real coefficient
times a derivative with normal order at most j-1, possibly with
more tangential derivatives. The induction hypothesis makes all
such terms zero. Thus the full one-sided jet is zero. This contradicts
Section 2. Smooth coordinate changes preserve flatness.

If all complex tangential q derivatives at y spanned a real space
of dimension at most one, there would be a real theta annihilating
their imaginary parts after multiplication by exp(-i theta).
This is precisely the excluded case. The span is therefore C,
and two finite derivatives have a nonzero real two-by-two determinant,
equivalently the imaginary determinant in part 1 of the statement.

For the uniform order, write q_R=Re q, q_I=Im q, and define the
symmetric real two-by-two matrix
 G_N(y)_(ab)=sum_(j=0)^N
       <nabla_Gamma^j q_a,nabla_Gamma^j q_b>,
       a,b in {R,I}.
Covariant and coordinate derivatives up through a finite order are
related by triangular real transformations with the identity at the
top order. Thus they generate the same span. At every y some finite
N makes G_N(y) positive definite by the just proved rank result.
This remains true on a neighborhood by continuity. A finite cover
of compact Gamma and monotonicity G_(N+1)>=G_N as quadratic forms
give a single N for which G_N is positive definite everywhere.
Its least eigenvalue has a positive minimum c.
The unit coefficient vector (-sin theta,cos theta) has quadratic
form exactly
sum_(j=0)^N|nabla_Gamma^j Im(exp(-i theta)q)|^2.
This proves the claimed phase-uniform bound on the complete wall.

## 4. First nonzero source current, including critical zeros

Take smooth coordinates z on the wall at a point. Section 3 ensures
that q has a first nonzero finite homogeneous Taylor polynomial P_m.
Multiplying finite Taylor expansions shows that the first possible
current coefficient is Im(conjugate(P_m)dP_m), of degree 2m-1.
If it is nonzero, no higher q term can contribute at that degree.

If it is zero, write P_m=A+iB with real homogeneous polynomials.
If A is identically zero, rotate by a constant phase first. On a
connected ball where A!=0, A dB-B dA=0 says d(B/A)=0.
The ratio is a real constant c there; the polynomial B-cA vanishes
on an open set and hence is the zero polynomial (successive
one-variable polynomial identities prove this). Therefore P_m has
one constant complex phase globally. Rotate to make it real A_m.
Section 3 still excludes vanishing of all imaginary derivatives,
so the rotated imaginary part has a first nonzero homogeneous
polynomial B_n at a finite n>m.

Write the rotated q=a+ib. Its current is a db-b da. The first
homogeneous coefficient is
 A_m dB_n-B_n dA_m,
because a starts at m and b at n; every unused term has strictly
higher coefficient degree. Euler's identities for homogeneous
polynomials give its contraction with E_z as (n-m)A_m B_n.
Both factors are nonzero polynomials and n-m>0, so this product
is nonzero. Thus the current has a nonzero finite jet at this point.
This covers m=0, for which the first possible expression
Im(conjugate(P_0)dP_0) is zero, and all critical zeros m>=1.
All order comparisons are finite smooth Taylor comparisons.

At each point some finite tensor derivative of kappa is nonzero.
For a sufficiently large finite M its squared derivative sum is
positive on a neighborhood. The finite-cover argument on compact
Gamma, followed by a positive minimum, gives c_K and one M for the
whole wall. No convergence or geometry-uniform order has entered.

## 5. The actual one-sided fluid current

The metric formula in Section 3 gives
 H_t=tr[S(Id+tS)^(-1)], H_0=H,
 partial_t H_t|_0=-tr(S^2).
At t=0 all tangential derivatives of U vanish. Evaluate (3.1) and
its first t derivative there:
 U_t=q, U_tt=-Hq,
 U_ttt=(H^2+|S|^2-k^2)q-Delta_Gamma q.                   (5.1)
In differentiating Delta_(g_t)U, the derivative of its coefficients
acts on a zero tangential jet; the remaining term is Delta_Gamma q.
Taylor's theorem gives the stated cubic field expansion with
smooth tangential remainders.

For J=Im(conjugate(U)grad U), the Helmholtz equation and real k give
 div J=Im(grad(conjugate(U))·grad U-k^2|U|^2)=0.
The pulled-back tangential one-form is
Im(conjugate(U)d_y U)=t^2 kappa+O(t^3).
Conversion to physical tangential vectors uses g_t and Id+tS,
both agreeing with their t=0 values to order t, so the leading
vector term is t^2 K.

For the normal component write U=tq+t^2 a+t^3 b+O(t^4), where
a=-Hq/2 and b is one sixth of the last expression in (5.1).
The coefficient at t^2 of Im(conjugate(U)U_t) is
Im(conjugate(q)a)=0. Its coefficient at t^3 is
2Im(conjugate(q)b)=-(1/3)Im(conjugate(q)Delta_Gamma q).
The product rule gives
div_Gamma K=Im(conjugate(q)Delta_Gamma q),
since the contraction of conjugate(grad_Gamma q) with grad_Gamma q
is real. This proves the displayed normal component and its sign.
In particular its first normal divergence cancels the first tangential
divergence, as required by div J=0.
For every mixed tangential jet of kappa, the corresponding mixed jet
of the coefficient of t^2 in the actual pulled-back current equals it.
Nonflatness therefore has a genuine fluid-side coefficient.
No sign of div_Gamma K or nonzero integrated flux is claimed.

## 6. Whole-wall sublevel estimates

We prove the elementary real one-dimensional estimate used here.
Let f be C^r on a bounded interval, r>=1, and |f^(r)|>=a>0 everywhere
on it. If the set S_e={x:|f(x)|<=e} has length ell>0, select
r+1 ordered points x_0,...,x_r in its closure with consecutive
spacings at least ell/(2r). One way is to use the distribution
function of Lebesgue measure restricted to S_e and choose successive
measure quantiles; coordinate distance is at least the intervening
measure. If an endpoint is not attained in the open interval,
approximate from within it, leaving the factor 2 in the spacing.
At each chosen point |f|<=e by continuity. The order-r divided
difference is
 sum_(j=0)^r f(x_j)/product_(l!=j)(x_j-x_l),
and its modulus is at most (r+1)e(2r/ell)^r.
Repeated Rolle's theorem applied to f minus its degree-r interpolation
polynomial identifies this divided difference with f^(r)(xi)/r!
for a point between the selected endpoints. Its modulus is at least
a/r!. It follows that
 length S_e <= C_r(e/a)^(1/r).                            (6.1)
Limit approximations handle unattained quantiles; sets of length zero
already obey the estimate.

Let f_theta(y)=Im(exp(-i theta)q(y)). At every point of the compact
product Gamma times R/(2pi Z), Section 3 gives a nonzero finite
coordinate derivative of f_theta. If its order r>=1, the symmetric
order-r derivative tensor is nonzero. Its homogeneous directional
polynomial cannot be identically zero; therefore some fixed coordinate
direction v has partial_v^r f_theta!=0 there. On a sufficiently small
rectangular coordinate patch, with one axis in direction v, and
sufficiently small phase interval, its absolute value has a positive
lower bound. If order zero suffices, |f_theta| itself has a positive
lower bound on such a product patch.

Choose finitely many smaller rectangles and phase intervals covering
the compact product, with the derivative lower bounds valid on each
whole rectangle. For fixed theta use all patches whose phase
interval contains theta. They cover Gamma at this theta. Apply (6.1)
on each line slice in the chosen direction, integrate in the other
coordinate, and use bounded smooth surface Jacobians. The largest
positive derivative order across these finitely many patches, or
one if none is positive, is an integer N_0>=1. Choose epsilon_0<=1
below every order-zero lower bound. Those patches then contain no
sublevel points. For r<=N_0 and 0<epsilon<=1,
epsilon^(1/r)<=epsilon^(1/N_0).
Summing the finite slice bounds proves the first area estimate,
uniformly in theta for this one fixed q.

For kappa, at each point Section 4 gives a nonzero finite coordinate
derivative of at least one of its real coordinate components.
Apply the same directional argument to that scalar component.
On a fixed chart |kappa|<=epsilon implies that component's absolute
value is at most C_patch epsilon by metric comparability.
A finite cover of Gamma gives an integer M_0>=1 and the second
area estimate. Enlarge C and decrease epsilon_0 to handle both.
The total wall area is finite. Letting epsilon decrease to zero
and using continuity from above of finite measure proves the
positive-area fixed-phase exclusion and area-zero current zero set.
An intersection curve has surface area zero, so the next section's
identically zero current on that curve is consistent with this result.

## 7. General exposed curves and the full coefficient tower

By Section 1 the two fields agree on E. At a transverse exposed
point choose the two smooth wall defining functions as two coordinates,
with their positive values denoting their own fluid sides; a third
coordinate runs along their intersection. A sufficiently small
coordinate box has connected common-fluid positive quadrant. Since
the point is in boundary E, the quadrant meets E and hence lies in E.
All Cartesian derivatives of the fields agree there. Smoothness to
each own wall makes their boundary derivative limits agree at the
curve. The zero wall trace implies
grad U_j=q_j nu_j on C_curve. Equality of these vectors and the
nonparallel real normals force both q_j and the common gradient to
be zero. This argument applies to every curve point and asserts
no equality on bounded common-fluid components.

The curve has a periodic unit tangent. In each oriented wall its
cross product with the wall normal is a nonvanishing conormal.
A smooth tubular wall coordinate along that vector supplies signed
r and periodic s on a sufficiently small collar of the compact curve.
Any specified smooth such coordinates may be used. Since q_j(s,0)=0,
its finite Taylor coefficients are a_l, l>=1. Multiplying finite
Taylor polynomials for conjugate(q_j)partial_r q_j gives coefficients
j Im(conjugate(a_i)a_j). The terms with i=j are zero; pairing the
(i,j) and (j,i) terms leaves (j-i)D_ij. The s component has coefficient
E_ij at degree i+j. The product rule gives
 D_ij'=Im(conjugate(a_i')a_j)+Im(conjugate(a_i)a_j')
       =-E_ji+E_ij.
Writing q_j=u+iv also gives
d kappa=d(u dv-v du)=2du wedge dv.
These statements hold to every finite order with Taylor remainders.
No convergence of the displayed infinite notation is used and no
inverse metric occurs in these covector identities.

The full current jet at every point of this curve is nonzero by
Section 4 applied to the original wall. The value itself vanishes
because q_j=0. If after one constant phase rotation the real and
imaginary sources begin at a<b with coefficients A,B, substitute
those two finite expansions into u dv-v du. The first transverse
term is (b-a)AB r^(a+b-1); the first longitudinal term is
(AB'-BA')r^(a+b). Higher real coefficients cannot change these terms
because the imaginary part has no degree below b. This proves the
two-phase coefficient formulas with their complete order conventions.

## 8. Forced transport and the conditional periodic consumer

For a regular scalar differential equation in the statement, solving
only for its highest derivative gives Y'=BY+f. Reality of B and
the product rule applied to conjugate(Y)Y^T yield
 W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
The same product rule for conjugate(Y_i)Y_j^T proves the mixed-system
identity, including both forcing terms and unequal matrix sizes.
When f=0, differentiating Phi(s,s0)^(-1)Y(s) shows it is constant.
The real fundamental matrix is invertible, because its inverse solves
the inverse linear equation with identity initial value. Therefore
W(s)=Phi W(s0)Phi^T and rank, including zero versus nonzero, propagates
on that regular connected interval. Periodic coefficients and actual
periodic Y give the stated monodromy constraint on W. This constraint
is necessary, not a converse reconstruction of Y. Directly differentiating
w=Im(conjugate(A)A') in the second-order case gives
w'=Im(conjugate(A)A''); insertion of the equation proves its forced
formula. If F=0, integration gives the loop condition
[exp(-integral_0^L c_1/c_2)-1]w(0)=0.
For an equation of order one its homogeneous complex solutions have
constant phase, but the mixed-system identity can still carry a
nonzero determinant between different onset degrees. All divisions
in this paragraph require the stipulated nonzero top coefficient.

For the physical filtration, V has dimension two by Section 1.
The source on the selected curve is zero for every element of V,
so V_1=V. The map w -> a_n[w] on V_n has kernel exactly V_(n+1).
It consequently induces an injective real map
 V_n/V_(n+1) -> C-infinity(R/(LZ);R).                     (8.1)
If w lies in every V_n, every transverse derivative of its source
vanishes as a function along the whole curve. Every further s
derivative also vanishes. Thus the complete tangential jet of
partial_nu_1 w is zero at every curve point. The collar induction
in Section 3 makes its full field jet zero there. If w were nonzero,
it would be a nonzero multiple of a w_theta and violate Section 2.
Hence the intersection of the descending V_n is {0}.

A decreasing sequence of subspaces of a two-dimensional space can
have only two strict dimension drops. After its last drop it is
constant; since its intersection is zero, it eventually is zero.
Dimension differences therefore telescope to
sum_(n>=1)dim(V_n/V_(n+1))=dim V=2.
Under the statement's additional hypothesis L_n a_n[w]=0, (8.1)
has image in ker_per L_n. Degrees outside A contribute zero by
hypothesis. Summing the dimension inequalities proves the consumer,
also if one of the kernel dimensions or their sum is infinite.
No L_n, bound on that sum, or general-geometry monodromy conclusion
has been assumed without being stated as an extra hypothesis.
In applying a derived coefficient recurrence, it must apply
homogeneously to the first nonzero coefficient of each actual
real phase in the indicated filtration. The equations of subsequent
coefficients may be forced, and the product-rule identities above
retain that forcing.

## 9. The existing orthogonal loop, with both physical phases retained

All hypotheses of e134fee5ad2d6fa8(B) now hold: the original same-plane
pair, exposed smooth closed orthogonal loop, exact stated tube and
wall graphs, and nowhere-zero real tau. That predecessor's statement
gives a constant phase rotation, distinct even field orders m<n,
and everywhere nonzero real amplitudes a_m,a_n for the physical
real and imaginary components. It gives the full logarithmic
transport
 a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau)
for each l=m,n, with beta_1,beta_2 the third wall derivatives,
including their factorial convention. It also gives the two
complete leading normal-source signs:
wall 2 multiplies a_l by l, and wall 1 multiplies it by
-l(-1)^(l/2).

Thus on either fixed wall the real source begins at a=m-1 with
coefficient A, and the imaginary source begins at b=n-1 with
coefficient B, exactly as defined in the statement. Their real
multipliers are constants in s. Adding and subtracting the two
logarithmic equations yields
 (AB)'=[-tau'/tau+(m+n+2)delta/(6tau)]AB,
 AB'-BA'=(n-m)delta AB/(6tau).
The functions A and B are nowhere zero, hence so is D_mix=AB.
Solving this scalar real equation gives its displayed formula with
|tau(0)|/|tau(s)|; the absolute value is legitimate because continuous
tau is nowhere zero and therefore has constant sign. Inserting these
identities into Section 7 proves both current coefficients.

At r=0 the derivative of order m-1 of the rotated q_j is
(m-1)! A, a real number. The imaginary part of its derivative
of order n-1 is (n-1)! B. Any real coefficient at that latter
degree contributes only a real product. Hence their imaginary
determinant is (m-1)!(n-1)!AB, nonzero everywhere.
Both the current and this determinant are invariant under the
constant phase rotation. Since the exponential in D_mix is real
and D_mix is nonzero and periodic, periodicity says exactly
integral_0^L delta/tau=0; this condition already belongs to the
predecessor. The computation furnishes no new exclusion if that
condition holds. It demonstrates the retained later phase of the
actual original source rather than a realization of arbitrary
solutions of the scalar equations.

## 10. Complete local smooth-wall diagnostic

This section reproduces the carrying local construction rather than
invoking an unexplained historical label. It is the construction in
C055, continuation_055/phase045/native_phase_045/P.md, Sections 7-10,
read at the exact fixed source recorded in the source ledger.
It is used only for the local limitation, not as an original pair.

Let z=x+iy, eta_0=pi/48, and for j=1,2,3 let S_j be the punctured
sector with continuous argument
 -pi/2-j eta_0 < arg z < pi+j eta_0.
These intervals have width less than 2pi. Put
w=exp(-i pi/4)z. On S_3 choose the holomorphic square-root branch
for which |arg w|<13pi/16, and define
 H_flat(z)=exp(-w^(-1/2)).
Then |H_flat(z)|<=exp(-c|z|^(-1/2)) with c=cos(13pi/32)>0.
Every derivative of order l is a finite sum of H_flat times powers
of w^(-1/2) and w^(-1); for 0<|z|<1 its absolute value is at most
C_l|z|^(-3l/2)exp(-c|z|^(-1/2)).
All these derivatives decay faster than any positive power of |z|.

Choose a real smooth angular cutoff chi equal to one on the closed
angular interval of S_1 and supported within S_2. Define
h(z)=chi(arg z)Re H_flat(z) on S_3, zero outside its angular support,
and h(0)=0. Such a cutoff is smooth on the angle circle since its
support avoids the omitted negative-quadrant ray. Angular derivatives
cost only powers of |z|^(-1), so the derivative bounds just given
show that h is real C-infinity on a small disk and all its derivatives
at zero vanish. On S_1 it equals Re H_flat and is harmonic.
Let v(x,y)=xy+h(x,y). It is exactly harmonic on S_1 and its Taylor
series at zero is xy, but no harmonicity is claimed in the angular
transition region.

To construct actual zero sheets, for x!=0 and |t|<1/4 write
 v(x,xt)/x^2=t+h(x,xt)/x^2.
Every derivative of the second term is a finite sum of derivatives
of h times powers of x^(-1); flatness makes it smoothly extend to
x=0 with every x derivative zero, uniformly for these t.
The smooth implicit function theorem, whose t derivative here is
one at (0,0), gives a smooth flat T(x) solving this zero equation.
Thus f(x)=xT(x) is a smooth flat function with v(x,f(x))=0.
Interchanging x and y yields smooth flat g(y) with v(g(y),y)=0.
After shrinking the disk,
 |f(x)|<=eta|x|, |g(y)|<=eta|y|, eta<min(1,sin(eta_0)/2).
Their graphs intersect only at zero: x=g(f(x)) implies
|x|<=eta^2|x|. Their tangent lines are the coordinate axes.
Away from zero each graph lies in S_1, and
v_y(x,f(x))=x+flat(x), respectively v_x(g(y),y)=y+flat(y),
is nonzero at sufficiently small nonzero points.

The graphs are nonanalytic at zero. On the positive real axis,
 h(x,0)=exp(-x^(-1/2)cos(pi/8))
                           cos(x^(-1/2)sin(pi/8)).
At x_h=(sin(pi/8)/(2pi h))^2 for positive integers h this is
strictly positive. If the flat f were analytic, it would vanish
identically near zero, contradicting its zero equation at these
x_h. The identical computation on the positive imaginary axis
proves nonanalyticity of g.

Choose rho>0 small enough for all these assertions and let
Q_loc=B_rho^2 times (-1,1), with third coordinate s. Within this
open cylinder define the relative solids and actual fluid sides
 D_1loc={y<f(x)}, G_1loc={y>f(x)},
 D_2loc={x<g(y)}, G_2loc={x>g(y)}.
Their internal walls are Sigma_1={y=f(x)} and Sigma_2={x=g(y)}.
They are smooth one-sided sheets meeting along x=y=0 with normals
(0,1,0) and (1,0,0). Their common exterior contains the positive
diagonal (x,y)=(a,a) for sufficiently small a>0, so the edge is
accessible.

The actual-domain check is essential. A nonzero point outside S_1
has angle between pi+eta_0 and 3pi/2-eta_0 and therefore
 x<=-sin(eta_0)|z|, y<=-sin(eta_0)|z|.
But f(x)>=-eta|z| and g(y)>=-eta|z|. It follows that y<f(x) and
x<g(y); the point lies inside both local solids. Consequently the
union of the two local exteriors is contained in S_1 times (-1,1).
The cutoff transition is hidden inside both solids. On the full
union of actual local fluid domains the functions
 U_j(x,y,s)=exp(iks)v(x,y)
therefore solve (Delta+k^2)U_j=0, agree on the common fluid, and
have zero trace on their entire internal own sheet. They are smooth
up to those sheets. Their real and imaginary parts are independent:
on the positive diagonal v>0 and the functions cos(ks),sin(ks)
are real linearly independent on (-1,1) for k>0.

Their full smooth jets at the edge equal those of exp(iks)xy.
If either admitted an analytic full-neighborhood continuation at
(0,0,s_0), its Taylor series would force equality with exp(iks)xy
in a neighborhood. Along x=y=a>0, however,
h(a,a)=exp(-(sqrt(2)a)^(-1/2))>0.
Those diagonal points lie in each actual fluid domain arbitrarily
near the edge. The asserted continuation is impossible. This is
a local statement with smooth walls, independent real phases
as local functions, and the exact homogeneous equation on
both actual fluid sides.

On Sigma_1, using v_x+f'v_y=0, its outward-solid normal source is
 q(s,r)=exp(iks)Q(r), r=x,
 Q(r)=sqrt(1+f'(r)^2)v_y(r,f(r))=r+flat(r).
The real function Q has Q(0)=0 and Q'(0)=1. Therefore
 q_r(s,0)=exp(iks), q_sr(s,0)=ik exp(iks),
 Im(conjugate(q_r(s,0))q_sr(s,0))=k,
 kappa_s=kQ(r)^2, kappa_r=0,
as asserted. In particular local two-wall equations and all common
jets coexist with rank-two source jets at every edge point.

Both local normal source distributions are retained. Extend U_j
by zero into its own local solid, obtaining u_j on Q_loc.
The zero trace makes this a locally H^1 function: in a graph chart
its piecewise first derivatives are bounded on compact subsets and
there is no value jump. For any smooth compactly supported test phi
inside Q_loc, integration by parts on the fluid side, whose wall
outward normal is minus the solid normal, gives
 <(Delta+k^2)u_j,phi>=integral_(Sigma_j)phi q_j dS.
There are no lateral or end terms for this compactly supported test.
On Sigma_2 its source is
exp(iks)sqrt(1+g'(y)^2)v_x(g(y),y), also nonzero off the edge.
Both sources vanish on the edge but each distribution is nonzero;
their signed difference is nonzero since off the edge the sheets
are disjoint. No complete far field, bounded global obstacle
completion, or outgoing realization for p is supplied by this local
construction.

## 11. Scope and the remaining consumer

The proved chain starts from the original unit plane and connected
own fluid domain, obtains finite boundary order for every constant
real phase, obtains rank two of the whole tangential source jet
at every wall point, identifies its first nonzero current determinant,
and carries that coefficient into the actual fluid collar.
Compactness strengthens this to field-dependent finite orders and
area estimates on the complete original wall. The two-wall statements
retain all mixed curve coefficients and all transport forcing.
In the already accepted orthogonal subclass the explicit nonzero
later-phase determinant survives the leading constant-phase amplitude.

To turn this necessary source theorem into an exclusion one would
still have to derive, from the complete actual pair and its full
global source equations, a contradiction to this full rank/current
condition, for example flatness of the entire current at an original
wall point, or the stipulated periodic-kernel bound at most one.
Vanishing of the current on the curve is automatic and supplies no
such contradiction. The local diagnostic rules out a purely local
smooth-jet argument forcing rank one in arbitrary geometry; it does
not rule out an argument using the original complete outgoing field.
No unverified closed-restriction propagation principle or analytic
extension through material is used. No source budget, boundary-control
kernel phase locking, or general N/X/CB/SC uniqueness follows.

## intuition
Every fixed real phase of the original unit-plane field has finite boundary order. Its complete normal-source jet therefore has real rank two at every original wall point. The first mixed homogeneous determinant makes the full phase-current jet nonflat, with actual fluid coefficients and whole-wall sublevel consequences; all curve forcing and later physical phases are retained.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "sed -n '1,230p' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked

exec
/bin/bash -lc "rg -n '"'^#|Do not cite'"' ../expert_guidance/GUIDANCE.md ../fact_graph/facts/2c98210dc59fde04.md ../fact_graph/facts/e134fee5ad2d6fa8.md ../fact_graph/facts/352e15c5acb74e86.md ../fact_graph/facts/5c672a0e2a039ba2.md ../fact_graph/facts/f240adcc527d81d1.md ../fact_graph/facts/9f9202935386ed39.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/5c672a0e2a039ba2.md:10:## statement
../fact_graph/facts/5c672a0e2a039ba2.md:11:# Nondegenerate orthogonal-loop exclusion for the original pair
../fact_graph/facts/5c672a0e2a039ba2.md:197:## proof
../fact_graph/facts/5c672a0e2a039ba2.md:198:# Proof of the nondegenerate orthogonal original-pair exclusion
../fact_graph/facts/5c672a0e2a039ba2.md:200:## 1. Verified inputs and the exact orientation
../fact_graph/facts/5c672a0e2a039ba2.md:272:## 2. The complete operator on finite jets
../fact_graph/facts/5c672a0e2a039ba2.md:342:## 3. The first two corrections and the first compatibility
../fact_graph/facts/5c672a0e2a039ba2.md:386:## 4. Every part of the third correction
../fact_graph/facts/5c672a0e2a039ba2.md:464:## 5. The complete final PDE row and both wall substitutions
../fact_graph/facts/5c672a0e2a039ba2.md:579:## 6. An all-degree rational identity
../fact_graph/facts/5c672a0e2a039ba2.md:694:## 7. The full forced equation, every free constant, and normalization
../fact_graph/facts/5c672a0e2a039ba2.md:804:## 8. Two actual physical origins and the contradiction
../fact_graph/facts/5c672a0e2a039ba2.md:883:## intuition
../expert_guidance/GUIDANCE.md:1:# CURRENT — 2026-10-21 已授权的3维连续攻坚
../expert_guidance/GUIDANCE.md:5:## 当前入口与连续性
../expert_guidance/GUIDANCE.md:11:## 历史使用与适用范围
../expert_guidance/GUIDANCE.md:18:## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）
../expert_guidance/GUIDANCE.md:26:## Papers the expert named
../expert_guidance/GUIDANCE.md:30:## Do not cite / superseded
../expert_guidance/GUIDANCE.md:37:## 当前 main 已接收启动指令
../fact_graph/facts/2c98210dc59fde04.md:10:## statement
../fact_graph/facts/2c98210dc59fde04.md:11:# Complete actual-wall source rank and phase current
../fact_graph/facts/2c98210dc59fde04.md:217:## proof
../fact_graph/facts/2c98210dc59fde04.md:218:# Proof
../fact_graph/facts/2c98210dc59fde04.md:220:## 1. Dependencies, actual domains, and interior continuation
../fact_graph/facts/2c98210dc59fde04.md:293:## 2. Complete finite-boundary-order proof
../fact_graph/facts/2c98210dc59fde04.md:404:## 3. The complete original source jet and compactness
../fact_graph/facts/2c98210dc59fde04.md:451:## 4. First nonzero source current, including critical zeros
../fact_graph/facts/2c98210dc59fde04.md:488:## 5. The actual one-sided fluid current
../fact_graph/facts/2c98210dc59fde04.md:526:## 6. Whole-wall sublevel estimates
../fact_graph/facts/2c98210dc59fde04.md:587:## 7. General exposed curves and the full coefficient tower
../fact_graph/facts/2c98210dc59fde04.md:631:## 8. Forced transport and the conditional periodic consumer
../fact_graph/facts/2c98210dc59fde04.md:685:## 9. The existing orthogonal loop, with both physical phases retained
../fact_graph/facts/2c98210dc59fde04.md:728:## 10. Complete local smooth-wall diagnostic
../fact_graph/facts/2c98210dc59fde04.md:851:## 11. Scope and the remaining consumer
../fact_graph/facts/2c98210dc59fde04.md:877:## intuition
../fact_graph/facts/9f9202935386ed39.md:10:## statement
../fact_graph/facts/9f9202935386ed39.md:96:## proof
../fact_graph/facts/9f9202935386ed39.md:97:# Planar third-angle phase obstruction: candidate v3
../fact_graph/facts/9f9202935386ed39.md:110:## 1. The actual common jets and their finite order
../fact_graph/facts/9f9202935386ed39.md:176:## 2. An exact conjugated tube equation
../fact_graph/facts/9f9202935386ed39.md:292:## 3. The first resonant equation at degree m+3
../fact_graph/facts/9f9202935386ed39.md:410:## 4. Periodicity, ordering, and the physical phase contradiction
../fact_graph/facts/9f9202935386ed39.md:500:## 5. Self-contained finite boundary-order module
../fact_graph/facts/9f9202935386ed39.md:579:## 6. Coverage and first open arrow
../fact_graph/facts/9f9202935386ed39.md:615:# Standard PDE inputs consulted for the X candidates
../fact_graph/facts/9f9202935386ed39.md:684:## intuition
../fact_graph/facts/352e15c5acb74e86.md:10:## statement
../fact_graph/facts/352e15c5acb74e86.md:11:# Finite-order twist-zero restriction and full first-successor residue exclusion
../fact_graph/facts/352e15c5acb74e86.md:163:## proof
../fact_graph/facts/352e15c5acb74e86.md:164:# Complete proof candidate for finite-order twist zeros
../fact_graph/facts/352e15c5acb74e86.md:179:## 1. Actual jet entrance and a least section germ
../fact_graph/facts/352e15c5acb74e86.md:230:## 2. Exact gauged tube operator
../fact_graph/facts/352e15c5acb74e86.md:284:## 3. All lower sections without division by the leading amplitude
../fact_graph/facts/352e15c5acb74e86.md:361:## 4. The complete smooth raw load and every resonant freedom
../fact_graph/facts/352e15c5acb74e86.md:453:## 5. Pointwise rational reduction on a punctured arc
../fact_graph/facts/352e15c5acb74e86.md:528:## 6. The entire tower and the flatness induction
../fact_graph/facts/352e15c5acb74e86.md:629:## 7. Legitimate reduction, exact order, and indicial arithmetic
../fact_graph/facts/352e15c5acb74e86.md:701:## 8. Full first successor, excess powers, and the necessary residue
../fact_graph/facts/352e15c5acb74e86.md:813:## 9. Two actual origins, including at a multiple zero
../fact_graph/facts/352e15c5acb74e86.md:845:## 10. Explicit simple-zero specialization and precise boundary of scope
../fact_graph/facts/352e15c5acb74e86.md:888:## intuition
../fact_graph/facts/e134fee5ad2d6fa8.md:10:## statement
../fact_graph/facts/e134fee5ad2d6fa8.md:92:## proof
../fact_graph/facts/e134fee5ad2d6fa8.md:93:# Orthogonal exposed-loop transport: candidate v2
../fact_graph/facts/e134fee5ad2d6fa8.md:99:## Exact scope and proposed result
../fact_graph/facts/e134fee5ad2d6fa8.md:183:## 1. Lawful jets, without a reflected physical field
../fact_graph/facts/e134fee5ad2d6fa8.md:212:## 2. Exact tube Laplacian and the leading two terms
../fact_graph/facts/e134fee5ad2d6fa8.md:267:## 3. The first resonant compatibility equation
../fact_graph/facts/e134fee5ad2d6fa8.md:345:## 4. Closed-loop, torsion-zero, and phase consequences
../fact_graph/facts/e134fee5ad2d6fa8.md:419:## 5. Finite boundary order needed by the application
../fact_graph/facts/e134fee5ad2d6fa8.md:498:## 6. Transfer interpretation and limitations
../fact_graph/facts/e134fee5ad2d6fa8.md:537:## 7. Why the geometric conditions are not angle identities
../fact_graph/facts/e134fee5ad2d6fa8.md:569:## Dependencies and source audit
../fact_graph/facts/e134fee5ad2d6fa8.md:591:# Standard PDE inputs consulted for the X candidates
../fact_graph/facts/e134fee5ad2d6fa8.md:660:## intuition
../fact_graph/facts/f240adcc527d81d1.md:10:## statement
../fact_graph/facts/f240adcc527d81d1.md:11:# Unmatched second-wall jets at planar third angles
../fact_graph/facts/f240adcc527d81d1.md:177:## proof
../fact_graph/facts/f240adcc527d81d1.md:178:# Full proof: unmatched jets at the same planar third angles
../fact_graph/facts/f240adcc527d81d1.md:186:## 1. Standard inputs and finite boundary order
../fact_graph/facts/f240adcc527d81d1.md:286:## 2. The physical common jets
../fact_graph/facts/f240adcc527d81d1.md:317:## 3. Tube operator and the two nonresonant sections
../fact_graph/facts/f240adcc527d81d1.md:402:## 4. Full first resonant residual
../fact_graph/facts/f240adcc527d81d1.md:528:## 5. Degeneracy and the precise common-weight issue
../fact_graph/facts/f240adcc527d81d1.md:625:## 6. Comparison for all leading degrees and the actual-source contradiction
../fact_graph/facts/f240adcc527d81d1.md:709:## 7. Constant mismatch, actual geometric perturbations, and uniformity
../fact_graph/facts/f240adcc527d81d1.md:817:### Circular loops: arbitrary variable mismatch and an open function class
../fact_graph/facts/f240adcc527d81d1.md:878:## 8. Nonempty original CB coverage
../fact_graph/facts/f240adcc527d81d1.md:979:## 9. Exact scope and the remaining universal arrow
../fact_graph/facts/f240adcc527d81d1.md:1014:# Exact source register for the unmatched-jet candidate
../fact_graph/facts/f240adcc527d81d1.md:1024:## CWGLS2012
../fact_graph/facts/f240adcc527d81d1.md:1047:## HunterPDE2
../fact_graph/facts/f240adcc527d81d1.md:1067:## HunterPDE4
../fact_graph/facts/f240adcc527d81d1.md:1088:## Internal arguments and comparison facts
../fact_graph/facts/f240adcc527d81d1.md:1104:## intuition

codex
The cited actual-wall fact supports the common jets, finite boundary order, and two real phases used in Section 1. I’m now checking the tube operator and the principal-coefficient calculations, including their signs and resonance factors.

exec
/bin/bash -lc "sed -n '1,92p' ../fact_graph/facts/e134fee5ad2d6fa8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof

exec
/bin/bash -lc "sed -n '26,36p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## Papers the expert named

未指定新论文；指定历史仓库与本项目已固定材料。原论文/定理必须按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。


exec
/bin/bash -lc "sed -n '1,163p' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 352e15c5acb74e86
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Finite-order twist-zero restriction and full first-successor residue exclusion

Stage11 author stage11b, round02. Execution backend PHAROS.
Status AUTHOR_UNVERIFIED. Classifications NECESSARY_CONSTRAINT and
SCOPED_PAIR_EXCLUSION candidate. No native submission or fact_id.

Fix k>0 and d in the unit sphere S^2 before choosing two obstacles, and
keep the coefficient-one plane p(x)=exp(ik d dot x). For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
solving (Delta+k^2)U_i=0 throughout G_i and U_i=0 on all of Gamma_i,
with outgoing s_i. Use the complete complex far-field convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose a smooth
embedded closed curve gamma lies in Gamma_1 intersect Gamma_2 intersect
boundary(E) and the material-outward normals satisfy nu_1 dot nu_2=0
along gamma. Give gamma arclength s of period L>0 and orientation
T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1. Define the smooth
real functions x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

The coefficients include their Taylor factorial denominators and are
real smooth functions. Here d_1,d_2 are wall coefficients, not obstacles.
All higher actual wall coefficients remain present. Primes mean d/ds.
Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
point s0, ord_0(u) is its least nonzero Taylor order there, or infinity
when its entire Taylor jet is zero. The latter is called flatness.
Use t=s-s0 as signed arclength near s0.

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

If t^q H extends smoothly through zero for some positive integer q,
define the real smooth Laurent residue

    Res_0 H=(t^q H)^(q-1)(0)/(q-1)!.

It is independent of increasing q; no complex analytic extension is
involved.

**Candidate theorem.** Suppose F_1=F_2 on the entire sphere.

1. At any point with tau(s0)=0 of finite order h>=1, one necessarily has

       ord_0(delta)=h-1.

   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
   b0,d0 at zero. Then lambda=-2d0(0)/b0(0)>0 is rational. Write
   lambda=P/Q in lowest terms, with P,Q positive coprime integers.
   Necessarily Q is odd and P has the same parity as h.

   Every nonzero real projection of the original common field has a
   finite least transverse degree n as a germ along gamma at s0; n is
   even, n>=2, and

       Q divides n+1,
       alpha_n=[P(n+1)/Q-h]/2 is a nonnegative integer.

   In particular these are statements about the section germ; its value
   at s0 is allowed to vanish. Put

       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.

   The removable quotient mu is smooth, and the leading amplitude is
   a nonzero real multiple of the two-sided smooth generator

       h_n(t)=t^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).

   Each admissible homogeneous kernel has real dimension one. The
   actual two-dimensional real space span_R{Re U_1,Im U_1} yields TWO
   DISTINCT such n after real constant elimination.

2. If tau is flat at s0, then delta must be flat there as well. This
   asserts no further obstruction when both jets are flat, whether
   tau has an isolated flat zero, accumulating zeros, or a zero arc.

3. At a finite-order zero as in part1, suppose the additional geometric
   condition Q=1 holds. Thus P is a positive integer of the same parity
   as h. Set

       w(t)=t^(-P)exp(2M(t)),
       J_h=Res_0 [(w/tau)(d_1-d_2+B)],
       R_h=Res_0 [(w/tau)R].

   Both residues are defined with the common admissible pole bound
   q=P+h+2. Every actual origin n in part1 obeys the FULL first-successor
   necessary compatibility

       J_h+2R_h/[(n+1)(n+3)]=0.

   Consequently J_h=R_h=0. A nonzero pair (J_h,R_h) therefore excludes
   equality of the complete far fields of the stated original pair.

   The successor assertion retains the entire smooth raw forcing and
   its unknown amplitude z at transverse degree n+2, with operator

       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.

   For h>1, existence of a smooth z ALSO requires that the complete raw
   right side be divisible by t^(h-1). Equivalently the divided source
   has no excess negative powers before the possible residue. No
   sufficiency of residue vanishing alone is asserted. Every smooth
   homogeneous freedom and all higher sections remain part of the
   actual tower.

For h=1, part1 specializes to the already accepted odd/odd simple-zero
arithmetic, and part3 applies to positive odd P. The proof explicitly
identifies the weight with the earlier simple-zero normalization up to
a nonzero constant. For h>1 the all-tower argument, exact order condition,
and necessary residue exclusion remove the simple-zero hypothesis.

There is no restriction on twist elsewhere on the curve. No claim is
made that an arbitrary original pair has the stated exposed orthogonal
curve, Q=1, or a nonzero residue pair. Other reduced denominators, the
simultaneously zero residues, and simultaneously flat tau/delta are not
excluded by part3. General N/X/CB/SC uniqueness remains open.
Every expansion is a finite one-sided jet in the actual own fluids; no
analytic wall, convergent tower, equality in hidden fluid, physical
source prescription, or Helmholtz extension into material is assumed.

## proof

codex
The tube operator and both principal-coefficient formulas check out so far. The derivative counts account for the terms that could affect those coefficients. I’m continuing through the forced rows, phase filtration, and comparisons with the accepted q=2 and q=3 formulas.

exec
/bin/bash -lc "sed -n '1,177p' ../fact_graph/facts/f240adcc527d81d1.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: f240adcc527d81d1
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
# Unmatched second-wall jets at planar third angles

Fix \(k>0\) and \(d\in\mathbb S^2\) before selecting the obstacles, and
put \(p(z)=\exp(ikd\cdot z)\), with coefficient one. For \(j=1,2\), let
\(D_j\subset\mathbb R^3\) be nonempty bounded open sets with complete
one-sided embedded smooth boundaries \(\Gamma_j\) and connected own
exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their actual outgoing sound-soft total fields, satisfying
\((\Delta+k^2)U_j=0\) in \(G_j\) and \(U_j=0\) on all of \(\Gamma_j\).
Use the complete complex FF4 far fields
\[
s_j(r\theta)=\frac{e^{ikr}}{4\pi r}F_j(\theta)+O(r^{-2}).
\]
Let \(E\) be the unbounded component of \(G_1\cap G_2\).

Suppose \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
planar closed curve \(C\), parametrized by arclength
\(\gamma:\mathbb R/(L\mathbb Z)\to C\), with \(L>0\) and strictly
positive curvature \(K=|\gamma''|\). Put \(e=-\gamma''/K\), choose a
constant unit normal \(b\) to the plane, and use
\[
X(s,x,y)=\gamma(s)+xe(s)+yb.
\]
Suppose the two original walls have, in a tube of this curve, the exact
fiber graph descriptions
\[
\begin{aligned}
\Gamma_1 &: (x,y)=(\rho,f_1(s,\rho)),\\
\Gamma_2 &: (x,y)=\rho(\cos\alpha,\sin\alpha)
                  +f_2(s,\rho)(-\sin\alpha,\cos\alpha),
\end{aligned}
\]
where \(\alpha\in\{\pi/3,2\pi/3\}\), the real functions \(f_j\) are
smooth and \(L\)-periodic in \(s\), and
\(f_j(s,0)=\partial_\rho f_j(s,0)=0\).

Define the following real smooth periodic functions; all primes below
denote derivatives with respect to \(s\):
\[
\begin{gathered}
\zeta=\sin\alpha=\sqrt3/2,\qquad \eta=\cos(3\alpha),\\
c_j=\partial_\rho^2f_j(s,0),\quad
\beta_j=\partial_\rho^3f_j(s,0),\quad
\lambda_j=\partial_\rho^4f_j(s,0),\\
R_1=\frac{c_2+\eta c_1/2}{\zeta},\qquad
R_2=\frac{-\eta c_2/2-c_1}{\zeta},\\
\delta=\frac{c_2-\eta c_1}{\zeta},\qquad P=K-\delta,\\
\Lambda=\lambda_2-\eta\lambda_1
       +2(\beta_2R_2-\eta\beta_1R_1)
       -3(c_2^3-\eta c_1^3).
\end{gathered}                                                    \tag{S1}
\]
There is no matched-second-jet assumption.

The first resonant residual, without any assumption on the sign or zeros
of \(P\), is the following necessary identity under hypothetical
\(F_1=F_2\). Multiply the common one-sided wall jets of the actual fields
by \(h^{1/2}\), where \(h=1+Kx\), and write \(W_r\) for the resulting
degree-\(r\) homogeneous normal Taylor section. There is a least
\(m\) for which \(W_m\) is not identically zero on the loop. It belongs
to \(3\mathbb N=\{3,6,9,\ldots\}\), and
\(W_m=a(s)\operatorname{Im}(x+iy)^m\), with nonzero smooth complex
periodic \(a\). Put \(g_m=(m+1)(m+2)/(3\zeta)\). Then
\[
P a''+[K'+2(m+1)\delta']a'
 +\left[\frac{PK^2+K''}{4}-k^2\delta
          +(m+1)\delta''+g_m\Lambda\right]a=0.                 \tag{S2}
\]
The same assertion applies to every nonzero real phase projection of the
actual fields, using its own least degree. The sections \(W_{m+1}\) and
\(W_{m+2}\) are determined by \(a\) and the wall data. At degree
\(m+3\), (S2) is the compatibility condition, and the coefficient of
\(\operatorname{Im}(x+iy)^{m+3}\) remains free at this step. This is a
necessary finite-jet identity, not a sufficiency claim for arbitrary
amplitudes or a realization theorem for physical fields.

If \(P>0\), define
\[
\begin{gathered}
I=\int_0^L\frac{\delta'}P\,ds,\qquad
\Lambda_* =\Lambda-\frac{3\zeta(\delta')^2}{P},\\
Q_* =\frac14\left[K^2-(\log P)''-\frac{\delta''}P
                         -\left(\frac{\delta'}P\right)^2\right]
                    -\frac{k^2\delta}P.
\end{gathered}                                                     \tag{S3}
\]
Assume the explicit geometric and fixed-frequency conditions
\[
P>0,\qquad I=0,\qquad
Q_*<(2\pi/L)^2\ \text{everywhere},\qquad
\int_0^LQ_*\,ds>0,\qquad \Lambda_*\leq0\ \text{everywhere}.    \tag{S4}
\]
Then **\(F_1\) and \(F_2\) are not identical**.

More precisely, let
\(\phi(s)=\int_0^s\delta'(t)/P(t)\,dt\), which is periodic by \(I=0\).
For each admissible degree define
\[
A_m=\sqrt P\,e^{(m+3/2)\phi}a.
\]
Equation (S2) becomes the common periodic scalar family
\[
A_m''+\left[Q_*+g_m\frac{\Lambda_*}{P}\right]A_m=0.            \tag{S5}
\]
Every real periodic kernel has dimension at most one, and at most one
degree \(m\in3\mathbb N\) has a nonzero periodic kernel. If
\(\Lambda_*\equiv0\), no degree has a nonzero kernel. This excludes the
two independent real phase components forced by the prescribed plane.
The positive transformation is generally degree dependent; it is the
same \(\sqrt P\) for every degree when \(\delta\) is constant.

In particular, constant \(\delta=\varepsilon\leq0\) gives a subclass
with one common positive periodic weight, without second-jet matching.
Here \(P=K-\varepsilon>0\), \(I=0\), \(\Lambda_*=\Lambda\),
\[
Q_*=[K^2-(\log(K-\varepsilon))'']/4
                         -k^2\varepsilon/(K-\varepsilon),
\]
and the integral condition in (S4) is automatic. It suffices to check
the displayed upper bound for \(Q_*\) and \(\Lambda\leq0\).

For a circular loop, write \(K=K_0=2\pi/L>0\). Arbitrary smooth
variable mismatch is allowed whenever \(P=K_0-\delta>0\) and (S4)
holds: the drift period is automatically zero, and the formulas reduce to
\[
Q_*=\frac{K_0^2}{4}-\frac{k^2\delta}{P},\qquad
\Lambda_*=\Lambda-\frac{3\zeta(\delta')^2}{P},\qquad
A_m=P^{-(m+1)}a
\]
up to a positive constant factor in \(A_m\). Thus it suffices that
\[
0<Q_*<K_0^2\quad\hbox{everywhere},\qquad \Lambda_*\leq0.
\]
In particular, around each original matched circular-loop pair with
\(\Lambda<0\) everywhere there is a \(C^1\)-neighborhood of arbitrary
smooth periodic mismatch functions \(\delta=\varepsilon(s)\) realized by
original-wall diffeomorphisms. Every member of a sufficiently small such
neighborhood is excluded by the theorem, with one neighborhood working
for all \(m\). No equality on the mismatch function or its period has
to be imposed in this circular case.

This extension contains the entire matched-jet class of verified fact
**9f9202935386ed39**: at \(\delta=0\), (S1) reduces to its \(\Lambda\),
and \(Q_*=[K^2-(\log K)'']/4\) has positive integral. It also covers
original geometries outside that class. For each original pair in the
matched class satisfying the strict inequality \(\Lambda<0\) everywhere,
there is a family of compactly supported smooth ambient diffeomorphisms
\(\Phi_\varepsilon\), for all sufficiently small real \(\varepsilon\),
fixing \(\Gamma_1\) pointwise and fixing \(C\) and its tangent wall
planes, such that \((D_1,\Phi_\varepsilon(D_2))\) has exactly
\(\delta=\varepsilon\). Every sufficiently small member satisfies (S4).
For every nonzero \(\varepsilon\) it violates the old matched identity.
The allowed size of \(\varepsilon\) is independent of \(m\); the proof
uses the signed family (S5) for all degrees. Such original seed pairs
exist as smooth ball-like domains with prescribed annular graph patches,
as explicitly constructed in the proof, with no same-data assumption.

If the original pair is CB (both materials path connected and both
complete boundaries connected), these diffeomorphisms preserve CB, each
own connected exterior, exposure, and every common-fluid component.
The exclusion itself does not use CB topology to infer (S4). All original
walls, physical sources, hidden fluid, and resonant multiplicities are
retained. No arbitrary jet is asserted to be a physical scattering field.
General planar unmatched geometry, general X, CB and SC uniqueness remain
unresolved.

## proof

exec
/bin/bash -lc "sed -n '1,197p' ../fact_graph/facts/5c672a0e2a039ba2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 5c672a0e2a039ba2
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04]
glossary_introduces: {}
external_refs: []
---

## statement
# Nondegenerate orthogonal-loop exclusion for the original pair

Fix \(k>0\) and \(d\in\mathbb S^2\), and keep the coefficient-one incident
plane \(p(x)=\exp(ikd\cdot x)\). For \(j=1,2\), let \(D_j\subset\mathbb R^3\)
be a nonempty bounded open obstacle with path-connected material, connected
complete compact embedded one-sided \(C^\infty\) boundary \(\Gamma_j\), and
connected own exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\).
Let \(U_j=p+s_j\) be its actual sound-soft field, locally \(H^1\) up to the
wall, with \((\Delta+k^2)U_j=0\) in \(G_j\), zero trace on all of
\(\Gamma_j\), and outgoing scattered field \(s_j\). Write its complete
complex far field in the convention
\[
s_j(R\omega)=\frac{e^{ikR}}{4\pi R}F_j(\omega)+O(R^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Let \(E\) denote the unbounded connected component of \(G_1\cap G_2\), and
let \(\nu_j\) point from material into the own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(\gamma\) on which \(\nu_1\cdot\nu_2=0\). Fix an origin on
this curve and its arclength parameter \(s\in\mathbb R/(L\mathbb Z)\), with
\(L>0\), oriented by \(T=\gamma'=\nu_1\times\nu_2\). Put
\(e_1=\nu_2\), \(e_2=\nu_1\). Define real smooth periodic functions
\(x,y,\tau\) by
\[
T'=xe_1+ye_2,\qquad e_1'=-xT+\tau e_2,
\qquad e_2'=-yT-\tau e_1.
\]
Here \(x,y\) are curvature components. Assume \(\tau(s)\ne0\) everywhere.
In the tube
\[
\Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s),
\]
use the actual original wall graphs
\[
\Gamma_1:(X,Y)=(t,f_1(s,t)),\qquad
\Gamma_2:(X,Y)=(-f_2(s,t),t),
\]
where
\[
\begin{split}
f_1&=a t^2+b t^3+c t^4+d_1t^5+O(t^6),\\
f_2&=e t^2+f t^3+g t^4+d_2t^5+O(t^6).
\end{split}
\]
The letters \(a,b,c,d_1,e,f,g,d_2\) denote smooth real periodic Taylor
coefficients, with their factorial denominators included. In particular
\(d_1,d_2\) here are functions, not the obstacles. All higher actual wall
coefficients are retained. A prime below always means \(d/ds\).

Define
\[
\begin{gathered}
\delta=b+f,\quad v=(f-b)/2,\quad
\psi(s)=\int_0^s\delta(t)/\tau(t)\,dt,\quad w=e^{2\psi},
\qquad \psi(L)=0,\\
K_c=x^2+y^2,\quad V_0=k^2+K_c/4,\quad
\ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad \xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad \eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_{\rm aux}=x\xi_1-y\xi_2,
\quad T_2=x\eta_2+y\eta_1.
\end{gathered}
\]
Thus \(w\) is positive and periodic. The scalar \(E_{\rm aux}\) is distinct
from the common exterior \(E\). For a smooth real function \(z\), set
\[
\begin{split}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J z&=z''-2\frac{\tau'}\tau z'
 +\left[K_c-9\tau^2-2\frac{\tau''}\tau
                      +3\left(\frac{\tau'}\tau\right)^2\right]z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_{\rm aux}
                      +K_cxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal Jx+e\mathcal Jy]/8
             +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)-\delta(a^2-e^2)/2
       +\tau(aa'-ee')-ae\tau^2-a'e'-\tau(a'y+e'x)\\
 &\quad-3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{split}
\]
The three real geometric scalars to be used are
\[
J_5=\int_0^L\frac w\tau(d_1-d_2)\,ds,
\qquad Z=\int_0^L\frac w\tau B\,ds,
\qquad K_{\rm new}=4\int_0^L\frac w\tau R\,ds.
\]
They depend on the specified geometry, frame, origin and \(k\), and contain
no unknown physical field.

Here is a finite-row definition of the obstruction in the theorem. It is
given before its evaluation, to fix its normalization independently of
the proposed formula. Let \(n\ge2\) be any even integer. For every integer
\(j\ge0\) define \(H_j,C_j\), and for every positive even integer \(j\)
define \(h_j\), by
\[
H_j=\operatorname{Im}(X+iY)^j,\quad
C_j=\operatorname{Re}(X+iY)^j,\quad r_\perp^2=X^2+Y^2,
\quad h_j=\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}e^{-(j+1)\psi(s)},
\quad A=h_n.
\]
In particular \(H_0=0,C_0=1\). Put \(\rho=xX+yY\),
\(h=1-\rho\), \(J_{\rm rot}=-Y\partial_X+X\partial_Y\),
\(D=\partial_s-\tau J_{\rm rot}\), and \(\beta=D\rho\).
All operator products act on everything to their right. Define the
homogeneous-degree-preserving, raising-one and raising-two operators
\[
\begin{split}
L_0&=D^2+V_0,\\
L_1&=2\rho D^2+2\beta D+K_c\rho/2+(D\beta)/2,\\
L_2&=3\rho^2D^2+6\rho\beta D+3K_c\rho^2/4
                          +3\rho(D\beta)/2+5\beta^2/4.
\end{split}
\]
Construct homogeneous polynomials \(W_n,W_{n+1},W_{n+2},W_{n+3}\), with
smooth periodic coefficients, by \(W_n=AH_n\) and
\[
\Delta_\perp W_{n+1}=0,\quad
\Delta_\perp W_{n+2}=-L_0W_n,\quad
\Delta_\perp W_{n+3}=-L_0W_{n+1}-L_1W_n.
\]
At each degree impose the full Taylor substitution of both stated wall
graphs to that degree, with all degrees below \(n\) zero. The odd sections
are unique. For the even section fix the representative with no additional
\(H_{n+2}\) summand:
\[
\begin{gathered}
M=n+1,\quad \ell=A'/A=\ell_0-(n+1)\delta/\tau,\quad
C_\tau=2\tau\ell+\tau',\\
p_n=-[\ell'+\ell^2-n^2\tau^2+V_0]/(4M),\quad
q_n=nC_\tau/(4M),\quad B_n=n[v+M ae],\\
W_{n+2}=A\{r_\perp^2(p_nH_n+q_nC_n)+B_nC_{n+2}\}.
\end{gathered}
\]
This construction is well defined: \(A\) solves the first compatibility
equation, as the proof shows. It is a finite polynomial construction; no
infinite formal solution is required.

Let \(r=n+4\), \(\sigma=(-1)^{n/2}\), and
\[
\begin{split}
S_1&=[t^r]\sum_{j=n}^{n+3}W_j(s,t,f_1(s,t)),\\
S_2&=[t^r]\sum_{j=n}^{n+3}W_j(s,-f_2(s,t),t),\\
\mathscr F&=-L_0W_{n+2}-L_1W_{n+1}-L_2W_n,\\
\mathscr P_rQ&=\int_0^{\pi/2}\sin(r\theta)
                           Q(s,\cos\theta,\sin\theta)\,d\theta,\\
\mathscr R_n&=\mathscr P_r\mathscr F+r(S_1-\sigma S_2),\\
c_{n+2,1}&=\frac{(n+2)(n+4)}{n+3}\tau,\qquad
O_n=\int_0^L\frac{\mathscr R_n}{c_{n+2,1}h_{n+2}}\,ds.
\end{split}
\]
Here \([t^r]\) means the degree-\(r\) coefficient of the finite Taylor
substitution. Thus \(O_n\) is defined from the complete PDE row and both
original walls, not from the following identity.

**Theorem.** For every positive even integer \(n\), this obstruction obeys
\[
\boxed{\frac{O_n}{n(n+3)/(n+2)}
          =J_5+Z+\frac{K_{\rm new}}{2(n+1)(n+3)}.}
\]
For each nonzero real projection of an actual common field arising from
\(F_1=F_2\), its first transverse order is a finite positive even integer
\(n\), its leading coefficient is a nonzero real multiple of \(h_n\), and
the entire next forced periodic row requires \(O_n=0\). All homogeneous
constants of that forced row are retained. Two independent real
projections of the original unit-plane field require two distinct such
origins, after a real constant elimination if their initial origins agree.
Consequently a hypothetical equal-far-field pair necessarily satisfies
\[
K_{\rm new}=0,\qquad J_5+Z=0.
\]
In particular, under precisely the geometric hypotheses printed here,
\[
\boxed{(K_{\rm new},J_5+Z)\ne(0,0)\quad\Longrightarrow\quad
                 F_1\not\equiv F_2\text{ on }\mathbb S^2.}
\]
This is exclusion of the stated original pair. It asserts no genericity,
density or nonemptiness of the allowed geometric family, and makes no
claim for the simultaneous-zero case, twist zeros, other intersection
angles, or general uniqueness. Every use of a boundary Taylor polynomial
is finite and one-sided; no analytic wall or convergent normal series is
assumed.

## proof

exec
/bin/bash -lc "sed -n '1,96p' ../fact_graph/facts/9f9202935386ed39.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 9f9202935386ed39
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix k>0 and d in S^2, and put p(z)=exp(ik d dot z). For j=1,2 let
D_j be a nonempty bounded open subset of R^3 with a complete one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j be its sound-soft total field,
where (Delta+k^2)U_j=0 in G_j, U_j=0 on Gamma_j, and s_j is outgoing.
Write F_j for the complete complex far field with the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2).
Let E be the unbounded component of G_1 intersect G_2.

Assume Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve C lying in a plane. Let gamma:R/(L Z)->C be an
arclength parametrization, where L>0 is its length. Assume its curvature
K(s)=|gamma''(s)| is strictly positive everywhere. Put
e(s)=-gamma''(s)/K(s), choose a constant unit normal b to its plane, and
use the tube coordinates

    X(s,x,y)=gamma(s)+x e(s)+y b.

Define the real smooth periodic function

    Q(s)=[K(s)^2-(log K(s))'']/4,

where primes denote arclength derivatives. Assume the explicit bound

    Q(s)<(2 pi/L)^2 for every s.

Assume that in this tube the two original walls have exact normal-fiber
graph descriptions, with smooth L-periodic real functions f_1,f_2:

    Gamma_1: (x,y)=(rho,f_1(s,rho)),
    Gamma_2: (x,y)=rho(cos alpha,sin alpha)
                      +f_2(s,rho)(-sin alpha,cos alpha),

where alpha is either pi/3 or 2 pi/3, and

    f_j(s,0)=partial_rho f_j(s,0)=0, j=1,2, and every s.

Put eta=cos(3 alpha), c(s)=partial_rho^2 f_1(s,0), and assume the
matched second-jet condition partial_rho^2 f_2(s,0)=eta c(s).
Define beta_j(s)=partial_rho^3 f_j(s,0),
lambda_j(s)=partial_rho^4 f_j(s,0), and

    Lambda(s)=lambda_2(s)-eta lambda_1(s)
                        -2 sqrt(3)c(s)[beta_1(s)+beta_2(s)].

The functions c, beta_1, and beta_2 need not vanish or be constant.

If Lambda(s)<=0 for every s, then F_1 and F_2 are not identical.

The exact necessary leading-jet equation under hypothetical far-field
equality is as follows; this equation requires neither the displayed
curvature bound nor the sign assumption on Lambda. Multiply the common
one-sided boundary jets of U_1,U_2 by h^(1/2), where h=1+K(s)x. Let
W_r(s,x,y) be the resulting degree-r homogeneous normal Taylor section,
and let m be the least r for which W_r is not identically zero on C.
Then m is a positive multiple of 3 and W_m=a(s) Im(x+iy)^m for a
nonzero smooth complex L-periodic function a satisfying

    (K a')'+(K^3+K'')a/4+c_m Lambda a=0,
    c_m=(m+1)(m+2)/(3 sin alpha).

Equivalently A=K^(1/2)a satisfies

    A''+[Q+c_m Lambda/K]A=0.

Every nonzero real phase projection of the physical field obeys the same
rule with its own least degree. Under the curvature and sign bounds,
the real periodic kernel at each m has dimension at most one, and there
is at most one m with a nonzero periodic kernel. This is incompatible
with the two independent real phase components of the prescribed plane
response.

For a circle of radius R>0, K=1/R and L=2 pi R, so the curvature bound
holds automatically. Its leading equation reduces to

    a''+[1/(4R^2)+R(m+1)(m+2)Lambda/(3 sin alpha)]a=0.

All walls and hidden fluid components remain those of the original pair.
No equality in a hidden common-fluid component, extension of the physical
PDE through material, analytic boundary, material nonresonance, simple
spectrum, global symmetry, or finite hidden-interface geometry is assumed.
Planarity, positive curvature, the curvature bound, and the wall-jet
conditions are additional local hypotheses. The result is a subclass
exclusion; general X, CB, and SC uniqueness are not asserted.

## proof

exec
/bin/bash -lc "sed -n '317,528p' ../fact_graph/facts/f240adcc527d81d1.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 3. Tube operator and the two nonresonant sections

Put \(t=\gamma'\). The planar frame satisfies
\(t'=-Ke,\ e'=Kt,\ b'=0\), so \(X_s=(1+Kx)t\).
For a sufficiently small tube \(h=1+Kx>0\), the metric is
\(\operatorname{diag}(h^2,1,1)\), and
\[
\Delta u=u_{xx}+u_{yy}+(K/h)u_x+h^{-1}\partial_s(h^{-1}u_s).
\]
The substitution \(w=h^{1/2}u\) gives exactly
\[
\Delta_{xy}w+h^{-2}w_{ss}-2h_sh^{-3}w_s
+\left[k^2+\frac{K^2}{4h^2}
       +\frac{5h_s^2}{4h^4}-\frac{h_{ss}}{2h^3}\right]w=0.       \tag{1}
\]
For verification, the normal derivatives contribute
\(h^{-1/2}(w_{xx}+K^2w/(4h^2))\); the two longitudinal differentiations
give the other displayed terms. Equation (1) holds for the actual
one-sided jets by derivative limits. Multiplication by \(h^{1/2}\)
preserves zero-wall identities and whether the full jet is zero.

Define \(H_r=\operatorname{Im}(x+iy)^r\) and
\(C_r=\operatorname{Re}(x+iy)^r\). Let \(m\) be the least nonzero
normal degree. The lowest equation is \(\Delta_{xy}W_m=0\);
the tangent-ray traces vanish. Degree zero vanishes, the first ray
kills the \(C_m\) coefficient, and the other ray requires
\(\sin(m\alpha)=0\). Thus \(m\in3\mathbb N\) and \(W_m=aH_m\).
Set
\[
\ell_1=(1,0),\ \ell_2=(\cos\alpha,\sin\alpha),\quad
n_1=(0,1),\ n_2=(-\sin\alpha,\cos\alpha),\quad
\sigma=\cos(m\alpha),\quad \sigma_1=1,\ \sigma_2=\sigma .
\]
The algebra below uses
\(\cos\alpha=-\eta/2,\ \cos(2\alpha)=-1/2,\
\sin(2\alpha)=-\eta\zeta\).
Write
\[
f_j=\tfrac12c_j\rho^2+\tfrac16\beta_j\rho^3
                         +\tfrac1{24}\lambda_j\rho^4+O(\rho^5).
\]

There is no degree-raising-one term in (1). Consequently
\(\Delta_{xy}W_{m+1}=0\). The required ray values are
\(-mc_ja\sigma_j/2\); the two-ray trace map is nonsingular at
degree \(m+1\). Therefore
\[
W_{m+1}=aS,\qquad
S=-\frac m2(c_1C_{m+1}+R_1H_{m+1}).                           \tag{2}
\]
In particular
\[
S(\ell_j)=-\frac m2c_j\sigma_j,\quad
\partial_{n_j}S(\ell_j)=-\frac{m(m+1)}2R_j\sigma_j,\quad
S(\ell_2)-\eta\sigma S(\ell_1)=-\frac{m\sigma\zeta}2\delta.    \tag{3}
\]
The last term is not set to zero.

Put \(V=K^2/4+k^2\) and \(J=a''+Va\). At the next degree,
\(\Delta_{xy}W_{m+2}=-JH_m\). Since
\(\Delta_{xy}(r^2H_m)=4(m+1)H_m\), with \(r^2=x^2+y^2\),
\[
W_{m+2}=-\frac{Jr^2H_m}{4(m+1)}+aT.                          \tag{4}
\]
Here \(T\) is the harmonic polynomial of degree \(m+2\) with ray values
\(t_1,\sigma t_2\), where
\[
t_j=-\frac m6\beta_j+\frac{m(m+1)}4c_jR_j.
\]
The second normal derivative of \(H_m\) is zero at either ray;
the radial particular solution in (4) also has zero ray values.
These facts and the first shift of (2) give the displayed \(t_j\).
Since \(\sin((m+2)\alpha)\ne0\), no homogeneous freedom is omitted.
More explicitly,
\[
\begin{gathered}
T=t_1C_{m+2}+T_1H_{m+2},\\
T_1=-\eta(t_2+t_1/2)/\zeta,\qquad
T_2=\eta(t_1+t_2/2)/\zeta,\\
\partial_{n_1}T(\ell_1)=(m+2)T_1,\qquad
\partial_{n_2}T(\ell_2)=(m+2)\sigma T_2.                      \tag{5}
\end{gathered}
\]
The \(s\)-dependence of all wall coefficients is retained in (2)--(5).

## 4. Full first resonant residual

Define
\[
B=Ka''+K'a'+(K^3+K'')a/4.
\]
The degree-\((m+1)\) part of (1) gives
\[
\Delta_{xy}W_{m+3}=2BxH_m-(aS)''-VaS.                       \tag{6}
\]
Specifically, the normal-degree-one corrections of \(h^{-2}\),
\(-2h_sh^{-3}\), and the potential in (1) are respectively
\(-2Kx\), \(-2K'x\), and \(-(K^3+K'')x/2\).
The \(h_s^2\) term has degree two; the equation at this degree cannot
involve \(W_{m+2}\), since the other terms preserve or raise degree.
Thus there are no omitted longitudinal derivatives of \(T\).

A particular solution is
\[
\mathcal P=B\left[\frac{r^2H_{m+1}}{4(m+2)}
                  +\frac{r^4H_{m-1}}{8(m+1)}\right]
            -\frac{r^2((aS)''+VaS)}{4(m+2)}.                \tag{7}
\]
Its Laplacian is (6), using
\(2xH_m=H_{m+1}+r^2H_{m-1}\),
\(\Delta(r^2H_{m+1})=4(m+2)H_{m+1}\), and
\(\Delta(r^4H_{m-1})=8(m+1)r^2H_{m-1}\).
Taking the resonant difference of its ray values, (3) gives
\[
\frac{\mathcal P(\ell_2)-\eta\sigma\mathcal P(\ell_1)}{\sigma}
=\frac{m\zeta B}{8(m+1)(m+2)}
 +\frac{m\zeta}{8(m+2)}
                         [(\delta a)''+V\delta a].          \tag{8}
\]
The second summand contains all derivatives of the unmatched second
jets from the longitudinal term. In particular it includes
\(\delta a'',2\delta'a',\delta''a\), and \(V\delta a\).

Let \(b_j\) be the value required of \(W_{m+3}(\ell_j)\) by the original
wall. The entire degree-\((m+3)\) graph substitution is
\[
\begin{aligned}
b_j={}&-\frac{\lambda_j}{24}am\sigma_j
       -\frac{\beta_j}{6}a\partial_{n_j}S(\ell_j)
       -\frac{c_j}{2}\partial_{n_j}W_{m+2}(\ell_j)\\
     &-\frac{c_j^2}{8}a\partial_{n_j}^2S(\ell_j)
       -\frac{c_j^3}{48}a\partial_{n_j}^3H_m(\ell_j).         \tag{9}
\end{aligned}
\]
The possible \(c_j\beta_j\) term from the second shift of \(W_m\)
vanishes because \(\partial_{n_j}^2H_m(\ell_j)=0\).
The other possibilities are: a fourth-jet first shift of \(W_m\);
a cubic first shift and quadratic second shift of \(W_{m+1}\);
a quadratic first shift of \(W_{m+2}\); and a quadratic-cubed third
shift of \(W_m\). Further shifts have higher degree. Thus (9) exhausts
the graph terms.

Harmonicity and homogeneity give
\[
\partial_{n_j}^2S(\ell_j)
       =\frac{m^2(m+1)}2c_j\sigma_j,\qquad
\partial_{n_j}^3H_m(\ell_j)
       =-m(m-1)(m-2)\sigma_j.
\]
Using (4)--(5) in (9) yields the explicit individual values
\[
\frac{b_j}{\sigma_j}
=-\frac{m\lambda_j}{24}a
 +\frac{m(m+1)}{12}\beta_jR_j a
 +\frac{mc_j}{8(m+1)}J
 -\frac{m+2}{2}c_jT_j a
 -\frac{m(m^2+3m-1)}{24}c_j^3a.                             \tag{10}
\]
The third summand, which comes from the radial particular solution,
does not cancel under unmatched jets.

For a transparent simplification define, in this calculation only,
\[
E_\beta=\beta_2R_2-\eta\beta_1R_1,\quad
E_3=c_2^3-\eta c_1^3,\quad
F=\eta c_1R_1^2-c_2R_2^2,\quad
\Delta\lambda=\lambda_2-\eta\lambda_1.
\]
Equation (5) and the definitions of \(R_j\) give
\[
c_2T_2-\eta c_1T_1
=\eta R_1t_1-R_2t_2
=\frac m6E_\beta+\frac{m(m+1)}4F,\qquad 3F=-E_3.            \tag{11}
\]
For the last equality, multiply \(F\) by \(\zeta^2=3/4\) and expand:
\[
\eta c_1(c_2+\eta c_1/2)^2
 -c_2(\eta c_2/2+c_1)^2=(\eta c_1^3-c_2^3)/4.
\]
Subtracting \(\eta\) times the first value in (10) from the second,
and then inserting (11), gives
\[
\frac{b_2-\eta\sigma b_1}{\sigma}
 =\frac{m\zeta\delta}{8(m+1)}J-\frac m{24}\Lambda a.         \tag{12}
\]
For completeness, the \(E_\beta\) coefficient is
\(m(m+1)/12-m(m+2)/12=-m/12\).
The \(E_3\) coefficient is
\[
\frac{m(m+1)(m+2)}{24}
 -\frac{m(m^2+3m-1)}{24}=\frac m8 .
\]
Thus the apparent higher powers of \(m\) in the geometric substitution
cancel for arbitrary \(c_1,c_2\), not only for matched jets.

A harmonic correction to (7) has the form
\(b_C(s)C_{m+3}+b_H(s)H_{m+3}\). Since
\(\cos((m+3)\alpha)=\eta\sigma\) and its sine is zero,
both required ray values can be attained if and only if (8) equals
(12). The cosine coefficient is then fixed by the first ray; \(b_H\)
is arbitrary at this degree. Multiplication by
\(8(m+1)(m+2)/(m\zeta)\) gives
\[
B+(m+1)[(\delta a)''+V\delta a]
       -(m+2)\delta(a''+Va)+g_m\Lambda a=0.
\]
Expansion is exactly (S2). This proves the arbitrary-jet residual,
including the restored \(-k^2\delta\) term, both derivatives of
\(\delta\), all cubic and fourth-jet graph terms, and the remaining
resonant freedom.

## 5. Degeneracy and the precise common-weight issue

exec
/bin/bash -lc "sed -n '230,284p' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. Exact gauged tube operator

Put rho=xX+yY, h=1-rho, r2=X^2+Y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot, and
beta=D rho=xi1 X+xi2 Y, so D beta=eta1 X+eta2 Y.
In a sufficiently small tube h>0. The metric is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,

with volume density h. Inverse-metric substitution gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                       +h^-2 D^2+h^-3 beta D.

For the actual jet set W=h^(1/2)v0. Differentiating the real smooth unit
and using D h=-beta yields the exact conjugated equation

    [Delta_perp+D(h^-2 D)+k^2+K/(4h^2)
             +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.       (2.1)

For example D(h^-1/2)=beta h^-3/2/2 and
D^2(h^-1/2)=(D beta)h^-3/2/2+3beta^2 h^-5/2/4. The transverse
first-order terms cancel, leaving K/(4h^2), and the longitudinal
first-order terms sum to 2beta h^-3 D. These give every term of (2.1).
The terms of relative normal degree 0,1,2 outside Delta_perp are

    L0=D^2+V0,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                  +3rho(D beta)/2+5beta^2/4.          (2.2)

All products act on everything to the right. Higher operator degrees
cannot reach normal degree n+2 from a field starting at n. Thus the
complete rows needed are

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L0 W_n,
    Delta_perp W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta_perp W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.    (2.3)

The factor h^(1/2) preserves both zero wall substitutions and the first
nonzero degree. No division by tau or A has occurred in this section.

Write v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0). For all integers j>=0,
H_j=Im(X+iY)^j,C_j=Re(X+iY)^j, with H_0=0,C_0=1. The polynomial
identities used are Jrot H_j=j C_j, Jrot C_j=-j H_j, and

    Delta_perp(r2^q H_j)=4q(j+q)r2^(q-1)H_j,
    Delta_perp(r2^q C_j)=4q(j+q)r2^(q-1)C_j.             (2.4)

The q=0 right sides are zero. These are differentiation identities,
also at j=0.

## 3. All lower sections without division by the leading amplitude

codex
The forced-row construction, phase filtration, and subarc exclusion check out. I also checked all six cited facts and the q=2 and q=3 calibrations; I found no errors, gaps, or prohibition violations. I’m now preparing the report and writing the JSON file.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2f2eb8e697ec891f9ad961f261de1164dfed9150
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 1–9 sequentially using text-only reasoning. The six cited internal facts were checked for applicability and prohibited conditional premises; their statements and relevant calculations support the uses made here. The actual-fluid common jets, finite normal onset, and two-dimensional real phase space are justified. The gauged tube operator, homogeneous right inverse, complete wall substitutions, and resonance reconstruction are correct. The derivative counts, angular projection identity, finite-difference sums, and integral evaluations establish both principal-coefficient formulas, including the even-denominator cancellation. Linearity gives the complete forced rows; the companion-system formula, periodicity condition, phase filtration, kernel injections, and normal-source signs follow with the stated qualifications. Under (12), the radial coefficients and first wall shifts give (13), and actual boundary nonflatness proves the claimed exclusion. The flat-wall diagnostic and the q=2 and q=3 calibrations are consistent with the recurrence and cited facts. No external-paper theorem is directly cited in this proof, and no hard-prohibition violation was found. Conclusions (A)–(D) follow within their explicitly restricted scope, without assuming Taylor convergence, material continuation, hidden-fluid equality, or general uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2f2eb8e697ec891f9ad961f261de1164dfed9150
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 1–9 sequentially using text-only reasoning. The six cited internal facts were checked for applicability and prohibited conditional premises; their statements and relevant calculations support the uses made here. The actual-fluid common jets, finite normal onset, and two-dimensional real phase space are justified. The gauged tube operator, homogeneous right inverse, complete wall substitutions, and resonance reconstruction are correct. The derivative counts, angular projection identity, finite-difference sums, and integral evaluations establish both principal-coefficient formulas, including the even-denominator cancellation. Linearity gives the complete forced rows; the companion-system formula, periodicity condition, phase filtration, kernel injections, and normal-source signs follow with the stated qualifications. Under (12), the radial coefficients and first wall shifts give (13), and actual boundary nonflatness proves the claimed exclusion. The flat-wall diagnostic and the q=2 and q=3 calibrations are consistent with the recurrence and cited facts. No external-paper theorem is directly cited in this proof, and no hard-prohibition violation was found. Conclusions (A)–(D) follow within their explicitly restricted scope, without assuming Taylor convergence, material continuation, hidden-fluid equality, or general uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified Sections 1–9 sequentially using text-only reasoning. The six cited internal facts were checked for applicability and prohibited conditional premises; their statements and relevant calculations support the uses made here. The actual-fluid common jets, finite normal onset, and two-dimensional real phase space are justified. The gauged tube operator, homogeneous right inverse, complete wall substitutions, and resonance reconstruction are correct. The derivative counts, angular projection identity, finite-difference sums, and integral evaluations establish both principal-coefficient formulas, including the even-denominator cancellation. Linearity gives the complete forced rows; the companion-system formula, periodicity condition, phase filtration, kernel injections, and normal-source signs follow with the stated qualifications. Under (12), the radial coefficients and first wall shifts give (13), and actual boundary nonflatness proves the claimed exclusion. The flat-wall diagnostic and the q=2 and q=3 calibrations are consistent with the recurrence and cited facts. No external-paper theorem is directly cited in this proof, and no hard-prohibition violation was found. Conclusions (A)–(D) follow within their explicitly restricted scope, without assuming Taylor convergence, material continuation, hidden-fluid equality, or general uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2f2eb8e697ec891f9ad961f261de1164dfed9150
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 1–9 sequentially using text-only reasoning. The six cited internal facts were checked for applicability and prohibited conditional premises; their statements and relevant calculations support the uses made here. The actual-fluid common jets, finite normal onset, and two-dimensional real phase space are justified. The gauged tube operator, homogeneous right inverse, complete wall substitutions, and resonance reconstruction are correct. The derivative counts, angular projection identity, finite-difference sums, and integral evaluations establish both principal-coefficient formulas, including the even-denominator cancellation. Linearity gives the complete forced rows; the companion-system formula, periodicity condition, phase filtration, kernel injections, and normal-source signs follow with the stated qualifications. Under (12), the radial coefficients and first wall shifts give (13), and actual boundary nonflatness proves the claimed exclusion. The flat-wall diagnostic and the q=2 and q=3 calibrations are consistent with the recurrence and cited facts. No external-paper theorem is directly cited in this proof, and no hard-prohibition violation was found. Conclusions (A)–(D) follow within their explicitly restricted scope, without assuming Taylor convergence, material continuation, hidden-fluid equality, or general uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified Sections 1–9 sequentially using text-only reasoning. The six cited internal facts were checked for applicability and prohibited conditional premises; their statements and relevant calculations support the uses made here. The actual-fluid common jets, finite normal onset, and two-dimensional real phase space are justified. The gauged tube operator, homogeneous right inverse, complete wall substitutions, and resonance reconstruction are correct. The derivative counts, angular projection identity, finite-difference sums, and integral evaluations establish both principal-coefficient formulas, including the even-denominator cancellation. Linearity gives the complete forced rows; the companion-system formula, periodicity condition, phase filtration, kernel injections, and normal-source signs follow with the stated qualifications. Under (12), the radial coefficients and first wall shifts give (13), and actual boundary nonflatness proves the claimed exclusion. The flat-wall diagnostic and the q=2 and q=3 calibrations are consistent with the recurrence and cited facts. No external-paper theorem is directly cited in this proof, and no hard-prohibition violation was found. Conclusions (A)–(D) follow within their explicitly restricted scope, without assuming Taylor convergence, material continuation, hidden-fluid equality, or general uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2f2eb8e697ec891f9ad961f261de1164dfed9150
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T105344Z_ba1164a1f46d/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 1–9 sequentially using text-only reasoning. The six cited internal facts were checked for applicability and prohibited conditional premises; their statements and relevant calculations support the uses made here. The actual-fluid common jets, finite normal onset, and two-dimensional real phase space are justified. The gauged tube operator, homogeneous right inverse, complete wall substitutions, and resonance reconstruction are correct. The derivative counts, angular projection identity, finite-difference sums, and integral evaluations establish both principal-coefficient formulas, including the even-denominator cancellation. Linearity gives the complete forced rows; the companion-system formula, periodicity condition, phase filtration, kernel injections, and normal-source signs follow with the stated qualifications. Under (12), the radial coefficients and first wall shifts give (13), and actual boundary nonflatness proves the claimed exclusion. The flat-wall diagnostic and the q=2 and q=3 calibrations are consistent with the recurrence and cited facts. No external-paper theorem is directly cited in this proof, and no hard-prohibition violation was found. Conclusions (A)–(D) follow within their explicitly restricted scope, without assuming Taylor convergence, material continuation, hidden-fluid equality, or general uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
68,122
{
  "verification_report": {
    "summary": "Verified Sections 1–9 sequentially using text-only reasoning. The six cited internal facts were checked for applicability and prohibited conditional premises; their statements and relevant calculations support the uses made here. The actual-fluid common jets, finite normal onset, and two-dimensional real phase space are justified. The gauged tube operator, homogeneous right inverse, complete wall substitutions, and resonance reconstruction are correct. The derivative counts, angular projection identity, finite-difference sums, and integral evaluations establish both principal-coefficient formulas, including the even-denominator cancellation. Linearity gives the complete forced rows; the companion-system formula, periodicity condition, phase filtration, kernel injections, and normal-source signs follow with the stated qualifications. Under (12), the radial coefficients and first wall shifts give (13), and actual boundary nonflatness proves the claimed exclusion. The flat-wall diagnostic and the q=2 and q=3 calibrations are consistent with the recurrence and cited facts. No external-paper theorem is directly cited in this proof, and no hard-prohibition violation was found. Conclusions (A)–(D) follow within their explicitly restricted scope, without assuming Taylor convergence, material continuation, hidden-fluid equality, or general uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
