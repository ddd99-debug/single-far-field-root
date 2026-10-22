started_at_utc: 2026-10-12T18:57:29.936701+00:00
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
session id: 01a1317a-2528-7920-a0ef-4ebe64059808
--------
user
Run_id: 20261012T185729Z_5cd392a9313a. Statement: # Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.
. Proof:
# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).
\]

Put

\[
c=e^{ikd\cdot o},\quad w(\omega)=1-d\cdot\omega,
\quad K_S=(a\times\omega)\cdot\nabla_{S^2},
\quad \gamma=\frac{k}{16\pi^2},\quad \beta=2\gamma.
\]

The two outgoing derivatives of the SAME scattered field are

\[
v_D=\mathcal D U=\mathcal D s,
\qquad v_K=KU-Kp=Ks.
\tag{1.1}
\]

Their complete original wall values and centered far fields are

\[
f_D=-\delta q,\quad A=ik wF_o,
\qquad f_K=\kappa q-P,\quad H=K_SF_o,
\tag{1.2}
\]

where

\[
\delta=d\cdot\nu,\quad \kappa=X\cdot\nu,\quad P=Kp.
\]

The letter $H$ here is a far field, not the metric coefficient in accepted
fact 8648267cb5989c98. The surface mean-curvature trace below is denoted

\[
h_\Gamma=\operatorname{div}_\Gamma\nu.
\]

The radiation object is the complete physical radiation matrix

\[
\mathsf R=
\begin{pmatrix}
 E_D&Z\\ \overline Z&E_K
\end{pmatrix},\qquad
E_D=\gamma\|A\|_2^2,\quad E_K=\gamma\|H\|_2^2,
\quad Z=\gamma\int_{S^2}H\overline A.
\tag{1.3}
\]

The placement of the off-diagonal entry is a convention; its determinant
and the quadratic minimum used below are unaffected. All sphere norms and
integrals use ordinary area. We derive its original-wall expression,
including the $K^2p$ source term, its strict comparison with the forward
loss, and the precise physical equality case. The latter is stronger than
an arbitrary-data Cauchy–Schwarz estimate: except for axial incidence on an
obstacle invariant under this exact rotation, the matrix is positive
definite. At the exact cosine collar of fact 8648267cb5989c98 we also obtain
a quantified local ORIGINAL WALL source mismatch for these two derivatives.

These controls do not by themselves give the signed lower estimate for

\[
L_j(s)\quad\hbox{or}\quad R_K(s)=-I_K-W_{K,\mathrm{rest}}.
\]

Section 9 records the exact conditional consumer and its retained joint kernel.

## 2. Complete own-exterior Green pairing and original source representation

Let $v$ be any smooth outgoing Helmholtz solution in this one original
exterior, with complete wall data $f=v|_\Gamma$, $g=\partial_\nu v$, and
centered far field $F_{v,o}$. Direct Green identities give

\[
\int_\Gamma f\overline q
=\overline c\,F_{v,o}(d)
-i\beta\int_{S^2}F_{v,o}\overline {F_o}.
\tag{2.1}
\]

Here is the single-exterior reconstruction rather than an enlargement of
the nested statement of fact ccec61f8b1a236b2. On the region between the
complete wall and a large sphere, integrate

\[
\overline U(\Delta+k^2)v-v(\Delta+k^2)\overline U=0.
\]

The fluid inner normal is $-\nu$, so its wall contribution is

\[
\int_\Gamma f\overline q.
\]

The part of the outer Green flux containing $\overline p$ equals

\[
-\overline c\,F_{v,o}(d).
\]

To verify the sign, the outgoing exterior representation is

\[
v(x)=\int_\Gamma
\{f(y)\partial_{\nu_y}\Phi_k(x-y)-\Phi_k(x-y)g(y)\}\,dS_y,
\quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|}.
\tag{2.2}
\]

Its original-origin far field is

\[
F_v(\omega)=\int_\Gamma
[-ik(\omega\cdot\nu)f-g]e^{-ik\omega\cdot y}\,dS_y.
\]

Applying Green with the entire plane produces precisely the negative of
this expression in the outer flux. The outgoing/incoming part involving

\[
\overline s\,\partial_Rv-v\partial_R\overline s
\]

has limit

\[
\frac{2ik}{16\pi^2}\int F_{v,o}\overline {F_o}
=i\beta\int F_{v,o}\overline {F_o}.
\]

This proves (2.1), with no shell, crossing continuation, or hidden-fluid
identification. Fixed-order differentiated far-field expansions follow
by differentiating (2.2) on a fixed enclosing surface; all its densities
are smooth and fixed.

The actual density $q$, not a free layer density, obeys

\[
s(x)=-\int_\Gamma\Phi_k(x-y)q(y)\,dS_y\quad (x\in G),
\qquad
F_o(\omega)=-\int_\Gamma e^{-ik\omega\cdot(y-o)}q(y)\,dS_y.
\tag{2.3}
\]

For example, insert $s|_\Gamma=-p$ and

\[
\partial_\nu s=q-\partial_\nu p
\]

in (2.2). The remaining plane representation is zero for $x\in G$,
giving (2.3). For x in the material, the exterior Green representation of s is zero.
Its densities are f=-p and g=q-partial_nu p. Hence
0=-D_Gamma p-S_Gamma q+S_Gamma(partial_nu p).
The interior representation of the entire plane is
p=S_Gamma(partial_nu p)-D_Gamma p. Subtracting gives
\[
\int_\Gamma\Phi_k(x-y)q(y)dS_y=p(x),\qquad x\in D.
\tag{2.4}
\]
Both formulas hold on every material component. This proves the interior
source identity without an assertion of analyticity through the wall.
If \(\widetilde U\) equals U in G and zero in D, then its vanishing trace
makes the extension locally H^1. For a compactly supported smooth test
function \(\psi\), integration by parts twice on G with inner normal
\(-\nu\) gives
\[
\langle(\Delta+k^2)\widetilde U,\psi\rangle
=\int_G U(\Delta+k^2)\psi
=\int_\Gamma q\psi.
\]
The term involving U times a normal derivative vanishes on the wall.
This is exactly the stated distributional equation.

No invertibility of the real-frequency single-layer trace has been used.
Any resonant nullspace of that trace remains; the physical $q$ is fixed
by the original solution and its normal derivative.

For the two original obstacles, (2.3)–(2.4) are two separate equations with
their own $q_j$. Equality of $F$ identifies their outgoing layer fields
in $E$; differentiation there is legitimate. A compact relative field

\[
\widetilde U_1-\widetilde U_2
\]

retains the difference on bounded common-fluid components and the actual
single field on each symmetric-difference component. Applying $K$ or

\[
\mathcal D
\]

to that distribution differentiates its two original surface sources; it
does not erase either source or any internal fluid component.

## 3. Nonaxial torque, its forward term, and center correction

Define the complete torque and the original wall source pairing

\[
W_K=\int_\Gamma\kappa|q|^2,
\qquad B_K=\int_\Gamma(Kp)\overline q,
\qquad z_K=\overline c\,(K_SF_o)(d).
\]

Equation (2.1) applied to $v_K$ gives

\[
W_K-B_K=z_K-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.
\tag{3.1}
\]

The complete nonaxial source can be evaluated from (2.3). Put

\[
b=a\times d,\qquad z=y-o.
\]

Then

\[
Kp(y)=-ik(b\cdot z)c e^{ikd\cdot z},
\]

whereas

\[
(K_SF_o)(d)=ik\int_\Gamma (b\cdot z)e^{-ikd\cdot z}q(y)dS_y.
\]

Consequently

\[
B_K=c\,\overline{(K_SF_o)(d)}=\overline {z_K}.
\tag{3.2}
\]

Combining (3.1) and (3.2), rather than deleting $Kp$, gives

\[
\boxed{
W_K=2\operatorname{Re}z_K
-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.}
\tag{3.3}
\]

The integral is purely imaginary by integration by parts on the complete
sphere. This formula retains both signs of the angular spectrum and its
zero channel. With $K_SF_{o,m}=imF_{o,m}$, it reads

\[
W_K=2\operatorname{Re}z_K+\beta\sum_{m\in\mathbb Z}m\|F_{o,m}\|_2^2.
\tag{3.4}
\]

Smoothness of the actual far field justifies the weighted sum; no angular
mode is projected away. If $d\parallel a$, $Kp=0$, and $K_S$ has zero
tangent vector at $d$; hence $z_K=0$, while the scattered signed sum
in (3.4) remains.

The center correction in original-origin variables is

\[
e^{-ik\omega\cdot o}K_SF_o
=K_SF-ik(a\times o)\cdot\omega\,F.
\tag{3.5}
\]

In particular, the forward term is

\[
z_K=(K_SF)(d)-ik(a\times o)\cdot d\,F(d).
\tag{3.6}
\]

As a calibration, the complete force vector is

\[
\mathbf Q=\int_\Gamma\nu|q|^2
=-\beta k\int_{S^2}(d-\omega)|F(\omega)|^2d\omega.
\tag{3.7}
\]

It follows from (2.1) applied to

\[
ik(d\cdot e)U-e\cdot\nabla U
\]

for every real constant vector $e$. Formula (2.1) with $v=s$ and (2.3)
also gives the optical identity

\[
\operatorname{Im}F(d)=\gamma\|F\|_2^2.
\tag{3.8}
\]

Using (3.8) in (3.3)–(3.6) verifies

\[
W_{K,o}-W_{K,0}=-(a\times o)\cdot\mathbf Q,
\tag{3.9}
\]

as required directly by $a\times(x-o)=a\times x-a\times o$.
This sign check uses the full incident-response term, not only radiation.

For equal data, (3.2) makes the source pairings on the two walls the SAME
number, and (3.3) makes their complete torques the SAME number. Thus this
scalar source elimination reconstructs the accepted common torque balance;
it supplies no second, independent scalar inequality against $W_{K,\rm rest}$.

## 4. The complete mixed boundary form, including its source terms

Write the tangential parts as

\[
d_T=d-\delta\nu,\qquad X_T=X-\kappa\nu.
\]

There is no division by $q$. Define the two real phase-current densities

\[
j_d=\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q),
\qquad j_K=\operatorname{Im}(\overline q\,X_T\cdot\nabla_\Gamma q).
\tag{4.1}
\]

They are smooth across every critical zero of $q$.

For a real Killing field $Y$, differentiating the Dirichlet condition
and the Helmholtz equation at the original wall gives

\[
\partial_\nu(Y\cdot\nabla U)
=Y_T\cdot\nabla_\Gamma q-h_\Gamma(Y\cdot\nu)q.
\tag{4.2}
\]

Indeed the tangential Hessian trace is $h_\Gamma q$, the normal second
derivative is $-h_\Gamma q$, the mixed Hessian with a tangent vector $T$
is $Tq$, and $(\partial_\nu Y)\cdot\nu=0$ for a Killing field. These
identities follow by twice differentiating $U|_\Gamma=0$, with the
second fundamental form convention

\[
\mathrm{II}(T_1,T_2)=(\partial_{T_1}\nu)\cdot T_2.
\]

Thus the actual derivative Cauchy data are

\[
\begin{aligned}
g_D:=\partial_\nu v_D
 &=ikq-d_Tq+h_\Gamma\delta q,\\
g_K:=\partial_\nu v_K
 &=X_Tq-h_\Gamma\kappa q-\partial_\nu P.
\end{aligned}
\tag{4.3}
\]

Here $d_Tq$ and $X_Tq$ abbreviate the respective tangential derivatives.

For two outgoing solutions $v_\ell,v_m$, complete exterior Green gives

\[
\int_\Gamma(\overline f_\ell g_m-f_m\overline g_\ell)
=i\beta\int_{S^2}F_m\overline {F_\ell}.
\tag{4.4}
\]

Its diagonal is

\[
\operatorname{Im}\int_\Gamma\overline f_\ell g_\ell
=\gamma\|F_\ell\|_2^2.
\tag{4.5}
\]

Inserting the FULL $f_K=\kappa q-P$ and (4.3), the mixed left side is

\[
\begin{split}
\int_\Gamma(\overline f_D g_K-f_K\overline g_D)
={}&\int_\Gamma[-\delta\overline q X_Tq
                  +\kappa q\,d_T\overline q+ik\kappa|q|^2]\\
&+\int_\Gamma\overline q\,[(d\cdot\nabla-ik)P].
\end{split}
\tag{4.6}
\]

To check the second line, before integration by parts it is

\[
\int_\Gamma[\delta\overline q\,\partial_\nu P
-ikP\overline q-Pd_T\overline q+h_\Gamma\delta P\overline q].
\]

Using

\[
\operatorname{div}_\Gamma d_T=-h_\Gamma\delta
\]

on the COMPLETE closed wall gives exactly the second line in (4.6).
For the actual coefficient-one plane,

\[
(d\cdot\nabla-ik)Kp=0,
\tag{4.7}
\]

because $Kp=-ik[b\cdot(x-o)]p$ and $b\cdot d=0$. The source therefore
cancels in this particular mixed form for a derived reason. It has not been
set to zero before the own-exterior calculation. In particular (4.7) does
not assert $Kp=0$.

Let

\[
Q_b=\int_\Gamma(b\cdot\nu)|q|^2,
\quad J=\int_\Gamma(\delta j_K+\kappa j_d),
\quad M_{DK}=kW_K-J.
\tag{4.8}
\]

The real part of (4.6) is

\[
\frac12\int_\Gamma(X_T\delta-d_T\kappa)|q|^2
=-\frac12Q_b.
\]

Here the symmetric second fundamental form cancels and

\[
X_T\delta-d_T\kappa=-(a\times d)\cdot\nu.
\tag{4.9}
\]

The imaginary part of (4.6) is $M_{DK}$. Consequently

\[
\boxed{Z=\frac{M_{DK}}2+\frac{iQ_b}{4}.}
\tag{4.10}
\]

On the sphere, this is also checked directly from

\[
K_Sw=b\cdot\omega,
\quad \operatorname{Re}\int w(K_SF_o)\overline {F_o}
=-\frac12\int(b\cdot\omega)|F_o|^2,
\]

and

\[
\int H\overline A=-ik\int w(K_SF_o)\overline {F_o}.
\]

In particular

\[
M_{DK}=\beta k\operatorname{Im}\int w(K_SF_o)\overline {F_o},
\quad Q_b=\beta k\int(b\cdot\omega)|F_o|^2.
\tag{4.11}
\]

There is a second direct source check of the entire complex mixed identity.
The field \(v_{DK}=\mathcal D KU\) is outgoing because
\(\mathcal D Kp=0\). Its far field is \(ik wH\), whose forward value is zero.
The actual complete wall trace is

\[
f_{DK}=ik\kappa q-\delta X_Tq-\kappa d_Tq
 +[h_\Gamma\delta\kappa-b\cdot\nu-\mathrm{II}(d_T,X_T)]q.
\tag{4.11a}
\]

Indeed \(d\cdot\nabla(KU)=(a\times d)\cdot\nabla U+
\nabla^2U(d,X)\), and the full normal/tangential Hessian decomposition
gives (4.11a). Since
\(d_T\kappa=b\cdot\nu+\mathrm{II}(d_T,X_T)\), integrating
\(\int f_{DK}\bar q\) once on the COMPLETE wall gives exactly the right
side of (4.6). Equation (2.1) for \(v_{DK}\) gives
\(\beta k\int wH\overline{F_o}\), the same complex right side as (4.4).
Thus both the transverse-force real part and the phase-current imaginary
part have been checked by a source-matched second-order derivative of the
same original field.

For the diagonal translation entry, (4.3)–(4.5) give

\[
\boxed{E_D=\int_\Gamma\delta(j_d-k|q|^2).}
\tag{4.12}
\]

For the diagonal rotation entry, expanding (4.5), using

\[
\operatorname{div}_\Gamma X_T=-h_\Gamma\kappa,
\]

and integrating once gives

\[
\boxed{E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}\int_\Gamma(K^2p)\overline q.}
\tag{4.13}
\]

The other source term is

\[
\operatorname{Im}\int_\Gamma\overline P\,\partial_\nu P=0,
\]

by Green inside the original material, since the entire field $P=Kp$
satisfies Helmholtz. Every component of the material is included. Explicitly,
with $z=x-o$,

\[
K^2p=[ik\{a(a\cdot d)-d\}\cdot z-k^2(b\cdot z)^2]p.
\tag{4.14}
\]

This source must also be kept under further differentiation: although
\(\mathcal D Kp=0\), the exact next commutator is
\[
\mathcal D K^2p=ik|a\times d|^2p.
\tag{4.14a}
\]
It follows by differentiating the polynomial in (4.14) along \(d\).
In particular the nonaxial calculation does not license a closure claim
that every iterated rotational derivative is annihilated by \(\mathcal D\).

Thus (4.13) uses only the original plane, its spatial derivatives, and the
actual original $q$. It requires no second incident direction. From (2.3),

\[
\int_\Gamma(K^2p)\overline q
=-c\,\overline{(K_S^2F_o)(d)},
\]

so the equivalent forward-source expression is

\[
E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}[\overline c(K_S^2F_o)(d)].
\tag{4.15}
\]

Both (4.13) and (4.15) retain the complete source contribution.

## 5. A strict comparison with the original forward loss

The full forward loss is

\[
\mathrm{Fwd}=\beta k\int_{S^2}w|F_o|^2
=\frac{k^2}{8\pi^2}\int(1-d\cdot\omega)|F|^2>0.
\tag{5.1}
\]

The strict inequality holds for every nonempty original obstacle. If $F=0$,
outgoing uniqueness gives $s=0$, contradicting the nonvanishing plane on
the wall. A nonzero continuous far field cannot be supported at one point.

The original $d$-force is

\[
Q_d:=\int_\Gamma\delta|q|^2=-\mathrm{Fwd}.
\tag{5.2}
\]

Moreover,

\[
E_D=\gamma k^2\int w^2|F_o|^2
=k\vartheta_D\mathrm{Fwd},
\qquad
\vartheta_D=\frac{\int w^2|F_o|^2}{2\int w|F_o|^2}.
\tag{5.3}
\]

Since $0\le w\le2$ and $w(2-w)>0$ away from $\{d,-d\}$,

\[
0<\vartheta_D<1.
\tag{5.4}
\]

This factor is proved for the unchanged full source and all its angular
channels; it is not a parameter containing an unbounded error. The exact
strict gap is

\[
\boxed{
\mathrm{Fwd}-\frac{E_D}{k}
=\gamma k\int[1-(d\cdot\omega)^2]|F_o|^2
=-\frac1k\int_\Gamma\delta j_d>0.}
\tag{5.5}
\]

Thus the complete wall transport moment satisfies

\[
\int_\Gamma(d\cdot\nu)
\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q)<0.
\tag{5.6}
\]

It is a phase-sensitive source constraint, separate from the pressure
moment (5.2). No sign for its contribution on a small wall portion follows.

The full Gram bound, now with its precise physical wall terms, is

\[
\boxed{M_{DK}^2+\frac{Q_b^2}{4}\le4E_DE_K
=4\vartheta_D k\mathrm{Fwd}\,E_K.}
\tag{5.7}
\]

Unlike the scalar torque equality, (4.12), (4.13), and (5.7) retain tangential
phase currents of the actual density. They are nevertheless consequences
of the original full source equations, not additional measured information.
Whether two-wall geometry forces an incompatible sign remains a separate
question.

## 6. The physical equality case: no nonaxial scattered rotation character

The following proof gives a source restriction beyond merely writing a
nonnegative abstract Gram form.

**Physical equality claim.** For any one obstacle satisfying Section 1, equality in
(5.7) occurs if and only if \(d\parallel a\) and the obstacle is invariant
under all rotations about the line \(o+\mathbb R a\). In that case \(H=0\),

\[
E_K=Z=0,\qquad E_D>0.
\]

In every other case the matrix (1.3) is positive definite. This is the equality assertion in part 3 of the statement.

Since \(A\ne0\), equality in its Cauchy–Schwarz determinant means

\[
K_SF_o=\zeta\,ik(1-d\cdot\omega)F_o
\tag{6.1}
\]

for some constant \(\zeta\in\mathbb C\). No angular spectral support has
been assumed. Integrating against \(\overline{F_o}\) on the COMPLETE
sphere, the left side is purely imaginary because \(K_S^*=-K_S\).
The right side has real part

\[
-k\,\operatorname{Im}\zeta\int w|F_o|^2.
\]

The integral is strictly positive by (5.1). Therefore

\[
\zeta\in\mathbb R.
\tag{6.2}
\]

Outgoing uniqueness on the original connected \(G\) now gives
\(Ks=\zeta\mathcal Ds\), or

\[
Ys=ik\zeta s,\qquad
Y_{\rm vec}=a\times(x-o)+\zeta d,\quad Y=Y_{\rm vec}\cdot\nabla.
\tag{6.3}
\]

The vector field underlying \(Y\) is a REAL affine Killing field. It has
a complete smooth flow on physical space.

Here is the crucial physical wall argument. If \(Y_{\rm vec}\cdot\nu\ne0\) at an
original boundary point, its flow from a sufficiently small wall patch,
for one sign of small time, maps diffeomorphically into an open part of
the OWN exterior. Along each such flow line, (6.3) and the smooth wall
trace \(s=-p\) give

\[
|s|=|p|=1.
\]

The phase rate \(k\zeta\) is real by (6.2), so the modulus is preserved.
Thus \(s\) has nonzero constant modulus on an open fluid set.

An outgoing Helmholtz field cannot have that property. On a small ball
inside the open set write \(s=e^{i\phi}\) with real smooth phase. Helmholtz
gives

\[
\Delta\phi=0,\qquad |\nabla\phi|^2=k^2,
\]

and hence

\[
0=\Delta|\nabla\phi|^2=2|\nabla^2\phi|^2.
\]

Thus \(s=e^{i(\xi\cdot x+c_0)}\) on that ball, with \(|\xi|=k\).
Interior real analyticity and connectedness extend this equality to all
of \(G\), contradicting outgoing decay. For completeness, interior
analyticity follows directly from Green representation on a small ball:
the kernels integrated on its boundary sphere are real analytic with
uniformly convergent local series at points strictly inside the sphere.
No boundary analyticity or physical continuation through material is used.

We conclude

\[
\kappa+\zeta\delta=0\quad\hbox{on the COMPLETE original wall}.
\tag{6.4}
\]

Meanwhile \(Ks=\zeta\mathcal Ds\), evaluated on that wall with the FULL
traces (1.2), gives

\[
(\kappa+\zeta\delta)q=Kp.
\tag{6.5}
\]

Combining (6.4) and (6.5), without dividing by \(q\), forces \(Kp=0\)
everywhere on \(\Gamma\). If \(a\times d\ne0\), the plane formula

\[
Kp=-ik[(a\times d)\cdot(x-o)]p
\]

puts the entire original boundary in the affine plane
\((a\times d)\cdot(x-o)=0\). This is impossible for a nonempty bounded open
material: the maximum and minimum of this nonconstant linear coordinate
on its compact closure occur on the boundary, so a constant boundary
coordinate would force the open material into that plane. Thus

\[
d\parallel a.
\tag{6.6}
\]

In the axial case the flow of \(Y\) in (6.3) rotates about \(o+\mathbb R a\)
and translates with constant axial velocity \(\zeta d\). Condition (6.4)
makes it tangent to the complete compact wall. Its flow therefore stays
on that wall for all real times: the intrinsic flow on a compact smooth
manifold is complete and agrees with the ambient affine flow. But the
axial coordinate of any orbit changes linearly at rate
\(\zeta(a\cdot d)\). Boundedness of the wall forces \(\zeta=0\).
Consequently \(Ks=0\) and \(X\) is tangent to the wall. The full rotation
flow preserves the wall and its material side, so \(D\) is invariant under
this exact rotation.

Conversely, if \(D\) is rotation invariant and \(d\parallel a\), the plane
is invariant under those rotations. Rotating the original solution and
using outgoing uniqueness gives \(Ks=0\). This yields \(H=0\) and the
claimed exceptional rank-one matrix. This proves the complete equality classification.

The same wall argument also proves a useful formulation of the source
rigidity. If for a real center \(o'\) and real number \(m\) the ACTUAL
scattered field satisfies

\[
[a\times(x-o')]\cdot\nabla s=im s,
\tag{6.7}
\]

then this real rotation is tangent to the entire wall. Tangentially
differentiating \(p+s=0\) gives
\(k\,d\cdot[a\times(x-o')]=m\) on the complete wall. Bounded nonempty
material again forces \(a\times d=0\), after which \(m=0\).
Tangency gives invariance of the complete wall under this rotation.
A continuous interior orbit cannot cross that invariant wall, and the
inverse flow gives equality of the rotated and original material.
Thus D is invariant about \(o'+\mathbb R a\). Thus the
nonaxial unit plane permits no scattered field with a single real
rotation character. Positive and negative \(m\), and the zero character,
are all included. The proof of the matrix claim above did not need to
project to any such channel.

In the exact cosine collar of accepted fact 8648267cb5989c98, the actual
second wall has

\[
\kappa_2=\sigma\tau\,\beta_\theta/N_\tau,\qquad
\beta_\theta=g'(\theta)\rho^4+O(\rho^6),\qquad
g(\theta)=\epsilon\cos(r\theta).
\]

Thus it is not invariant under this rotation, since \(g'\not\equiv0\).
The common radiation matrix for a hypothetical original pair in those
FULL accepted hypotheses is consequently positive definite even for
axial incidence. In particular

\[
M_{DK}^2+Q_b^2/4<4E_DE_K.
\tag{6.8}
\]

This is strictness for these two physical derived fields. It is not a sign for the torque or for the remaining wall.

## 7. A quantified original-wall mismatch in the exact accepted collar

This section uses fact 8648267cb5989c98 at its complete printed scope:
exact cosine walls, both possible angles and actual sides, full metric,
actual lower jet, strict slope, full-circle common-fluid sector, and no
other wall in the collar. It does not assert that general smooth X has
such a collar. Its established leading jet and normal formulas are used
as verified premises; no formal seed is substituted for the physical field.

Write $n_*\in\{3,6,\ldots\}$ for the actual least transverse order called

\[
q\quad\hbox{in part 4 of that accepted statement}.
\]

Keep its $\rho$, $\theta$, $R_c$, $\alpha$, $\sigma$, $\tau$,
and $\Gamma_2^s$. The actual normal derivative has

\[
q_2(\theta,\rho)=\rho^{n_*-1}Q(\theta)+O(\rho^{n_*}),
\qquad Q\not\equiv0,
\tag{7.1}
\]

uniformly with the derivatives used here. The leading $Q$ is a fixed
nonzero constant multiple of the accepted leading $A(\theta)$, because

\[
\partial_{\nu_2}U=-\sigma\tau n_*\cos(n_*\beta_0)
\rho^{n_*-1}A(\theta)+O(\rho^{n_*}),
\]

where $\beta_0=\alpha+(1-\tau)\pi/2$ and the cosine equals $+1$ or

\[
-1.
\]

The original surface area is

\[
dS_2=R_c(1+O(\rho))\,d\rho\,d\theta.
\]

Also

\[
\delta_0(\theta):=\delta_2(\theta,0)
=-\sigma[\sin\alpha\,d\cdot e_r(\theta)
                  +\cos\alpha\,a\cdot d].
\tag{7.2}
\]

The product $\delta_0Q$ is not identically zero. For nonaxial $d$, the
first factor is a nontrivial trigonometric polynomial with isolated zeros;
for axial $d$, it is the nonzero constant

\[
-\sigma\cos\alpha\,(a\cdot d).
\]

No quotient by this product is taken.

Define the exact local source mismatch of the two ACTUAL outgoing fields

\[
\mathcal B_s=\inf_{\zeta\in\mathbb C}
\int_{\Gamma_2^s}|f_K-\zeta f_D|^2dS.
\tag{7.3}
\]

It uses the wall values in (1.2), including $-Kp$, on the original wall.

There is a related source-domain obstruction that is important when using
this field in a boundary-control system. On the intersection circle
\(q_2=0\), while \(f_K=-Kp\) is nonzero at some circle points for nonaxial
\(d\). Thus \(f_K\) cannot be written as a smooth scalar normal velocity
times \(q_2\), even allowing a complex scalar function. It is the legitimate
outgoing derivative \(Ks_2\) with its inhomogeneous original-plane trace;
it is not a rotation shape control with the original plane term deleted.
The axial case has \(Kp=0\) and is treated separately below.

For nonaxial $d$,

\[
f_K=B_0(\theta)+O(\rho),\qquad
B_0=-Kp|_{\rho=0},
\]

while

\[
f_D=-\rho^{n_*-1}\delta_0Q+O(\rho^{n_*}).
\]

On the circle

\[
\|B_0\|_{L^2(d\theta)}^2
=\pi k^2R_c^2|a\times d|^2.
\tag{7.4}
\]

Let $m=n_*-1\ge2$. The exact minimization formula

\[
\mathcal B_s=
\|f_K\|_{L^2(\Gamma_2^s)}^2
-\frac{|\langle f_K,f_D\rangle_{L^2(\Gamma_2^s)}|^2}
       {\|f_D\|_{L^2(\Gamma_2^s)}^2}
\tag{7.5}
\]

and the three leading radial integrals give

\[
\mathcal B_s\ge
R_c s\|B_0\|_2^2\frac{m^2}{(m+1)^2}+O(s^2).
\tag{7.6}
\]

More precisely the leading subtraction contains

\[
\frac{2m+1}{(m+1)^2}
\frac{|\langle B_0,-\delta_0Q\rangle|^2}{\|\delta_0Q\|_2^2},
\]

which is at most that coefficient times $\|B_0\|_2^2$. Thus for every
sufficiently small $s>0$, depending on this actual fixed field,

\[
\boxed{
\mathcal B_s\ge
\frac{\pi k^2R_c^3}{2}
\frac{(n_*-1)^2}{n_*^2}|a\times d|^2s>0.}
\tag{7.7}
\]

The use of the exact minimization formula controls all $\zeta$, including
minimizers growing like $s^{-m}$; no remainder uniformity in an unbounded

\[
\zeta
\]

has been assumed.

For axial $d$, $P=Kp=0$, but the nonrotating second wall still gives

\[
\begin{aligned}
f_D&=\rho^{n_*-1}C_D(\theta)+O(\rho^{n_*}),
&C_D&=-\delta_0Q,\\
f_K&=\rho^{n_*+4}C_K(\theta)+O(\rho^{n_*+5}),
&C_K&=\sigma\tau g'(\theta)Q(\theta).
\end{aligned}
\tag{7.8}
\]

Both $C_D$ and $C_K$ are nonzero functions. For $m=n_*-1$ and

\[
\ell=n_*+4,
\]

the same minimization gives the lower leading coefficient

\[
R_c\|C_K\|_2^2
\left[\frac1{2\ell+1}
-\frac{2m+1}{(m+\ell+1)^2}\right]
=\frac{25R_c\|C_K\|_2^2}
       {(2n_*+9)(2n_*+4)^2}.
\]

Therefore for all sufficiently small $s>0$,

\[
\boxed{
\mathcal B_s\ge
\frac{25R_c\|C_K\|_2^2}
 {2(2n_*+9)(2n_*+4)^2}s^{2n_*+9}>0.}
\tag{7.9}
\]

This supplies a local physical reason for the strict matrix in the axial
case too, with all radiation modes retained. These are estimates on the
complete small wall portion of the SAME field. They are not a short-arc
observability assertion or an arbitrary-data continuation bound.

They also expose a limit. A positive lower bound on $\mathcal B_s$ is a
boundary source mismatch, not by itself a numerical lower bound on

\[
E_K-|Z|^2/E_D
=\gamma\inf_\zeta\|H-\zeta A\|_2^2.
\tag{7.10}
\]

For this fixed two-dimensional outgoing span a finite boundary-to-far
comparison constant exists, by injectivity and finite dimensionality.
Defining that constant from the inverse radiation matrix would be
circular as a new quantitative estimate. No uniform or unproved bound on
it is inserted here. In particular (7.7)–(7.9) do not turn the collar
pressure into a global torque lower bound by shrinking $s$.

## 8. A genuine physical-source bound for the rotational norm

The norm introduced by (5.7) has an exact domain and source:

\[
E_K=\gamma\|F_{v_K,o}\|_2^2,
\qquad
v_K=Ks\text{ in the original }G,
\quad v_K|_\Gamma=\kappa q-Kp.
\]

It is not the norm of arbitrary cap data. Differentiating the actual
source representation (2.3) yields

\[
H(\omega)=ik\int_\Gamma
[(a\times\omega)\cdot(y-o)]e^{-ik\omega\cdot(y-o)}q(y)dS_y.
\]

Cauchy–Schwarz on the complete original wall, followed by the exact sphere
integral of a squared linear coordinate, gives

\[
\boxed{
E_K\le\frac{k^3}{12\pi}
\left(\int_\Gamma|a\times(y-o)|^2dS_y\right)
\|q\|_{L^2(\Gamma)}^2.}
\tag{8.1}
\]

Indeed

\[
\int_{S^2}|(a\times\omega)\cdot z|^2d\omega
=\frac{4\pi}{3}|a\times z|^2.
\]

The remaining density is the physical original response, explicitly

\[
q=\partial_\nu p-\Lambda_G(p|_\Gamma),
\tag{8.2}
\]

where $\Lambda_G$ is the complete outgoing own-exterior Dirichlet-to-Neumann
map with normal $\nu$. This map is well defined at the fixed real $k$
by exterior uniqueness; (8.2) is just the actual scattered boundary datum

\[
s|_\Gamma=-p.
\]

Thus (8.1) is an actual-source norm bound; it does not invert a resonant
interior single-layer operator or assume that arbitrary far fields control
arbitrary boundary densities. It has no generally small coefficient relative
to $\mathrm{Fwd}$. Replacing its right side by a collar quantity or by

\[
o(\mathrm{Fwd})
\]

would require a further original-pair estimate, absent here.

## 9. Use with the complete remainder and the exact first unpaid inequality

Now retain ALL hypotheses and notation of fact 8648267cb5989c98 for the
original equal-data pair. Its verified relation is

\[
W_K=T_K(s)+W_{K,\mathrm{rest}},\qquad
|T_K(s)|\le MsP_s,
\tag{9.1}
\]

Here the accepted (K4) identity is
\[
I_K=\int_{S_R}\overline u(\Lambda_{\rm out}-\Lambda_{\rm out}^*)Ku
 -2\operatorname{Re}\int_{S_R}(Ku)\overline{b_p}=-W_K,
\quad b_p=(\partial_R-\Lambda_{\rm out})p.
\]
This is the source pairing defined in part 6 of the statement and
retains the plane and radiation contributions. The $M$ on the right
of (9.1) is the accepted geometric constant. The mixed
wall functional from (4.8) is the distinct quantity

\[
M_{DK}:=kW_K-J.
\]

Combining (9.1) with the COMPLETE joint bound gives

\[
\boxed{
|kW_{K,\mathrm{rest}}-J|
\le kMsP_s+
\sqrt{4\vartheta_D k\mathrm{Fwd}\,E_K-Q_b^2/4}.}
\tag{9.2}
\]

Under the exact collar, the square-root term is strictly larger than

\[
|M_{DK}|,
\]

by Section 6. The expression under the root is nonnegative by (5.7).
Equations (4.13), (4.15), and (8.1) specify and bound its complete physical
rotational norm, with all $p$, $q_j$, whole-wall, and geometric factors
retained. Formula (9.2) is an explicit joint phase-current/source constraint
on the remaining wall, rather than a sourceless angular identity.

It has NOT established either

\[
W_{K,\mathrm{rest}}=O(sP_s),\qquad
W_{K,\mathrm{rest}}\ge0,
\]

or a conflicting lower bound for $|-I_K-W_{K,\mathrm{rest}}|$. The exact
uncontrolled companion is

\[
J=\int_{\Gamma_2}[\delta_2j_{K,2}+\kappa_2j_{d,2}],
\tag{9.3}
\]

together with the explicitly sourced $E_K$. The accepted collar controls
weighted $|q_2|^2$, not this whole-wall tangential current.

For the stated conditional forward consumer, reconstruct the complete stress current in the
one exterior using the extension $(\widetilde V,\widetilde a)$ equal to the
accepted local fields near the collar and to $(d,0)$ near infinity. Its
divergence is

\[
\begin{split}
B={}&[2\operatorname{sym}D\widetilde V
-(\operatorname{div}\widetilde V)I+\widetilde a I]
:\operatorname{Re}(\nabla U\otimes\nabla\overline U)\\
&+[k^2(\operatorname{div}\widetilde V-\widetilde a)
-\tfrac12\Delta\widetilde a]|U|^2.
\end{split}
\]

Integration on the complete own exterior, subtracting the accepted collar
identity, yields

\[
C(s)+L_j(s)=Q_d=-\mathrm{Fwd}.
\tag{9.4}
\]

Here $L_j$ includes the full finite deformation region and the COMPLETE
original wall with its own field. If only the extension changes, its
current difference vanishes near the collar and infinity; the divergence
theorem gives zero change in the combined volume and wall terms. Thus

\[
\Delta L_j=0,\qquad L_1=L_2.
\]

Neither invariance is a new separating estimate.

The strictly smaller, fully sourced loss in (5.3) suggests the concrete
new target

\[
\boxed{L_j(s)\ge-C(s)-E_D/k.}
\tag{9.5}
\]

If the complete two-wall geometry and source equations independently imply (9.5),
then (5.4) and (9.4) contradict each other. This is a conditional source-absorption target
with the proved factor $\vartheta_D<1$.
However (9.5) is NOT proved by the matrix positivity. Using (4.12), (5.2),
and (9.4) shows its exact equivalent wall target:

\[
L_j+C+E_D/k
=\frac1k\int_{\Gamma_j}\delta_j j_{d,j}\ge0.
\tag{9.6}
\]

The original-source calculation (5.5) makes this same quantity strictly
negative. Thus (9.6) names the required NEW two-wall sign, not a consequence
of the source equation. No assumed positivity of it is hidden in the
derivation. The displayed identities give the stated conditional criterion and mixed constraint (9.2); the opposite lower estimate is not asserted.

There is also an exact limitation of the strict individual matrix in the
JOINT two-wall comparison. With \(Z\) as in (1.3), the matrix

\[
\mathsf R=
\begin{pmatrix}
E_D&Z\\ \overline Z&E_K
\end{pmatrix}
\]

represents
\(\gamma\|c_D A+c_KH\|_2^2=c^*\mathsf R c\)
for coefficient columns \(c=(c_D,c_K)^T\).
The radiation norm of the difference of derivative combinations on the
two original exteriors is exactly

\[
\gamma\|(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H\|_2^2
=
\begin{pmatrix}c_1\\c_2\end{pmatrix}^{*}
\begin{pmatrix}\mathsf R&-\mathsf R\\-\mathsf R&\mathsf R\end{pmatrix}
\begin{pmatrix}c_1\\c_2\end{pmatrix}.
\tag{9.7}
\]

Under the exact cosine hypotheses the individual matrix is positive
definite, but (9.7) still has the full two-dimensional diagonal kernel
\(c_1=c_2\). The matching spatial derivatives of the SAME original field
occupy precisely that kernel. Thus positive definiteness of the individual
matrix cannot be used to assert injectivity of the whole joint wall system.
The original wall conditions (1.2), not just radiation positivity, must
enter any new contrary estimate.


## 10. Exact details for the local expansion and complete finite load

This section supplies details at the two places where the preceding
proof uses the accepted collar or a compact deformation.

The collar application is only part 5 of the statement, with every
hypothesis displayed there. Fact 8648267cb5989c98 supplies the actual
analytic germ, its least order n_*, its leading meridian harmonic and
the complete metric/normal/pressure identities. In its statement
"q" denotes this least order; it is n_* here and never the wall density.
Its coefficient A is A_0 here. The H of the metric is H_c and the H of
the radiation matrix is K_SF_o. These different objects are not identified.

To derive the angular expansion directly, divide xi_2 by
e^{i alpha}t and use the Taylor inverse of xi+i a_1 xi^4. Since
exp(3i alpha)=eta is real, this gives
xi_2=e^{i alpha}t[1+iD_geo t^3+ig(theta)t^4+O(t^6)].
The remainder is analytic in t and theta on a full-circle tube,
uniformly with the theta derivatives used here. Hence
rho=|t|(1+O(t^6)), t=tau rho+O(rho^7), and
beta_tau=beta_0+tau D_geo rho^3+g(theta)rho^4+O(rho^6).
Consequently beta_theta=g'(theta)rho^4+O(rho^6),
1/N_tau=rho(1+O(rho^3)), and
kappa_2=sigma tau g'(theta)rho^5+O(rho^7).
The exact physical normal at rho=0 is
nu_2=-sigma(sin(alpha)e_r+cos(alpha)a).
These formulas prove (7.1), (7.2) and (7.8), with the accepted actual
jet and full metric, for both tau and both sigma. The angular function
Q is nonzero because cos(n_*beta_0)=+1 or -1 and A_0 is nonzero.
The zeros of g' are isolated; any continuous Q that is nonzero somewhere
is nonzero on an interval. Therefore ||g'Q||_2>0. The same reasoning
proves ||delta_{00}Q||_2>0, since delta_{00} is either a nonzero
constant or a nonzero trigonometric polynomial with isolated zeros.
In particular neither positive leading coefficient uses division at
a critical point.

For additional precision in (7.5), use the inner product
<f,g>=int f conjugate(g), linear in its first slot. If
f_D=rho^m C_D+O(rho^{m+1}) and
f_K=rho^ell C_K+O(rho^{ell+1}), in the actual measure
R_c(1+O(rho))d rho d theta, then
||f_D||^2=R_c||C_D||^2 s^{2m+1}/(2m+1)+O(s^{2m+2}),
||f_K||^2=R_c||C_K||^2 s^{2ell+1}/(2ell+1)+O(s^{2ell+2}),
<f_K,f_D>=R_c<C_K,C_D>s^{m+ell+1}/(m+ell+1)
                                              +O(s^{m+ell+2}).
The denominator has a strictly positive leading coefficient. Taking
the quotient in (7.5), and then applying
|<C_K,C_D>|^2<=||C_K||^2||C_D||^2, gives the leading positive difference
R_c||C_K||^2[(2ell+1)^-1-(2m+1)/(m+ell+1)^2].
In the nonaxial case ell=0, C_K=B_0 and m=n_*-1, so this difference is
R_c||B_0||^2 m^2/(m+1)^2. In the axial case ell=m+5 it is
25R_c||C_K||^2/[(2n_*+9)(2n_*+4)^2].
Half of each positive leading coefficient is a lower bound for all
s below a fixed positive threshold. This proves the stated constants,
including infima with unbounded minimizing zeta. The circle value
B_0=-ik R_c(d·e_theta)p gives
||B_0||^2=pi k^2R_c^2|a cross d|^2.

For the finite load, the precise variable-scalar current is
T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
-(1/2)|U_j|^2 grad a_tilde, as in the statement. Differentiation using
Delta U_j=-k^2U_j gives exactly the displayed B(U_j); the two
grad a_tilde·grad|U_j|^2 contributions cancel. On every complete
original wall the scalar terms vanish and T(U_j)nu_j=|q_j|^2nu_j.
Outside the deformation region V_tilde=d and a_tilde=0, so B(U_j)=0.
The divergence theorem on the full own exterior truncated by S_R gives
int_{S_R}(T(U_j)d)·omega
 =int_{G_j intersect B_R}B(U_j)+int_Gamma_j(V_tilde·nu_j)|q_j|^2.
The constant-translation stress is divergence-free on the same own
exterior and has wall value (d·nu_j)|q_j|^2, so the left side equals
Q_d. Subtract the accepted identity
C(s)=P_s+int_Omega_s B(U) to obtain C(s)+L_j(s)=Q_d=-Fwd.
Only U_j on its own exterior is used, and Omega_s lies in E.

Such a multiplier extension exists: the physical vector associated to
rho partial_rho is the meridian vector whose complex coordinate is
mathfrak F'(xi)xi with xi=mathfrak F^{-1}(X_c+iY_c). It is smooth
through rho=0 and periodic in theta. Extend it inside a slightly larger
tube and multiply by a real smooth cutoff equal to one near the closed
collar, then interpolate with d; extend a_sigma with the same cutoff.
This alters no field or wall. For two choices the difference current
vanishes near the collar and near infinity. Its integrated divergence
therefore equals minus the complete difference wall term; subtracting
the zero collar integral proves delta L_j=0. Independence of R follows
from B=0 outside the deformation region. Equality of the common F and
common collar gives L_1=L_2. No inference about fields in hidden fluid
appears. Substitution of E_D=int delta j_d-kQ_d gives (9.6).

The joint block identity is simply the squared norm of the difference
of the two physical far-field combinations, with Rmat's stated
off-diagonal convention. A positive definite Rmat annihilates that
difference exactly when c_1-c_2=0. Thus the diagonal complex
two-dimensional kernel remains. This finishes all assertions, including
the explicit scope and conditional nature of the remaining consumer.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify its cited sources, and write the verdict JSON to the specified path.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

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
/bin/bash -lc 'cat ../fact_graph/facts/8648267cb5989c98.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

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
/bin/bash -lc "rg -n 'Theta|e_rho|CB|N/X|FF4' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "rg -n -i -C 3 'do not cite|withdraw|CWGLS|Hunter|Chandler|Liu' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
125-
126-Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.
127-
128:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
129-
130-Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.
131-

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The collar predecessor states the needed identities under the hypotheses retained here. The arXiv searches did not locate the cited analytic results, so I’m checking the original publications for their statements, normal conventions, and regularity assumptions.

web search: 
exec
/bin/bash -lc "sed -n '1,280p' ../fact_graph/facts/8648267cb5989c98.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc "sed -n '1,180p' ../fact_graph/facts/24e75b775030b033.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

web search: Chandler-Wilde Graham Langdon Spence 2012 Theorem 2.10 bounded Lipschitz open set connected exterior k>0 H^{1/2} unique exterior Helmholtz Sommerfeld solution ...
web search: 
web search: John K. Hunter Notes on Partial Differential Equations 2014 Theorem 4.30 4.31 bounded C^{k+2} boundary uniformly elliptic H^{k+2} estimate weak H_0^1 solution
web search: 
web search: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf
web search: 
web search: 'Theorem 2.10.'
web search: 
web search: 
codex
The original sources support the analytic inputs, including disconnected material with a connected exterior. The Green identities and mixed matrix entry have consistent signs and constants so far. I’m checking the equality classification next, then the collar estimates.

codex
The wall-flow argument supports the claimed equality classification. The two collar mismatch bounds also have the stated constants, and the exact minimization formula handles constants that grow as the collar shrinks. I’m finishing the complete-wall remainder and joint quadratic-form checks.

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

codex
The complete-wall remainder and joint matrix identity also check out. The proof retains the diagonal kernel and leaves the proposed lower estimate conditional. I’m writing the report with a “correct” verdict and no recorded errors or gaps.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..16676cfc8044af3472cea6bfb5454604ae0ec7f3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof Sections 0–10 sequentially using text-only reasoning. No critical errors, gaps, or hard-prohibition violations were found. After arXiv theorem searches returned no matching citations, the stated analytic inputs were confirmed in the original sources: CWGLS2012, equation (2.9), Lemmas 2.5–2.6, Theorems 2.10, 2.20–2.21, 2.27 and Corollary 2.28(i) ([author manuscript](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)); and Hunter's June 2014 Theorems 4.30–4.31 ([author notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)). Their hypotheses and conventions support the applications, including disconnected material with connected exterior. The cited statement of fact 8648267cb5989c98 was read, its full collar hypotheses match the application, and no prohibited conditional narrowing is inherited. The source representations, distributional sign, centered far-field phases, Green flux constants, force and torque identities, normal traces, mixed entry Z, and retained K^2p contribution are consistent. The strict forward comparison follows from the nonzero smooth far field. The wall-flow and constant-modulus argument establishes the complete equality and rotation-character classifications without dividing by the wall density. The collar expansions and exact Hilbert-space minimization give both stated mismatch constants, including minimizers unbounded as s decreases. The original-source upper bound has the stated constant. The complete stress divergence establishes the finite remainder identities and extension independence; the joint quadratic form has precisely the stated diagonal kernel. The final lower estimate remains expressly conditional, and no general uniqueness conclusion or identification of bounded common-fluid components is used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..16676cfc8044af3472cea6bfb5454604ae0ec7f3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof Sections 0–10 sequentially using text-only reasoning. No critical errors, gaps, or hard-prohibition violations were found. After arXiv theorem searches returned no matching citations, the stated analytic inputs were confirmed in the original sources: CWGLS2012, equation (2.9), Lemmas 2.5–2.6, Theorems 2.10, 2.20–2.21, 2.27 and Corollary 2.28(i) ([author manuscript](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)); and Hunter's June 2014 Theorems 4.30–4.31 ([author notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)). Their hypotheses and conventions support the applications, including disconnected material with connected exterior. The cited statement of fact 8648267cb5989c98 was read, its full collar hypotheses match the application, and no prohibited conditional narrowing is inherited. The source representations, distributional sign, centered far-field phases, Green flux constants, force and torque identities, normal traces, mixed entry Z, and retained K^2p contribution are consistent. The strict forward comparison follows from the nonzero smooth far field. The wall-flow and constant-modulus argument establishes the complete equality and rotation-character classifications without dividing by the wall density. The collar expansions and exact Hilbert-space minimization give both stated mismatch constants, including minimizers unbounded as s decreases. The original-source upper bound has the stated constant. The complete stress divergence establishes the finite remainder identities and extension independence; the joint quadratic form has precisely the stated diagonal kernel. The final lower estimate remains expressly conditional, and no general uniqueness conclusion or identification of bounded common-fluid components is used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and proof Sections 0–10 sequentially using text-only reasoning. No critical errors, gaps, or hard-prohibition violations were found. After arXiv theorem searches returned no matching citations, the stated analytic inputs were confirmed in the original sources: CWGLS2012, equation (2.9), Lemmas 2.5–2.6, Theorems 2.10, 2.20–2.21, 2.27 and Corollary 2.28(i) ([author manuscript](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)); and Hunter's June 2014 Theorems 4.30–4.31 ([author notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)). Their hypotheses and conventions support the applications, including disconnected material with connected exterior. The cited statement of fact 8648267cb5989c98 was read, its full collar hypotheses match the application, and no prohibited conditional narrowing is inherited. The source representations, distributional sign, centered far-field phases, Green flux constants, force and torque identities, normal traces, mixed entry Z, and retained K^2p contribution are consistent. The strict forward comparison follows from the nonzero smooth far field. The wall-flow and constant-modulus argument establishes the complete equality and rotation-character classifications without dividing by the wall density. The collar expansions and exact Hilbert-space minimization give both stated mismatch constants, including minimizers unbounded as s decreases. The original-source upper bound has the stated constant. The complete stress divergence establishes the finite remainder identities and extension independence; the joint quadratic form has precisely the stated diagonal kernel. The final lower estimate remains expressly conditional, and no general uniqueness conclusion or identification of bounded common-fluid components is used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..16676cfc8044af3472cea6bfb5454604ae0ec7f3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof Sections 0–10 sequentially using text-only reasoning. No critical errors, gaps, or hard-prohibition violations were found. After arXiv theorem searches returned no matching citations, the stated analytic inputs were confirmed in the original sources: CWGLS2012, equation (2.9), Lemmas 2.5–2.6, Theorems 2.10, 2.20–2.21, 2.27 and Corollary 2.28(i) ([author manuscript](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)); and Hunter's June 2014 Theorems 4.30–4.31 ([author notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)). Their hypotheses and conventions support the applications, including disconnected material with connected exterior. The cited statement of fact 8648267cb5989c98 was read, its full collar hypotheses match the application, and no prohibited conditional narrowing is inherited. The source representations, distributional sign, centered far-field phases, Green flux constants, force and torque identities, normal traces, mixed entry Z, and retained K^2p contribution are consistent. The strict forward comparison follows from the nonzero smooth far field. The wall-flow and constant-modulus argument establishes the complete equality and rotation-character classifications without dividing by the wall density. The collar expansions and exact Hilbert-space minimization give both stated mismatch constants, including minimizers unbounded as s decreases. The original-source upper bound has the stated constant. The complete stress divergence establishes the finite remainder identities and extension independence; the joint quadratic form has precisely the stated diagonal kernel. The final lower estimate remains expressly conditional, and no general uniqueness conclusion or identification of bounded common-fluid components is used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and proof Sections 0–10 sequentially using text-only reasoning. No critical errors, gaps, or hard-prohibition violations were found. After arXiv theorem searches returned no matching citations, the stated analytic inputs were confirmed in the original sources: CWGLS2012, equation (2.9), Lemmas 2.5–2.6, Theorems 2.10, 2.20–2.21, 2.27 and Corollary 2.28(i) ([author manuscript](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)); and Hunter's June 2014 Theorems 4.30–4.31 ([author notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)). Their hypotheses and conventions support the applications, including disconnected material with connected exterior. The cited statement of fact 8648267cb5989c98 was read, its full collar hypotheses match the application, and no prohibited conditional narrowing is inherited. The source representations, distributional sign, centered far-field phases, Green flux constants, force and torque identities, normal traces, mixed entry Z, and retained K^2p contribution are consistent. The strict forward comparison follows from the nonzero smooth far field. The wall-flow and constant-modulus argument establishes the complete equality and rotation-character classifications without dividing by the wall density. The collar expansions and exact Hilbert-space minimization give both stated mismatch constants, including minimizers unbounded as s decreases. The original-source upper bound has the stated constant. The complete stress divergence establishes the finite remainder identities and extension independence; the joint quadratic form has precisely the stated diagonal kernel. The final lower estimate remains expressly conditional, and no general uniqueness conclusion or identification of bounded common-fluid components is used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..16676cfc8044af3472cea6bfb5454604ae0ec7f3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T185729Z_5cd392a9313a/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof Sections 0–10 sequentially using text-only reasoning. No critical errors, gaps, or hard-prohibition violations were found. After arXiv theorem searches returned no matching citations, the stated analytic inputs were confirmed in the original sources: CWGLS2012, equation (2.9), Lemmas 2.5–2.6, Theorems 2.10, 2.20–2.21, 2.27 and Corollary 2.28(i) ([author manuscript](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)); and Hunter's June 2014 Theorems 4.30–4.31 ([author notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)). Their hypotheses and conventions support the applications, including disconnected material with connected exterior. The cited statement of fact 8648267cb5989c98 was read, its full collar hypotheses match the application, and no prohibited conditional narrowing is inherited. The source representations, distributional sign, centered far-field phases, Green flux constants, force and torque identities, normal traces, mixed entry Z, and retained K^2p contribution are consistent. The strict forward comparison follows from the nonzero smooth far field. The wall-flow and constant-modulus argument establishes the complete equality and rotation-character classifications without dividing by the wall density. The collar expansions and exact Hilbert-space minimization give both stated mismatch constants, including minimizers unbounded as s decreases. The original-source upper bound has the stated constant. The complete stress divergence establishes the finite remainder identities and extension independence; the joint quadratic form has precisely the stated diagonal kernel. The final lower estimate remains expressly conditional, and no general uniqueness conclusion or identification of bounded common-fluid components is used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
124,474
{
  "verification_report": {
    "summary": "Verified the statement and proof Sections 0–10 sequentially using text-only reasoning. No critical errors, gaps, or hard-prohibition violations were found. After arXiv theorem searches returned no matching citations, the stated analytic inputs were confirmed in the original sources: CWGLS2012, equation (2.9), Lemmas 2.5–2.6, Theorems 2.10, 2.20–2.21, 2.27 and Corollary 2.28(i) ([author manuscript](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)); and Hunter's June 2014 Theorems 4.30–4.31 ([author notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)). Their hypotheses and conventions support the applications, including disconnected material with connected exterior. The cited statement of fact 8648267cb5989c98 was read, its full collar hypotheses match the application, and no prohibited conditional narrowing is inherited. The source representations, distributional sign, centered far-field phases, Green flux constants, force and torque identities, normal traces, mixed entry Z, and retained K^2p contribution are consistent. The strict forward comparison follows from the nonzero smooth far field. The wall-flow and constant-modulus argument establishes the complete equality and rotation-character classifications without dividing by the wall density. The collar expansions and exact Hilbert-space minimization give both stated mismatch constants, including minimizers unbounded as s decreases. The original-source upper bound has the stated constant. The complete stress divergence establishes the finite remainder identities and extension independence; the joint quadratic form has precisely the stated diagonal kernel. The final lower estimate remains expressly conditional, and no general uniqueness conclusion or identification of bounded common-fluid components is used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
