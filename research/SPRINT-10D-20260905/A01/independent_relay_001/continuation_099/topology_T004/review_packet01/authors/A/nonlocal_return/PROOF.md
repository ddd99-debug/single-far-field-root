# Complete author-side scoped proof: source-specific nonlocal averaging obstruction

This is a candidate proof of the statements in STATEMENT.md, not of CB/SC. No independent acceptance is claimed. It uses no numerical scattering data and no fixed-outer range theorem from the lead.

# Lemma A-N0: actual source representation, optical identity and nonzero field

## Statement and hypotheses

For every material D in STATEMENT.md, with normals pointing from material into fluid,

    s_D(x)=-integral_Gamma Phi_k(x,y) q(y)dS_y,
    f_D(theta)=-integral_Gamma exp(-ik theta.y) q(y)dS_y,
    Im f_D(d)=gamma ||f_D||_L2(S2)^2,
    gamma=k/(16pi^2),                                  (N0)

where q=partial_nu U_D is the actual physical conormal. Moreover f_D is smooth and not identically zero.

## Dependencies and exact source context

The complete acoustic setup and source representation are Definition1.7 and equation(1.5) of Galkowski--Mueller--Spence, paper_id=GMS-hBEM, arXiv:1608.01035. Its outward normal points into the connected fluid and its fundamental solution is Phi_k=exp(ik|x-y|)/(4pi|x-y|). We use no BEM approximation or convexity/high-frequency error result from that paper. The optical identity below is derived directly, including normalization, rather than imported under a different amplitude convention.

## Proof

Green representation for the outgoing scattered field gives s=D(s|Gamma)-S(partial_nu s). On the actual wall s=-p and partial_nu s=q-partial_nu p. The two terms containing p cancel because p solves Helmholtz throughout D and x lies outside D. Hence s=-S q. Expanding Phi at infinity gives the displayed full far field; differentiation of its smooth integral proves smoothness.

The scattered-only outgoing flux identity is

    Im integral_Gamma conj(s)partial_nu s dS
       =gamma ||f_D||_L2(S2)^2.

Indeed apply Green's identity in the true exterior between Gamma and a large sphere. The inner orientation of that fluid region is -nu. Only s is outgoing, and its normalized asymptotics give the right side as the limiting outer imaginary flux. The total U is not substituted as an outgoing field.

Since conj(s)=-conj(p) on Gamma and integral_Gamma conj(p)partial_nu p=ik integral_Gamma d.nu=0 by the divergence theorem,

    f_D(d)=-integral_Gamma conj(p)q
          =integral_Gamma conj(s)partial_nu s.

Taking imaginary parts proves(N0). If f_D were zero, the full outgoing expansion/Rellich argument would give s=0 in the connected exterior, contrary to its entire boundary value -p of modulus1. Thus f_D is not identically zero. No material extension is used.

# Lemma A-N1: actual finite translation covariance

## Statement

For every v in R3,

    U_(D+v)(x)=exp(ik d.v) U_D(x-v) in G_(D+v),
    f_(D+v)(theta)=exp(ik(d-theta).v) f_D(theta).         (N1)

## Proof

The right-hand total field has incident part exp(ikd.v)exp(ikd.(x-v))=p(x), zero trace on every translated actual wall, and an outgoing scattered remainder. Exterior uniqueness identifies it with the actual translated response. Its large-radius asymptotics give the phase in(N1). This proves the three-dimensional sound-soft statement directly; the theorem-search return for a two-dimensional elastic interaction problem is not used as a premise.

For v=±a e with e perpendicular d, the real half-sum of the two actual fields is p+(s_++s_-)/2 on their common fluid. This field is not asserted to be any single obstacle's response. Its far field is exactly cos(ka theta.e)f_D. Each translated material has unchanged topology and its translating path has real normal speed ±e.nu, bounded by1, hence integrated maximum speed at most|a|. Both fields are used only in their own domains or their common exterior. No evaluation inside the opposing material occurs.

# Lemma A-N2: strict optical deficit and finite repair cost

## Statement

For every a!=0 the half-average g_a cannot be an actual sound-soft material response. Its deficit and the bound(A-N1) are exactly those in STATEMENT.md.

## Proof

For any smooth angular function g define Q(g)=Im g(d)-gamma||g||_2^2. Lemma A-N0 gives Q(f_E)=0 for every actual E. By e.d=0, g_a(d)=f_D(d). Therefore

    Q(g_a)=gamma integral [1-cos^2(ka theta.e)]|f_D|^2
          =Q_a.

For nonzero a the set where sin(ka theta.e)=0 consists of finitely many latitude circles and possibly poles, and has surface measure zero. Since ||f_D||_2>0, Q_a>0. Thus no physical E has far field g_a. This is independent of how both candidate walls might be moved if that averaged far field is retained.

Let r=f_E-g_a and delta=||r||_infinity. Expanding Q(g_a+r)=0 yields

    Q_a=-Im r(d)+2gamma Re integral conj(g_a)r+gamma||r||_2^2
       <=delta+2gamma||g_a||_2 sqrt(4pi)delta
                       +4pi gamma delta^2
       =A_a delta+B delta^2.

All terms are finite and B>0. Solving this increasing quadratic inequality for delta>=0 gives(A-N1). This is a lower bound on the required ACTUAL data repair, not an assumption about how a shape could realize it.

For0<k|a|<=pi/2, the elementary inequalities (2/pi)|x|<=|sin x|<=|x| hold for|x|<=pi/2. Substitution gives the two stated bounds in terms of J_e. The integral J_e is strictly positive because its only zero weight is the great circle theta.e=0, of measure zero. Since ||g_a||_2<=||f_D||_2, the denominator in(A-N1) stays uniformly finite near a=0. Thus no physical realization can approximate the prescribed averaged response by o(a^2) in C0. It cannot be repaired by a negligible higher-order correction.

For context, more generally any two actual responses f1,f2 for the same p obey

    Q(t f1+(1-t)f2)=gamma t(1-t)||f1-f2||_2^2,
                         0<t<1.

This is only a strict-convexity calculation for the classical optical identity, not a claimed new universal scattering theorem. The translated family makes its finite displacement cost and actual-source provenance explicit.

# Lemma A-N3: conormal phase cannot be constant on an open actual wall patch

## Statement

For U_D in STATEMENT.md, q=partial_nu U_D cannot lie in one fixed complex real line on a nonempty open boundary patch: there is no fixed phase alpha such that Im(exp(-i alpha)q)=0 on that patch. The set where q is nonzero is dense in the whole boundary.

## Proof

The real-valued function v=Im(exp(-i alpha)U_D) solves the real Helmholtz equation and has both zero Dirichlet trace and zero normal derivative on the patch. Extend v by zero through a small piece of the wall. Green's formula shows that this is a distributional Helmholtz solution because both boundary terms vanish. Local regularity and unique continuation force v to vanish near the patch and then in the entire connected exterior. This contradicts U_D(rd)=exp(ikr)+O(1/r): choose radii with kr-alpha=pi/2 modulo2pi to obtain v(rd)=1+O(1/r). The same zero-extension argument with U and q both zero on a patch proves the density assertion. No global continuation through material is inferred.

# Lemma A-N4: a nonlocal outgoing direction fails real divisibility

## Statement and hypotheses

Additionally let D={r omega:0<=r<R(d.omega)} for some strictly positive C-infinity R on S2 that is axisymmetric about d. Let e be a unit transverse direction. Then w=partial_e^2 U_D is outgoing, solves Helmholtz throughout G_D, but w|Gamma cannot equal -h q for any real smooth h. Thus this w passes the source-specific outgoing continuation gate and fails the real ideal gate in RANGE_AND_DIVISIBILITY.md.

## Proof

By rotational invariance and exterior uniqueness, U_D and q are axisymmetric. Because partial_e^2 p=0, w=partial_e^2 s_D is outgoing and is defined on the actual G_D; all its polar and azimuthal modes are retained.

Write e=e_T+(e.nu)nu at the wall. Tangential differentiation of grad U=q nu gives the exact mixed Hessian identity Hess U(nu,tau)=tau(q) for a tangent vector tau. The tangent-tangent Hessian equals q times the real second fundamental form. The normal-coordinate Helmholtz equation, using U=0 and zero tangential trace, gives partial_nu^2 U=-H q with real mean curvature H. Therefore

    partial_e^2 U=2(e.nu)e_T.grad_Gamma q+C_e q,         (N2)

where C_e is real and smooth. If w=-h q with h real, then

    (e.nu) Im(conj(q)e_T.grad_Gamma q)=0               (N3)

at every wall point, without division at zeros.

Choose cylindrical coordinates around d and take e as the x direction. Along a meridian let nu=(nu_rho,nu_z) and let its unit tangent tau have components(-nu_z,nu_rho), with an immaterial orientation choice. If s is meridional arclength and phi azimuth, then e.nu=nu_rho cos(phi) and e.tau=-nu_z cos(phi). Since q is axisymmetric, (N3) becomes

    nu_rho nu_z cos^2(phi) Im(conj(q)dq/ds)=0.          (N4)

There is an open meridional interval on which both nu_rho and nu_z are nonzero. One way to see this is to follow the smooth radial surface from its north axis point, where the normal is d, to a point with maximal positive cylindrical radius, where a supporting vertical cylinder gives horizontal outward normal. Continuity of the unit normal along the intervening meridian requires a point with both components nonzero, and then an open interval. This argument uses no convexity and works for a reentrant radial profile as well.

The density assertion of Lemma A-N3 permits a smaller interval there with q nonzero. On that interval choose phi near0. Equation(N4) gives Im(conj(q)dq/ds)=0. Since q is nonzero, its smooth local phase has derivative Im(conj(q)dq/ds)/|q|^2=0. Its phase is constant on that interval, hence on a nonempty open surface band by axisymmetry. This contradicts Lemma A-N3. Thus the trace w does not belong to q C-infinity(Gamma;R). No complete real division at q=0 was presumed.

This has a concrete boundary-error cost: on some compact positive-area patch B the continuous R_e=Im(conj(q)partial_e^2 U) has |R_e|>=c>0 while |q|<=M<infinity. For EVERY real h,

    ||partial_e^2 U+hq||_L2(B)>=c sqrt(area(B))/M>0.   (N5)

The constants are source-specific, selected from the actual conormal, and their positivity is proved. This is a wall-trace obstruction, not a claim that the separated outer trace has a universal same-norm gap.

# Theorem A-N5: no smooth nonlinear material return for the translation average

## Complete scoped statement

All conclusions1--3 of nonlocal_return/STATEMENT.md hold. They exclude the specified real response-averaging mechanism, with its finite repair cost, and do not prove or refute CB or SC.

## Proof and nonlinear interpretation

Lemmas A-N0--A-N2 prove the exact finite-a conclusion for every material D and any hypothetical material endpoint E, with no assumed differentiable path or topology. For a second independent check at a smooth axisymmetric radial D, suppose a twice smoothly differentiable real normal-graph family D_a through D had the displayed expansion for its far field. Its first field derivative has zero far field and boundary trace -h1 q, so exterior uniqueness and density of q!=0 force h1=0. The second field derivative then has boundary trace -h2 q, since all terms quadratic in the first velocity vanish. Differentiating the exact translated averaged far field gives -k^2(theta.e)^2 f_D, which is also the far field of the full outgoing w=partial_e^2 U_D. Full Rellich uniqueness identifies this second derivative with w throughout G_D, contradicting Lemma A-N4. Alternatively, the source-dependent lower bound(A-N1) already rules out the stated o(a^2) approximation in C0 without shape differentiation.

This explains the endpoint obstacle after a putative one-phase construction. If the averaged total field admitted a whole smooth zero wall enclosing its actual source obstacles with connected outside fluid, restriction would make that field the original-plane response of that new material, contradicting Lemma A-N2. Removing one real phase cannot create the missing physical endpoint. A joint construction is free to change the desired average, but must incur at least the explicit data repair(A-N1); no claim is made that this repair is impossible or attainable.

## First unsupported continuation and reproduction

The unsupported next inference would be to extend this negative result to arbitrary jointly controlled inner/outer fields, which need not have the prescribed averaged far field or the special direction partial_e^2 U. The general original target and its whole actual second-phase correction remain open.

Reproduce by checking Green's formula and the4pi normalization in Lemma A-N0, literal translation covariance, the quadratic expansion of Q, the elementary sine bounds, and the Hessian identity(N2). No numerical input, finite angular truncation, hidden Cauchy continuation, or inherited verdict is used. Independent review/verification is a lead decision and was not performed by this author.
