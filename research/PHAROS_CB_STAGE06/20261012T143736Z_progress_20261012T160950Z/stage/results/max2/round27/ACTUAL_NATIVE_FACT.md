---
fact_id: 8648267cb5989c98
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [24e75b775030b033]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual-sector cap-to-wall stress and correlated rotational restriction

Fix k>0 and an arbitrary unit vector d in S^2 before choosing obstacles,
and let p(x)=exp(ik d.x), with coefficient one. For j=1,2 let D_j be a
nonempty bounded open subset of R^3, with complete embedded one-sided
C-infinity boundary Gamma_j=boundary(D_j). Assume each material is path
connected, each complete boundary is connected, and each own exterior
G_j=R^3\closure(D_j) is connected. Let U_j=p+s_j be its actual sound-soft
total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j, and s_j is
outgoing. Suppose their complete complex far fields agree in the
normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4pi r)+O(r^-2), omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2, and let
U=U_1=U_2 on E. Equality here is the actual equality supplied by the
physical entrance in fact 24e75b775030b033; no equality on a bounded
common-fluid component is assumed. Write nu_j for the material-outward
unit normal and q_j=partial_nu_j U_j on the complete Gamma_j.

Here are the full local hypotheses at which that fact is used. Fix
R_c>0, kappa=1/R_c, o in R^3, and a positively oriented orthonormal frame
(e_x,e_y,a_axis), so e_x cross e_y=a_axis. Set Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y, and use the chart
    x=Phi(theta,X,Y)=o+(R_c-X)e_r(theta)+Y a_axis, R_c-X>0.
Assume the circle Phi(Theta,0,0) lies in Gamma_1 intersect Gamma_2
intersect boundary(E). Let alpha in {pi/3,2pi/3},
eta=cos(3alpha), zeta=sin(alpha), v_1=(1,0),
v_2=(cos(alpha),sin(alpha)), and let w_i be the positive pi/2 rotation
of v_i. For real a_1,a_2, nonzero real epsilon, and positive integer r,
the exact ORIGINAL sheet equations in a tube of the entire circle,
with their actual material/fluid sides, are
    Gamma_1: (X,Y)=t v_1+a_1 t^4 w_1,
    Gamma_2: (X,Y)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
    g(theta)=epsilon cos(r theta).
There are no further unspecified wall terms. Put
    D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
    mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0.
Assume an existing n in {3,6,9,...} satisfies mu(n) in {1,2,...},
and there is delta_0>0 with mu'(x)>=r/3+delta_0 for every x>=n.
The actual common one-sided transverse Taylor jet along the circle of
(1-kappa X)^(1/2)U has zero coefficients in all degrees below n.
This is a condition on the unchanged actual field.

Define z=X+iY, F(xi)=xi+i a_1 xi^4, and use its local inverse to write
xi=rho exp(i phi). Put
    lambda=|F'(xi)|, H=R_c-Re F(xi).
On a sufficiently small tube these are positive, independent of theta,
and the exact Euclidean metric and volume are
    lambda^2(d rho^2+rho^2 d phi^2)+H^2 d theta^2,
    dx=lambda^2 H rho d rho d phi d theta.
The first original wall is the real xi axis. For tau in {+1,-1}, the
branch t of sign tau of the second wall is the exact polar graph
phi=beta_tau(theta,rho) of
    xi_2(theta,t)=F^(-1)(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Use a continuous unwrapped angle for each selected branch.

Set f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X,Y)=w_i.(X,Y)-f_i(theta,v_i.(X,Y)).
Let sigma=+1 if the actual own-fluid side of Gamma_2 is varphi_2<0,
and sigma=-1 if it is varphi_2>0. The actual own-fluid sides of BOTH
original walls determine an adjacent interval I(theta,rho) between a
constant first-wall ray and one second-wall branch beta_tau. Require
the resulting full-circle sector, for all sufficiently small rho>0,
to lie in E, and require that no other original wall enters that
collar. The statement applies to every one of the four adjacent
sectors when it is the sector selected by those actual sides and
satisfies this condition. The signs sigma,tau are fixed by this
choice; they are not modifications of the physical fields.

Define
    Omega_s={Phi(theta,Re F(rho exp(i phi)),Im F(rho exp(i phi))):
                   0<rho<s, phi in I(theta,rho), theta in Theta},
    Sigma_s=boundary(Omega_s) intersect {rho=s},
    Gamma_i^s=the original wall-i portion bounding Omega_s.
Let n_i be the outward normal of this sector on Gamma_i^s;
thus n_i=-nu_i there. Let (e_rho,e_phi,e_theta) denote the orthonormal
coordinate frame, and let n=e_rho on Sigma_s. Define
    V=-sigma rho partial_rho, a_sigma=1 if sigma=+1 and 4 if sigma=-1,
    K_vec=a_axis cross (x-o)=H e_theta, K=K_vec.grad=partial_theta,
    T(U)=2 Re(grad U tensor grad conjugate(U))
                          -( |grad U|^2-k^2|U|^2 )Id,
    J=T(U)V+a_sigma Re(conjugate(U)grad U).
All dot products, gradients, divergences, and surface measures are
Euclidean. The tensor contraction A:B is sum_(i,j) A_ij B_ij.
Write E_s=integral_Omega_s |grad U|^2 dx,
q_s=partial_n U on Sigma_s, and grad_C U for the full tangential
gradient of the cap, including both phi and theta derivatives.

There exists s_*>0, depending on this fixed geometry and the positive
actual analytic domain furnished by fact 24e75b775030b033, for which
all the following assertions hold for every 0<s<=s_*.

1. Exact wall weights, full strain, and cap coercivity.

Write beta=beta_tau and set
    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                                        +(beta_theta/H)^2]^(1/2),
    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).
On the second wall,
    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
                         +(1/(lambda rho))e_phi
                         -(beta_theta/H)e_theta],
    V.n_1=0, V.n_2=tau rho beta_rho/N_tau<0,
    dS_2=lambda H S_tau d rho d theta,
    |partial_n2 U|^2=N_tau^2|U_phi|^2.
One may choose s_* so that -V.n_2>=(3|D|/8)rho^4. Define the exact
nonnegative pressure
    P_s=integral_Gamma2^s (-V.n_2)|partial_n2 U|^2 dS
       =integral_Theta integral_0^s
          [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2 d rho d theta.
In particular, no angular part of the physical normal derivative is
deleted.

For G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), and B_0=Re G(xi)/H,
the strain eigenvalues of V are -sigma c,-sigma c,sigma B_0. The exact
bulk B=div J equals
    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
       +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
       +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.                 (1)
Here U_X,U_Y are derivatives in the original circle chart. With
geometric extrema over the chosen closed collar, choose L so that
length I(theta,rho)<=L<pi and put
    C_P=(H_max/H_min)lambda_max^2(L/pi)^2,
    C_cap=(H_max/H_min)(L/pi)^2.
The collar can be chosen to satisfy
    3/4<=c<=5/4, |B_0|<=1/4, k^2 C_P s_*^2<=1/15,
    H in [R_c/2,3R_c/2], lambda in [1/2,2], S_tau<=2,
    L<=5pi/6.
Then integral_Omega_s B >= E_s/2. These are bounds in the full
three-dimensional metric.

The complete outward cap current is
    C(s)=integral_Sigma_s [
           -sigma lambda s (|q_s|^2-|grad_C U|^2+k^2|U|^2)
                         +a_sigma Re(conjugate(U)q_s)]dS.     (3)
It satisfies the exact identity and positive estimate
    C(s)=P_s+integral_Omega_s B >= P_s+E_s/2>0.                (5)
The cap and both side walls are the complete limiting boundary; no
angular caps are omitted. More precisely, for sigma=+1,
    P_s+E_s/2+(1/2)integral_Sigma_s lambda s |q_s|^2
       <=(1+C_cap/2)integral_Sigma_s lambda s |grad_C U|^2,    (6)
and, for sigma=-1,
    P_s+E_s/2+integral_Sigma_s lambda s |grad_C U|^2
       <=integral_Sigma_s [
             2 lambda s |q_s|^2
                  +(k^2 lambda s+4/(lambda s))|U|^2].        (7)

2. Correlated genuine rotational flux.

The finite geometric constant
    M=sup_(theta,0<rho<=s_*) |beta_theta|/(rho^2|beta_rho|)
has the continuous limiting ratio |g'(theta)|/(3|D|) at rho=0.
The exact second-wall weight obeys
    K_vec.n_1=0,
    K_vec.n_2=-sigma tau beta_theta/N_tau,
    |K_vec.n_2|<=M rho (-V.n_2).                              (K1)
For the SAME actual field define
    T_K(s)=integral_Sigma_s (T(U)K_vec).n dS
          =2 Re integral_Sigma_s q_s conjugate(KU)dS.
Then
    T_K(s)=-integral_Gamma2^s (K_vec.n_2)|partial_n2 U|^2 dS,
    |T_K(s)|<=M s P_s.                                     (K2)
For every real eta_0 satisfying |eta_0|M s<=1/2, replacing V by
V+eta_0 K_vec and keeping the same a_sigma leaves the bulk (1)
unchanged and gives
    C(s)+eta_0 T_K(s)>=P_s/2+E_s/2.                         (K3)
This is a relation among correlated traces of one field.

3. Complete original-source and original-wall identities.

Fix any smooth real extension V_ext of the local V to physical space
which agrees with -(x-o) outside a ball containing both obstacles;
keep a=a_sigma constant. Such extensions exist. For any large
R_ext with that agreement near S_R={x:|x-o|=R_ext}, write
u=U|S_R, t=partial_R U|S_R. Let Lambda_out be the outgoing exterior
Helmholtz Dirichlet-to-Neumann map on this sphere and let
b_p=(partial_R-Lambda_out)p|S_R. Then
    t=Lambda_out u+b_p.
Define B_j=div[T(U_j)V_ext+a Re(conjugate(U_j)grad U_j)] on G_j,
W_j=integral_Gamma_j(V_ext.nu_j)|q_j|^2 dS, and
    Q_R=integral_S_R [
       R_ext(|grad_S u|^2-|t|^2-k^2|u|^2)+a Re(conjugate(u)t)]dS.
All original walls and their own fields satisfy
    Q_R-W_j=integral_(G_j intersect B_Rext(o)) B_j dx.
With Lambda=Lambda_out, the entire source functional is
    Q_R=R_ext integral_S_R(|grad_S u|^2-|Lambda u|^2-k^2|u|^2)
         +a Re integral_S_R conjugate(u)Lambda u
         -2R_ext Re integral_S_R (Lambda u)conjugate(b_p)
         -R_ext integral_S_R |b_p|^2
         +a Re integral_S_R conjugate(u)b_p.                 (8)
For each j separately define the complete remainder
    D_j(R_ext,s)=integral_[(G_j intersect B_Rext(o))\closure(Omega_s)]
                         B_j dx+W_j-P_s.
Then the exact decomposition is
    Q_R=C(s)+D_j(R_ext,s), j=1,2.                            (9)
Outside E each integral uses only its own U_j. For j=2 the local
portion of W_2 is P_s; for j=1 the local first-wall portion is zero
and the term -P_s remains explicitly.

For this same actual source and every fixed such extension,
    Q_R=-(8pi/3)k^2 R_ext^3+O(R_ext^2),
    D_j(R_ext,s)=-(8pi/3)k^2 R_ext^3+O(R_ext^2)
as R_ext tends to infinity with s fixed. In the far region,
    B_j=(a+1)|grad U_j|^2-(a+3)k^2|U_j|^2
        =-2k^2+O(1/|x-o|).
Thus the particular inward-dilation extension has a negative far bulk
and eventually negative complete remainder; the local coercivity does
not supply a nonnegative transfer for that extension.

For the same enclosing sphere define
    I_K=integral_S_R [conjugate(u)partial_R(KU)
                                        -(Ku)conjugate(t)]dS.
The map Lambda_out^* below is the adjoint with respect to sphere
surface area. The complete rotational source pairing is
    I_K=integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                        -2 Re integral_S_R (Ku)conjugate(b_p)dS
       =-T_K(R_ext),                                       (K4)
where T_K(R_ext)=2 Re integral_S_R t conjugate(Ku)dS is the
outer-sphere stress flux, distinguished from the small collar cap.
With
    W_K,rest=integral_(Gamma_2\Gamma_2^s)
                                  (K_vec.nu_2)|q_2|^2 dS,
one has
    T_K(R_ext)=T_K(s)+W_K,rest
             =integral_Gamma_1(K_vec.nu_1)|q_1|^2 dS,
    |-I_K-W_K,rest|<=M s P_s.                               (K5)
All terms refer to the complete original fields and walls. In
particular the outgoing radiation quadratic in (K4) is retained for
axial as well as nonaxial d.

4. Leading scale of the same actual field.

Let q be the least transverse order with a coefficient not identically
zero along the circle. Then q>=n, q in {3,6,9,...}, and for a nonzero
smooth periodic complex function A,
    U(theta,rho,phi)=rho^q A(theta)sin(q phi)+O(rho^(q+1)).
Let ell_0 in {alpha,pi-alpha} be the limiting opening of the selected
sector and ||A||^2=integral_Theta |A(theta)|^2 dtheta. Uniform expansion
of this one actual germ gives
    E_s=R_c(q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    C(s)=a_sigma R_c(q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    P_s=[3|D|R_c q^2/(2q+3)]||A||^2 s^(2q+3)
                                               +O(s^(2q+4)), (10)
and consequently
    P_s/E_s=[6|D|q/((2q+3)ell_0)]s^3+O(s^4),
    C(s)/E_s -> a_sigma>0, T_K(s)=O(s^(2q+4)).               (11)

This is one local intermediate restriction at the printed actual
entrance. It asserts no reduction of general smooth crossing walls
to this geometry, no equality in hidden fluid, no independently
realizable seed or arbitrary-data propagator, and no new incidence.
It gives no sign or bound for the complete remaining-wall torque in
(K5) and no source contradiction beyond the explicit limitation of
the specified inward-dilation transfer. It makes no existence or
triviality assertion about the analytic kernel of fact
24e75b775030b033, and proves no general uniqueness theorem.

The sole carrying predecessor is fact 24e75b775030b033. Its actual
analytic entrance and complete sphere source identity are used;
its finite-sum short-arc obstruction is not repeated here.

## proof
# Proof of the actual-sector cap-to-wall and correlated rotational restriction

The sole established predecessor used below is fact 24e75b775030b033, at its printed actual physical entrance and complete source interface. All new calculations belong to this one proof. The statement supplies the full hypotheses and definitions. R in the source formulas denotes the enclosing-sphere radius R_ext, distinct from the fixed circle radius R_c. The vector V in each complete-exterior calculation denotes its chosen extension V_ext. The slope parameter called delta in the inherited entrance paragraph is delta_0 in the statement; a later positive inner-cap cutoff delta is a separate integration parameter.

## 1. Fixed physical and geometric entrance

Use accepted fact 24e75b775030b033 only at its printed actual entrance:
fixed k>0 and d, p=exp(ik d.x), two original complete sound-soft obstacles,
equal complete far fields, equality on the unbounded common exterior E,
the exact analytic circle profiles with their actual material/fluid sides,
no other wall in the collar, and the actual lower-transverse-jet hypothesis.
The common field has a nonzero analytic germ and vanishes at least to the
printed n>=3 along the intersection circle. No common radius for other
fields is claimed. The short-arc obstruction itself is not used to prove
this estimate and is not being repeated.

In particular d is a unit vector, Gamma_j=boundary(D_j),
G_j=R^3 setminus closure(D_j), U_j=p+s_j is the actual total field in G_j,
U_j=0 on its COMPLETE Gamma_j, and s_j is outgoing. The original smooth
one-sided CB assumptions, including connected material, complete boundary
and own exterior, are retained. E is the unbounded component of G_1
intersect G_2 and U denotes U_1=U_2 there. The proof uses each U_j outside
E only in its own domain.

Write R_c for the circle radius, kappa=1/R_c, z=X+iY,
F(xi)=xi+i a_1 xi^4, z=F(xi), xi=rho exp(i phi). Here xi is complex,
whereas the later truncation parameter s is positive real. Take an
positively oriented orthonormal frame (e_x,e_y,a_axis),
with e_x cross e_y=a_axis, a point o, and
Theta is the angle circle R/(2pi Z). Set e_r(theta)=cos(theta)e_x+sin(theta)e_y and
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y. The original physical chart is

    x=o+(R_c-X)e_r(theta)+Y a_axis.

Let lambda=|F'(xi)|>0 and H=R_c-Re F(xi)>0. The EXACT Euclidean metric is

    lambda^2 d rho^2+lambda^2 rho^2 d phi^2+H^2 d theta^2,
    dx=lambda^2 H rho d rho d phi d theta.

Both coefficients are independent of theta. The first wall is the real
xi axis. With v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and w_i the positive
pi/2 rotation of v_i, put f_1=a_1 t^4 and f_2=a_2 t^4+g(theta)t^5;
the original walls are t v_i+f_i(theta,t)w_i. The
second wall in the xi coordinate is exactly

    xi_2(theta,t)=F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]),
    g(theta)=epsilon cos(r theta), D=a_2-eta a_1<0,
    eta=cos(3alpha), alpha in {pi/3,2pi/3}.

Here a_1,a_2 are real, epsilon is real and nonzero, and r is a positive
integer. For the cited physical entrance, retain its existing integer
n in {3,6,...}, b=-8D/(kappa^3 sin(alpha)),
mu(x)=sqrt(1/4+b(x+1)(x+2)), mu(n) a positive integer, and
mu'(x)>=r/3+delta for x>=n with delta>0. The actual transverse jet of
(1-kappa X)^(1/2)U vanishes below n. None of these entrance hypotheses is
inferred from an arbitrary smooth CB pair.

To check the only asymptotic geometry used in the sign argument, inversion
of F gives F^{-1}(z)=z-i a_1 z^4+O(z^7). Substitution into the EXACT second
wall gives

    xi_2(theta,t)=exp(i alpha)[t+i D t^4+i g(theta)t^5+O(t^7)].

Here exp(3i alpha)=eta is real; this is precisely where D, rather than
a_2-a_1 for both angles, appears. For t=tau u, u>0, factoring tau gives
tau exp(i alpha)[u+i tau D u^4+i g(theta)u^5+O(u^7)]. Its modulus is
rho=u+O(u^7), with a strictly positive derivative for small u. Therefore
one can solve uniquely for u(theta,rho). All remainders and their needed
derivatives are uniform around the compact theta circle.

For t of sign tau in {+1,-1}, write its polar graph as
phi=beta_tau(theta,rho), using a continuous unwrapped angle. Local
inversion gives, with smooth uniform remainders,

    beta_tau=alpha+(1-tau)pi/2+tau D rho^3+g(theta)rho^4+O(rho^6),
    partial_rho beta_tau=3 tau D rho^2+4g(theta)rho^3+O(rho^5).

Hence tau partial_rho beta_tau <= (3D/2)rho^2 for a sufficiently small
positive collar. The full beta_tau, not this expansion, is used below.

The actual two own-fluid sides select one adjacent angular interval
I(theta,rho) between a ray of the first wall and one branch of the second.
It has length at most L<pi after shrinking. Require the full theta-circle
sector to lie in E. Put Omega_s={0<rho<s, phi in I(theta,rho), theta in Theta},
and first integrate over Omega_(delta,s) with delta>0. The first and
second original wall pieces, and BOTH caps rho=delta,s, form its complete
boundary. No other original wall occurs there.

This choice covers all four possible adjacent sectors. The branch sign
tau and the actual side sign sigma are not freely reassigned physical
data: the given original fluid sides determine them. Each first-wall ray
is constant (0, pi or 2pi in an unwrapped angle), while beta_tau is the
adjacent second-wall endpoint. Its outward angular sign is sigma tau.
The local estimates below actually require only this geometry, the
Helmholtz equation, both zero wall traces, and a vanishing inner-cap limit.
The accepted actual entrance supplies these for the one physical field
under its full printed assumptions. No assertion that every smooth X
pair has this chart is made.

## 2. Actual normals and the selected multiplier

In the original orthonormal frame E_X=-e_r, E_Y=a_axis, E_theta=e_theta,
set f_i(theta,t)=a_i t^4+1_(i=2)g(theta)t^5 and
varphi_i=w_i.(X,Y)-f_i(theta,v_i.(X,Y)). On wall i,

    grad varphi_i=w_i-(partial_t f_i)v_i
                     -(partial_theta f_i/H)E_theta.

The outward integration normal is the appropriate actual sign of this
vector divided by its full length. This includes the angular tilt of
wall 2. Set sigma=+1 when its fluid side is varphi_2<0 and sigma=-1 when
the side is varphi_2>0. In the conformal polar orthonormal frame,

    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                                      +(beta_theta/H)^2]^(1/2),
    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
                          +(1/(lambda rho))e_phi
                          -(beta_theta/H)e_theta].

Choose V=-sigma rho partial_rho and constant a_sigma=1 if sigma=+1,
a_sigma=4 if sigma=-1. The first-wall weight is EXACTLY V.n_1=0.
The second-wall weight is

    V.n_2=tau rho beta_rho/N_tau
          =tau lambda rho^2 beta_rho/S_tau<0,
    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).

Thus -V.n_2 >= [3|D|lambda_min/(2 S_max)]rho^4. With
dS_2=lambda H S_tau d rho d theta, the exact pressure is

    P_s=integral_wall2 (-V.n_2)|partial_n2 U|^2 dS_2
       =integral [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2
                                                        d rho d theta.

No component of the normal derivative is deleted.
In particular, differentiating the actual zero trace on wall 2 gives
U_rho=-beta_rho U_phi and U_theta=-beta_theta U_phi there, whence

    |partial_n2 U|^2=N_tau^2 |U_phi|^2.

The beta_theta contribution in this expression is retained. Replacing it
by a meridian normal derivative would change the pressure in the estimate.

## 3. Exact bulk and its coercivity

For the real stress tensor T=2 Re(grad U tensor grad conjugate(U))
-(|grad U|^2-k^2|U|^2)I and current

    J=T V+a_sigma Re(conjugate(U)grad U),

differentiate using (Delta+k^2)U=0. The divergence is

    B=[2 sym(DV)-(div V)I+a_sigma I]:Re(grad U tensor grad conjugate(U))
      +k^2(div V-a_sigma)|U|^2.

Set G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), B_0=Re G(xi)/H. The full Euclidean
strain of V has meridian eigenvalues -sigma c and angular eigenvalue
sigma B_0; it has no symmetric mixed entries. Consequently

    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
      +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
      +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.             (1)

This is exact in the physical circular metric. Choose the collar so that
3/4<=c<=5/4 and |B_0|<=1/4. For BOTH actual side choices,

    B >= (3/4)|grad U|^2-(15/4)k^2|U|^2.

Here is a direct strain check. In the physical complex meridian z, the
vector V has complex component -sigma G(F^{-1}(z)). Its complex derivative
is -sigma(1+xi F''/F'), whose real symmetric differential is -sigma c I_2.
In the angular direction, E_theta(V)=-(V_X/H)E_theta because
E_theta(E_X)=-E_theta/H. Since V_X=-sigma Re G, its angular strain is
sigma B_0. There are no symmetric meridian/angular cross entries. This
computes the full three-dimensional strain; it is not a two-dimensional
PDE approximation. The exact Laplacian in these coordinates is

    Delta U=(lambda^2 H rho)^(-1)
       [partial_rho(H rho U_rho)+partial_phi((H/rho)U_phi)]
           +H^(-2)U_theta_theta.

The coordinate change is theta-independent. All theta dependence of the
second wall remains in its exact boundary graph and full normal; no
theta-dependent flattening with unpaid mixed terms is performed.

At fixed (theta,rho), the function U vanishes at both endpoints of I.
The one-dimensional Dirichlet Poincare inequality, followed by comparison
of the actual metric weights, yields

    integral_Omega_s |U|^2 <= C_P s^2 integral_Omega_s |grad U|^2,
    C_P=(H_max/H_min)lambda_max^2(L/pi)^2.

For completeness, translate an interval of length ell to (0,ell), put
omega=pi/ell and f(v)=sin(omega v)h(v). For a smooth complex f vanishing
at the two endpoints, h extends smoothly to the endpoints. Expanding
|f'|^2-omega^2|f|^2, and integrating the mixed term as the derivative of
omega sin(omega v)cos(omega v)|h|^2, gives exactly

    integral_0^ell (|f'|^2-omega^2|f|^2)
                   =integral_0^ell sin^2(omega v)|h'|^2 >=0.

The boundary term vanishes because sin(omega v)=0 there. Thus integral
|f|^2<=(ell/pi)^2 integral |f'|^2 for the actual smooth zero-endpoint
functions, with no external spectral estimate invoked. At fixed
(theta,rho), compare the largest weight H lambda^2 rho on the left with
the smallest weight H/rho multiplying |U_phi|^2 in the gradient energy.
The ratio is at most (H_max/H_min)lambda_max^2 rho^2. Integrating gives
the displayed C_P bound. The moving endpoints need no differentiation for
this estimate, so beta_theta has not been suppressed.

Shrinking once more so k^2 C_P s^2<=1/15 gives

    integral_Omega_s B >= (1/2)integral_Omega_s |grad U|^2.       (2)

All conditions can be imposed uniformly for 0<s<=s_* after fixing one
small s_*. For an explicit sufficient geometric package, also impose
H in [R_c/2,3R_c/2], lambda in [1/2,2], L<=5pi/6, S_tau<=2, and
k s_*<=1/(5 sqrt(5)), in addition to the c, B_0 and beta_rho conditions.
These are possible because their limits at rho=0 are regular and the
limiting opening is at most 2pi/3. Then C_P<=25/3, the mass-absorption
condition holds, and -V.n_2>=(3|D|/8)rho^4. The exact coefficient versions
are retained in (5)-(7).

All constants are geometric constants of this one fixed small domain;
there is no claim about arbitrary formal seeds or an inverse continuation.

## 4. Complete cap and the actual-field estimate

On Sigma_s={rho=s}, let n=e_rho, q_s=partial_n U and grad_C U be the full
two-dimensional cap gradient, with both phi and theta components. Since
V=-sigma lambda s n, its COMPLETE outward cap flux is

    C(s)=integral_Sigma_s [-sigma lambda s
                     (|q_s|^2-|grad_C U|^2+k^2|U|^2)
                       +a_sigma Re(conjugate(U)q_s)]dS.       (3)

The inner cap contributes -C(delta). The first wall contributes zero,
and the second contributes -P_(delta,s). Thus

    C(s)-C(delta)-P_(delta,s)=integral_Omega_(delta,s) B.        (4)

The accepted actual analytic entrance gives U=O(rho^n), grad U=O(rho^(n-1))
uniformly around the circle. Therefore C(delta)=O(delta^(2n))->0; this is
an actual-field limit, not arbitrary Cauchy propagation. Equations (2)-(4)
give the first desired restriction

    C(s) >= P_s+(1/2)integral_Omega_s |grad U|^2.              (5)

In particular C(s)>0 for the nonzero actual germ, since its gradient
energy is positive. The second-wall pressure has
the explicit positive rho^4 weight above. Every original wall and cap
term is accounted for.

For sigma=+1, Young's inequality in (3), then the cap Dirichlet Poincare
inequality, improve (5) to

    P_s+(1/2)integral_Omega_s |grad U|^2
       +(1/2)integral_Sigma_s lambda s |q_s|^2
    <= (1+C_cap/2)integral_Sigma_s lambda s |grad_C U|^2,       (6)
    C_cap=(H_max/H_min)(L/pi)^2.

For sigma=-1, the corresponding full-cap inequality is

    P_s+(1/2)integral_Omega_s |grad U|^2
       +integral_Sigma_s lambda s |grad_C U|^2
    <= integral_Sigma_s [2 lambda s |q_s|^2
                +(k^2 lambda s+4/(lambda s))|U|^2].          (7)

These are estimates of the SAME actual compatible field. They make no
linearity, closure or bounded-propagator assertion for an actual-data set.

To check the cap constants, use dS=lambda H s dphi dtheta. For sigma=+1,
Re(conjugate(U)q_s) <= (lambda s/2)|q_s|^2+|U|^2/(2lambda s).
The remaining mass term in (3) has favorable sign. Moreover,

    integral_Sigma_s |U|^2/(lambda s)=integral H|U|^2
       <= C_cap integral H|U_phi|^2
       <= C_cap integral_Sigma_s lambda s |grad_C U|^2.

For sigma=-1, the precise Young bound is
4 Re(conjugate(U)q_s) <= lambda s |q_s|^2+4|U|^2/(lambda s).
Substitution gives (7), including its retained value trace. At fixed
delta>0 the domain is piecewise smooth with transverse boundary edges,
so the divergence theorem has exactly the displayed face fluxes. The
only collapsed boundary is the inner cap already estimated explicitly.

## 5. Controlled rotation addition: a correlated torque-pressure bound

Let K=(a_axis cross (x-o)).grad=partial_theta be the genuine Euclidean
rotation, and write its vector as K_vec=H E_theta. The first original
wall has K_vec.n_1=0. On the second ORIGINAL wall, the full normal above
gives EXACTLY

    K_vec.n_2=-sigma tau beta_theta/N_tau,
    |K_vec.n_2|/(-V.n_2)=|beta_theta|/(rho |beta_rho|).

All theta dependence of beta comes from the exact g(theta), so its
expansion gives beta_theta=g'(theta)rho^4+O(rho^6), with a uniform
derivative remainder. Define the finite, purely geometric constant

    M=sup_{theta,0<rho<=s_*}
                      |beta_theta|/(rho^2 |beta_rho|).

The ratio extends continuously to rho=0 with limiting value
|g'(theta)|/(3|D|). Thus

    |K_vec.n_2| <= M rho (-V.n_2).                            (K1)

The actual cap rotational stress flux is

    T_K(s)=integral_Sigma_s (T K_vec).n
          =2 Re integral_Sigma_s q_s conjugate(KU).

Since K is Killing, div(T K_vec)=0. Its inner-cap flux is O(delta^(2n))
by the SAME actual entrance. Its first-wall flux vanishes and its entire
second-wall flux is (K_vec.n_2)|partial_n2 U|^2. Integration therefore gives

    T_K(s)=-integral_wall2 (K_vec.n_2)|partial_n2 U|^2,
    |T_K(s)|<=M s P_s.                                     (K2)

This is not a separate freely realizable angular trace. It is a signed
mixed cap pairing of the same U controlled by its own second-wall
pressure. In particular (10) below implies T_K(s)=O(s^(2q+4)), improving
the direct entrance bound O(s^(2q)). The constant here can depend on
the fixed actual field, as in (10).

Write E_s=integral_Omega_s |grad U|^2. Equivalently, for any real eta_0
with |eta_0|M s<=1/2, the real multiplier
V+eta_0 K_vec and the SAME constant a_sigma have exactly the same bulk B,
zero first-wall weight, and second-wall weight at most (V.n_2)/2<0.
They give the controlled family

    C(s)+eta_0 T_K(s) >= (1/2)P_s+(1/2)E_s.                 (K3)

No arbitrary field sums or angular-hull lower bound enter this argument.
This family is an internal consequence of the one exact
geometry/pressure estimate.

## 6. Source consumers and their first missing steps

Extend V smoothly in physical space from this local tube to -(x-o)
outside a ball containing the obstacles, and keep a=a_sigma constant.
Apply the stress identity separately to each ACTUAL own exterior G_j,
cut off by an enclosing sphere. All complete original wall terms remain:

    Q_R-integral_Gamma_j (V.nu_j)|q_j|^2=integral_G_j^R B_j,
    Q_R=integral_S_R [R(|grad_S u|^2-|t|^2-k^2|u|^2)
                                         +a Re(conjugate(u)t)],
    t=Lambda_out u+b_p.

Here nu_j is material-outward and U_j is used throughout its own fluid;
only the sphere data and the local E sector are common. In particular,
this formula never equates hidden-fluid restrictions of U_1 and U_2.
All sphere traces are smooth; no multiplication of rough abstract traces
is needed. With Lambda=Lambda_out, the functional is explicitly

    Q_R=R integral (|grad_S u|^2-|Lambda u|^2-k^2|u|^2)
          +a Re integral conjugate(u)Lambda u
          -2R Re integral (Lambda u)conjugate(b_p)
          -R integral |b_p|^2+a Re integral conjugate(u)b_p.    (8)

Every integral in (8) is on S_R. In particular its source cross term is
not inferred to vanish for an axial incident wave. This candidate uses
a virial current rather than a rotation; its non-Killing defect is the
full volume density B already displayed, including the cutoff region.

There is a smooth extension of V: its physical meridian expression
-sigma F'(F^{-1}(z))F^{-1}(z) is regular at rho=0, and a smooth cutoff
inside a slightly larger tube joins it to -(x-o). This changes neither
field nor wall. Write

    W_j=integral_Gamma_j (V.nu_j)|q_j|^2,
    D_j(R,s)=integral_{(G_j intersect B_R(o)) setminus closure(Omega_s)}
                                                       B_j dx+W_j-P_s.

The first integral in D_j is over the set difference, not a difference
of fields. Subtraction of the local identity (4), after delta->0, from
the complete own-exterior identity gives EXACTLY

    Q_R=C(s)+D_j(R,s).                                      (9)

For j=2, W_2 contains the local wall pressure P_s and the remaining
complete original wall. For j=1, its local first-wall part is zero and
the retained -P_s comes from the second original wall as an interior
interface of G_1. U_1 is valid on both sides of that interface inside
its own fluid; U_2 is never substituted in hidden regions. A source
contradiction would need D_j(R,s)>=0 or another quantitative lower bound
strong enough to force Q_R>=0. The local estimate proves neither.

That sign is not available. Directly on the original p+s,

    Q_R=-(8 pi/3)k^2 R^3+O(R^2)<0,

where the O(R^2) includes the complete incident-response and outgoing
terms. Moreover, in the region where V=-(x-o),

    B_j=(a+1)|grad U_j|^2-(a+3)k^2|U_j|^2
       =-2k^2+O(1/|x-o|).

Thus the direct nonnegative-bulk transfer candidate fails on the SAME
actual source, independently of the local wall estimate. A renormalized
or differently signed exterior consumer would require another proved
restriction; none is asserted here. This is a precise remaining defect,
not a physical counterexample or a no-go theorem for all multipliers.

Here is the complete large-sphere calculation used in this test. The
plane has partial_R p=ik(d.omega)p and
|grad_S p|^2=k^2[1-(d.omega)^2], so its exact contribution is
-2k^2 R^3 integral_S2 (d.omega)^2=-(8pi/3)k^2 R^3; its a term has zero
real part. The actual outgoing response and its gradient are O(1/R)
uniformly. These bounds can be obtained directly by representing s_j
outside one fixed enclosing sphere S_0 as

    s_j(x)=integral_S_0 [s_j(y)partial_ny Phi_k(x-y)
                              -Phi_k(x-y)partial_ny s_j(y)]dS_y,
    Phi_k(z)=exp(ik|z|)/(4pi|z|),

Here n_y is the normal pointing out of the fixed ball. To derive this
representation, apply Green's second identity for s_j(y) and
Phi_k(x-y), with (Delta_y+k^2)Phi_k(x-y)=-delta_x, on the annulus
between S_0 and a sphere of radius L, with a small ball around x
removed, and then let the small-ball radius tend to zero. The
small-ball flux gives s_j(x). On the outer sphere the expression
s_j partial_L Phi_k-Phi_k partial_L s_j tends to zero after integration:
write it as s_j(partial_L Phi_k-ik Phi_k)
-Phi_k(partial_L s_j-ik s_j). For x fixed, Phi_k=O(L^-1),
partial_L Phi_k-ik Phi_k=O(L^-2), the stated far field gives
s_j=O(L^-1), and the Sommerfeld condition gives
partial_L s_j-ik s_j=o(L^-1) uniformly. The two surface integrals
are O(L^-1) and o(1). The inner-annulus normal is -n_y, giving the
printed signs. One may now differentiate the finite S_0 integral in x;
for x far from S_0 its kernel and first x derivatives are uniformly
O(1/|x-o|). The fixed smooth densities therefore give
s_j=O(1/|x-o|) and grad s_j=O(1/|x-o|), which are the only outgoing
bounds used here. Thus the virial quadratic of the outgoing response is O(R),
the entire cross term is O(R^2), and the scalar a term is at most O(R).
The original p+s, not p alone, is used in the conclusion. The same bounds
give the pointwise exterior bulk -2k^2+O(1/R). In particular no choice of
constant a repairs this leading sign: the a-dependent terms cancel on
the original unit plane. Since W_j and P_s are fixed compact integrals,
D_j(R,s)=-(8pi/3)k^2R^3+O(R^2). This is the explicit unabsorbed quantity.

There is also a precise full-source consumer for the rotational part
(K2). Denote the exterior rotational flux by T_K(R), where now R is the
enclosing-sphere radius. On the sphere K commutes with partial_R and the
outgoing spherical map Lambda, and its surface adjoint is -K. Hence the
complete Green flux is

    I_K=int_S_R [conjugate(u)partial_R(KU)-(Ku)conjugate(t)]
       =int_S_R conjugate(u)(Lambda-Lambda^*)Ku
                              -2 Re int_S_R (Ku)conjugate(b_p)
       =-T_K(R).                                          (K4)

To justify the stated commutations, rotations about a_axis preserve the
sphere, the constant-coefficient Helmholtz equation, and the outgoing
condition. The outgoing solution used to define Lambda therefore
intertwines the rotation action on its smooth boundary traces;
differentiating the rotation action gives K Lambda=Lambda K. The radial
normal derivative is invariant under the same action. The rotation
flow preserves sphere area, so differentiation of the integral of a
product gives the surface identity int f K h=-int (K f)h. These
identities apply to the smooth traces u,t,b_p used here.

For the source terms, integrate K in int conjugate(u)K b_p on the CLOSED
sphere; it becomes minus the conjugate of int (Ku)conjugate(b_p).
For the radiation term, move Lambda from the conjugated slot using its
adjoint. The last equality follows by integrating K in the full t term.
This reconstructs all signs without assuming that a wall-adapted flow is
a symmetry. The radiation quadratic remains even for axial incidence;
neither its sign nor its vanishing is supplied by the local estimate (K2).

Let Gamma_2^s be the second original wall piece bounding Omega_s. The
complete own-exterior Killing balance and the local identity in (K2) give

    T_K(R)=T_K(s)+W_K,rest,
    W_K,rest=int_(Gamma_2 setminus Gamma_2^s)
                                 (K_vec.nu_2)|q_2|^2,
    |-I_K-W_K,rest| <= M s P_s.                            (K5)

The complete first-wall balance is simultaneously
T_K(R)=int_Gamma_1(K_vec.nu_1)|q_1|^2; its local first-wall portion is zero.
Both ORIGINAL walls and the full original source are thus explicit.
Equation (K5) is the exact interface left by the local correlated
restriction. No estimate or sign for W_K,rest, or incompatibility of the
complete expression (K4) with that interval, is proved. Dropping W_K,rest
would be an unjustified global-wall replacement. This second consumer
avoids the growing virial background but has a different unpaid complete
wall/source term. It is not declared impossible, and no axial cancellation
of the radiation quadratic is assumed.

## 7. Actual leading-jet test: shrinking the collar does not close the gap

This check uses the leading jet of the SAME actual analytic germ; it
neither selects a new seed nor assumes that a formal seed is realizable.
Let q be its least nonzero transverse order. Multiplication by the
accepted conjugating factor and the map F, tangent to the identity,
preserve that order. The lowest-order PDE makes this homogeneous term
meridian harmonic. Its zero trace on the straightened first ray removes
the cosine harmonic, and the second tangent ray requires sin(q alpha)=0.
Consequently q is a positive multiple of 3 and

    U(theta,rho,phi)=rho^q A(theta)sin(q phi)+O(rho^(q+1)),

where A is a smooth nonzero periodic coefficient of this actual field.
The signs of the ray and an overall scalar are included in A. Let ell_0
be the limiting opening, alpha or pi-alpha, and let
||A||^2=integral_Theta |A(theta)|^2 dtheta. Direct integration of this fixed
jet gives

    E_s:=integral_Omega_s |grad U|^2
      =R_c (q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    C(s)=a_sigma R_c (q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    P_s=[3|D|R_c q^2/(2q+3)]||A||^2
                                  s^(2q+3)+O(s^(2q+4)).      (10)

Indeed the leading meridian gradient has squared norm
q^2 rho^(2q-2)|A|^2; the leading cap radial/tangential stress difference
integrates cos(2q phi) to zero between adjacent nodal rays. The remaining
a_sigma term integrates sin^2(q phi) to ell_0/2. On wall 2 the leading
normal derivative has magnitude q rho^(q-1)|A|, while
-V.n_2=3|D|rho^4+O(rho^5) and dS_2=R_c(1+O(rho))d rho dtheta.
These observations give every coefficient in (10).

In particular,

    P_s/E_s=[6|D|q/((2q+3)ell_0)]s^3+O(s^4),
    C(s)/E_s -> a_sigma>0.                                 (11)

The coercive estimate has a strictly positive leading cap-energy term,
while its wall-pressure information first enters three radial orders
later. Thus neither sending s to zero nor merely tightening the inner-cap
limit turns (5) into field vanishing. The strict angular slope is retained
in the entrance but supplies no additional inequality in this proof.
Using it to remove the leading energy or control the complete defect in
(9) is an unpaid further step, not an inferred consequence of (10).

All estimates use the same actual field. In particular E_s>0: if its
nonnegative integrand were identically zero, U would be constant on
the connected open sector, its two zero wall values would make that
constant zero, and the nonzero analytic germ supplied by fact
24e75b775030b033 would vanish on an open subset, a contradiction.
The real-analytic identity assertion follows directly by overlapping
convergent Taylor neighborhoods. No equality of physical restrictions
outside E is used in this argument. The source and remaining-wall
terms in (8), (9), (K4), and (K5) are retained exactly. The computed
negative far bulk concerns the stated inward-dilation extension only;
it is not a universal obstruction to different source consumers.

## intuition
The exact first-wall conformal radial multiplier has positive full-gradient bulk after angular Dirichlet absorption and a negative second-wall flux of order rho^4. The same pressure bounds the genuine rotational cap flux. Full original-source and remaining-wall terms delimit the actual local scope.
