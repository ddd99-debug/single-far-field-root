# E1 — weighted relative-field and antisymmetric mixed interface pairing

Status: exploratory candidate, no native submission. Absolute stop 2026-10-13T03:33:50.871359Z. First formula saved at the first derivation point, 2026-10-13T03:13:17Z (tool clock immediately after save).

Let W_j=1_{G_j}U_j be the zero extension through its own Dirichlet wall, H_0=W_1-W_2, L=Delta+k^2, and mu=q_1 delta_{Gamma_1}-q_2 delta_{Gamma_2}, with material-outward normal. The accepted compact-relative entrance gives H_0 in H^1_c and LH_0=mu. For every smooth compactly supported scalar a,

    integral_{Gamma_1} a p q_1 - integral_{Gamma_2} a p q_2
      = - integral_{R^3} grad a . (p grad H_0-H_0 grad p).       (E1.1)

Indeed div(p grad H_0-H_0 grad p)=p LH_0 because Lp=0. The formula is bilinear (no complex conjugation), distributional, and contains the original fixed p. The common exterior contributes zero because H_0=0 there; this is not a recovered positive collar term.

A more genuinely mixed candidate, now being checked, is

    integral_{Gamma_1} a W_2 q_1 - integral_{Gamma_2} a W_1 q_2
      = - integral_H grad a . (U_2 grad U_1-U_1 grad U_2),       (E1.2)

where H=(G_1 intersect G_2) minus closure(E). Its interface derivation uses

a) div(W_2 grad W_1-W_1 grad W_2)=W_2 q_1 delta_{Gamma_1}-W_1 q_2 delta_{Gamma_2};
b) the current vanishes on both difference-material regions and on E, but NOT on H.

There is no assumption U_1=U_2 on H. Interface products use continuous zero extensions, hence are unambiguous even where walls coincide. A complete source-preserving sesquilinear variant and all corresponding interface traces remain under derivation.

First unpaid arrow: neither (E1.1) nor (E1.2) gives a sign or an upper bound for the actual source pairing. In particular they do not yet give the independent inequality needed to contradict Fgap>0.

## 2. Complete scalar-weight mixed Green identities (derived)

For every real a in C_c^infinity(R^3), define K=conjugate(W_2) grad W_1-W_1 grad conjugate(W_2). The source equations and cancellation of the two cross-gradient terms give

    div K=conjugate(W_2)q_1 delta_{Gamma_1}
                         -W_1 conjugate(q_2)delta_{Gamma_2}.   (E1.3)

All products on the right use continuous wall traces of the other zero extension. They therefore make sense on arbitrary wall intersections, including shared patches and tangencies; the product is zero at a shared Dirichlet wall. Thus

    integral_{Gamma_1} a conjugate(W_2)q_1
       -integral_{Gamma_2} a W_1 conjugate(q_2)
       =-2i integral_E grad a.j_U
        -integral_H grad a.(conjugate(U_2)grad U_1
                                  -U_1 grad conjugate(U_2)).  (E1.4)

Here j_U=Im(conjugate(U)grad U). The material-difference contributions are zero because one of the zero-extended factors vanishes there. The E contribution is retained exactly, not relabeled as a positive energy. For a cutoff equal to one on an enclosing ball, its whole outer flux is zero by the physical current conservation. Accordingly the unweighted mixed source pairing is zero, not Fgap.

Adding, rather than subtracting, the two weak equations gives the full weighted mixed Helmholtz energy:

    2 integral a [grad W_1.grad conjugate(W_2)-k^2 W_1 conjugate(W_2)]
      = integral (Delta a) W_1 conjugate(W_2)
       -integral_{Gamma_1} a conjugate(W_2)q_1
       -integral_{Gamma_2} a W_1 conjugate(q_2).               (E1.5)

Proof: test LW_1=q_1 delta_{Gamma_1} by a conjugate(W_2), and L conjugate(W_2)=conjugate(q_2)delta_{Gamma_2} by a W_1. These compact H^1 tests are legitimate by smooth approximation, local Lipschitz bounds, and continuity of smooth-wall trace. The two gradient-a terms add to grad a.grad(W_1 conjugate(W_2)); integrate this product by parts. Equation (E1.5) includes common E, the full hidden-fluid product, every original wall, and no integral over an omitted region.

In particular neither mixed energy nor mixed phase-current has a definite sign. A complete source-preserving longitudinal mixed stress is being derived next; its interface cannot be replaced by diagonal |q_j|^2 without paying cross derivatives.

## 3. Actual outer flux: what the sesquilinear pairing retains

This section answers the 03:16:44 main FOLLOWUP; it evaluates the source, not merely the differential current. At an enclosing sphere K=2i j_U. Write j_U=j_p+j_s+j_cross. Every term has an exact integrated value:

    integral_{S_R} j_p.n=0,
    integral_{S_R} j_s.n=gamma ||F||_2^2=Im F(d),
    integral_{S_R} j_cross.n=-Im F(d),
    integral_{S_R} K.n=0,       gamma=k/(16 pi^2).             (E1.6)

The first follows from j_p=kd. For the second, div j_s=0 in the annulus between any two enclosing spheres, and the FF4 expansion gives its limit gamma ||F||^2. For the third,

    Im integral_{S_R}[conjugate(p)partial_r s-s partial_r conjugate(p)]
       = Im integral_{Gamma_j}[conjugate(p)q_j-2ik(d.nu_j)]
       =-Im F(d).

Here the inner integral uses the material-outward normal; the normal integral is zero and the complete original source identity is integral conjugate(p)q_j=-F(d). This imaginary Green flux is exactly j_cross's flux. Therefore the nonzero outgoing optical term is canceled by its original incident-scattered cross term before any comparison with a compact connection. Counting gamma ||F||^2 alone would omit the full original source.

Real/imaginary polarization is now explicit:

    Re K=Re[conjugate(W_2)grad W_1-conjugate(W_1)grad W_2],
    Im K=Im[conjugate(W_2)grad W_1+conjugate(W_1)grad W_2].

The real part is supported in the bounded hidden region; the imaginary part restricts to 2 j_U on E, whose complete outer flux is zero. Thus neither constant real nor imaginary polarization supplies a surviving positive Fgap term. This is a conclusion about this computed current, not an impossibility theorem for every mixed estimate.

For a scalar weight a constant at infinity, the exact new residual remains the finite connection pairing -integral grad a.K, together with the weighted original-wall pairing in (E1.4). The test does not estimate this residual: it computes its equality. No free wall density or modified incidence was used.

## 4. Full source-preserving mixed stress and all original interfaces

This is the stronger implementation of the mixed pairing. Fix any real smooth V,alpha equal to d,0 outside a ball. Set

    M=2 sym DV+(alpha-div V)I,
    w=k^2(div V-alpha)-(1/2)Delta alpha,
    B12=grad conjugate(U_2).M grad U_1+w U_1 conjugate(U_2).

Use the complex polarized stress and current

    S12=grad W_1 tensor grad conjugate(W_2)
        +grad conjugate(W_2) tensor grad W_1
        -(grad W_1.grad conjugate(W_2)-k^2 W_1 conjugate(W_2))I,
    J12=S12 V+(alpha/2)[conjugate(W_2)grad W_1
                                      +W_1 grad conjugate(W_2)]
                         -(1/2)W_1 conjugate(W_2)grad alpha.  (E1.7)

On E, this is exactly the accepted own-field current J_(V,alpha)(U). On H it is a true cross-field current. It is zero in either material-difference region. In open common fluid, direct differentiation gives div J12=B12. This identity is complex; no premature real-part or absolute-value bound has been made.

For the full jump source, decompose the complete walls up to surface-null sets into

    A1=Gamma_1 intersect G_2,
    A2=Gamma_2 intersect G_1,
    C+=shared-wall points where nu_1=nu_2,
    C-=shared-wall points where nu_1=-nu_2.

On A1 use U_2 and its own fluid derivative, and on A2 use U_1. Define

    Q12[V,alpha]
      = integral_A1 q_1[V.grad conjugate(U_2)+(alpha/2)conjugate(U_2)]
       +integral_A2 conjugate(q_2)[V.grad U_1+(alpha/2)U_1]
       +integral_C+ (V.nu_1)q_1 conjugate(q_2).               (E1.8)

The contribution on C- is zero. Portions of Gamma_1 strictly inside D_2, or Gamma_2 strictly inside D_1, also contribute zero. This is the complete cross-interface fee; it is not merely a mixed |q|^2 wall measure.

The candidate full identity is

    integral_{E intersect B_R} B_(V,alpha)(U)
        +integral_H B12+Q12[V,alpha] = -Fwd               (E1.9)

for every enclosing R beyond the support of M,w. Both H fields are kept independently. The right-hand side is EXACTLY the original source value, with no new incident field.

Interface verification. On A1, W_1=0 and grad W_1=q_1 nu_1 on the fluid side. Substituting into (E1.7) gives

    J12.nu_1=q_1[V.grad conjugate(U_2)+(alpha/2)conjugate(U_2)].

The terms (V.nu_1)(nu_1.grad conjugate(U_2)) in the two parts of S12 cancel. The A2 computation is its conjugate-swapped version. At a shared wall with the same fluid side both fields vanish and their gradients are q_j nu_1; the traction is (V.nu_1)q_1 conjugate(q_2). At a shared wall with opposite sides there is no common-fluid side of positive density, so the cross-current jump is zero. These calculations account for the coincident-wall half-trace issue without doubling its source.

For arbitrary smooth intersections the weak interpretation is essential. Each W_j is locally Lipschitz and grad W_j=1_{G_j}grad U_j; use smooth continuations only to represent the coefficients across each own wall, never as physical fields. The current is 1_{G_1 intersect G_2} times a locally smooth extended coefficient. The intersection of two smooth regions has locally finite perimeter. Its boundary measure is the first-wall normal on A1, the second-wall normal on A2, one copy of the common normal on C+, and zero on C-. This can be checked in a smooth wall chart by one-dimensional indicator jumps: at a common jump the average-trace product rule gives half from each same-sided factor; opposite-sided factors cancel. Intersections whose tangent planes differ are surface-null by the implicit-function theorem; at surface-density points of a tangential intersection the normals agree or oppose. The weak derivative of the bounded indicator product has only these surface measures, with no codimension-two line measure. Thus integrating the bulk divergence and these jumps proves the complete source law even if the contact set is not a smooth curve. This argument does not impose a finite number of hidden components.

Finally J12= T(U)d on every enclosing sphere. Its flux is -Fwd because P(U)=T(U)d-2k j_U has that force flux and the COMPLETE phase-current flux is zero by (E1.6). Therefore the entire original source is preserved in (E1.9).

## 5. Exact compact compensation and normalized weights

Write B_j=B_(V,alpha)(U_j), R_j=integral_{Gamma_j}(V.nu_j)|q_j|^2, and

    B_h=grad conjugate(h).M grad h+w|h|^2,
    I_h=integral_{R^3} B_h,
    h=W_1-W_2.

The support of h is bounded, and pointwise polarization is exact:

    B_h=1_{G_1}B_1+1_{G_2}B_2
                         -2 Re(1_{G_1 intersect G_2} B12).

Consequently the two complete own-field identities and (E1.9) give

    2 Re Q12 = R_1+R_2+I_h,                             (E1.10)
    integral_H Im B12+Im Q12=0.                         (E1.11)

The relative integral contains exactly

    I_h=integral_{M_1} B_(V,alpha)(U_1)
        +integral_{M_2} B_(V,alpha)(U_2)
        +integral_H B_(V,alpha)(U_1-U_2).                (E1.12)

Here M_1=D_2 intersect G_1 and M_2=D_1 intersect G_2. The hidden term does not vanish unless the two fields actually agree there. Formula (E1.10) proves that removing half the relative bulk by cross polarization adds exactly half that same signed quantity to the COMPLETE mixed interface. There is no residual positive gain in the complete signed identity.

For any real constant lambda, the source-preserving weight choice

    J_lambda=(1-lambda)(J(W_1)+J(W_2))/2
                                +lambda Re J12
              =(J(W_1)+J(W_2))/2-(lambda/2)J(h)          (E1.13)

has the same current on E and the same outer flux -Fwd. Its complete bulk is (I_1+I_2)/2-(lambda/2)I_h; its interface is (R_1+R_2)/2+(lambda/2)I_h. These are exact, opposite changes. In particular lambda=1 is a concrete weight preserving the original source, but its saved relative bulk is fully present as interface work.

A smooth variable lambda(x), constant outside a ball, does not remove this accounting. The additional bulk term is

    -(1/2)grad lambda.J(h),                             (E1.14)

and J(h)=0 throughout E. More explicitly, if Q_h denotes the relative current's full surface jump measure, then

    div J(h)=B_h dx+Q_h,
    Q_h=own-wall jump_1+own-wall jump_2-2 Re(mixed jump),
    integral lambda B_h+integral grad lambda.J(h)
                                      +<lambda,Q_h>=0. (E1.15)

This is ordinary integration of a compactly supported distributional divergence. The extra term is therefore a complete finite connection fee, not a remainder that disappears on choosing a cutoff. Smooth field-dependent choices of lambda obey the same formula; their existence does not prove a sign.

For the exact accepted collar only, define

    L12=integral_{E minus closure(Omega_s)} B(U)
                      +integral_H B12+Q12-P_s.

On each exposed collar wall the other field has zero value and the same one-sided gradient, by equality in E and smoothness of its own field across the other wall. Thus the mixed traction equals the diagonal traction there. The same accepted local computation yields

    C(s)+L12=-Fwd,       C(s)>=P_s+E_s/2>0.             (E1.16)

Every hidden contribution and complete interface in L12 is retained. No collar is asserted for general CB. An independent lower bound Re L12>=-C(s)-E_D/k would contradict Fgap>0. Equations (E1.10)–(E1.15) do not prove that bound; they show the exact fee paid by this weight/polarization implementation.

On any part of the fixed connection lying in E, the relative field and current are identically zero. Hence all weights in (E1.13), including variable weights, leave its actual local B(U) and its positive/negative parts unchanged there. The C1 collar-to-cylinder connection can only gain from relative terms outside E or from a new estimate of its complete source-correlated interface; the common-fluid portion cannot be reduced by multiplying a zero relative current.

For a strictly nested pair with no hidden common fluid, the lambda=1 mixed identity collapses to the outer obstacle's own force identity: only the outer exposed wall remains in Q12. Thus this implementation supplies no independent nested-pair exclusion without a further relative-source estimate. This is an exact scope limitation, not a conclusion about the general N route.

## 6. Actual compact-connection source kernel and the C1 cylinder

This section specializes the full formula to the concrete residual requested by main. Let C be a compactly supported real smooth vector field and a a compactly supported real smooth scalar, such as C1's collar correction. Denote their coefficients by M_C,w_C and use (E1.8) with V=C,alpha=a. Since the corresponding mixed current is compactly supported,

    integral_E B_C(U)+integral_H B_C12+Q12[C,a]=0,
    integral_E B_C(U)
       =-Re Q12[C,a]-integral_H Re B_C12.               (E1.17)

All integrals are finite. This is the actual interface source to be controlled if a mixed pairing is meant to pay the connection. Its explicit original-plane and full-layer decomposition is as follows. Let L_j=S_jq_j, so U_j=p-L_j on its own exterior. Then

    Q12[C,a] = P_C - K_C + Q_C+,
    P_C=integral_A1 q_1 conjugate(p)[a/2-ik C.d]
                  +integral_A2 conjugate(q_2)p[a/2+ik C.d],
    K_C=integral_A1 q_1[C.grad conjugate(L_2)+(a/2)conjugate(L_2)]
                  +integral_A2 conjugate(q_2)[C.grad L_1+(a/2)L_1],
    Q_C+=integral_C+ (C.nu_1)q_1 conjugate(q_2).         (E1.18)

Here L_j(x)=integral_{Gamma_j} exp(ik|x-z|)q_j(z)/(4pi|x-z|)dS_z uses the complete ORIGINAL source, and every derivative is its actual own-fluid trace. On A1, U_2 is evaluated where it is defined; on A2, U_1 is evaluated where it is defined. There is no continuation of a physical field through its own material. Limits approaching shared walls are understood via the smooth own-field traces already used in (E1.8), so no singular integral is deleted. The sum P_C-K_C+Q_C+ is the full physical response; bounding P_C alone would discard both response and hidden-fluid terms.

Equations (E1.17)–(E1.18) yield the concrete scalar source residual

    R_C := Re(P_C-K_C+Q_C+) + integral_H Re B_C12
         = -integral_E B_C(U).                          (E1.19)

Real/imaginary polarization is therefore a specific complete cross-wall layer form, not an uncomputed finite-dimensional multiplier. The needed new control is a signed or negative-part estimate for THIS actual correlated form. Its value is not bounded by Fwd or E_D/k by any identity above.

For the C1 transverse solenoidal cylinder, let V=V(y) be compactly supported in y, V.d=0, div_y V=0, independent of t, and S=sym D_y V. The mixed end flux is the diagonal end flux because both far ends lie in E. It is O(|t|^-2) on a fixed-area disk: grad_perp U=grad_perp s=O(|t|^-2), partial_t U=ikp+O(|t|^-1). Thus both end fluxes vanish, and the full cylindrical identity is

    2 integral_E grad_perp conjugate(s).S grad_perp s
     +2 integral_H grad_perp conjugate(U_2).S grad_perp U_1
     +Q12[V,0]=0.                                     (E1.20)

All hidden terms are present. This follows by integrating the mixed divergence on finite cylinders and letting their two axial ends tend to infinity; the lateral current vanishes outside supp V. The source representation in (E1.18) proves the stated end decay directly, without a new physical measurement.

Combining translation, cylinder and compact connection gives

    Q12[d,0]=-Fwd,
    [cylinder bulk]+Q12[V,0]=0,
    [compact-connection bulk]+Q12[C,a]=0.               (E1.21)

Thus the complete legal current d+V+C,a keeps exactly one -Fwd. Neither the cylinder's zero signed load nor the compact connection's zero signed load is an additional positive source allowance. Their separate negative-part budgets may still vary and require a genuinely new estimate. C1's vanishing remote axial legalization fee is consistent with (E1.21); it does not remove (E1.18)'s fixed interface fee.

## 7. A strictly positive H^1 relative coupling with the original source retained

The full mixed-interface formula also yields a positive quantitative constraint, rather than only cancellation accounting. Fix any center x_0. Choose one fixed enclosing ball containing supp h and both original walls, and choose a smooth legal pair equal to

    V=x-x_0,   alpha=2

on a neighborhood of that ball and equal to d,0 outside a larger fixed ball. This is a fixed local test, not an R-scaled remote profile. On supp h its coefficients are

    M=I,       w=k^2.

All cutoff derivatives are supported where h=grad h=0. Hence

    I_h=||grad h||_2^2+k^2||h||_2^2.                    (E1.22)

Write Q12^dil for (E1.8) using V=x-x_0,alpha=2 on the original walls, explicitly

    Q12^dil
      =integral_A1 q_1[(x-x_0).grad conjugate(U_2)+conjugate(U_2)]
       +integral_A2 conjugate(q_2)[(x-x_0).grad U_1+U_1]
       +integral_C+ ((x-x_0).nu_1)q_1 conjugate(q_2).

The full positive identity is

    2 Re Q12^dil
      -integral_{Gamma_1}((x-x_0).nu_1)|q_1|^2
      -integral_{Gamma_2}((x-x_0).nu_2)|q_2|^2
         =||grad h||_2^2+k^2||h||_2^2.                  (E1.23)

The right side is strictly positive for a distinct original pair. Indeed smooth one-sided distinct materials have a nonempty open material difference in at least one direction. On that difference h=U_1 or -U_2. If h vanished there, analytic continuation in the connected own exterior would force the corresponding total field to vanish identically, contradicting its coefficient-one incident plane and outgoing response. Thus h is nonzero. Conversely identical obstacles have the same total field by the usual direct scattering uniqueness already implicit in the accepted setup, hence h=0. Only the forward implication distinct => positive is needed here.

This identity quantifies all components:

    ||grad h||^2+k^2||h||^2
       = integral_M1 (|grad U_1|^2+k^2|U_1|^2)
        +integral_M2 (|grad U_2|^2+k^2|U_2|^2)
        +integral_H (|grad(U_1-U_2)|^2+k^2|U_1-U_2|^2).

No hidden field is identified, no resonance removed, and no star-shapedness is assumed. The full mixed current still has outer flux -Fwd; the strict relative term appears in its complete mixed interface, as (E1.23) states. It is a source-coupling lower equality, not the desired opposite source estimate.

For this specific test, one exact sufficient new exclusion target is

    2 Re Q12^dil <= integral_Gamma1 ((x-x_0).nu_1)|q_1|^2
                         +integral_Gamma2 ((x-x_0).nu_2)|q_2|^2.

That bound is NOT proved. In particular CB connectedness supplies no sign for either signed dilation wall measure, and (E1.18)'s response terms cannot be omitted. This positive H^1 coupling does not claim compatibility with the separate exact collar's prescribed local multiplier. Combining it with that collar would require the full extra connection, not replacing the local multiplier silently.
