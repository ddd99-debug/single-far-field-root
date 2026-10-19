# Same-object finite-contact endpoint work after review_001 freeze

AUTHOR_RESEARCH. This file is separate from immutable review_001. It supplies no new accepted source chart. The original quartic, all support points and fixed t remain the target.

## 1. Exact diagnostic countertest, not the original field

For kappa>0 let H(b)=exp(-1/sqrt(b)) on Re b>0 with the right-half-plane square root, and set V_+(a,b,s)=sin(kappa s)H(b). Then 4V_ab+V_ss+kappa^2 V=0 exactly. On the model zero hypersurface Q_model={s=0}, V_+=0, P_a=0 and chi=1. The model admits the sharp pair V_-(a,b,s)=sin(kappa s)H(a), because real Cartesian conjugation interchanges a with conjugate(b).

For |arg b|<=pi/2, Re(b^(-1/2))>=|b|^(-1/2)/sqrt(2). Every fixed derivative of H is a finite sum of powers of b times H and tends to zero faster than every power as b tends to zero through the closed right half-plane. Thus both fields have all finite boundary derivatives at the endpoint, but V_+ has no holomorphic extension there. If it had one, its derivative in s at s=0 would give a holomorphic extension of kappa H(b); all Taylor coefficients at b=0 would vanish, contradicting H(b)!=0 in the tube.

This refutes only the proposed abstract replacement of P_a!=0 by chi!=0 or C-infinity boundary control. It does not satisfy the original quartic Q, coefficient-one physical incident field, actual D-wall representation or same-data pair. In Q_model the complete a leaf is contained in the zero surface. In the original Q its restriction to that leaf is a quartic with leading coefficient (1+t2^4+t3^4)/16>0, so contact has finite order at most four. That finite contact is the missing useful input, not an already proved extension theorem.

The coordinator notes 003 and 004 were read in full after freezing review_001. Their statements are exploratory; no external verdict is inherited. The same countertest and ramified-model diagnostics agree with the present calculation.

## 2. Exact joint ramified operator on the actual Q

Consider an actual endpoint with P_a=0 and P_b!=0. The implicit theorem writes Q as b=psi(a,s), with psi(a0,0)=0 and psi_a(a0,0)=0. Put a=a0+alpha+zeta, b=psi(a0+zeta,s), retain s, and define W(alpha,zeta,s)=U(a,b,s). This map is a genuine local coordinate only away from w=psi_a=0; its degeneracy is explicitly retained. Let v=psi_s and D=partial_zeta-partial_alpha. Then

partial_a(original)=partial_alpha,

partial_b(original)=D/w,

partial_s(original)=partial_s-(v/w)D.

On w!=0, multiply the pulled-back Helmholtz equation by w^3 to obtain the exact holomorphic-coefficient equation

4 w^2 W_{alpha D}+w^3 W_{ss}-2w^2 v W_{sD}+w v^2 W_{DD}

+(-w^2 v_s+2wv w_s-v^2 w_zeta)W_D+kappa^2 w^3 W=0.       (FC1)

Here psi and its derivatives are evaluated at (a0+zeta,s), and v_zeta=w_s. This identity follows by expanding (partial_s-(v/w)D)^2; the derivative of v/w supplies the displayed first-order term. It is not a field continuation at w=0.

For the toy psi=zeta^m, v=0, division by w^2 away from zero gives 4W_{alpha D}+m zeta^(m-1)(W_ss+kappa^2W)=0, the useful Goursat factor. For actual psi, v generally is not zero. The terms w v^2 W_DD and -v^2 w_zeta W_D do not have a common w^2 factor. Discarding them would change the actual PDE. This is the first exact failed implication in importing the one-variable ramification proof unchanged.

At P_a=0, P_s!=0 and P_b!=0, v=-P_s/P_b is nonzero already at the endpoint. At P_a=P_s=0, smoothness of Q forces P_b!=0, but v need not vanish identically in a neighborhood. If P_b=0 and P_s!=0, this b graph itself is unavailable; that case remains explicitly in the original problem.

## 3. The actual symmetric quartic discriminant is joint

For the coordinator's symmetric geometry use transverse coordinate s_s, and write

x=r+(a+b)/2, y=s-i(a-b)/(2sqrt(2)).

The exact original quartic is

P=f(x)+2f(y)+(6y^2+1)s_s^2+s_s^4/2-1.

At a symmetric aligned endpoint, P_a=0, P_s=0,

P_b=f'(x), P_aa=3(x^2-y^2), P_{s_s s_s}=12y^2+2, P_{a s_s}=0.

Whenever P_aa!=0, the local critical a branch has a fold critical value b=d(s_s), and implicit differentiation gives d'(0)=0 and d''(0)=-(12y^2+2)/f'(x). This computes the joint dependence without claiming the coefficient is uniformly nonzero in all inputs. The coordinator's rational certificate is not rerun here and is not used to assign any physical zero field. The general finite contact can have orders two, three or four; no generic fold assumption is added.

## 4. Symmetric root trace: useful identity and remaining estimate

If the actual Q-open zero component contains every root of a fixed local a cluster, define

ell_{b,s}(F)=(1/(2pi i m)) integral_{|a-a0|=A} F(a) P_a(a,b,s)/P(a,b,s) da.

The contour is fixed with P nonzero there; ell(1)=1, and ell(U)=0 under the stated all-root zero condition. All coefficients of ell are holomorphic jointly in b,s, even across internal root collisions. Writing JF(a)=integral_{a_ref}^a F(x) dx, the PDE and differentiated constraint give the exact evolution

U_b=-(1/4)J(U_ss+kappa^2U)+(1/4)ell[J(U_ss+kappa^2U)]-ell_b(U).       (FC2)

It avoids division by individual P_a but contains a finite feedback term with second s derivatives. A norm estimate treating J and ell as merely bounded operators loses the Volterra factorial and yields heat-type derivative growth. Therefore FC2 is not yet a convergent endpoint construction. The actual all-root Q-zero condition must also be proved rather than inferred from a single branch; no formal trace identity changes that obligation.

## 5. An exact finite-contact geometric calculation, not analytic propagation

At P_a=0, chi!=0 one has P_s!=0. In the complex bilinear metric da db+ds^2, a null geodesic of the smooth noncharacteristic Q beginning at Y0 with tangent partial_a solves

Z''=-[Hess P(Z',Z')/chi] grad P,

where grad P=(2P_b,2P_a,P_s). This analytic ODE preserves P=0 and the zero metric speed. At an order-two contact H=P_aa!=0,

s(zeta)=-(H/(2P_s))zeta^2+O(zeta^3),

b(zeta)=-(H^2/(3P_s^2))zeta^3+O(zeta^4),

a(zeta)=a0+zeta+O(zeta^2).

Indeed b''(0)=0, b'''(0)=-2H^2/P_s^2 and s''(0)=-H/P_s. Along a suitable fixed complex ray in zeta, Re b is positive of order |zeta|^3, while (Im s)^2 is O(|zeta|^4). Thus this intrinsic complex characteristic curve has points in the actual tube arbitrarily near Y0. This is a more specific finite-contact fact than a root count. It does not itself continue a field across Y0: an applicable analytic propagation theorem or a convergent full-dimensional construction still has to be paid. Higher contact and chi=0 are not covered by this displayed ODE calculation.

## First unpaid analytic step

Produce a convergent solution of the actual joint equation (FC1), with true field matching and descent, or control (FC2) with the actual branch compatibility and the required factorial bounds. The root polynomial's finite degree by itself does neither. All-M and original-Xi consequences remain exactly those recorded in SEED_ATLAS.md and CARRYING_CLASS_TRANSPORT.md.
