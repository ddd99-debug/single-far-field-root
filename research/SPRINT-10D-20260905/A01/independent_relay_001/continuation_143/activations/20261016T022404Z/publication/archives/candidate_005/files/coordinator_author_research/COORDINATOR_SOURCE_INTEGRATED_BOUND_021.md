# Source-integrated bound at the actual first incidence
AUTHOR_RESEARCH coordinator note021. Candidate estimate requiring author verification, not acceptance.

A pointwise kernel-gap lower bound along journal018(A13) may indeed be arbitrarily bad for a smooth flat source graph. It does not follow that the actual INTEGRATED single layer has the same bad growth. At y*=R+iI, |I|=b>0 and every real incident source v has (v-R).I=0 and |v-R|=b. Write w=v-y*=A-iI. For a REAL unit normal nu to Gamma_D,
  |w|^2=2b^2, |w.nu|^2=(A.nu)^2+(I.nu)^2<=b^2,
so the squared Hermitian norm of the complex tangent projection is >=b^2. In an orthonormal real tangent pair, some direction T obeys |2w.T|>=sqrt(2)b. Thus dq in a real SOURCE direction never vanishes at a first incident point, even when the real rank is only1 or the contact is flat/multiple.

Take finitely many ordinary smooth real source charts (s,t) covering the compact incidence set. On each choose a fixed complex unit beta with Re[beta partial_s q(y*,v)]>0. Shrink patch/target ball so this real derivative is >=c>0 uniformly. Bounds use actual chart Jacobians and actual smooth gamma_D (finite by fixed-geometry elliptic regularity). Change variables xi=Re[beta q(y,v)], keeping t. Since |q|>=|xi|, for every 0<p<2,
  integral_patch |q(y,v)|^(-p/2) dS_v <= (Jmax/c) L_t integral_-Q^Q |xi|^(-p/2) dxi
  = (Jmax/c) L_t * 2 Q^(1-p/2)/(1-p/2).
Use a finite cover plus the positive source gap on its compact complement. Choose any 1<p<2. With the uniform finite exp(kappa sqrt(|q|)) factor and ||gamma_D||_infty, this bounds the ACTUAL original-real-source single layer uniformly for every target in the local source-free domain, for either square-root sign. It does not require a polynomial pointwise gap. All original sources are retained; local charts only partition an estimate, not invent holomorphic localized densities.

The same estimate proves uniform integrability. At first contact q(y*,v) is never negative real, and its zero set is contained in the real incidence circle, hence has surface-area measure0 on a smooth embedded surface. For the original principal pre-contact branch, pointwise a.e. convergence plus uniform integrability therefore gives a finite actual limiting field at y*. Along the zero-wall approach that limit is0. Apply independently to the full sharp using conjugate gamma and opposite outgoing sign.

Scope cautions: this is an amplitude estimate and continuous limit for the SAME incoming germ. It does NOT yet give a holomorphic transverse extension, normal derivative bound, finite-order quotient, a whole one-sided KG solution, post-contact analytic zero trace, or absence of source-cycle jumps. A pointwise principal-root integral after crossing may create distributional cut terms; do not label it the same PDE continuation without proof. The benefit is paying actual growth at contact for a potential boundary-value construction, rather than importing an unknown analytic continuation norm.
Actual save time: 2026-10-16T04:57:21.8757128Z

