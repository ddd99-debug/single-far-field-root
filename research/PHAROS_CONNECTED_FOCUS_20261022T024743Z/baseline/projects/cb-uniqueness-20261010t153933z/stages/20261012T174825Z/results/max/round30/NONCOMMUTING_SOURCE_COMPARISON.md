# B30 — complete noncommuting source comparison

Worker max; Stage07; execution backend PHAROS. AUTHOR / UNVERIFIED.
This is the developing whole manuscript for controlled round30. No native
submission is authorized, and none is made. Accepted mathematical predecessor:
**edce6d1507222d53**. The full uniqueness problem remains open.

## 1. Scope and notation

Use one original smooth bounded obstacle D, complete wall Gamma, connected
own exterior G, outward material normal nu, coefficient-one plane
p=exp(ik d.x), actual total field U=p+s and q=partial_nu U, exactly as in
edce6d1507222d53. Here k>0, |d|=|a|=1, o is real, X=a cross(x-o),
K=X.grad, Dcal=ik-d.grad, b=a cross d, m=|b|^2, t=d-a(a.d).
Thus a cross b=-t, d.t=m. Every wall integral below is over ALL Gamma.
Set h=div_Gamma nu, S=grad_Gamma nu, delta=d.nu, kappa=X.nu,
T=X_T.grad_Gamma, A=d_T.grad_Gamma, and

    L_eta f=div_Gamma(eta grad_Gamma f)+k^2 eta f.

The letter A here denotes a surface differential operator, not the old
far-field vector; that vector will be denoted F_D. Surface coefficients
and derivatives are composed in the displayed order. No division by q,
kappa, delta or a critical Taylor coefficient is permitted or needed.

At infinity write F=F_o for the centered FF4 far field, c=exp(ik d.o),
gamma=k/(16 pi^2), beta=2 gamma, L=K_S,
w=1-d.omega, lambda=b.omega, tau=t.omega. Then

    Lw=lambda, Llambda=tau, lambda(d)=0, tau(d)=m,
    z0=conjugate(c) F(d), Im z0=gamma ||F||^2.

The original-origin forward amplitude is z0. Original geometric domains,
and all hidden common-fluid components of a matching pair, remain original.

## 2. Complete boundary transfer, including curvature

For any real Euclidean Killing field Y and any Helmholtz solution W smooth
up to Gamma, put eta=Y.nu, Y_T=Y-eta nu, B_Y=DY (constant skew matrix),
f=W|Gamma and g=partial_nu W. Direct differentiation gives

    (YW)|Gamma=Y_T.grad_Gamma f+eta g,
    partial_nu(YW)=(Y_T.grad_Gamma-h eta)g-L_eta f.       (2.1)

Indeed Hess W(nu,Z)=Zg-(SZ).grad_Gamma f for tangent Z;
W_nunu=-h g-Delta_Gamma f-k^2 f; and
grad_Gamma eta=S Y_T-B_Y nu. These identities give the second line,
including every first and second fundamental-form term. In particular
div_Gamma Y_T=-h eta. Formula (2.1) is a local identity at every wall
point, including every zero of q, and is not a zero-boundary assumption
on YW.

Starting from the actual data (U,partial_nu U)=(0,q), set

    f1=kappa q,                g1=(T-h kappa)q,
    f2U=T(kappa q)+kappa g1
       =2 kappa Tq+(T kappa-h kappa^2)q,
    g2U=(T-h kappa)g1-L_kappa(kappa q).                 (2.2)

These are the exact Cauchy data of K^2 U. The complete Cauchy data of
the requested outgoing field v2=Dcal K^2 U-ik m p=Dcal K^2 s are

    f_v2=(ik-A) f2U-delta g2U-ik m p,
    g_v2=L_delta f2U+(ik-A+h delta)g2U+k^2 m delta p.    (2.3)

This is a finite, explicit ordered surface formula through third
tangential derivatives of q, with all curvature derivatives retained
inside (2.2). It is valid without choosing a phase for q. If P=Kp and
P2=K^2p, the equivalent derivation applies (2.1) to the actual outgoing
data (kappa q-P, g1-partial_nu P), then to K again, and to Dcal.
The exact source cancellation uses

    P=-ik[b.(x-o)]p,
    P2=[-ik t.(x-o)-k^2(b.(x-o))^2]p,
    Dcal P=0,                 Dcal P2=ik m p.          (2.4)

Consequently neither P nor its normal derivative has been dropped in
the vK comparison. In (2.3) the retained source is precisely their
combined third-order source, not zero wall data.

For an entirely expanded second line of (2.2),

    g2U=T^2 q-2h kappa Tq-kappa^2 Delta_Gamma q
        -3kappa grad_Gamma kappa.grad_Gamma q
        +[-T(h kappa)+h^2 kappa^2-kappa Delta_Gamma kappa
          -|grad_Gamma kappa|^2-k^2 kappa^2]q.          (2.5)

Here grad_Gamma kappa=S X_T-a cross nu and grad_Gamma delta=S d_T.
Thus (2.3),(2.5) display, rather than suppress, the curvature and its
tangential derivatives. Also
partial_nu P=[-ik(b.nu)+k^2 delta(b.(x-o))]p.

## 3. The U pairing and the source-return cancellation

The full far field of v2 is F_v2=ik w L^2 F. Its forward value is zero.
The accepted complete own-wall Green formula therefore gives

    integral_Gamma f_v2 conjugate(q)
      = beta k integral_S2 w(L^2 F)conjugate(F)
      =-beta k integral_S2 w|LF|^2
       -beta k integral_S2 lambda(LF)conjugate(F).       (3.1)

Define t2=(Dcal K^2 U)|Gamma=f_v2+ik m p. Since the ORIGINAL source
equation gives integral_Gamma p conjugate(q)=-conjugate(z0),

    integral_Gamma t2 conjugate(q)
      =-beta k integral w|LF|^2
       -beta k integral lambda(LF)conjugate(F)
       -ik m conjugate(z0).                            (3.2)

The real part of the second sphere integral is
-one-half integral tau|F|^2. The accepted force identity gives
Q_t=integral_Gamma(t.nu)|q|^2=beta k integral(tau-m)|F|^2.
The complete result is

    Re integral_Gamma t2 conjugate(q)
       =-beta k integral w|LF|^2+Q_t/2,                (3.3)
    Im integral_Gamma t2 conjugate(q)
       =-beta k Im integral lambda(LF)conjugate(F)
        -k m Re z0.                                  (3.4)

Thus the apparent positive term k m Im z0 exactly pays the m part of
the transverse-force moment. It is not a new positive source remainder.
The source-matched outgoing field

    vhat=(Dcal K^2-ik m)U=v2-ik m s

has the SAME wall value t2 and far field ik(wL^2-m)F. Applying the
complete Green formula to vhat gives (3.2), because the difference of
the two expressions is exactly 2 k m Im z0-beta k m||F||^2=0.
This explicitly retains its nonzero forward value -ik m F(d).

## 4. Complete comparisons with vD and vK

Put H=LF. The previously accepted outgoing fields have data

    fD=-delta q,       gD=(ik-A+h delta)q,     F_D=ik wF,
    fK=kappa q-P,      gK=g1-partial_nu P,    F_K=H.

For any two Helmholtz fields defined in a full one-sided collar of the
complete wall, define

    B_Gamma(V,W)=integral_Gamma
       [conjugate(V) partial_nu W-W partial_nu conjugate(V)].

For outgoing fields the accepted Green identity reads
B_Gamma(V,W)=i beta integral F_W conjugate(F_V). Therefore the EXACT
two new pairings, with (2.3) as their fully specified wall values, are

    integral_Gamma [conjugate(fD)g_v2-f_v2 conjugate(gD)]
        =2i R_D2,
    integral_Gamma [conjugate(fK)g_v2-f_v2 conjugate(gK)]
        =2i R_K2,                                    (4.1)

where

    R_D2=gamma k^2 integral w^2(L^2F)conjugate(F),
    R_K2=ik gamma integral w(LH)conjugate(H).           (4.2)

In particular every P and partial_nu P in (4.1) is present. Two complete
sphere integrations by parts give

    Re R_D2=-gamma k^2 integral w^2|H|^2
             +gamma k^2 integral (lambda^2+w tau)|F|^2,
    Im R_D2=-2gamma k^2 Im integral w lambda H conjugate(F),
    Re R_K2=-gamma k Im integral w(LH)conjugate(H),
    Im R_K2=-(gamma k/2) integral lambda |H|^2.         (4.3)

The new diagonal is E_2=gamma k^2 integral w^2|L^2F|^2. It has not
been identified with a local pressure. These are higher derivative
moments of the same original F.

Here is a direct check that the source terms in (4.1) have really been
paid. Formula (2.1), followed by integration over the COMPLETE closed
wall, implies

    B_Gamma(YV,W)+B_Gamma(V,YW)=0                       (4.4)

for each real Killing derivative Y. The same identity holds with Y=Dcal,
since the contributions of multiplication by ik in the two slots cancel.
To check (4.4), insert (2.1); use div_Gamma Y_T=-h eta and the symmetry
of L_eta. This proof needs no extension of a physical field across its
wall and no vanishing trace for YV.

Let B_b=b.grad and zK=conjugate(c)H(d). The true operator relations are

    [Dcal,K]=-B_b,        [B_b,K]=-t.grad.             (4.5)

Using (4.4) once on each term of Dcal K^2=K Dcal K-B_b K gives

    integral_Gamma t2 conjugate(q)
       =B_Gamma(KU,Dcal KU)-B_Gamma(B_b U,KU).         (4.6)

Both terms on the right are completely determined, including their
incident cross terms:

    B_Gamma(KU,Dcal KU)=-beta k integral w|H|^2,
    B_Gamma(B_b U,KU)=beta k integral lambda H conjugate(F)
                      +ik m conjugate(z0).           (4.7)

For the first line, Dcal KU is outgoing and its far field is ik wH.
On a sphere centered at o the angular derivative is tangential and
skew under the surface integral. Hence
B(P,V)=conjugate(c)(L F_V)(d) for every outgoing V. Applied to
V=Dcal KU, this incident term vanishes because w(d)=lambda(d)=0.
For the second line, B_b p=0 and F_{B_b U}=ik lambda F. Its incident
cross term with P is

    B_Gamma(B_b U,P)
       =-conjugate[B_Gamma(P,B_b U)]
       =-conjugate[ik m z0]=ik m conjugate(z0).

Thus the source-returning term is explicitly present in the commutator
calculation; (4.6) is exactly (3.2), not an additional source equation.
Also 2Re B_Gamma(B_b U,KU)=-Q_t, which follows either from (4.4),(4.5)
or from the same force/optical identity used in (3.3).

For the vD pairing, B_Gamma(vD,p)=0. One may verify this directly from
its displayed fD,gD: integrate p A(conjugate(q)) once and use
Ap=ik(1-delta^2)p. Hence the explicit -ik m p correction in v2
contributes zero in this one pairing. For the vK pairing it contributes

    -ik m B_Gamma(vK,p)=-ik m conjugate(zK),

and the exact total-field comparison is

    B_Gamma(KU,Dcal K^2U)
       =ik m conjugate(zK)-beta k integral w(LH)conjugate(H).  (4.8)

The separate term B_Gamma(P,Dcal K^2U) is zero: after the entire-incident
part has zero closed-surface Green flux, the remaining forward derivative
is L(ik wL^2F)(d)=0. This explains the particular cancellation and does
not erase the nonzero correction in (4.8).

For an equal original pair, all the far-field vectors in (4.1)--(4.3)
coincide. Every joint difference Gram form for these vectors still
annihilates equal coefficient columns on the two obstacles. No rank
claim or zero-wall derivative closure is obtained by adding v2.

## 5. The surviving whole-wall form and its collar scale

For any Helmholtz field W with complete wall data f,g, (2.1) gives the
real identity

    B_Gamma(W,Dcal W)=integral_Gamma
      {delta[|g|^2-|grad_Gamma f|^2+k^2|f|^2]
       +2Re[conjugate(Af)g]-2k Im[conjugate(f)g]}.      (5.1)

This follows by integrating -conjugate(f)Ag once; its h delta term
cancels the divergence of d_T. With W=KU, f=f1 and g=g1, the complete
value of (5.1) is -beta k integral w|H|^2 by (4.7). It is therefore a
specific original-wall quadratic form which is strictly negative when
H is nonzero, not a nonnegative wall term supplied by a commutator.
Its principal tangential-gradient form in q is

    delta[|Tq|^2-kappa^2|grad_Gamma q|^2]
       +2kappa Re[conjugate(Aq)Tq].                   (5.2)

The lower terms in (5.1), including the current and every derivative
of kappa and h, remain part of the form. No sign of (5.2) on the actual
source is assumed from its formal appearance or from arbitrary test data.

The exact collar may be inserted only under EVERY hypothesis of part 5
of edce6d1507222d53 (and hence of 8648267cb5989c98). In its notation use
the actual n_*, Q(theta), delta_00(theta), R_c and selected original
wall portion Gamma_2^s. Smooth differentiated expansions in that accepted
collar give

    q=rho^(n_*-1) Q+O(rho^n_*),
    kappa=O(rho^5),
    f1=O(rho^(n_*+4)),
    g1=rho^(n_*-1) Q'(theta)+O(rho^n_*),
    grad_Gamma f1=O(rho^(n_*+3)).                     (5.3)

For example, the surface coordinate vector along theta differs from
X_T by a tangential radial coefficient O(rho^8), and by a relative
theta coefficient O(rho^10); these follow by projecting X onto the
surface with beta_rho=O(rho^2), beta_theta=O(rho^4). Thus its action on
q has the leading derivative displayed in (5.3). The weaker bounds
O(rho^(n_*+4)) and O(rho^(n_*+3)) in (5.3) also follow directly from
the accepted smooth wall expansion and kappa=O(rho^5).

Writing B_patch for the integral of the density in (5.1) on this patch,

    B_patch=R_c s^(2n_*-1)/(2n_*-1)
                 integral delta_00 |Q'|^2 dtheta
             +O(s^(2n_*)).                            (5.4)

No sign is asserted for its coefficient, and (5.4) remains valid if
that coefficient vanishes. It is a derived local estimate for this
specific KU; the old zero-wall pressure estimate has not been applied
to KU as though its wall value vanished on Gamma_2.
The complete remaining-wall angular form is exactly

    B_rest=-beta k integral w|H|^2-B_patch.            (5.5)

Under the full accepted collar hypotheses H is nonzero by the accepted
rigidity theorem, so the first term of (5.5) is strictly negative and
independent of s. Shrinking the patch does not estimate it by P_s or
delete it. In particular this fixed third-order comparison has not
produced the desired finite-deformation lower bound.

## 6. Geometry-dependent angular adjoint on the complete original wall

Let Lambda be the original outgoing exterior DtN map, with normal nu,
and let Fcal take a complete smooth Dirichlet value to its centered far
field. All adjoints in this section are area adjoints, or equivalently
quadratic-form adjoints on smooth data. Put

    B_rad=(Lambda-Lambda^*)/(2i),
    R_K=T+kappa Lambda,
    R_D=ik-A-delta Lambda,
    W_rad=-i B_rad R_D.

The accepted exterior Green formula and the actual differentiated
outgoing solution give

    B_rad=gamma Fcal^* Fcal,
    Fcal R_K=L Fcal,          Fcal R_D=ik w Fcal,
    W_rad=gamma k Fcal^* w Fcal >=0.                  (6.1)

These are form identities; no coercive inverse of the compact radiation
map is inserted. Formula (2.1) supplies the full boundary commutator

    Lambda(T+kappa Lambda)=(T-h kappa)Lambda-L_kappa,
    Lambda(ik-A-delta Lambda)=(ik-A+h delta)Lambda+L_delta. (6.2)

In particular R_K^*=-T+h kappa+Lambda^* kappa. The curvature and both
normal-response terms are necessary. The operators satisfy
[R_D,R_K]=-R_b, with R_b=b_T.grad_Gamma+(b.nu)Lambda, because both
sides are the actual trace of the spatial commutator on an outgoing
solution. This does not say R_D annihilates the boundary value of p:
R_D(-p)=-delta q, whereas Dcal p=0 in the entire space.

The exact paid angular adjoint relations are

    R_K^* B_rad+B_rad R_K=0,
    R_K^* W_rad+W_rad R_K=-gamma k Fcal^* lambda Fcal,
    (R_K^*)^2 W_rad+2R_K^* W_rad R_K+W_rad R_K^2
                         =gamma k Fcal^* tau Fcal.    (6.3)

Their proof is integration by parts for L on the sphere, using Lw=lambda
and Llambda=tau, followed by the exact intertwining in (6.1). This is
the geometric angular adjoint, including its full response cost. On the
ACTUAL source datum f_s=-p|Gamma its entries are

    (f_s,W_rad f_s)=Fwd/2,
    (R_K f_s,B_rad R_K f_s)=E_K,
    (R_K f_s,W_rad R_K f_s)=k E_Kw,
    E_Kw=gamma integral w|H|^2.                       (6.4)

Here the inner product is (f,g)=integral conjugate(f)g. Equations
(6.3) evaluated on this datum reproduce the lambda and tau terms of
(3.2)--(3.3). The returning m term is paid by the original optical
identity, as already shown explicitly. It does not survive as an
independent positive source-affine load.

There is a genuine source bound for the surviving weighted norm. From
the accepted original source representation,

    H(omega)=-ik integral_Gamma [omega.X(y)]
                           exp(-ik omega.(y-o))q(y)dS_y.

Since integral_S2 w(omega)[omega.X]^2domega=(4pi/3)|X|^2 (the part
odd in omega integrates to zero), Cauchy--Schwarz on the complete wall
gives

    E_Kw <= (k^3/(12pi))
              (integral_Gamma |X|^2 dS) ||q||_L2(Gamma)^2.  (6.5)

It retains the full actual q=(partial_nu-Lambda)p. It is not a bound
by Fwd or P_s with a small constant.

For comparison with the accepted current, let
j_d=Im(conjugate(q)Aq), j_K=Im(conjugate(q)Tq),
J=integral_Gamma(delta j_K+kappa j_d),
W_K=integral_Gamma kappa|q|^2 and Q_b=integral_Gamma(b.nu)|q|^2.
The accepted identity kW_K-J=beta k Im integral wH conjugate(F) and
weighted Cauchy--Schwarz give

    (kW_K-J)^2+Q_b^2/4 <= 2k Fwd E_Kw.                (6.6)

This can be used together with, rather than in place of, the already
accepted bound 4E_D E_K. Under the exact collar, or for any nonexceptional
single obstacle in the accepted character classification, (6.6) is
strict: equality would imply H=zeta F on the sphere, then the accepted
physical character result forces H=0 and axial rotational symmetry.
No reproof or new rigidity claim is made here. This strict Gram loss
still multiplies the uncontrolled weighted angular norm; it is not
the desired strict absorption by the original forward loss.

On the complete second original wall, (6.5),(6.6) and the accepted local
torque inequality yield the actual finite source estimate

    |k W_K,rest-J| <= k M s P_s
       +sqrt[(k^4/(6pi)) Fwd
              (integral_Gamma2 |X|^2)dS ||q_2||_L2^2-Q_b^2/4]. (6.7)

In (6.7) the intended radius moment is integral_Gamma2 |X|^2 dS;
all its factors are complete original-source quantities. The radicand
is nonnegative by the preceding inequalities. No claim is made that
this cost is small, that J has the required sign, or that (6.7) closes
L_j(s)>=-C(s)-E_D/k.

## 7. Actual angular adjoint source and the complete hidden-fluid identity

The following carries the surviving norm through the ORIGINAL two-wall
source equations, rather than stopping at (6.3). Let an original matching
pair be given and use its common centered F and H. Set

    I_w=integral_S2 w|H|^2,
    Z(x)=integral_S2 exp(ik omega.(x-o)) L(wH)(omega)domega,
    Psi(x)=conjugate(Z(x)).                           (7.1)

These are smooth entire Helmholtz mathematical test fields built from
the one known column F. No new response is declared measured. Surface
integration by parts on the sphere gives on EACH original wall

    integral_Gamma_j q_j Psi = I_w.                   (7.2)

Indeed I_w=-integral F conjugate[L(wH)] and
F=-integral_Gamma_j exp(-ik omega.(y-o))q_j(y)dS_y.
This fixes every sign and every conjugation in (7.1)--(7.2).

For j=1,2 solve the mathematical outgoing Dirichlet problem with data
-Psi on Gamma_j, call its solution t_j, and set V_j=Psi+t_j and
r_j=partial_nu_j V_j=(partial_nu_j-Lambda_j)Psi. Existence uses the
same complete exterior Dirichlet map, not an interior inverse. Extend
V_j by zero in D_j, denoting that H^1_loc field by Vtilde_j. The same
two-sided Green argument as for the accepted original source gives

    Vtilde_j=Psi-S_j r_j,
    (Delta+k^2)Vtilde_j=r_j delta_Gamma_j,             (7.3)

where S_j has kernel Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|).
Symmetry of this kernel and the trace source equations S_jq_j=p,
S_jr_j=Psi give the source-reciprocal identity

    integral_Gamma_j p r_j=integral_Gamma_j q_j Psi=I_w. (7.4)

This is bilinear reciprocity. It is not a Hermitian self-adjointness
claim for Lambda, and it omits no resonant kernel.

Let Utilde_j be U_j in G_j and zero in D_j. The actual relative field

    W=Utilde_1-Utilde_2

is compactly supported H^1 and satisfies
(Delta+k^2)W=q_1 delta_Gamma1-q_2 delta_Gamma2. Compactness uses equality
only on E, the unbounded common-fluid component. On a bounded common-fluid
component W remains U_1-U_2.

Test this distributional equation bilinearly against Vtilde_1. A smooth
outer cutoff is identically one on supp W and on both walls; all its
derivatives are outside supp W. Weak Green symmetry therefore gives

    integral_Gamma2 q_2 Vtilde_1
       =integral_Gamma1 r_1 Utilde_2 =: H_21.         (7.5)

This argument pairs H^-1 with H^1; it does not multiply wall delta
derivatives or assume that W has H^2 regularity. On Gamma1, W=-Utilde_2
and Vtilde_1=0, which fixes the signs in (7.5).

Define ttilde_1=Vtilde_1-Psi=-S_1r_1 globally. Its value in the original
material is -Psi. The surviving complete cross-source pairing is

    C_21=integral_Gamma2 q_2 ttilde_1.

Equations (7.2),(7.5) give the exact source balance

    I_w=H_21-C_21.                                  (7.6)

The hidden term H_21 cannot be removed by equality on E. More precisely,
Utilde_2 is zero on Gamma1 intersect closure(D_2), and it is also zero
on the part of Gamma1 facing E. On the remaining open wall portions it
is the actual U_2 adjoining bounded common fluid, and may be nonzero.
Its trace at wall intersections is well defined by the global H^1 field.

There is an exact check of what the full layer substitution does:

    C_21=-integral_Gamma1 r_1 S_2q_2
         =-integral_Gamma1 p r_1
           +integral_Gamma1 r_1 Utilde_2
         =-I_w+H_21.                                (7.7)

Thus the same hidden contribution appears on both sides of this angular
adjoint comparison. Substituting the source equation does not estimate
it or produce an extra sign. The next section actually estimates its
cost, including the response needed to make the adjoint geometric.

## 8. Paid response and hidden-fluid estimates

For each original j let C_Lambda,j be any valid operator bound
||Lambda_j f||_L2 <= C_Lambda,j ||f||_H1, with
||f||_H1^2=integral_Gamma_j(|f|^2+|grad_Gamma_j f|^2).
This finite fixed-geometry bound holds at every k>0, including all
interior Dirichlet eigenfrequencies. The precise external input is
Chandler-Wilde--Graham--Langdon--Spence (2012), *Numerical-asymptotic
boundary integral methods in high-frequency acoustic scattering*,
DOI 10.1017/S0962492912000037, Theorem 2.31, printed p.129: the outgoing
exterior DtN map on the boundary of the bounded Lipschitz obstacle is
bounded H^(1/2+s) to H^(-1/2+s), |s|<=1/2. Its normal points into the
connected exterior and its solution satisfies Sommerfeld radiation.
We take s=1/2. The proof uses (2.85), P_DtN^+=(A'_(k,eta))^(-1)B_(k,eta),
and Theorem 2.27 with Re eta nonzero, not inversion of a potentially
resonant single layer. The complete definitions, Theorem 2.27 proof,
Corollary 2.28 and Theorem 2.31 were read in the archived original text.
Smooth original CB boundaries are within this scope. No nontrapping,
starshape or smallness is imported.

For omega in S2 put phi_omega(x)=exp(-ik omega.(x-o)) and define the
unmeasured mathematical response kernel

    A_j(y,omega)=(partial_nu_j-Lambda_j)[L_omega phi_omega](y),
    alpha_j^2=integral_S2 w ||A_j(.,omega)||_L2(Gamma_j)^2 d omega.

The kernel is a derivative of the incident test family followed by the
specified full Dirichlet map. It is NOT a missing incident-direction
derivative inferred from the measured column. Differentiating the
entire kernel before taking its boundary value gives

    L_omega phi_omega=ik[omega.X(x)]phi_omega,
    r_j=-integral_S2 w conjugate(H) A_j(.,omega)domega,
    ||r_j||_L2 <= alpha_j sqrt(I_w).                  (8.1)

Here alpha_j has an explicit finite geometric/response bound. Write
A_jarea=area(Gamma_j), R_j2=integral_Gamma_j |X|^2dS, and set

    G_j2=(4pi/3)[2k^2 A_jarea+k^4 R_j2],
    D_j2=(4pi/3)[2k^2 A_jarea+(k^2+k^4)R_j2].

Then

    alpha_j <= sqrt(G_j2)+C_Lambda,j sqrt(D_j2).       (8.2)

To prove this without an uncomputed inverse-span constant, use
|grad_x(L phi)|^2=k^2|a cross omega|^2+k^4(omega.X)^2.
The cross term is purely imaginary and drops from the squared norm.
Integrating with w removes every odd term in omega, yielding G_j2 for
the full gradient norm. The normal derivative is bounded by that norm,
and adding the L2 trace norm gives D_j2 for the H1 norm. Apply the stated
DtN bound and Minkowski in the weighted omega integral. These constants
can be large; boundedness has not been renamed as a strict loss.

For the actual hidden trace in (7.5), choose a tubular half-width ell>0
for the complete smooth Gamma1 such that its normal-coordinate volume
Jacobian lies between 1/2 and 2. Let T_ell be this two-sided tube and put

    T_1(W)^2=(2/ell)integral_T_ell |W|^2
                    +4ell integral_T_ell |grad W|^2.

The one-dimensional fundamental theorem along normal lines, followed
by density from smooth functions, proves

    ||W|Gamma1||_L2 <= T_1(W),
    |H_21| <= alpha_1 sqrt(I_w) T_1(W).               (8.3)

For completeness, |f(0)|^2 <= (1/ell) integral_-ell^ell |f(t)|^2dt
+2ell integral_-ell^ell |f'(t)|^2dt; changing volume coordinates costs
at most a factor two. On Gamma1, W=-Utilde_2, so this bounds precisely
the actual trace entering H_21.

All the volume terms in (8.3) retain their physical components. For
either integrand |W|^2 or |grad W|^2, and also after restriction to T_ell,
the exact partition is the sum of the corresponding integrands of

    U_1 on G_1 intersect D_2,
    -U_2 on D_1 intersect G_2,
    U_1-U_2 on H=(G_1 intersect G_2) minus E.           (8.4)

Both W and grad W vanish on E and on D_1 intersect D_2. In the last
term of (8.4) no common-field substitution is made. This is an actual
finite H1 estimate of the hidden term, not its deletion or a missing
source density set freely. No spectral mode is projected out.

The cross term can likewise be estimated on the complete walls even
when the walls meet. Let

    M_21^2=[sup_(x in Gamma2) integral_Gamma1 |Phi_k(x-y)|dS_y]
            [sup_(y in Gamma1) integral_Gamma2 |Phi_k(x-y)|dS_x].

This is finite: compact smooth surfaces have a uniform O(r^2) local
area bound, so dyadic annuli make the local integral of 1/|x-y|
summable, including at intersections; the remaining part is bounded.
Weighted Cauchy--Schwarz followed by integration proves the Schur bound
||S_1 r||_L2(Gamma2)<=M_21||r||_L2(Gamma1). Consequently

    |C_21| <= M_21 ||q_2||_L2 alpha_1 sqrt(I_w),
    sqrt(I_w) <= alpha_1[T_1(W)+M_21||q_2||_L2]       (8.5)

when I_w>0. The symmetric bounds hold with the two original labels
interchanged. A direct own-source bound is also
sqrt(I_w)<=sqrt(A_1area) alpha_1 by (7.4),(8.1).
Equations (8.2)--(8.5) are proved finite source estimates, but none has
a coefficient proved below the normalized source size.

There is a useful retained lower estimate on the response which cannot
be made local for free:

    |C_21| >= I_w-alpha_1 sqrt(I_w) T_1(W).            (8.6)

It follows from (7.6),(8.3) and is interpreted with a zero lower bound
when its right side is negative. If the hidden trace vanishes, the
stronger exact relation is C_21=-I_w, not C_21=0. This includes the
same-wall test j=1=2 on the original one-obstacle solution: r_1 and
ttilde_1 are unchanged, ttilde_1=-Psi on that wall, and the complete
outgoing correction pairs to exactly -I_w. If H is nonzero, I_w>0.
Thus a putative strict contraction based only on own-wall angular
adjoint positivity fails this SAME-source test. This is a logical
test of the attempted bound, not a new physical obstacle construction,
and it does not refute an estimate that genuinely uses distinct two-wall
geometry with the full collar hypotheses.

## 9. Current first unpaid inference

The noncommuting calculation has been carried through the complete
wall Cauchy data, the U/vD/vK Green pairings, the geometric angular
adjoint, and the actual two-source comparison. It retains Kp, K^2p,
the returning ik m p, curvature derivatives, all critical q zeros,
the incident forward terms, and the full hidden-fluid field.

The remaining source load in this route is (7.6), with actual paid
bounds (8.3),(8.5). To obtain a contradiction from it one would need an
independent original-pair estimate such as

    |H_21|+|C_21| <= vartheta I_w,     vartheta<1,

or a signed estimate on their same combination incompatible with
H_21-C_21=I_w. The derived estimates only give the explicitly displayed
geometric DtN, full-wall density and relative-field costs. No strict
comparison of those costs with I_w, Fwd or P_s has been obtained.
The self-pair equality in Section8 shows why own-exterior adjoint
positivity alone cannot supply that step; the two-wall geometry must
do additional work. This does not prove that such a two-wall estimate
is impossible.

Equivalently for the requested torque consumer, (6.7) controls the
complete combination kW_K,rest-J by the actual source norm, but it
leaves J and E_Kw free relative to the accepted strictly positive
Fwd-E_D/k. The fixed-source return has not proved
L_j(s)>=-C(s)-E_D/k, and (3.3) is not misreported as a new proof of
that inequality. The complete remaining wall in (5.5) remains of
order I_w as s decreases.

This is one integrated author proof attempt, not a fact, not a
hierarchy of scalar submissions, and not general N/X/CB/SC uniqueness.
No derivative closure of a homogeneous joint space, new measured
illumination, hidden-fluid equality, nonresonance, starshape or
nontrapping hypothesis has been used.
