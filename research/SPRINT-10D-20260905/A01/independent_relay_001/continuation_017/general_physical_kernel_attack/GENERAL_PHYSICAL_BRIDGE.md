# General physical equations and the remaining single-atom arrow

AUTHOR_CANDIDATE / NOT_FRESH_VERIFIED. This is an actual Helmholtz boundary reduction, not an abstract scattering-operator construction. D1,D2 below may be nonnested or disconnected, and their boundaries may be disconnected. Their exteriors are connected. No proof of the original uniqueness conclusion is claimed.

## 1. Distributional incidence is spatially smooth before scattering

For g in D'(S2), v_g(x)=<g,exp(ikx dot omega)> is entire and solves Helmholtz. Since the sphere is compact, g has finite order. Differentiating its test function shows that every fixed spatial derivative of v_g has at most polynomial growth on real space. On a fixed compact spatial set, all derivatives are bounded. Thus its trace on every smooth compact obstacle is C-infinity even for g=delta_d or a derivative of a delta.

Let u_D,g=v_g+w_D,g be the exterior Dirichlet solution, with w outgoing. The ordinary smooth-boundary solution theory applies to the smooth trace -v_g. Linearity defines the far field F_D g on distributions and agrees with pairing the smooth physical far-field kernel against g. The output is smooth (indeed real analytic in the observation direction). The regularity question concerns the inverse angular representation g, not regularity of the physical boundary trace.

For a single obstacle, F_D g=0 is equivalent to v_g=0 on the entire boundary: Rellich plus connected exterior gives w=0, and the converse uses w=0 directly. The restriction of v_g to D is therefore a Dirichlet eigenfunction when g is nonzero. This says nothing about angular L2 regularity. T1/T1b give actual smooth obstacles for which that eigenfunction has a finite atomic angular distribution. Conversely F_D delta_d is never zero for a nonempty sound-soft obstacle, because a plane wave is nowhere zero. The original two-obstacle problem is equality of two NONZERO far fields, not invisibility of a single plane wave.

## 2. An enclosing-sphere Robin interface valid for both obstacles

Choose R so large that both obstacles lie strictly inside B_R, and let Sigma={|x|=R}. Fix eta>0 and use the outward radial derivative on Sigma. For j=1,2, define A_j h as the outer Dirichlet trace of the solution U to

    (Delta+k^2)U=0 in B_R\closure(D_j),
    U=0 on all of partial D_j,
    partial_r U-i eta U=h on Sigma.                 (5)

There is no excluded real interior eigenfrequency in this definition. To verify it, use the variational form on H1 functions vanishing on the obstacle boundary:

    a(U,V)=integral(grad U dot grad conjugate(V)-k^2 U conjugate(V))
                        -i eta integral_Sigma U conjugate(V).

It differs compactly from the coercive form integral(grad U grad conjugate(V)+U conjugate(V)): both the volume L2 embedding and the trace into L2(Sigma) are compact. It is Fredholm of index zero. If h=0, the imaginary part at V=U gives eta||U||_L2(Sigma)^2=0. The Robin condition then gives both Dirichlet and Neumann data zero on Sigma. Extension by zero across that sphere is a weak Helmholtz solution, hence unique continuation makes U zero in the connected truncated exterior. Therefore the Fredholm problem is uniquely solvable; smooth h gives smooth U by elliptic boundary regularity. The truncated exterior is connected: any exterior path leaving B_R can have its exterior excursion replaced in the obstacle-free spherical collar. Boundary components inside the sphere are not otherwise restricted.

Let T_ext be the outgoing exterior Dirichlet-to-Neumann map on Sigma, and put

    P_R g=(partial_r-T_ext)v_g|Sigma,
    B_j=I-(T_ext-i eta)A_j.

All data in the following equivalence can be taken smooth:

    (F_D1-F_D2)g=0
       iff there is h with (A_1-A_2)h=0 and B_1 h=P_R g.      (6)

Forward proof: Rellich identifies the two scattered fields outside Sigma. Their total Dirichlet traces t and normal derivatives are common there. Put h=partial_r u-i eta t. Each restriction to the truncated exterior solves (5), so t=A_1h=A_2h. Outside Sigma, u=v_g+w with w outgoing, whence partial_r u=T_ext t+P_R g. This gives B_1h=P_R g.

Reverse proof: given h in (6), put t=A_1h=A_2h and let E_ext be the outgoing exterior solution operator on Sigma. Define outside Sigma

    u=v_g+E_ext(t-v_g|Sigma).

Its normal derivative is T_ext t+P_R g=h+i eta t, exactly the outer derivative of both annular solutions from (5). Glue by these matching Cauchy data; the fields solve Helmholtz distributionally and then smoothly across Sigma. They vanish on their respective entire obstacle boundaries and have the same outgoing scattered field outside Sigma. Exterior uniqueness identifies the two physical solutions and proves the equality of far fields.

Thus the exact single-plane target becomes the exclusion

    P_R delta_d not in B_1[ker(A_1-A_2) intersect C-infinity(Sigma)]
                   for every D1!=D2.                       (7)

No nesting or mismatch-interface regularity was used in obtaining (6). Assertion (7) remains unproved here. This formulation does not declare the difference of two boundary maps elliptic or coercive. Its kernel constraint is still a genuinely geometry-dependent physical one.

## 3. Exact angular multiplier: where the atom has gone

Take orthonormal spherical harmonics Y_lm on S2 and g_lm=<g,conjugate(Y_lm)>. Plane-wave expansion gives

    v_g(r theta)=4pi sum_(l,m) i^l j_l(kr)g_lm Y_lm(theta).

On Sigma, T_ext has eigenvalue k h_l'(kR)/h_l(kR), where h_l=j_l+i y_l is the outgoing spherical Hankel function. At positive real arguments h_l is nonzero: simultaneous j_l=y_l=0 would contradict their Wronskian. Since

    j_l h_l'-j_l' h_l=i/(kR)^2,

the exact multiplier of P_R is

    (P_R g)_lm=-4pi i^(l+1) g_lm/[k R^2 h_l(kR)].             (8)

The derivative prime in this display is with respect to the dimensionless argument. The j_l/h_l Wronskian and plane-wave normalization are recorded in SOURCES.md. For any distribution, the resulting outer data are smooth, already by Section 1; for delta_d specifically g_lm=conjugate(Y_lm(d)). Recovering g from P_Rg requires the reciprocal factor h_l(kR), not a finite-order elliptic derivative. Its fixed-argument large-degree magnitude grows at double-factorial scale. Even without using that asymptotic, T1 demonstrates that arbitrarily strong spatial smoothness of a solution of this physical boundary system cannot prove the proposed angular-kernel regularity.

Equation (8) identifies an actual difference between delta incidence and L2 Herglotz incidence: the input coefficients have only polynomial bounds for distributions and are square summable for L2. It supplies no estimate forcing square summability from (6). Such an estimate, if applied to every kernel element, is impossible by T1.

## 4. Time reversal produces a partner, not support pairing of each vector

Put Jg(omega)=g(-omega), with conjugation defined distributionally, and use

    S_D g=g+ik F_D g/(2pi).

For any g set f=F_D g, a smooth function, and

    q=-ik J(conjugate(f))/(2pi),
    h=J(conjugate(g))+q=J(conjugate(S_D g)).                  (9)

We verify this formula from physical fields rather than assuming an abstract unitary matrix identity. For a smooth density q,

    v_q(r theta)=2pi/(ikr)[exp(ikr)q(theta)-exp(-ikr)q(-theta)]
                    +O(r^-2),                             (10)

with the corresponding differentiated remainder. One elementary proof writes the integral as integral_-1^1 exp(ikrt)a_theta(t)dt, where a_theta(t) is the azimuthal average of q over the latitude relative to theta. This average is smooth up to t=+-1 (odd transverse Taylor terms integrate to zero), with endpoint values 2pi q(+-theta). Two integrations by parts give (10), uniformly in theta, and the radial derivative follows the same way.

The outgoing scattered field w=w_D,g has leading term exp(ikr)f(theta)/r. Its conjugate has the incoming term exp(-ikr)conjugate(f(theta))/r. With q as in (9), equation (10) has exactly this incoming term and outgoing coefficient -J(conjugate(f)). Consequently

    w_h=conjugate(w)-v_q

is outgoing and has far field J(conjugate(f)). Also v_h=conjugate(v_g)+v_q, so

    v_h+w_h=conjugate(u_D,g).

The right side vanishes on the same complete real obstacle boundary. Physical exterior uniqueness therefore proves

    u_D,h=conjugate(u_D,g),
    F_D h=J(conjugate(F_D g)).                              (11)

Now suppose g is in ker(F_D1-F_D2). The common f gives exactly the SAME h in (9) for both obstacles, and (11) proves that h also lies in that kernel. In particular,

    g=delta_d implies h=delta_-d-ik J(conjugate(f))/(2pi).

This partner has one antipodal atom plus a smooth correction. It does NOT say that delta_d itself has paired support, or that every individual kernel element has antipodally invariant atomic support. The operation is an antilinear involution on the physical kernel; invariant subspaces need not consist of invariant individual vectors. The example T1 has f=0 and is itself standing/antipodally invariant, but this property of that example cannot be promoted to all kernel elements. In an original counterpair f would be nonzero by Section 1.

## 5. First unproved general arrow and what the attack actually achieved

The precise unproved step is (7), or an equally strong condition that excludes an exact SINGLE delta input while allowing the physically realized finite-atomic examples. Neither arbitrary distributional regularity, generic positivity of an angular smoothing operator, a paired-support assertion for each vector, nor same-principal-symbol reasoning proves it.

For nonnested obstacles, equality outside the union does not automatically give a standard closed transmission eigenproblem on every set-theoretic mismatch cell. On a boundary piece lying inside the other obstacle, one of the two physical exterior fields is not defined there. A continuation and its full interface traces must first be supplied. The enclosing-sphere reduction avoids silently imposing those missing data but does not solve their equivalent constraint.

The bounded substantive outcome is therefore a fully realized physical refutation of the stronger bridge, including nonnested/disconnected examples, plus the explicit general Robin and time-reversal constraints a viable SINGLE-delta bridge must exploit. No lower-bound or original uniqueness conclusion has been inferred from them.
