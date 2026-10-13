# F2 continuation02 — complete outgoing correction and real exterior work

AUTHOR-UNVERIFIED working derivation. No submission or descendants. Same
Stage08, same sub27 home and original physical fields. The direct quota
override and project-root LIVE_STAGE.json have been read; no replacement
wallclock is set. All older bodies are preserved.

## 1. First exact formulas: the correction must carry the whole wall

Fix an ORIGINAL obstacle D, its entire connected own exterior G, and its
complete smooth wall Gamma, with material-outward normal nu pointing into
G. Let E_k f be the outgoing exterior Dirichlet solution with boundary f,
and Lambda_k f=partial_nu E_k f. All work signs below use this
material-outward normal. No positivity of its real part is presumed.

For the actual carrier m and the axial Killing derivative K, put

    P=K^2+m^2, R_zeta=P-zeta K,
    W_zeta=R_zeta U, I_zeta=R_zeta p,
    b_zeta=W_zeta|Gamma, q_zeta=partial_nu W_zeta.

The complete outgoing correction and the corrected field are

    h_zeta=E_k b_zeta,
    T_zeta=W_zeta-h_zeta=I_zeta-E_k(I_zeta|Gamma).       (C2.1)

Indeed W_zeta-I_zeta=R_zeta s is outgoing with boundary b_zeta-I_zeta;
uniqueness on the connected ORIGINAL exterior gives

    q_zeta=Lambda_k b_zeta+e_zeta,
    e_zeta=partial_nu I_zeta-Lambda_k(I_zeta|Gamma).      (C2.2)

Thus T_zeta vanishes on all Gamma, with normal derivative e_zeta. This
is a mathematical derivative/source construction from the given field,
not another measured incidence. It imposes no invariance of Gamma.

With <f,g>=integral_Gamma conjugate(f)g, the exact REAL correction work is

    Q_k[b_zeta]:=-Re<b_zeta,Lambda_k b_zeta>
      =-Re<b_zeta,q_zeta>+Re<b_zeta,e_zeta>.            (C2.3)

Both integrals are over the entire original wall. The second is the
complete original incident/source response; it cannot be omitted.
The next sections derive its frequency-dependent spectral estimate,
all infinity terms, and the precise surviving part of the finite defect.

First unpaid arrow at this initial save: control of the negative spectral
part and the complete source term strongly enough to force separation.

## 2. Exact scope, normal data, and all incident derivatives

The full original physical scope is PROBLEM.md. All assertions in Sections
1--5 apply separately to each original G_j, with its OWN field U_j and
complete wall Gamma_j. A common far field identifies fields only on the
unbounded common exterior E. No hidden fluid is removed or identified.
Only Section 6 uses the conditional exact X entrance of accepted
24e75b775030b033: both exact cosine sheets with actual sides, the common
full-circle sector in E, no further wall there, actual lower jets zero,
and the strict slope with an existing positive integer carrier m.

For smooth complete Dirichlet data E_k exists uniquely at every real k>0.
This is the exterior well-posedness input explicitly stated and checked
in accepted edce6d1507222d53, proof Section 0 (CWGLS2012, Theorem 2.10).
It is not inversion of a real-frequency interior single-layer operator.
Smooth wall/data give smooth boundary traces. K is a Euclidean Killing
derivative, so it commutes with Delta+k^2, and its fixed derivatives of
an outgoing field are outgoing. Differentiated FF4 expansions follow
from the fixed enclosing-surface representation in that accepted proof.

For clarity the whole-wall Cauchy data used in (C2.2) are explicit. Put
X=a_axis cross(x-o), a=X.nu, V=X-a nu, A=V.grad_Gamma,
H=div_Gamma nu and B=-div_Gamma(a grad_Gamma)-k^2 a. For any Helmholtz
field with Cauchy pair (f,q_f), direct differentiation gives

    (Ku)|Gamma=A f+a q_f,
    partial_nu Ku=B f+(A-Ha)q_f.                       (C2.4)

To check the lower row, write the normal-normal derivative as
-(Delta_Gamma+k^2)f-Hq_f. The mixed Hessian and derivative of X yield
the tangential gradient coefficient -grad_Gamma a, giving B exactly.
Thus for the actual q=partial_nu U, with U|Gamma=0,

    b_K=a q,                 q_K=(A-Ha)q,
    b_P=A(aq)+a(A-Ha)q,
    q_P=B(aq)+(A-Ha)^2q+m^2q,
    b_zeta=b_P-zeta b_K,     q_zeta=q_P-zeta q_K.       (C2.5)

There is no global wall invariance in this formula. Every second-wall
load and every remaining wall contribution are included in b_zeta.

Set x_o=x-o, b_vec=a_axis cross d, c_vec=a_axis(a_axis.d)-d and
delta=d.nu. Then p has coefficient exactly one and

    Kp=-ik(b_vec.x_o)p,
    I_zeta=[m^2+ik(c_vec.x_o)-k^2(b_vec.x_o)^2
                              +ik zeta(b_vec.x_o)]p,
    partial_nu I_zeta={ik(c_vec.nu)
       -2k^2(b_vec.x_o)(b_vec.nu)+ik zeta(b_vec.nu)
       +ik delta[m^2+ik(c_vec.x_o)-k^2(b_vec.x_o)^2
                              +ik zeta(b_vec.x_o)]}p. (C2.6)

In particular axial incidence gives I_zeta=m^2 p, not zero.

Use centered far fields about o, c=exp(ik d.o), gamma=k/(16pi^2) and
beta=2gamma. Write H_zeta for the COMPLETE far field of h_zeta and

    J_zeta=R_zeta(K_S)F_o,
    A_zeta=J_zeta-H_zeta                              (C2.7)

for the corrected scattered far field. The symbol A_zeta here is a
sphere amplitude, not the surface derivative A in (C2.4). Define the
formal sphere adjoint

    R_zeta^*=P(K_S)+conjugate(zeta)K_S,
    R_zeta^*R_zeta=P(K_S)^2
       +(conjugate(zeta)-zeta)P(K_S)K_S-|zeta|^2K_S^2. (C2.8)

Every sphere integral below uses the whole S^2. K_S is skew-adjoint on
this sphere. For ANY outgoing h with far field H, moving the finite
K derivatives in the complete Green pairing gives

    I_infty(I_zeta,h)=-conjugate(c)[R_zeta^*H](d),
    I_infty(s_A,h)=i beta integral_S2 conjugate(A)H.    (C2.9)

Here I(v,w)=integral(conjugate(v)partial_n w-w partial_n conjugate(v)).
The base identity I_infty(p,h)=-conjugate(c)H(d) is the full source
representation in accepted edce6d1507222d53, Section 2. Moving K is
legitimate on each centered sphere before passing to the limit.

Apply (C2.9) to T_zeta=I_zeta+s_(A_zeta), whose entire wall trace is zero
and normal trace is e_zeta. Green on the original exterior gives

    integral_Gamma b_zeta conjugate(e_zeta)
      =conjugate(c)[R_zeta^*H_zeta](d)
           -i beta integral_S2 conjugate(A_zeta)H_zeta. (C2.10)

Consequently the real work (C2.3) has the fully evaluated source form

    Q_k[b_zeta]=-Re<b_zeta,q_zeta>
       +Re{conjugate(c)[R_zeta^*H_zeta](d)}
       -beta Im integral_S2 conjugate(H_zeta)J_zeta.   (C2.11)

The H self-pairing disappears only because its imaginary part is zero.
Its norm has not been discarded from a radiation identity. In fact the
three exact imaginary identities are

    Im<b_zeta,Lambda_k b_zeta>=gamma||H_zeta||^2,
    gamma||A_zeta||^2=Im{conjugate(c)[R_zeta^*A_zeta](d)},
    Im<b_zeta,q_zeta>=gamma||J_zeta||^2
            -Im{conjugate(c)[R_zeta^*R_zeta F_o](d)}.  (C2.12)

The incident/incident flux is zero since I_zeta is entire. The displayed
adjoints retain all first through fourth plane-derivative terms. These
identities do not substitute imaginary radiation for real work.

Finally ordinary real Green on G intersect B_L(o) gives

    Q_k[b]=lim_(L->infinity) integral_(G intersect B_L(o))
                                      (|grad h|^2-k^2|h|^2). (C2.13)

The real outer flux tends to zero by the differentiated outgoing FF4
expansion. This is a spherical energy limit; the two volume norms
separately need not be finite. The proof below uses an exactly truncated
form with the entire exterior DtN, not a deleted infinity remainder.

## 3. A frequency-dependent real form on the full original fluid

Fix one auxiliary radius L containing both closed original obstacles
strictly, and put Omega=G intersect B_L(o), S_L=boundary B_L(o).
This includes ALL own fluid inside the sphere. It is a connected smooth
bounded domain: any own-fluid point has a path to the outer obstacle-free
annulus, and that path up to its first entrance stays inside B_L.
There is no material extension. Let Lambda_(S,k) be the exact OUTER
spherical outgoing DtN and write

    Lambda_(S,k)=T_(S,k)+i J_(S,k),
    T_(S,k)=Hermitian real part,
    J_(S,k)=Hermitian imaginary part.                  (C2.14)

In a spherical-harmonic basis its eigenvalues are

    tau_l=k h_l^(1)'(kL)/h_l^(1)(kL),
    -Re tau_l>=1/L,
    0<Im tau_l=1/[k L^2 |h_l^(1)(kL)|^2]<=k.          (C2.15)

External input used here: Gräßle--Sauter, arXiv:2503.18837v1,
equation (4.13), Theorem 4.1(iii)--(iv), and its proof Step 2,
specialized to spatial dimension 3 and parameter s=-ik. The theorem
uses -Delta+s^2 and the condition partial_r+s, so s=-ik is exactly our
outgoing convention. Its sphere radial normal points into the exterior.
The formula for Im tau also follows directly from the spherical-Bessel
Wronskian. This is positivity at the auxiliary SPHERE only; no such
positivity is assumed for the original obstacle DtN.
Source: https://arxiv.org/html/2503.18837v1#S4.SS2

Define on V=H^1(Omega), with the first slot conjugate-linear,

    a_0(v,w)=integral_Omega grad(conjugate(v)).grad(w)
                 -<v|S_L,T_(S,k)(w|S_L)>_(S_L),
    a_k(v,w)=a_0(v,w)-k^2<v,w>_(Omega).               (C2.16)

Boundedness of spherical DtN makes a_0 continuous on V. Inequality
(C2.15) gives

    a_0(v,v)>=||grad v||^2+L^-1||v|S_L||^2.

This controls the H^1 norm. A direct proof by contradiction uses compact
H^1-to-L2 embedding: a normalized sequence with the last right side
tending to zero converges to a constant, whose sphere trace is zero.
Connectedness makes that constant zero, contradicting normalization.
The trace theorem now supplies a fixed finite C_tr with

    ||v|Gamma||_(H^(1/2)(Gamma))^2<=C_tr a_0(v,v).     (C2.17)

The chosen H^(1/2) norm includes the L2 wall norm. C_tr can be chosen
from the geometry and L using the preceding lower bound, with no
exterior resonance exclusion.

For h=E_k b, exact Green and its actual outer condition give

    Q_k[b]=a_k(h,h),
    Q_k[b]>=C_tr^-1||b||_(H^(1/2))^2-k^2||h||_L2^2.  (C2.18)

This is a Gårding inequality on the actual exterior solution. The
compact volume term is retained, not asserted to be small.

We next separate it exactly. The compact positive self-adjoint solution
operator of a_0(v,w)=<v,f> on L2(Omega) gives an orthonormal eigenbasis
psi_l and positive eigenvalues lambda_l tending to infinity, repeated
with full multiplicity:

    a_0(v,psi_l)=lambda_l <v,psi_l> for all v in V.     (C2.19)

For clarity this construction needs no indefinite inverse. Lax--Milgram
for the coercive a_0 gives a bounded map L2 to V; compact V-to-L2
embedding makes its L2 realization compact. Symmetry makes it positive
self-adjoint and its kernel is zero. The compact spectral theorem gives
(C2.19), completeness, and V convergence in the a_0 norm. Interiorly
-Delta psi_l=lambda_l psi_l. Its natural inner boundary condition is
partial_nu psi_l=0, and its outer condition is partial_r psi_l=T_(S,k)psi_l.
All of these eigenvalues depend on the actual domain, L, and k.

Write h_l=<psi_l,h>_(Omega) and split the FULL spectrum into

    B_-={l:lambda_l<k^2}, B_0={l:lambda_l=k^2},
    B_+={l:lambda_l>k^2}.

Both B_- and B_0 are finite; neither is assumed empty. Then

    Q_k[b]=Q_+[b]-Q_-[b],
    Q_+[b]=sum_(B_+)(lambda_l-k^2)|h_l|^2,
    Q_-[b]=sum_(B_-)(k^2-lambda_l)|h_l|^2.             (C2.20)

Put h_bad=sum_(B_- union B_0)h_l psi_l, h_+=h-h_bad,
lambda_+=min_(B_+)lambda_l and delta_k=1-k^2/lambda_+>0. Therefore

    Q_+[b]>=delta_k a_0(h_+,h_+)
      >=(delta_k/C_tr)||b-h_bad|Gamma||_(H^(1/2))^2.   (C2.21)

This first inequality alone retains the defect modulo the actual traces
of negative and zero modes. The next section strengthens it on actual
outgoing solutions without deleting those modes.

## 4. The full defect survives in positive energy, with an explicit debt

Let V_0={v in V:v|Gamma=0}. Define a bounded residual map Tcal:V->V_0^*
by its conjugate-linear test action

    (Tcal w)(v)=a_0(v,w)-k^2<v,w>_(Omega)
                          -i<v|S_L,J_(S,k)(w|S_L)>.
                                                               (C2.22)

Norms on V and V_0 are the a_0 norms. Its operator norm is at most

    M_k=1+k^2/lambda_1+kL,                            (C2.23)

by (C2.15), (C2.19), and ||v|S_L||^2<=L a_0(v,v). The exact solution
space S_k=ker Tcal consists of Helmholtz solutions with the complete
outgoing outer condition and arbitrary inner trace. In particular every
actual correction h belongs to S_k. This description is a weak equation
on the entire Omega, not an assumption on the wall geometry.

Crucially, Tcal is injective on V_bad=span{psi_l:lambda_l<=k^2}.
Here is the proof retaining all resonances. If v in this finite span
belongs to ker Tcal, compactly supported interior tests give

    (-Delta-k^2)v=sum_(lambda_l<=k^2)
                                (lambda_l-k^2)v_l psi_l=0.

L2 independence removes the strictly negative-eigenvalue coefficients,
leaving only the entire zero block. Its variational eigen-equation gives
partial_nu v=0 on Gamma and partial_r v=T_(S,k)v on S_L. The equation
Tcal v=0 additionally gives J_(S,k)(v|S_L)=0. The strict spherical
coefficients in (C2.15) force v|S_L=0, hence partial_r v=0 as well.
Zero extension across that sphere and interior Helmholtz continuation
give v=0 in connected Omega. Thus no zero block has been silently
inverted or set to zero for a general correction.

This injectivity produces a concrete finite matrix. For every bad index
put e_l=psi_l/sqrt(lambda_l), an a_0-orthonormal basis. Let w_l in V_0
be the unique coercive Riesz solution

    a_0(v,w_l)=(lambda_l-k^2)<v,e_l>_(Omega)
                    -i<v|S_L,J_(S,k)(e_l|S_L)>       (v in V_0).
                                                               (C2.24)

Let G_bad=(a_0(w_i,w_j)) and sigma_k=sqrt(lambda_min(G_bad))>0.
The injectivity just proved makes this Gram matrix positive definite.
In a zero mode the first term of (C2.24) is ZERO, but the full radiation
term remains; this is its exact treatment. No actual field is projected
onto a fictitious two-wall invariant kernel.

For h in S_k, Tcal h_bad=-Tcal h_+, so

    sigma_k ||h_bad||_(a_0)<=M_k||h_+||_(a_0).

If there are no bad modes set rho_k=0; otherwise set rho_k=M_k/sigma_k.
Then the strengthened, frequency-dependent separation inequality is

    Q_k[b]+Q_-[b]=Q_+[b]
       >=c_k ||b||_(H^(1/2)(Gamma))^2,
    c_k=delta_k/[C_tr(1+rho_k^2)]>0.                  (C2.25)

Indeed h_bad and h_+ are a_0-orthogonal, giving
a_0(h,h)<= (1+rho_k^2)a_0(h_+,h_+); apply (C2.17) and (C2.21).
All constants are at the given frequency and the actual full geometry.
They are not claimed uniform in k, trapping, geometry or approaching a
resonance. In particular sigma_k can be small. The new lower bound is
for Q+Q_-, NOT for Q by itself.

The negative and resonant coefficients have a direct complete-source
equation as well. Green with psi_l gives

    (lambda_l-k^2)h_l
      =-<psi_l|Gamma,q_zeta-e_zeta>_(Gamma)
          +i<psi_l|S_L,J_(S,k)(h|S_L)>_(S_L).         (C2.26)

For a zero block the right side is its exact compatibility equation.
Division is used only for strictly negative lambda_l-k^2 if desired;
its size is retained. This is the finite adverse block to which a new
original-pair estimate must apply.

For a completely quantitative display of the possible sign loss, put
eta_k=(k^2/lambda_1-1)_+. Then

    Q_-[b]<=eta_k rho_k^2 a_0(h_+,h_+)
                       <=(eta_k rho_k^2/delta_k)Q_+[b]. (C2.27)

Nothing in the hypotheses makes eta_k rho_k^2/delta_k less than one.
Thus (C2.27) does not close positivity at unrestricted frequency.

## 5. The lawful first-wall source after correction

In this section retain the exact X entrance. On its first original
wall patch K is tangent and every K derivative of the zero Dirichlet
trace vanishes. For its OWN G_1 the complete b_(zeta,1) therefore
vanishes on that patch, and h_(zeta,1) has zero trace there. The corrected
scattered field a_(zeta,1)=T_(zeta,1)-I_zeta has the exact trace

    a_(zeta,1)|Gamma_1=-I_zeta|Gamma_1                 (C2.28)

on the WHOLE wall, regardless of whether the rest is rotation invariant.
This follows from (C2.1), rather than treating K as a global wall symmetry.

On the exact first patch write rho=R_c-t, h_inc=|a_axis cross d|,
x_t=k^2 rho^2 h_inc^2. The angular origin can be chosen so that
d_perp.e_r=h_inc cos(theta). Formula (C2.6) gives directly

    I_zeta conjugate(p)=m^2-i k rho h_inc cos(theta)
         -x_t sin(theta)^2+i k zeta rho h_inc sin(theta),
    integral_T |I_zeta|^2 dtheta
       =2pi[(m^2-x_t/2)^2+x_t/2+x_t^2/8
                                            +|zeta|^2x_t/2]
       >=2pi C_m,
    C_m=m^4-(2/3)(m^2-1/2)^2>0.                      (C2.29)

The four displayed harmonics are orthogonal for arbitrary COMPLEX zeta.
The minimization in x_t>=0 is a quadratic calculation. The existing
carrier m is a positive integer. For axial incidence the exact expression
is 2pi m^4. Nothing in this mismatch discards the incident source.

For any fixed nonempty patch interval J_t in the first wall let

    M_src=2pi C_m integral_(J_t)
                         (R_c-t)sqrt(1+16a_1^2t^6)dt>0.

Applying (C2.25) to the actual outgoing a_(zeta,1)=E_(k,1)(-I_zeta)
gives the entire source estimate

    Q_(+,1)[-I_zeta]>=c_(k,1)M_src>0.                (C2.30)

It also proves A_(zeta,1) cannot be zero: zero far field would make that
outgoing field zero on connected G_1, contradicting (C2.28)--(C2.29).
The full infinity consumer for it remains (C2.12) with every derivative
in R_zeta^*. Neither statement gives a free upper bound for h_(zeta,2).

Indeed the corrections belong to two different original exterior maps.
On E the original W_(zeta,1) and W_(zeta,2) agree, but the exact relation
after correction is

    T_(zeta,1)-T_(zeta,2)=h_(zeta,2)-h_(zeta,1),
    A_(zeta,1)-A_(zeta,2)=H_(zeta,2)-H_(zeta,1).       (C2.31)

All four fields are defined on E here; no identity on hidden common
fluid is used. Equal ORIGINAL far fields do not assert equality of the
two H fields or of the two corrected scattered far fields. All of them
are mathematical solutions determined by the original geometry and
given field, not additional measured illuminations.

## 6. Exact survival of the finite matching defect

Let n be the ACTUAL first nonzero transverse degree in the accepted
analytic entrance. If the entrance's lower threshold is smaller, take
its actual first origin n, with the inherited strict slope. No Taylor
term of the physical field is removed. Accepted 24e75b775030b033, proof
Section 5, gives n in 3N, m=mu(n)>r, and the leading coefficient

    F_n=c_+ exp(im theta)+c_- exp(-im theta),
    S_0=|c_+|^2+|c_-|^2>0.

Here is a self-contained finite calculation of the old trace defect
needed for the NEW estimate below. Near wall 2 use transverse (t,b)
along (v_2,w_2), write f(theta,t)=a_2t^4+g(theta)t^5 and rho=b-f.
Put h_l=partial_rho^l U(theta,t,rho)|rho=0; h_0=0. The pullback of K
is partial_theta-f_theta partial_rho, so its actual traces are

    b_K=-f_theta h_1,
    b_P=-f_thetatheta h_1-2f_theta h_(1,theta)
                                            +f_theta^2h_2.    (C2.32)

All terms are retained. The physical leading harmonic gives, with
N=n cos(n alpha),

    h_1=N F_n t^(n-1)+O(t^n),
    b_K=-N B_0 t^(n+4)+O(t^(n+5)), B_0=g'F_n,
    b_P=-N L_0 t^(n+4)+O(t^(n+5)), L_0=g''F_n+2g'F_n'.
                                                               (C2.33)

Uniformity in theta follows from the actual analytic germ; the h_2
term in (C2.32) starts later and has not been deleted from b_P.
For nu=sigma m+tau r, sigma,tau in {+1,-1}, the four distinct modes have

    (B_0)hat(nu)=i tau r (epsilon/2)c_sigma,
    (L_0)hat(nu)=-(r^2+2sigma tau mr)(epsilon/2)c_sigma.

Ordinary circle orthogonality therefore gives, with D_0=|c_+|^2-|c_-|^2,

    ||B_0||^2=pi epsilon^2r^2S_0,
    ||L_0||^2=pi epsilon^2r^2(r^2+4m^2)S_0,
    <B_0,L_0>=2pi i epsilon^2r^2mD_0,
    min_zeta||L_0-zeta B_0||^2
      =pi epsilon^2r^2[r^2S_0+16m^2|c_+c_-|^2/S_0]>0. (C2.34)

This is the full two-sign calculation and includes a single carrier.
On the selected actual full-circle patch Gamma_2^s, 0<t<s, the surface
measure is (R_c-X)sqrt(1+f_t^2+(R_c-X)^(-2)f_theta^2)dtheta dt.
It follows that the exact finite matching defect is

    B_load(s):=inf_(zeta in C)||b_P-zeta b_K||_L2(Gamma_2^s)^2
       =C_def s^(2n+9)+O(s^(2n+10)),
    C_def=R_c N^2 pi epsilon^2r^2/(2n+9)
                            *[r^2S_0+16m^2|c_+c_-|^2/S_0]>0. (C2.35)

There is no uniform-in-unbounded-zeta remainder assumption: take the
three exact Gram entries of b_K,b_P, divide by s^(2n+9), and use their
O(s) limits. The b_K entry tends to a positive number. The exact scalar
Schur complement then proves (C2.35), including zeta depending on s.

Now apply the ACTUAL full-wall correction h_(zeta,2)=E_(k,2)b_(zeta,2),
not a localized or freely selected extension. Formula (C2.25) proves

    inf_(zeta in C){Q_(k,2)[b_(zeta,2)]+Q_(-,2)[b_(zeta,2)]}
      =inf_(zeta in C)Q_(+,2)[b_(zeta,2)]
      >=c_(k,2) B_load(s)
      >=(c_(k,2)C_def/2)s^(2n+9)>0                  (C2.36)

for each sufficiently small fixed s. c_(k,2) is independent of zeta
and s. In particular the COMPLETE defect survives in positive spectral
energy, even though the correction cancels its boundary trace in T.
It does not survive as an unsigned contribution to the NET real work:
the exact subtraction is Q_(-,2), which depends on the complete wall.

One can display this comparison entirely in the actual two-column data.
Let h_P=E_(k,2)b_P and h_K=E_(k,2)b_K. Write

    E_(P,+)=sum_(B_+)(lambda_l-k^2)|(h_P)_l|^2,
    E_(K,+)=sum_(B_+)(lambda_l-k^2)|(h_K)_l|^2,
    Z_+=sum_(B_+)(lambda_l-k^2)(h_P)_l conjugate((h_K)_l).

Then E_(K,+)>0 and

    E_(P,+)-|Z_+|^2/E_(K,+)>=c_(k,2)B_load(s)>0.      (C2.37)

The minimizing zeta is Z_+/E_(K,+); it need not equal the local trace
minimizer 2imD_0/S_0. Define the negative two-column matrix in exactly
the same way with ALL weights k^2-lambda_l for lambda_l<k^2. The real
work matrix is the positive matrix minus this negative matrix. Zero
modes have zero work weight but remain in h_P,h_K, G_bad and (C2.26).
Thus (C2.37) is genuine separation for positive energy, not an argument
that the net work matrix is positive definite.

Substitution of the ENTIRE real source evaluation (C2.11) into (C2.36)
gives the requested physical consumer, for every complex zeta:

    -Re<b_(zeta,2),q_(zeta,2)>
      +Re{conjugate(c)[R_zeta^*H_(zeta,2)](d)}
      -beta Im integral_S2 conjugate(H_(zeta,2))R_zeta F_o
      +sum_(lambda_l<k^2)(k^2-lambda_l)|(h_(zeta,2))_l|^2
       >=c_(k,2)B_load(s)>0.                         (C2.38)

This compares the finite local mismatch with real work of the ACTUAL
correction on the full original exterior, keeps all plane derivatives
at infinity, and keeps every adverse or resonant block. None of its
three source/normal terms has an independently established favorable
sign. Equation (C2.30) is the lawful first-wall mismatch and (C2.31) is
the exact connection between its correction and this second-wall one.

## 7. Exact finite matrix left for the source comparison

The adverse term need not be left as an unnamed loss. Keep the coercive
Riesz vectors w_l and matrix G_bad from (C2.24). Let w_+ in V_0 be the
Riesz representative of Tcal h_+, and put

    d_l=a_0(w_l,w_+),
    D_bad=diag_l((k^2-lambda_l)/lambda_l for lambda_l<k^2;
                                              0 for lambda_l=k^2).

Write h_bad=sum_l a_l e_l. Since Tcal h=0, the exact identities are

    sum_l a_l w_l=-w_+,
    G_bad a=-d,
    Q_-[b]=d^*G_bad^(-1)D_bad G_bad^(-1)d,
    Q_k[b]=Q_+[b]-d^*G_bad^(-1)D_bad G_bad^(-1)d.      (C2.39)

These are consequences of the actual outgoing correction, not equations
imposed on arbitrary independent coefficient arrays. The inverse exists
by the proved finite injectivity, including when B_0 is nonempty. The
zero modes remain in G_bad and d even though their diagonal WORK weights
are zero. The auxiliary spectrum is not a replacement of any original
filled-domain resonances: the original U, all own fluid, and complete
surface sources have never been projected or changed.

For the two correction columns, take the two actual vectors d_P,d_K.
In coordinates x=(1,-zeta), the negative work matrix is exactly

    M_-=[d_P,d_K]^*G_bad^(-1)D_bad G_bad^(-1)[d_P,d_K]. (C2.40)

Let M_+ be the positive two-column Gram matrix from (C2.37). It is
positive definite by the finite defect. A uniform NET positive sign on
this two-dimensional family would be equivalent to

    lambda_max(M_+^(-1/2)M_-M_+^(-1/2))<1.             (C2.41)

No claim of (C2.41) follows from the fixed hypotheses. Its non-strict
version also has not been proved. Even a net positive sign would still
need comparison with the complete nonzero source expression (C2.11),
rather than being a contradiction by itself. The rough bound (C2.27)
shows exactly why the present sign attempt stops: its factor need not be
less than one, and the lawful source mismatch (C2.29) is a LOWER bound.
It supplies no upper bound for (C2.40) or for the source terms in (C2.38).

There is also no remaining two-wall jet for the corrected total field.
Its second-wall trace is zero by construction, but its normal trace is

    partial_nu T_zeta=e_zeta=q_zeta-Lambda_k b_zeta.   (C2.42)

Lambda_k b_zeta depends on the complete wall load; the local high-order
vanishing of b_zeta does not provide a corresponding local vanishing
estimate for that nonlocal normal response. In particular h_+ in the
spectral argument is NOT asserted to be a homogeneous Helmholtz field;
its full residual Tcal h_+ is precisely what pays the bad block in
(C2.39). No global carrier invariance is used anywhere.

## 8. Natural proof boundary and exact unpaid implication

This continuation has constructed the full outgoing correction (C2.1),
evaluated its real original-source work with every infinity derivative
(C2.11)--(C2.12), proved a frequency-dependent Gårding estimate and a
complete positive/negative/zero decomposition (C2.18)--(C2.25), and
inserted the actual finite second-wall defect (C2.36)--(C2.38). The
entire defect survives in positive spectral energy; it is canceled in
the corrected boundary trace and is not a free term in the net work.

FIRST UNPAID IMPLICATION: the original SAME pair and coefficient-one
source force an independent upper estimate for the full left side of
(C2.38) below c_(k,2)B_load(s), for at least one admissible zeta. Neither
the Green identities nor first-wall mismatch supply that upper estimate.
The weaker intermediate net-sign test (C2.41) is likewise unpaid and
would alone still not prove uniqueness.

CONCRETE UNUSED NEXT INPUT: the joint two-original-wall relation (C2.31)
has not been exploited to control the actual two vectors d_P,d_K in
(C2.40), or equivalently the complete source/outer pairings (C2.26),
together with the evaluated plane-derivative terms in (C2.11). These
are finite adverse/resonant coordinates tied to the original fields,
not freely selectable densities. A next proof must estimate their
correlation with the positive matrix and the first-wall source; changing
an extension, deleting a zero block, or appealing to positive Helmholtz
DtN cannot replace that task.

All claims newly derived here are AUTHOR-UNVERIFIED. Native predecessors
are used only at their displayed scopes; no submission was made and the
sole pending max2/34 packet was not opened. General N, general X, CB and
SC remain open. This is a substantive natural return to main, not a stage
stop, a model/account change, a quota claim, or a new Goal.
