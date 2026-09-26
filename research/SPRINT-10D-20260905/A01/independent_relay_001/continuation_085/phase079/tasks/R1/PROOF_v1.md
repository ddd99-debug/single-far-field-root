# Full author proof: actual common-background deformation obstruction

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Complete proof of STATEMENT_v1.md, within its exact scope. No verifier was called by R1. No statement about existence of an original pair is inferred from assuming one.

## 0. Objects and dependency boundary

The exact original input and full C084 Part II proof were read. The C084 reduction supplies only the stated hypothetical pair, the compact active K_*, its separation from all retained C, and the equality of the ACTUAL total fields on E. All original smooth-wall components, including shared material inside K_*, remain in A_j. Every hidden common-fluid pocket remains in int(K_*); its two actual fields are never identified unless independently justified.

Fixed smooth-obstacle existence, local smooth Dirichlet regularity, outgoing expansion and Rellich are the carrying foundations reproduced in the staged C084 proof. The relevant mechanisms are recalled here. A smooth original Dirichlet wall has a smooth one-sided field up to it by flattening, tangential difference quotients and use of the elliptic equation to recover normal derivatives. A zero-trace field extended by zero across that wall is locally Lipschitz; its first weak derivatives are the exterior derivatives extended by zero. Its second derivatives retain the actual normal source. A Helmholtz field is real analytic in its TRUE open domain, for example because exp(kt)u(x) is harmonic in one higher real variable. Analytic continuation is used only on connected G_j or E. For a genuine outgoing field z outside a ball,

    z(r theta)=exp(ikr) f(theta)/r+O(r^-2),
    partial_r z=ik exp(ikr) f(theta)/r+O(r^-2),

uniformly in theta. Its exterior spherical harmonic coefficients are nonzero fixed multiples of those of f, so f=0 implies z=0 outside the ball, then on its connected domain. These facts can also be derived from the outgoing Green representation on a fixed sphere. They apply to the scattered field or derivatives, never to the total plane-plus-scattered field as outgoing.

The new proof uses no regularity of the boundary of K_* or of Omega_j. The only exterior theorem consulted is contextual Kirsch1993, recorded in SOURCES.md; the required deformation proof, with multiple physical components allowed, is given below.

## Lemma 1. Rough bounded defects and their real eigenspaces

For j=1,2 define Omega_j=int(K_*) intersect G_j. Then Omega_j is bounded and open. At least one is nonempty. If two smooth one-sided material configurations differ, there is an open strict difference D_(3-j) minus closure(D_j) for some j: a material difference point on the other wall can be displaced into its exterior half-chart while remaining in the first open material. This strict difference lies in int(K_*) and G_j. Thus the assertion follows.

Every boundary point of Omega_j either lies on the original boundary of D_j or lies on boundary(K_*) outside D_j. To see this, use the elementary inclusion boundary(A intersect B) subset (boundary A intersect closure B) union (closure A intersect boundary B), with A=int(K_*), B=G_j; also boundary(int K_*) subset boundary K_* because K_* is closed. At a point x in boundary(K_*) that lies in G_j, x belongs to the OTHER original active boundary: boundary(K_*) is contained in closure(A_1) union closure(A_2), since any point off those materials is in an open common-fluid component, hence either inside K_* or in E. It cannot be an interior point of the other material because that would put it in int(K_*). Thus x is on its wall. Moreover x belongs to closure(E): for a compact component separated from C, the complement of K_* in a neighborhood is exactly E, so boundary(K_*) is a subset of boundary(E).

Suppose v_1,v_2 are smooth Helmholtz fields on G_1,G_2, smooth from the fluid side of all active original walls, zero on those WHOLE active walls, and v_1=v_2 on E. Values on C are irrelevant to this lemma because C is positively separated from K_*. Then v_j is continuous on closure(Omega_j), with zero value on its whole boundary. At its own-wall points this is the physical trace. At the remaining boundary points x described above, take x_n in E tending to x. The other field tends to its zero physical trace, and v_j is smooth through x because x is in G_j. Hence v_j(x)=0.

There is a Lipschitz extension of v_j to a neighborhood of K_*: locally extend by zero across its OWN active walls. This uses only the original smooth zero walls; no extension through C is needed. Finite charts on a compact neighborhood give a bound L. The restriction to Omega_j therefore obeys

    |v_j(x)| <= L dist(x,boundary Omega_j).

One may take a nearest boundary point and use the Lipschitz extension; for far interior points enlarge L by a bounded-value constant if necessary. Choose a Lipschitz scalar cutoff eta_epsilon(dist(x,boundary Omega_j)) which is zero for distance<=epsilon, one for distance>=2epsilon and has slope at most 2/epsilon. Then eta_epsilon v_j has compact support in Omega_j. Its H^1 difference from v_j tends to zero: the ordinary gradient term is supported in the shrinking interior boundary layer, while |v_j grad eta_epsilon|<=4L there. The measure of that layer tends to zero by dominated convergence, since every point of the open Omega_j has positive boundary distance. Each cutoff product can be mollified inside Omega_j. Therefore v_j|Omega_j belongs to H_0^1(Omega_j), without any trace theorem or integration over its rough boundary.

The Helmholtz equation tested first against C_c^infinity(Omega_j), then by H_0^1 density, proves that both real and imaginary parts lie in E_j^R. In particular the lemma applies to the original v_j=U_j.

Finally E_j^R is finite dimensional. Extend every H_0^1(Omega_j) function by zero into a fixed cube. This is an H_0^1 extension by its defining C_c^infinity approximation. The embedding into L^2 is compact: expand the zero extension on a larger fixed cube in its Fourier basis; the squared high-frequency L^2 tail is bounded by M^-2 times the H^1 bound, and finitely many low coefficients have convergent subsequences. If an infinite L^2-orthonormal family existed in E_j^R, its members would satisfy ||grad v||_2^2=k^2||v||_2^2=k^2, contradicting that compactness. Write m_j for its finite real dimension. Its complexification E_j^C has complex dimension m_j. QED.

## Lemma 2. Common density cannot vanish on an open patch

The fluid collar of every original wall of C is in E because C is separated from K_*. Thus U_1=U_2 there and their SAME-ORIENTED physical normal derivatives agree; call the common derivative q on P.

If q vanished on a nonempty relatively open subpatch P_0, the original U_1 would have both zero Dirichlet and zero normal traces on P_0. Extend it by zero across a smaller one-sided wall chart. Integration by parts gives no value-jump or normal-source distribution there, so the extension solves the homogeneous Helmholtz equation weakly on the whole chart. Elliptic regularity and interior analyticity make it an analytic function, zero on the open material half-chart, hence zero also on a nonempty fluid open set. Continuation on connected G_1 gives U_1=0 everywhere there. This is impossible because U_1=p+O(1/r), with |p|=1. Therefore q has no open zero set on P. In particular {q!=0} is dense in P.

Consequently, if a continuous real or complex f on P satisfies fq=0, then f=0. This argument permits q to have any closed nowhere dense zero set; nonvanishing everywhere, transversality, analyticity of C and finite zero sets are not assumed. QED.

## Lemma 3. Genuine finite-parameter common normal graphs and C^2 fields

Fix finitely many real h_a in C_c^infinity(P), a=1,...,N. Let nu_C be the material-to-fluid unit normal. A compact smooth C has a positive tubular radius rho. Since each h_a has support compactly inside P and dist(C,K_*)>0, choose smooth real vector fields V_a on R^3, supported in a compact collar of that support and disjoint from K_*, such that V_a=h_a nu_C on boundary C. They are zero near every A_j and outside a large sphere S_R containing all obstacles. Extend the normal field through its smooth collar and multiply by a cutoff to construct them explicitly.

For t in R^N put V_t=sum t_a V_a, T_t(x)=x+V_t(x). Let

    M_0=(sum ||V_a||_infinity^2)^(1/2),
    M_1=(sum ||DV_a||_infinity^2)^(1/2),
    delta_geom=min{1/(2 M_1),rho/(2 M_0)},

omitting a restriction whose denominator is zero. Shrink this positive radius if needed so the chosen collar and normal graph chart are preserved. For |t|<delta_geom, ||DV_t||_infinity<1/2; T_t is globally injective by |T_t(x)-T_t(y)|>=|x-y|/2, surjective by the contraction solution x=y-V_t(x), and is a C-infinity diffeomorphism by the inverse function theorem. It fixes K_* and the exterior of its compact support. Thus

    D_j(t)=T_t(D_j)=A_j union T_t(C)

has the required normal graph boundary and all original admissibility properties. Connectedness of each exterior is preserved by the diffeomorphism. Every component of C is retained; only the prescribed patch moves. Distinctness remains because the different A_j are fixed. No topology or component is lost.

Here is the full local C^2 argument for the actual far-field map. It avoids any assumption about an interior Dirichlet eigenvalue. Put X_j=B_R minus closure(D_j) and

    V_j={u in H^1(X_j;C): u has zero trace on every inner physical wall}.

All boundaries here are ORIGINAL smooth walls or S_R. Let T_out be the genuine outgoing exterior Dirichlet-to-Neumann operator on S_R, with radial orientation into the exterior. For spherical harmonic degree l its multiplier is

    t_l=k h_l^(1)'(kR)/h_l^(1)(kR).

The real spherical Bessel Wronskian j_l y_l'-j_l' y_l=(kR)^-2 shows h_l^(1)(kR)!=0 and

    Im t_l=1/[k R^2 |h_l^(1)(kR)|^2]>0.

The elementary finite inverse-power formula for h_l^(1) gives t_l=-(l+1)/R+O((l+1)^-1). Thus T_out:H^(1/2)->H^(-1/2) is bounded, and its difference from the real diagonal T_0 with multiplier -(l+1)/R is compact between these spaces (its high-mode norm tends to zero).

At t=0 define the form

    a_j,0(u,v)=integral_Xj (grad u dot grad conjugate(v)-k^2 u conjugate(v))
                    -<T_out gamma u,gamma v>.

Compare with the positive coercive form integral(|grad u|^2+|u|^2)-<T_0 gamma u,gamma u>. Its Riesz operator is an isomorphism. The difference is compact, using compact H^1(X_j)->L^2(X_j) and the preceding compact spherical multiplier. Compactness on the smooth bounded X_j follows from finite smooth-chart extension to a cube and the Fourier-tail argument in Lemma 1. Thus a_j,0 is Fredholm of index zero. Its kernel is zero: glue the trace to the full outgoing spherical solution, use the weak outer conormal equality to obtain an outgoing homogeneous field with zero WHOLE original Dirichlet wall, and take imaginary parts of Green's identity. The strict positive Im t_l forces every spherical trace coefficient to zero; the normal data are zero as well, and continuation on connected G_j gives zero. Therefore the form operator A_j,0:V_j->V_j^* is invertible with a finite inverse norm B_j.

Pull back the actual total solution by T_t. With B_t=DT_t, J_t=det B_t and A_t=J_t B_t^-1 B_t^-T, its fixed-domain form is

    a_j,t(u,v)=integral_Xj [A_t grad u dot grad conjugate(v)
                          -k^2 J_t u conjugate(v)]
                     -<T_out gamma u,gamma v>,                 (6)
    a_j,t(u_j(t),v)=<partial_r p-T_out p,gamma v>.              (7)

The right side is independent of t because T_t is identity near S_R. These equations impose the original p, not an adjusted illumination. The matrices A_t and J_t are real analytic functions of finite-dimensional real t in L^infinity, as follows from the uniformly convergent matrix inverse series when ||DV_t||<1/2. Their derivatives up to every fixed order are bounded on a smaller closed parameter ball. Consequently the form operators A_j,t are real analytic in operator norm. Choose a finite constant C_j such that ||A_j,t-A_j,0||<=C_j|t| there and let

    delta_op=min_j (2 B_j C_j)^-1,

again omitting zero denominators. For |t|<min(delta_geom,delta_op), the inverse exists by a Neumann series and ||A_j,t^-1||<=2B_j. Equations (6)-(7) therefore give actual u_j(t) depending real analytically in H^1(X_j).

This inverse construction is identified with the physical field by the same outgoing gluing and uniqueness just proved. No deformation family is inferred from an approximate residual. The far-field map is a bounded linear function of the actual outer trace gamma u_j(t)-p: use the outgoing spherical solution or Green representation on S_R and the bounded T_out to map H^(1/2) into L^2(S^2). Hence F(t)=U_D2(t)^infinity-U_D1(t)^infinity is C^2, indeed real analytic, into the FULL complex L^2 far-field space.

For explicit bounds in terms of fixed analytic objects, differentiate A_j,t u_j(t)=f_j. On the smaller closed parameter ball,

    D u_j=-A_j,t^-1 (D A_j,t) u_j,
    D^2 u_j=A_j,t^-1[(D A_j,t) A_j,t^-1(D A_j,t)
                   +(D A_j,t) A_j,t^-1(D A_j,t)-D^2 A_j,t]u_j,

where the first two terms have the respective ordered parameter directions. Bounded inverse, first and second coefficient derivative norms, ||f_j|| and the bounded outer far-field operator give a finite M=sup ||D^2 F(t)||. No numerical or geometry-independent value is asserted. Along any segment inside this ball, the Banach-valued integral Taylor formula gives

    ||F(t)-F(0)-DF(0)t|| <= M |t|^2/2.                       (8)

Finally identify the Eulerian derivative. The material derivative dot u_j on the fixed reference domain has zero trace on the physical walls. Subtract V_h dot grad U_j to obtain z_j. Differentiating the constant-coefficient equation at fixed interior points, or differentiating (6) and integrating its coefficient derivative terms by parts, gives (Delta+k^2)z_j=0 in G_j. Smooth local elliptic estimates justify that differentiation in every fixed compact interior and at the fixed smooth boundary after pullback: first H^1 differentiability was proved, tangential difference quotients give uniform higher local estimates, and their differentiated equations give convergence in these orders. On the wall,

    z_j=dot u_j-V_h dot grad U_j=-(V_h dot nu_j) q_j,

because U_j=0 makes its tangential gradient zero. Thus z_j=-h q on P and zero on ALL other walls. The outer derivative is outgoing since T_t is identity near S_R and the incident right side is fixed. Its full far field is DF_j(0)h. This proves exactly the physical derivative characterization in the statement for all original components. QED.

## Lemma 4. Outgoing restrictions, conjugation and the traveling-plane reserve

Fix j with nonempty Omega_j and let h_1,...,h_r be any FINITE real-linearly independent elements of ker L. By Rellich the two outgoing derivative fields z_1[h_a],z_2[h_a] coincide on E. They have zero active-wall traces. Lemma 1 gives

    v_a=z_j[h_a]|Omega_j in E_j^C.

The v_a are COMPLEX linearly independent. If sum c_a v_a=0, the outgoing field Z=sum c_a z_j[h_a] vanishes on the nonempty open Omega_j, then on connected G_j. Its boundary value on P is -q sum c_a h_a=0. Lemma 2 yields sum c_a h_a=0. Taking real and imaginary parts and using real independence of the h_a gives every c_a=0. Thus the complex span V of the v_a has dimension r. This complexification is algebra inside linear PDE solution spaces; each physical shape parameter remains real.

V intersects its complex conjugate only in zero. Indeed if Z|Omega_j=conjugate(Y)|Omega_j for two outgoing linear combinations, continuation gives Z=conjugate(Y) on G_j. On the far exterior this is both an outgoing and incoming field. The outgoing and conjugate-outgoing Sommerfeld conditions imply (partial_r-ik)Z=o(1/r) and (partial_r+ik)Z=o(1/r), hence Z=o(1/r). Its outgoing far field is zero, so Z=0 by Rellich and continuation. This proves V direct-sum conjugate(V), of dimension 2r. No reality hypothesis is imposed on arbitrary source densities.

Now u=U_j|Omega_j and conjugate(u) also belong to E_j^C by Lemma 1. They contribute TWO more independent directions modulo V+conjugate(V). Suppose

    alpha u+beta conjugate(u)+v+conjugate(w)=0                (9)

with v,w in V. Continue the corresponding actual fields to all of G_j. Every scattered or derivative term is O(1/r), whether outgoing or its conjugate, so

    alpha exp(ik x dot d)+beta exp(-ik x dot d)=O(1/|x|).

Choose a unit e perpendicular to d. For every fixed real c, x=c d+R e lies in G_j for all sufficiently large R. Let R tend to infinity. Then

    alpha exp(ikc)+beta exp(-ikc)=0 for EVERY real c.

Taking c=0 and c=pi/(2k) gives alpha+beta=0 and alpha-beta=0, hence alpha=beta=0. Equation (9) then has v+conjugate(w)=0; the preceding outgoing/incoming argument gives v=w=0. Consequently

    2r+2 <= dim_C E_j^C=m_j.                               (10)

This is the point where the exact original traveling plane enters, beyond the automatic compact-source moments. A real standing incidence would not give the two independent directions used here. The arbitrary actual C determines q and all z_j throughout this proof and has not disappeared from the PDE.

Since every finite independent subset of the real kernel has size at most floor((m_j-2)/2), the real kernel is finite dimensional with that bound. Taking r=0 also proves m_j>=2. If H were mapped to a finite-dimensional real range as well, choosing more than (kernel dimension plus range dimension) independent bump functions would contradict finite-dimensional rank-nullity on their span. Thus L has infinite real rank. QED.

## Lemma 5. Actual nonlinear breaking and chart codimension

For one h outside ker L, Lemma 3 constructs the actual pair D_j(t), with F_h(0)=0 because the baseline pair is matched, F_h'(0)=Lh and ||F_h''||<=M_h on a smaller closed admissible interval. Formula (8) gives (2). Put c_h=||Lh||>0. If 0<|t|<min(delta_h,c_h/M_h), where delta_h is any closed-ball radius strictly below the geometric and operator radii in Lemma 3, then

    ||F_h(t)||>=|t|c_h-M_h t^2/2>=|t|c_h/2>0.

When M_h=0 the same conclusion holds throughout the admissible interval. Thus the first-order obstruction is actually applied to legal finite physical changes, not left as a formal derivative.

For an arbitrary independent N-chart put H_N=span_R{h_a} and r=dim_R(H_N intersect ker L). Its derivative T=DF(0):R^N->Y, with Y=L^2(S^2;C) viewed as a real Hilbert space, has real rank q_0=N-r by ordinary finite-dimensional rank-nullity. Since r<=b, q_0>=N-b.

For q_0>0 choose a real basis e_1,...,e_q0 of range(T). The real Gram matrix G_ab=Re integral e_a conjugate(e_b) is positive definite. Its inverse defines bounded real linear functionals ell_a on Y with ell_a(e_b)=delta_ab. The map g(t)=(ell_a(F(t))) to R^q0 has surjective derivative at zero. The finite-dimensional implicit-function theorem gives that g^-1(0) is, locally near zero, a C^1 submanifold of codimension q_0. Every exact match F(t)=0 lies in it. For q_0=0 the whole parameter neighborhood is the vacuous containing manifold. No claim that F^-1(0) itself is smooth follows or is used.

If r=0, the smallest singular value sigma=min_(|t|=1)||Tt|| is positive by compactness of the Euclidean unit sphere and injectivity. The actual Taylor bound gives ||F(t)||>=sigma|t|-M|t|^2/2, hence (5) for 0<|t|<min(delta,sigma/M), with the obvious M=0 convention. Its exact matching set is locally only t=0.

Such an injective N-chart exists for every finite N. H is infinite dimensional (take disjointly supported smooth bumps inside P); its kernel is finite dimensional. Choose h_1 outside the kernel and inductively h_(n+1) outside ker L+span{h_1,...,h_n}; this is possible since the excluded space is finite dimensional. The resulting span has zero intersection with the kernel. Every h has compact support in P and hence gives the legal chart of Lemma 3.

For the concrete low-multiplicity application, if a nonempty defect has m_j=2 or 3, (10) forces r=0 for the FULL real kernel. Thus every nonzero h is outside it and every finite independent chart is injective. The inequalities just proved apply immediately. This is a conditional consequence for any actual original pair meeting that explicit spectral condition; it neither assumes nor produces a known such pair. QED.

## Main scoped theorem and first open arrow

Under exactly the hypotheses of STATEMENT_v1.md, Lemmas 1-4 prove A, Lemmas 3 and 5 prove B, and Lemma 5 proves C. They retain arbitrary rough K_*, all hidden fields, every physical source and all common-background feedback. The proof never treats the compact difference with original wall sources as a homogeneous eigenfield on an artificial enclosure: the eigenspaces occur ONLY on the actual bounded open defects Omega_j, where the restricted individual field is truly homogeneous and has its whole zero boundary established point by point.

The original alternatives remain UNRESOLVED. Nonrobustness does not negate an isolated equal-data pair at the base parameter. The first open physical arrow is exclusion or construction of that isolated original configuration, including the C-empty case; neither the kernel estimate nor arbitrary finite chart codimension supplies it.

Reproduce by checking the exact geometry and boundary-zero argument in Lemma 1, the common-density Cauchy argument, the fixed-domain variational inverse and Taylor bound, and then the 2r+2 independent-vector argument. No floating-point computation, sampled far field, hidden axiom, or consensus is a proof premise.
