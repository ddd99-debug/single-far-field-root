# Proof candidate: exact zero tensor, finite connected material, unequal full data

This proof uses the exact original k,d,unit plane throughout. It carries the complete derivations in PROOF_OR_ATTEMPT.md Sections2,4-7, reproduced in the precise form needed below. No original full theorem is claimed.

## 1. Exact identities and the satellite expansion

For any actual smooth obstacle, V_e=P_eU, P_e=partial_e-ik(e.d), is outgoing because P_e p=0. Its complete wall data are

    V_e=(e.nu)q,
    partial_nu V_e=e_T.grad_Gamma q-H(e.nu)q-ik(e.d)q.

Green's identity consequently expresses Q_Gamma as the imaginary flux of V_e. On an enclosure B of an entire material cluster, disjoint from other material,

    Q_cluster(e)=integral_boundary(B) Im(conj(V_e)partial_n V_e).       (1)

Every connected component of boundary(B) has its actual outward orientation. For a whole obstacle, the same quantity is k^3/(16 pi^2) times the full angular integral of [e.(theta-d)]^2|f(theta)|^2, strictly positive for e nonzero and nonempty obstacle. Positivity at infinity does not give positivity on B.

Let C be a fixed background ball and let U_C be its actual original-plane field. At a fixed exterior point z add a small sphere of radius r. The exact outgoing Dirichlet Green representation with G_C=Phi+H_C gives the scaled sphere equation

    (S_(kr)+r H_r)tau=U_C(z+r omega),

where S_t has degree-l eigenvalue i t j_l(t)h_l(t), uniformly comparable to 1/(2l+1) for small t. Its inverse and the smooth feedback kernel give a regular exciting field v_r=U_C+O(r) in every fixed C^m neighborhood of z. This is an exact convergent Neumann equation including feedback from C.

Writing A=v_r(z), g=grad v_r(z), T=D^2v_r(z), the COMPLETE actual normal trace satisfies

    q_r=A/r-ikA+3g.omega
           +r[(5/2)T[omega,omega]+(k^2/3)A]+O_(C1)(r^2).            (2)

The l>=3 tail is O_(C1)(r^2), not set to zero: compare regular coefficients on a fixed radius rho with the exact derivative multiplier -i/(k r^2 h_l(kr)); the bound C(2l+1)r^(l-1)rho^(-l) gives a convergent geometric tail. Also tr T=-k^2 A. Exact spherical moments then give

    Q_sphere(e)=r e^T M(z)e+O(r^2),
    M_ij(z)=4 pi Im[conj(U_C(z))P_iP_jU_C(z)],                     (3)

where P_i=partial_(b_i)-ik(d.b_i) for any orthonormal basis b_i. M is real symmetric. The 126 rational checks in sphere_moment_check.py verify the coefficient algebra, while the preceding trace and feedback estimates supply its all-mode analytic remainder.

For finitely many distinct fixed satellite centers z_l, the exact block single-layer equation is obtained by summing all terms r_m G_C(x,z_m+r_m eta). The diagonal blocks are S_(kr_l), and all other blocks have smooth kernels multiplied by r_m. Its inverse is a uniformly convergent block Neumann series for sufficiently small radii. In particular all satellite feedback is retained. The solutions, exciting jets and outgoing far fields depend real analytically on the radii near zero after scaling the densities; the apparent singularity in each q_l is r_l^-1 times an analytic function, and each Q_l has a removable analytic extension with Q_l=O(r_l). Thus, uniformly when the positive t_l range in a fixed compact set,

    Q_active(a,t)=a sum_l t_l M(z_l)+O(a^2),  r_l=a t_l,            (4)

with a real-analytic extension of Q_active/a to a=0. The term O(a^2) includes all inter-satellite and background interactions.

## 2. Six independent physical angular tensors

Choose orthonormal b_1,b_2,d and use their coordinates only to describe vectors; no incident scaling or extra wave is introduced. Set

    theta_1=b1, theta_2=-b1, theta_3=b2, theta_4=-b2,
    theta_5=(2b1+2b2+d)/3, theta_6=-d,
    v_i=theta_i-d, A_i=v_i v_i^T.

Each theta_i has unit length and differs from d. In coordinates b1,b2,d, the v_i are

    (1,0,-1), (-1,0,-1), (0,1,-1), (0,-1,-1),
    (2/3,2/3,-2/3), (0,0,-2).

Vectorizing a symmetric matrix in the order 11,22,33,12,13,23, the matrix with columns A_i has determinant 64/9. The standard-library Fraction computation tensor_rank_check.py proves this exact determinant and checks all theta_i are on S2. Therefore the A_i form a basis of Sym(3,R).

Choose C to be a sufficiently small positive-radius ball centered at0 so that f_C(theta_i) is nonzero for every i. This choice is justified uniformly by the same scaled layer equation with no background: for the unit plane, tau_b=1+O(b) and

    f_C(theta)=-b integral_S2 exp(-ikb theta.eta)tau_b(eta)deta
             =-4 pi b+O(b^2)

uniformly in theta. Hence a sufficiently small finite b>0 gives |f_C(theta)|>=2 pi b for all theta. C is only a legal countertest geometry, not an imposed restriction on the original problem.

Differentiating the complete outgoing expansion gives, at z=R theta_i,

    M(z)=-k^2 R^-1 Im[exp(ikR(1-d.theta_i))f_C(theta_i)] A_i
                       +O(R^-2).                                  (5)

For each i choose two sequences of finite radii tending to infinity, one with the displayed imaginary part equal to -|f_C(theta_i)| and one with it equal to +|f_C(theta_i)|. Explicitly they solve kR(1-d.theta_i)+arg f_C(theta_i)=-pi/2 or +pi/2 modulo2pi. After selecting a sufficiently large finite pair of indices, define centers z_i^+,z_i^- and positive normalizations

    c_i^plus=k^2|f_C(theta_i)|/|z_i^plus|,
    c_i^minus=k^2|f_C(theta_i)|/|z_i^minus|,
    B_i^plus=M(z_i^plus)/c_i^plus,
    B_i^minus=M(z_i^minus)/c_i^minus.

Then B_i^plus is arbitrarily close to A_i and B_i^minus arbitrarily close to -A_i. All twelve centers are distinct and outside C. The two on one ray have a positive fixed separation; later radii are chosen much smaller than every such separation. Take the finite indices so large that the plus columns are independent and

    x^0=-(B^plus)^(-1) sum_i B_i^minus

has all six components positive, for example between1/2 and3/2. This is possible by continuity from the limiting matrices A and -A, where x^0=(1,...,1). Also arrange |U_C(z_i^plus/minus)|>1/2 using U_C=p+O(1/R).

## 3. Exact nonlinear zero for twelve finite physical balls

Fix all chosen centers. Give the minus balls radii a/c_i^minus and the plus balls radii a x_i/c_i^plus. For x near x^0 these are positive. The exact physical symmetric tensor divided by a is a real-analytic map F(a,x) into Sym(3,R), by Section1, and

    F(0,x)=sum_i x_i B_i^plus+sum_i B_i^minus,
    F(0,x^0)=0,
    D_x F(0,x^0)=B^plus,

with invertible derivative. The real finite-dimensional implicit-function theorem therefore gives x(a)=x^0+O(a) with F(a,x(a))=0 for every sufficiently small a>0. All balls have positive finite radii and mutually separated closures disjoint from C. This is an exact solution of SIX tensor equations with complete physical multiple scattering, not a finite-mode far-field solution.

For clarity, the implicit-function theorem used here states: a continuously differentiable map F from a neighborhood of (0,x0) in R times R6 to R6, satisfying F(0,x0)=0 and having invertible x derivative, has a unique continuously differentiable local solution x(a). The real-analytic dependence above supplies its hypotheses.

## 4. Full complex far field does not match

The complete block layer representation yields

    f_(C+balls)-f_C
       =-4 pi a sum_l t_l^0 U_C(z_l) G_C^infinity(theta,z_l)+O(a^2), (6)

in every fixed angular C^m norm, where t_l^0 is the positive weight at x^0. The finite sum on the right is NOT identically zero. Otherwise the outgoing field

    H(x)=sum_l t_l^0 U_C(z_l)G_C(x,z_l)

would have zero far field, hence vanish in the unbounded exterior by Rellich. The punctured domain G_C minus the finite centers is connected, so analytic continuation would make H zero throughout it. At each z_l its singular part is t_l^0 U_C(z_l)/(4 pi|x-z_l|), nonzero because t_l^0>0 and U_C(z_l) is nonzero. All other terms are smooth there. This is a contradiction. Consequently there is an observation direction where the leading coefficient in (6) is nonzero, and the exact full far-field difference is nonzero for all sufficiently small positive a. FIX one such finite a from now on.

Let x_* = x(a), and now write F_0(x) for the UNDIVIDED exact tensor of the twelve-ball obstacle at this fixed a. Its derivative at x_* is invertible because D_xF(a,x(a)) remains invertible and multiplication by a is nonzero. The exact full far-field difference is continuous in x and nonzero at x_*. Shrink a parameter ball X=closure B_delta(x_*) so that all radii stay positive, all separations persist, and the full far-field difference has norm at least some gamma>0 on X.

## 5. A smooth connected material family approaching the balls

Construct a smooth embedded arc L which passes through the twelve centers, is straight in a neighborhood containing each maximum-radius ball for x in X, has endpoints inside the first and last balls, and avoids C and all nonincident ball neighborhoods. This can be done sequentially in R3: join the prescribed straight segments by polygonal arcs avoiding the finite existing arcs and balls, perturb to remove intersections, and smooth only away from the straight segments. The resulting compact arc has positive tubular radius away from its ball neighborhoods and positive distance from C.

For epsilon>0 small, thicken the connecting parts to radius epsilon and join them smoothly to the balls. An explicit local construction is available on each straight segment through a ball. If s is longitudinal distance from its center and r_i(x) is its radius, replace the sphere's squared cross-sectional radius r_i(x)^2-s^2 by a smooth maximum with epsilon^2, equal to the first argument whenever it is >=2epsilon^2 and equal to epsilon^2 whenever the first argument is <=epsilon^2/2. Choose the smooth maximum to lie above both arguments and below their maximum plus Cepsilon^2. It is positive and smooth. Thus the original ball is retained, the sphere is unchanged off a radius-O(epsilon) neighborhood of the arc, and the new neck joins a cylindrical tube smoothly. Use the ordinary normal-tube coordinates on the curved connecting pieces. Their radius is epsilon, so no self-intersection occurs for small epsilon. At the two end balls retain the outer spherical caps, giving a closed smooth boundary.

Call the resulting connected open solid A_epsilon(x), and the original disjoint ball union A_0(x). Then, uniformly for x in X,

    A_0(x) subset A_epsilon(x)
       subset A_0(x) union N_(Cepsilon)(L),                        (7)

and A_epsilon(x) depends continuously, in fact smoothly, on x for fixed epsilon. It is a chain of balls joined by nonbranching handles and is diffeomorphic to an open3ball. Its closure is disjoint from C. Both its own exterior and the exterior of C union A_epsilon(x) are connected: the new solid has a connected spherical boundary and no enclosed cavity; a path in its exterior can be detoured around the disjoint ball C in a collar of boundary C, which is connected and separated from the new solid.

Choose a fixed bounded smooth enclosure B of the maximum ball union and L, with closure B disjoint from C and boundary B at positive distance from that compact set. A smooth cutoff and a regular superlevel component provide such an enclosure; all boundary components are used. For every small epsilon and x in X it contains closure A_epsilon(x). No field is evaluated in its own solid by this construction.

## 6. The shrinking curve has vanishing H1 cutoff cost

Let r(x)=dist(x,L). In a sufficiently small tubular neighborhood, the volume of a radius-r shell is bounded by C(length(L) r+r^2)dr, including endpoints. Put rho_epsilon=sqrt(epsilon) after choosing a fixed length unit and small enough epsilon. Define a Lipschitz function eta_epsilon which equals0 for r<=Cepsilon, equals1 for r>=rho_epsilon, and is affine in log r between those radii. Then

    ||1-eta_epsilon||_L2 ->0,
    integral |grad eta_epsilon|^2
       <= C length(L)/log(rho_epsilon/(Cepsilon))+o(1) ->0.          (8)

This follows by directly integrating [r log(rho_epsilon/(Cepsilon))]^-2 against the shell bound. It is the precise zero-H1-capacity calculation for this fixed smooth curve; a bare assertion that tube volume vanishes would be insufficient.

For every fixed smooth bounded function v on a surrounding ball, eta_epsilon v converges to v in H1. For arbitrary H1 v one first approximates by smooth functions and then chooses the approximation index slowly as epsilon decreases. Thus the absence of a uniform H1 multiplier bound for eta_epsilon is not assumed.

## 7. Uniform physical scattering convergence without a resonance exclusion

Choose an outer sphere S_R enclosing C, B and all geometries. On the fixed Hilbert space H1(B_R), let

    V_K={u in H1(B_R): u=0 a.e. on the closed material K},

where each physical exterior field is extended by0 through its own smooth material. This is a legitimate H1 extension because its full Dirichlet trace is0; second derivatives may carry the actual wall source and are not treated as homogeneous in the material.

Let Lambda be the exact outgoing DtN on S_R. In spherical degree l its multiplier is lambda_l=k h_l'(kR)/h_l(kR). It is a bounded map H^(1/2) to H^(-1/2), has Re(lambda_l)<0 and Im(lambda_l)>0. For completeness the real sign follows from

    |h_l(t)|^2=t^-2 sum_(m=0)^l [(l+m)!/(l-m)!]
                           [binom(2m,m)/4^m] t^(-2m),

whose coefficients are positive, so d(log|h_l|)/dt<0. The imaginary sign is the Wronskian identity Im(h_l'/h_l)=1/(t^2|h_l(t)|^2)>0. These full multipliers have O(l+1) growth; no interior eigenvalue inverse is involved.

Use the single bounded sesquilinear form

    a(u,v)=integral_BR [grad u.grad conj(v)-k^2u conj(v)]
                          -<Lambda gamma u,gamma v>.

It has the UNIFORM Garding bound

    Re a(u,u)+(k^2+1)||u||_L2^2 >= ||u||_H1^2.                     (9)

The total-field affine forcing is fixed as

    ell(v)=<g,gamma v>,   g=(partial_r-Lambda)p on S_R.             (10)

No incident term has been dropped. The physical total field is the unique u_K in V_K satisfying a(u_K,v)=ell(v) for every v in V_K. Existence follows from (9), compact H1-to-L2 embedding on the fixed ball and Fredholm alternative. Uniqueness follows by taking imaginary parts for the homogeneous problem: every outgoing spherical trace coefficient vanishes, hence the extended outgoing field is zero by Rellich and continuation in the connected actual exterior. This holds at all positive k, including every interior material resonance.

We prove the needed convergence directly. Suppose epsilon_n->0 and x_n->x in X. Let K_n=closure(C union A_epsilon_n(x_n)) and K_0=closure(C union A_0(x)). The spaces V_Kn converge in the following two precise senses.

(i) If u_n in V_Kn converges weakly in H1 to u, then u=0 inside every limiting ball and C: each compact subset of these interiors lies in K_n eventually, by continuous radii and (7). Thus u is in V_K0.

(ii) For every u in V_K0 there are u_n in V_Kn converging strongly in H1. Indeed the smooth boundaries of the fixed limiting balls and C give smooth H1 approximants vanishing on neighborhoods of their closures. For each fixed such approximant, x_n->x ensures that it already vanishes on the varying balls eventually. Multiply by eta_epsilon_n from (8) to make it vanish on all added tubes. A diagonal choice of the smooth approximant gives strong H1 recovery. Outer traces are unrestricted, and the cutoffs are identically1 near S_R. This proves Mosco convergence with an explicit Dirichlet recovery construction, rather than borrowing a Neumann-domain theorem.

Uniform boundedness of the physical solutions follows by contradiction. If ||u_n||_H1=N_n->infinity, set w_n=u_n/N_n. A subsequence converges weakly in H1 and strongly in L2 to w. Property(i) puts w in V_K0. Testing the normalized equations against the strong recovery sequence for each v in V_K0 gives a(w,v)=0. Uniqueness yields w=0. But a(w_n,w_n)=ell(w_n)/N_n->0 and ||w_n||_L2->0, so (9) contradicts ||w_n||_H1=1. Hence the norms are uniformly bounded.

The same weak-limit and recovery argument identifies every limit with u_0, the actual field for C union A_0(x). To upgrade to strong H1 convergence, choose a recovery v_n->u_0 in V_Kn and set z_n=u_n-v_n. Then z_n is weakly0 in H1 and strongly0 in L2, and

    a(z_n,z_n)=ell(z_n)-a(v_n,z_n)->0.

Apply (9) to obtain z_n->0 in H1. Thus u_n->u_0 strongly in H1(B_R), using only zero extension, actual exterior uniqueness and the full outgoing boundary operator.

On a fixed neighborhood of boundary B all these fields solve homogeneous Helmholtz, and there is no material there. Interior elliptic estimates therefore upgrade the convergence to C^m for every fixed m. Their full far fields converge uniformly as well: the outgoing continuation from S_R is bounded from its H^(1/2) trace to every angular C^m norm, by the complete spherical expansion (or its smooth separated Green kernel). Uniformity over x in compact X follows from the sequential argument just given and compactness of X. Thus, defining Q_epsilon(x) by the exact artificial-boundary formula (1),

    sup_(x in X) ||Q_epsilon(x)-Q_0(x)|| ->0,                      (11)
    sup_(x in X) ||f_(C+A_epsilon(x))-f_(C+A_0(x))|| ->0.           (12)

For fixed epsilon the same variational argument under smooth changes of radii proves continuity in x. The Q_epsilon integrals include ALL effects of the real tube walls: identity(1) equals the complete physical-wall flux for each epsilon>0. No tube wall or cap has been discarded.

## 8. Exact root after connecting, with full data still different

At the twelve-ball root x_*, write J=DQ_0(x_*), an invertible real6-by6 matrix. Choose delta>0 small enough that X=closure B_delta(x_*) retains all the properties in Section4 and

    |x-J^(-1)Q_0(x)-x_*|<=delta/2 for every x in X.

This follows from differentiability and the derivative being J. By (11), fix a sufficiently small but POSITIVE finite epsilon so that

    sup_X |J^(-1)(Q_epsilon-Q_0)|<=delta/2.

The continuous map T_epsilon(x)=x-J^(-1)Q_epsilon(x) sends the closed six-dimensional ball X into itself. Brouwer's fixed-point theorem gives x_epsilon in X with T_epsilon(x_epsilon)=x_epsilon, hence Q_epsilon(x_epsilon)=0 exactly. The standard theorem used here is precisely that a continuous self-map of a nonempty compact convex Euclidean ball has a fixed point.

Make epsilon still smaller if needed so that (12) is less than gamma/2. Then the exact full far-field difference from C is at least gamma/2 and is nonzero at every x in X, in particular at x_epsilon. Let A=A_epsilon(x_epsilon). Its tube thickness and all its bulge radii are positive, its centers finite, its wall smooth, and it is connected and diffeomorphic to a ball. These are final physical objects, not the singular limiting curve or disconnected limit.

For U1=U_C, P_eU1 solves Helmholtz throughout B, so its complete flux across boundary B is zero. For U2 the same flux is Q_boundaryA[U2](e)=0 by the exact root. Their individual Cauchy traces on boundary B are nevertheless not equal: if they were, exterior continuation through the common actual region and the outgoing condition would force the far fields equal, contrary to the established lower bound. The common BACKGROUND GEOMETRY remains C in both members, but its actual normal density need not agree for this deliberately unmatched pair. No claim that it does has been used.

Finally C and A are separated smooth solids with connected complement and no bounded common-fluid pockets. Thus the filled union is exactly closure C union closure A, and closure A is the only connected filled component on which material differs. This proves every claim in ZERO_TENSOR_STATEMENT.md while retaining the precise one-active-component topology.

## 9. Source context, proof limits, and reproducibility

Native search_arxiv_theorems was actually called for the local Gram, bounded zero-domain background, small-sphere expansion, far-field monotonicity and thin-tube/capacity claims. The saved raw results did not supply a theorem closing these exact steps. After web fallback, Menegatti–Rondi, Stability for the acoustic scattering problem for sound-hard scatterers, arXiv:1301.6996, was downloaded into this assigned folder and extracted; its Mosco definitions, Lemma2.14 and FULL Proposition2.15 proof were read. Proposition2.15 concerns compact Neumann scatterers in a fixed ball, connected limiting and approximating exteriors, H1-domain Mosco convergence (or the stated boundary-space variant), and a uniform Lp Sobolev inequality for some p>2; it concludes strong local L2 convergence of their actual Neumann scattering solutions. Its proof normalizes an allegedly unbounded sequence and uses outgoing uniqueness to contradict unit limiting norm.

That theorem is NOT imported as a sound-soft or tube theorem: its H1 spaces permit nonzero traces and its uniform Sobolev hypothesis is a separate issue. Our Section7 instead uses genuine H1 zero extensions in a fixed ambient ball, proves both Mosco conditions from (7)-(8), and derives its own uniform inverse from (9). The public paper contributed the normalization/uniqueness method only. Its URL is https://arxiv.org/abs/1301.6996; local PDF and extracted text are in downloads/. No source result with unverified or changed hypotheses is a premise.

The finite-dimensional inverse/fixed-point theorems, elementary spherical harmonic identities and elementary Sobolev density/compactness are stated with their required forms above. No empirical trace, floating-point solve, finite angular matching, external paid API, runtime change or verifier call occurs. Run tensor_rank_check.py and sphere_moment_check.py with the authorized installed interpreter to reproduce the exact algebraic checks; all analytic and topology steps remain in this author proof for independent audit.

This is an exact finite-dimensional-flux counterattack, NOT an original equal-data counterpair. The first original physical arrow still missing is a nonautomatic restriction on the COMPLETE coupled Cauchy data at a hypothetical same-data active component. Six quadratic fluxes, even all at once and on one connected physical component, cannot replace those data. Original UNRESOLVED.
