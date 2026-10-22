started_at_utc: 2026-10-12T15:47:57.685427+00:00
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
session id: 01a130cc-9f08-76a1-860f-e14c48932b8e
--------
user
Run_id: 20261012T154757Z_18df7faedb1d. Statement: # Actual-sector cap-to-wall stress and correlated rotational restriction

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json.
codex
I’ll use the required verification skills to check the proof in order, inspect the cited predecessor, and write the verdict to the specified JSON file.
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
/bin/bash -lc 'cat ../fact_graph/facts/24e75b775030b033.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 24e75b775030b033
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [c3b12ad171482057, 652aba28e912217b, acf7acdfa8c9fb8b]
glossary_introduces: {}
external_refs: [{"key": "CDN2010", "authors": ["Martin Costabel", "Monique Dauge", "Serge Nicaise"], "title": "Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains", "year": 2010, "cited_for": "Homogeneous Dirichlet analytic boundary estimate on bounded nested local domains: for an analytic elliptic second-order operator with admissible covering Dirichlet trace, any H2 solution of Lu=0 with zero trace on the analytic boundary portion satisfies |u|_(H^s(Omega_1)) <= s! A^(s+1)||u||_(H^1(Omega_2)), s>=2, with A independent of u and s. Section 1.1.b identifies these factorial bounds with convergent Taylor extension; admissibility 2.2.20, ellipticity/covering 2.2.31 and local proof section 2.6 are checked. Empty-boundary localization also supplies the interior analyticity used for continuation.", "grounding": "Exact-title search_arxiv_theorems query saved in MATLAS_CDN_SEARCH.json returned unrelated results. This non-arXiv primary source is grounded in the actual author PDF and HAL identifier, with source bytes and actual reading ledger saved; no arXiv match is claimed.", "paper_id": "hal-00453934", "source_sha256": "768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c", "theorem_id": "Theorem 2.7.1(i)", "url": "https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf", "version": "February 2010 preliminary electronic-book version"}]
---

## statement
# Actual analytic entrance and the single-field short-arc obstruction

Fix real numbers k>0, R>0 and kappa=1/R, a point o in R^3, and an
orthonormal frame (e_x,e_y,a_axis). Let T=R/(2pi Z), with Lebesgue
measure dtheta and its ordinary complex L2 norm. Use the circle chart

    Phi(theta,X,Y)=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a_axis

on a sufficiently small tube with R-X>0. Put z=X+iY and w=X-iY;
their complexifications are independent variables. Let alpha belong to
{pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha)=sqrt(3)/2,
v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and let w_i be the positive
pi/2 rotation of v_i. Fix a_1,a_2 in R, epsilon in R\{0}, and r in
{1,2,...}. The two EXACT sheets in this chart, including their specified
one-sided material/fluid germs, are

    (X,Y)=t v_1+a_1 t^4 w_1,
    (X,Y)=t v_2+(a_2 t^4+epsilon cos(r theta)t^5)w_2.

These are exact equations, with no further unspecified wall terms.
Put g(theta)=epsilon cos(r theta), D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0 and

    mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
    L=kappa^2(partial_theta^2+1/4).

Assume there is an EXISTING integer n in {3,6,9,...} with mu(n) a
positive integer, and a real delta>0 such that

    mu'(x)>=r/3+delta for every real x>=n.

All solutions considered in the analytic domain below have their actual
transverse Taylor coefficients zero in degrees less than n. This is a
hypothesis on the whole field, not a deletion of its lower degrees.
Define the set of existing origins

    A_n={q>=n:q in {3,6,9,...}, mu(q) is a positive integer}.

No infinitude of A_n is assumed. For d>=1 define
H_d=(z^d-w^d)/(2i), C_d=(z^d+w^d)/2. For a physical-coordinate
Helmholtz field U put V=(1-kappa X)^(1/2)U, using the branch equal
to one at X=0. Its full equation is

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0.              (1)

Define the exact first-wall coordinate maps and inverse germs by

    Phi_+(xi)=xi+i a_1 xi^4, Phi_-(ups)=ups-i a_1 ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).

For a formal series F define the coefficientwise integration operator

    Rop F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t).

For one-axis data h(theta,xi) vanishing at xi=0 define the FULL
first-wall reconstruction

    S h=sum_(j>=0)[-Rop(Acal+Bcal L)]^j
                          [h(theta,xi)-h(theta,ups)].          (2)

Here every theta derivative acts before any wall substitution. The
series is initially coefficientwise; the analytic bounds below give
its convergent meaning. Its exact second-wall arguments are

    xi_2(theta,t)=Psi_+(exp(i alpha)(t+i a_2 t^4+i g(theta)t^5)),
    ups_2(theta,t)=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g(theta)t^5)),
    Bwall h=(S h)(theta,xi_2(theta,t),ups_2(theta,t)).             (3)

Equivalently, put beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
Cwall h=h(theta,beta_wall(theta,xi)),
Jwall h=[Rop(Acal+Bcal L)S h](theta,xi,beta_wall(theta,xi)), and
Eop=I-Cwall-Jwall, where I is the identity operator. Then Eop h=0
means exactly Bwall h=0 on smaller analytic domains.

For R_0,tau>0 let X_(R_0,tau) be the complex Banach space of series

    h=sum_(p>=n,ell in Z) h_(p,ell) xi^p exp(i ell theta),
    h_(p,ell)=0 if |ell|>mu(p),
    ||h||_(R_0,tau)=sum |h_(p,ell)|R_0^p exp(tau|ell|)<infinity.

The same weighted coefficient norm for a series in two transverse
variables uses the sum of their exponents. Choose rho>0 such that

    3rho<=R_0, |a_1|rho^3<1/4,
    kappa(4rho+|a_1|(4rho)^4)<1.

Define

    J_rho=(1+4|a_1|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a_1|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2),
    tau'=tau-Sigma_rho>0.

Choose s>0 satisfying

    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a_1|rho^4.

Let Y_(s,tau') be the FULL residual coefficient space of series
sum_(d>=0,ell in Z) b_(d,ell)t^d exp(i ell theta) with norm
sum |b_(d,ell)|s^d exp(tau'|ell|). No degree class or Fourier
frequency is removed. Define

    K=K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')),
    U_h(theta,X,Y)=(1-kappa X)^(-1/2)
                    (S h)(theta,Psi_+(X+iY),Psi_-(X-iY)).       (4)

Choose a connected small real meridian neighborhood N of (0,0) on
which (4) is jointly analytic with a positive angular strip, and a
nonempty open set V_0 subset N such that its product with ALL theta
lies in the specified common-fluid sector of the two original sheet
germs. In a physical application this sector must belong to the
unbounded common exterior component and no other original wall may
enter the collar. For B=(X,Y) in V_0 put T_B h=U_h(.,X,Y), and set

    M_h=closure_span^(L2(T)){T_B h:B in V_0},
    M=closure_span^(L2(T)){T_B h:B in V_0,h in K}.

All spans and scalar coefficients are complex.

The following is one integrated local theorem.

**Analytic domain and actual entrance.** Bwall is bounded with
||Bwall h||_(s,tau')<=C_rho||h||_(R_0,tau), and K is closed.
Equation (2) reconstructs the full analytic solution of the transformed
PDE with its first zero wall and first-axis value h; it also determines
the other pure axis and all mixed coefficients. Formula (4) identifies
K exactly with the analytic solutions in this input domain of the
full original equation (1) and both exact zero walls. Conversely every
analytic two-wall germ satisfying actual vanishing below n belongs to
some such K after positive radius and strip losses. This is a union
of analytic domains, not a common convergence claim for arbitrary
formal seed arrays.

Here is the physical entrance to that germ statement. Fix the original
arbitrary incident direction d_inc in S^2, and coefficient-one plane
p_inc(x)=exp(ik d_inc dot x). Suppose D_1,D_2 are nonempty bounded
open sets in R^3 with complete one-sided embedded C-infinity boundaries
Gamma_1,Gamma_2 and connected own exteriors
G_j=R^3\closure(D_j). They may in particular be CB obstacles, meaning
that each material is path connected and each complete boundary is
connected. Let U_j=p_inc+s_j be their actual sound-soft fields:
(Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j, and s_j is outgoing.
Use the full complex far fields in the convention
s_j(varrho omega)=exp(ik varrho)F_j(omega)/(4pi varrho)+O(varrho^(-2))
as varrho tends to infinity, omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2.
Assume the complete complex far fields agree, and let U_1=U_2 on E
denote their common restriction. Suppose the circle Phi(T,0,0) is contained
in Gamma_1 intersect Gamma_2 intersect boundary(E), the local original
walls are exactly those printed above with their actual sides, and
the stated common-sector/no-other-wall condition holds. Finally suppose
the actual one-sided transverse jet of the conjugated field vanishes
below the printed n; n and the geometry must satisfy the same strict
slope assumptions, without altering that field.

Then U_1 and U_2 have a common nonzero analytic germ along the entire
circle, solving the PDE and both exact zero walls. Its first-axis
data belongs to one of the K just defined on sufficiently small
positive domains. This entrance uses analytic Dirichlet regularity
at each original analytic own-wall portion, not interior analyticity
alone. It asserts no analytic boundary for a general smooth CB pair
and no extension as a physical field inside material.

**Single-field finite-sum obstruction.** For EVERY admissible fixed
analytic domain above, EVERY such V_0, EVERY ONE fixed nonzero h in K,
EVERY angular arc I_arc with

    0<|I_arc|<=1/(100 exp(1)r),

and EVERY real C>=0, there are an integer J>=1, points B_1,...,B_J
in V_0 and complex scalars z_1,...,z_J such that

    F=sum_(j=1)^J z_j T_(B_j)h,
    ||F||_(L2(T))>C||F||_(L2(I_arc)).                            (5)

Thus restriction is not bounded below on M_h, already for the
meridian trace span of the SAME actual field. In particular, if
K is nonzero, no constant C_(I_arc) can give

    ||sum_(j=1)^J T_(B_j)h_j||_(L2(T))
       <=C_(I_arc)||sum_(j=1)^J T_(B_j)h_j||_(L2(I_arc))         (6)

for ALL J, ALL h_j in this same K and ALL B_j in V_0, independently
of their number and coefficients. In (5) all h_j=z_j h are scalar
multiples of one unchanged h.

The proof retains both signed seed coordinates at every existing
q in A_n, every independent later kernel, both intervening nonresonant
degree equations and the complete PDE and wall source before its
degree/frequency extraction. It uses only finite absolute-frequency
projections of actual Taylor coefficients in M_h; their meridian
fields are not asserted to satisfy the nonrotating second wall.
No reflected physical field, independently realizable analytic seed,
or convergence of an individual normalized formal column is required.

This is an obstruction to the stated unrestricted common-trace-space
short-arc consumer, not to every possible relation retaining correlated
physical state. It proves neither K=0 nor K nonzero, no canonical
column divergence, and no original-plane-wave contradiction or general
N/X/CB/SC uniqueness theorem. For any other proposed physical consumer
the original source remains the complete identity, on an enclosing
sphere of radius R_ext about o,

    (partial_(R_ext)-Lambda_out)U
        =(partial_(R_ext)-Lambda_out)p_inc,                    (7)

where Lambda_out is the exterior outgoing Helmholtz Dirichlet-to-Neumann
map on that sphere. Here U=p_inc+s is the actual total field outside
both obstacles, so (7) retains the whole outgoing response s. Axial
incidence d_inc parallel to a_axis is included: no nonaxial assumption,
zero rotational mean, or source separation is supplied by (5).

Native predecessors used: c3b12ad171482057, 652aba28e912217b,
acf7acdfa8c9fb8b. The external boundary input is the precise
homogeneous Dirichlet specialization of Costabel--Dauge--Nicaise,
2010, Theorem 2.7.1(i), stated and checked in the proof.

## proof
# Proof of actual analytic entrance and the single-field short-arc obstruction

This is one self-contained proof with native predecessors
c3b12ad171482057, 652aba28e912217b and acf7acdfa8c9fb8b. Its only
external regularity input is CDN2010, specified completely in section 2.
All edge, arithmetic, coefficient-span and concentration calculations below
are internal steps of this integrated argument. Notation in this proof
uses a_axis for the unit axial vector, a=a_1 for the scalar first-wall
coefficient, and Rop for the integration operator; these are distinct
from the circle radius R. The incident direction is d_inc; a subscript d
on V or H always denotes transverse degree.

## 1. Fixed physical and analytic scope

Fix the original k>0 and d_inc in S^2 and p_inc(x)=exp(ik d_inc.x), with coefficient one.
If this local model occurs at a physical matching pair, retain both original
obstacles, their complete own connected exteriors G_j, the actual fields
U_j=p_inc+s_j, every original wall and the outgoing condition on s_j only.
Equality of the complete far fields supplies equality of the actual fields
on the unbounded common component E;
the entire designated local common sector must belong to E. No other wall may
enter the small collar. No equality is asserted on a hidden component.

For completeness, the common-field implication uses no extra measurements.
Outside a sphere containing both obstacles put w_sc=s_1-s_2. It is outgoing
and, since its full far field is zero, w_sc=O(varrho^(-2)). For every
spherical harmonic Y_(ell,m), its radial coefficient
a_(ell,m)(varrho)=integral_(S^2)w_sc(o+varrho omega)
conjugate(Y_(ell,m)(omega))domega solves

    a''+2a'/varrho+[k^2-ell(ell+1)/varrho^2]a=0.

The outgoing condition selects a constant multiple of h_ell^(1)(k varrho),
where the spherical outgoing Hankel solution has asymptotic
(-i)^(ell+1)exp(ik varrho)/(k varrho)+O(varrho^(-2)); this follows also
by substituting exp(ik varrho)/varrho times a degree-ell polynomial in
1/varrho into this scalar ODE. The incoming solution violates the
Sommerfeld condition unless its coefficient is zero. The O(varrho^(-2))
bound forces the remaining outgoing coefficient to vanish for every
(ell,m). Completeness of spherical harmonics gives w_sc=0 outside the
sphere. Real-analytic continuation for the homogeneous Helmholtz equation
then gives w_sc=0 on connected E. The interior analytic estimate needed
for this continuation is the empty-boundary localization of (2.1) below.

The circle chart is

    Phi(theta,X,Y)=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a_axis,
    kappa=1/R, z=X+iY, w=X-iY.

The two exact local sheets, with their actual one-sided fluid/material germs,
are t v_i+f_i(theta,t) w_i, where v_1=(1,0), v_2=(cos alpha,sin alpha),
w_i is v_i rotated by pi/2, alpha is pi/3 or 2pi/3, and

    f_1=a_1 t^4,
    f_2=a_2 t^4+g(theta)t^5,
    g(theta)=epsilon cos(r theta), epsilon != 0, r a positive integer.

Put eta=cos(3alpha), zeta=sin(alpha), D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0, and mu(x)=sqrt(1/4+b(x+1)(x+2)).
Fix an existing n in 3N with mu(n) a positive integer and a delta>0 such
that mu'(x)>=r/3+delta for all x>=n. The exact domain below requires all
transverse coefficients below n to be zero. This requirement is not obtained
by throwing away a lower part of a physical field. A physical field enters
this particular domain only if its actual jet satisfies it. One may choose
its actual first degree as n only if that degree meets the printed slope
hypothesis. No new root, geometry, radius, incident wave or independent
physical source is chosen to force those hypotheses.

Write T=R/(2pi Z), use its ordinary Lebesgue L2 norm, and define

    A_n={q in {3,6,9,...}:q>=n and mu(q) is a positive integer},
    H_d=(z^d-w^d)/(2i), C_d=(z^d+w^d)/2, d>=1.

The letter q below is always an EXISTING origin degree in this set, never
a newly chosen physical parameter or source. All vector spaces are complex.

The conjugated field V=(1-kappa X)^(1/2)U satisfies

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    L=kappa^2(partial_theta^2+1/4).

This is the original Helmholtz equation in the chart, with an invertible
theta-independent multiplier. All coefficients and both entire walls remain.

## 2. The boundary entrance and its audited external input

The actual walls printed in section1 are real analytic, unlike the arbitrary
smooth walls of the main problem. Consequently an analytic elliptic Dirichlet
boundary regularity theorem is applicable locally to each U_j at its OWN
wall. Interior fluid analyticity alone is not this argument.

The primary carrying external source, with citation key CDN2010, is
Martin Costabel, Monique Dauge and Serge Nicaise,
*Corner Singularities and Analytic Regularity for Linear Elliptic Systems,
Part I: Smooth domains*, February2010, HAL hal-00453934, Theorem2.7.1(i),
including its complete proof and the local nested-estimate proof in §2.6.
Primary PDF: https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf
The exact specialization used is this: let an analytic second-order elliptic
operator with Dirichlet trace act on a domain having an analytic boundary
portion Gamma. On bounded nested local domains Omega_i=U_i intersect Omega,
with closure(U_1) compactly contained in U_2 and their actual boundary
portion contained in Gamma, any H2 solution of Lu=0 with zero trace on
Gamma satisfies, for every integer s>=2,

    |u|_(H^s(Omega_1)) <= s! A^(s+1) ||u||_(H^1(Omega_2)).       (2.1)

A depends on the fixed operator and nested domains, not on u or s. The
source's analytic class, defined in §1.1.b through factorial Sobolev bounds,
gives analytic continuation across that boundary portion. Its general
theorem also permits analytic interior and boundary forcing; only the
homogeneous Dirichlet specialization just stated is used here.

For the current scalar operator -Delta-k^2 (or its two real components),
the principal symbol is |xi|^2, respectively |xi|^2 times the identity.
In orthonormal tangent and inward normal coordinates at the boundary point,
its decaying principal normal mode is C exp(-|xi'|t); Dirichlet trace
takes it bijectively to C and hence covers the operator in
Definition2.2.31. Dirichlet trace is an admissible boundary operator in
Notation2.2.20, with the order-zero projector equal to the identity and
no order-one boundary component. The
analytic flattening and its inverse preserve these properties. Thus every
hypothesis of (2.1) holds in the actual own-fluid collar; artificial boundary
pieces need carry no boundary condition. The standard actual smooth
sound-soft solution is in H2 there. This also shows that the extension
radius can be fixed by the local geometry and operator; the field enters
only its norm constant. No uniform radius for arbitrary unbounded formal
seed arrays follows.

Here is the rest of the entrance argument using (2.1).
At every point of the circle each U_j has an analytic extension to a real
neighborhood. The Helmholtz equation continues there because its analytic
left side vanishes in the original own-fluid open subset. The two extensions
agree on the true common-sector open subset, so their analytic germs agree.
Each extension therefore has both exact zero wall traces locally. Extensions
at neighboring circle points glue: they agree on their common own-fluid
open sets, then on the connected overlap after shrinking the charts. A finite
cover of the compact circle gives a single real-analytic germ along the whole
circle. Complexifying and shrinking gives a positive angular strip and a
positive polydisc in independent z,w on which V is holomorphic.

Cauchy estimates on a strictly smaller strip/polydisc give an absolutely
summable Taylor/Fourier norm. The actual Taylor coefficients satisfy the full
PDE/wall recurrence. Fact c3b12ad171482057 therefore gives the band
|ell|<=mu(p) in degree p, provided the actual h_<n=0 condition above holds.
No individual formal canonical column was declared convergent, subtracted as
an analytic field or independently realized. The analytic extension used in
this argument is a mathematical germ; it is not a physical value in material.

The physical entrance uses this actual common restriction on E, not
equality on any hidden component. Its germ is nonzero. Otherwise
U_1 is zero on a nonempty own-fluid open set and hence on the connected
G_1 by real-analytic continuation for Helmholtz. This would give
s_1=-p_inc on G_1, incompatible with the outgoing far-field decay
s_1=O(|x|^(-1)) and |p_inc(x)|=1 for real x. Interior analyticity follows
from the same estimate (2.1) localized in G_1 with empty actual boundary
portion; its boundary assumptions are then vacuous. It is not being
substituted for the own-wall entrance estimate.

## 3. Exact analytic domain, full S, and restored physical trace

Use fact 652aba28e912217b. Write a=a_1 and define

    Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups)).

The complete coefficient functions are

    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2),
    Rop F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t),
    S h=sum_(j>=0)[-Rop(Acal+Bcal L)]^j[h(theta,xi)-h(theta,ups)].

The exact second wall is

    xi_2=Psi_+(exp(i alpha)(t+i a_2 t^4+i g t^5)),
    ups_2=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g t^5)),
    beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
    Cwall h=h(theta,beta_wall),
    Jwall h=[Rop(Acal+Bcal L)S h](theta,xi,beta_wall),
    Eop=I-Cwall-Jwall.

Every angular derivative acts BEFORE evaluation. In particular Jwall retains
the derivatives of the full input and all cosine convolutions. The convenient
equivalent residual is Bwall h=(S h)(theta,xi_2,ups_2): Eop h=0 iff
Bwall h=0, via analytic invertible reparametrization of this same wall.

For positive R_0,tau set

    X_(R_0,tau)={h=sum_(p>=n,ell) h_(p,ell) xi^p exp(i ell theta):
      h_(p,ell)=0 for |ell|>mu(p),
      sum |h_(p,ell)| R_0^p exp(tau|ell|)<infinity}.

This is a closed subspace of the weighted coefficient l1 space. Choose rho>0
with 3rho<=R_0 and the smallness conditions of fact 652aba28e912217b. In its notation
these constants are

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2),

with kappa(4rho+|a|(4rho)^4)<1, Sigma_rho<tau and
tau'=tau-Sigma_rho>0. Choose s>0 satisfying

    |a|rho^3<1/4,
    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4.

Then Bwall maps X_(R_0,tau) boundedly into Y_(s,tau'), the FULL
Taylor/Fourier l1 residual space in t, with norm sum |b_(d,ell)|s^d
exp(tau'|ell|), and operator norm at most C_rho. No degree
character, bottom equation, later delay or Fourier component is projected
out of Y. Define the exact closed analytic kernel

    K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')).

It consists exactly of the first-axis data in this space whose complete S
reconstruction has both zero walls and the full PDE on smaller domains.
Conversely every analytic two-wall germ belongs to some such kernel after
fixed losses, if its actual lower-degree and slope conditions hold. The
germ statement is the union over positive choices of radii and strips; it
does NOT assign all germs one unproved common convergence radius.

Here is the bandwidth check for this converse. By the complete formal
classification in c3b12ad171482057, equivalently the bandwidth assertion
and analytic pure-data interface in acf7acdfa8c9fb8b, every original
degree-p coefficient has |ell|<=mu(p). Composition by Phi_+,Phi_-
raises degrees and changes no angular frequency. Thus degree d on the
first axis receives only degrees p<=d, so monotonicity of mu gives
|ell|<=mu(d). It preserves actual vanishing below n. Cauchy estimates
on smaller domains give a finite first-axis coefficient norm. Choosing
rho sufficiently small then makes Sigma_rho<tau and all printed
smallness conditions hold, after which a positive s exists. Uniqueness
of the full first-wall reconstruction in 652aba28e912217b identifies
this reconstructed field with the given actual germ.

The physical-coordinate formula, for z=X+iY,w=X-iY, is

    U_h(theta,X,Y)=(1-kappa X)^(-1/2)
                  (S h)(theta,Psi_+(z),Psi_-(w)).                 (3.1)

The theta in (3.1) is the original physical angular variable. No angular
coordinate change is used in this proof.

Choose a nonempty meridian open set V_0 inside the reconstruction domain
whose full theta product is actual common fluid, using the fixed exposed
sector and no-other-wall hypotheses. The trace is T_B h=U_h(.,B), B=(X,Y)
in V_0. All h in the chosen K are locally analytic Helmholtz solutions;
only the h supplied by section2 is claimed to be the original physical field.
The entire actual field is used, including every independent later formal
kernel coefficient and both signs. Formal Schur inverses need not be bounded
on X, and their boundedness is not used to define K.

No physical source has been removed by this definition. The present proof
uses the whole original PDE and wall recurrence, printed in section 7,
before excluding any term by degree and frequency. The input is the actual
whole homogeneous two-wall solution; no inherited lower coefficient is
reset. No character Schur inverse, right-row reduction or logarithmic change
is used. Both nonresonant characters appear explicitly in (7.1)-(7.2).

## 4. The span of physical traces retains all actual coefficient functions

For this fixed domain put

    M=closure_span^(L2(T)){T_B h:B in V_0,h in K_(R_0,tau)}.

This definition proves no observability property. It does, however, allow
one to test actual coefficient functions without independently realizing a
formal seed. If psi in M-perp, then

    (X,Y) -> integral_T U_h(theta,X,Y) conjugate(psi(theta)) dtheta

is real analytic on the connected small meridian neighborhood: joint
holomorphy and a uniform smaller strip justify the integral and all local
power series. It vanishes on V_0 and therefore throughout that neighborhood.
Every transverse Taylor coefficient of U_h is thus in M. The converse follows
by norm convergence of the Taylor series at every B in the smaller domain.

The same closed coefficient span results if U_h is replaced by V_h or W_h.
Multiplication by (1-kappa X)^(+/-1/2) and the two inverse transverse
substitutions are theta-independent, invertible and triangular in degree.
At each degree their coefficient maps are finite scalar linear combinations.
Thus every coefficient function of V_h and W_h belongs to M. This argument
uses the existing actual h, not analytic convergence of its formal seed
decomposition.

The same argument works with any ONE fixed h: if
M_h=closure_span{T_B h:B in V_0}, then M_h contains every transverse
coefficient of that field U_h and V_h. It uses no reflected field or
independent variation of a seed. We will prove the stronger failure of
the restriction lower bound already on M_h for every nonzero h.

## 5. An unavoidable actual sideband outside the old sparse resonance set

Let h be ANY nonzero element of the exact analytic kernel, and let q>=n be
the first nonzero degree of V_h. Fact c3b12ad171482057 gives q in A_n and

    V_q=F(theta) H_q(X,Y),
    F=c_+ exp(i m theta)+c_- exp(-i m theta), m=mu(q),
    H_j=(z^j-w^j)/(2i),

where at least one c_sigma is nonzero. All degrees below q vanish. From
the same complete recurrence, V_(q+1)=0 and V_(q+2) has only the carrier
frequencies +/-m. The coefficients of the PDE are theta-independent.

For nu=sigma(m+r) with c_sigma !=0, inspect the coefficient at degree q+4.
The PDE right side there uses only degrees at most q+2, so its nu component
is zero. On wall1 the nu coefficient is zero: its sole possible leading
displacement cost is3, and V_(q+1)=0. On wall2 the only shifted contribution
at nu is the fifth-wall displacement of V_q:

    [exp(i nu theta)] [t^(q+4)] V_q(t v_2+f_2 w_2)
        =q cos(q alpha) (epsilon/2)c_sigma.

Repeated displacements cost at least6; a quartic displacement of
V_(q+1) vanishes. Neither V_(q+3) nor any later free kernel enters this
degree's PDE or wall source. Hence the exact homogeneous coefficient is

    [exp(i nu theta)] V_(q+4)
      =-q cos(q alpha)/(sin((q+4)alpha))
           (epsilon/2)c_sigma H_(q+4)
      =-q epsilon c_sigma/(2 eta zeta) H_(q+4) !=0.       (5.1)

There is no collision between the two signs in (5.1). Indeed the slope
condition at infinity gives sqrt(b)>=r/3+delta, and
m>=sqrt(b)*sqrt((q+1)(q+2))>r since q>=3. Thus the shifted carriers
sigma(m+r) are distinct from all other one-step shifts and carriers.

In particular the ACTUAL analytic Fourier-mode function at nu is nonzero
on some open part of V_0; otherwise analytic meridian continuation would
make (5.1) zero. The physical multiplier is invertible and theta-independent,
so the same is true for the physical U_h.

Define the old rotation-invariant resonance spectrum, with all positive
multiple-of-three degrees retained, by

    S_b={ell in Z:ell^2=1/4+b(j+1)(j+2), j in3N}.

Here H_(S_b) denotes the closed complex span in L2(T) of
exp(i ell theta) for ell in S_b.

Strict slope gives mu(q)<m+r<mu(q+3). There is no admissible multiple-of-
three degree between q and q+3. Monotonicity therefore gives nu notin S_b.
Consequently any nonzero actual kernel defeats the proposed relation
M subset H_(S_b), not merely a relation asserted for independent formal
columns. This is a limited but actual nonrotation obstruction.

The projected nu-mode is NOT a new two-wall kernel element. Its first degree
is either q+3 or q+4: earlier coefficients have only the carriers. If it is
q+3, its frequency has magnitude strictly below mu(q+3), contradicting the
first-resonance condition required for a nonzero two-wall field at that
degree. If it is q+4, the degree is not divisible by3, contradicting the
leading two-ray wall condition. Fourier projection still solves the PDE
and first wall, but it does not solve the nonrotating second wall.

The corresponding assertion for an absolute-frequency projection retains
both +/-nu and reaches the same conclusion. Membership of this block in
a common trace space does not authorize treating its meridian field as a
solution of the original two-wall boundary problem.

## 6. The required physical consumer and the limit of a single sideband

Equation(5.1) adds one compulsory sideband from the actual lowest degree.
It does not prove an arithmetic progression, arbitrarily long frequency
blocks, positive spectral density, failure of a finite-sum short-arc bound,
or nontriviality of K. In particular a finite enlargement of a sparse
spectrum can still have a short-arc estimate. A later free origin cannot be
set independently in the analytic category without additional proof.

An angular-Laplacian coefficient-span argument can put each absolute-frequency
block into M without putting its reconstructed meridian field into K, as
section5 demonstrates. The first-resonance classification of a two-wall
solution cannot be reapplied to these projected meridian fields. An all-order
actual block statement is needed. Sections7–10 prove such a statement and refute the
required lower bound, with no formal-column realization assumption.

For the intended safe-box consumer one still needs, for every suitable arc I,

    ||sum_(j=1)^J T_(B_j)h_j||_(L2(T))
       <=C_I ||sum_(j=1)^J T_(B_j)h_j||_(L2(I)),          (6.1)

uniformly in J, all h_j in the exact kernel and all allowed B_j, followed by
analytic-on-I implies globally analytic representative in M. Closedness of
K or of M alone proves neither assertion. An adequate alternative finite
physical-state/DtN consumer has not been produced here.

Even in a setting where (6.1) and analytic recovery hold, a proposed
propagated physical relation must separate
the complete inhomogeneous original Cauchy data. On an enclosing sphere

    (partial_(R_ext)-Lambda_out)U
        =(partial_(R_ext)-Lambda_out)p_inc.

Here R_ext is the radius of a sphere centered at o enclosing both obstacles,
and Lambda_out is its exterior outgoing Helmholtz Dirichlet-to-Neumann
map. This identity follows from U=p_inc+s and
partial_(R_ext)s=Lambda_out(s|sphere); the total field U is not assumed
outgoing. No response term may be discarded. The identity also holds for
axial incidence d_inc parallel to a_axis. A proper M, or the sideband
calculation alone, supplies no propagated zero rotational mean or other
complete source separation. No uniqueness conclusion is drawn.

## 7. New all-order outer-edge recurrence

This section is an internal calculation in the present integrated proof. Write
gamma=epsilon/2, and write Q=X^2+Y^2 to avoid confusing the transverse
quadratic polynomial with the fixed angular integer r.

Start with the COMPLETE recurrence of c3b12ad171482057. Set V_d=0
for d<n, and define the mixed-monomial inverse on degree-d-2 data by

    I_d(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)].

For d>=n let

    P_d=I_d[-k^2 V_(d-2)
            -sum_(h=0)^(d-n-2)(h+1)kappa^h X^h L V_(d-2-h)],
    b_(i,d)=-[t^d]sum_(e<d)V_e(theta,t v_i+f_i(theta,t)w_i),
    c_d=b_(1,d)-P_d(v_1).

An empty sum is zero. If sin(d alpha)!=0 the entire coefficient is

    V_d=P_d+c_d C_d
          +[b_(2,d)-P_d(v_2)-c_d cos(d alpha)]H_d/sin(d alpha).

If d is a positive multiple of three, its entire compatibility is

    b_(2,d)-cos(d alpha)b_(1,d)-P_d(v_2)
                                    +cos(d alpha)P_d(v_1)=0,
    V_d=P_d+c_d C_d+A_d H_d.

The periodic function A_d is fixed by the next resonant compatibility,
with its true periodic kernel retained when present. These finite formulas
keep every previous coefficient, every repeated wall displacement, every
potential coefficient and every angular convolution before the extraction
below. The normalized origin columns are used only as FORMAL coefficient
devices within this exact recurrence.

Fix ANY existing formal origin q in A_n and its positive carrier m=mu(q).
Use the accepted normalized complete formal column of fact c3b12ad171482057, but do
not assume it converges. For j>=0 put

    p_j=q+3j, nu_j=m+jr,
    tau_j=k^2+kappa^2(1/4-nu_j^2),
    t_j=kappa^2(mu(p_j)^2-nu_j^2).

Let u_j be the scalar coefficient of H_(p_j) at angular frequency nu_j
in degree p_j. Thus u_0=1; define u_j=0 for j<0. The cone separation gives
t_j>0 for j>=1. We will derive a recurrence retaining the full PDE and
wall equation, with no analytic inverse or angular zero-mode division.

For compactness write p=p_j. At the outer edge the three degrees have
exactly the following forms:

    [e^(i nu_j theta)] V_p       = u_j H_p,
    [e^(i nu_j theta)] V_(p+1)   = B_j H_(p+1),
    [e^(i nu_j theta)] V_(p+2)   = -tau_j u_j Q H_p/[4(p+1)]
                                  +C_j H_(p+2),                (7.1)

where

    B_j=-eta (p-3) gamma u_(j-1)/zeta,
    C_j=(p-2)(p-6) gamma^2 u_(j-2)/(2 zeta^2).           (7.2)

Proof of completeness of this extraction: the frequency bound in fact c3b12ad171482057
at degree d is at most m+r floor((d-q)/3). At resonant degree p all
nonharmonic and first-wall cosine terms come from lower degrees and have
offset at most j-1; this is also explicitly proved in that fact, proof§3.
Therefore only the harmonic amplitude can occur at this edge. At degree
p+1 its PDE source uses degrees <=p-1, all having offset <=j-1. Its first
wall source is zero at this edge. The second-wall source is the one
quintic displacement of u_(j-1)H_(p-3). Using

    cos((p-3)alpha)=eta cos(p alpha),
    sin((p+1)alpha)=zeta cos(p alpha)

gives the first formula in (7.2). No theta-independent quartic displacement
can reach offset j at this degree.

At degree p+2 the only PDE source at this frequency is -tau_j u_j H_p.
The displayed mixed particular solution has zero values on both tangent
rays. A quintic displacement of B_(j-1)H_(p-2) supplies the wall source.
Two quintic displacements of u_(j-2)H_(p-6) have coefficient zero because
the second normal derivative of H_(p-6) on the second ray is
-(p-6)(p-7)sin((p-6)alpha)=0. There are no other possible edge terms.
The identities cos(2alpha)=-1/2, sin(2alpha)=-eta zeta give
C_j=-eta(p-2)gamma B_(j-1)/(2zeta), which is (7.2).

Now impose the FULL degree-p+3 second-wall compatibility. Set
sigma_p=cos(p alpha). The PDE particular solution at frequency nu_j is

    -tau_j B_j Q H_(p+1)/[4(p+2)]
    -kappa L_j u_j {Q H_(p+1)/[4(p+2)]
                    +Q^2 H_(p-1)/[8(p+1)]},
    L_j=kappa^2(1/4-nu_j^2).

The first-wall cosine amplitude is -a_1 p u_j. Together with the single
quartic contribution a_2 p sigma_p u_j on wall2, the terms involving u_j
sum to -K_p t_j u_j, where

    K_p=sigma_p kappa zeta p/[8(p+1)(p+2)].

All remaining linear-in-gamma terms, including the k^2 potential and the
angular derivative at the previous frequency, sum to

    eta sigma_p gamma(p-3)/4
      {tau_j/(p+2)-tau_(j-1)/(p-2)} u_(j-1).            (7.3)

For clarity, the three cubic-in-gamma wall contributions before cancellation
are exactly

    -eta sigma_p gamma^3
       (p-1)(p-5)(p-9)/(4 zeta^2) u_(j-3),
    +eta sigma_p gamma^3
       (p-5)(p-6)(p-9)/2 u_(j-3),
    -eta sigma_p gamma^3
       (p-9)(p-10)(p-11)/6 u_(j-3).                    (7.4)

They arise, respectively, from one quintic displacement of the harmonic
C_(j-1) term, two quintic displacements of B_(j-2), and three quintic
displacements of u_(j-3). The first normal derivative of Q vanishes on
a ray, so the mixed previous particular solution is already exactly in
(7.3). Since zeta^2=3/4, the bracket after factoring
eta sigma_p gamma^3(p-9)u_(j-3) in (7.4) is

    -(p-1)(p-5)/3+(p-5)(p-6)/2-(p-10)(p-11)/6=-5.     (7.5)

This finite polynomial identity is the crucial signed cancellation. It
leaves a NONZERO coefficient; it is not an unsigned path estimate.

To check that no wall words are absent, start at degree p_i+s, with
s in {0,1,2}, and offset i-h from the carrier, where h>=0 is an integer.
Use A quintic and B quartic displacements. If v of the A cosine factors
choose their negative frequency, the final offset condition is
i-h+A-2v=j. The degree condition is 3i+s+4A+3B=3j+3. Eliminating i gives

    3h+6v+s+A+3B=3.                                  (7.7)

For an actual displaced source A+B>=1, this forces h=v=0. Its possibilities
are (s,A,B)=(0,0,1),(2,1,0),(1,2,0),(0,3,0). These are precisely the
quartic term, (7.3), and (7.4). If A=B=0, one is evaluating the current
degree on the tangent ray, already retained in its full PDE particular
solution and harmonic terms. In particular its unknown H_(p+3) coefficient
at this frequency is retained but has zero value on BOTH tangent rays;
it cannot change this compatibility. Thus no interior cone contribution supplies
a missing displaced source. Replacing the right side of (7.7) by1 or2
also verifies the exhaustive source lists for (7.1)–(7.2). In the PDE only its constant potential at
degree p+1 and first curvature coefficient at degree p can reach this
edge. All higher exact potential coefficients fall strictly inside it.

Dividing the entire compatibility by K_p gives the exact recurrence

    t_j u_j = F_j u_(j-1)+G_j u_(j-3), j>=1,           (7.6)

    F_j=2 eta gamma(p-3)(p+1)/[kappa zeta p(p-2)]
          *{(p-2)tau_j-(p+2)tau_(j-1)},
    G_j=-40 eta gamma^3(p-9)(p+1)(p+2)/(kappa zeta p).

For j=1,2 the last term is absent under the zero-negative-index convention.
For j>=3, p-9=q+3(j-3)>0, so G_j !=0. The precise F_j may vanish and
its sign may change; no positivity of F_j or u_j is assumed.

There cannot be three consecutive zeros in (u_j)_(j>=0). If u_s=u_(s+1)
=u_(s+2)=0 for s>=1, use (7.6) at s+2>=3 to get u_(s-1)=0. Repeat
backward, contradicting u_0=1. A block starting at0 already contradicts
u_0=1. Thus among 0,...,J at least floor((J+1)/3) coefficients are nonzero.

## 8. Transfer of arbitrarily long edge packets to one ACTUAL convergent field

This is where actual and formal quantifiers must be kept distinct. Fix ANY
ONE nonzero h in K, with its ACTUAL complete seed coefficients c_(q,+),c_(q,-).
Call q occupied when this pair is nonzero. No symmetry of h is assumed and
neither signed coefficient is discarded. Since the PDE and both exact walls
are even in theta, reflection of the normalized positive FORMAL column is
the negative formal column by the cone uniqueness in fact c3b12ad171482057. Thus its
negative outer edge has the same scalar u_j in (7.6). This identifies formal
coefficients; it does not replace the physical field by a reflection.

If only finitely many q are occupied, choose the largest such q. For every
j>=0, at d=q+3j the positive edge frequency nu_j=mu(q)+jr receives no
contribution from any lower origin p<q. Indeed its entire cone obeys

    |ell|<=mu(p)+r(d-p)/3
          <mu(q)+r(d-q)/3=nu_j.                       (8.1)

The negative seed at the same q cannot reach the positive edge; the positive
seed cannot reach the negative edge. There are no nonzero higher seeds.
Consequently the ACTUAL degree-d absolute-frequency projection is exactly

    [V_d]_(|ell|=nu_j)=u_j H_d
       {c_(q,+)exp(i nu_j theta)+c_(q,-)exp(-i nu_j theta)}.     (8.3)

This is finite coefficient extraction in an already convergent field. No
convergence of a single normalized column was used.

If infinitely many q are occupied, the fixed admissible origin set A_n has
arbitrarily long gaps after every sufficiently large element. Here is a
complete arithmetic proof of the needed property. Write beta=sqrt(b).
The equality defining an admissible integer m has expansion

    m=beta(q+3/2)+O(1/q).

If beta is irrational and two admissible degrees arbitrarily far out have
bounded positive difference, pass to a subsequence with this integer
difference h fixed. The integer differences of their m-values are bounded
and have a fixed subsequence, while their limit is beta h, irrational.
This is impossible. If beta=s/t is rational in lowest positive terms, then

    (2tm-s(2q+3))(2tm+s(2q+3))=t^2-s^2.

For s!=t there are only finitely many integer factor pairs; for s=t=1,
2m=2q+3 is impossible. Thus an infinite A_n has gaps tending to infinity.

Given J, choose an occupied actual q so far out that no admissible origin
lies in (q,q+3J]. For 0<=j<=J no higher seed has yet entered, and (8.1)
again excludes EVERY lower seed, including every lower negative seed.
Hence the same actual-coefficient identity (8.3) holds on this whole packet.
The actual h is unchanged as J varies. It can contain arbitrarily many
later kernels and all of them remain present; their delayed entry, not
their removal, justifies the extraction.

In both cases, arbitrarily long packets of actual coefficient functions
contain at least floor((J+1)/3) nonzero frequencies from

    {m,m+r,...,m+Jr}.                                  (8.2)

The starting m may depend on J, which will not affect the recovery test.

## 9. Spectral projection of these actual COEFFICIENTS belongs to M

This argument is specific to the analytic kernel and finite Fourier
polynomial coefficients; it does not assume an invariant domain for an
unbounded angular operator. The needed finite-power statement is proved here.

By section4 every coefficient of V_d for our fixed h belongs to M_h. The original PDE
in homogeneous degrees says

    L V_d=-Delta_perp V_(d+2)-k^2 V_d
          -sum_(a=1)^d (a+1)kappa^a X^a L V_(d-a).      (9.1)

Induction on d proves that the coefficients of L V_d lie in M_h: the
first two terms in (9.1) use coefficient functions of V, and every term
in the sum has a smaller degree for its L factor. All degrees below n
vanish. For the next induction, suppose every coefficient of L^(j-1)V_d
is in M_h for ALL d. Apply L^(j-1) to (9.1), then induct on d. The
first two terms now use the known power j-1, including degree d+2;
the finite sum uses power j only at smaller degrees. This proves every
coefficient of L^j V_d is in M_h. Only finite sums and scalar linear
combinations are used. The theta-independent exact PDE coefficient is
essential here.

Each coefficient f(theta) of V_d has a finite Fourier support, by fact c3b12ad171482057.
For any absolute frequency nu in that support, polynomial interpolation
at the finitely many distinct eigenvalues kappa^2(1/4-lambda^2) of L on
this support constructs a polynomial P such that P(L)f is precisely its
|nu|-frequency projection. The just-proved finite powers imply P(L)f in M_h.
There is no passage of an unbounded operator through an arbitrary L2 limit.

Apply this to the coefficient of X^(d-1)Y in (8.3), whose coefficient in H_d
is the nonzero integer d. Put C_q=(|c_(q,+)|^2+|c_(q,-)|^2)^(1/2)>0 and define
A_q=c_(q,+)/C_q, B_q=c_(q,-)/C_q. Whenever u_j!=0, it follows that

    A_q exp(i(m+jr)theta)+B_q exp(-i(m+jr)theta) in M_h.         (9.2)

The SAME actual pair (A_q,B_q) applies to the entire packet, and
|A_q|^2+|B_q|^2=1. Division by d u_j C_q is allowed in this complex
linear space. These projected functions are angular members of M_h subset M,
not new solutions of the second-wall problem. The amplitudes are inherited
from the fixed actual field, not independently chosen to achieve a parity.

## 10. A direct failure of the required finite-sum short-arc lower bound

Fix any nonzero h in K as in section8. Let I be ANY angular arc of length

    0<L_I<=1/(100 exp(1) r).                            (10.1)

Write it in a lift as |theta-theta_0|<a, a=L_I/2. For arbitrarily large J,
let S_J subset {0,...,J} be the nonzero indices in the packet from section8,
N=|S_J|>=floor((J+1)/3), and K_J=floor((N-1)/2). Choose complex numbers
c_j, j in S_J, with sum |c_j|^2=1, satisfying

    sum_(j in S_J)c_j (i j r)^ell exp(+i j r theta_0)=0,
    sum_(j in S_J)c_j (i j r)^ell exp(-i j r theta_0)=0,
                       ell=0,...,K_J-1.               (10.2)

There are at most 2K_J<N linear equations, so such a vector exists. Define
P_J(theta)=sum c_j exp(i j r theta). Taylor's integral remainder at the two
centers +/-theta_0, with (10.2), gives for theta in I

    |P_J(theta)|, |P_J(-theta)|
       <=sqrt(N)(rJ a)^K_J/K_J!
       <=sqrt(N)(exp(1) rJ a/K_J)^K_J.                 (10.3)

The derivative estimate used here is simply
|P_J^(K_J)(theta)|<=sum |c_j|(rJ)^K_J<=sqrt(N)(rJ)^K_J
on the real line. The factorial lower bound K!>=(K/exp(1))^K follows by
integrating log x, so no concentration or density theorem is imported.

For J>=14, the integer lower bound on N gives
K_J>=floor((J-2)/6)>=(J-7)/6>=J/12.
By (10.1), exp(1)rJ a/K_J<=12/200<1/2. Let

    f_J(theta)=sum_(j in S_J)c_j
        {A_q exp(i(m+jr)theta)+B_q exp(-i(m+jr)theta)}.

Section9 gives f_J in M_h. The positive frequencies are distinct positive
integers and none equals a negative frequency. Orthogonality and
|A_q|^2+|B_q|^2=1 give ||f_J||_(L2(T))=sqrt(2pi). On I use

    f_J=A_q exp(i m theta)P_J(theta)
                       +B_q exp(-i m theta)P_J(-theta).

Since |A_q|+|B_q|<=sqrt(2), this proves

    ||f_J||_(L2(I))<=sqrt(2 L_I N) 2^(-K_J) ->0.        (10.4)

The moving carrier m has canceled from this upper bound. This is why no
uniform bound on the origin degrees or the packet locations was needed.

Therefore restriction M_h->L2(I), and hence M->L2(I), is NOT bounded below
for every I satisfying (10.1). In particular (6.1) cannot hold for all finite
sums of actual traces. If it held even on the algebraic span of traces of
this ONE h, continuity of both L2 norms would extend it to M_h, contradicting
(10.4). More concretely, approximate each f_J in L2(T) by a finite sum
sum_l z_l T_(B_l)h with error tending to zero. Its full norm stays away
from zero and its I norm tends to zero. For the formulation (6.1), write
this as sum_l T_(B_l)(z_l h); all z_l h belong to the SAME K by linearity.

This yields the following complete CONDITIONAL-ON-NONZERO-K conclusion:
for the exact analytic nonrotation model and strict slope hypotheses, the
common closed span of all physical traces of the full analytic two-wall
kernel cannot provide the uniform finite-sum short-arc recovery (6.1).
If K=0, the common-space route is vacuous and a physical entrance
would itself exclude that exact collar. This proof does not establish K=0
or construct any nonzero physical pair. It instead treats every possible
nonzero actual kernel element and disproves the required lower bound.

The result uses full original coordinates, both signs, all existing origins,
both nonresonant degree roles (the B_j and C_j lines), every later independent
kernel and the whole PDE/wall source before the justified edge extraction.
It does not conclude canonical column divergence, nor any general uniqueness
theorem. It gives no permission to discard the original outgoing response.

## 11. Exact conclusion, remaining decision and whole review scope

For clarity the quantified conclusion proved internally above is: for every
fixed exact model satisfying section1, every admissible fixed analytic domain
of section3 and every nonempty full-circle fluid meridian open set V_0 as
specified there, if K_(R_0,tau) contains a nonzero element, then for every
angular arc I with 0<|I|<=1/(100 exp(1)r) and every C<infinity, some finite
sum F=sum_(j=1)^J T_(B_j)h_j, with B_j in V_0 and h_j in that SAME K, obeys

    ||F||_(L2(T)) > C ||F||_(L2(I)).

More strongly, for ANY ONE fixed nonzero h in K the violating finite sum
can be chosen in span{T_B h:B in V_0}; in the displayed formulation all
h_j are scalar multiples of that fixed h. No reflected or parity-projected
physical field is required. Higher origin degrees selected
in the infinite-support case are its existing coefficients. Analyticity
is used to transfer actual Taylor coefficients into the closed trace span;
it is never concluded from the formal seed representation. The finite sums
approximating f_J may have poorly conditioned coefficients, which is allowed
because the proposed bound must be uniform over ALL finite sums. No bound
on those coefficients or on their number is assumed by the consumer.

Thus the proposed route "a nonzero full analytic kernel, then a common M
with all short-arc lower bounds, then propagation using those bounds" is blocked
under this exact cosine/slope model.
The conditional analytic-recovery theorem does not repair a lower bound
that fails. The original source-separation question remains necessary for
any other route. In particular a relation retaining additional correlated
physical state might evade this particular common-space obstruction; none
has been established in this probe. Nor has triviality of K been proved.

The only native premises of this proof are c3b12ad171482057,
652aba28e912217b and acf7acdfa8c9fb8b. The complete wall-source
recurrence, actual coefficient extraction and physical reconstruction
above retain the original state directly; no optional primed-coordinate
or transformed-forcing premise is needed. CDN2010 supplies precisely the
own-wall analytic entrance stated in section2. All other new steps are
proved internally. This concludes the theorem at its stated local scope.

## intuition
The exact outward edge has a nonzero lag-three coefficient. For any one actual analytic kernel member, strict cone separation and admissible-origin gaps isolate arbitrarily long packets in its existing Taylor coefficients. Finite polynomial projections in the angular Laplacian put the signed packets in the same field's meridian trace span. Two-center envelope vanishing defeats every coefficient-independent all-finite-sums short-arc restriction bound. Analytic own-wall regularity supplies the physical germ entrance, without proving kernel existence or uniqueness.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g verifier.md -g SKILL.md . /home/ddd/src/Pharos/agents/contracts /home/ddd/src/Pharos/.agents/skills' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/.agents/skills/initialize/SKILL.md
/home/ddd/src/Pharos/.agents/skills/operate/SKILL.md
/home/ddd/src/Pharos/agents/contracts/verifier.md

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

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

exec
/bin/bash -lc "sed -n '1,270p' ../fact_graph/facts/24e75b775030b033.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 24e75b775030b033
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [c3b12ad171482057, 652aba28e912217b, acf7acdfa8c9fb8b]
glossary_introduces: {}
external_refs: [{"key": "CDN2010", "authors": ["Martin Costabel", "Monique Dauge", "Serge Nicaise"], "title": "Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains", "year": 2010, "cited_for": "Homogeneous Dirichlet analytic boundary estimate on bounded nested local domains: for an analytic elliptic second-order operator with admissible covering Dirichlet trace, any H2 solution of Lu=0 with zero trace on the analytic boundary portion satisfies |u|_(H^s(Omega_1)) <= s! A^(s+1)||u||_(H^1(Omega_2)), s>=2, with A independent of u and s. Section 1.1.b identifies these factorial bounds with convergent Taylor extension; admissibility 2.2.20, ellipticity/covering 2.2.31 and local proof section 2.6 are checked. Empty-boundary localization also supplies the interior analyticity used for continuation.", "grounding": "Exact-title search_arxiv_theorems query saved in MATLAS_CDN_SEARCH.json returned unrelated results. This non-arXiv primary source is grounded in the actual author PDF and HAL identifier, with source bytes and actual reading ledger saved; no arXiv match is claimed.", "paper_id": "hal-00453934", "source_sha256": "768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c", "theorem_id": "Theorem 2.7.1(i)", "url": "https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf", "version": "February 2010 preliminary electronic-book version"}]
---

## statement
# Actual analytic entrance and the single-field short-arc obstruction

Fix real numbers k>0, R>0 and kappa=1/R, a point o in R^3, and an
orthonormal frame (e_x,e_y,a_axis). Let T=R/(2pi Z), with Lebesgue
measure dtheta and its ordinary complex L2 norm. Use the circle chart

    Phi(theta,X,Y)=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a_axis

on a sufficiently small tube with R-X>0. Put z=X+iY and w=X-iY;
their complexifications are independent variables. Let alpha belong to
{pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha)=sqrt(3)/2,
v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and let w_i be the positive
pi/2 rotation of v_i. Fix a_1,a_2 in R, epsilon in R\{0}, and r in
{1,2,...}. The two EXACT sheets in this chart, including their specified
one-sided material/fluid germs, are

    (X,Y)=t v_1+a_1 t^4 w_1,
    (X,Y)=t v_2+(a_2 t^4+epsilon cos(r theta)t^5)w_2.

These are exact equations, with no further unspecified wall terms.
Put g(theta)=epsilon cos(r theta), D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0 and

    mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
    L=kappa^2(partial_theta^2+1/4).

Assume there is an EXISTING integer n in {3,6,9,...} with mu(n) a
positive integer, and a real delta>0 such that

    mu'(x)>=r/3+delta for every real x>=n.

All solutions considered in the analytic domain below have their actual
transverse Taylor coefficients zero in degrees less than n. This is a
hypothesis on the whole field, not a deletion of its lower degrees.
Define the set of existing origins

    A_n={q>=n:q in {3,6,9,...}, mu(q) is a positive integer}.

No infinitude of A_n is assumed. For d>=1 define
H_d=(z^d-w^d)/(2i), C_d=(z^d+w^d)/2. For a physical-coordinate
Helmholtz field U put V=(1-kappa X)^(1/2)U, using the branch equal
to one at X=0. Its full equation is

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0.              (1)

Define the exact first-wall coordinate maps and inverse germs by

    Phi_+(xi)=xi+i a_1 xi^4, Phi_-(ups)=ups-i a_1 ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).

For a formal series F define the coefficientwise integration operator

    Rop F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t).

For one-axis data h(theta,xi) vanishing at xi=0 define the FULL
first-wall reconstruction

    S h=sum_(j>=0)[-Rop(Acal+Bcal L)]^j
                          [h(theta,xi)-h(theta,ups)].          (2)

Here every theta derivative acts before any wall substitution. The
series is initially coefficientwise; the analytic bounds below give
its convergent meaning. Its exact second-wall arguments are

    xi_2(theta,t)=Psi_+(exp(i alpha)(t+i a_2 t^4+i g(theta)t^5)),
    ups_2(theta,t)=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g(theta)t^5)),
    Bwall h=(S h)(theta,xi_2(theta,t),ups_2(theta,t)).             (3)

Equivalently, put beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
Cwall h=h(theta,beta_wall(theta,xi)),
Jwall h=[Rop(Acal+Bcal L)S h](theta,xi,beta_wall(theta,xi)), and
Eop=I-Cwall-Jwall, where I is the identity operator. Then Eop h=0
means exactly Bwall h=0 on smaller analytic domains.

For R_0,tau>0 let X_(R_0,tau) be the complex Banach space of series

    h=sum_(p>=n,ell in Z) h_(p,ell) xi^p exp(i ell theta),
    h_(p,ell)=0 if |ell|>mu(p),
    ||h||_(R_0,tau)=sum |h_(p,ell)|R_0^p exp(tau|ell|)<infinity.

The same weighted coefficient norm for a series in two transverse
variables uses the sum of their exponents. Choose rho>0 such that

    3rho<=R_0, |a_1|rho^3<1/4,
    kappa(4rho+|a_1|(4rho)^4)<1.

Define

    J_rho=(1+4|a_1|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a_1|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2),
    tau'=tau-Sigma_rho>0.

Choose s>0 satisfying

    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a_1|rho^4.

Let Y_(s,tau') be the FULL residual coefficient space of series
sum_(d>=0,ell in Z) b_(d,ell)t^d exp(i ell theta) with norm
sum |b_(d,ell)|s^d exp(tau'|ell|). No degree class or Fourier
frequency is removed. Define

    K=K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')),
    U_h(theta,X,Y)=(1-kappa X)^(-1/2)
                    (S h)(theta,Psi_+(X+iY),Psi_-(X-iY)).       (4)

Choose a connected small real meridian neighborhood N of (0,0) on
which (4) is jointly analytic with a positive angular strip, and a
nonempty open set V_0 subset N such that its product with ALL theta
lies in the specified common-fluid sector of the two original sheet
germs. In a physical application this sector must belong to the
unbounded common exterior component and no other original wall may
enter the collar. For B=(X,Y) in V_0 put T_B h=U_h(.,X,Y), and set

    M_h=closure_span^(L2(T)){T_B h:B in V_0},
    M=closure_span^(L2(T)){T_B h:B in V_0,h in K}.

All spans and scalar coefficients are complex.

The following is one integrated local theorem.

**Analytic domain and actual entrance.** Bwall is bounded with
||Bwall h||_(s,tau')<=C_rho||h||_(R_0,tau), and K is closed.
Equation (2) reconstructs the full analytic solution of the transformed
PDE with its first zero wall and first-axis value h; it also determines
the other pure axis and all mixed coefficients. Formula (4) identifies
K exactly with the analytic solutions in this input domain of the
full original equation (1) and both exact zero walls. Conversely every
analytic two-wall germ satisfying actual vanishing below n belongs to
some such K after positive radius and strip losses. This is a union
of analytic domains, not a common convergence claim for arbitrary
formal seed arrays.

Here is the physical entrance to that germ statement. Fix the original
arbitrary incident direction d_inc in S^2, and coefficient-one plane
p_inc(x)=exp(ik d_inc dot x). Suppose D_1,D_2 are nonempty bounded
open sets in R^3 with complete one-sided embedded C-infinity boundaries
Gamma_1,Gamma_2 and connected own exteriors
G_j=R^3\closure(D_j). They may in particular be CB obstacles, meaning
that each material is path connected and each complete boundary is
connected. Let U_j=p_inc+s_j be their actual sound-soft fields:
(Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j, and s_j is outgoing.
Use the full complex far fields in the convention
s_j(varrho omega)=exp(ik varrho)F_j(omega)/(4pi varrho)+O(varrho^(-2))
as varrho tends to infinity, omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2.
Assume the complete complex far fields agree, and let U_1=U_2 on E
denote their common restriction. Suppose the circle Phi(T,0,0) is contained
in Gamma_1 intersect Gamma_2 intersect boundary(E), the local original
walls are exactly those printed above with their actual sides, and
the stated common-sector/no-other-wall condition holds. Finally suppose
the actual one-sided transverse jet of the conjugated field vanishes
below the printed n; n and the geometry must satisfy the same strict
slope assumptions, without altering that field.

Then U_1 and U_2 have a common nonzero analytic germ along the entire
circle, solving the PDE and both exact zero walls. Its first-axis
data belongs to one of the K just defined on sufficiently small
positive domains. This entrance uses analytic Dirichlet regularity
at each original analytic own-wall portion, not interior analyticity
alone. It asserts no analytic boundary for a general smooth CB pair
and no extension as a physical field inside material.

**Single-field finite-sum obstruction.** For EVERY admissible fixed
analytic domain above, EVERY such V_0, EVERY ONE fixed nonzero h in K,
EVERY angular arc I_arc with

    0<|I_arc|<=1/(100 exp(1)r),

and EVERY real C>=0, there are an integer J>=1, points B_1,...,B_J
in V_0 and complex scalars z_1,...,z_J such that

    F=sum_(j=1)^J z_j T_(B_j)h,
    ||F||_(L2(T))>C||F||_(L2(I_arc)).                            (5)

Thus restriction is not bounded below on M_h, already for the
meridian trace span of the SAME actual field. In particular, if
K is nonzero, no constant C_(I_arc) can give

    ||sum_(j=1)^J T_(B_j)h_j||_(L2(T))
       <=C_(I_arc)||sum_(j=1)^J T_(B_j)h_j||_(L2(I_arc))         (6)

for ALL J, ALL h_j in this same K and ALL B_j in V_0, independently
of their number and coefficients. In (5) all h_j=z_j h are scalar
multiples of one unchanged h.

The proof retains both signed seed coordinates at every existing
q in A_n, every independent later kernel, both intervening nonresonant
degree equations and the complete PDE and wall source before its
degree/frequency extraction. It uses only finite absolute-frequency
projections of actual Taylor coefficients in M_h; their meridian
fields are not asserted to satisfy the nonrotating second wall.
No reflected physical field, independently realizable analytic seed,
or convergence of an individual normalized formal column is required.

This is an obstruction to the stated unrestricted common-trace-space
short-arc consumer, not to every possible relation retaining correlated
physical state. It proves neither K=0 nor K nonzero, no canonical
column divergence, and no original-plane-wave contradiction or general
N/X/CB/SC uniqueness theorem. For any other proposed physical consumer
the original source remains the complete identity, on an enclosing
sphere of radius R_ext about o,

    (partial_(R_ext)-Lambda_out)U
        =(partial_(R_ext)-Lambda_out)p_inc,                    (7)

where Lambda_out is the exterior outgoing Helmholtz Dirichlet-to-Neumann
map on that sphere. Here U=p_inc+s is the actual total field outside
both obstacles, so (7) retains the whole outgoing response s. Axial
incidence d_inc parallel to a_axis is included: no nonaxial assumption,
zero rotational mean, or source separation is supplied by (5).

Native predecessors used: c3b12ad171482057, 652aba28e912217b,
acf7acdfa8c9fb8b. The external boundary input is the precise
homogeneous Dirichlet specialization of Costabel--Dauge--Nicaise,
2010, Theorem 2.7.1(i), stated and checked in the proof.

## proof
# Proof of actual analytic entrance and the single-field short-arc obstruction

This is one self-contained proof with native predecessors
c3b12ad171482057, 652aba28e912217b and acf7acdfa8c9fb8b. Its only
external regularity input is CDN2010, specified completely in section 2.
All edge, arithmetic, coefficient-span and concentration calculations below
are internal steps of this integrated argument. Notation in this proof
uses a_axis for the unit axial vector, a=a_1 for the scalar first-wall
coefficient, and Rop for the integration operator; these are distinct
from the circle radius R. The incident direction is d_inc; a subscript d
on V or H always denotes transverse degree.

## 1. Fixed physical and analytic scope

Fix the original k>0 and d_inc in S^2 and p_inc(x)=exp(ik d_inc.x), with coefficient one.
If this local model occurs at a physical matching pair, retain both original
obstacles, their complete own connected exteriors G_j, the actual fields
U_j=p_inc+s_j, every original wall and the outgoing condition on s_j only.
Equality of the complete far fields supplies equality of the actual fields
on the unbounded common component E;
the entire designated local common sector must belong to E. No other wall may
enter the small collar. No equality is asserted on a hidden component.

For completeness, the common-field implication uses no extra measurements.
Outside a sphere containing both obstacles put w_sc=s_1-s_2. It is outgoing
and, since its full far field is zero, w_sc=O(varrho^(-2)). For every
spherical harmonic Y_(ell,m), its radial coefficient
a_(ell,m)(varrho)=integral_(S^2)w_sc(o+varrho omega)
conjugate(Y_(ell,m)(omega))domega solves

    a''+2a'/varrho+[k^2-ell(ell+1)/varrho^2]a=0.

The outgoing condition selects a constant multiple of h_ell^(1)(k varrho),
where the spherical outgoing Hankel solution has asymptotic
(-i)^(ell+1)exp(ik varrho)/(k varrho)+O(varrho^(-2)); this follows also
by substituting exp(ik varrho)/varrho times a degree-ell polynomial in
1/varrho into this scalar ODE. The incoming solution violates the
Sommerfeld condition unless its coefficient is zero. The O(varrho^(-2))

exec
/bin/bash -lc "rg -n -i -C 3 'do not cite|withdraw|prohibit' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
107-
108-Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.
109-
110:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
111-
112-Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.
113-

codex
The cited predecessor supplies the common nonzero analytic germ and sphere source identity under the stated hypotheses. I’m checking the sector orientations and full three-dimensional flux calculations next.
codex
The local wall weights, bulk coercivity, and cap estimates are consistent, including the angular terms in the second-wall normal. I’m now checking the complete exterior identities and leading-order coefficients.
exec
/bin/bash -lc "sed -n '300,455p' ../fact_graph/facts/24e75b775030b033.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

Write T=R/(2pi Z), use its ordinary Lebesgue L2 norm, and define

    A_n={q in {3,6,9,...}:q>=n and mu(q) is a positive integer},
    H_d=(z^d-w^d)/(2i), C_d=(z^d+w^d)/2, d>=1.

The letter q below is always an EXISTING origin degree in this set, never
a newly chosen physical parameter or source. All vector spaces are complex.

The conjugated field V=(1-kappa X)^(1/2)U satisfies

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    L=kappa^2(partial_theta^2+1/4).

This is the original Helmholtz equation in the chart, with an invertible
theta-independent multiplier. All coefficients and both entire walls remain.

## 2. The boundary entrance and its audited external input

The actual walls printed in section1 are real analytic, unlike the arbitrary
smooth walls of the main problem. Consequently an analytic elliptic Dirichlet
boundary regularity theorem is applicable locally to each U_j at its OWN
wall. Interior fluid analyticity alone is not this argument.

The primary carrying external source, with citation key CDN2010, is
Martin Costabel, Monique Dauge and Serge Nicaise,
*Corner Singularities and Analytic Regularity for Linear Elliptic Systems,
Part I: Smooth domains*, February2010, HAL hal-00453934, Theorem2.7.1(i),
including its complete proof and the local nested-estimate proof in §2.6.
Primary PDF: https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf
The exact specialization used is this: let an analytic second-order elliptic
operator with Dirichlet trace act on a domain having an analytic boundary
portion Gamma. On bounded nested local domains Omega_i=U_i intersect Omega,
with closure(U_1) compactly contained in U_2 and their actual boundary
portion contained in Gamma, any H2 solution of Lu=0 with zero trace on
Gamma satisfies, for every integer s>=2,

    |u|_(H^s(Omega_1)) <= s! A^(s+1) ||u||_(H^1(Omega_2)).       (2.1)

A depends on the fixed operator and nested domains, not on u or s. The
source's analytic class, defined in §1.1.b through factorial Sobolev bounds,
gives analytic continuation across that boundary portion. Its general
theorem also permits analytic interior and boundary forcing; only the
homogeneous Dirichlet specialization just stated is used here.

For the current scalar operator -Delta-k^2 (or its two real components),
the principal symbol is |xi|^2, respectively |xi|^2 times the identity.
In orthonormal tangent and inward normal coordinates at the boundary point,
its decaying principal normal mode is C exp(-|xi'|t); Dirichlet trace
takes it bijectively to C and hence covers the operator in
Definition2.2.31. Dirichlet trace is an admissible boundary operator in
Notation2.2.20, with the order-zero projector equal to the identity and
no order-one boundary component. The
analytic flattening and its inverse preserve these properties. Thus every
hypothesis of (2.1) holds in the actual own-fluid collar; artificial boundary
pieces need carry no boundary condition. The standard actual smooth
sound-soft solution is in H2 there. This also shows that the extension
radius can be fixed by the local geometry and operator; the field enters
only its norm constant. No uniform radius for arbitrary unbounded formal
seed arrays follows.

Here is the rest of the entrance argument using (2.1).
At every point of the circle each U_j has an analytic extension to a real
neighborhood. The Helmholtz equation continues there because its analytic
left side vanishes in the original own-fluid open subset. The two extensions
agree on the true common-sector open subset, so their analytic germs agree.
Each extension therefore has both exact zero wall traces locally. Extensions
at neighboring circle points glue: they agree on their common own-fluid
open sets, then on the connected overlap after shrinking the charts. A finite
cover of the compact circle gives a single real-analytic germ along the whole
circle. Complexifying and shrinking gives a positive angular strip and a
positive polydisc in independent z,w on which V is holomorphic.

Cauchy estimates on a strictly smaller strip/polydisc give an absolutely
summable Taylor/Fourier norm. The actual Taylor coefficients satisfy the full
PDE/wall recurrence. Fact c3b12ad171482057 therefore gives the band
|ell|<=mu(p) in degree p, provided the actual h_<n=0 condition above holds.
No individual formal canonical column was declared convergent, subtracted as
an analytic field or independently realized. The analytic extension used in
this argument is a mathematical germ; it is not a physical value in material.

The physical entrance uses this actual common restriction on E, not
equality on any hidden component. Its germ is nonzero. Otherwise
U_1 is zero on a nonempty own-fluid open set and hence on the connected
G_1 by real-analytic continuation for Helmholtz. This would give
s_1=-p_inc on G_1, incompatible with the outgoing far-field decay
s_1=O(|x|^(-1)) and |p_inc(x)|=1 for real x. Interior analyticity follows
from the same estimate (2.1) localized in G_1 with empty actual boundary
portion; its boundary assumptions are then vacuous. It is not being
substituted for the own-wall entrance estimate.

## 3. Exact analytic domain, full S, and restored physical trace

Use fact 652aba28e912217b. Write a=a_1 and define

    Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups)).

The complete coefficient functions are

    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2),
    Rop F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t),
    S h=sum_(j>=0)[-Rop(Acal+Bcal L)]^j[h(theta,xi)-h(theta,ups)].

The exact second wall is

    xi_2=Psi_+(exp(i alpha)(t+i a_2 t^4+i g t^5)),
    ups_2=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g t^5)),
    beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
    Cwall h=h(theta,beta_wall),
    Jwall h=[Rop(Acal+Bcal L)S h](theta,xi,beta_wall),
    Eop=I-Cwall-Jwall.

Every angular derivative acts BEFORE evaluation. In particular Jwall retains
the derivatives of the full input and all cosine convolutions. The convenient
equivalent residual is Bwall h=(S h)(theta,xi_2,ups_2): Eop h=0 iff
Bwall h=0, via analytic invertible reparametrization of this same wall.

For positive R_0,tau set

    X_(R_0,tau)={h=sum_(p>=n,ell) h_(p,ell) xi^p exp(i ell theta):
      h_(p,ell)=0 for |ell|>mu(p),
      sum |h_(p,ell)| R_0^p exp(tau|ell|)<infinity}.

This is a closed subspace of the weighted coefficient l1 space. Choose rho>0
with 3rho<=R_0 and the smallness conditions of fact 652aba28e912217b. In its notation
these constants are

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2),

with kappa(4rho+|a|(4rho)^4)<1, Sigma_rho<tau and
tau'=tau-Sigma_rho>0. Choose s>0 satisfying

    |a|rho^3<1/4,
    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4.

Then Bwall maps X_(R_0,tau) boundedly into Y_(s,tau'), the FULL
Taylor/Fourier l1 residual space in t, with norm sum |b_(d,ell)|s^d
exp(tau'|ell|), and operator norm at most C_rho. No degree
character, bottom equation, later delay or Fourier component is projected
out of Y. Define the exact closed analytic kernel

    K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')).

It consists exactly of the first-axis data in this space whose complete S
reconstruction has both zero walls and the full PDE on smaller domains.
Conversely every analytic two-wall germ belongs to some such kernel after
fixed losses, if its actual lower-degree and slope conditions hold. The
germ statement is the union over positive choices of radii and strips; it
does NOT assign all germs one unproved common convergence radius.

codex
The exterior balances retain the full source and remaining-wall terms, and the leading coefficients in (10)–(11) agree with the actual analytic jet. I’m completing the reference and prohibition audit and writing the report.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..32086e3451c009129fe005668f4e08805a5f7a5b
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all seven sections. Fact 24e75b775030b033 supplies the common nonzero analytic germ and complete sphere source identity under the stated hypotheses; its statement contains no prohibited unproven narrowing. The four sector orientations, exact wall normals and measures, full strain and bulk formula, Poincare and cap constants, and vanishing inner-cap fluxes are consistent. The rotational estimates retain the full angular normal derivative and correlate traces of the same actual field. The complete exterior balances, source expansion, rotational adjoint identity, remaining-wall terms, and negative large-radius asymptotics have the stated signs and coefficients. The leading harmonic jet yields the claimed orders and coefficients in (10)-(11). The additional slope and resonance assumptions are retained for the cited entrance; their absence from the subsequent local estimates creates no gap. The statement is self-contained, no hard prohibition is violated, and the submitted proof introduces no external-paper citation requiring separate verification. No errors or gaps were found within the stated conditional, local scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..32086e3451c009129fe005668f4e08805a5f7a5b
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all seven sections. Fact 24e75b775030b033 supplies the common nonzero analytic germ and complete sphere source identity under the stated hypotheses; its statement contains no prohibited unproven narrowing. The four sector orientations, exact wall normals and measures, full strain and bulk formula, Poincare and cap constants, and vanishing inner-cap fluxes are consistent. The rotational estimates retain the full angular normal derivative and correlate traces of the same actual field. The complete exterior balances, source expansion, rotational adjoint identity, remaining-wall terms, and negative large-radius asymptotics have the stated signs and coefficients. The leading harmonic jet yields the claimed orders and coefficients in (10)-(11). The additional slope and resonance assumptions are retained for the cited entrance; their absence from the subsequent local estimates creates no gap. The statement is self-contained, no hard prohibition is violated, and the submitted proof introduces no external-paper citation requiring separate verification. No errors or gaps were found within the stated conditional, local scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the proof sequentially through all seven sections. Fact 24e75b775030b033 supplies the common nonzero analytic germ and complete sphere source identity under the stated hypotheses; its statement contains no prohibited unproven narrowing. The four sector orientations, exact wall normals and measures, full strain and bulk formula, Poincare and cap constants, and vanishing inner-cap fluxes are consistent. The rotational estimates retain the full angular normal derivative and correlate traces of the same actual field. The complete exterior balances, source expansion, rotational adjoint identity, remaining-wall terms, and negative large-radius asymptotics have the stated signs and coefficients. The leading harmonic jet yields the claimed orders and coefficients in (10)-(11). The additional slope and resonance assumptions are retained for the cited entrance; their absence from the subsequent local estimates creates no gap. The statement is self-contained, no hard prohibition is violated, and the submitted proof introduces no external-paper citation requiring separate verification. No errors or gaps were found within the stated conditional, local scope.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..32086e3451c009129fe005668f4e08805a5f7a5b
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all seven sections. Fact 24e75b775030b033 supplies the common nonzero analytic germ and complete sphere source identity under the stated hypotheses; its statement contains no prohibited unproven narrowing. The four sector orientations, exact wall normals and measures, full strain and bulk formula, Poincare and cap constants, and vanishing inner-cap fluxes are consistent. The rotational estimates retain the full angular normal derivative and correlate traces of the same actual field. The complete exterior balances, source expansion, rotational adjoint identity, remaining-wall terms, and negative large-radius asymptotics have the stated signs and coefficients. The leading harmonic jet yields the claimed orders and coefficients in (10)-(11). The additional slope and resonance assumptions are retained for the cited entrance; their absence from the subsequent local estimates creates no gap. The statement is self-contained, no hard prohibition is violated, and the submitted proof introduces no external-paper citation requiring separate verification. No errors or gaps were found within the stated conditional, local scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the proof sequentially through all seven sections. Fact 24e75b775030b033 supplies the common nonzero analytic germ and complete sphere source identity under the stated hypotheses; its statement contains no prohibited unproven narrowing. The four sector orientations, exact wall normals and measures, full strain and bulk formula, Poincare and cap constants, and vanishing inner-cap fluxes are consistent. The rotational estimates retain the full angular normal derivative and correlate traces of the same actual field. The complete exterior balances, source expansion, rotational adjoint identity, remaining-wall terms, and negative large-radius asymptotics have the stated signs and coefficients. The leading harmonic jet yields the claimed orders and coefficients in (10)-(11). The additional slope and resonance assumptions are retained for the cited entrance; their absence from the subsequent local estimates creates no gap. The statement is self-contained, no hard prohibition is violated, and the submitted proof introduces no external-paper citation requiring separate verification. No errors or gaps were found within the stated conditional, local scope.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..32086e3451c009129fe005668f4e08805a5f7a5b
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T154757Z_18df7faedb1d/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all seven sections. Fact 24e75b775030b033 supplies the common nonzero analytic germ and complete sphere source identity under the stated hypotheses; its statement contains no prohibited unproven narrowing. The four sector orientations, exact wall normals and measures, full strain and bulk formula, Poincare and cap constants, and vanishing inner-cap fluxes are consistent. The rotational estimates retain the full angular normal derivative and correlate traces of the same actual field. The complete exterior balances, source expansion, rotational adjoint identity, remaining-wall terms, and negative large-radius asymptotics have the stated signs and coefficients. The leading harmonic jet yields the claimed orders and coefficients in (10)-(11). The additional slope and resonance assumptions are retained for the cited entrance; their absence from the subsequent local estimates creates no gap. The statement is self-contained, no hard prohibition is violated, and the submitted proof introduces no external-paper citation requiring separate verification. No errors or gaps were found within the stated conditional, local scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
61,886
{
  "verification_report": {
    "summary": "Verified the proof sequentially through all seven sections. Fact 24e75b775030b033 supplies the common nonzero analytic germ and complete sphere source identity under the stated hypotheses; its statement contains no prohibited unproven narrowing. The four sector orientations, exact wall normals and measures, full strain and bulk formula, Poincare and cap constants, and vanishing inner-cap fluxes are consistent. The rotational estimates retain the full angular normal derivative and correlate traces of the same actual field. The complete exterior balances, source expansion, rotational adjoint identity, remaining-wall terms, and negative large-radius asymptotics have the stated signs and coefficients. The leading harmonic jet yields the claimed orders and coefficients in (10)-(11). The additional slope and resonance assumptions are retained for the cited entrance; their absence from the subsequent local estimates creates no gap. The statement is self-contained, no hard prohibition is violated, and the submitted proof introduces no external-paper citation requiring separate verification. No errors or gaps were found within the stated conditional, local scope.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
