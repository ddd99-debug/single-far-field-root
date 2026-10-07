# A003 — source-adapted full response test

AUTHOR working derivation, not service acceptance, a new state, or a new-domain bound. This is a test of the actual endpoint remainder in lead/001, with complete source/control feedback. All incidences, fields and normals below are those of the ONE shared family. The user hostile check is retained: split q0/V traces are not separately zero. No damping or source powers are prescribed.

## 1. Concrete improvement being tested

At the exact spherical seed, the normalized endpoint remainder has a coefficient that can be estimated after removing the order-one real DtN principal part from its *actual* control response. The remaining quadratic terms contain an order-zero commutator with P3 and the complete imaginary outgoing DtN, plus the actual plane/control normal response. This is more specific than multiplying a generic geometry Hessian norm by ||q0||. It is not yet a usable bound on a larger family: the source-specific low pairing and actual changed-geometry dual defects must still be paid.

Let a0=e^(i chi)gamma(1+zeta P3), b0=e^(i chi)(alpha+beta zeta P3) denote physical seed normals; E0 is the complete sphere-to-sphere outgoing transfer. Let h,k be the exact first real inner/outer velocities of the old fixed-label free-control section, and d0=c_t(0,lambda). Their entire response is the old full high inverse followed by both low controls, outer recovery, weighted constant, both means and modulus. Set J=p+sum d0_j Q_j. The entire first field is

    W=-U0+Wtilde,
    Wtilde=U_A[J]-P_A[a0 h].

At BOTH seed walls Wtilde=-a0 h,-b0 k, respectively. Wtilde is not a zero-wall field and only Wtilde-J is outgoing.

The complete second wall equation from C112, applied only at this exact zero state, gives

    d_t(0,lambda)=-ell0 T,
    T=k partial_nB Wtilde-E0(h partial_nA Wtilde).             (1)

To check this: c''=2 d_t at0; the second shape acceleration is annihilated by ell0 L0. The curvature terms are themselves L0 of real squared-speed profiles and are also annihilated. The -U0 contribution is L0(h,k), hence annihilated. This does NOT drop a tangential term of a split field along an off-zero segment: it uses the full physical second variation of the complete zero field, with normal-graph accelerations. A different parametrization requires its full chart conversion, as C112 states.

## 2. The exact principal-part cancellation

For R=a,b let Lambda_R be the physical outward outgoing DtN on that sphere and

    Lambda_R=Lambda_R^re+i Lambda_R^im,
    mu_l(R)=Re[H_l'(R)/H_l(R)],
    nu_l(R)=Im[H_l'(R)/H_l(R)]=1/(R^2 |H_l(R)|^2).

The real and imaginary operators preserve real profiles. Define the entire incidence normal response

    N_R f=partial_r f-Lambda_R(f|R).

Exterior uniqueness on each own exterior gives

    partial_nA Wtilde=N_a J-Lambda_a(a0 h),
    partial_nB Wtilde=N_b J-Lambda_b(b0 k).                    (2)

No B-field is evaluated inside B. Its role in (2) is only its own normal response on B. For every real h,

    Lambda_R(a_i h)=a_i Lambda_R^re h
                   +[Lambda_R^re,a_i]h+i Lambda_R^im(a_i h). (3)

The first term, after multiplication by h and transfer if inner, lies in the real shape range. Therefore ell0 T=ell0 Tred, where

    Tred=k N_b J-E0(h N_a J)
      -k{[Lambda_b^re,b0]k+i Lambda_b^im(b0 k)}
      +E0[h{[Lambda_a^re,a0]h+i Lambda_a^im(a0 h)}].           (4)

Here [Lambda_a^re,a0]=e^(i chi)gamma zeta[Lambda_a^re,P3], and similarly the outer coefficient is e^(i chi)beta zeta. The complete imaginary DtN is retained; it is not replaced by zero, even though its high eigenvalues decay rapidly. Source J includes the actually required d0 controls. Neither the whole plane nor either control column is removed.

## 3. Explicit all-degree order-zero upper bound

For this estimate use the Legendre l1 norm |f|_tau=sum exp(tau l)|f_l|, for real tau>=0. On functions with this finite norm it is an algebra: the Legendre product coefficients are nonnegative, have total sum1, and their degrees are at most the sum of input degrees. Equivalently this product estimate can be checked from the exact Legendre linearization formula. The old seed velocities are entire, so every such finite width is available for this *coefficient calculation*, without assigning a larger nonlinear family domain.

Define exact finite constants

    B_R=sup_l |mu_l(R)+(l+1)/R|,
    D_R=3/R+2 B_R,
    V_R=sup_l nu_l(R),
    C_E=sup_l |E_l| qbar^(-l).

Their finiteness follows from the full radial series: the first difference is O(1/l); nu_l decays factorially; |E_l|<=6 qbar^(l+1) for l>=32. Finitely many low entries remain explicitly in the suprema. These are exact quantities, NOT computed numerical constants or new uniform margins.

Every nonzero P3 multiplication coefficient joins degrees with |l-m|<=3. Its column sum is1. Hence, WITHOUT a derivative of the input,

    |[Lambda_R^re,P3]h|_tau <= exp(3tau) D_R |h|_tau,
    |Lambda_R^im f|_tau <= V_R |f|_tau.                       (5)

For sigma>0 and H=sigma+log(1/qbar), put

    K_a=|gamma zeta| exp(3sigma)D_a+V_a |a0|_sigma,
    K_b=|beta zeta| exp(3H)D_b+V_b |b0|_H.

Equation (4), every tail included, gives the source-specific bound

    |Tred|_H <= |k|_H |N_b J|_H+C_E |h|_sigma |N_a J|_sigma
              +K_b |k|_H^2+C_E K_a |h|_sigma^2.             (6)

The old generic Hessian bound would pay an extra angular derivative for each Lambda_R(a_i h). Equation (6) cancels that real principal part before estimating the actual control response. It is only an upper-bound structure at the exact seed; the constants and velocities may still be large. It is not a sign bound for the boundary map.

The sources in (6) are explicit whole incidences, not arbitrary loads. If J=sum J_l j_l(r)P_l, then the exact Wronskian gives

    (N_R J)_l=-i J_l/(R^2 H_l(R)),
    J_l=(2l+1)i^l+sum_(j=1,2) d0_j Qcoef_j 1_(l=j),
    Qcoef_j=e^(i chi)gamma zeta/[alpha v Delta_j].            (7)

For l>=32, the all-degree tail obeys

    |(N_R p)_l| <= (2/R)(2l+1)R^l/(2l-1)!!, R=a,b.         (8)

Thus (6) can be evaluated from full seed response and a convergent factorial source tail; it does not require a generic X_L norm of q0. Both paid control amplitudes enter the finite source sum in (7), but they have not been treated as adjustable cancellation parameters.

## 4. Actual complete high-return estimate, and where it stops

Use the fixed Dstar normalization and actual T,L from C111; these are the FULL infinite seed high operator and both low rows. For the ACTUAL trace Tred set

    g=gamma^(-1) Im(Bsharp exp(-i chi)Tred),
    v_n=g_(n+3)/Dstar_n.

At the seed K_Q=-Id. Consequently (1) equals the complete compatibility vector

    d_t(0)_r=L_r T^(-1)v-g_r, r=1,2.                      (9)

Let psi_r be C111's actual finitely supported dual trial and e_r=L_r-psi_r T, including columns through40 and its exact zero tail beyond40. Then

    |d_t(0)_r| <= |psi_r v-g_r|+8 ||e_r||_1 ||v||_infty.    (10)

More sharply, for ANY genuine full-space trial z with residual eta=v-Tz,

    |d_t(0)_r| <= |L_r z-g_r+psi_r eta|
                         +8 ||e_r||_1 ||eta||_infty.       (11)

The factor8 is C111's old complete seed inverse bound, with both directions of the tail retained. Equations (10)-(11) target the response of (4) instead of the generic inverse norm times the full trace. They are not an evaluated small bound: C111 certified psi_r against its two PLANE columns, not the quadratic actual load in (4). The low products in Tred have full high-to-low Gaunt return. Treating its high input as finite because q0 has degrees0,3 would be false.

For a changed actual state S the correct row defect is

    e_r(S)=L_r(S)-psi_r T_S
          =e_r(seed)+Delta L_r-psi_r Delta T.               (12)

It is generally an INFINITE row. Its new tail cannot inherit the seed's support40. The control matrix also must be computed using BOTH actual complete Q_j high responses. C105 U1/U11 bound all these differences only in their WHOLE old complex/state neighborhood. They supply an old local result, not a newly paid region.

FIRST UNPROVED ARROW for this attempted improvement: an independently paid source-specific bound for the actual changed-state dual defect in (12), acting on the complete endpoint remainder and both Q columns, with nonlinear geometry/flux recovery on a region not already guaranteed by the whole old C105 domain. No such bound is presently established.

## 5. Source and scope boundaries

Used sources: complete C095 infinite inverse and certificate; C095 analytic foundations through the actual full iteration; C105 Parts I-V,VII and IX.3; full C111 proof/statement with its old finite numeric premises explicitly reused; C112 off-zero PDE and C110 center repair; lead001 endpoint comparison. The finite-dual principle is OLD C111, and principal-symbol cancellation is not claimed globally novel. The particular actual load (4) and bound (6) are this role's source-specific test, not a new attained state.

True weighted constant: ell0 is used only for the physical source/shape-compatible class of the complete second equation. Green's differentiated actual flux supplies the constant; no arbitrary complex-trace inverse is assumed. Both means/modulus are restored by the old Laurent solve. Recentring uses the actual barycenter and synchronized complete field/source once. No off-zero split-source tangential, normal, area or chart term has been deleted.

Reproduce (1) using C112's physical second derivative and c''(0)=2d_t(0); derive (2) by each full exterior Dirichlet solve; expand (3); remove only real shape-range terms; use the exact finite P3 bandwidth and the radial Wronskian for (5)-(8); then substitute the actual load into C111's complete dual identity. No numerical scattering, new parameter scan, optimization, or service request occurs.
