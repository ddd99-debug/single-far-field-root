# C1 — Actual connection of a fixed solenoidal cylinder to the legal collar multiplier

AUTHOR CANDIDATE ONLY; no native submission. First formula saved 2026-10-13 03:13 UTC. Direct-session deadline 03:33:50.871359 UTC; a later relayed cancellation in FOLLOWUP.md awaits direct confirmation. Principal body: complete connection candidate and further source calculations, with the independent source upper bound still open.

## Complete candidate statement (coherent unit, 03:20:23 UTC)

Assume the original fixed coefficient-one plane, complete smooth sound-soft own exteriors, and equal complete FF4 far fields of the general scope of f8b1ea68664329c2. Retain the own fields in every hidden fluid component. Fix a bounded open Omega contained in E, with three-dimensional Lebesgue-null boundary, and a real smooth prescribed local vector/scalar pair on a neighborhood of its closure. Choose eta smooth compactly supported in that neighborhood and equal to one near the closure; extend the products by zero. The null-boundary condition is used only to write the removed integral in C1.8 over Omega rather than closure(Omega) intersect G_j; it holds for the exact collar. For the collar consumer, and ONLY for that consumer, Omega=Omega_s and the prescribed pair are required to satisfy the ENTIRE conditional entrance of f8b part 6 / 8648267cb5989c98, including the exact sheets, actual sides, strict slope, actual lower jet, full-circle common fluid sector and absence of other walls. No general smooth-to-cosine reduction is asserted.

For every psi in C_c^infinity(d-perp;R), V=J grad psi and every nonnegative chi in C_c^infinity(R) with chi=1 on [-1,1], supp chi contained in [-2,2], define C,a,X_T,M_T,W_T by C1.1--C1.2 (with Omega in place of Omega_s). For every sufficiently large T the multiplier is legal, agrees with the prescribed pair near the whole closed Omega, and equals (d,0) outside a ball. Both original walls are retained.

The complete legal negative budgets obey C1.7. The finite limit N_infty,j is given by the explicit source formula C1.8--C1.9, with no unspecified transition term. The axial fee is exactly (k^2/2) TV(chi) int_{S=0}|V|. It vanishes whenever V=0 almost everywhere on {S=0}. For the explicit radial stream field in Section 2, it vanishes, and with the square cutoff of Section 4 the sharper complete asymptotic C1.14 holds with the finite explicitly computed coefficient C1.13. These assertions hold simultaneously for both original q_1,q_2, without exchanging either field in hidden common fluid.

Under the precise collar consumer hypotheses, f8b gives N_j[X_T,a]>=E_s/2+Fwd. Thus, for the explicit zero-fee class, N_infty,j>=E_s/2+Fwd; Section 5 extends this to every fixed cylinder by approximation. An independently proved upper bound on C1.10 by E_s/2+E_D/k for some lambda would contradict Fgap>0. More explicitly, convergence supplies a legal finite-T budget strictly below E_s/2+Fwd using the positive margin Fgap; it need not preserve the same non-strict E_D/k bound at finite T. No such independent upper bound, and no N/X/CB uniqueness, is asserted. The author's proof of the connection and exact fees is complete in Sections 1--5; Sections 6--7 give full source cancellation and an actual compact-residual estimate, but the required source comparison remains unpaid. This is not an accepted fact and has not been submitted.

## 1. Explicit legal connection

Use the full original fields and normals of f8b1ea68664329c2. Write x=td+y, d unit, and let V(y)=J grad_y psi(y), psi smooth compactly supported. Let (V_loc,a_loc) be the EXACT legal local pair of f8b part 6 / 8648267cb5989c98, only under its complete conditional geometry. Choose a smooth compact cutoff eta equal to one on a neighborhood of the closed collar, with V_loc smoothly extended to the support of eta. Define

    C(x)=eta(x)(V_loc(x)-d-V(y)),       a(x)=eta(x)a_loc.

Let chi be real smooth, 0<=chi<=1, equal to one near [-1,1], zero outside [-2,2]. For T larger than the t-range of both full walls, the collar, and supp eta, set

    X_T(x)=d+chi(t/T)V(y)+C(x),       alpha_T(x)=a(x).       (C1.1)

This is an ACTUAL smooth collar-to-translation multiplier: X_T=V_loc, alpha_T=a_loc near the collar, and (X_T,alpha_T)=(d,0) outside a finite ball. There is no new physical field.

Put S=sym D_y V, extend it by a zero d row/column, and write D=div C. Direct differentiation gives the first concrete full connection formula

    M_T=2chi(t/T)S+(chi'(t/T)/T)(d tensor V+V tensor d)
                       +2sym DC+(a-D)Id,
    W_T=k^2(D-a)-(1/2)Delta a.                           (C1.2)

All three terms in M_T are retained. In particular axial truncation creates an off-diagonal longitudinal/transverse matrix, so the finite cylinder cost cannot simply be substituted for the legal cost. The complete budget is

    N_j[X_T,a]=int_(G_j\closure Omega_s)
       [grad bar U_j (M_T)_- grad U_j+(W_T)_-|U_j|^2]
       +int_Gamma_j (-(d+V+C).nu_j)_+ |q_j|^2.             (C1.3)

The wall expression is independent of T because chi=1 on both complete walls. The compact correction and every original q_j remain. Further sections will evaluate the axial ends and the compact connection separately. No source-dependent upper bound has yet been established.

## 2. Axial-end spectral cost: a candidate exact limit

Write r(y)=sqrt(S_11^2+S_12^2), so S has eigenvalues +/-r. On the two distant axial transition regions, the entire strain is

    A_T(t,y) = [[2 chi(t/T) S(y), (chi'(t/T)/T)V(y)],
                [(chi'(t/T)/T)V(y)^T, 0]],                (C1.4)

in the (d-perp,d) splitting; the scalar potential vanishes. In particular d.A_T.d=0 and therefore

    d.(A_T)_-.d = (1/2)d.|A_T|.d
       <= (1/2)sqrt(d.A_T^2.d)
       = |chi'(t/T)| |V(y)|/(2T).                        (C1.5)

The inequality is finite-dimensional Cauchy--Schwarz for the positive square root. It retains the full off-diagonal strain. If r(y)>0 and chi(t/T)>0, the nonzero transverse eigenvalues remain separated from zero and perturbation at the zero longitudinal eigenvalue gives d.(A_T)_-.d=O(T^-2) at fixed (t/T,y). If r(y)=0, the matrix has eigenvalues +/-|chi' V|/T and zero, and equality holds in (C1.5).

Consequently, after t=T tau and dominated convergence,

    lim_(T->infty) int_ends k^2 d.(A_T)_-.d dt dy
       = (k^2/2) TV(chi) int_{r=0} |V(y)|dy.              (C1.6)

For the usual monotone cutoff on each half-axis TV(chi)=2. The same limit holds on the ACTUAL fields: grad U_j=ik d p+O(T^-1) on these fixed-width cylinders; the integrated error-square is O(T^-1), the plane budget is uniformly bounded by (C1.5), and positive-form Cauchy--Schwarz makes the integrated cross error o(1). No outgoing-only replacement is made in the limiting budget.

Thus an unstrained transverse region where V is nonzero carries a real, finite, nonvanishing truncation fee. Conversely that fee vanishes if |{r=0,V!=0}|=0. This condition has explicit nonzero examples: in polar coordinates on d-perp, take

    V(y)=f(|y|) J y,
    f(rho)=exp(-1/(1-rho^2/R^2)) for rho<R, and 0 for rho>=R.

Then r_V=rho |f'(rho)|/2>0 for 0<rho<R; the remaining zero-strain set carries V=0 except for a null point. Its stream function is psi(rho)=-int_rho^R sigma f(sigma) d sigma. This is a fixed transverse geometry, stretched only axially; it is outside the fixed three-dimensional scaled-profile obstruction of f8b.

Full justification of the O(T^-2) pointwise perturbation and the compact connection decomposition follows below. The missing upper bound lies in the compact collar correction, even when the axial end fee is zero.

## 3. Complete limiting connection cost, including the original translation

Define the infinite-cylinder joined pair

    X_infty=d+V+C,  alpha_infty=a,
    M_infty=2S+M_C,  M_C=2sym DC+(a-div C)Id,
    W_C=k^2(div C-a)-(1/2)Delta a.

Although X_infty itself is not a legal compact perturbation of translation, its complete negative budget outside the collar is finite. Denote that explicit integral by N_infty,j, with the same complete wall as C1.3. Then the ACTUAL legal costs satisfy

    N_j[X_T,a] = N_infty,j
           +(k^2/2)TV(chi) int_{S=0}|V|dy + o(1).          (C1.7)

Indeed the core |t|<=T has exactly M_infty,W_C. The infinite-cylinder transverse tail there removed is O(T^-3), since grad_y s_j=O(|t|^-2). The complete remaining end contribution is C1.6; the full walls are independent of T. This computes the entire connection, not just its signed flux.

Here is a useful exact expression of N_infty,j in the original sources. Define

    E_V=int_E r_V |grad_y s|^2,
    Y_V,j=int_Oj r_V |grad_y u_j|^2,
    A_d+V,j=int_Gamma_j |(d+V).nu_j| |q_j|^2,
    Q_C=(2S+M_C)_--(2S)_-.

Let

    K_j = int_(Gj\closure Omega_s)
                 [grad bar U_j Q_C grad U_j+(W_C)_-|U_j|^2]
             -int_Omega_s grad_y bar s (2S)_- grad_y s
       +int_Gamma_j [(-(d+V+C).nu_j)_+
                          -(-(d+V).nu_j)_+] |q_j|^2.      (C1.8)

Q_C and W_C vanish outside a fixed compact set. K_j is an EXACT signed correction; it is not assumed nonnegative or bounded by a desired constant. The removed collar term and the full wall change are both explicit. Then

    N_infty,j = Fwd/2 + E_V + Y_V,j + A_d+V,j/2 + K_j.     (C1.9)

To verify the translation contribution, the cylinder identity gives
2 int_Gj S:Re(grad_y s_j tensor grad_y bar s_j)=-int_Gamma_j (V.nu_j)|q_j|^2.
Since (2S)_-=r_V Id-S, its bulk negative part is int r_V|grad_y s_j|^2 plus half that V wall moment. Adding the negative wall part for d+V leaves

    int r_V|grad_y s_j|^2
       +(1/2)int_Gamma_j |(d+V).nu_j||q_j|^2
       -(1/2)int_Gamma_j (d.nu_j)|q_j|^2.

The last term is Fwd/2 by the accepted original-source force identity. Subtract the collar and apply the compact coefficient/wall change to obtain C1.8--C1.9. Omitting Fwd/2 would lose the entire translation-source contribution.

Every quantity is a concrete original-source quadratic: s_j=-S_j q_j, U_j=p-S_j q_j, grad_y u_j=grad_y s_j on O_j. Thus C1.8 contains the full incident constant, incident/source cross terms, scattered-source quadratic, and both whole-wall measures. No density is varied independently of its original obstacle.

For any 0<=lambda<=1 the joint weighted cost is exactly

    lambda N_infty,1+(1-lambda)N_infty,2
      =Fwd/2+E_V
       +lambda(Y_V,1+A_d+V,1/2+K_1)
       +(1-lambda)(Y_V,2+A_d+V,2/2+K_2).                  (C1.10)

A sufficient missing upper estimate is that the RIGHT SIDE be <=E_s/2+E_D/k for some lambda. It would then hold for at least one j. This is a precise remaining inequality, not a proved estimate or a definition of an optimal value. The common positive E_V survives in every convex combination. In subtraction it cancels together with Fwd/2; subtraction alone does not bound this joint cost.

## 4. Elementary spectral proof and a quantitative zero-fee realization

This closes the perturbation step in Section 2. Fix (tau,y) with chi(tau)>0 and r(y)>0. Diagonalize 2chi S as diag(a_0,-a_0), where a_0=2chi r>0, and put b=chi'(tau)V/T. For A=[[diag(a_0,-a_0),b],[b^T,0]], if |b|<a_0/2, the two outer eigenvalues have absolute value at least a_0/2. Their normalized eigenvectors (u,z) satisfy lambda z=b.u, hence |z|<=2|b|/a_0. Their contribution to d.|A|.d is O(|b|^2/a_0). For the remaining eigenvalue lambda_0, the eigen-equations give

    lambda_0=-b^T(diag(a_0,-a_0)-lambda_0 Id)^(-1)b,
    |lambda_0|<=2|b|^2/a_0.

The inverse exists because |lambda_0|<=|b|<a_0/2, by the elementary min-max eigenvalue perturbation bound. If its eigenvector has z=0, its eigenvalue would be an outer eigenvalue; thus the displayed Schur equation is legitimate. This proves the O(T^-2) assertion. For all b, splitting at |b|=a_0/2 and using C1.5 gives the uniform coarse bound

    d.A_-.d <= C |b|^2/a_0                                (C1.11)

with one numerical C, for example C=12. Together with C1.5 this rigorously supplies both dominations used above; no uniform gap in y was assumed.

For a more precise realization choose chi=rho_cut^2, where rho_cut is a smooth nonnegative compactly supported cutoff, equal to one on [-1,1], positive on (-2,2). Then I_chi=int chi'^2/chi=4int rho_cut'^2<infinity, with zero value where chi=0. Suppose in addition int_{r>0}|V|^2/r<infinity and V=0 almost everywhere on {r=0}; the explicit radial V in Section 2 satisfies both. Write V_+,V_- for the projections on the +/-r eigenlines of S. Elementary expansion of the two outer eigenvectors and the central Schur equation gives

    lim T^2 d.(A_T)_-.d
       = [chi'(tau)^2/(2chi(tau)r)] max(|V_+|^2,|V_-|^2). (C1.12)

Indeed the negative outer eigenvalue contributes b_-^2/a_0; the small eigenvalue is -(b_+^2-b_-^2)/a_0+O(|b|^4/a_0^3), and its negative contribution supplies the positive part of that difference. If b_+^2=b_-^2 the central term is of higher order; the same limit holds. C1.11 is an integrable domination after multiplication by T^2. Consequently

    int_ends grad bar U_j (A_T)_- grad U_j
                  =K_end/T+o(T^-1),
    K_end=(k^2/2) I_chi int_{r>0}
                         max(|V_+|^2,|V_-|^2)/r dy.       (C1.13)

The actual-source error is smaller: on the fixed transverse support, grad_y s_j=O(T^-2) and partial_t s_j=O(T^-1). Its integrated A_T-negative square is O(T^-3), using C1.11 for the longitudinal part and bounded ||A_T|| for the transverse part. Its cross term with ikdp is O(T^-2) by positive-form Cauchy--Schwarz. Thus the displayed leading coefficient is on the full actual field, not merely a plane-wave heuristic.

For V=f(rho)Jy, the strain in the (e_rho,e_theta) basis has zero diagonal and off-diagonal rho f'/2. Hence V^TSV=0 and max(|V_+|^2,|V_-|^2)=|V|^2/2. The explicit f in Section 2 gives

    |V|^2/r_V=R^2 f(rho)(1-rho^2/R^2)^2, 0<rho<R,
    K_end=(k^2/4) I_chi int |V|^2/r_V dy < infinity.

In this completely explicit case C1.7 improves to

    N_j[X_T,a]=N_infty,j+K_end/T+o(T^-1).                 (C1.14)

Both the finite-cylinder cost and the fixed compact connection remain in N_infty,j. Only the auxiliary remote axial truncation fee vanishes.

## 5. Full original-source justification and simultaneous legalization

The only field estimates used above follow directly from f8b's accepted source representation

    s_j(x)=-int_Gamma_j exp(ik|x-z|)q_j(z)/(4pi|x-z|) dS_z.

For y in any fixed compact transverse set and |t| large, all z lie in a fixed bounded set and differentiating this finite surface integral gives s_j=O(|t|^-1), partial_t s_j=O(|t|^-1), grad_y s_j=O(|t|^-2), uniformly there. No arbitrary Cauchy-data estimate is used. This also reconstructs the signed cylindrical identity used in Section 3: div[T(U_j)V]=2S:Re(grad_y s_j tensor grad_y bar s_j), because div V=0, V.d=0, partial_t V=0. Integrate on a cylinder whose lateral surface is outside supp V and whose ends are t=+/-L. The lateral flux is zero; the end flux is 2Re(partial_t U_j conjugate(V.grad_y s_j))=O(L^-2), on disks of fixed area. The inner outward fluid normal is -nu_j, and U_j=0 on every own wall, giving precisely the signed identity printed in Section 3. Thus the source manuscript's cylinder formula has been proved here, not promoted from its unverified status.

The zero-end-fee construction can approximate EVERY fixed cylinder, including one with an unstrained nonzero region. Choose a disk strictly containing supp V and the explicit radial stream field V_0 of Section 2 on that disk. It satisfies S_0!=0 at every interior point except its center. For a real epsilon put

    V_epsilon=V+epsilon V_0,
    C_epsilon=C-epsilon eta V_0,   a_epsilon=a.

Then d+V_epsilon+C_epsilon remains exactly V_loc near the prescribed region. At each interior y other than the center, the equation S(y)+epsilon S_0(y)=0 has at most one real epsilon. By integrating its indicator first in epsilon and then y, for almost every epsilon the strain-zero set of V_epsilon has area zero inside the disk. Outside the disk V_epsilon=0. Thus almost every epsilon has zero axial fee.

Choose such epsilon_n->0. The complete N_infty,j[V_epsilon_n,C_epsilon_n,a] converge to N_infty,j[V,C,a], simultaneously for j=1,2. On the fixed compact correction this is continuity of finite-dimensional spectral negative parts and dominated convergence on the smooth actual fields. Outside that compact region, the entire negative form is transverse and dominated by a fixed constant times (|S|+|S_0|)|grad_y s_j|^2, which is integrable on the cylinder. The wall weights converge and are uniformly bounded on each complete compact smooth wall. Every omitted collar term is also on a fixed bounded set.

For each n, C1.7 then permits T_n large enough that BOTH legal costs differ from their corresponding infinite-cylinder costs by at most 1/n. Consequently there are actual legal smooth pairs agreeing with the fixed local pair such that

    lim_n N_j[X_(T_n)^(epsilon_n),a]=N_infty,j[V,C,a],
                        simultaneously j=1,2.             (C1.15)

This is existence plus an explicit approximating family and convergence proof, not a desired constant used to define a minimizer. In particular the complete limiting budget, including the compact connection, always lies in the closure of legal attainable two-source budget pairs. No far-scaled fixed-profile construction is used.

For the EXACT accepted collar scope this yields, even for cylinders with strain degeneracy,

    N_infty,j >= E_s/2+Fwd.                              (C1.16)

The only use of the collar theorem here is its accepted lower bound on each legal pair. The proposed independent upper estimate is still not proved. Also, for every legal pair in this construction the COMPLETE SIGNED LOAD is the same fixed value

    L_j=-Fwd-C(s).                                       (C1.17)

Thus this construction does not optimize L_j by changing cutoffs. It resolves legality and computes negative-part fees; those fees can depend on the extension even though the entire signed load cannot.

## 6. Joint-source elimination: the cancelled linear source stays cancelled

This checks the FULL nontransverse compact connection, rather than only the transverse compressible special case. Let W_j^0 be U_j extended by zero through its own material, and h=W_1^0-W_2^0. These are locally H^1, and

    (Delta+k^2)W_j^0=q_j delta_Gamma_j,
    (Delta+k^2)h=q_1 delta_Gamma_1-q_2 delta_Gamma_2.       (C1.18)

The sign follows by integration by parts on G_j, whose inner normal is -nu_j. The h support is compact, and h=0 on E; on hidden common fluid it is U_1-U_2. Put s_j^0=W_j^0-p. It is the globally outgoing distributional source field -S_jq_j: their difference solves homogeneous Helmholtz on all space, is outgoing, and hence vanishes by the usual enclosing-sphere radiation identity and unique continuation. This step inverts no interior Dirichlet eigenproblem.

In this section write X=d+V+C, alpha=a, tau=X.d, M=M_infty, w=W_C, and

    B(v)=grad bar v M grad v+w|v|^2,
    f=alpha/2-ik tau.

At each original wall, the COMPLETE scattered current has trace

    J_(X,alpha)(s_j).nu_j
      =(X.nu_j)|q_j|^2-2k tau Im(bar(p)q_j)
         -alpha Re(bar(p)q_j)
         +2k^2(d.nu_j)tau-(1/2)partial_nu_j alpha.         (C1.19)

Direct expansion of s_j=-p and grad s_j=q_j nu_j-ikdp proves this formula; no component of C.d is suppressed. The last two terms are exactly the material integral of

    B(p)=2k^2 partial_d tau-(1/2)Delta alpha.

Thus filling the material and subtracting the j=2 identity from j=1 leaves

    int_R3 [B(s_1^0)-B(s_2^0)]
     +Delta_j int_Gamma_j [(X.nu_j)|q_j|^2
          -2k tau Im(bar(p)q_j)-alpha Re(bar(p)q_j)]=0,    (C1.20)

where Delta_j means the first quantity minus the second. The outer flux cancels because the fields agree outside a fixed ball; this does not require either outgoing-only outer flux to vanish individually.

All linear terms can now be checked without estimates. Expanding s_j^0=W_j^0-p and integrating the cross term against compact h gives

    int [B(s_1^0)-B(s_2^0)]
       =int [B(W_1^0)-B(W_2^0)]
             +2 Re int h (Delta+k^2)(bar(p)f).            (C1.21)

Here the exact coefficient identity is

    div(M grad bar p)-w bar p
       =bar p[(1/2)Delta alpha-ik Delta tau
                   -ik partial_d alpha-2k^2 partial_d tau]
       =(Delta+k^2)(bar p[alpha/2-ik tau]).

Using C1.18 in C1.21, the last term becomes

    Delta_j int_Gamma_j
               [alpha Re(bar(p)q_j)+2k tau Im(bar(p)q_j)].

It cancels BOTH source-linear terms in C1.20, including the longitudinal one created by the true compact connection. The full remaining relation is exactly

    Delta_j int_Gamma_j (X.nu_j)|q_j|^2
       =-int_R3 [B(W_1^0)-B(W_2^0)]
       =-int_O1 B(u_1)+int_O2 B(u_2).                    (C1.22)

The common E, including its positive collar, cancels. Every hidden-fluid component keeps the two respective own fields. For tau=0 and alpha=div_y V this reduces to the already-cancelled compressible source in MAIN01 20a. There is no extra linear source gain after the actual collar connection.

The negative budget is a different, positive quadratic and cannot inherit a sign from cancellation of the signed B forms. This can be made explicit without free densities. Let

    Q(v)=int_(R3\closure Omega_s)
                         [grad bar v (M_infty)_- grad v+(W_C)_-|v|^2],
    W_lambda=lambda W_1^0+(1-lambda)W_2^0,  0<=lambda<=1.

All these energies are finite, for the same transverse-cylinder reason as before. Pointwise polarization and integration give the complete two-source positive identity

    lambda N_infty,1+(1-lambda)N_infty,2
       =Q(W_lambda)+lambda(1-lambda)Q(h)
          +lambda int_Gamma1(-X.nu_1)_+|q_1|^2
          +(1-lambda)int_Gamma2(-X.nu_2)_+|q_2|^2.          (C1.23)

No field W_lambda is asserted to obey a new sound-soft boundary condition. It is only the displayed mathematical combination of the original two fields. In particular h=0 on E does not cancel the shared positive Q(W_lambda) there. C1.22 supplies no upper estimate for C1.23. Equations C1.8--C1.10 remain the actual independent source-dependent upper target, with every compact connection and whole-wall term paid.

## 7. A real compact-residual bound, and its precise scale limitation

Keep the original pair, the fixed cylinder V, and the actual leading transverse order q from 8648267 fixed. Only the mathematical collar thickness s varies. This is not a change of obstacle or incident field. In a fixed small tube around the entire original crossing circle, choose eta_s=eta_0(rho/s), where 0<=eta_0<=1 is smooth, equals one on a neighborhood of [0,1], and vanishes for rho>=2. It is smooth at the collapsed circle because it is constant there. For small s the support lies in the original fixed tube, and the local pair extends smoothly throughout that tube. Define C_s,a_s as in Section 1.

The actual source supplies a finite constant B_q such that, in BOTH own-fluid parts of that tube,

    |U_j|<=B_q rho^q,  |grad U_j|<=B_q rho^(q-1),
    |q_j|<=B_q rho^(q-1) on each own wall.                 (C1.24)

Here is why the bound is not an illicit identification of hidden fields. Each own U_j is smooth up to its one smooth original wall. Its transverse Taylor polynomial of order less than q at every point of the circle agrees, when restricted to the open common-fluid sector, with the zero polynomial of the actual common field from 8648267. A polynomial zero on an open angular sector is zero. The full own-side Taylor coefficients below q therefore vanish. A smooth extension across the own wall supplies the Taylor remainder estimate uniformly around the compact circle, separately for each j. The leading q polynomial similarly agrees with the common harmonic jet on that sector; no equality away from the local own-fluid continuation is assumed. B_q is an actual finite jet/remainder bound of the two fixed original fields, not a specified desired constant.

For 0<s<s_0, the explicit cutoffs obey

    ||C_s||_infty<=c_0,
    ||D C_s||_infty<=c_1/s,
    ||a_s||_infty<=c_2,
    ||Delta a_s||_infty<=c_3/s^2,

with finite constants determined by eta_0, the fixed local geometry, a_loc, and V on the fixed tube. Thus ||M_Cs||<=c_4/s and |W_Cs|<=c_5(s^-2+k^2 s^-1+k^2). The full tube volume element is bounded by a fixed constant times rho d rho dphi dtheta; each original wall measure is bounded by a fixed constant times d rho dtheta.

Use the elementary bound ||(2S+M_Cs)_--(2S)_-||<=4||S||+||M_Cs||, the scalar 1-Lipschitz inequality |a_+-b_+|<=|a-b| for the complete wall change, and C1.24 in every term of C1.8. The gradient correction is O(B_q^2 s^(2q-1)); the scalar correction is O(B_q^2(s^(2q)+k^2s^(2q+1)+k^2s^(2q+2))); the removed collar is O(B_q^2 s^(2q)); and the ENTIRE changed own-wall term is O(B_q^2 s^(2q-1)). Therefore there is a concrete finite constant K_0, depending only on those stated bounds and the fixed original pair, such that simultaneously

    |K_j(s)|<=K_0 s^(2q-1),       j=1,2.                 (C1.25)

This is an actual residual upper bound proved from the physical fields and the specified cutoff; it does not redefine K_0 as the desired source budget. In particular

    N_infty,j(s)=Fwd/2+E_V+Y_V,j+A_d+V,j/2
                                      +O(s^(2q-1)).       (C1.26)

The baseline terms are independent of s. The common collar energy satisfies E_s asymptotic to a positive constant times s^(2q), by 8648267. Hence C1.25 is not a relative O(E_s) absorption, and does not establish C1.10's target. It does show exactly which part of this implementation stays fixed as the mathematical collar shrinks: the full original translated-cylinder source cost. The common source relation must control that cost independently. Nothing here reintroduces the already-cancelled compressible linear source, alters L_j, or supplies general N/X/CB uniqueness.

For an explicit safe coefficient in C1.25, shrink s_0 to at most 1, let S_*=sup_tube ||S||, let the full-tube Jacobian be at most J_0 rho d rho dphi dtheta, and let each of the two radial branches of an own wall have area at most J_1 d rho dtheta. The coefficient bounds c_i just displayed permit

    K_0=B_q^2 {4pi^2 J_0 [
         (4S_*+c_4) 2^(2q)/(2q)
        +c_5(1+2k^2) 2^(2q+2)/(2q+2)+2S_* /(2q)]
                  +4pi J_1 c_0 2^(2q-1)/(2q-1)}.

Taking maxima of J_1 and the fixed own-field bounds over j=1,2 makes this one coefficient valid simultaneously. This supplies an ordinary computable bound from actual source/geometry norms, not an assumed comparison with E_D/k.
