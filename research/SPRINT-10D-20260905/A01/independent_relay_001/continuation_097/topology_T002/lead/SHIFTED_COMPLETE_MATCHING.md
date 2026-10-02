# Full original-plane matching consequence of the shifted edge obstruction

This document states the exact global consequence conditional on completion of the shifted-curvature theorem. The finite interior Cauchy relations below include every Dirichlet kernel. They are not assumed graphs, and no solution is chosen by an interior inverse.

Use the shifted reflected materials, including arbitrary allowed smooth real controls eta away from the exposed circle, and choose R0=3a. The radius bounds put every material strictly inside this sphere. The entire artificial sphere is fluid, so its trace space is X=H^(1/2)(Sigma_R0); there is no material-cut aperture or indicator cutoff here. Set Omega_j=B_R0 minus closure(D_j) and

    V_j={v in H^1(Omega_j): trace(v)=0 on the ENTIRE Gamma_j}.

Define the complete Cauchy relation C_j as all (g,t) in X times H^(-1/2)(Sigma_R0) for which some v in V_j solves Helmholtz weakly in Omega_j, has trace g on Sigma_R0, and has weak outward radial conormal t there. Green's formula defines t independently of an H^1 lifting. Every physical material wall is zero in V_j. A nonzero interior Dirichlet mode with zero g is retained as its pair (0,t); no hidden zero-trace mode is discarded.

Let Lambda_out be the complete outgoing exterior-sphere DtN, with spherical harmonic multipliers

    lambda_l=k*h_l^(1)'(kR0)/h_l^(1)(kR0), for every l,m.

The positive-real Hankel denominator is nonzero by the j_l/y_l Wronskian. Its outgoing trace solution is unique. For the same original p, put b_p=(partial_r-Lambda_out)p. In orthonormal S^2 harmonics,

    (b_p)_lm=-4pi*i^(l+1)*conjugate(Y_lm(d))
                      /[k*R0^2*h_l^(1)(kR0)].

This follows from the full plane expansion and j_l h_l' - j_l' h_l=i/(kR0)^2. In particular the total field is not given homogeneous outgoing data. The exact same-data matching set is

    M={ (g,v_plus,v_minus):
         (g,Lambda_out*g+b_p) belongs to BOTH C_plus and C_minus,
         v_plus,v_minus realize those complete relation elements }.

To prove the equivalence, given an element of M solve the outgoing exterior-sphere problem for s with trace g-p, and set U=p+s outside the sphere. Its radial derivative is Lambda_out*g+b_p. This equals each interior conormal. Equal H^(1/2) values glue the H^1 fields across the sphere; equality of the weak conormals cancels the interface distribution in Green's formula. Thus each glued field solves the actual whole exterior Helmholtz problem, vanishes on all of its own material walls, and has original incident plane p with an outgoing remainder. Exterior Dirichlet uniqueness identifies it with the actual U_j. The shared exterior field gives equal full complex farfields. Conversely equal actual farfields give identical fields beyond the sphere by full Rellich and therefore produce an element of M by restriction. No field has been evaluated in its opponent's solid.

At an interior resonance the same proof still applies because it uses the full relation, not a DtN defined by inverting a Dirichlet problem. If two realizing interior fields had the same g and t, their difference would glue to zero outside the sphere and solve Helmholtz weakly, so interior unique continuation would make it zero. This checks why a hidden mode cannot evade the physical gluing condition without deleting it in advance.

The shifted-curvature theorem, once its complete proof is established, makes M EMPTY for every finite a>0, tau in[1/40,1/20], and every stated eta, for the original fixed k,d,p. This is an exact full-response obstruction for a named no-shared-wall SC family, including all spectral retuning in a and all permitted remote real geometry changes. Bare derivation of C_j would only be preparation; emptiness follows from the nonautomatic all-leading-order periodic curvature energy contradiction.

This conclusion does not prove uniqueness for arbitrary CB or SC pairs, does not show any noncoercive edge condition sufficient, and does not construct a nested matched seed. The original full targets remain unresolved.
