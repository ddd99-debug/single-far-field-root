# C1 — Actual connection of a fixed solenoidal cylinder to the legal collar multiplier

AUTHOR CANDIDATE ONLY; no native submission. First formula saved 2026-10-13 03:13 UTC. Fixed deadline 03:33:50.871359 UTC. Principal body; derivation in progress.

## Complete candidate statement (coherent unit, 03:19 UTC)

Assume the original fixed coefficient-one plane, complete smooth sound-soft own exteriors, and equal complete FF4 far fields of the general scope of f8b1ea68664329c2. Retain the own fields in every hidden fluid component. Fix a bounded open Omega contained in E and a real smooth prescribed local vector/scalar pair on a neighborhood of its closure. Choose eta smooth compactly supported in that neighborhood and equal to one near the closure; extend the products by zero. For the collar consumer, and ONLY for that consumer, Omega=Omega_s and the prescribed pair are required to satisfy the ENTIRE conditional entrance of f8b part 6 / 8648267cb5989c98, including the exact sheets, actual sides, strict slope, actual lower jet, full-circle common fluid sector and absence of other walls. No general smooth-to-cosine reduction is asserted.

For every psi in C_c^infinity(d-perp;R), V=J grad psi and every nonnegative chi in C_c^infinity(R) with chi=1 on [-1,1], supp chi contained in [-2,2], define C,a,X_T,M_T,W_T by C1.1--C1.2 (with Omega in place of Omega_s). For every sufficiently large T the multiplier is legal, agrees with the prescribed pair near the whole closed Omega, and equals (d,0) outside a ball. Both original walls are retained.

The complete legal negative budgets obey C1.7. The finite limit N_infty,j is given by the explicit source formula C1.8--C1.9, with no unspecified transition term. The axial fee is exactly (k^2/2) TV(chi) int_{S=0}|V|. It vanishes whenever V=0 almost everywhere on {S=0}. For the explicit radial stream field in Section 2, it vanishes, and with the square cutoff of Section 4 the sharper complete asymptotic C1.14 holds with the finite explicitly computed coefficient C1.13. These assertions hold simultaneously for both original q_1,q_2, without exchanging either field in hidden common fluid.

Under the precise collar consumer hypotheses, f8b gives N_j[X_T,a]>=E_s/2+Fwd. Thus, for the explicit zero-fee class, N_infty,j>=E_s/2+Fwd. An independently proved upper bound on C1.10 by E_s/2+E_D/k for some lambda would contradict Fgap>0. No such upper bound, and no N/X/CB uniqueness, is asserted. The author's proof of the connection and exact fees is complete in Sections 1--4; the further source estimate is unpaid. This is not an accepted fact and has not been submitted.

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
