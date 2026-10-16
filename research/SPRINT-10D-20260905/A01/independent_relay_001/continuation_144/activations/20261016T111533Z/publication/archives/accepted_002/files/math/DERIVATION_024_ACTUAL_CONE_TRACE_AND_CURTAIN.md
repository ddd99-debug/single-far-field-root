# Actual closed-cone trace bounds and the complete null-curtain form

AUTHOR_RESEARCH, separate from frozen/accepted002. This calculation uses the accepted same-Q cone but does not extend its verdict to T0=0. It obtains real-Wick value/derivative bounds from the ACTUAL two initial traces, without claiming an ambient holomorphic germ at a real source or a uniform holomorphic radius. It then tests the complete Green form on an actual bounded source curtain. No source arrival at a far target is inferred from the resulting bound.

## 1. Fixed actual data on the closed empty disk

Fix ONE apex Y_c=R+i B e from T_Q_closed_cone. Use an oriented real orthonormal frame (e1,e2,e). Its real empty disk is E={R+X: X.e=0, |X|<=B}. For each phase define the physical exterior traces on this disk by

    F_sigma(X)=u_sigma(R+X),
    G_sigma(X)=i partial_e u_sigma(R+X).             (B1)

On its interior these are ordinary analytic exterior values. At a contact with Gamma_D they are the actual one-sided smooth exterior traces. The fixed-obstacle boundary regularity in the completely supplied C048 foundation gives finite C^m norms of these data on the closed disk for each fixed finite m. This does NOT give a holomorphic extension at the contact.

For clarity one may construct the finite smooth extension needed for a real Cauchy calculation. In a smooth boundary collar write r>0 for fluid distance and extend a C^m exterior function to r<0 by sum_(j=1)^(m+1) c_j f(-j r), choosing the finite Vandermonde solution sum c_j(-j)^ell=1 for ell=0,...,m. A cutoff and finite collar charts give a C^m extension agreeing with all actual exterior jets. Away from Gamma_D the field is already smooth. Restrict to the plane and add a compact cutoff outside E. Choose m large enough for the derivatives below. The extension is only a computational device for the real Cauchy equation. It is NOT a new physical field, is not assumed to solve Helmholtz inside D, and no value outside E enters the cone formulas below.

At a contact A, put n=(R-A)/B and let t be its circle tangent. Empty-disk regularity gives nu.t=0 and nu.n>0. The exact data are

    F_sigma(A-R)=0,
    grad_Pi F_sigma(A-R)=q_D^sigma(A) Pi nu(A),
    G_sigma(A-R)=i q_D^sigma(A) nu(A).e,             (B2)

where q_D^+=q_D and q_D^-=bar(q_D). These retain the inner source. The full-sharp phase is not conjugation of a value at the same nonreal point.

## 2. An explicit real Cauchy bound with both initial traces

Let omega run over the unit disk in R^2, s=sqrt(1-|omega|^2), and

    dmu(omega)=domega/(2pi s), integral dmu=1,
    C_T=cosh(kappa T s),
    A_T=C_T+kappa T s sinh(kappa T s).

The two-dimensional Wick Cauchy solution with data F,G is

    W(X,T)=integral dmu [A_T F(X+T omega)
                    +T C_T {omega.grad F(X+T omega)+G(X+T omega)}]. (B3)

This is the COMPLETE formula: it is the derivative of the whole moving-disk integral plus its velocity term. In particular the moving rim has not been discarded. To check it, the kernel before differentiating is T integral dmu C_T F(X+T omega). Its Fourier multiplier, obtained by expanding the exponential and cosh and integrating disk moments, is sinh(T sqrt(kappa^2-|xi|^2))/sqrt(kappa^2-|xi|^2). Hence W_TT-Delta_X W-kappa^2 W=0, W(X,0)=F, W_T(X,0)=G. The expression at a zero square root is its continuous limit T. This elementary calculation uses no analytic continuation theorem for nonsmooth coefficients.

For the ENTIRE closed cone 0<=T<=B, |X|<=B-T, every argument X+T omega lies in E. Thus(B3) and its derivatives there are independent of the arbitrary smooth extension outside E.

Write F_j=sup_E |D^j F| and G_j=sup_E |D^j G|, using operator norms. Direct differentiation gives the finite bounds

    |W|<=exp(kappa B)[(1+kappa B)F_0+B(F_1+G_0)],                 (B4)
    |grad_X W|<=exp(kappa B)[(1+kappa B)F_1+B(F_2+G_1)],         (B5)
    |W_T|<=exp(kappa B)[(2kappa+kappa^2 B)F_0
              +2(1+kappa B)F_1+B F_2+(1+kappa B)G_0+B G_1].   (B6)

For(B6), the exact differentiated integrand is

    (2kappa s sinh(kappa Ts)+kappa^2 T s^2 C_T)F
      +2 A_T omega.grad F+T C_T omega^T D^2F omega
      +A_T G+T C_T omega.grad G.

Additional finite derivatives are bounded in the same way from actual higher finite initial norms. These are explicit actual-data bounds, not names for an unknown future analytic norm. They are not uniform over D, kappa or apices.

## 3. Identifying W with the SAME actual field and paying the limiting real traces

On every strict subcone whose closed base lies inside the open E, the original principal-root field from accepted002 solves this real Wick equation with data(B1). It therefore agrees with(B3). One elementary uniqueness check is the shrinking-cone energy for their zero-data difference w:

    E_w(t)=1/2 integral_(|X-X0|<T1-t)
                       (|w_t|^2+|grad w|^2+kappa^2|w|^2).

The lateral characteristic flux is nonpositive and the mass contribution is at most2kappa E_w. Thus E_w'<=2kappa E_w with initial energy0, proving w=0. Apply this separately to real and imaginary parts; all fields on this strict subcone are smooth with a positive original-source gap. This is a local comparison with actual data, not a global solution chosen by an arbitrary loading.

At each positive-height lateral point accepted002 already supplies a full holomorphic germ that agrees with the original field on the strict cone. W and all the needed real derivatives are continuous on the closed cone by(B3). Approaching that lateral point from the strict cone therefore identifies the value and its real-Wick derivatives with those of the actual holomorphic germ. Since partial_e U=-i W_T, (B4)-(B6) bound the actual complex value and first source gradient along the WHOLE real-Wick cone down to positive heights, with limits as T tends to0. No radius of a full complex neighborhood is bounded below in this argument.

For a contact ray v_h=A+h(Y_c-A), Taylor expansion of the smooth real-Wick W at (A-R,0), using(B2), gives

    U_sigma(v_h)=h B q_D^sigma(A)(nu.n+i nu.e)+O(h^2).           (B7)

The remainder is bounded by the actual finite second-derivative version of(B4)-(B6), uniformly over the compact contact set for this fixed apex. Since nu.t=0 and |nu|=1,

    |U_+(v_h)| |U_-(v_h)|
                   =h^2 B^2 |q_D(A)|^2+O(h^3).                 (B8)

This is a one-sided trace and jet statement on a real three-dimensional cone. It does NOT assert a holomorphic germ at A, a uniform complex radius, or uniform bounds on arbitrary complex neighborhoods as h tends to0. It is new AUTHOR_RESEARCH, not an inference that accepted002 included T0=0.

For the actual scattered field s_sigma=U_sigma-p_sigma the endpoint is instead

    s_sigma(v_h) -> -p_sigma(A),
    |s_+(v_h)| |s_-(v_h)| -> 1.                    (B9)

Thus the total-field smallness in(B7) cannot remove the original plane compensation in a scattered-field budget.

## 4. The complete two-term form on the actual null curtain

Parameterize the fixed source curtain by

    v(h,theta)=R+B(1-h)e_theta+i B h e,
    e_theta=cos(theta)e1+sin(theta)e2,
    0<h<1, 0<=theta<=2pi.

Every positive-height source on this curtain belongs to accepted002's paid cones. Equations(B4)-(B6) now give finite value and gradient bounds all the way to its real base in the one-sided trace sense. Let f be U_sigma, the unchanged p_sigma, or s_sigma. For an arbitrary target y whose kernel is nonincident on a chosen lifted curtain patch, keep the ACTUAL root r^2=(y-v)^2 and Phi_sigma=exp(sigma i kappa r)/(4pi r). No target arrival is assumed.

The exact tangent cross product is

    v_h cross v_theta=i B(1-h) v_h.

Consequently the COMPLETE Green form pulls back to

    alpha_sigma[f]
      =i B(1-h){f partial_h Phi_sigma-Phi_sigma partial_h f}
                                                   dh wedge dtheta.   (B10)

Its normal derivative is a tangential generator derivative because this source curtain is null. This is not a deletion of the derivative layer.

On a single continued-root patch, integration by parts gives

    I_curtain[f]
      =[-i B(1-h)Phi_sigma f]_(h=0)^(h=1)
          +i B integral [2(1-h)partial_h Phi_sigma-Phi_sigma]f dh dtheta.
                                                                    (B11)

For a target separated from the curtain, the upper endpoint vanishes and the lower endpoint is +iB integral Phi_sigma(y,v(0,theta))f(v(0,theta))dtheta. This retains every base term. At a material contact its total-field value is0, but its scattered value is -p_sigma(A), as in(B9). Other circle points are ordinary actual fluid data and are not assigned zero.

If a chosen lifted representation requires angular cuts or multiple h patches, their boundary terms in(B11) must be summed before any simplification. The source field is the matched single field supplied by accepted002. A root change r to-r still has

    Phi_sigma(r)-Phi_sigma(-r)=cos(kappa r)/(2pi r),              (B12)

so its C-anti-invariant boundary contribution remains. A source-label jump is not identified with this root change. No angular period or primitive overlap is declared zero merely from local integration by parts.

For one globally continued root on the curtain, put C0=sup|Phi|, C1=sup|partial_h Phi|, M=sup|f| and M_base=sup|f at h=0|. Formula(B11) gives the explicit finite bound

    |I_curtain[f]|<=2pi B{C0 M_base+(C1+C0)M}.       (B13)

Alternatively(B10) bounds it directly by pi B(C1 M+C0 M_h), with M_h<=sqrt(2)B sup|grad_v f| from(B5)-(B6). Both estimates keep the full form and actual sources. Extra cuts require their actual additional terms. Neither estimate is a strict two-phase inequality by itself.

## 5. The exact remaining chain obligation

This curtain is characteristic for its OWN apex: (Y_c-v(h,theta))^2=0 identically. It therefore cannot simply replace020's regularized doubled disk/rim cycle at Y_c. A legitimate relative transition must retain the two sheets and their small rim annulus, connect them to this curtain on the actual kernel cover, retain the real base disk with BOTH traces F,G, and keep the physical outer sphere and its old plane charge. The base derivative at a material contact is G=i(nu.e)q_D; it is generally nonzero even though F=0. It cannot be dropped using(B7).

The new input here is a paid actual real-cone norm and endpoint trace, with an exact full-form curtain budget. What is NOT paid is the source-chain deformation from the nonincident regularized cycle through the null curtain, including its lower-end kernel crossings and compensating periods, to a target beyond the supplied cone collar. A finite far-target kernel bound on this bounded curtain is only usable AFTER that same-label chain arrives. No compactness, root relabeling, vanishing total-field endpoint, or arbitrary J/C period classification establishes that arrival.

The next calculation is therefore concrete: truncate(B10) at h=epsilon, attach its two base/rim regularizations and the actual real-disk F,G terms, and compute the limit of the complete closing faces when the target crosses their divisor. The actual q_D term in(B2), not only F=0, must remain. This is the first open arrow, not an assertion that every such deformation is impossible.

Dependencies: the COMPLETE accepted002 source-cone proof and its complete C048/C143/C144001 boundary; the displayed elementary Cauchy kernel calculation; actual smooth exterior traces. No new external theorem, independent density, illumination, Gram/multiplier variant, verifier call or modification of either frozen packet is used.
