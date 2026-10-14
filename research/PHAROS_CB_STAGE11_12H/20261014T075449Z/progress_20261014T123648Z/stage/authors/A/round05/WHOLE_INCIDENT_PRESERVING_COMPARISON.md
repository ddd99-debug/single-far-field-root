# Incident-preserving smoothing and the complete radial Green consumer

Stage 20261014T075449Z, author A, controlled round05.
Execution backend: PHAROS. AUTHOR_UNVERIFIED throughout this manuscript.
ZERO fact_submit; no independent review or acceptance is asserted.

Fix k>0 and d in S^2 before two original CB obstacles D_i. Each material
is nonempty, bounded and path connected; each entire boundary Gamma_i
is connected, compact, one-sided, embedded and C-infinity; each own
exterior G_i=R^3 minus closure(D_i) is connected. The original fields
U_i=p+s_i, p(x)=exp(ik d.x) with coefficient one, solve
(Delta+k^2)U_i=0 in G_i, vanish on all Gamma_i, and s_i are outgoing.
Assume their complete complex FF4 far fields are equal. Equality of
fields is used only in the unbounded common component E. Write
L=Delta+k^2, q_i=partial_nu_i U_i with the material-outward normal,
mu_i=q_i delta_Gamma_i, and W_i for the zero extension through D_i.
The accepted complete source convention is edce6d1507222d53(1):

    W_i=p-S mu_i, LW_i=mu_i, S=Phi_k*, Phi_k=e^(ik|x|)/(4pi|x|).

The compact relative-field statement, including every hidden fluid,
is 4cd51a75ed22d09d(6).

For the local comparison retain the EXACT exposed orthogonal loop,
frame, original wall graphs, nowhere-zero twist, full D0 and P=0
hypotheses of ca96da6a801f83a9 and aa913544e84338bb. Explicitly,
s is arclength modulo L_c, T=gamma'=nu_1 cross nu_2, e_1=nu_2,
e_2=nu_1, and

 T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1,
 Gamma_1:(X,Y)=(t,f_1(s,t)), Gamma_2:(X,Y)=(-f_2(s,t),t).

Every actual coefficient f_(i,r)=[t^r]f_i is retained. Set
a_g=f_(1,2), e_g=f_(2,2), u=(f_(1,3)+f_(2,3))/tau,
psi(s)=integral_0^s u, w=exp(2psi), rho_j=w^j/tau and
h_j=sqrt(|tau(0)|/|tau(s)|)exp(-(j+1)psi). In particular psi(L_c)=0.
The two actual phases have distinct positive even orders n<m and,
after one fixed unit rotation exp(-i phi), leading amplitudes
alpha h_n, beta h_m, alpha>0 and beta real nonzero. This is the
accepted actual-field entrance, not an assumption on arbitrary jets.

On both COMPLETE walls put a_i=Re(exp(-i phi)q_i),
b_i=Im(exp(-i phi)q_i), sigma_j=(-1)^(j/2), lambda=-sigma_n sigma_m,
N=n+m, sigma_R=a_1 delta_Gamma1-a_2 delta_Gamma2 and
sigma_I=b_1 delta_Gamma1-lambda b_2 delta_Gamma2. Write
R=Re(exp(-i phi)(W_1-W_2)) and
Z=Im(exp(-i phi)W_1)-lambda Im(exp(-i phi)W_2), so LR=sigma_R,
LZ=sigma_I. Z is not assigned compact support when lambda=-1.

Let chi be a fixed even nonnegative compact smooth function, equal
to one near zero, and A,B real smooth periodic functions. In a small
original tube let r=sqrt(X^2+Y^2), a=chi(r/epsilon)A(s),
b=chi(r/epsilon)B(s); extend these smoothly by zero. Define
f_h=h sigma_R, g_h=h sigma_I for h=a,b and

 B_epsilon=<f_a,S_R g_b>-<f_b,S_R g_a>, S_R=(Re Phi_k)*,
 P_t(x)=t/[pi^2(t^2+|x|^2)^2], A_t=exp(kt)P_t*,
 N_t=(-Delta)^(-1)P_t*,
 B_epsilon^(1/t)=<f_a,N_t g_b>-<f_b,N_t g_a>.

All source pairings are real bilinear distributional dualities.
Put M_j=integral_R chi(v)v^j dv, c_n=alpha n M_n h_n,
c_m=beta m M_m h_m, Omega=A B'-B A', and

    ell_AB=(sigma_n/pi) integral_0^L_c c_n c_m tau Omega ds.

The following is the outcome derived in the proof, at author status.

1. The convolutions are defined absolutely where used and
   A_t p=p, A_t W_i=p-S(A_t mu_i), L(A_t W_i)=A_t mu_i.
   The source A_t mu_i is smooth with a full O(t|x|^-4) tail.
   The smoothed scattered field has the SAME FF4 far field and is
   outgoing, by the explicit radial correction in Proof Section 2.
   It is inhomogeneous in material and fluid and has nonzero original
   wall traces in general. All original fluid pieces are specified.

2. Set R_t=A_t R, C_h=2 grad h.grad+Delta h,
   H_h=S_R g_h and K_t[h]=[A_t,h]sigma_R. The full Green comparison is

 B_epsilon^(1/t)=exp(-kt)(V_t+C_t)+D_t^skew,
 V_t=integral R_t(C_a H_b-C_b H_a),
 C_t=integral(K_t[a]H_b-K_t[b]H_a),
 D_t^skew=<f_a,(N_t-S_R P_t)g_b>-<f_b,(N_t-S_R P_t)g_a>.

   C_t includes the entire outside-tube tail. The induced original
   wall terms cancel as the two equal products ab R_t sigma_I;
   neither trace is set to zero. The alternative imaginary-source
   expansion keeps both [P_t,h] commutators, the original plane,
   its full S_I correction, and the lambda=-1 SUM column.

3. For a fixed sufficiently small c_*>0 and t=epsilon/c_*,

 D_t^skew=O(epsilon^(N+2)),
 exp(-kt)(V_t+C_t)=epsilon^(N+2)ell_AB log(1/epsilon)
                                      +O(epsilon^(N+2)),
 B_epsilon-B_epsilon^(1/t)=O(epsilon^(N+2)).

   The proof identifies the exact cancellation C_t=C_t^loc-V_t.
   Its fully specified C_t^loc is the localized original-source
   double integral (5.2), not an unspecified response. Its two
   cross-wall blocks carry the log coefficient, one half each.
   The same-wall logarithms cancel. Thus this complete smoothing
   implementation supplies no additional bound eliminating ell_AB.
   This is not a refutation of a possible independent physical bound.

4. A distinct original-field test uses each of the two real phases
   P^[j]=(1-xX-yY)^(1/2)Re/Im(exp(-i phi)U)/amplitude,
   j=n,m, and its radial Euler derivative E_r P^[j]=r partial_r P^[j].
   These are mathematical tests on the original exposed common fluid.
   With eta_j=rho_3/(j^2 h_j^2), its complete moving-wall Green
   coefficient at degree 2j+8 is the finite expression Xi_j in
   (9.5). Cap, both wall fluxes, the entire inhomogeneous Euler
   source, and eta_j' are included. All its lower quantities are
   defined by the full finite recursion in Section 8.
   For periodic provisional lower states with actual constants,

              Xi_j=-8 G(j),
              G(j)=integral rho_3 E_j^(3)/j.

   For the actual fields Xi_n=Xi_m=G(n)=G(m)=0. The explicit
   eighth/ninth part of Xi_j is exactly

     -8 integral rho_3[6(e_g f_(1,8)+a_g f_(2,8))
                                      +f_(1,9)-f_(2,9)].

   In particular this source has not disappeared: the wall and cap
   contributions to it are separately evaluated in Section 10.
   The remaining finite coefficients are all specified, and the
   identity is exactly the complete existing transport period.
   It adds no independent original-field row for these tests.

5. The selected A=c I_R,B=c J_nm, c=(h_n h_m|tau|)^(-1/2), has

 ell_AB=-(2alpha beta nm M_n M_m sigma_n sign(tau)/pi) p_nm.

   Appendix A defines every primitive and lower source. Its small
   residue algebra is reconstructed internally in Section 11.
   Write z_j=(j+4)^2, D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1).
   No complete two-pole collapse is assumed: retain the EXACT
   finite-prescription remainder

 Delta_j=G(j)-C0-C9/(z_j-9)-C1/(z_j-1).

   The actual simultaneous rows are therefore

 R_nm+p_nm=-D9 D1(Delta_n-Delta_m)/(z_m-z_n),
 D9 C0-8C9=D9[(z_n-1)Delta_n-(z_m-1)Delta_m]/(z_m-z_n).

   The Euler tests reproduce these rows, including the remainder;
   setting Delta_j=0 would require the unaccepted full collapse.
   No primitive, homogeneous constant or zero source is divided out.

No P-zero pair, all-zero higher-period case, general X, N, CB or SC
is excluded. All new calculations form one unverified proof attempt;
accepted facts alone supply its inputs. The comparison identifies two
fully evaluated dependent implementations, not a universal impossibility.
# Complete author proof and evaluated limitations

Execution backend: PHAROS. AUTHOR_UNVERIFIED. This is the proof of the
single statement in STATEMENT.md. Earlier A03/A04/A07 author manuscripts
are advice and notation sources, never accepted predecessors. The
calculations needed here are included below. No fact_submit is made.

## 1. Original sources, domains, and the Poisson operator

Use every definition and hypothesis in STATEMENT.md. Accepted
edce6d1507222d53(1), proof Sections 0 and 2, supplies smooth own-wall
densities, the complete source equation and its sign LS=-Id. Accepted
4cd51a75ed22d09d(6), proof Section 7, supplies compact H^1 relative
fields without identifying hidden fluids. In particular W_i are globally
bounded, continuous, piecewise smooth and locally H^1. Their sources
mu_i are finite compact surface measures with smooth complex densities.

The kernel P_t is nonnegative. Polar integration, with r=t v, gives
integral P_t=4/pi integral_0^infinity v^2/(1+v^2)^2 dv=1.
The last integral is pi/4 by v=tan(theta). Direct differentiation
gives (partial_t^2+Delta_x)P_t=0. The kernel and each fixed positive-t
derivative needed here are integrable. Its Fourier transform therefore
solves partial_t^2 hat P_t=|xi|^2 hat P_t, is bounded by one, and tends
to one as t decreases to zero, by the approximate-identity rescaling.
The unique bounded solution is

             hat P_t(xi)=exp(-t|xi|).                         (1.1)

This also proves the semigroup and the exact identity
P_t*p=exp(-kt)p, hence A_t p=p. There is no change of incident amplitude.

Convolution of P_t with a bounded field is absolute. Its convolution
with the compact measure mu_i is smooth and, off a fixed large ball,
has derivatives bounded by C_l t exp(kt)(1+|x|)^(-4-l) after applying
A_t. The potential S(A_t mu_i) is absolute: its density is bounded
locally and O(|x|^-4) at infinity, while |Phi_k|=1/(4pi|x|).
Fubini in S P_t mu_i=P_t S mu_i is justified by replacing the compact
density by its total variation and Phi_k by the Newton kernel. For a
fixed source point y the resulting convolution is bounded by

      (P_t*N_0)(x-y)=arctan(|x-y|/t)/(2pi^2|x-y|),          (1.2)

including its finite value at zero. To verify (1.2), polar Fourier
inversion of exp(-t|xi|)/|xi|^2 gives
(2pi^2r)^(-1) integral_0^infinity exp(-t rho)sin(r rho)/rho d rho.
Differentiation in r gives t/(t^2+r^2); the integral at r=0 is zero.
This proves the arctangent formula directly.

Distributional derivatives commute with these convolutions, either
by testing against compact smooth functions and applying Fubini, or
by the integrable differentiated kernels. Consequently

    A_t W_i=p-S(A_t mu_i),       L(A_t W_i)=A_t mu_i.        (1.3)

Nothing in (1.3) makes the smoothed source compact or sets it to zero
in material. No physical PDE is continued through material.

## 2. Radiation and every original fluid and wall trace

It is useful to prove the precise radiation statement rather than
inherit it from a compact-source theorem whose hypothesis has changed.
Let Q_t=P_t*Phi_k. The elementary sphere integral gives
Im Phi_k=(k/(16pi^2))integral_S2 exp(ik omega.x)d omega.
Equation (1.1) implies that A_t Im Phi_k=Im Phi_k. Thus

          A_t Phi_k=Phi_k+mathcal R_t

with mathcal R_t real and radial. Its explicit expression, for r>0, is

 mathcal R_t(r)=-exp(kt)/(k r)
                  integral_r^infinity sin(k(s-r))s P_t(s)ds.   (2.1)

Here is a check fixing BOTH homogeneous radial constants. Write
y(r)=r mathcal R_t(r). The equation away from zero is
y''+k^2y=-exp(kt)rP_t(r), which the right side of (2.1) satisfies.
Since A_t Phi_k is finite at zero, y(0)=-1/(4pi). Equation (1.1)
evaluated at |xi|=k says
integral_0^infinity sP_t(s)sin(ks)ds=k exp(-kt)/(4pi),
which gives that same value from (2.1). Moreover
y'(0)=exp(kt)integral_0^infinity sP_t(s)cos(ks)ds,
on both sides: for the convolution this is its real value at zero,
and for (2.1) it follows by differentiation. The scalar ODE and these
two initial values prove (2.1), with no outgoing assumption on Q_t.

For f(s)=sP_t(s), repeated integration by parts in the sine integral
in (2.1) bounds it and its r derivatives by C_l t r^(-3-l) for large
r and 0<t<=1. The boundary term is f(r)/k and the next terms use
integrable derivatives of f. Thus mathcal R_t=O(t r^-4),
grad mathcal R_t=O(t r^-5), with exp(kt) absorbed in the constant.
After convolution with any original compact mu_i,

 A_t W_i-W_i=-mathcal R_t*mu_i=O(t|x|^-4),
 grad(A_t W_i-W_i)=O(t|x|^-5).                              (2.2)

At infinity W_i=U_i. It follows that A_t W_i-p is outgoing and has
the same complete FF4 far field as s_i. This is an inhomogeneous
outgoing mathematical field; no exterior-homogeneity statement is
being smuggled into (2.2).

For explicit domain accounting, put
Hhid=(G_1 intersect G_2) minus closure(E),
M_1=D_2 intersect G_1, M_2=D_1 intersect G_2.
Let U_i^R=Re(exp(-i phi)U_i), U_i^I=Im(exp(-i phi)U_i), with
their common E restrictions denoted U^R,U^I. Up to null walls,

 R=1_M1 U_1^R-1_M2 U_2^R+1_Hhid(U_1^R-U_2^R),
 Z=(1-lambda)1_E U^I+1_M1 U_1^I-lambda 1_M2 U_2^I
                              +1_Hhid(U_1^I-lambda U_2^I).   (2.3)

A_t is applied to the ENTIRE right side of each line. In particular
R_t=A_t R has its full tail on E, on both materials, and at infinity.
Its values need not vanish on E. The unbounded E term of Z is
retained, especially when lambda=-1; it is absolutely convolvable
because the original fields are bounded and P_t is integrable.

For either i and either original wall Gamma_j its complete trace is

 (A_t W_i)|Gamma_j=p|Gamma_j-S(A_t mu_i)|Gamma_j
               =exp(kt) integral_Gi P_t(x-y)U_i(y)dy, x in Gamma_j.
                                                                  (2.4)

These are ordinary smooth traces. They are not assigned zero even
when i=j. Both own-fluid values and all induced cross traces in (2.4)
are preserved. No equality of full own-exterior response maps is used.

## 3. Full Green comparison before localization

Set H_h=S_R(h sigma_I) for h=a,b and K_t[h]=[A_t,h]sigma_R.
Since A_t sigma_R=LR_t, the product rule applied AFTER (1.3) is

 A_t(h sigma_R)=h LR_t+K_t[h]
                    =L(hR_t)-C_hR_t+K_t[h].               (3.1)

This differs from smoothing four arbitrary independent columns.
Here the original R_t, its complete source and its complete traces
appear in the same identity. The commutator is explicitly

 K_t[h](x)=exp(kt) sum_i s_i integral_Gamma_i
                P_t(x-y)(h(y)-h(x))a_i(y)dS_y,
                 (s_1,s_2)=(1,-1).                       (3.2)

Let B_t^H be the skew with kernel S_R P_t. Symmetry of P_t and (3.1)
give

 B_t^H=exp(-kt){<L(aR_t),H_b>-<L(bR_t),H_a>
                  -<C_aR_t,H_b>+<C_bR_t,H_a>
                       +<K_t[a],H_b>-<K_t[b],H_a>}.

The first two terms are exactly

             -<ab R_t,sigma_I>+<ba R_t,sigma_I>=0.         (3.3)

They are the COMPLETE original-wall smoothing traces. Their equality,
not a zero-trace assertion, is the reason for their cancellation.
The operator C_h is formally skew-adjoint on real volume pairings.
Hence

 B_t^H=exp(-kt)(V_t+C_t),
 V_t=integral_R3 R_t(C_aH_b-C_bH_a),
 C_t=integral_R3(K_t[a]H_b-K_t[b]H_a).                     (3.4)

The first integrand is supported where weights or their derivatives
are supported. The SECOND integral is not so restricted. Outside
supp(a) union supp(b) it is exactly

       integral [A_t(f_a)H_b-A_t(f_b)H_a].                (3.5)

All integrations by parts in (3.3) have compact factors aR_t,bR_t.
Thus no unproved outer-boundary cancellation is required. The volume
integrals in (3.4) are defined: H_h is locally H^1 as a single layer
with compact H^-1 source, R_t is smooth, and (3.2) has an O(|x|^-4)
tail multiplying an O(|x|^-1) potential. This is absolutely integrable
at infinity. Colliding surface delta distributions are never multiplied.

For a second check, smooth the WHOLE imaginary source before weighting
as well. Let sigma_A^lambda=a_1 delta_Gamma1-lambda a_2 delta_Gamma2,
p_I=Im(exp(-i phi)p), Z_t=A_t Z, and S_I=(Im Phi_k)*.
Taking real and imaginary parts of the original complex source identity
gives

 S_R sigma_I=(1-lambda)p_I-Z-S_I sigma_A^lambda.

Every Fourier component of S_I sigma_A^lambda has |xi|=k, so (1.1)
fixes this entire function under A_t. Therefore

 S_R P_t(h sigma_I)=exp(-kt){
 h[(1-lambda)p_I-Z_t-S_I sigma_A^lambda]
       +[S_R,h]A_t sigma_I+S_R[A_t,h]sigma_I}.             (3.6)

The last two terms retain both product commutators; normalized ones
satisfy [A_t,h]=exp(kt)[P_t,h]. In the desired skew the three h terms
on the first line multiply the same ab sigma_R and cancel exactly.
For lambda=-1 they include 2p_I and the complete sum source. They
are not first dropped as zero or outgoing. Equations (3.2) and (3.6)
display the commutators in both actual phase slots. The calculation
uses the original plane and original full F through S_I, not extra
incident measurements.

Writing mathcal E_t=N_t-S_R P_t, the target comparison is exactly

 B_epsilon^(1/t)=exp(-kt)(V_t+C_t)+D_t^skew,
 D_t^skew=<f_a,mathcal E_t g_b>-<f_b,mathcal E_t g_a>.       (3.7)

The rest of the first comparison evaluates EVERY term in this equality
at its combined log scale, not a positive source norm.

## 4. Actual finite-width source moments and the finite kernel correction

The complete first odd section and normal calculation in
ca96da6a801f83a9, proof SOURCE_CURRENT_TEST (S2), give for a phase
of origin j with leading amplitude gamma_j h_j

 q_1[j]=gamma_j j h_j t^(j-1)
                  {1+[x/2-(j+1)e_g]t}+O(t^(j+1)),
 q_2[j]=-gamma_j j sigma_j h_j t^(j-1)
                  {1+[y/2+(j+1)a_g]t}+O(t^(j+1)),
 dS_1=(1-xt+O(t^2))dsdt, dS_2=(1-yt+O(t^2))dsdt.        (4.1)

Here gamma_n=alpha and gamma_m=beta. To see the signs directly,
the normal numerators are e_2-2a_g t e_1-tau t T+O(t^2) and
e_1+2e_g t e_2+tau t T+O(t^2). Apply them to the full leading
and first odd gauged sections h_j H_j and
-j h_j[a_g C_(j+1)+e_g H_(j+1)], and multiply by the real
gauge factors 1+xt/2 and 1+yt/2. The derivative of the gauge
multiplies the zero wall trace. This proves every term in (4.1).

Put c_1j=-x/2-(j+1)e_g, c_2j=-y/2+(j+1)a_g,
c_R=c_1n+sigma_n c_2n, c_I=c_1m-sigma_n c_2m,
V_R=e_1+sigma_n e_2, V_I=e_1-sigma_n e_2. For h=A,B
define curve distributions

 <L_R^h,v>=integral c_n h[c_R v(gamma)+V_R.grad v(gamma)]ds,
 <L_I^h,v>=integral c_m h[c_I v(gamma)+V_I.grad v(gamma)]ds.

The actual tube sources satisfy, fiberwise and with one longitudinal
derivative,

 f_h=epsilon^(n+1)L_R^h+E_R^h,
 g_h=epsilon^(m+1)L_I^h+E_I^h,
 |<E_j^h,v>|<=C epsilon^(j+3)||v||_(C^3), j=n,m.          (4.2)

In this section f_h means chi(r/epsilon)h(s)sigma_R and likewise
g_h. The leading signed t^(j-1) is odd. The first nonzero moment
has one further transverse power and is epsilon^(j+1)M_j.
Expansion of density, Jacobian and test through two transverse
powers cancels the next odd moment; the order-three remainder has
size epsilon^(j+3). On the actual graph r=|t|(1+O(t^2)). Its first
cutoff correction is even after t=epsilon v, and its next odd
correction has an extra epsilon. The same expansion differentiates
once in s, because r_s/epsilon=O(epsilon^2) on the cutoff support.
This proves (4.2) with actual higher coefficients retained, including
when the real phase has later origins below m.

The exact kernel difference in (3.7) is

 mathcal E_t=P_t*D_k,
        D_k(x)=(1-cos(k|x|))/(4pi|x|).                     (4.3)

D_k is globally bounded and Lipschitz. Therefore mathcal E_t and
its first derivatives have bounds independent of 0<t<=1. On every
fixed compact spatial set, for l>=2,

       |partial^l mathcal E_t(x)|
                       <=C_l[1+(|x|+t)^(1-l)].           (4.4)

For completeness these differentiated bounds do not assume ordinary
integrability of high derivatives of D_k at zero. Its Fourier
multiplier is -k^2/[|xi|^2(|xi|^2-k^2)] with the real principal value.
Split at a smooth fixed cutoff above 2k+1. The compact-frequency part
has uniformly bounded spatial derivatives: near k subtract the smooth
radial numerator in the principal value, and near zero |xi|^-2 is
locally integrable in three dimensions. On a dyadic annulus |xi|~M,
the high multiplier has order -4. After l spatial derivatives and
J integrations by parts in xi its inverse-transform contribution is
bounded by

 C_(l,J) M^(l-1) exp(-tM/2)(1+M|x|)^(-J).

Derivatives of exp(-t|xi|) contribute polynomial powers of tM,
absorbed by exp(-tM/2). Summation over M>=1, with J>l+3,
gives (4.4). The l=0,1 bounds were already supplied by convolution
of the bounded Lipschitz kernel. This proves the needed bounds.

Apply (4.2) twice and include the exact scalar skew
Delta_AB(s,s')=A(s)B(s')-B(s)A(s'). Near the diagonal it is
O(|s-s'|). For the leading curve moments the strongest derivative
is of order two; its bound (|s-s'|+t)^(-1) is integrable after this
skew. One order-three source error needs at most four derivatives,
and two such errors at most six. Their integrated contributions are
bounded by

 C epsilon^(N+4) integral_0^h0 h(h+t)^(-3)dh
       +C epsilon^(N+6) integral_0^h0 h(h+t)^(-5)dh
 <=C epsilon^(N+4)t^-1+C epsilon^(N+6)t^-3.

Separated parts have uniformly smooth kernels. At t=epsilon/c_*
these errors are O(epsilon^(N+3)), while the leading curve term is
O(epsilon^(N+2)). Hence

                    D_t^skew=O(epsilon^(N+2)).            (4.5)

This pays the full real-frequency kernel correction, not merely its
radiating part or a selected angular sector.

## 5. Exact cancellation of the full smoothed response

Expand only the COMMUTATOR in (3.4), keeping its whole volume support:

 C_t=C_t^loc-integral LR_t(aH_b-bH_a),
 C_t^loc=integral[A_t(f_a)H_b-A_t(f_b)H_a].                (5.1)

The second integrand has a compact weight. Distributional Green gives
integral LR_t(aH_b-bH_a)=integral R_t L(aH_b-bH_a)=V_t,
because the two ab sigma_I terms cancel as in (3.3). Thus C_t=C_t^loc-V_t
EXACTLY. Every material-filled, hidden-fluid and common-fluid term
in (2.3), including the loss of equality on E after smoothing,
occurs in both copies of V_t and cancels with the displayed sign.
This is where a putative absorption into the smoothed bulk term fails.
It is not an estimate saying either V_t or C_t is small individually.

The surviving term is the explicit whole physical-source integral

 C_t^loc=exp(kt) sum_(i,j=1,2) s_i t_j
  integral_Gamma_i integral_Gamma_j
   chi(r_x/epsilon)chi(r_y/epsilon)Delta_AB(s_x,s_y)
                a_i(x)b_j(y) Q_t^R(x-y)dS_y dS_x,
 Q_t^R=P_t*Re Phi_k, (s_1,s_2)=(1,-1), (t_1,t_2)=(1,-lambda).
                                                                  (5.2)

The coordinates s_x,s_y in this formula are needed only on the
weighted tube. Formula (5.2) is obtained by absolute Fubini; it
contains all four wall blocks. No source column is free to vary.

For clarity the outside-tail accounting can be made quantitative.
Outside any fixed small tube of radius r_0 around the loop, (4.2)
applied to the smooth Poisson and layer kernels yields

 |A_t(f_h)(x)|<=C t epsilon^(n+1)(1+|x|)^-4,
 |H_h(x)|<=C epsilon^(m+1)(1+|x|)^-1.

Consequently (3.5) outside that FIXED tube is
O(t epsilon^(N+2)). The annulus between the shrinking support and
this fixed tube is retained in (5.1)--(5.2); no fixed-tube estimate
is misapplied to that annulus. Its entire contribution, together
with the inner volume and trace terms, is evaluated next. This
specifies rather than hides the outside-tube remainder.

## 6. The complete logarithmic evaluation

Let K_t(r)=arctan(r/t)/(2pi^2 r), the kernel of N_t. For every l>=0
its differentiated kernel satisfies

       |partial^l K_t(x)|<=C_l(|x|+t)^(-l-1).             (6.1)

At |x|<=t this follows from the absolutely convergent Fourier
integral and scaling; at |x|>=t it follows by differentiating the
arctangent expression. In (4.2) the transverse interpolation
points have distance+t bounded below by c(|s-s'|+t) when
epsilon<=c_*t, for a fixed small c_*.

One source remainder and one leading distribution require four
kernel derivatives; two remainders require six. To retain the
correct epsilon scale use midpoint coordinates v=(s+s')/2,h=s'-s.
The EXACT weight skew is odd in h. Freeze at v the transverse
profiles, frames and amplitudes while retaining the two centers
gamma(v)-hT(v)/2 and gamma(v)+hT(v)/2. Every radial-kernel
transverse derivative in an integral Taylor remainder is then even
in h. The frozen term integrates to zero. Unfreezing coefficients
and frames costs O(|h|). The chord error is O(h^2); a transverse
position error is O(epsilon|h|). One further kernel derivative
therefore also costs at most O(|h|) relative to (6.1), since
epsilon<=c_*t. The additional weight skew supplies another |h|.
The complete error is bounded by

 C epsilon^(N+4) integral_R h^2(|h|+t)^(-5)dh
 +C epsilon^(N+6) integral_R h^2(|h|+t)^(-7)dh
 =O(epsilon^(N+4)t^-2+epsilon^(N+6)t^-4).                 (6.2)

This argument applies fiberwise to the integral Taylor remainders,
including the longitudinal derivative bound in (4.2). Away from a
fixed diagonal neighborhood, all kernels are smooth and the same
epsilon factors apply. Thus it remains to evaluate the full leading
curve pairing, not only its diagonal wall part.

The geometry gives

 V_R.V_I=0, V_R.V_I'=2sigma_n tau,
 Delta_AB(s,s+h)=h Omega(s)+O(h^2),
 V_R(s).(gamma(s)-gamma(s+h))=O(h^2),
 V_I(s+h).(gamma(s)-gamma(s+h))=O(h^2).

For A_t^rad(r)=-K_t'(r)/r and e=(x-y)/|x-y|,

 partial_(x,V)partial_(y,W)K_t(x-y)
 =A_t^rad(r)V.W-[K_t''(r)-K_t'(r)/r](V.e)(W.e).          (6.3)

Only the first term can give a logarithm, and its complete singular
coefficient is

 2sigma_n integral c_n c_m tau Omega ds
                  integral_(-h0)^h0 h^2 A_t^rad(|h|)dh.

Indeed scalar-scalar and scalar-dipole pieces are integrable after
the skew; the normal projection in the second term of (6.3) is
O(h^2), again making it integrable. All O(h^3) errors in the first
term have a uniformly bounded integral. The same estimates hold
inside |h|<=t by scaling, and an embedded compact curve has positive
separation off the fixed diagonal neighborhood. Finally,

 integral_0^h0 h^2 A_t^rad(h)dh
       =-h0 K_t(h0)+integral_0^h0 K_t(h)dh
       =(1/(4pi))log(1/t)+O(1).                           (6.4)

The interval h<=t has bounded rescaled integral, while for h>=t,
K_t(h)=1/(4pi h)+O(t/h^2). Combining (6.2)--(6.4), at
t=epsilon/c_* (decreasing the same fixed c_* if needed), proves

 B_epsilon^(1/t)=epsilon^(N+2)ell_AB log(1/epsilon)
                                          +O(epsilon^(N+2)). (6.5)

By (4.5), exactly the same log appears in exp(-kt)C_t^loc.
Equations (5.1) and (6.5) evaluate the FULL trace/tail/commutator
combination exp(-kt)(V_t+C_t), without suppressing terms that may
be larger before their exact cancellation.

Here is its allocation to the complete physical wall blocks. Their
leading dipoles, INCLUDING signs, are

 real slot: (c_n e_1,c_n sigma_n e_2),
 imaginary slot: (c_m e_1,-c_m sigma_n e_2).

Each cross block in midpoint coordinates has signed scalar product
sigma_n tau h+O(h^2); its log coefficient is
(sigma_n/(2pi))integral c_n c_m tau Omega. The two add.
The two same-wall blocks have opposite constant products. Their
possible logarithmic amplitude term is respectively plus and minus
(1/(4pi))integral Omega(c_n c_m'-c_n'c_m), so they cancel.
All their other terms were bounded in (6.3). These explicit cross
blocks of (5.2) are the physical source terms carrying the surviving
logarithm. For lambda=-1 the imaginary column is the SUM; deleting
its extra wall-2 contribution changes these dipoles and the answer.

## 7. Connection to the original skew and the primitive

One must also pay the unsmoothed complement. Split the original
double source integral into longitudinal separations |h|<=Cepsilon,
Cepsilon<|h|<h0, and the separated complement. The kernel S_R-N_0
has size O(|x-y|) near zero and derivative bounds C_l|x-y|^(1-l).
In the near region rescale both transverse variables and h by epsilon;
the total source factors are epsilon^N, longitudinal measure costs
epsilon, the skew epsilon and this kernel difference epsilon.
Its contribution is O(epsilon^(N+3)). In the middle region the two
leading moments use at most two derivatives, giving an integrable
bound after the skew. Single and double source remainders give
O(epsilon^(N+4)int_epsilon^h0 h^-2 dh) and
O(epsilon^(N+6)int_epsilon^h0 h^-4 dh), both O(epsilon^(N+3)).
The separated region costs O(epsilon^(N+2)). Therefore the complete
replacement of S_R by N_0 costs O(epsilon^(N+2)).

For the Newton kernel itself the middle region has the same
coefficient ell_AB log(1/epsilon) by (6.3). The remainder kernels
require the same midpoint parity subtraction as (6.2): their bounds
are epsilon^(N+4)|h|^-3 and epsilon^(N+6)|h|^-5, integrals of size
O(epsilon^(N+2)). In the near rescaled region the naive leading
epsilon^(N+1) term is odd in h and integrates to zero. The first
geometry/amplitude correction has one further epsilon. At same-wall
points its singular majorant is 1/sqrt(z^2+(v-v')^2), and at cross-wall
points it is 1/sqrt(z^2+v^2+v'^2); both are locally integrable in
the corresponding two or three variables. Smooth original charts
perturb these distances by a bounded small relative error. Hence
the whole near region is O(epsilon^(N+2)). This proves

 B_epsilon=epsilon^(N+2)ell_AB log(1/epsilon)+O(epsilon^(N+2)),
 B_epsilon-B_epsilon^(1/t)=O(epsilon^(N+2)).                (7.1)

For A=c I_R,B=c J_nm, all primitives defined in Appendix A,
c=(h_n h_m|tau|)^(-1/2). Differentiation gives
Omega=c^2(I_R J_nm'-J_nm I_R'); terms involving c' cancel.
Since the based primitives are periodic, integration by parts gives

 integral h_n h_m tau Omega=-2 sign(tau)integral I_R' J_nm
                         =-2 sign(tau)p_nm.              (7.2)

This proves the stated coefficient of p_nm without division by a
primitive or a possibly vanishing source. If the selected weights
are proportional, the exact skew is already zero for every kernel.
Neither (1.3) nor the full Green comparison supplies another row:
its putative new smoothed work is cancelled by the explicitly kept
unweighted-source part of its own product commutator. This does not
say an independently derived source bound is false.

The following sections execute the distinct ORIGINAL-field test
required after this evaluated smoothing limitation. It is the radial
Euler Green test; the previously recorded unweighted phase-current
or fixed-direction current test is not presented as a new constraint.

## 8. The original-field Euler test and its complete finite states

Let H=1-xX-yY, D=partial_s-tau partial_theta, and E_r=r partial_r.
The common fluid near the exposed loop is the original sector
theta_1(s,r)<theta<theta_2(s,r), with limits 0 and pi/2.
Its endpoints are the ACTUAL solutions of

 r sin(theta_1)=f_1(s,r cos(theta_1)),
 -r cos(theta_2)=f_2(s,r sin(theta_2)).                     (8.1)

The implicit functions are smooth for small r>=0. We keep their
whole finite Taylor expansions whenever coefficients are extracted.
No straight-sector replacement is made in a boundary integral.

For j=n take the real phase divided by alpha, and for j=m the
imaginary phase divided by beta, after the already fixed unit rotation.
Write P^[j]=H^(1/2) times that real function. These constant-normalized
real functions are mathematical tests on the ORIGINAL field, not new
incident fields. On the actual common sector they satisfy

 Lcal P^[j]=0,
 Lcal=Delta_perp+D(H^-2 D)+V_geom,
 V_geom=k^2+(x^2+y^2)/(4H^2)+(D beta_geom)/(2H^3)
                                      +5 beta_geom^2/(4H^4),
 beta_geom=D(xX+yY).                                     (8.2)

This is exactly the complete conjugated operator of aa913544e84338bb
(S1). Put rho_geom=xX+yY, Kc=x^2+y^2. Its homogeneous raising
operators, for every a>=0, are

 Q_a=(a+1)rho_geom^a D^2+a(a+1)rho_geom^(a-1)beta_geom D
    +(a+1)Kc rho_geom^a/4
    +a(a+1)rho_geom^(a-1)(D beta_geom)/4
    +5a(a-1)(a+1)rho_geom^(a-2)beta_geom^2/24+k^2 1_(a=0).
                                                                  (8.3)

Zero-prefactor terms are removed before negative powers are read.
Every derivative acts on its entire right-hand expression. Thus
Lcal=Delta_perp+sum_(a>=0)Q_a, with the metric expansion convergent
in the small tube; a finite coefficient uses finitely many Q_a.

For reference the finite polynomial recipe used in the following
coefficient formulas is fully specified here. Let H_l=Im(X+iY)^l,
C_l=Re(X+iY)^l and define the harmonic-free inverse

 I(sum F_ab z^a zbar^b)=sum F_ab z^(a+1)zbar^(b+1)
                                      /[4(a+1)(b+1)],
                         z=X+iY.

Given lower homogeneous sections W_v, form

 F_l=-sum_(a=0)^(l-2)Q_a W_(l-2-a),
 S_(i,l)=[t^l]sum_(v<l)W_v(t v_i+f_i(s,t)w_i),
 W_l^0=I(F_l)+[-S_(1,l)-I(F_l)(1,0)]C_l,
 v_1=(1,0),v_2=(0,1),w_1=(0,1),w_2=(-1,0).              (8.4)

At odd l append the unique H_l coefficient matching the second
wall. At even l retain the prescribed whole H_l coefficient.
The complete raw compatibility is

 R_l=integral_0^(pi/2)sin(l theta)F_l(s,cos theta,sin theta)dtheta
                                  +l[S_(1,l)-sigma_l S_(2,l)].
                                                                  (8.5)

These are the accepted full formulas (S3)--(S5), not only top-wall
terms. Starting at W_j=h_j H_j, use the entire first forced
coefficient z_j(C) at j+2 and the entire next y_j(C,C4) at j+4:

 z_j(C)=h_(j+2)[C-(j+3)/(j+2)integral_0^s rho_1 E_j^(1)],
 y_j(C,C4)=h_(j+4)[C4-(j+5)/(j+4)integral_0^s rho_2 E_j^(2)(C)].

Here E_j^(1)=R_(j+4)/[(j+4)h_j] is constructed with the j+2
harmonic zero, and E_j^(2)=R_(j+6)/[(j+6)h_j] with z_j present
and the j+4 harmonic zero. Rebuild EVERY descendant using (8.4).
For E_j^(3)(C,C4), prescribe z_j,y_j and zero j+6 harmonic and
rebuild through j+7; set E_j^(3)=R_(j+8)/[(j+8)h_j]. Equivalently
its complete last source and projection are

 F_(j+8)=-sum_(a=0)^6 Q_a W_(j+6-a),
 E_j^(3)=U_(1,8)-U_(2,8)
 +G_(8,-6)^c/[14(j+1)]+G_(8,-2)^c/[10(j+3)]
                    +G_(8,2)^c/[6(j+5)]+G_(8,6)^c/[2(j+7)],
                                                                  (8.6)

where G_8=F_(j+8)/h_j, U_(1,8)=S_(1,j+8)/h_j and
U_(2,8)=S_(2,j+8)/(sigma_j h_j); the cosine subscripts have
frequency j+offset. Coincident signed modes are combined as real
polynomials. The binomial version of BOTH wall sums is also given
in Appendix A. This prescription defines every lower term below.

To expose the exact Green consumer, let v_j be ANY smooth periodic
coefficient of H_(j+6), keep its entire degree-j+7 response, and
construct through j+8 by (8.4), with an arbitrary retained periodic
H_(j+8) coefficient. Denote this provisional polynomial by

       mathsf P_j=sum_(l=0)^8 r^(j+l)P_(j,l)(s,theta).

The constants in z_j,y_j are the original ones, not set to zero.
Its entire raw last residual, by aa913544e84338bb(S13), is

 mathfrak r_j=L_(j+6)v_j+(j+8)h_j E_j^(3)(C,C4),
 L_l v=l(l+2)tau/(l+1) * h_l (v/h_l)'.                   (8.7)

In particular Lcal mathsf P_j=O(r^(j+7)); its first wall trace
is O(r^(j+9)), and its second wall trace is

 mathsf P_j(s,r,theta_2)=b_j(s)r^(j+8)+O(r^(j+9)),
                  b_j=-sigma_j mathfrak r_j/(j+8).        (8.8)

To check (8.8), integrate sin(l theta)Delta_perp W_l on the
quadrant: it equals l[W_l(1,0)-sigma_l W_l(0,1)]. The first
wall was matched in (8.4). Substituting its two trace residuals
into (8.5) therefore gives R_l=-l sigma_l times the second
residual. Here l=j+8 and sigma_l=sigma_j. No new period is assumed.

For the actual fields all these states are their actual ones and
mathfrak r_j=0. On D0 and P=0, aa913544e84338bb(S14) also proves
that the period

             G(j)=integral_0^L_c rho_3 E_j^(3)(C,C4)/j    (8.9)

is independent of BOTH old constants, including their propagated
descendants. Thus it equals the canonical value in Appendix A.
No higher periodic kernel is set to zero by this observation.

## 9. Exact Euler forcing, both moving walls, and the full coefficient

The Euler derivative is not homogeneous: because [Delta_perp,E_r]
=2Delta_perp and [Q_a,E_r]=-a Q_a, the actual field satisfies

          Lcal(E_r P^[j])=-sum_(a>=0)(a+2)Q_a P^[j].     (9.1)

In particular one cannot apply a homogeneous Green identity to this
test and delete its right side. All k^2, curvature, twist and mixed
longitudinal derivatives remain in the operators (8.3).

For any real P,Q define J_r=P Q_r-Q P_r,
J_theta=P Q_theta-Q P_theta, J_s=H^-2(P DQ-Q DP).
A direct product rule gives

 partial_r(rJ_r)+partial_theta(J_theta/r-r tau J_s)
                   +partial_s(rJ_s)=r(P Lcal Q-Q Lcal P). (9.2)

Apply this with P=P^[j], Q=E_r P^[j], and the periodic weight
eta_j=rho_3/(j^2 h_j^2). In particular
eta_j'=(2j+8)u eta_j; no derivative of the multiplier is lost.
At wall i the exact Dirichlet conditions give
P_r=-theta_(i,r)P_theta, DP=-(theta_(i,s)+tau)P_theta.
Also E_r P=-r theta_(i,r)P_theta on that wall. Its COMPLETE
side flux in (9.2) is consequently

 sign_i theta_(i,r)P_theta^2 Z_i,
 Z_i=1+r^2 theta_(i,r)^2+r^2 H^-2(tau+theta_(i,s))^2,
                       sign_1=-1, sign_2=1.              (9.3)

The longitudinal conormal and the change in radial boundary position
are both included in Z_i. The radial cap flux is
r[P partial_r(E_rP)-(E_rP)P_r]. Periodicity cancels the longitudinal
end faces. The inner cap at r=delta tends to zero as delta decreases
to zero since j>=2. Multiplying (9.2) by eta_j therefore gives the
exact actual-fluid identity

 Cap_j(r)+sum_i sign_i integral_0^r integral eta_j
                       theta_(i,v)P_theta^2 Z_i ds dv
 =-integral_0^r integral_sector eta_j v P sum_(a>=0)(a+2)Q_a P
  +integral_0^r integral_sector eta_j' v H^-2
                         [P D(E_rP)-(E_rP)DP].            (9.4)

Every quantity in (9.4) uses the original common fluid and the two
original exposed walls. This test does not require a whole-space
extension, an added illumination, or a new Green operator.

Here is a complete finite specification of the degree being tested.
Use mathsf P_j from Section 8 and the exact endpoints (8.1). At
each s define the four scalar coefficient functions

 K_(j,8)=[r^(2j+8)] integral_theta1^theta2
           r[mathsf P_j partial_r(E_r mathsf P_j)
                              -(E_r mathsf P_j)partial_r mathsf P_j]dtheta,
 W_(j,7)=[r^(2j+7)] sum_i sign_i theta_(i,r)
                         (partial_theta mathsf P_j)^2 Z_i|theta_i,
 B_(j,6)=[r^(2j+6)] integral_theta1^theta2
                  mathsf P_j sum_(a=0)^6(a+2)Q_a mathsf P_j dtheta,
 J_(j,6)=[r^(2j+6)] integral_theta1^theta2 H^-2
        [mathsf P_j D(E_r mathsf P_j)-(E_r mathsf P_j)D mathsf P_j]dtheta.

Then set

 Xi_j=(2j+8)integral eta_j K_(j,8)
            +integral eta_j[W_(j,7)+B_(j,6)]
                               -integral eta_j' J_(j,6). (9.5)

These are finite coefficient extractions, not an unspecified remainder.
They use all P_(j,0),...,P_(j,8), all metric terms (8.3) through six,
the entire first two forced functions and their constants, v_j, the
last retained harmonic, and both wall expansions through order nine.
Actual Taylor formula with a finite number of uniform derivatives
justifies each coefficient extraction; no convergence of the field's
full Taylor tower is assumed. For the actual fields (9.4) gives Xi_j=0.

More strongly, the complete coefficient can be evaluated against the
raw residual for ANY provisional periodic states in Section 8:

                       Xi_j=-8G(j).                     (9.6)

Here is the boundary-defect proof, retaining every potentially
dangerous term. The equation error of mathsf P_j is O(r^(j+7)).
In the Green identity for it and E_r mathsf P_j, the extra products
P E_r(Lcal P)-(E_rP)Lcal P have order at least 2j+7. After the
volume factor r and radial integration they have order at least
2j+9, so they do not enter (9.5).

At the second wall write its trace as b_j r^(j+8)+O(r^(j+9)).
The leading angular derivative is j sigma_j h_j r^j. Its Euler
trace differs from the Dirichlet substitution in (9.3) by
(j+8)b_j r^(j+8). The part J_theta/r of the side flux therefore
has the additional degree-2j+7 coefficient

 b_j j^2 sigma_j h_j-(j+8)b_j j sigma_j h_j
      =-8j sigma_j h_j b_j
      =8j h_j mathfrak r_j/(j+8).                        (9.7)

All additional radial-position and longitudinal side terms have
two extra powers: the Dirichlet-leading radial derivative on the
wall is O(r^j), theta_(i,s)=O(r), and each such flux has its
explicit factor r. The first-wall residual is one order later and
cannot contribute. Consequently the exact Green identity says

 Xi_j=-8 integral eta_j j h_j mathfrak r_j/(j+8)
     =-8 integral rho_3 mathfrak r_j/[j(j+8)h_j].          (9.8)

Insert (8.7). Since h_(j+6)/h_j=w^-3,

 integral rho_3 L_(j+6)v_j/[j(j+8)h_j]
       =(j+6)/[j(j+7)] integral (v_j/h_(j+6))'=0.         (9.9)

The equality follows from its actual periodicity, with the entire
homogeneous constant retained. The other term in (9.8) is exactly
G(j). This proves (9.6). It shows at formula level which complete
old row this independent-looking original-field test returns.

## 10. Explicit eighth/ninth source evaluation, including its cap payment

The high wall coefficients in this section are coefficient labels
in the fixed finite expressions, not allowable physical variations.
Let H8=e_g f_(1,8)+a_g f_(2,8), H9=f_(1,9)-f_(2,9).
The complete new source in E_j^(3)/j is H9+6H8, by the direct
full odd response in aa913544e84338bb(1). It can also be checked
inside the present Euler test without using only that statement.

At fixed lower states, the explicit eighth-wall part of relative
degree seven is

 P_(j,7)|_8=j h_j[-f_(1,8)cos((j+7)theta)
                              +f_(2,8)sin((j+7)theta)].  (10.1)

The leading and first relative sections are
P_(j,0)=h_j sin(j theta) and
P_(j,1)=-j h_j[a_g cos((j+1)theta)+e_g sin((j+1)theta)].
The implicit equations (8.1) show that the explicit f_(i,8),f_(i,9)
parts of theta_i are respectively f_(i,8)r^7 and f_(i,9)r^8;
there is no f_(i,8)r^8 term. Indeed the derivative of the defining
implicit function is 1+O(r^2), as is cos(theta_1)^8 or the
corresponding shifted cosine at wall 2.

The needed angular-derivative coefficients on the walls are exactly

 wall 1: [r^j]P_theta=jh_j,
         [r^(j+1)]P_theta=-j(j+1)e_g h_j,
         [r^(j+7)]P_theta|_8=j(j+7)h_j f_(2,8);
 wall 2: [r^j]P_theta=j sigma_j h_j,
         [r^(j+1)]P_theta=j(j+1)a_g sigma_j h_j,
         [r^(j+7)]P_theta|_8=-j(j+7)sigma_j h_j f_(1,8).

Z_i has no explicit eighth/ninth coefficient at any order relevant
to W_(j,7): its nonconstant factors start at r^2. Substitution into
the WHOLE signed side expression in (9.5) now yields

                 W_(j,7)|_(8,9)
                      =j^2h_j^2[-8H9+12j H8].            (10.2)

For example the two eighth-wall coefficients multiplying e_g f_(1,8)
are 14(j+1) and -2(j+7); their sum is 12j. The analogous a_g term
has the same coefficient. Thus the source cannot be evaluated from
the normal displacement alone.

There is a nonzero cap payment. The cap integrand for two relative
indices l,v in the SAME phase has, after symmetrizing them, coefficient
(l-v)^2/2 times P_(j,l)P_(j,v). At degree eight the explicit new-wall
contribution comes from the pair (1,7), with combined factor 36.
The (0,8) cosine term integrates to zero, and the retained free
H_(j+8) term is orthogonal to H_j on [0,pi/2]. Endpoint corrections
containing f_(i,8) multiply a lower cap coefficient vanishing at that
endpoint; the degree-zero cap coefficient is identically zero.
Hence none supplies an omitted new-wall term. The elementary integrals

 integral_0^(pi/2)cos((j+1)theta)sin((j+7)theta)dtheta=1/6,
 integral_0^(pi/2)sin((j+1)theta)cos((j+7)theta)dtheta=-1/6

give from (10.1)

                    K_(j,8)|_(8,9)=-6j^2h_j^2 H8.       (10.3)

B_(j,6) and J_(j,6) use only relative sections through six and
have no explicit eighth/ninth coefficient at fixed v_j. Their
ENTIRE actual v_j dependence is retained in (9.8)--(9.9); it is
not asserted independent of the physical geometry. Multiplying
(10.2),(10.3) by the weights in (9.5) therefore gives exactly

 Xi_j|_(8,9)=integral rho_3[-8H9+12jH8-12(j+4)H8]
                        =-8 integral rho_3(H9+6H8).      (10.4)

This explicitly evaluates the complete eighth/ninth source row.
The radial cap pays the term that a wall-only calculation would miss.
Every lower contribution is the finite expression (9.5), and its
sum is evaluated by (9.6), not renamed as a free remainder. Thus
the Euler implementation returns the existing full G(j)=0 equation.
It supplies neither a sign for H9+6H8 nor an independent condition
on the other lower sources, for either actual phase.

## 11. Exact primitive consumer without an unaccepted two-pole premise

Appendix A is the full source-interface body, included for explicit
definitions. Its author assertions do not become predecessors by
being copied. The portion used in this proof is checked as follows.
Use its finite operators, both wall substitutions, and retained
primitive kernels. Set S5=f_(1,5)+f_(2,5), S7=f_(1,7)+f_(2,7),
D7=f_(1,7)-f_(2,7), Q5=Vstar S5+4L5, Q7=S7+B6.
The accepted P=0 entrance gives integral rho_2 Q5=integral rho_2 Q7=0.
Thus the ACTUAL based periodic primitives are
J5(s)=integral_0^s rho_2 Q5 and T7(s)=integral_0^s rho_2 Q7.
Also I_R'=rho_1 R and I_R=wJ. Every symbol R,L5,B6 below has
the full finite definition in Appendix A, rather than a sign assumption.

For clarity the small residue check is part of this whole proof.
In the full normalized array at parameter zeta=-3, the first
particular residue is
-(Qhat_0 V2+Qhat_1 V1+Qhat_2 V0)_(tag2)/4.
Only its tag-2 sine input contains J. Using L_s=partial_s+l+2u,
L_s J=R/tau+lJ, the direct product rule gives

 (L_s^2+V0-tau^2)J=Vstar J+[R'+(4l+2u)R]/tau.

Therefore its sine residue is Ps=Ps0-(3/4)Vstar J, with Ps0
exactly the complete extraction (A.10) in Appendix A. The full
degree-four-state residue is K=-2 T_2 R2, R2=Res_(-3)E2,
and A_2 K=-2R2. Keeping its propagated odd response, the final
residue has fifth-wall part -Ps S5+K(f_(1,5)-f_(2,5)); define
H3 by subtracting precisely that part from the entire finite
residue (A.11). Integration of A_3(KI)=K A_1 I+I A_2 K,
with every periodic endpoint retained, gives

 C1=(2/3)integral rho_3[Ps0 S5+K B-H3-2I R2]
                 +(1/2)integral rho_1 R J5
                               +2integral rho_2 I_R L5. (11.1)

In deriving the middle term, integrate
integral rho_2 I_R Q5=-integral I_R' J5. This pays the derivative
of the nonconstant multiplier, not just the scalar period.

At zeta=-1 the seventh-wall input has full direct residues
-Vstar D7/4 and -2J S7 in E3/zeta. The descendant of the previous
seventh-wall state is regular there. Multiplication by the residue
normalization 6, followed by the SAME integration by parts for Q7,
therefore gives

 C9=C9low-(3/2)integral rho_3 Vstar D7
                   +12integral rho_1 R T7+12integral rho_3 J B6.
                                                                  (11.2)

C9low is the coefficient independent of the two seventh-wall labels
in the full finite formula. Appendix A specifies the whole extraction,
not a deleted unknown. Likewise

 C0=C0low+integral rho_3[6(e_g f_(1,8)+a_g f_(2,8))
                                           +f_(1,9)-f_(2,9)]      (11.3)

uses its stated infinity-coefficient convention; no unaccepted
zero cubic period is substituted. Equations (8.4)--(8.6), and the
tagged form in Appendix A, define all these quantities. Negative
parameter poles are algebraic residue tags, never physical origins.

Put z_j=(j+4)^2, D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1),
J_nm=(D9/2)J5+12D1 T7 and p_nm=integral rho_1 R J_nm.
Multiplying (11.1),(11.2) gives, with every lower source present,

 D9 C1+D1 C9=R_nm+p_nm,
 R_nm=(2D9/3)integral rho_3[Ps0 S5+K B-H3-2I R2]
       +2D9 integral rho_2 I_R L5
       +D1[C9low-(3/2)integral rho_3 Vstar D7
                                      +12integral rho_3 J B6].   (11.4)

This is the limited source algebra used in (7.2). No claim about
all other coefficients of the rational function has entered it.

Let G(zeta) be the entire rational finite prescription
integral rho_3 E3_zeta/zeta of Appendix A, with its full old
forced states. At positive even j, (8.9) and the accepted constant
response identify this with the actual necessary period. Define,
without any claim of vanishing,

 Delta_j=G(j)-C0-C9/(z_j-9)-C1/(z_j-1).                    (11.5)

The denominator z_m-z_n is nonzero since m>n; no primitive is
divided. Direct subtraction of (11.5) at n,m yields

 R_nm+p_nm=(D9 D1/(z_m-z_n))
                      [G(n)-G(m)-(Delta_n-Delta_m)],
 D9 C0-8C9=(D9/(z_m-z_n))
   [-(z_n-1)G(n)+(z_m-1)G(m)
                     +(z_n-1)Delta_n-(z_m-1)Delta_m].    (11.6)

These are exact finite-source comparisons. For the actual phases
G(n)=G(m)=0, giving the statement's two corrected simultaneous
rows. Substitution of the independently executed Euler test gives
G(j)=-Xi_j/8. Thus its skew combination is
-D9D1(Xi_n-Xi_m)/[8(z_m-z_n)] together with the full Delta
difference; its common-source combination is
D9[(z_n-1)Xi_n-(z_m-1)Xi_m]/[8(z_m-z_n)] together with the
printed Delta combination. By (9.6) neither is an additional row.

In particular even a future independent proof p_nm=0 would not
remove R_nm, the complete eighth/ninth source, or the Delta terms.
The old A07 assertion Delta_j=0 for all parameters is not a premise.
All-zero pole coefficients do not by themselves set the primitives
or the full parameter remainder to zero. In that branch the actual
rows additionally give Delta_n=Delta_m=0 at the two actual origins;
this still supplies no exclusion or all-parameter collapse. At no
point have we chosen homogeneous constants or primitive kernels
freely to cancel an actual source.

## 12. Precise outcome and next mathematical obstacle

The incident-preserving smoothing was applied to the full physical
source BEFORE weighting. Its distributional and radiation claims
were proved; its original plane, induced wall traces, all fluid
pieces, full tails, both product commutators and SUM column were
retained. The exact cancellation (5.1) and cross-wall coefficient
(6.5) show that this implementation returns the SAME logarithm,
with coefficient proportional to the original p_nm.

The distinct original-field Euler comparison was also carried out
through the full third source row. It includes an inhomogeneous
Euler forcing, moving-wall conormals, cap term and derivative of
the periodic multiplier. Its fully evaluated result is Xi_j=-8G(j),
with the eighth/ninth coefficient split explicitly between (10.2)
and (10.3). It therefore returns the two complete existing periods
and their corrected source combinations, including Delta_j.

There is no source-specific O(epsilon^(N+2)) upper bound here and
no incompatibility with the simultaneous rows. The two exact
implementations are dependent in the stated sense. This neither
refutes an independent physical estimate nor proves a universal
barrier for other original-field tests. The next useful input must
control the retained cross-wall localized source integral (5.2)
or the full Xi/source combination from an additional actual-source
correlation. Another use of the same smoothed source equation or
another homogeneous treatment of E_rP will reproduce the terms
already evaluated here. General N/X/CB/SC and the P=0/all-zero
higher-period cases remain OPEN.

## Appendix A. Complete primitive/source definitions

The following SOURCE_INTERFACE.md body is carried byte-for-byte from
A04 (SHA256 196028f1dadd751300bd26a595110fe8113aba9df99e523d7c9be6d338459719).
Its original status labels are retained. It supplies the complete finite
definitions; its assertions are used only to the extent reconstructed
inside Sections 8--11 of this whole proof. In particular its old
conditional two-pole consumer is superseded HERE by (11.5)--(11.6),
which retain the exact Delta_j correction and assume no full collapse.

<!-- BEGIN UNCHANGED SOURCE_INTERFACE.md -->
# Original primitive/source interface carried verbatim into A02

This file reproduces definitions and the conditional comparison from the
frozen A01 WHOLE_NEARFIELD_PAIRING.md, SHA256
4bbe5d6c645ff8bcb278b6c9c5217b344193766b0bddf0e3ff9023acd749256f.
These are AUTHOR_UNVERIFIED source-interface derivations, not new accepted
predecessors. A02 uses their explicitly defined fixed primitives as test
functions. Its asymptotic applies to ANY fixed smooth periodic A,B and
therefore does not require the old A07 rational collapse to be correct.
The whole third-row definition is the one in accepted aa913544e84338bb;
its carrying Sections 1--4 were reread this round. The conditional target
R_nm+p_nm=0 and D9 C0-8C9=0 retains exactly the status explained below.
The extraction preserves every lower-source definition and old constant.

## 2. Independent audit of the complete primitive substitution

All geometric functions in this section have the accepted definitions
of ca96da6a801f83a9, restated in Appendix A. Put

    A_j=tau partial_s+2j delta,  I_R=wJ,
    A_1 I=f_(1,5)-f_(2,5)+B, A_1 J=R,
    I_R'=rho_1 R.

These are the actual based periodic primitives; I_R(0)=I_R(L)=0.
The two P-zero scalar source equations are

    int rho_2 Q5=0, Q5=Vstar S5+4L5, S5=f_(1,5)+f_(2,5),
    int rho_2 Q7=0, Q7=S7+B6, S7=f_(1,7)+f_(2,7).

Here L5=H00-Hc R-2I*R, where I*R is the ordinary product of I and R.
The scalar H00 is defined by the complete
accepted four-row residue prescription, not an omitted error.

Define the ACTUAL periodic functions

    J5(s)=int_0^s rho_2 Q5,
    T7(s)=int_0^s rho_2 Q7.

Both vanish at 0 and L. Let R2=Res_(z=-3)E_z^(2),
K=-2 T_2 R2, where T_j g=w^(-j) int_0^s rho_j g.
The complete source formulas reconstructed in Appendix A are

    C1=(2/3) int rho_3 [Ps S5+K B-H3-2I R2],
    Ps=Ps0-(3/4)Vstar J,
    C9=C9low-(3/2)int rho_3 Vstar D7-12int rho_3 J S7,
    D7=f_(1,7)-f_(2,7),
    C0=C0low+6int rho_3[e f_(1,8)+a f_(2,8)]
                       +int rho_3[f_(1,9)-f_(2,9)].             (2.1)

The definitions of H3, Ps0, C9low, C0low and B6 are complete finite
coefficient extractions, given in Appendix A. In particular lower
source terms are never allowed to disappear under the label "low".

For an arbitrary smooth periodic real eta, integration by parts gives

    int rho_2 eta Q5=-int eta' J5.                              (2.2)

A nonconstant eta does not preserve the zero scalar equation without
this derivative cost. The corresponding formula for Q7 is
int rho_2 eta Q7=-int eta' T7.

Apply (2.2) with eta=I_R. Since rho_3 J=rho_2 I_R,

    int rho_3 Vstar J S5
       =-int rho_1 R J5-4int rho_2 I_R L5.

Therefore the FULL first two coefficients in (2.1) become

    C1=(2/3)int rho_3[Ps0 S5+K B-H3-2I R2]
                        +(1/2)int rho_1 R J5+2int rho_2 I_R L5,
    C9=C9low-(3/2)int rho_3 Vstar D7
                        +12int rho_1 R T7+12int rho_3 J B6.     (2.3)

There is no division by Vstar. Its zero set is unrestricted.

Put z_j=(j+4)^2 and

    D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1),
    J_nm=(D9/2)J5+12D1 T7,
    p_nm=int_0^L rho_1 R J_nm.                                 (2.4)

The precise full source identity is

    D9 C1+D1 C9 = R_nm+p_nm,                                   (2.5)

where

    R_nm=(2D9/3)int rho_3[Ps0 S5+K B-H3-2I R2]
            +2D9 int rho_2 I_R L5
            +D1[C9low-(3/2)int rho_3 Vstar D7
                                  +12int rho_3 J B6].          (2.6)

These are exactly the factors and signs in MAIN26(26.8). One additional
useful form, with every multiplier derivative paid, is

    p_nm=-int I_R rho_2[(D9/2)Q5+12D1 Q7]
        =(1/2)int [I_R' J_nm-I_R J_nm'].                       (2.7)

Thus p_nm is a skew primitive pairing, not a square.

The A07 assertion that the WHOLE third period is
C0+C9/((z+1)(z+7))+C1/((z+3)(z+5)) has no native acceptance.
Conditional on that full assertion, the two actual origins require

    R_nm+p_nm=0,  D9 C0-8C9=0.                                (2.8)

The second equation retains the eighth- and ninth-wall terms in (2.1).
The case C0=C1=C9=0 is retained in (2.8).
Our actual-source representation of p_nm below does not require the
unaccepted rational collapse: it applies to the defined actual
geometric primitives and to the accepted actual phase entrance.

## Appendix A. Complete finite source definitions and the pole audit

This appendix gives the exact source interface needed in Section 2.
It does not repeat A07's high-coefficient tables or claim its last
all-degree cancellation as a fact.

Set l=-tau'/(2tau), Kc=x^2+y^2, V0=k^2+Kc/4,
Vstar=V0-tau^2+l'+l^2, v=(f-b)/2 and

    xi_1=x'-tau y, xi_2=y'+tau x,
    eta_1=xi_1'-tau xi_2, eta_2=xi_2'+tau xi_1,
    Jop z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
    Gminus=xy(l'+l^2-tau^2)+(x xi_2+y xi_1)l
          +tau(x xi_1-y xi_2)+Kc xy/4
          +(x eta_2+y eta_1)/4+5xi_1 xi_2/12,

    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4.        (A.1)

Let c4=f_(1,4), g4=f_(2,4), d1=f_(1,5), d2=f_(2,5).
The complete earlier functions are

    B=2(ag4+ec4)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
      +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
      -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
      +u^2[-2ae-ax+ey+v+xy/2]
      +u[-2(ae)'-a'x+e'y+v']+v tau^2,

    V=[(ae)'+(a'x-e'y)/2-v'/2
                  +u(2ae+ax-ey-v-xy/2)]/tau
                         +3(ay+ex)/2+(x^2-y^2)/2,

    Q=d1-d2+B, I=T_1 Q, J=T_1 R, Lambda=(a^2-e^2)/2.          (A.2)

D0 says int rho_1 Q=int rho_1 R=0. The functions I,J and all their
derivatives are therefore periodic. Here T_j g=w^(-j)int_0^s rho_j g,
defined whenever the indicated full period is zero. Its exact identity is

    T_j A_j H=H-w^(-j)H(0), ker A_j=span{w^(-j)}.             (A.3)

The periodic kernels are not suppressed.

For a parameter zeta, let a normalized array V_j have pairs
(c_(j,q),s_(j,q)) at tagged frequency zeta+q, with offsets
q=2-j,4-j,...,j for j>=2; V_0=(0,1) at q=0, and V_1 has only q=1.
Put ell=l-(zeta+1)u and define

    T_q(C,S)=(C'+ell C-tau(zeta+q)S,
               S'+ell S+tau(zeta+q)C).

Multiplication M(B0,C0) by B0 X+C0 Y sends a pair (P,Q) at q to

    q+1: ((B0 P-C0 Q)/2,(C0 P+B0 Q)/2),
    q-1: ((B0 P+C0 Q)/2,(-C0 P+B0 Q)/2).

Let M_r=M(x,y), M_b=M(xi_1,xi_2), M_e=M(eta_1,eta_2).
The COMPLETE degree-raising array operators for 0<=a0<=6 are

    Qhat_a0=(a0+1)M_r^a0 T^2
       +a0(a0+1)M_r^(a0-1)M_b T
       +(a0+1)Kc M_r^a0/4
       +a0(a0+1)M_r^(a0-1)M_e/4
       +5a0(a0-1)(a0+1)M_r^(a0-2)M_b^2/24
       +k^2 1_(a0=0).                                      (A.4)

Zero-prefactor terms are omitted before negative powers are read.
Each derivative acts on the entire coefficient to its right.

For j<r and 1<=h<=r-j, set

    D_(j,q,h)(zeta)=sum_(v0=0)^h (-1)^(h-v0)
       binom(zeta+(j+q)/2,v0)binom((j-q)/2,h-v0),
    F_(i,m,h)=sum_(a1+...+ah=m; a_l>=1)
                                  product_l f_(i,a_l+1).

The binomials are finite falling-factorial polynomials. The two full
wall shifts are

    U_(1,r)=sum_(j<r,q,1<=h<=r-j) F_(1,r-j,h)D_(j,q,h)
                          [cos(hpi/2)c_(j,q)+sin(hpi/2)s_(j,q)],
    U_(2,r)=sum_(j<r,q,1<=h<=r-j) F_(2,r-j,h)D_(j,q,h)
          [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)].       (A.5)

Construct G_j=-sum_(a0=0)^(j-2)Qhat_a0 V_(j-2-a0).
The particular pair at q<j is G_(j,q)/[(j-q)(2zeta+j+q)].
Append the top cosine -U_(1,j) minus all particular cosines.
At odd j append the top sine
-sin(jpi/2)[U_(2,j)+sum_(q<j)sin(qpi/2)p_(j,q)^s].
Even top sines are the complete forced states below.

In the same periodic gauge as A07,

    Z1=-zeta^2(zeta+3)Lambda/(zeta+2)
        -zeta(zeta+3)I/(zeta+2)
        -2zeta J/[(zeta+1)(zeta+2)]-zeta V/(zeta+2),

    Z2=C4(zeta)w^-2-(zeta+5)/(zeta+4) T_2 E2,
    C4(zeta)=zeta^4 H4(0)/24
              +zeta^3[I(0)Lambda(0)+H4(0)/4-a(0)e(0)v(0)],
    H4=a^4-6a^2e^2+e^4.                                    (A.6)

The choice of C4 is a scalar gauge for computing the period, not the
actual field's constant. On D0 and P=0 the complete constant-response
laws of aa913544e84338bb make the scalar period independent of the
two old constants. Their entire forced descendants, not just their
leading harmonic, are kept in (A.4)--(A.6).

For E2 construct through j=5 using s_(2,2)=Z1,s_(4,4)=0 and set

    E2=U_(1,6)+U_(2,6)+G_(6,-4)^c/[10(zeta+1)]
               +G_(6,0)^c/[6(zeta+3)]+G_(6,4)^c/[2(zeta+5)].

For E3 reconstruct through j=7 with s_(2,2)=Z1,s_(4,4)=Z2,
s_(6,6)=0 and set

    E3=U_(1,8)-U_(2,8)+G_(8,-6)^c/[14(zeta+1)]
       +G_(8,-2)^c/[10(zeta+3)]+G_(8,2)^c/[6(zeta+5)]
                                +G_(8,6)^c/[2(zeta+7)],       (A.7)

with the full G_8=-sum_(a0=0)^6 Qhat_a0 V_(6-a0).
These are precisely the complete finite prescriptions in aa913.
The signed odd parameter poles below are rational coefficient
extractions. Their tags are not combined into physical odd-origin
wall equations.

Write G(zeta)=int rho_3 E3/zeta. The pole coefficients have definitions

    C9=6 Res_(zeta=-1)G, C1=2 Res_(zeta=-3)G.                 (A.8)

For the constant coefficient use the A07 convention
C0=int rho_3(e1-16e3), e_j=[zeta^j]_(zeta=infinity)E3.
Its equality with int rho_3 e1 uses A07's unaccepted zero third-degree
period. Either convention has the same explicit eighth/ninth source
contribution in (2.1); those terms have no e3 contribution.

Here is an independent check of the small pole interface, without
re-expanding the high-coefficient tables. At zeta=-3 set
L_s=partial_s+l+2u. The complete regular input to the first residue is

    V0 at tag0=(0,1), V1 at tag1=(3a,3e),
    V2 at tag0=(3tau u/2,[Vstar-8tau^2+4lu+4u^2+2u']/8),
    V2 at tag2=(3(2ae-v),3(J-V)).

Consequently the first particular residue at relative degree four is

    (Pc,Ps)=-(1/4)[Qhat_0 V2+Qhat_1 V1+Qhat_2 V0]_(tag2,-3). (A.9)

Its top cosine is -Pc. The full second-state residue is
K=Res_(-3)Z2=-2T_2 R2, R2=Res_(-3)E2; by accepted ca96 the
complete E2 period has no pole at -3, so K is periodic and
A_2 K=-2R2. Its homogeneous kernel is retained by (A.3) and the
accepted zero constant-response law.

To make the local Ps0 coefficient explicit, let
Wc=2ae-v and put
Dloc=[Qhat_1 V1+Qhat_2 V0]^s_(tag2,-3), the sine component
of that pair, using (A.4).
Then

    Ps0=(3/4)[(L_s^2+V0-tau^2)V
                         +2tau L_s Wc+tau'Wc]
             -3[R'+(4l+2u)R]/(4tau)-Dloc/4.                (A.10)

Indeed L_s J=R/tau+lJ, so

    (L_s^2+V0-tau^2)J
                  =Vstar J+[R'+(4l+2u)R]/tau.

Only Qhat_0 acting on the tag2 input of V2 contains J in (A.9).
This proves Ps=Ps0-(3/4)Vstar J, including every multiplier derivative.

Let R3=Res_(-3)E3 and define

    H3=R3+Ps(d1+d2)-K(d1-d2).                               (A.11)

This definition is an explicit finite extraction from (A.4)--(A.7).
The first residue section occurs at relative degree four. Its only
single fifth-wall shift into the final wall row has tag2 derivative
factor -1 and tag4 derivative factor +1 at zeta=-3. The second-wall
sine signs are -1,+1. It contributes exactly
-Ps(d1+d2)+K(d1-d2).
Fresh later divisors at this pole have tag 6-j, unreachable from a
harmonic newly introduced by a fifth or higher wall coefficient.
Thus R2,K and H3 retain all lower terms, with no additional fifth or
higher source hidden in H3. The raw pole in E3/zeta has the factor
-1/3, proving the C1 formula in (2.1).
The identity A_3(KI)=K A_1 I+I A_2 K and complete periodicity give
the printed integration-by-parts form of C1.

For L5, take the entire Rminus=Res_(-1)E2 from (A.4)--(A.7).
Extract its term H0 independent of J,J',J'',J''' before making
primitive substitutions, and put H00=H0-Vstar(d1+d2)/4. Accepted
ca96da6a801f83a9 proves exactly

    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4,
    int rho_2[Vstar(d1+d2)+4(H00-HcR-2I*R)]=0.              (A.12)

This specifies every term of L5. It is not an independently adjustable
function.

Let g1=[zeta^1]_(zeta=infinity)E2 and set B6=g1-S7.
The complete sixth/seventh dependence is

    g1=S7+4(e f_(1,6)-a f_(2,6))+g1low.                    (A.13)

The coefficient 4 comes from the difference
zeta(zeta+5)-zeta(zeta+1) in the forced degree-five harmonic and the
direct first-odd displacement. The accepted full P-zero scalar is
int rho_2 g1=0. Thus (A.13) defines Q7 and T7 with all terms present.

The complete seventh source enters E2 as zeta S7 and hence Z2 as
-zeta(zeta+5)/(zeta+4) T_2 S7. Its propagated degree-four column is
regular at -1,-3. The direct degree-two displacement in E3/zeta is

    s20 D7+(zeta+2)Z1 S7/zeta,
    s20=-[ell'+ell^2-zeta^2 tau^2+V0]/[4(zeta+1)].

At -1 its two residues are -Vstar/4 and -2J. Multiplying by 6 in
(A.8) proves the C9 formula in (2.1).
Define C9low as the coefficient of this FULL formula independent of
both seventh-wall coefficients; equivalently subtract these two
explicit contributions from the fully defined C9.
The eighth/ninth contribution to E3/zeta is
6(e f_(1,8)+a f_(2,8))+f_(1,9)-f_(2,9).
The factor 6 is the difference
zeta(zeta+7)-zeta(zeta+1), including the complete odd response.
Define C0low by subtracting exactly these displayed terms from C0.
No bulk term at this degree contains eighth/ninth coefficients.

These are coefficient extractions from the fixed original finite
source. They are not deformations or independent physical variations.
They independently justify the small-source algebra used in (2.1)--(2.7).
They do not establish the unaccepted full A07 rational collapse.

