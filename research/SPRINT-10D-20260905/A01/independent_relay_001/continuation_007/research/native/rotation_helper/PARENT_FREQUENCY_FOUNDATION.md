# lemma lem:physical-analyticity

## statement
For an admissible D and fixed real unit d, the physical solution U_D(x;q) for incident exp(iq x dot d) and the normalized far field F_D(omega;q) depend real analytically on q near every q_0>0. On every compact exterior set, including a smooth boundary collar on the exterior side, one can differentiate the field and its boundary condition. In particular, with a dot denoting the derivative at q_0,

    (Delta+q_0^2) dot U_D = -2q_0 U_D,
    U_D = dot U_D = 0 on the whole boundary.

The far-field dependence is analytic with values in C(S^2). The scattered field itself and its radial derivative have the usual uniform outgoing expansions. The empty obstacle, if admitted, has U=p and F=0 and satisfies the same assertions directly.

## proof
Here are details ensuring that no interior eigenvalue assumption enters. Fix a real eta>0, independent of q. On Gamma=boundary(D), set

    S_q mu(x)= integral_Gamma Phi_q(x,y)mu(y)dS_y,
    D_q mu(x)= integral_Gamma partial_{nu_y}Phi_q(x,y)mu(y)dS_y,
    A_q = (1/2)I + K_q - i eta V_q,

where V_q is the continuous trace of S_q and K_q is the principal-value boundary double-layer operator. On C^{0,alpha}(Gamma), 0<alpha<1, V_q and K_q are compact for a smooth compact surface. These facts hold for finitely many boundary components as well, since kernels between distinct components are smooth. For clarity, the local ingredients of this standard potential-theory assertion are: in a smooth surface chart |nu_y dot(x-y)|<=C|x-y|^2, so both surface kernels have order at most |x-y|^-1; their tangential derivatives have the corresponding weakly singular estimates. Subtracting the value of the density at the evaluation point in the differentiated local integrals gives the usual one-order gain in Holder regularity. Smooth cutoffs and the compact inclusion C^{1,alpha}->C^{0,alpha} then give compactness. One can instead use a smaller Holder exponent after the gain; no borderline estimate is needed. Kernels away from the diagonal are smooth.

The exact trace and jump identities, with these normals, are

    gamma^+ D_q mu=(1/2 I+K_q)mu,
    gamma^- D_q mu=(-1/2 I+K_q)mu,
    gamma^+ S_q mu=gamma^- S_q mu=V_q mu,
    partial_nu^+ S_q mu-partial_nu^- S_q mu=-mu,
    partial_nu^+ D_q mu=partial_nu^- D_q mu.

For smooth densities these follow by flattening the surface, splitting off its tangent-plane singular kernel, and integrating that kernel over a small hemisphere; the double-layer trace contribution is plus/minus one half, and the single-layer derivative contribution is minus the density across the surface. The remaining kernels are integrable by the chart estimate above. Approximation gives the trace identities in their Sobolev or Holder trace sense; normal derivatives may initially be interpreted weakly. These identities are the standard classical layer-potential theorem for the Helmholtz fundamental solution on a compact smooth surface, not an assumption about the unknown field.

A_q is Fredholm of index zero. If A_{q_0}mu=0, the potential w=(D_{q_0}-i eta S_{q_0})mu has zero exterior trace and is outgoing. Exterior Dirichlet uniqueness implies w=0 in G_D. The jump identities give its interior trace v=-mu and interior normal derivative partial_nu v=-i eta mu=i eta v. Green's identity in each component of D yields

    integral_D (|grad v|^2-q_0^2|v|^2)=i eta integral_Gamma |v|^2.

Its imaginary part forces zero trace, and the impedance condition forces zero normal trace. Zero extension across a boundary patch, followed by unique continuation, gives v=0 in that component. Thus mu=0 and A_{q_0} is invertible. This is why real interior Dirichlet eigenvalues do not obstruct the construction.

For completeness, exterior Dirichlet uniqueness used here follows by applying Green's identity in a large truncated exterior, taking imaginary parts, and passing to the outgoing expansion: q_0 integral_S2|F_w|^2=0. Vanishing far field implies w=0 outside a ball by its spherical-harmonic expansion: each angular coefficient of an outgoing Helmholtz solution is a constant times h_l^{(1)}(q_0 r), whose leading coefficient exp(iq_0 r)/r is nonzero. All constants vanish. Unique continuation extends zero to the connected exterior. Helmholtz unique continuation here follows from real analyticity: the lift exp(q_0 t)w(x) is harmonic in four real variables, hence analytic, and restriction to t=0 is analytic. The same argument applies to real and imaginary parts. The usual outgoing expansion, including the radial derivative, also follows directly from a layer representation on a large sphere; it does not require differentiating an unspecified error term.

The kernels depend analytically on complex q near q_0 in the displayed operator norms: expanding exp(iq|x-y|) about q_0 is uniformly convergent with all needed weak-kernel bounds because Gamma is compact. Frequency derivatives improve, rather than worsen, the diagonal singularity. The Banach inverse lemma, applied to A_q=A_{q_0}[I+A_{q_0}^{-1}(A_q-A_{q_0})], gives a norm-analytic inverse for q sufficiently close to q_0. Hence

    mu(q)=-A_q^{-1}(exp(iq y dot d)|_Gamma)

is analytic and (D_q-i eta S_q)mu(q) is the physical scattered field for real q near q_0. Its trace is -p_q and it is outgoing, so uniqueness identifies it with the field in the problem. Smoothness of the boundary and incident data gives the usual smoothness up to Gamma; differentiating the layer construction and local elliptic Dirichlet estimates gives analytic dependence in the boundary regularity needed for Green's identity. Equivalently difference quotients solve local Dirichlet equations with smooth right-hand sides and zero total-field boundary data. Thus dot U has zero trace and the differentiated PDE claimed in the statement.

Finally expansion of the kernels at infinity gives directly

    F_D(omega;q)=(1/(4pi)) integral_Gamma
      (-iq omega dot nu_y-i eta)exp(-iq omega dot y)mu(q,y)dS_y.

This is analytic in q with values in every fixed finite angular regularity class, in particular C(S^2). Compactness of Gamma makes the expansions uniform in omega and q near q_0. This proves the lemma.

