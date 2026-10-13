# F2 continuation01 — a source-matched Green consumer of the loaded carrier filter

AUTHOR CANDIDATE ONLY. No fact_submit, no native acceptance, no descendants.
The direct human quota override and LIVE_STAGE.json were actually read.
The former 03:33:50 absolute stop is superseded; no replacement time is set.
The old F2 body is preserved. This continuation uses the same original fields.

Every complete-wall identity is applied to one U_j on its OWN G_j.
On Gamma_i^s, Cauchy traces are those of U_i. The local common germ is
identified only through the specified sector in the unbounded common
exterior E; no field identification on any hidden fluid is used.

## 1. First saved exact pairing

Fix one original obstacle and U=p+s on its entire connected own exterior G.
The material-outward normal is nu, q=partial_nu U, and p=exp(ik d.x).
Write X=a_axis cross(x-o), K=X.grad, a=X.nu, V=X-a nu,
H=div_Gamma nu, A=V.grad_Gamma and

    B=-div_Gamma(a grad_Gamma)-k^2 a,
    C_K=[[A,a],[B,A-Ha]].                              (C1.1)

For the ACTUAL carrier frequency m in the exact X entrance, set

    P=K^2+m^2, W=PU,
    Z=KU-Kp=Ks.                                       (C1.2)

W is a Helmholtz field with incident part Pp. Z is the concrete
source-matched outgoing partner; no added physical illumination is used.
Let b_W=W|Gamma and q_W=partial_nu W. Its complete Cauchy pair is

    b_W=A(aq)+a(A-Ha)q,
    q_W=B(aq)+(A-Ha)^2q+m^2q.                         (C1.3)

The partner has the complete wall pair

    f_Z=aq-Kp,
    g_Z=(A-Ha)q-partial_nu Kp.                        (C1.4)

Thus neither the second-wall load nor its normal response is suppressed.
For F_o the full centered FF4 amplitude, c=exp(ik d.o), and
beta=k/(8pi^2), the full Green pairing is

    int_Gamma [conj(f_Z) q_W-b_W conj(g_Z)]
      = c conj([K_S P(K_S)F_o](d))
          + i beta int_S2 [P(K_S)F_o] conj(K_S F_o).   (C1.5)

All integrals on Gamma use the COMPLETE original wall. On the right,
the first term is the retained pairing with the entire Pp and the second
is the entire outgoing/outgoing flux. The full proof and its local
load application are developed below; nothing here claims a sign or
exclusion of a matching pair.

On the exact second wall f(theta,t)=a_2 t^4+g(theta)t^5, the actual
leading U coefficient is F_n(theta)H_n, where
F_n=c_+ exp(im theta)+c_- exp(-im theta). The exact first load is

    [t^(n+4)]b_W=-n cos(n alpha)(g''F_n+2g'F_n').      (C1.6)

For m>r, g=epsilon cos(r theta), both this load and g'F_n lie in
the four frequencies +/-m +/-r, disjoint from +/-m. Consequently

    int_T (g''F_n+2g'F_n') conj(F_n')=0.              (C1.7)

This is an exact orthogonality, not a smallness estimate. It explains
why directly pairing the first load with the unshifted KU carrier
does not produce coercivity. Section 5 uses the actual forced sideband;
Sections 3 and 6 retain all later terms in the complete Cauchy pair.

## 2. Proof of the complete pairing, including every source term

Use the sesquilinear complete-wall form

    I_Gamma(v,w)=int_Gamma [conj(v) partial_nu w
                                      -w partial_nu conj(v)].

Green on G intersect B_L(o), whose inner normal is -nu, says this
equals the same form on the outer sphere whenever v,w solve Helmholtz.
This holds for W and KU, even though neither is declared outgoing.

For any outgoing h with centered FF4 amplitude H_h,

    I_S(p,h)
       =int_S [conj(p)partial_R h-h partial_R conj(p)]
       =-conj(c) H_h(d).                              (C1.8)

This is the source representation proved in accepted edce6d1507222d53,
proof section 2. Its fixed-order differentiated expansions follow from
the outgoing representation on a fixed enclosing surface. K is tangent
and divergence free on S_L(o), so integration by parts moves a K from
either factor to the other with a minus sign. Thus, writing

    z=conj(c)[K_S P(K_S)F_o](d),
    M_m=sum_(j in Z) j(m^2-j^2)||F_(o,j)||_L2(S2)^2,   (C1.9)

the four terms of I_Gamma(KU,W) are exactly

    incident/incident:                  0,
    conj(Kp) against P(K)s:             z,
    conj(Ks) against P(K)p:             conj(z),
    conj(Ks) against P(K)s at infinity: beta M_m.       (C1.10)

Here F_(o,j) is the jth azimuthal Fourier component on the complete
sphere. Its smoothness makes the fixed third-moment series absolutely
convergent. The last equality follows from

    int_S2 [P(K_S)F_o]conj(K_S F_o)=-i M_m,
    lim I_S(Ks,Ps)=i beta int_S2 (PF_o)conj(K_S F_o).

There is no discarded remainder: finite-radius pairings in the first
three lines are exact; the differentiated outgoing expansions make the
last limit valid with a vanishing error. Consequently

    I_Gamma(KU,W)=2 Re z+beta M_m,
    I_Gamma(Kp,W)=z,
    I_Gamma(Z,W)=conj(z)+beta M_m.                     (C1.11)

This proves (C1.5) and evaluates its real and imaginary parts. In
particular its imaginary part is -Im z, while its real part is
Re z+beta M_m. M_m is a SIGNED moment, not a nonnegative energy.

The original source is explicit. Put b_vec=a_axis cross d,
c_vec=a_axis(a_axis.d)-d, z_x=x-o, and delta=d.nu. Then

    Kp=-ik(b_vec.z_x)p,
    P(K)p=[m^2+ik(c_vec.z_x)-k^2(b_vec.z_x)^2]p,
    partial_nu Kp=[-ik(b_vec.nu)
                       +k^2(b_vec.z_x)delta]p,
    partial_nu P(K)p={ik(c_vec.nu)
       -2k^2(b_vec.z_x)(b_vec.nu)
       +ik delta[m^2+ik(c_vec.z_x)-k^2(b_vec.z_x)^2]}p. (C1.12)

Thus axial incidence has Kp=0 but still P(K)p=m^2p. The W source
never becomes zero merely because the partner is outgoing.
On an enclosing sphere it remains exactly

    (partial_L-Lambda_out)W
        =P(K)(partial_L-Lambda_out)p.                 (C1.13)

The full identities hold separately on both original own exteriors.
Equal far fields make their right sides identical; they identify no
fields on hidden bounded common-fluid components.

## 3. Exact finite normal trace on the loaded second wall

This makes the normal entry in (C1.5) explicit rather than treating
the nonzero Dirichlet load as the entire Cauchy data. Take the actual
common analytic germ supplied by 24e75b775030b033. With transverse
coordinates (t,b) along (v_2,w_2), set rho=b-f(theta,t),

    uhat(theta,t,rho)=U(theta,t v_2+(rho+f)w_2),
    h_l=partial_rho^l uhat(theta,t,0), h_0=0,
    f=a_2 t^4+g(theta)t^5.

Let c_alpha=cos alpha, s_alpha=sin alpha, Q=R-c_alpha t+s_alpha(rho+f),
A_c=Q^(-2), B_c=Q^(-1), and, evaluated at rho=0 unless differentiated,

    J=1+f_t^2+A_c f_theta^2,
    C=-f_tt+B_c(c_alpha f_t+s_alpha)-A_c f_thetatheta.

The full original PDE is

    J uhat_rhorho-2f_t uhat_trho-2A_c f_theta uhat_thetarho
       +uhat_tt+A_c uhat_thetatheta-B_c c_alpha uhat_t
       +k^2 uhat+C uhat_rho=0.                        (C1.14)

Here J and C have their displayed rho dependence when the equation is
differentiated. Evaluation and one rho derivative give the complete
finite closure

    J h_2=2f_t h_(1,t)+2A_c f_theta h_(1,theta)-C h_1,

    J h_3=2f_t h_(2,t)+2A_c f_theta h_(2,theta)
       +2A_(c,rho) f_theta h_(1,theta)-h_(1,tt)
       -A_c h_(1,thetatheta)+B_c c_alpha h_(1,t)
       -(k^2+C_rho)h_1-(J_rho+C)h_2,                 (C1.15)

where

    B_(c,rho)=-s_alpha B_c^2,
    A_(c,rho)=-2s_alpha B_c^3,
    J_rho=A_(c,rho)f_theta^2,
    C_rho=B_(c,rho)(c_alpha f_t+s_alpha)
                                    -A_(c,rho)f_thetatheta.

Since J>0 these are actual finite jet identities; no spectral or
resonance inverse is used. The pullback of K is D_theta=partial_theta
-f_theta partial_rho. Hence

    b_K=-f_theta h_1,
    r_K:=partial_rho(KU)|wall=h_(1,theta)-f_theta h_2,
    b_W=-f_thetatheta h_1-2f_theta h_(1,theta)+f_theta^2 h_2,
    r_W:=partial_rho W|wall
       =h_(1,thetatheta)+m^2h_1-f_thetatheta h_2
                       -2f_theta h_(2,theta)+f_theta^2 h_3. (C1.16)

Choose sigma=+1 or -1 according to the ACTUAL material-outward normal,

    nu=sigma [w_2^phys-f_t v_2^phys
                    -f_theta/(R-X)e_theta]/sqrt(J).

For T=K or W, the full normal trace is therefore

    q_T=sigma/sqrt(J)
          [J r_T-f_t partial_t b_T-A_c f_theta partial_theta b_T].
                                                               (C1.17)

The term f_theta^2 h_2 in b_W and every h_3 term in q_W are retained.
The partner's actual wall entries in (C1.5) are b_K-Kp and
q_K-partial_nu Kp. Equations (C1.12),(C1.15)--(C1.17) give all of them.
On the remainder of the original wall, (C1.1)--(C1.4) give the complete
coordinate-free entries, so the collar calculation deletes no wall.

For completeness, the coordinate-free matrix follows from, for any
Helmholtz u with boundary pair (b,q_u),

    (Ku)|Gamma=A b+a q_u,
    partial_nu Ku=B b+(A-Ha)q_u.                       (C1.18)

In the lower row use partial_nunu u=-(Delta_Gamma+k^2)b-Hq_u,
the mixed Hessian identity, and
grad_Gamma a=S V-D_nu X, where S=D_Gamma nu. These cancel the
curvature contribution to the tangential gradient and leave
-div_Gamma(a grad_Gamma)b-k^2 a b. Repeating (C1.18), valid because
[Delta+k^2,K]=0, proves (C1.3) on the whole smooth wall.

## 4. The first load has a strictly positive scalar-matching defect

Put N=n cos(n alpha), and retain the ACTUAL leading angular coefficient

    F_n=c_+ exp(im theta)+c_- exp(-im theta),
    S_0=|c_+|^2+|c_-|^2>0, D_0=|c_+|^2-|c_-|^2.

The strict slope hypotheses imply m>r, as proved in source 24, section 5.
Since h_1=N F_n t^(n-1)+O(t^n), (C1.16) gives, uniformly in theta,

    b_K=-N B_0 t^(n+4)+O(t^(n+5)), B_0=g'F_n,
    b_W=-N L_0 t^(n+4)+O(t^(n+5)),
                         L_0=g''F_n+2g'F_n'.           (C1.19)

These are traces of the original total derivatives. The incident terms
must still be subtracted when they are used for outgoing fields.
For sigma,tau in {+1,-1}, the four frequencies sigma m+tau r are
distinct. At that frequency, with a_(sigma,tau)=(epsilon/2)c_sigma,

    (B_0)hat=i tau r a_(sigma,tau),
    (L_0)hat=-(r^2+2 sigma tau mr)a_(sigma,tau)
            =i(tau r+2 sigma m)(B_0)hat.              (C1.20)

Orthogonality of these four circle characters now evaluates the
complete two-column Gram form:

    ||B_0||_2^2=pi epsilon^2 r^2 S_0,
    ||L_0||_2^2=pi epsilon^2 r^2(r^2+4m^2)S_0,
    int_T conj(B_0)L_0=2pi i epsilon^2 r^2 m D_0.

Thus the EXACT minimizer and residual for arbitrary complex scalars are

    zeta_load=2im D_0/S_0,
    min_(zeta in C)||L_0-zeta B_0||_2^2
      =pi epsilon^2 r^2 [r^2 S_0
                    +16m^2|c_+|^2|c_-|^2/S_0]
      >=pi epsilon^2 r^4 S_0>0.                       (C1.21)

This includes a single signed carrier and every relative phase of the
two carriers. It does not impose a travelling-wave or real-phase
restriction, and it uses the nonzero g''F_n+2g'F_n' load directly.

Let Gamma_2^s be one selected ACTUAL full-circle branch 0<t<s of wall 2
(the negative branch has the same conclusion with |t|). With its actual
surface measure dS=(R-X)sqrt(J)dtheta dt, define

    B_load(s)=inf_(zeta in C) int_Gamma_2^s |b_W-zeta b_K|^2 dS.

Then, for the fixed original field and geometry as s decreases,

    B_load(s)= [R N^2 pi epsilon^2 r^2/(2n+9)]
       [r^2 S_0+16m^2|c_+|^2|c_-|^2/S_0] s^(2n+9)
                  +O(s^(2n+10))>0.                  (C1.22)

Here the infimum really includes scalars depending on s and unbounded
a priori. To justify the asymptotic, divide all three exact Gram entries
of (b_K,b_W) by s^(2n+9). Uniform analytic remainders in (C1.19) make
these entries converge with O(s) error to R N^2/(2n+9) times the entries
above. The b_K diagonal tends to a strictly positive number. The exact
minimizer int conj(b_K)b_W/int|b_K|^2 therefore stays bounded and tends
to zeta_load. Substitution in the exact Schur complement proves (C1.22).

This is a finite Cauchy trace defect, not F1's angular energy identity.
It forbids removing the loaded second wall by adding one scalar multiple
of KU. It supplies no estimate for the rest of the wall or the normal
trace in (C1.5).

## 5. The actual first normal response is nonzero, but its first self-flux is real

The load calculation can be joined to the accepted COMPLETE first
resonant row, rather than assigning an arbitrary normal density.
In this paragraph kappa=1/R and lambda_n=kappa^2(1/4-m^2). Put

    N_1=n+3, M=mu(n+3)>m+r,
    c_n=2n(n+4)/[kappa eta sin(alpha)(n+3)],
    gamma_n=4c_n/(n+1), J_n=k^2+lambda_n,
    T_(n+3)=kappa^2(partial_theta^2+M^2).

The strict inequality for M is the original strict slope hypothesis.
Let A_(n+3) be the actual harmonic coefficient of H_(n+3) in the
transformed field V. Accepted 652aba28e912217b, proof Part A sections
2--3, gives, because ALL coefficients below this actual n are zero,

    T_(n+3) A_(n+3)
       =f_n F_n+c_n[L,g]F_n-gamma_n J_n gF_n,         (C1.23)

where f_n is the real scalar in that accepted row and
L=kappa^2(partial_theta^2+1/4). The scalar term need not be set to
zero: it contributes only the original carrier, which the actual
differential P annihilates. No later free kernel is set to zero.

For nu=sigma m+tau r put

    Delta_nu=m^2-nu^2,
    E_nu=[c_n kappa^2 Delta_nu-gamma_n J_n]
                       /[kappa^2(M^2-nu^2)] in R.     (C1.24)

There is no zero denominator here, since M>m+r. With the actual
coefficients a_(sigma,tau) from (C1.20), the full degree-n+3 coefficient
of W is G(theta)H_(n+3), where

    G=sum_(sigma,tau) Delta_nu E_nu a_(sigma,tau)exp(i nu theta)
                                      +G_ker(theta). (C1.25)

If M is an integer, G_ker is (m^2-M^2) times the ACTUAL two free
coefficients at frequencies +/-M; otherwise it is zero. These
coefficients remain unrestricted. The known mixed coefficients at
degrees n,n+1,n+2,n+3, other than A_(n+3)H_(n+3), have only carrier
frequencies and are killed by P. The physical restoring factor is
theta independent, so it does not change this first surviving degree.

In fact G is nonzero. Choose any sigma with c_sigma nonzero. The two
values Delta_(sigma m+r) and Delta_(sigma m-r) differ by -4 sigma mr.
Since c_n is nonzero, the two numerators in (C1.24) cannot both be zero.
Both Delta values are nonzero, and the free frequencies +/-M cannot
cancel either sideband. Consequently W has ACTUAL first transverse
degree n+3, with a nonzero full normal coefficient

    q_W=sigma_normal (n+3)cos((n+3)alpha)
                         G(theta)t^(n+2)+O(t^(n+3)).  (C1.26)

The symbol sigma_normal here is the physical orientation in (C1.17),
not a signed Fourier index. This is consistent with the exact finite
normal formula and does not make W a two-wall solution.

This computation also evaluates why the first self-flux supplies no
positive radiation lower bound. Distinct frequencies and real E_nu give

    int_T conj(L_0)G
        =2pi sum_(sigma,tau)|a_(sigma,tau)|^2
                                  Delta_nu^2 E_nu in R.        (C1.27)

The free kernels contribute zero here by their distinct frequencies,
not by deletion. Thus the leading s^(2n+7) term of
int_Gamma_2^s conj(b_W)q_W is REAL. More explicitly it is

    -sigma_normal R N (n+3)cos((n+3)alpha)/(2n+7)
       * [int_T conj(L_0)G] s^(2n+7)+O(s^(2n+8)).      (C1.28)

Its imaginary part is O(s^(2n+8)). The strictly positive trace defect
(C1.22) therefore cannot be inserted unchanged into an imaginary
Green flux. This conclusion is valid for arbitrary phases of c_+,c_-
and with the entire next resonant kernel present.

## 6. A positive complete radiation matrix and its explicit source mismatch

Define the second outgoing field V_P=P(K)s=W-P(K)p. The pair
(Z,V_P) uses only derivatives of the SAME original scattered response.
For any zeta in C set

    R_zeta=P(K)-zeta K,
    v_zeta=R_zeta s, I_zeta=R_zeta p,
    b_zeta=b_W-zeta b_K,
    q_zeta=q_W-zeta q_K.

Its FULL wall pair is

    v_zeta|Gamma=b_zeta-I_zeta,
    partial_nu v_zeta=q_zeta-partial_nu I_zeta.

Thus the complete original-domain radiation identity is

    gamma ||(P(K_S)-zeta K_S)F_o||_2^2
      =Im int_Gamma conj(b_zeta-I_zeta)
                              (q_zeta-partial_nu I_zeta),
    gamma=k/(16pi^2).                                 (C1.29)

Equivalently, the entire source calculation in Section 2 gives

    Im int_Gamma conj(b_zeta)q_zeta
      =-Im{conj(c)[Q_zeta(K_S)F_o](d)}
                         +gamma||R_zeta(K_S)F_o||_2^2,
    Q_zeta=P^2+(conj(zeta)-zeta)PK-|zeta|^2 K^2.        (C1.30)

The operator Q_zeta is the formal sphere adjoint R_zeta^*R_zeta,
including its purely imaginary odd coefficient. For clarity, the
incident/incident flux is zero because I_zeta is entire. Moving finite
K derivatives on the complete sphere makes the two mixed terms
-conj(c)[Q_zeta F_o](d) and its complex conjugate with the opposite
sign; dividing their sum by 2i yields the first term in (C1.30).
The remaining outgoing term gives gamma||R_zeta F_o||^2. This proves
the formula also for complex zeta without a real-coefficient shortcut.

There is actual strict positivity for this two-column radiation form
under the exact X physical entrance. Write

    E_K=gamma||K_S F_o||_2^2,
    E_P=gamma||P(K_S)F_o||_2^2,
    Z_KP=gamma int_S2 (P F_o)conj(K_S F_o)=-i gamma M_m.

Then

    E_K>0, E_P E_K-|Z_KP|^2>0.                        (C1.31)

Here is a full proof using the original source. Work first in G_1,
whose exact first-wall patch is invariant under K. On that entire
patch b_K=b_W=0. Hence

    (V_P-zeta Z)|Gamma_1^s=-(P(K)-zeta K)p.            (C1.32)

Let h=|a_axis cross d|, rho=R-t>0 and x_t=k^2 rho^2 h^2. At a fixed
t, choose the angular origin so that d_perp.e_r=h cos(theta) and
(a_axis cross d).e_r=h sin(theta). Multiplying by conj(p), whose
modulus is one on real space, gives the exact trigonometric polynomial

    [(P-zeta K)p]conj(p)
       =m^2-ik rho h cos(theta)-x_t sin^2(theta)
                                      +ik zeta rho h sin(theta).

Its four harmonics are orthogonal, including for complex zeta. Thus

    int_T |(P-zeta K)p|^2 dtheta
      =2pi[(m^2-x_t/2)^2+x_t/2+x_t^2/8
                                           +|zeta|^2 x_t/2].  (C1.33)

In particular, since the EXISTING m is a positive integer, the right
side is at least 2pi C_m, where

    C_m=m^4-(2/3)(m^2-1/2)^2
        =m^4/3+2m^2/3-1/6>0.                         (C1.34)

This bound holds for all x_t>=0 and all complex zeta. With the complete
first-patch measure dS=(R-t)sqrt(1+16a_1^2 t^6)dtheta dt, it provides
an explicit positive source mismatch on any nonempty t interval.
It remains positive for axial incidence, where it equals 2pi m^4
before multiplication by the meridional area factor.

If P(K_S)F_o=zeta K_S F_o, outgoing uniqueness and continuation on
the ORIGINAL connected G_1 give V_P-zeta Z=0 there. This contradicts
(C1.32)--(C1.34). Also K_S F_o cannot vanish: otherwise Ks_1=0.
The first wall then forces Kp=0, which forces axial incidence; but
KU=Ks=0 would contradict b_K's nonzero coefficient -N g'F_n from
(C1.19) in the common analytic germ. Thus E_K>0 and Cauchy--Schwarz
is strict, proving (C1.31). Because the original equal pair has one
common F_o, this is the same matrix for both exteriors. No equality
on a hidden fluid component is used.

The radiation minimizer is zeta_rad=Z_KP/E_K, with the exact positive
residual E_P-|Z_KP|^2/E_K. This does NOT identify zeta_rad with
zeta_load, nor compare that residual to the local positive number
(C1.22). Both are necessary conditions on a hypothetical original
pair. Such a comparison would require a new complete source estimate.

## 7. A direct test of the positive load and its exactly retained volume cost

One can test the positive number in (C1.22) directly. This is a
complementary forced test, not a replacement of W by a zero-wall field.
Work on the original G_2. Fix s>0 small, and choose a real nonnegative
smooth wall cutoff chi_s supported in the selected full-circle annulus
s/2<t<s. Choose it nonzero, and set

    a_s(y)=chi_s(y)b_zeta(y), y in Gamma_2.

Extend a_s by zero over the rest of the COMPLETE original wall. For a
small positive normal width delta_N, the smooth original wall has
Fermi coordinates x=y+rho nu_2(y), rho>=0 into G_2, over this support.
Choose chi_N in C-infinity([0,infinity)), equal to 1 near 0 and zero
for u>=1, and define a compactly supported test in the own-fluid tube by

    phi_delta(y,rho)=rho chi_N(rho/delta_N)a_s(y).      (C1.35)

Extend it smoothly by zero outside the tube. It has EXACT boundary data

    phi_delta|Gamma_2=0,
    partial_nu phi_delta=chi_s b_zeta.                (C1.36)

The test does not solve homogeneous Helmholtz. Its ENTIRE forcing is
explicit. Set f_delta(rho)=rho chi_N(rho/delta_N). With the actual
parallel-surface metric, mean curvature H_rho and transported a_s,

    H phi_delta=f_delta'' a_s+H_rho f_delta' a_s
                  +f_delta Delta_(Gamma_rho)a_s+k^2f_delta a_s,
    H=Delta+k^2,
    f_delta''=(2chi_N'(u)+u chi_N''(u))/delta_N,
    f_delta'=chi_N(u)+u chi_N'(u), u=rho/delta_N.       (C1.37)

The tangential Laplacian includes all derivatives of chi_s and the
complete actual metric. These terms and the curvature term are not
deleted in the exact identity. Integration by parts on the entire G_2,
with inner normal -nu_2 and no infinity term because phi_delta is
compactly supported, gives

    int_G2 (R_zeta U_2) H conj(phi_delta)
                  =-int_Gamma2 chi_s |b_zeta|^2.      (C1.38)

Indeed the zero trace of phi_delta removes the term involving
q_zeta, and its retained normal trace in (C1.36) gives the negative
right side. This vanishing is justified by its explicit trace, not by
assuming that W has zero boundary or zero normal data.

The complete incident/response split of this number is

    int_G2 I_zeta H conj(phi_delta)
                 =-int_Gamma2 I_zeta chi_s conj(b_zeta),
    int_G2 v_zeta H conj(phi_delta)
                 =-int_Gamma2 chi_s |b_zeta|^2
                      +int_Gamma2 I_zeta chi_s conj(b_zeta).   (C1.39)

Here I_zeta=(P-zeta K)p and v_zeta=(P-zeta K)s_2 are the ACTUAL
fields, with all source polynomials in (C1.12). Equation (C1.39) keeps
the complete source pairing even for axial incidence. Neither member
may be replaced by zero or by the other obstacle's field in hidden fluid.

There is a precise reason that shrinking the normal test support does
not make this volume cost negligible. In the limit delta_N to zero,
the leading normal contribution in (C1.37) is

    int_0^infinity f_delta''(rho)d rho=-1,

since f_delta'(0)=1 and f_delta' vanishes at the other end. Smoothness
of the fixed actual field and wall therefore gives directly

    int_G2 (R_zeta U_2) f_delta'' conj(a_s)
       ->-int_Gamma2 chi_s |b_zeta|^2.                (C1.40)

All other terms in (C1.37) vanish in this limit by their explicit
support width and bounded coefficients, for this fixed s,zeta and
actual field. In fact (C1.38) is exactly independent of delta_N before
taking a limit. Replacing the interior extension of phi_delta while
keeping BOTH traces (C1.36) also leaves it unchanged by Green.

If chi_s=chi(t/s), with fixed nonnegative nonzero chi supported in
(1/2,1), then the infimum of the positive right-side magnitude over
ALL complex zeta has the same explicit leading coefficient as
(C1.22), with 1/(2n+9) replaced by

    int_(1/2)^1 chi(u)u^(2n+8)du>0.                  (C1.41)

Thus the nonzero second-wall commutator really does produce a positive
load-square test; its complete forced volume consumer carries exactly
that cost. This is not a proof of a global obstruction to other tests.
It rules out claiming that this particular positive load is available
without its normal forcing, source and complementary response.

## 8. Exact scope and the next unpaid statement

The continuation has computed one complete homogeneous source-matched
pair (C1.5), its entire second-wall Cauchy data (C1.15)--(C1.17), the
actual first forced normal response (C1.23)--(C1.28), a nonzero scalar
load defect (C1.21)--(C1.22), and its direct volume consumer
(C1.38)--(C1.41). It also gives the complete strict two-column radiation
matrix (C1.29)--(C1.34), with original incidence and all original walls.

None of these says that the differentiated field remains in the
two-wall kernel. Its nonzero load is used throughout. The local load
square, the signed Green moment and the nonnegative outgoing radiation
norm are different quantities, with their precise bridges printed above.

The first unpaid statement is a NEW estimate relating the complete
boundary/normal/source expression in (C1.29) or (C1.30) to the positive
actual two-wall trace defect, strong enough to contradict the original
source identities. The derived identities do not supply such a sign or
bound. The direct compact normal test pays its full load through the
computed volume term; changing that extension does not improve it.

This is conditional on the exact full-circle X entrance for Sections
4--6 and its local use in Section 7. It makes no reduction from general
CB geometry to that entrance. General N, general X, CB and SC remain
unproved by this author manuscript. All new claims are candidates until
accepted by the native verifier. There has been no fact_submit here.
