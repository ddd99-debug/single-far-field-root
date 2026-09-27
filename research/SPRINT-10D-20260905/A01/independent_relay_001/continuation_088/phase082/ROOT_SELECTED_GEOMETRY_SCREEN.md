# Targeted screen of the actual R5 radial-offset geometry

ROOT AUTHOR RESEARCH / OLD-TOOL APPLICATION, pending independent check. This is not a new world-level theorem or the main C088 result. It corrects the interpretation of the concrete numerical baseline. Please compare the earlier known thin-layer exclusions rather than count this as a new foundation.

The exact R5 baseline is D1={0<=r<R(theta)} and D2={0<=r<R(theta)+pi} at dimensionless k=1, with nonconstant positive smooth R and range width at most49/8-31/8=9/4<pi. Thus its shell Omega has a common full spherical radial band (max R,min R+pi).

For any Dirichlet Helmholtz eigenfunction v in H1_0(Omega) at eigenvalue1, put w(r,theta)=r*v(r,theta). Along each ray w is zero at R(theta),R(theta)+pi. Integration by parts, with those endpoints zero, gives

 integral_R^(R+pi) r^2*|partial_r v|^2 dr
     = integral_R^(R+pi) |partial_r w|^2 dr
    >= integral_R^(R+pi) |w|^2 dr,

by the exact 1D interval Dirichlet Poincare inequality. This applies first to smooth compactly supported functions and then by H1_0 density/Fubini. Integrating over theta and adding the nonnegative angular energy yields

 integral_Omega |grad v|^2 >= integral_Omega |v|^2.

If Lv=0 and v has complete zero wall values, equality must hold, so the angular gradient of v vanishes and equality holds in the ray Poincare inequality. Therefore

 w(r,theta)=C(theta)*sin(r-R(theta))

on almost every ray, and v is independent of theta on the common full spherical band. If nonzero, equality of these radial sine functions on that band makes their sine/cosine coefficient pair the same for every theta. Hence R(theta) must be constant modulo pi. Continuity and connectedness of S2 force R constant. This contradicts the actual nonconstant polynomial R in R5. If the common-band function is zero, its two radial sine coefficients vanish, forcing C=0 on every ray. Thus there is no nonzero Dirichlet eigenfunction at1; equivalently lambda1(Omega)>1 by compactness and attainment of the first eigenvalue.

Scaling gives the original fixed-k version with ray width pi/k and no eigenvalue k^2. For two strictly nested original obstacles, equal full far fields for the same unit plane would make the genuine U_D1 restriction a nonzero member of this shell eigenspace: it is zero on both complete walls, and nonzero by exterior continuation/nonoutgoing plane. That is impossible for the exact R5 baseline. Hence its actual full far-field difference is NONZERO, qualitatively, independently of the failed numerical error certificate.

This does NOT give its numerical norm, validate the numerical solver, or rule out all deformations leaving the radial thickness condition. Starting from an excluded pair is not forbidden, but the displayed baseline is not an unexcluded near-root or a newly credible endpoint. The proposed outer-graph controls could leave this class when they increase ray width; no such nonlinear control step was actually run or certified. Keep those distinctions in R5 RESULT and the final contribution table.

No field has been evaluated inside the other material: the field restriction is only to the actual shell fluid of the smaller obstacle under the hypothetical equality. All boundaries are retained. The relevant first eigenvalue/nonresonance is that of the shell, not of the full material D2.
