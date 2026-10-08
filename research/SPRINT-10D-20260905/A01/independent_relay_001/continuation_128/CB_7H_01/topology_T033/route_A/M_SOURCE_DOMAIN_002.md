# Actual-source regularization test: a singular annihilator and its smooth approximants

AUTHOR_RESEARCH calibration for the new source-domain question. This is not a nonzero L2 kernel element, a new obstacle pair, or a carrying terminal theorem. Its method is the old complete time-reversal/reciprocity identity plus ordinary Poisson regularization; no novelty is asserted.

Fix one actual legal smooth D and the original U=p+s, with s=exp(ikr)F_D/(4pi r)+O(r^-2). Define H_g(x)=integral_S2 g(theta)exp(-ik theta.x)dtheta and V_g=H_g+P_D[-H_g|wall], N_Dg=partial_nu V_g. The notation extends to a delta distribution only for the following mathematical identity, not as an allowed L2 source or a changed physical incident.

Stationary phase for a smooth g gives

    H_g(r omega)=(2pi/(ik r))[exp(ikr)g(-omega)-exp(-ikr)g(omega)]+O(r^-2).

Thus the incoming coefficient of conjugate(s) is reproduced by H_(-2ic conjugate(F_D)), c=k/(16pi²). The incident plane of conjugate(U) is exp(-ik d.x)=H_(delta_d). Full exterior uniqueness, after cancelling incoming and plane terms, yields

    V_(delta_d-2ic conjugate(F_D))=conjugate(U),
    N_D(i delta_d+2c conjugate(F_D))=i conjugate(q).          (1)

All whole-wall zero conditions are included in V. The residual after matching the incoming expansion is an outgoing Helmholtz field; a full spherical expansion outside a sphere and outgoing uniqueness justify the identification, not an extension into material. Equation (1) includes a plane atom, so it does NOT contradict possible injectivity on L2.

Now take the genuine smooth positive Poisson density on S2

    eta_s(theta)=(1-s²)/(4pi(1-2s d.theta+s²)^(3/2)), 0<s<1,
    g_s=i eta_s+2c conjugate(F_D).

Every g_s is smooth and L2, and V_(g_s) is an actual complete zero-wall response. The entire harmonic expansion of eta_s is retained. Its exact mass and first moment are1 and s d; its squared L2 norm is

    ||eta_s||²=(1+s²)/(4pi(1-s²)²).

These follow from the Poisson harmonic coefficients s^l Y_lm(d) and the addition theorem, summing every l. Also integral |theta-d|² eta_s=2(1-s). Taylor expansion of the incident plane and any fixed spatial derivative in theta on a fixed compact physical set therefore gives

    ||H_(eta_s)-exp(-ik d.x)||_(C^r(compact))<=C_r(1-s).

Use the SAME fixed actual exterior forward map and boundary regularity, with all its source/normal/surface factors, to conclude for every fixed finite r

    ||N_D g_s-i conjugate(q)||_(C^r(wall))<=C_(D,k,r)(1-s),
    ||Re(q N_D g_s)||_(C^r(wall))<=C_(D,k,r)(1-s).          (2)

The physical normal q is not identically zero by the plane-at-infinity/Cauchy argument. Hence N_Dg_s tends to a NONZERO normal, while ||g_s||_L2 diverges like(1-s)^(-1). This is an actual source sequence for every fixed D, not a freely assigned boundary density. It rules out a uniform estimate controlling the full normal response by this real product alone, even for smooth incident densities. After normalizing g_s to unit L2 norm, both responses tend to zero at different rates; no compactness contradiction follows.

The exact limit source in (1) is outside L2. Consequently (2) does NOT settle whether an individual NONZERO smooth L2 g can have Re(q N_Dg)=0 exactly. Nor is g_s asserted to equal the actual two-obstacle residual-generated density. Those are the still-required global range and physical-residual constraints. No sign failure of an arbitrary source is promoted to a bad actual two-field example.

This test clarifies the alternative: the plane-versus-L2 distinction can exclude a constant phase ratio exactly, but cannot by itself supply the strong coercivity needed for a quantitative real-wall solve. A new exact kernel theorem or an actual physical counterexample must use more than this source-type observation.
