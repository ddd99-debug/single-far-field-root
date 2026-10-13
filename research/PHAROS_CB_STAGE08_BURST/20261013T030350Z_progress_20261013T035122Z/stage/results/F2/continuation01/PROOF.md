# F2 continuation01 — a source-matched Green consumer of the loaded carrier filter

AUTHOR CANDIDATE ONLY. No fact_submit, no native acceptance, no descendants.
The direct human quota override and LIVE_STAGE.json were actually read.
The former 03:33:50 absolute stop is superseded; no replacement time is set.
The old F2 body is preserved. This continuation uses the same original fields.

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
does not produce coercivity. The actual forced sideband and all
later Cauchy terms remain to be used.

## 2. Proof of the complete pairing, including every source term

Use the sesquilinear complete-wall form

    I_Gamma(v,w)=int_Gamma [conj(v) partial_nu w
                                      -w partial_nu conj(v)].

Green on G intersect B_L(o), whose inner normal is -nu, says this
equals the same form on the outer sphere whenever v,w solve Helmholtz.
This holds for W and KU, even though neither is declared outgoing.

For any outgoing h with centered FF4 amplitude H_h,

    I_S(bar-conjugate notation suppressed; p,h)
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
