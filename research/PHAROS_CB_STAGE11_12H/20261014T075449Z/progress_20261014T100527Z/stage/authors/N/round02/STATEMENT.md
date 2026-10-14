# Actual current-weighted source, full outgoing phase split, and quotient entrance

AUTHOR_UNVERIFIED intermediate statement. Worker stage11r2n, round02,
stage 20261014T075449Z. No native submission or accepted new fact.

Fix k>0, d in S^2 and p(x)=exp(ik d.x), coefficient one, before choosing
nonempty bounded original materials D_-,D_+ in R^3 with closure(D_-)
compactly contained in D_+. Require path-connected material, connected
complete smooth one-sided embedded boundary Gamma_j, and connected own
exterior G_j for each j. Suppose the actual outgoing sound-soft fields
U_j=p+s_j have equal complete complex FF4 far fields P_far, where
s_j(R omega)=exp(ikR)P_far(omega)/(4pi R)+O(R^-2).
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, U=U_-,
q=partial_nu- U, r=partial_nu+ U, with nu_j the material-outward normal.
Then U=0 on both full walls and is smooth on the closed shell, as in
accepted fact ccec61f8b1a236b2. Let rho=|U|, theta=arg U circle valued,
beta=grad theta, J=rho^2 beta, a=rho|beta|^2 and mu=rho a off U=0,
with a=mu=0 there. The accepted amplitude statement a47c11bc04d476f2 is

 L rho_tilde=a dx+2|a_R|H^2|R+|q|dS_Gamma-+|r|dS_Gamma+,

where tilde means zero extension, R is the complete regular interior
nodal-sheet locus, and a_R is either oriented normal derivative of U.
No extra amplitude measure lies on other nodal or wall-critical strata.
R can be empty. Write alpha_R=arg a_R, alpha_-=arg q, alpha_+=arg(-r)
where the density is nonzero; density-zero terms are assigned zero.

Let E=ker(-Delta_Dirichlet-k^2) be the ENTIRE complex shell eigenspace.
For w=a or mu let P_w be conditional expectation onto functions of theta
in L^2(w dx), and choose e_w in E minimizing ||(I-P_w)(p-e)||_w. Define

 g_w=p-e_w, phi_w=P_w g_w, psi_w=g_w-phi_w(theta),
 f_w=w psi_w, F_w(z)=int f_w conjugate(z),
 delta_w^2=int w|psi_w|^2.

Use Q(v,z)=int(grad v.grad conjugate(z)-k^2 v conjugate(z)), linear
first. Let R_-s be the actual outgoing solution of Lv=-s on G_- with
zero complete inner trace, constructed by the free outgoing potential
minus its inner Dirichlet correction. Its bilinearly symmetric Green
kernel is G_-, with L_xG_-=-delta_y. Set v_w=R_-f_w, let A_w be its
FF4 far field, t_w its outer trace, and q_w^v,r_w^v its material-normal
conormals. Lambda_+ denotes the complete outgoing outer normal map.
The analytic and full spectral tools used are those explicitly scoped
in ccec61f8b1a236b2, a47c11bc04d476f2 and 2abf707933a28273.

The proposed intermediate conclusions are as follows.

1. Both minimizers exist uniquely, their residuals are bounded, and
delta_w^2>0. They satisfy F_w(E)=0, theta_*(f_w dx)=0, F_w(p)=delta_w^2.
One has theta_*(mu dx)=kappa dt with kappa=(2pi)^(-1)int mu>0. For
smooth bounded v, phi=P_mu v is H^1 on the circle, and

 phi'=P_mu(beta.grad v/|beta|^2),
 int rho^2 grad(v-phi(theta)).grad conjugate(phi(theta))=0.

The denominator-zero set has mu-measure zero. In particular

 delta_mu^2=int rho^2|grad psi_mu|^2
 +kappa int_S1(|phi_mu'|^2-|phi_mu|^2)
 -int_Omega|g_mu|^2|grad rho|^2.

This is a bounded-test form identity. Neither v_mu/rho nor e/rho for
arbitrary e in E is asserted to belong to its form domain.

2. The exact transfer from the unchanged original a-source is

 xi=(e_a-e_mu)+(phi_a-phi_mu)(theta),
 f_mu=rho f_a+mu xi,
 v_mu=R_-(rho f_a)+R_-(mu xi).

If M_a=rho_tilde v_a on G_-, the complete H^-1 commutator source is

 C_a=div(v_a grad rho_tilde)+grad rho_tilde.grad v_a,
 v_mu=M_a+R_-(C_a+mu xi).

Its full volume/surface expression, with Sobolev traces against the
positive amplitude measure, is

 C_a=[2 grad rho.grad v_a+(a-k^2rho)v_a]dx
     +2|a_R|v_a H^2|R+|r|t_a dS_Gamma+.

The omitted inner expression has been evaluated as |q|trace_-v_a=0.
No separate H^-1 bound for each interior summand is asserted. The
combined source is H^-1. At any interior point or on Gamma_+ the literal
bounded-source kernel formula is

 v_mu(z)=int G_-(z,y)[rho f_a+mu xi](y)dy.

The complete original-plane return is
<q_mu^v,p>_-=delta_mu^2-A_mu(d), with r_mu^v=Lambda_+t_mu.
In particular the transfer is not multiplication of the old response.

3. Put v=v_mu, A=A_mu, t=t_mu and P=P_mu. The phase forcing for the
actual response is the bounded covariance

 c=kappa P(rho psi_mu)
  =kappa[P(rho g_mu)-(P rho)(P g_mu)],
 c dt=theta_*(rho f_mu dx), c_hat_(+1)=c_hat_(-1)=0.

For N_v=theta_*(a v dx), the complete direct phase row is

 N_v''+N_v=-c dt-theta_*sigma_v-W_v,
 <theta_*sigma_v,h>=int_R|a_R|v[h(alpha_R)+h(alpha_R+pi)],
 <W_v,h>=int_Gamma+|r|t h(alpha_+).

It is exactly scalar Green testing against rho h(theta), not a separate
vanishing relation. All sheet, outer, and first-mode terms are retained.

Use h_hat_n=(2pi)^(-1)int_0^(2pi)h(t)exp(-int)dt. Choose
eta_hat_n=c_hat_n/[kappa(n^2-1)] for n!=+1,-1 and eta_hat_(+1)
=eta_hat_(-1)=0. Then eta is W^(2,infinity). With

 w_H=rho eta(theta),
 sigma_eta=|a_R|[eta(alpha_R)+eta(alpha_R+pi)]H^2|R,
 s_H=(a/kappa)c(theta)dx-sigma_eta, F_H=F_(s_H),
 F_T=F_mu-F_H, q_H=|q|eta(alpha_-), r_H=-|r|eta(alpha_+),
 Z_H=int_Gamma+ G_-(.,y)r_H(y)dS_y,
 z=trace_+ Z_H, B=its FF4 far field,

both s_H and f_mu-s_H annihilate ALL E and their actual responses are

 v_H=R_-s_H=(w_H)_ext-Z_H,
 v_T=R_-(f_mu-s_H)=v-(w_H)_ext+Z_H.

The extension is zero into G_+, with its full normal jump retained.
Their far fields are -B,A+B. For every H^1 circle h,
Q(v-w_H,rho h(theta))=0. If C=Q(w_H,w_H), then
C=2pi kappa sum_n(n^2-1)|eta_hat_n|^2, including the negative constant
mode. No positivity is asserted for that complete form. The exact
canonical mixed work satisfies

 F_H(rho psi_mu)=0,
 F_T(rho psi_mu)=int rho mu|psi_mu|^2>0.

Set alpha=k/(8pi^2), gamma=k/(16pi^2),
J_H=-int_Gamma+ r_H conjugate(z),
T_H=int_Gamma+ r_H conjugate(t),
K_H=conjugate(T_H)-i alpha int_S2 A conjugate(B), M=F_mu(v).
Then Im J_H=gamma||B||^2 and the ENTIRE source/response matrix is

 [F_i(v_j)]_(i,j=H,T)
 =[[C-J_H,J_H-T_H],[J_H-K_H,M-C+T_H+K_H-J_H]].

Its Hermitian imaginary part is minus the complete radiation Gram
matrix. If A=0, it becomes [[C-J_H,J_H],[J_H,D-J_H]] with
D=Q(v-w_H,v-w_H) real, without a sign assertion. Moreover
J_H=0 iff B=0 iff r_H lies in {r_e:e in E}, retaining every resonance.
Changing a shell representative by any e in E changes Z_H by its
compact extension and leaves the actual response unchanged.

For R_H^-=int_Gamma-|q|eta(alpha_-)conjugate(p),
R_H^+=int_Gamma+|r|eta(alpha_+)conjugate(p), and C_H=F_H(p)=R_H^-+R_H^+,
the actual outgoing inner-plane returns are C_H+B(d) and
delta_mu^2-A(d)-C_H-B(d). Their sum is the unchanged actual return.

4. For epsilon>0 let b_epsilon=sqrt(rho^2+epsilon^2) and
m_epsilon=(|J|^2+epsilon^2|grad U|^2)/(rho^2+epsilon^2)+k^2epsilon^2.
On the ENTIRE shell, with all nodal and wall-critical strata included,

 int b_epsilon^2|grad(v/b_epsilon)|^2
 -int m_epsilon|v/b_epsilon|^2
 =Q(v,v)=F_mu(v)+int_Gamma+ (Lambda_+t)conjugate(t).

Here F_mu(v)=int rho f_a conjugate(v)+int mu xi conjugate(v).
The outer conormal is not zero. Pointwise m_epsilon->mu off U=0 does
not justify passing the singular quotient integral to its limit.

5. Let Z_0 be a CHOSEN compact actual rank-two interior nodal arc,
away from walls and other strata. In arclength s and orthonormal normal
coordinates (X,Y), suppose the actual first Taylor term is
U=e^(i alpha_0(s))[a_1(s)X+i b_1(s)Y]+O(X^2+Y^2), a_1,b_1>0.
For v_0(s)=v(gamma(s)), both original positive quotient quantities on a
punctured Euclidean tube epsilon<sqrt(X^2+Y^2)<r_*, with fixed r_*>0,
have logarithmic term

 log(r_*/epsilon) int_Z0 pi(a_1/b_1+b_1/a_1)|v_0|^2 ds.

Their local finiteness is equivalent to v_0=0. Their signed circular-tube
limit is Q_T0(v,v) minus the COMPLETE outer-tube/endcap flux
int |v|^2 partial_n log rho, plus 2pi int_Z0|v_0|^2. The full smooth
regulator has the same outer/endcap limit without this last term; its
filled core pays the difference. Removing rho=epsilon instead has
inner flux coefficient pi(a_1/b_1+b_1/a_1). These finite parts depend
on the specified regulator and do not confer form-domain membership.

For every interior z or z on Gamma_+, define k_z(y)=conjugate G_-(z,y)
in L^2(mu dx), V_mu=E+{h(theta)}, and let Pi_V be its orthogonal
projection. The literal source moment is

 v_mu(z)=<psi_mu,(I-Pi_V)k_z>_mu
        =int G_-(z,y)[rho f_a+mu xi](y)dy.

This PARTICULAR moment must vanish on Z_0 for local weighted finiteness.
It is not evaluated by U(z)=0 or F_mu(E)=0. The statement does not
assert that such an arc always exists or that this moment is nonzero.

6. On every compact outer patch Sigma with r!=0, inward distance n gives

 int_{Sigma,epsilon<n<n0}rho^2|grad(v/rho)|^2
  =epsilon^-1 int_Sigma|t|^2+O(log(1/epsilon)),
 int_{Sigma,0<n<n0}mu|v/rho|^2<infinity.

Consequently finite global weighted gradient energy of v_mu/rho forces
t_mu=0 on the WHOLE outer wall, by density of {r!=0} and continuity,
and hence A_mu=0 and r_mu^v=0 by exterior uniqueness. This actual-source
necessary implication needs no rank-two arc. Nonradiation alone does
not pay all interior nodal or wall-critical domain conditions. In the
smooth full-shell regulator, both positive quantities instead carry
the same leading outer-layer cost (pi/(4epsilon))int_Sigma|r||t|^2.

The first unpaid physical input remains a bound or vanishing theorem for
the particular residual Green moments on the complete outer wall and
the relevant nodal strata, or a bound for all retained finite-part terms.
No such bound, opposite inner-plane return, excluded original pair, or
general N/X/CB/SC uniqueness theorem is claimed. No physical field,
frequency, incident normalization, geometry or measurement is changed.
