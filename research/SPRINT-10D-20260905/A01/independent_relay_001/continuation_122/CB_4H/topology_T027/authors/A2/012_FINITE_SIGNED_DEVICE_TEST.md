# A2 bounded finite-response test: enlarge radius while reducing corrugation

Continuing the same author context after 011. This is an actual finite device test, with its response equation and unresolved estimate, not a new geometry or terminal theorem.

## One concrete lawful finite signed change

Keep k>0, L=4/k, z0=tau=0, p=exp(ikz) and Sigma=partial B_(10/k). Take

    q0=(a0,b0)=(1/k,4/(3k)),
    q1=(a1,b1)=(2/k,2/(3k)).                             (F1)

The radius increases by 1/k and the corrugation decreases by 2/(3k). This is outside an unspecified infinitesimal neighborhood; neither a near-root nor an inverse estimate is assumed. The interpolation

    a(t)=(1+t)/k,    b(t)=(4-2t)/(3k),    0<=t<=1

is an actual family of the SAME whole materials. At each phi the disk-center displacement between two times is at most 2|t'-t|/(3k), while the radius increase is |t'-t|/k. Thus D_t is strictly nested in D_t' for t<t', with positive disk gap at least |t'-t|/(3k). Its true normal speed is

    v_n(t,chi,phi)=[1-(2/3)sin chi cos(3phi)]/(k N_t)>0.

Both controls are real; the negative corrugation increment is retained. The full torus topology and complete own exteriors are unchanged. The endpoint pair has no shared wall and its comparison shell is not replaced by a concentric spectral surrogate. The exact variable outer graph and mixed operator are those in 001 with delta=-2 cos(3phi)/(3k). All objects fit strictly inside the fixed sphere of radius 10/k.

## A finite genuine diffeomorphism, not a linearized normal graph

A compactly supported real flow gives an exact map Psi:G_q0 -> G_q1, identity near Sigma, as follows.

First use the base toroidal radius r^2=(rho-L)^2+(z-b0 cos(3phi))^2. Choose a smooth cutoff equal to one for r<=2/k and zero for r>=3/k, and flow the vector field

    V_R=chi_R(r)[(rho-L)e_r+(z-b0 cos(3phi))e_z]

for time log 2. At fixed phi this obeys dr/dt=chi_R(r)r. Every r<=1/k becomes exactly 2r, so the whole material becomes D(2/k,b0). The vector field is smooth at the centerline because it is a smooth radial cutoff times the meridian vector; it has support away from rho=0. Its support lies in rho<7/k, |z|<13/(3k), hence inside B_(10/k). The compact smooth flow is a global real diffeomorphism with positive Jacobian.

Second choose h(rho,phi,z)=chi_rho(rho)chi_z(z)cos(3phi), with chi_rho=1 on [2/k,6/k], zero outside (1/k,7/k), and chi_z=1 for |z|<=4/k, zero for |z|>=5/k. Flow V_H=h e_z for time beta=-2/(3k). On the entire expanded material and its boundary trajectories this is exactly the vertical shift beta cos(3phi), since those trajectories stay in the cutoff-one region. It therefore maps the whole material to D(2/k,2/(3k)). Its support is inside rho<7/k, |z|<5/k, also strictly inside B_(10/k).

Let Psi be the composition of these two finite flows. It maps each actual fluid to the corresponding actual fluid; every evaluation below is a pullback along that map. J=det DPsi>0 and C=J DPsi^-1 DPsi^-T are the ACTUAL finite coefficients, with their full Jacobian/mass. No small-deformation expansion or unproved numerical inverse is used. The arbitrary smooth cutoff choices affect only this coordinate representation, not either physical endpoint or its response.

## Exact same-plane cancellation in a gauged pullback

Put chi(x)=e3 dot(Psi(x)-x), M=exp(ik chi), and

    W(x)=M(x)^-1 U_q1(Psi(x)),   x in G_q0.

Because p(Psi(x))=M(x)p(x), this satisfies W=p+M^-1 s_q1 composed with Psi. The factor M is a mathematical gauge, NOT a phase control or an added physical incident source. It equals one near Sigma and outside the compact flow support. W vanishes on the ENTIRE base wall; its scattered remainder has the original outgoing condition at infinity.

On the fixed truncated base fluid let X=H1 functions with zero inner-wall trace. The exact gauged form is

    <B_Psi u,v>=integral [ C(grad u+ik grad chi u)
                            dot(grad conj(v)-ik grad chi conj(v))
                          -k^2 J u conj(v)]
                    -<Lambda_out TrSigma u,TrSigma v>.   (F2)

It keeps all angular DtN multipliers. Its total-field load is the SAME nonzero ell_p=<(dr-Lambda_out)p,TrSigma v>. The ordinary ungauged base operator is B_0. Physical forward well-posedness and this exact finite coordinate/gauge equivalence give a fixed-geometry inverse for B_Psi; this is not a shape inverse or a quantitative bound.

For test v with zero inner trace, the physical plane solves both forms with the same outer load:

    B_Psi p=ell_p=B_0 p.                                (F3)

The forms here act on all H1 trial functions for this identity; p and s_q0 individually need not have zero inner trace. Thus, writing s0=U_q0-p and w=W-U_q0 in X, the COMPLETE finite outgoing response difference is

    w=B_Psi^-1 (B_0-B_Psi) s0,
    TrSigma(U_q1-U_q0)=TrSigma w.                       (F4)

The carrier p cancels EXACTLY from the coefficient-difference source. This is a real same-source correlation for this finite change, not a choice of a new density. It improves the bookkeeping over treating the transported plane as arbitrary bulk forcing. It does not by itself show that the remaining source is small: s0=-p on the old whole wall, so |s0|=1 there.

## An explicit nonrigid source calculation in the corrugation collar

The second flow is the exact shear Psi_beta(x)=x+beta h(x)e_z in the cutoff-one wall collar, where h=cos(3phi), h_z=0. Let

    P=partial_z-ik,
    T0=(ik-partial_z)U_old=-P s_old.

Here U_old is the ACTUAL field for D(2/k,b0), after the radius step, not the initial field held fixed through both changes. T0 is its actual axial-translation derivative, an outgoing field with complete far field ik(1-mu) f_old. For the gauged shear, the transformed physical derivatives are

    Q_i=partial_i-beta (partial_i h)P,  i=x,y;
    Q_z=partial_z.

Consequently the EXACT local transformed Helmholtz operator, with no discarded beta^2 term, is

    L_beta=L_0-beta[2 grad_perp h dot grad_perp+Delta_perp h]P
                    +beta^2|grad_perp h|^2 P^2.

Since h=cos(3phi), this becomes

    L_beta=L_0+(beta/rho^2)[6 sin(3phi) partial_phi+9 cos(3phi)]P
                    +(9 beta^2 sin^2(3phi)/rho^2)P^2.    (F5)

For w_beta=M^-1 U_new composed with Psi_beta-U_old, the local forcing is therefore

    L_beta w_beta=(beta/rho^2)[6 sin(3phi) partial_phi+9 cos(3phi)]T0
                  +(9 beta^2 sin^2(3phi)/rho^2)P T0.     (F6)

Thus corrugation compensation acts on the TRUE translation-response field and its derivative; it is not driven by independent adjustable phases. The linear term mixes every m in 3Z with m+/-3, while the quadratic term retains m and m+/-6, with ALL polar orders. The full cutoff transition source is still present in (F2)-(F4); (F5)-(F6) are an explicit collar calculation, not a claim that its local polynomial is the entire global operator.

## Where the useful estimate fails

Equations (F3)-(F6) establish the correlation but do not sign or bound the endpoint residual in a useful way. The full forcing depends on the actual scattered field for each finite stage and its near-wall derivatives. Its radiation factor ik(1-mu) controls the far field of T0, but gives no licensed bound on its near-wall gradient or on the current inverse B_Psi^-1. On the wall, T0=-nu_z partial_nu U_old; it is not uniformly negligible and has not been replaced by freely chosen data. The exact beta^2 term and the radius-step metric/mass terms cannot be discarded at the finite increments in (F1).

In particular the positive normal velocity along the lawful nested path does NOT supply a sign for the complex full-response pairing. Integrating its derivative would require the ACTUAL fields U_t and correlations at every t; positivity of v_n alone is not an optical monotonicity theorem. The usual bound ||w||<=||B_Psi^-1|| ||(B_0-B_Psi)s0|| is an unevaluated forward bound, not a contraction or a protected finite gain. No response value, residual, spectral root or near-root has been fabricated.

The first unpaid arrow for this explicit endpoint test is a full actual-source estimate on TrSigma B_Psi^-1(B_0-B_Psi)s0 strong enough to establish a finite matching gain or a nonzero complete response separation. It must retain the collar and cutoff contributions, all tails, the true inverse and the actual changed geometry. This remains open after the present analytic test.
