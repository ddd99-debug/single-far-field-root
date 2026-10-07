# Incoming-mixture flux calibration, reconstructed from the attached formulas

Status: STANDARD_INTERFACE_CALIBRATION / NOT_NEW. The separately named web calibration document was not supplied. This note independently checks the formulas actually printed in the user-transferred task; it is not a recovered original and not a physical counterexample.

Let U+=p+s+ be the actual sound-soft field of a centered ball, p=exp(ik d.x). The antipodal domain symmetry makes U-(x)=conjugate(U+(-x)) lawful at every evaluation point of that same exterior. Its plane term is still p. Its scattered term is incoming. If s+ has outgoing coefficient f(omega), then s- has incoming coefficient conjugate(f(-omega)). Both total fields vanish on the entire ball wall.

For real epsilon>0, Uepsilon=(1+epsilon)U+-epsilon U- has coefficient-one p, the same entire zero wall and both outgoing and incoming scatter. For every fixed finite real polynomial P set D=P(-i grad/k)-P(d). Dp=0. The outgoing leading amplitude of DUepsilon is (1+epsilon)[P(omega)-P(d)] f(omega); the incoming amplitude is -epsilon[P(-omega)-P(d)] conjugate(f(-omega)). Polynomial differentiation preserves the outgoing/incoming expansion and its differentiated finite-order remainders for the actual smooth ball solution.

For any leading outgoing/incoming pair a exp(ikr)/r+b exp(-ikr)/r, the imaginary radial flux integrated on a large sphere is k integral(|a|²-|b|²)+o(1). The oscillatory cross terms have real radial current contribution and hence vanish from this imaginary part; they are not dropped by an averaging assumption. Changing omega to -omega in the incoming diagonal term gives exactly

    lim Im integral_{|x|=R} conjugate(DUepsilon) partial_r(DUepsilon)
      =k(1+2epsilon) integral_{S²}|P(omega)-P(d)|² |f(omega)|² >=0.

The Helmholtz Green identity transports this to the material wall flux, with its stated material-outward normal. Therefore even simultaneous passage of these finite-polynomial necessary positivity tests does not identify outgoing scattering. No second wall is supplied, no field is read through material, no auxiliary state is upgraded to the fixed-p physical problem, and no C120 necessary-test exclusion is invalidated.

All-moment Cauchy identification must still be checked. There is no theorem here about all positive flux tests giving a uniformly bounded inverse, geometry realization, an outgoing original-plane state or either CB/SC endpoint.
