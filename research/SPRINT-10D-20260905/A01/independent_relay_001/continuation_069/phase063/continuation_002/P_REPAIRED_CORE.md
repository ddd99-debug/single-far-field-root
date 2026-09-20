# Complete proof of the finite-symmetry actual-direction cost test

Notation is as in S. Laplacian eigenvalues refer to -Delta; the scattering operator is L_k=Delta+k² and L_k G_A=-delta. Complex eigenspaces are complexifications of real ones. Obstacle normals point from solid into fluid. No actual field is continued across a solid. The appended exact outgoing foundation supplies the full exterior inverse, spherical normalization and regularity; a second appendix supplies the exact old trace/normal matching interface with its source signs. Neither old verdict is a premise.

## 1. All-mode annular spectrum and a protected exact double eigenvalue

Separation on 1<r<2 in the complete orthonormal spherical harmonics gives the one-dimensional operators

    H_l v=-v''+l(l+1)r^-2 v, v(1)=v(2)=0,

under the unitary radial substitution v=r f. The Dirichlet one-dimensional eigenvalues of -d²/dr² are n²pi². Min-max and 1/4<r^-2<1 give

 n²pi²+l(l+1)/4 < lambda_(l,n) < n²pi²+l(l+1), l>0.       (1.1)

Strictness follows because a normalized eigenfunction has positive L² mass away from the endpoints, where both potential inequalities are strict. For l=0 equality lambda_(0,n)=n²pi² holds. For l>=2 the form difference H_l-H_1 is at least [l(l+1)-2]/4, so

 lambda_(l,1)>=lambda_(1,1)+[l(l+1)-2]/4.                (1.2)

For all n>=2 the lower bound is at least4pi². Thus lambda_*=lambda_(1,1) is an isolated triplet, with only lambda_(0,1)=pi² below it and separation at least1/2 below and1 above; all higher radial modes are also separated. Completeness is not inferred from a finite angular cutoff: the spherical harmonics are complete, and the lower bound tends to infinity with l or n.

Choose a real normalized radial factor a(r) so that phi_i=a(r)n_i, i=1,2,3, are an orthonormal triplet in the annulus. The first radial eigenfunction is simple (the two-endpoint ODE Wronskian proof), and a'(2)!=0 by ODE uniqueness. A smooth radial diffeomorphism

 (r,n) -> (r+chi(r)[epsilon P2(n3)+epsilon² H4(n)],n)

with chi=0 near1 and chi=1 near2 identifies the deformed shells with the original for sufficiently small epsilon. It is real analytic in epsilon, smooth in x, and D4-equivariant. The pulled-back energy and mass forms have coefficients analytic in epsilon in every fixed C^m norm. The mass form is uniformly positive.

Here is the needed spectral reduction, rather than an unexplained multiplicity assumption. Conjugate by the square root of the positive volume density to the fixed L² space, and use a fixed positive spectral shift. The shifted Dirichlet inverse is a compact self-adjoint operator. Its resolvent on a contour separating the triplet from the remaining spectrum depends analytically in operator norm on epsilon: express the perturbed form inverse by the norm-convergent inverse of I plus its small bounded perturbation on H1_0, then compose with the compact L² embeddings. The contour integral projection P_epsilon consequently has rank3 for small epsilon, because ||P_epsilon-P0||<1 makes each projection restriction injective: P_epsilon x=0 for x in ran P0 would give ||x||<=||P_epsilon-P0||||x||, and the reverse restriction is identical. The two injections imply equal rank3. Each is an equivariant isomorphism; they are NOT asserted to be mutual inverses. The same contour argument, or min-max with the equivalent forms, excludes additional spectrum in the contour. Every operator and projection commutes with D4. Their range is therefore equivariantly isomorphic to the original span(phi_1,phi_2) plus span(phi_3).

The two-dimensional summand is the standard COMPLEX irreducible D4 representation: quarter-turn has distinct eigenvalues i,-i, and a vertical reflection interchanges their eigenlines. A complex matrix commuting with both is scalar. The one-dimensional summand is trivial. Thus the self-adjoint spectral operator on the rank3 range has two scalar analytic branches lambda_xy(epsilon), lambda_z(epsilon), the former of multiplicity2 and the latter of multiplicity1. It remains to prove they split.

For completeness the first matrix is derived from the moving whole Dirichlet boundary. Differentiating a normalized eigenbranch at0 in an Eulerian coordinate gives

 (-Delta-lambda_*)dot phi=lambda' phi,
 dot phi=-V_n partial_nu phi on the moving boundary.

Testing with each unperturbed phi_j and integrating by parts gives

 lambda' coefficients_i = -sum_j coefficients_j int_boundary V_n partial_nu phi_i partial_nu phi_j.

The same formula follows directly by differentiating the pulled-back forms, and therefore applies to every vector in the degenerate finite spectral subspace without first assuming a particular split. Only the outer boundary moves at first order, V_n=P2(n3); its area element is4dOmega. The elementary sphere moments int n_i²=4pi/3, int n_i^4=4pi/5, int n_i²n_j²=4pi/15 for i!=j follow by rotation invariance and int(n1²+n2²+n3²)²=4pi. They give

 int P2 n1²=int P2 n2²=-4pi/15,
 int P2 n3²=8pi/15,
 int P2 n_i n_j=0 for i!=j.

Hence the first matrix is

    eta diag(1,1,-2), eta=16pi a'(2)²/15>0.              (1.3)

Consequently lambda_xy=lambda_*+eta epsilon+O(epsilon²), lambda_z=lambda_*-2eta epsilon+O(epsilon²). For every sufficiently small positive epsilon they differ; by the preceding complete gap, the ENTIRE eigenspace at lambda_xy has dimension exactly2. E has no D4-invariant vector.

The graph is positive analytic and bounds a star-shaped region for small epsilon; its shell is connected and its exterior is connected. It has no continuous rotation symmetry. Indeed its centroid is0 by the coordinate sign symmetries, so any rotation axis of the bounded body passes through0. The degree2 spherical projection of its radial function is the nonzero epsilon P2(n3); a continuous axial rotation preserving this quadrupole must have axis n3. The nonzero epsilon² H4 term is not invariant under continuous rotation about that axis. No other axis is possible.

One more property of E will be used below. Take real D4-equivariant basis psi_x,psi_y of the doublet by applying the analytic projection to phi_1,phi_2 and the equivariant positive Gram normalization. In a spherical collar near the inner sphere their coefficients and all boundary derivatives depend continuously on epsilon, by local and boundary elliptic estimates applied to the pulled-back eigenfunctions. Let Lambda map an eigenfunction to the cosine and sine first azimuthal coefficients of its inner normal derivative at the equator. At epsilon=0 this maps phi_1,phi_2 to a'(1) times the coordinate basis, with a'(1)!=0. Reflection and quarter-turn show for small epsilon

    Lambda(a psi_x+b psi_y)=c_epsilon(a,b),
    c_epsilon real and nonzero.                          (1.4)

These evaluations are on the FULL inner sphere, where the fields are smooth. They do not require continuous rotation invariance of the deformed outer wall.

Scale by L=sqrt(lambda_xy)/k and orient the third axis along the original d. The eigenvalues divide by L², so the complete E is now exactly the k² doublet. The physical incident wave is still exp(ik x·d), coefficient1. In the auxiliary y=x/L coordinates it is exp(i sqrt(lambda_xy)y3), also coefficient1. An outgoing normalized scattered field s_y(y)=e^(i sqrt(lambda_xy)|y|)f_y(yhat)/|y|+O(|y|^-2) transforms to s_x(x)=e^(ik|x|)L f_y(xhat)/|x|+O(|x|^-2). Rotation merely composes the angular argument. Thus radiation, equality of complete far fields, coefficient and admissibility are preserved. No field at a different k or coefficient is silently used in S.

## 2. Actual average, reduced spectral estimate and the access obstruction

Let C satisfy S(B). For each g in D4, u_g(x)=u(g^-1 x) solves the actual A∪gC sound-soft problem with the SAME plane, since g fixes d and A. Its scattered part is outgoing and it is zero on every transformed old wall. Exterior uniqueness identifies this transformed field with that actual problem; no boundary condition for the UNION of the transformed obstacles is asserted.

All u_g are defined and homogeneous on X_C. This open set contains Omega and a neighborhood of cl Omega on the fluid side of A, because each gC is separated from B. Let w be their average. On Omega, w is D4-invariant and solves Helmholtz, with zero inner trace. The unitary group average is the orthogonal projection onto invariant functions in L²(Omega), and kills E. Therefore w is orthogonal to the complete E.

The fixed Dirichlet operator H=-Delta-k² on Omega has bounded inverse on E-perp. Explicitly its discrete real eigenbasis gives z=sum_(lambda_j!=k²) <w,e_j> e_j/(lambda_j-k²), with L² norm bounded by the inverse spectral-complement gap. The fixed elliptic graph estimate ||z||_H²<=C(||Hz||_L²+||z||_L²), with whole zero boundary, gives ||z||_H²<=C||w||. This estimate follows by flattening finitely many smooth boundary charts, tangential difference quotients and the equation for the second normal derivative; the interior estimate is Fourier cutoff. Thus partial_nu z on the whole outer wall is bounded in L² by C||w||. Green's identity, retaining the inner normal -nu_A, gives

 ||w||²=int_Omega (Hz)bar w
        =-int_boundaryB bar w partial_nuB z,             (2.1)

since z is zero on both walls, w is zero on A, and Hw=0. There is no omitted inner term. The outer trace of w is the group average of T, a contraction in L²(boundary B). Equation(2.1) yields the claimed C_shell estimate.

If T=0, u|Omega belongs to E and w=0 on Omega. If its component in X_C reaches infinity, analytic unique continuation gives w=0 on the exterior of a large ball. But w=p+s with coefficient-one p and outgoing s=O(1/r). On the ray rd this would imply exp(ikr)=O(1/r), impossible. This uses only fields where all are defined. No equality is passed through A or an image of C. At C empty the access condition holds, so T!=0. The unperturbed actual A-ball field is invariant under D4 and has zero E projection; M>0 by unique continuation and the unit plane.

The exact old T/J/data equivalence is included in the second appendix. Its matching proof glues the actual B/C field to a shell eigenfield only when BOTH zero trace and entire normal trace agree, with all C sources retained. Nothing in averaging replaces that full matching condition.

## 3. Quantitative propagation of the required actual trace

For a homogeneous w on a three-dimensional ball, W(x,t)=exp(kt)w(x) is harmonic in four dimensions. Complex harmonic functions obey the same ball-norm log convexity as real ones: expand in homogeneous harmonic polynomials, which are orthogonal on spheres. The squared ball norm is sum_l c_l s^(2l+4), c_l>=0. Cauchy-Schwarz at logarithmically equally spaced radii therefore gives

 ||W||_(B4(4r)) <= (||W||_(B4(r)) ||W||_(B4(16r)))^(1/2). (3.1)

This expansion is valid on every ball compactly inside the harmonic domain and extends to the stated radii by monotone limits if necessary; all large balls in S are contained in the source-free open set.

The upper comparison is ||W||_(B4(s))<=sqrt(2s)exp(ks)||w||_(B3(s)). The product B3(2r) times (-r,r) lies inside B4(4r), so its lower comparison is ||W||_(B4(4r))>=sqrt(2r)exp(-kr)||w||_(B3(2r)). Substituting in(3.1) yields

 ||w||_(B3(2r))<=C_r (||w||_(B3(r))||w||_(B3(16r)))^(1/2),
 C_r=2exp(10kr),                                          (3.2)

where the rounded exponential constant is larger than the calculated exp(19kr/2). Each next small ball in a chain is contained in the preceding B3(2r). With H as in S, induction gives the endpoint bound C_r² H^(1-alpha)(C_shell||T||)^alpha, alpha=2^-N. Repeated centers pad shorter chains without invalidating the estimate. Covering the exterior annulus by J0 endpoint balls gives its norm at most sqrt(J0) times this bound.

For the reverse annulus bound, use normalized Y00=1/sqrt(4pi). Its coefficient in p is sqrt(4pi)j0(kr); an arbitrary outgoing mean adds a h0^(1)(kr). With j0=sin(kr)/(kr) and h0^(1)=-i exp(ikr)/(kr), multiplication by r gives

 r w00(r)=b exp(ikr)+i sqrt(pi)/k exp(-ikr)               (3.3)

for some unconstrained complex b. On any radial interval of length pi/k the two exponentials are orthogonal. Therefore the squared L² annulus norm is at least the incoming l=0 contribution (pi/k²)(pi/k)=pi²/k³. Higher modes are orthogonal and nonnegative in this norm. This is an ACTUAL field lower bound independent of b and the other outgoing coefficients, not a monopole approximation of w. Combining with(3.2) proves S(B).

If a particular X_C component connects Omega to infinity, finite chains of the stipulated type exist: select paths to a finite cover of a compact outer annulus. Their finitely many compact images have positive distance from the closed solids, and subdivision followed by reducing a common r supplies all16r collars. This proves no UNIFORM r,N,H over moving C. Loss of finite-orbit access at a finite admissible geometry is allowed and is tested below.

## 4. Required angular covering by finite retained balls

For a ball with center p, radius a<|p|, a radial half-line intersects its closure precisely on the direction cap of angular radius arcsin(a/|p|). Its exact area is2pi(1-sqrt(1-q²)), q=a/|p|. Since B is star-shaped about0 and A is concentric, a ray missed by EVERY image ball starts in the connected shell and continues to infinity in X_C. Thus T=0 requires the union of all these caps to cover S². The union bound, allowing overlaps and repeated images, gives

    8 sum_j(1-sqrt(1-q_j²))>=2.                          (4.1)

Because 1-sqrt(1-q²)<=q² for0<=q<=1, sum q_j²>=1/4. If q_j<=delta, sum q_j²<=delta sum q_j, giving the weighted-radius lower bound. Under a strict violation of(4.1), the complement of the finite closed cap union is a nonempty open set of missed rays, not merely a formal measure-zero access curve. The necessary cost applies to the actual T=0, regardless of modal loading, mass or field norm. It is not sufficient for an orbit barrier or a second zero wall.

## 5. Convert that threshold to the COMPLETE old-background interaction operator

We first prove the required far-far remainder bound without dropping A. For fixed A and k, Phi_k(x,y) restricted to the compact boundary A has every fixed C^m norm at most C_m/|y| for remote y. Its negative Dirichlet data generate R_A(.,y) by the complete outgoing A inverse. The bounded fixed-domain inverse and regularity give trace/normal norms on a fixed enclosing sphere at most C/|y|. Green representation on that sphere, retaining BOTH its value and normal terms, gives uniformly for remote x

    |R_A(x,y)|<=K/(|x||y|).                             (5.1)

Alternatively the complete spherical expansion in the appended foundation gives the same bound. There is no truncation, and k is fixed. Choose R0 larger than the fixed enclosing sphere and16pi K. For distinct centers of moduli r_i,r_j>=R0,

 |G_A(p_i,p_j)| >= 1/(4pi|p_i-p_j|)-K/(r_i r_j)
                >= 1/[8pi(r_i+r_j)].                   (5.2)

The final inequality follows from r_i+r_j>=|p_i-p_j| and K(1/r_i+1/r_j)<=1/(8pi). For a minimum-modulus center i this is at least1/(16pi r_j).

The scaled exact several-sphere operator in S is obtained by writing the physical field as u_A plus sum_j a_j int G_A(x,p_j+a_j eta)mu_j(eta)dS_eta and imposing its WHOLE zero trace on every new sphere. G_A enforces the old A wall and full reaction. Its diagonal is the stated exact free singular kernel plus R_A, and its off-diagonal is the stated complete kernel. The original incident field enters only the actual right side -u_A(p_i+a_i xi). No independent coefficients or fields are prescribed.

S0 has eigenvalues1/(2l+1) on unit-sphere degree l: separate the harmonic inside/outside single-layer potential, match its continuous boundary value and its derivative jump, and solve the two radial powers r^l,r^(-l-1). This also shows its mean eigenvalue is1. The spectral weights define an isomorphism H^-1/2 to H^1/2 and mean projection has norm1 on each. The exact full K_a is thus well defined. Its diagonal difference and every off-diagonal are compact after S0^-1 on H^-1/2; off-diagonal smoothness follows from separation. Compactness of the diagonal Helmholtz-minus-Laplace singularity follows from its two-order softer local kernel, or the sphere harmonic eigenvalue asymptotics in the supplied foundation. This fact will be used for invertibility, not for the norm lower bound.

If f is homogeneous Helmholtz on a neighborhood of a closed ball, its full spherical average about the center solves m''+2m'/r+k²m=0 with m(0)=f(center),m'(0)=0. Hence the EXACT average is j0(kr)f(center). Apply this identity in each variable to G_A on two disjoint spheres, each separated from A and the other closed ball. With a constant density1 in block j, the mean of the off-diagonal output in block i is

    4pi a_j j0(k a_i)j0(k a_j)G_A(p_i,p_j).              (5.3)

S0^-1 preserves this mean. The remainder R_A satisfies the same local homogeneous equations, so it is included in(5.3); no addition theorem for free space has replaced it.

Set the input in minimum-center block i to0. In every other block choose a constant of modulus1 whose phase makes the scalar in(5.3) positive real. All input H^-1/2 norms are sqrt(4pi) in the chosen common spectral convention. The norm of output i is at least sqrt(4pi) times its mean modulus. Therefore the operator norm is at least the sum of absolute values in(5.3). For0<=t<=1, j0(t)=sin(t)/t>=1-t²/6>=5/6, including t=0 by continuity. Combining with(5.2) gives

    ||K_a|| >=(25/144)sum_(j!=i) a_j/r_j.               (5.4)

The input i=0 means no diagonal cancellation was silently assumed; the lower bound holds for the whole operator with every other block present. At T=0 and qmax<=1/16, (4.1) gives sum q_j>=4 and the omitted q_i is at most1/16. Thus(5.4)>=25*63/(144*16)=1575/2304>1/2.

This shows a REQUIRED finite departure from the precise global fixed-A Neumann regime, rather than only a lower bound for the response of an arbitrary test vector. It does not identify sum radii with a free-space guess for the inverse, and it does not exclude recentering a sequence of local solves at changing backgrounds.

To make the limit explicit, the physical inverse need not cease to exist at this threshold. The finite scaled system is identity plus compact after S0^-1. If its homogeneous density generated a potential zero on all new spheres, then it is zero outside A and the balls by connected-exterior outgoing uniqueness, with zero A boundary already enforced. Inside each new ball it is a homogeneous solution with zero Dirichlet trace. The first Dirichlet eigenvalue of a radius-a_j ball is pi²/a_j², so k a_j<=1<pi excludes interior resonance. The potential is therefore zero inside each ball too. Its derivative jump gives every density zero. Fredholm index0 now gives invertibility. Exceeding1/2 is loss of the uniform sufficient perturbation estimate, not a physical singularity or nonexistence theorem. There is no asserted bound on the inverse norm after it is crossed.

## 6. A finite orbit barrier with connected individual exteriors

For R=10L,w0=L set b0(n)=(3/4-n1)/2. The set C0 is supported in a fixed annulus near R, since -1/8<=b0<=7/8. On its boundary define F(r,n)=((r-R)/w0)²-b0(n). At a boundary point with r!=R the radial derivative is nonzero. If r=R, then n1=3/4 and the tangential gradient of n1 on S² is nonzero. Thus grad F!=0 on the entire compact boundary: it is analytic, one-sided and has no rim corner. This checks BOTH radial faces and their joining rim, not a cut-out shell with unrounded edges.

The angular base {b0>0}=S²\{n1>=3/4} is connected, with interval radial fibers. Thus C0 is connected. Its exterior is connected: points at angles with b0<0 have a full radial channel. At b0=0 the midpoint r=R is on the wall and is NOT fluid; every actual fluid point on that ray has r<R or r>R and can move radially to the respective inner/outer free region. At b0>0 each fluid point is likewise on the inner or outer side of its closed radial fiber and connects to the corresponding free region. These two regions connect through the positive angular aperture n1>3/4. The same paths work after adding A or B, because both are star-shaped and contained strictly inside R-w0, and their own exteriors within that inner region are connected. The obstacle C0 is strictly separated from B for small epsilon. All boundaries are compact smooth, at finite fixed positive aperture and thickness.

For every n, b0(n)+b0(R_pi n)=3/4>0. Hence at least one of the two obstacles contains Rn in its OPEN interior. Their union contains the whole separating sphere |x|=R. Since Omega is inside it, its X_C0 component cannot reach infinity. This gives the promised exact hostile countertest to any inference of orbit access from individual admissibility, or of actual geometric degeneration from loss of that orbit access.

## 7. Test the ACTUAL response at the finite escape

Let sigma be reflection in ANY plane containing the d-axis, and suppose C is sigma-invariant. A and the original plane are sigma-invariant. Then by actual exterior uniqueness u(sigma x)=u(x) throughout G_(A∪C). No such symmetry is assumed for B if sigma is not in D4.

Suppose nevertheless T=0. The complete shell field is e=a psi_x+b psi_y in the real basis from(1.4). On the inner sphere, the normal derivative of the actual u is sigma-invariant. Its first azimuthal-harmonic coefficient vector is therefore fixed by the ordinary two-dimensional reflection in angle phi0 of that vertical plane. Formula(1.4) makes this vector c_epsilon(a,b), with c_epsilon nonzero real. The fixed space of this real reflection, complexified, is one complex dimension and is spanned by a real vector (cos phi0,sin phi0). Hence (a,b)=c(v1,v2), c complex and (v1,v2) real. The ENTIRE shell field e, not only its first harmonic, is c times a real eigenfunction.

If e=0, unique continuation already contradicts the incident plane. Otherwise choose the phase of c. The imaginary part of the phase-rotated actual u vanishes on Omega and hence everywhere in its connected actual exterior. Along x=rd outside a large ball, however, u(rd)=exp(ikr)+O(1/r). For any fixed phase theta choose r_n tending to infinity with kr_n-theta=pi/2 modulo2pi. Its imaginary part tends1, contradiction. This is the classical original-plane constant-phase test, now applied via the genuinely complete finite-doublet inner map. No reflection of an eigenfunction through an inaccessible outer solid was used.

C0 has the first/third-plane reflection, so its actual T is nonzero even though orbit access fails. More generally this rules out every allowed C with any vertical reflection, not arbitrary C. This is the executed full physical test of the finite aperture, not a conclusion from a closed eigenvalue alone.

## 8. Break that symmetry at finite geometry and test what survives

For b_eta=b0+eta n2n3, the regular level-set boundary from section6 persists for small eta by compactness and the nonzero gradient. The smooth vector field -partial_eta F_eta grad F_eta/|grad F_eta|², cut off in a fixed tubular neighborhood, integrates to ambient diffeomorphisms identifying the nearby boundaries; it is identity near A,B and infinity. This preserves one-sidedness, components, separation and all individual exterior connections. Also b_eta(n)+b_eta(R_pi n)=3/4 exactly, so the same finite orbit barrier remains.

There is NO vertical reflection symmetry for eta!=0. If such a reflection preserved C_eta, it would preserve the positive radial fibers and hence b_eta on the open set where b_eta>0. Analytic continuation on S² would give equality of the entire polynomial restriction. Its degree1 spherical harmonic is -n1/2, so the vertical plane must contain the first axis, namely the first/third plane. But that reflection changes the sign of the degree2 n2n3 term, impossible for eta!=0. Thus this is a genuine symmetry-breaking escape, not merely rotation of the old round aperture.

It still does not instantaneously supply a physical zero. Here is the actual response bound. Truncate outside all moving solids by a fixed sphere and impose the COMPLETE outgoing DtN there. Pull back the full zero-boundary solution using the above diffeomorphism, which is identity at the outer sphere and near B. The forms satisfy ||A_eta-A0||_(H1->H^-1)<=C|eta|; the incident boundary load at the outer sphere is exactly fixed. The fixed exterior form A0 is invertible by the appended foundation. If ||A0^-1(A_eta-A0)||<=1/2, the Neumann inverse gives

 ||u_eta pulled back-u0||_H1 <=2||A0^-1|| C|eta| ||u0||_H1.

Restriction and the trace theorem on the fixed interior surface B (or local homogeneous regularity in its collar) imply the stated ||T_eta-T0||_L²<=K|eta|. Both responses include every C/A interaction and the same unit incident load; this is not a fixed scattered-field fit. Since ||T0||>0, choose |eta|<||T0||/(2K) in the established interval to retain ||T_eta||>=||T0||/2>0.

No claim is made about larger symmetry-breaking changes. The upper bound uses the actual fixed-background inverse, not a uniform estimate over arbitrary shapes. This test shows that a finite legal orbit barrier exists, that a round version is physically excluded, and that a genuinely broken-symmetry small deformation remains excluded by actual continuity. It supplies no near-root and does not prove that all finite asymmetric barriers fail.

## 9. Source accounting, old/new contribution and first open line

Every total field in this proof is the actual unit-plane response on its own connected exterior. Its zero extension across its own solids would retain the solid-outward normal source on every old/new wall. We never form such an extension to infer source removability. The average w is used only on the intersection fluid, with all differing boundary sources outside that domain. The Green reaction in(5.1) and every term in the exact several-ball system are retained. Where nonzero trace differences are represented on an auxiliary sphere, both single and double layer terms are included. Q always belongs to the actual scaled complete shell and is not frozen under a later shell change.

The phase022 perpendicular-normal compact-propagation argument predates phase063; its full relevant proof was checked and credited in CONTRIBUTION_CORRECTION. The earlier phase063 quantitative and nonlinear extension concerns arbitrary compatible residuals. The present proof instead derives a cost forced by the required ACTUAL T=0 on an explicitly constructed non-simple shell. It excludes a fixed-background retained-small-ball response regime, not every incremental controller or physical comparison geometry.

The supplied old full outgoing proof and exact T/J matching interface close the background dependencies. The spectral contour, finite-group, annulus, cap and exact two-sphere-mean arguments above supply the new carrying steps in full. Public primary context was checked against Suzuki–Tsuchiya, arXiv2309.00273v1, Theorem1 and its proof via Theorems10/12 and Lemma11: on the paper's differentiably pulled-back bounded-domain energy/mass forms, a multiple eigenvalue's first one-sided derivatives are the eigenvalues of the restricted matrix dot A-lambda dot B in a mass-orthonormal basis. Here the smooth all-Dirichlet analytic deformation meets those hypotheses; the needed matrix and exact D4 multiplicity are independently derived in section1. That bounded spectral theorem contains no scattering, positive shape control or endpoint result. No uninspected Runge bound, published full-class inverse claim, or old verdict is imported.

First unproved terminal line: full actual Cauchy matching at a finite sufficiently asymmetrical common geometry after leaving the excluded global small-perturbation regime, while controlling the actual response and all admissibility. The proof neither constructs that geometry/field pair nor proves every such candidate impossible. Original UNRESOLVED.
