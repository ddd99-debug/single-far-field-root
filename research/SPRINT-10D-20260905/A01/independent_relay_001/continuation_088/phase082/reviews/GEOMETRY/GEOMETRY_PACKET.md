# C088 geometry packet: actual trace regions, hidden fluid and exact hostile tests

RH_MODE=RETHLAS_ONLY. Role: history-aware nonauthor geometry reviewer. This packet independently derives geometric tests; any use as a carrying author theorem requires a different reviewer. It is not a physical same-data pair. The original fixed k,d and coefficient-one plane remain unchanged. No model, verifier, service, Git or Goal operation is performed here.

## 1. Complete-wall evaluation has three different meanings

Let Gamma_j=boundary(D_j), G_j=R^3 minus closure(D_j), and W_j be the own-solid zero extension of the physical field U_j. Then Gamma_2 is the disjoint union

    A_21=Gamma_2 intersect G_1,
    I_21=Gamma_2 intersect D_1,
    C_21=Gamma_2 intersect Gamma_1.

On A_21, W_1 is a genuine physical evaluation of U_1. On I_21 it is zero solely by definition of the own-solid extension. On C_21 it is the zero Dirichlet trace. These sets need not be finitely many smooth pieces; C_21 can have positive area. The complete-boundary weak formula is valid without making such a partition. A proof using only A_21 must establish every discarded term separately.

For smooth illumination W_j is locally Lipschitz: in smooth wall coordinates U_j(s,t)=t times a smooth function on the fluid side, and the material-side extension is zero. Its restriction to the other smooth wall therefore has a well-defined H^(1/2) trace even at tangency or infinitely many crossings. With outward material normal nu_j,

    (Delta+k^2)W_j=q_j delta_(Gamma_j).

The sign follows directly by integration by parts in the true exterior, whose inner normal is -nu_j. There is no derivative of delta because the Dirichlet trace is zero. Thus Z=W_2-W_1 retains q_2 delta_(Gamma_2)-q_1 delta_(Gamma_1), including sources on portions invisible from infinity. Shared-wall patches do not remove these sources merely because both value traces vanish.

## 2. Exact infinite-dimensional product-density obstruction on nested balls

Take D_1=B_a(0), D_2=B_b(0), 0<a<b, at the original arbitrary k>0. Every physical total testing field U=U_1^h satisfies Helmholtz in the shell and U=0 at r=a. For every shell solution v satisfying v=0 at r=b, Green's identity gives

    integral_(r=a) q_1^h conjugate(v)
      + integral_(r=b) U_1^h conjugate(partial_r v)=0.       (2.1)

Indeed shell normals are -e_r at a and +e_r at b; all remaining terms in the second Green identity vanish. This is an exact coupled compatibility, not an interior-resonance assumption.

Let j_l,y_l be the real spherical Bessel functions, normalized by j_l(z)y_l'(z)-j_l'(z)y_l(z)=1/z^2. Let Y_lm be any orthonormal spherical harmonic. The explicit functions

    v_lm(r,theta)=[j_l(kr)y_l(kb)-y_l(kr)j_l(kb)]Y_lm(theta)

solve the shell equation, vanish at b, and satisfy

    partial_r v_lm(b,theta)=-Y_lm(theta)/(k b^2).

Consequently (2.1) is a nonzero continuous functional on the product H^(-1/2)(Gamma_1) times H^(1/2)(Gamma_2), for every l,m. These functionals are linearly independent because their outer components are distinct nonzero spherical harmonics. The joint test trace cannot be independently dense in that product, even if k^2 is not a shell Dirichlet eigenvalue.

More precisely, writing q_lm and u_lm for spherical coefficients of q(a theta) and U(b theta), the exact relation is

    u_lm=t_l q_lm,
    t_l=k a^2[j_l(ka)y_l(kb)-y_l(ka)j_l(kb)].             (2.2)

For smooth Herglotz h, the physical radial expression is

    U_1^h=4pi sum_(l,m) i^l h_lm
       [j_l(kr)-j_l(ka)h_l^(1)(kr)/h_l^(1)(ka)]Y_lm.

Its normal coefficient is alpha_l h_lm with

    alpha_l=-4pi i^(l+1)/(k a^2 h_l^(1)(ka)),

which never vanishes: real j_l,y_l cannot both vanish by their Wronskian. Every finitely supported q sequence is therefore attainable by smooth h. The L^2 times L^2 closure of the paired trace range is exactly the closed diagonal graph of t_l: all square-summable (q,u) obeying (2.2). The necessity follows mode by mode under L^2 convergence; the sufficiency follows by harmonic truncation and the preceding attainable finite sequences. Area factors a^2,b^2 merely rescale the norms. The smooth annihilators above also apply in the natural Sobolev product.

By contrast, the second coordinate alone loses only modes t_l=0, the shell resonances. There are finitely many such l: a shell Dirichlet mode of degree l has energy at least l(l+1)/b^2 times its L^2 norm, so no mode with l(l+1)>k^2 b^2 can resonate. Thus a finite resonance defect of a single trace cannot justify a finite defect claim for the full paired trace.

The same calculation verifies the diagonal calibration: if a=b the second trace is identically zero. It supplies no original non-diagonal same-data pair. In particular a unit plane has a nonzero zonal coefficient in every degree, whereas t_l cannot vanish at every degree.

## 3. Explicit real-analytic obstacles with a hidden common-fluid component

Use x=(x_1,x_2,z), r=|x|, and define

    f_+(x)=(r^2-1)^2+2z,     f_-(x)=(r^2-1)^2-2z,
    D_+={f_+<1/2},           D_-={f_-<1/2}.              (3.1)

These are geometric examples for every original k,d; no change of incidence is made.

### Boundedness, regular boundary, and material connectedness

Both sets are nonempty and bounded, since f_± >=(r^2-1)^2-2r tends to infinity. To check the level is regular for f_+, its gradient is

    (4x_1(r^2-1),4x_2(r^2-1),4z(r^2-1)+2).

A critical point must have x_1=x_2=0: otherwise r^2=1 and the last derivative is 2. For z>=0, the last derivative is at least 2-8/(3sqrt(3))>0. For z<0 a critical point must have z<-1 and z(z^2-1)=-1/2; there f_+=1/(4z^2)+2z<-7/4. No critical point has f_+=1/2. The reflected argument applies to f_-. Their complete compact boundaries are real analytic and one-sided.

For material connectivity of D_+, rotate any point at fixed r along a meridian decreasing z until it reaches -r e_3. This only decreases f_+. On the negative axis the sublevel condition is A(r)<1/2, where A(r)=(r^2-1)^2-2r. Its derivative 4r^3-4r-2 is negative for 0<=r<=1 and has exactly one zero for r>1, after which it is positive. Hence {r>=0:A(r)<1/2} is an interval containing 1. The negative-axis point can be joined to -e_3 inside D_+. Reflection proves D_- connected.

### Connected true exterior, proved by explicit paths

For a point in G_+={f_+>1/2} with z>=0, increase z at fixed horizontal coordinates. The derivative 4z(r^2-1)+2 is positive by the same bound above, so this remains in G_+ and reaches infinity.

For z<0 and r<1, contract the point radially to the origin. Along tx, 0<=t<=1,

    d/dt f_+(tx)=4t r^2(t^2 r^2-1)+2z<0.

Thus contraction increases f_+ and remains in G_+. The origin joins infinity along the positive axis. For z<0 and r>=1, move horizontally outward at fixed z; r increases and f_+ is nondecreasing, hence the path remains exterior and reaches the region beyond a large containing sphere. If the horizontal radius is zero, choose any horizontal direction. The region outside a sufficiently large sphere is connected and lies wholly in G_+. These paths prove G_+ connected. Reflection proves G_- connected.

### Exact hidden component and its trace labels

The common exterior is characterized by

    (r^2-1)^2-2|z|>1/2.

The entire sphere r=1 lies in D_+ union D_-, whereas the origin lies in both true exteriors. Thus the common exterior has a bounded central component. Write c_0=1-1/sqrt(2). That component is exactly

    H={r^2<c_0, f_+>1/2, f_->1/2}.                    (3.2)

Indeed any common-fluid point with r<1 has r^2<c_0. Conversely (3.2) is connected, as shown by convexity below. Its boundary consists of the f_-=1/2 cap with z>=0 and the f_+=1/2 cap with z<=0. The two analytic faces meet transversely on

    z=0,  r^2=c_0.

On Gamma_- one has f_+=1/2+4z. Hence z>0 gives a genuine U_+ evaluation, z<0 gives own-solid zero-extension inside D_+, and z=0 is common boundary. Crucially both an inner hidden-facing part and an outer infinity-facing part of Gamma_- have z>0. Genuine field evaluation does not itself imply access from the unbounded *common* exterior.

For a hypothetical same-data pair, Rellich gives equality only in the unbounded common component. Each true field is defined in H, but its two paths to infinity can pass through the other obstacle. The exterior equality therefore cannot be continued to H without another argument. No same-data assertion is made for (3.1).

### Convexity and the precise corner regularity issue

The Hessian of either f is

    Hess f=8xx^T+4(r^2-1)I.

It is negative definite for r^2<1/3. Since c_0<1/3, (3.2) is equivalently the intersection inside the convex ball B_(1/sqrt(3)) of the two strict superlevel sets f_±>1/2. Strict concavity there makes this intersection convex. It is bounded, has nonempty interior, and has two smooth faces meeting at the one convex edge circle. Thus H is a bounded Lipschitz convex domain, not a smooth domain.

Here is a complete bounded-convex-domain estimate sufficient for the hidden eigenmode. For a smooth convex bounded domain Omega and smooth u with zero boundary value, the divergence identity

    div(Delta u grad(u)-D^2u grad(u))=(Delta u)^2-|D^2u|^2

and the boundary relations grad(u)=nu partial_nu u and Delta u=partial_nunu u+H_boundary partial_nu u show that its integrated right side equals

    integral_(boundary Omega) H_boundary |partial_nu u|^2 >=0.

Here H_boundary is the sum of principal curvatures with outward normal; it is nonnegative on a convex boundary. Apply separately to real and imaginary parts. Thus ||D^2u||_2<=||Delta u||_2. Approximation of an L^2 forcing by smooth forcing and the usual smooth-boundary Dirichlet construction extend this estimate to its weak Poisson solution. The latter construction follows from the coercive Dirichlet form and boundary difference quotients on the fixed smooth domain; it requires no convex nonsmooth regularity assumption.

For completeness, smooth convex outer approximants of closure(H) can be explicitly chosen as regular sublevel sets of

    g_epsilon=(dist(.,closure(H))^2 * eta_epsilon)+epsilon |x|^2,

where eta_epsilon is a nonnegative smooth mollifier supported in B_epsilon. The squared distance to a closed convex set is convex, so g_epsilon is smooth strictly convex. If closure(H) is contained in B_R, choose level 2epsilon(R^2+1). On closure(H), g_epsilon<=epsilon^2+epsilon R^2, so this level contains it for small epsilon. Its boundary is regular because a differentiable strictly convex function has at most one critical point, its minimum, and the chosen level is above that minimum. The sublevel sets are bounded convex domains and converge in Hausdorff distance to closure(H): a point at distance delta>epsilon has mollified squared distance at least (delta-epsilon)^2, while the chosen level tends to zero. All sufficiently small approximants lie in one fixed ball.

For f in L^2(H), extend f by zero and solve -Delta u_epsilon=f on these smooth outer domains with zero Dirichlet trace. Their zero extensions have uniformly bounded H^1 norm, by Poincare in the fixed containing ball and the energy identity. The preceding inequality gives uniform H^2 bounds on their restrictions to H. A subsequence converges weakly in H^2(H), and its global zero extensions converge weakly in H^1(R^3) to a function vanishing outside closure(H), by Hausdorff convergence. On the Lipschitz H the zero-extension trace characterization puts the restriction in H^1_0(H). Compactly supported test functions in H give -Delta u=f in the limit. Dirichlet weak uniqueness identifies u with the desired Poisson solution. This proves H^2 regularity on H, including when f=k^2 phi for a Dirichlet eigenfunction.

Consequently grad(phi) has an L^2 trace on the Lipschitz boundary; multiplying by the bounded face normal gives L^2 face conormals. Extension of each face density by zero onto its complete smooth Gamma_j is then L^2. The edge circle has surface measure zero. Direct Green integration, using phi=0, gives for the global zero extension V

    (Delta+k^2)V=-(partial_(nu_H)phi) delta_(boundary H).

There is no edge delta or derivative-of-surface-delta: the entire distribution was computed using the H^2 volume function and its zero value trace. On a face belonging to Gamma_j, nu_H=-nu_j, so its density is partial_(nu_j)phi. This supplies the source signs and regularity required by a carrying hidden-eigenmode construction without pretending H is smooth.

## 4. A distant legal outward bump leaves H unchanged

Take D_1=D_+, D_2=D_-. The positive axis has a unique outer intersection z=b>1 with Gamma_-, where

    (b^2-1)^2-2b=1/2.

Uniqueness follows because A(z) decreases to one minimum beyond 1 and then increases to infinity. At this point f_+=1/2+4b>1/2, so a small outer-wall patch lies in G_1 and a positive distance from closure(H). Just outside this patch, the common-fluid component connects to infinity along the positive axis; after shrinking the patch, its whole exterior collar belongs to that same component.

Choose a nonnegative smooth normal displacement supported in this patch and strictly positive on a smaller open patch. For sufficiently small t>0, the resulting boundary is a smooth normal graph realized by an ambient compactly supported smooth diffeomorphism. It gives a connected enlarged material D_2(t) containing D_2 and adding a nonempty open set. Its exterior is connected because it is the diffeomorphic image of G_2. D_1 remains fixed. The deformation support is disjoint from a neighborhood of closure(H), and enlarging material cannot open a new common-fluid route, so H remains exactly the same common component. The outer patch and a subpatch of it remain exposed to the unbounded common exterior.

Scaling this entire fixed geometric configuration by a= sqrt(lambda_1(H))/k makes the new hidden component have first eigenvalue exactly k^2. This defines obstacles at the unchanged original k,d; it does not assert preservation of any unproved far-field equality. Its material eigenvalue coincidences can then be removed by the distant bump.

### Removing a material resonance without shape-derivative assumptions

For connected smooth bounded Omega strictly enlarged to connected Omega_t with a nonempty added open set, every ordered Dirichlet eigenvalue strictly decreases. To prove strictness, suppose lambda_n(Omega_t)=lambda_n(Omega). Extend the span of the first n old eigenfunctions by zero to H^1_0(Omega_t). It contains a nonzero u orthogonal to the first n-1 new eigenfunctions. The minmax inequalities force its Rayleigh quotient to equal the common lambda_n, so its expansion in new eigenfunctions has support only at that eigenvalue. It is a new-domain eigenfunction vanishing on the added open set. Analytic unique continuation in the connected Omega_t forces u=0, contradiction.

The eigenvalues vary continuously under the small smooth normal deformation, by pulling the energy and mass forms back through the ambient diffeomorphism and comparing their uniformly convergent coefficients in minmax. Only finitely many eigenvalues lie below any fixed bound. If k^2 was an old eigenvalue, its entire finite cluster strictly moves down; the adjacent higher eigenvalue stays above k^2 for all sufficiently small t, and the lower eigenvalues remain below. If there was no initial equality, a sufficiently small deformation preserves the spectral gap. Thus E(D_2(t)) can be zero while the hidden H eigenmode remains exactly resonant.

This is a geometric/spectral hostile test, not a physical same-data construction. A free density supported on the hidden Gamma_2 cap cannot itself equal the physical q_2 of a nonzero plane response: it would vanish on the exposed outer open patch, where U_2 already has zero Dirichlet trace. Boundary Cauchy uniqueness would give U_2=0 in its connected exterior, contradicting coefficient-one plane incidence plus an outgoing scattered field. This only excludes that particular pure hidden density as the physical endpoint; it does not exclude general paired annihilators with nonzero first coordinate.

## 5. Smooth original geometry permits infinitely many crossings

Let D_1=B_1(0). For theta in S^2 put t=theta_3 and

    f(t)=0 for t<=0,
    f(t)=exp(-1/t^2) sin(1/t) for t>0.

For 0<epsilon<1/2 define D_2 by the radial graph r<1+epsilon f(theta_3). This is a positive C-infinity radial graph, hence a bounded admissible obstacle with connected exterior and complete one-sided smooth boundary. The walls coincide on the whole closed southern hemisphere. They have infinitely many transverse latitude crossings t=1/(n pi), n>=1, accumulating at the equator, where their difference is flat to every order. On alternate northern bands Gamma_2 lies inside or outside D_1.

Therefore none of the original hypotheses implies that intersections have area zero, consist of finitely many curves, are transverse everywhere, or divide the walls into finitely many pieces. The complete-wall H^1 zero-extension argument survives this example; a piecewise classical argument must explicitly handle it. This is again a geometry test, not a same-data pair.

## 6. Dependencies, reproducibility, and the first open physical arrow

The exact geometric conclusions above use polynomial differentiation, elementary paths, convexity, the second Green identity, and spherical separation of variables. The optional eigenmode regularity passage uses the stated convex Dirichlet estimate with its approximation proof route. The spectral removal uses minmax, boundary trace extension, and Helmholtz unique continuation; no scattering uniqueness conjecture is assumed.

Native theorem search returned unrelated statements and no external theorem was imported. A web fallback identified Herglotz approximation papers but no Runge theorem is used in these proofs. Search output and exact algebra source/log are preserved separately. Reproduce by checking (3.1) gradients, the monotone paths, Hessian eigenvalues, the Bessel Wronskian and (2.1); run exact_geometry_check.py for rational algebra cross-checks. Those checks are not a numerical PDE certificate.

The first original unproved arrow is exclusion or exact realization of the actual paired density (W_2^d on Gamma_1, q_2^d on Gamma_2) in the full annihilator while retaining every original wall and all hidden fluid. None of the hostile examples closes it. No final verifier has been invoked on this packet.
