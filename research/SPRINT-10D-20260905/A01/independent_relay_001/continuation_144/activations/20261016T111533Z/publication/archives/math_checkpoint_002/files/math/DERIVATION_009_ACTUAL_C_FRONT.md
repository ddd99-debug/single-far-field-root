# A computed specified-cut correction coefficient at an actual source front

AUTHOR_RESEARCH. This calculation concentrates on the correction left unpaid by the attempted successor splice. It does not construct that successor. The front described below is a front of the SPECIFIED CUT and its compensating correction, not a claimed singularity of the actual continued field.

## 1. Actual data and the precise local scope

Use orthogonal real coordinates (X,a) as in005. Fix E=D or K, with its actual zero extension V_E, actual total normal derivative q_E, and full sharp conjugated real data. No illumination is changed. The specified wave cut is

    W_E=C(t)V_E+i S(t) partial_a V_E.

Suppose a_0 is a regular height of Gamma_E near v=(V,a_0). Let nu=(nu_X,nu_a) be the material-to-fluid unit normal, m=|nu_X|>0, and n=nu_X/m. Parameterize the local plane section by arc length l with

    V(l)=V+l tau+(k_c/2) l^2 n+O(l^3).

Here k_c is SIGNED: its curvature vector component is measured along the displayed outward n. Fix d>0, X_0=V+d n, and assume v is the unique closest point of the entire section Gamma_E intersect {a=a_0} to X_0. Assume also

    c=1-d k_c>0.                                      (F1)

These are explicit local nonfocal/front hypotheses. They are NOT added to T_QN, and a degenerate first contact or a zero actual q_E(v) is not discarded. The formula below is conditional on (F1); it is not a claim that every post005 contact has this type.

Let d(X,a) denote the smooth distance branch to that section near this nonfocal footpoint and put tau_f=t-d(X,a). A full actual holomorphic germ U, if already paid on this neighborhood, has correction H_E=U-W_E. On an unpaid neighborhood the formula below specifies a NECESSARY coefficient of any such correction; it does not supply U there.

## 2. The source curtain has a nonzero jump coefficient

The actual coarea density in006 is q_E/|grad_GammaE a|=q_E/m. Near the front, writing epsilon=t-d at fixed X_0,a_0,

    t^2-|X_0-V(l)|^2=2d epsilon-c l^2+O(epsilon^2+l^3).

Since K_kappa=cosh(kappa sqrt(t^2-rho^2))/(2 pi sqrt(t^2-rho^2)) inside its full causal disk, the elementary rescaling l=sqrt(2d epsilon/c) z yields

    S(t)(q_E delta_GammaE)
       = q_E(v)/(2 m sqrt(c)) 1_{epsilon>0}+o(1)        (F2)

for the newly entering local source contribution. The prefront contribution is zero under the unique-closest-point hypothesis; any separately smooth background is retained. Indeed the leading integral is (q_E/(2 pi m)) integral dl/sqrt(2d epsilon-c l^2), whose value is q_E/(2m sqrt(c)). The mass factor is 1+O(epsilon) and does not change this leading coefficient.

Thus the signed source in D_c H_E=-S(t)(q_E delta_GammaE) has a computed jump, not a freely chosen amplitude or an abstract period. If q_E(v) is nonzero, the jump is nonzero. When q_E(v)=0 this leading coefficient vanishes and higher actual jets would have to be computed; no nonvanishing is inferred then.

## 3. BOTH initial traces give the correction itself

It is useful to compute the ramp coefficient rather than infer it only formally from (F2). In the section use depth p>=0 into the material from its local curved boundary. The actual zero boundary and normal trace give, to the required leading order, an exterior smooth jet u=q_E m r+O(r^2), and partial_a u=q_E nu_a+O(r), where r is outward signed section distance.

For this local calculation subtract a smooth extension of these actual finite jets, with a cutoff. This is only a way to isolate the nonsmooth part of the SAME initial data. It is not an independently prescribed solution or density. Relative to that smooth part, the two actual Cauchy data have leading interior deficits

    F_def=q_E m p 1_material,
    G_def=-q_E nu_a 1_material.                        (F3)

On the small entering disk cap, the leading squared kernel argument is

    2d epsilon-c l^2-2d p,
    0<=p<=epsilon-c l^2/(2d).

Direct integration with the COMPLETE disk kernel gives

    S(t)1_material=epsilon_+/(2 sqrt(c))+o(|epsilon|),
    S(t)(p 1_material)=epsilon_+^2/(4 sqrt(c))+o(epsilon^2).

The scaled cap integrals are smooth in the small parameter to the required order after extracting these powers; the C-infinity actual boundary jets justify differentiating the second expression once. In particular the moving rim contribution is included in C(t)=partial_t S(t). Differentiating the pointwise singular kernel without its moving cap would give the wrong result.

Consequently

    W_E=W_sm + q_E(v)(m-i nu_a)/(2 sqrt(c)) tau_f,+
                         + a remainder with zero first-derivative jump. (F4)

Here W_sm collects the smooth full initial contribution, including all original plane and outgoing data. It has not been set to zero. Whenever U is holomorphic on the full neighborhood, its correction necessarily has

    H_E=H_sm + h_E tau_f,+ + remainder,
    h_E=-q_E(v)(m-i nu_a)/(2 sqrt(c)).                  (F5)

This is the actual weak-front coefficient of H_E=U-W_E for the SPECIFIED CUT. It is not an estimate for its smooth part H_sm and is not a classification of terms in an arbitrary moving-chain representation. The exact position and all source germs on any compensating caps remain separate obligations.

As an independent sign check, d_a=nu_a/m and hence

    D_c tau_f=1+i nu_a/m,
    h_E D_c tau_f=-q_E(v)/(2m sqrt(c)),                 (F6)

which agrees with006 and (F2), since m^2+nu_a^2=1.

## 4. Full sharp and the local two-phase cost

The full sharp is taken on the real field before Wick continuation. Its initial density is overline(q_E), while its imaginary-time derivative is still i partial_a overline(V_E). Therefore its coefficient is

    h_E^sharp=-overline(q_E(v))(m-i nu_a)/(2 sqrt(c)),
    |h_E h_E^sharp|=|q_E(v)|^2/(4c).                  (F7)

In particular h_E^sharp is generally NOT the complex conjugate of h_E at this complex target. The geometric factor in their product is retained; the displayed absolute product is positive exactly when the actual q_E(v) is nonzero.

A fixed paid holomorphic J-period sum cannot carry this first-derivative jump. Thus at every front satisfying the stated hypotheses with q_E(v)!=0, such a sum cannot cancel the specified-cut defect (F5). This identifies an actual term which a proposed zero-correction reset would omit. It does NOT classify arbitrary moving source chains or source-germ-label jumps as kernel-C contributions. Kernel-root labels and source-germ continuation labels remain separate. Nor does it make the continued U singular: U and its correction cancel the cut's ramp.

## 5. Two-wall use and the exact remaining missing term

For the same actual pair, apply this calculation separately to its actual q_D and q_K. Their differences reproduce the compact-shell front law; no second source is loaded. If a D front is nonfocal and a K contribution is smooth at the same local point, (F5) determines the D correction's newly entering coefficient. If fronts coincide, their actual signed coefficients must both be kept; they are not equated merely by equality of far fields.

The smooth/common part after the two fronts have passed is NOT determined by their jump coefficients alone. In the notation of003/005, R fixes H_D-H_K, while (F5) fixes local compulsory ramps. Neither calculation bounds the common H_D=H_K on a distant source-free cut region. This is the exact first open arrow of the present attempted constraint: the actual local ramp/curtain data -> the complete common correction, with its original-plane and cap contributions and its continuation label.

No independent reflection coefficient, arbitrary homogeneous wave, positivity of an unknown whole period, or new wall germ is substituted for that missing information. The identities in006 are automatic for U-W; (F2)-(F7) extract a new local coefficient from the actual density but still do not close the successor problem. This file is a research checkpoint, not a main exclusion or a review request.

## Reproduction and dependencies

The actual005 zero-extension conventions, the complete003/005 wave kernel,006's signed Cauchy-Riemann defect, and elementary smooth normal-coordinate/Taylor calculations are the only dependencies. One can reproduce the two cap integrals by integrating p first, then l: the needed integrals are integral dl sqrt(A-c l^2)=pi A/(2 sqrt(c)) and integral dl (A-c l^2)^(3/2)=3 pi A^2/(8 sqrt(c)). No numerical parameter search or external theorem is used.
