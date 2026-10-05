# Exact norm check for the simultaneous-rotation attempt

AUTHOR_RESEARCH, a standard tool reconstructed for a specific attempted outer DtN bound. Not a new physical state, inverse certificate, M3 or terminal result. It addresses the unproved norm identification in ROOT_ROTATED_DTN_ATTEMPT_001; it does not pay the conormal estimate.

Let Y_l0 be the real L2-normalized zonal spherical harmonic and let R_iH be a complex orthogonal rotation through imaginary angle iH about a transverse axis. Its analytic continuation is a homogeneous harmonic polynomial on the complex unit sphere. The complexified spherical addition formula, first an identity of polynomials for real rotations and then by analytic continuation, gives exactly

    integral_S2 |Y_l0(R_iH omega)|^2 dOmega = P_l(cosh(2H)).

Different degrees remain orthogonal under this continuation: both continued functions belong to their respective spherical-harmonic degree spaces on the real reference sphere. Hence for a finite zonal sum f=sum f_l Y_l0,

    ||f(R_iH .)||_H^s(S2)^2
      =sum_l [1+l(l+1)]^s P_l(cosh(2H)) |f_l|^2.

Here the H^s norm uses the exact sphere Laplacian weight; it is not the global physical exterior norm. Extension to infinite sums follows only when the displayed nonnegative series is finite.

An explicit bound follows from the elementary Legendre integral. Put a_H=(1-exp(-4H))/2. For H>0,

    P_l(cosh(2H))
      =exp(2Hl)/pi * integral_0^pi [1-a_H(1-cos theta)]^l dtheta.

On theta<=1/sqrt(l+1), Bernoulli's inequality gives the integrand >=1-a_H/2>=3/4. On the whole interval 1-cos theta>=2theta^2/pi^2 and (1-x)^l<=exp(-lx). Thus, uniformly for H>=Hmin>0,

    (3/(4pi)) exp(2Hl)/sqrt(l+1)
      <=P_l(cosh(2H))
      <=Cplus exp(2Hl)/sqrt(l+1),
    Cplus=max(1,sqrt(pi)/(2sqrt(a_Hmin))).

The l=0 case is included separately. The upper Gaussian comparison for l>=1 uses l+1<=2l. Also 3/4 <= [1+l(l+1)]/(l+1)^2 <=1. Consequently the rotated H^(1/2) norm is equivalent, with these explicit constants, to the zonal coefficient norm whose squared weight is exp(2Hl)(l+1)^(1/2), namely A_H^(1/4) in the currently used normalization. The rotated H^(-1/2) norm corresponds to A_H^(-3/4).

This computation is applicable only after verifying the exact normalization of the old A_H^p spaces and proving that the actual conormal family intertwines the rotated traces with the simultaneously rotated geometry. A bound at only one angle or for the ordinary unrotated density does not supply that intertwining. The rotated CFIE must solve its complete nonzonal reference problem, even when the unrotated physical solution is axisymmetric. No angular modes are deleted by the zonal norm identity.

The first still-unproved arrow is the actual C2 embedding/kernel or pulled-variational estimate for the simultaneous-rotation family, followed by its full conormal bound. This standard norm check is recorded as preparation, not primary mathematical novelty or terminal contribution. No numerical computation or external theorem is being treated as a new result.
