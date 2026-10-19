# R011 B001 — complete local walls and a global phase-quotient obstruction

Terminal verdict: **CHECKPOINT**.

Author research only. No complete X0 candidate, no newly excluded physical class, no independent acceptance, and no verifier submission.

## 0. Binding and exact task

- problem_id: `cb2d/CB2D-R001-20261016`.
- Fixed mathematical baseline: `e09834271dda414b5171718e181b43a9f15e1150`.
- Activation: `CB2D-R011-20261019T112534Z-f3360c5e`.
- T0: `2026-10-19T11:25:34Z`; hard end: `2026-10-19T17:25:34Z`.
- RH_MODE: `RETHLAS_ONLY`; requested model/effort: `gpt-6-astra/ultra`; actual backend weights: UNKNOWN.
- Role: fresh author B, independent of the concurrent A/main contexts; history visibility is the supplied fixed packet and the selected dependencies recorded in `READ_LEDGER_001.json`.
- Only `results/R011_B/` is modified. No nested model, Git, control, Goal, service, memory, search, or verifier operation is performed.

The original materials remain the nonempty bounded connected Jordan interiors with complete embedded one-sided C-infinity connected boundaries and connected own exteriors specified in the input. The original pre-fixed k>0 and d in S^1 and exactly coefficient-one plane wave p(x)=exp(ik d.x) are retained. X0 additionally assumes a **distinct nonnested original pair**, equal complete complex far fields for that same p, and G1 intersect G2=E. X0 is an intermediate branch, not the original theorem or general X2/N2/M.

The actual human `input/NEXT_TASK.md` controls. The initial report, proof inventory and review scope of R010 were read before its carrying calculations. B002 and MAIN003 were then read in full. Their status remains author calculations. R010 A001 section 9 and its reviewer are not proof dependencies of the new calculations below; their restricted scope is preserved from the supplied status documents, without claiming to have read their full proofs.

The task has been attacked in two materially different ways:

1. Test whether the **complete** smooth zero walls themselves close the local analytic-continuation gap. A positive-frequency, full-wall scalar pressure test is constructed below. It identifies exactly which two-phase information a successful local theorem would have to use.
2. Try a direct **global real-phase rigidity** argument on each complete original comparison cell. An exact regularized quotient-energy identity is derived. Its nodal defect is proved to diverge in every cell for every choice of phase, using the actual coefficient-one incident field. Thus this particular attempt fails for a demonstrable mathematical reason, not for want of a formal estimate.

Neither calculation asserts that the entire actual two-phase X0 problem has been refuted or proved.

## 1. Dependencies actually used

All local paths in this section are relative to `data/cb2d/CB2D-R001-20261016.refs/`. Full byte identities and actual reading ranges are in the reading ledger. A hash verifies bytes; it does not verify an argument.

### D1. Original own-domain facts and finite boundary order

Source: `R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md`, read completely, especially sections 2–4. Its exact statement used here is:

> A nonzero real solution of (Delta+k^2)h=0 in a connected planar domain, whose domain near a boundary point is one side of a C-infinity graph, and which is smooth up to that graph and zero on its full local arc, has a finite nonzero boundary jet at the point. Its first homogeneous Taylor term is a nonzero harmonic polynomial vanishing on the tangent line.

The source gives the weighted frequency proof for a harmonic function on a smooth one-sided graph and the lift exp(kt)h to three-dimensional harmonic space. It does not assume an analytic wall or a nonzero first normal derivative. I use this complete proof instead of inheriting an old correctness label or the alternative unread B boundary proof.

Also used are the original smooth own-wall regularity, interior analyticity/unique continuation for the constant-coefficient Helmholtz equation, and the outgoing decay in the input. Interior analyticity can be obtained by the same harmonic lift. These are foundational interfaces in the supplied material, not new results.

### D2. Complete comparison geometry

Sources, all read completely:

- `R001/math/C/EXPOSED_GEOMETRY_DRAFT.md`, sections 3–8, using D1 to discharge its historically pending BO.
- `R001/math/C/ACTIVE_FILLED_CELLS.md`, sections 3–8.

Their exact consequences used are these. For a distinct same-data original pair, the exposed intersection set X=Gamma1 intersect Gamma2 intersect boundary E is finite and transverse. The outer filled envelope Omega=R^2\closure(E) has a finite piecewise smooth Jordan boundary. In the nonnested branch, each Q_j=G_j\closure(E) is a finite nonempty union of bounded Lipschitz Jordan cells, and each complete cell C carries the actual U_j in H^1_0(C). At a vertex its fluid cell angle is strictly between 0 and pi. All of the actual field, all boundary arcs, and the full Dirichlet kernel remain. This does **not** assert that all hidden wall contacts are finite or that the material intersection is a legal smooth obstacle.

For clarity, the boundary-order dependency is substantive: the tangent-zero-arc argument and open/closed propagation of a common exposed wall rule out exposed tangencies; compactness then makes the transverse exposed set finite. The complete-cell result follows from the finite boundary graph and the connected complement of Q_j, not from a spectral truncation.

### D3. Complete source, not a logarithmic surrogate

Sources: the original problem; `R001/PLANAR_STARTING_IDENTITIES.md`; `R001/math/ROOT_FULL_SOURCE_RADIATION_001.md`; `R010/results/frozen/B_002/PERSONAL_DERIVATION_002.md`; and `R010/results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md`, all read completely.

Use L=Delta+k^2, Phi=(i/4)H_0^(1)(k|x-y|), LPhi=-delta. The actual zero extensions obey W_j=p-S_j q_j. The filled-envelope extension W_* has the same p and far field F. Thus

    Z=W1+W2-W*,       Sigma=q1 ds_Gamma1+q2 ds_Gamma2-q* ds_boundaryOmega,
    LZ=Sigma,        Z=p-S Sigma.                                  (1.1)

In X0, Z is the actual glued V on O=G1 union G2 and zero on K_cap=closure(D1) intersect closure(D2). The exposed source arcs cancel in Sigma. The complete remaining distribution is retained, including multiplicities at coincident arcs. No smoothness of K_cap is silently introduced.

The original fixed field has F nonzero: otherwise Rellich and own-domain continuation give s_j=0, while the original wall would require p=0. Consequently the full-source far-field moment is nonzero. With the supplied two-dimensional normalization,

    <Sigma, exp(-ik theta.x)> = -F(theta),
    Im <Sigma, conjugate(p)> = -||F||^2/(8 pi) < 0.                (1.2)

These are reused source interfaces, not a new X0 contradiction. The new global calculation in section 5 does not need the optical constant; it uses only the exact original incident field to establish independence of the two actual real phases.

No external paper theorem is imported. No omitted local source is cited as a black box. In particular, the new pressure test and the quotient identities below are derived here.

## 2. What two complete local walls really add

Take one exposed transverse crossing, translated to 0. In a sufficiently small ball, the actual G1 and G2 have a connected overlap sector contained in E. The fields agree there and glue as the same analytic V on their union O_loc, whose tangent opening is greater than pi. Each original wall is a complete smooth arc through 0. One half of each is inside the other original fluid and is a genuine interior zero arc of V; the other half borders the omitted material-intersection sector. All own-side derivatives have the same limit at 0.

This is stronger than a generic smooth Helmholtz germ on a wide sector. It is nevertheless necessary to distinguish three statements:

1. V is smooth to both original walls with common finite-order jets at 0.
2. The formal jet at 0 converges to an analytic Helmholtz function H.
3. This H equals the actual V near 0.

The exact additional full-wall hypothesis in B002 section 3.3 is useful: **if** an analytic H has the same jets and vanishes on a whole local original wall, then U_j-H satisfies the zero Dirichlet condition on that whole wall and has a flat jet. D1 forces U_j-H=0 locally, component by component. Ordinary continuation on the actual overlap then identifies the other field. Thus a nontrivial flat difference between two solutions on the **same fixed full zero wall** is impossible.

It does not follow that an analytic H with that full-wall condition exists. In particular, changing an actual wall by a flat displacement changes the hypothesis of this uniqueness statement.

The old failed source estimate is preserved exactly, rather than restated as a desired theorem. B002's complete local source formula has an analytic annular contribution A_chi and the two actual near-wall layers. For vanishing order m, absolute differentiation of the latter leads to

    I_N(t)=integral_0^R s^(m-1)(|t|+s)^(-N)
                         (1+|log(|t|+s)|) ds.                    (2.1)

For each fixed integer N>m,

    lim_(t->0) |t|^(N-m) I_N(t)/log(1/|t|)
       = (m-1)!(N-m-1)!/(N-1)!.                                (2.2)

This majorant is not uniform at t=0 and does not control the cancellations needed for a bound C A^N N! on actual line Cauchy data. Actual derivatives are individually finite; (2.1) is not their asymptotic divergence. The following construction goes beyond that inadequate estimate by retaining two full zero walls in a scalar test.

## 3. Exact positive-frequency pressure test with two full smooth zero walls

### 3.1 Statement, hypotheses and scope

For every fixed k>0 there are two transverse C-infinity full curve germs through 0 and a nonzero **real** Helmholtz solution h on the union of chosen one-sided neighborhoods such that:

- h vanishes on both entire local curve germs, including their exposed and nonexposed halves;
- h is smooth up to each curve and has common nonzero finite-order jets at 0;
- the actual union has opening greater than pi, with a connected overlap;
- h has no analytic continuation through 0.

This tests the claim that the two full local zero walls, common jets and fixed positive frequency alone imply analytic continuation. It satisfies those scalar assumptions and disproves that scalar claim. It does **not** supply the two independent phases or the coefficient-one plane-wave/outgoing condition of the original problem. It is not a physical configuration search, an actual same-far-field pair, or an excluded original class.

The use of perpendicular tangent axes makes the construction transparent. It is not a new rational-angle variant or a Taylor-coefficient deliverable.

### 3.2 Flat fixed-k Helmholtz function

Write z=x+iy. Choose small delta>0 so that

    S={0<|z|<R, -delta<arg z<3pi/2+delta}

has opening less than 2pi. Set theta0=3pi/4. Choose a>0 sufficiently small that a times the opening of a slightly larger sector is less than pi. On that sector choose the branch

    f0(z)=exp[-(exp(-i theta0) z)^(-a)].                       (3.1)

On every closed smaller sector containing the three closed quadrants of S,

    |f0(z)| <= exp(-c |z|^(-a)),       c>0.                   (3.2)

The constants may change when derivatives or sector margins are changed. Define holomorphic radial primitives

    F0=f0,
    Fn(z)=1/(n-1)! integral_0^z (z-t)^(n-1) f0(t) dt, n>=1,
    Q(z,w)=sum_(n>=0) (-k^2 w/4)^n Fn(z)/n!.                 (3.3)

The integrals at 0 converge by (3.2). Along radial segments,

    |Fn(z)| <= |z|^n/n! exp(-c |z|^(-a)).                    (3.4)

Thus the series converges locally normally in z,w. Since Fn'=F_(n-1), direct differentiation and an index shift give

    4 partial_z partial_w Q + k^2 Q = 0.                    (3.5)

On the physical slice w=conjugate(z), Q is a genuine complex Helmholtz solution. Cauchy estimates on proportional-size disks within the larger sector, applied to (3.3)–(3.4), imply that every fixed physical derivative is O(r^N) for every N as r->0 on the chosen smaller sector. It is flat in the full C-infinity sense, not merely pointwise small.

On z=r exp(i theta0), substitution t=z s shows Fn(z) has phase exp(i n theta0) times a positive real integral. Therefore each term (-k^2 conjugate(z)/4)^n Fn(z)/n! is real on that ray. The total correction to f0 has absolute value at most

    f0(z) [sum_(n>=1) (k^2 r^2/4)^n/(n!)^2] = O(r^2) f0(z).

Consequently Q(z,conjugate(z)) is real and strictly positive there for sufficiently small r. In particular q0=Re Q is a nonzero real flat Helmholtz solution on S.

This part reuses and rechecks B002's exact flat-solution device. The new step is to construct the two **actual full zero curves** of a perturbed scalar solution, rather than leaving the zero-wall condition unsatisfied.

### 3.3 Build the full curves, not just their formal jets

Let

    H(x,y)=J_2(k r) sin(2 theta)=x y A(x^2+y^2),
    A(0)=k^2/4 != 0,
    h=H+q0.                                                   (3.6)

The series defining J_2 shows that A is real analytic near 0; (3.6) is an entire Helmholtz germ. Both h and H solve the same fixed-k equation on S, and their difference is flat and nonzero.

Near each nonzero horizontal ray, the equation h(x,y)=0 has a unique small root y=f_+(x) for x>0 and y=f_-(x) for x<0. Here is the actual estimate behind that claim. In a thin cone about either horizontal ray,

    partial_y H = x[A(x^2+y^2)+2y^2 A'(x^2+y^2)]

has absolute value at least c1 |x| when R and the cone are small. Every derivative of q0 is smaller than every power of |x|. Hence partial_y h has the same lower bound after shrinking R. Comparing h at y=+|x|^M and y=-|x|^M, with M arbitrary and then x sufficiently small, gives opposite signs. The intermediate value theorem and monotonicity give the unique root, with |f_+(x)|+|f_-(x)|=O(|x|^M) for every M.

The implicit-function theorem gives smoothness away from 0. Differentiating h(x,f(x))=0 repeatedly divides only by partial_y h, bounded below by c1|x|, and uses derivatives of the flat q0 plus polynomially bounded derivatives of H. Induction gives f^(b)(x)=O(|x|^N) for every fixed b,N. Thus joining f_+ and f_- with value 0 gives a C-infinity function f flat at 0.

The identical argument near the two vertical rays gives a C-infinity flat function g such that x=g(y) is an actual zero curve on both sides of 0. The two full curves

    gamma1: y=f(x),       gamma2: x=g(y)                     (3.7)

are embedded, transverse, and have the coordinate axes as tangent lines. Their intersection is only 0 after shrinking the neighborhood, since their derivatives are small.

Take the actual one-sided local domains

    G1_loc={y>f(x)},       G2_loc={x<g(y)}.                   (3.8)

Their union occupies the three-quadrant side of the missing fourth quadrant; it lies in S after shrinking the ball. Their overlap is a connected deformation of the second quadrant. The negative-horizontal and positive-vertical halves of (3.7) are interior zero arcs in the other domain; the other two halves border the omitted sector. Thus the entire zero-wall condition, on both halves of both walls, is satisfied by the **same h**. Smooth flatness gives h smooth up to both one-sided boundaries, with exactly the jets of H.

One can make the last smoothness assertion explicit: choose a smooth angular cutoff supported inside the larger sector and equal to one on a smaller sector containing the closure of (3.8) near 0. Multiplying q0 by this cutoff and setting it to zero outside the larger sector gives a C-infinity flat function on a full ball. Angular differentiation costs only fixed powers of r^(-1), which (3.2) absorbs. This is a smooth extension for regularity only; it is not asserted to solve Helmholtz in the omitted sector.

### 3.4 Nonextension and the precise failed inference

If h had a real-analytic Helmholtz extension through 0, its Taylor series would equal H's. It would therefore equal H in a ball. This contradicts the strict positivity of q0 on the bisector ray. Thus h does not analytically extend.

Multiplying h by a nonzero complex constant does not repair the missing actual hypothesis: the two real phases are then proportional. The original fixed-p field cannot have that property on any real open set, as proved in section 5.1.

This construction does not contradict D1. The flat function q0=h-H is **not zero on the full curved walls (3.7)**: on those walls q0=-H. Nor does it refute B002's conditional flat-removal lemma, which requires the analytic candidate H to vanish on that same actual full wall.

A direct attempt to add the second independent jet H4=J_4(kr)sin(4theta) illustrates the remaining obligation without claiming a second solution. On (3.7), H4 has a flat, generally nonzero trace. One would have to solve

    LR=0 on G1_loc union G2_loc,
    R|gamma1=-H4|gamma1,    R|gamma2=-H4|gamma2,
    R flat at 0,                                               (3.9)

with both complete curve conditions, so that H4+R shares the same walls. No solution of (3.9) is asserted. Choosing a fresh zero curve for the second phase would destroy the common-wall hypothesis. Deleting its flat boundary trace would contradict the exact construction. The question whether the two independent **actual** phases close the local continuation gap survives this pressure test.

## 4. The entire X0 graph and the source that a local continuation would leave

### 4.1 Actual gluing is already global on O

Under X0, G1 intersect G2=E. Equality on E therefore glues U1 and U2 as a single Helmholtz function V on all O=G1 union G2. O is connected because both own exteriors are connected and meet in E. This statement covers every actual path contained in O. It is a standard gluing fact and was already in B002; it supplies no values in K_cap.

The local pressure test above does not alter this fact. Conversely, gluing on O does not make the compact K_cap into a smooth Jordan material, and does not prove continuation through any point of K_cap.

### 4.2 Conditional local propagation has a precisely limited range

For bookkeeping only, suppose that at every exposed vertex a genuine analytic extension H_x of V in a full ball has been constructed. Equality on the actual connected overlap identifies H_x with the same V wherever that ball meets O. It is not permissible to choose different germs separately in different cells.

The original zero traces then make H_x vanish on the actual local boundary arcs of the intersection wedge. Choose disjoint small vertex balls and smooth compact cutoffs chi_x equal to 1 on smaller balls. The mathematical addition

    psi=sum_x chi_x H_x 1_(K_cap)

has local zero trace on the wedge sides and lies in H^1. The exact distributional equation is

    L(Z+psi)=Sigma_new,
    Sigma_new=Sigma-sum_x chi_x lambda_cap,x+sum_x R_x,
    R_x=1_(K_cap)[2 grad chi_x.grad H_x+(Delta chi_x)H_x].       (4.1)

This is valid local wedge bookkeeping; it does not assume a globally regular boundary for K_cap. The sign is opposite to the exterior conormal source because H_x is filled from the material side. The annular volume sources R_x must be retained, along with every unfilled original arc and any other remaining source support.

For every entire Helmholtz test t, <L psi,t>=<psi,Lt>=0. Hence, exactly,

    <Sigma_new, exp(-ik theta.x)> = -F(theta),
    Im <Sigma_new, conjugate(p)> = -||F||^2/(8pi) < 0.          (4.2)

These are old B002/MAIN003 identities, explicitly reused. They show why canceling finitely many corner sources does not cancel the complete actual source. It is not claimed that each R_x separately must be nonzero; the entire residual in (4.2) cannot be zero.

### 4.3 Why no full-graph extension has been obtained

The actual analytic zero arcs in O and hypothetical vertex balls do not cover every nonexposed original-wall arc or the interior of K_cap. Analyticity at the endpoint of an already analytic wall segment does not follow just from a C-infinity continuation of its parametrization. No closedness theorem for this analytic-extension locus has been proved here. Nor has continuation around, or filling of, every remaining part of K_cap been proved.

Thus this manuscript does **not** announce local analytic continuation and then use it as a global filling theorem. It records the exact conditional identification on the genuine original cover, and the complete nonzero source after finite local filling. The local continuation arrow itself remains unpaid.

## 5. A materially different global attack: real-phase rigidity by a quotient

This attack does not use analytic continuation through a crossing, a reflected correction, a free density, or an auxiliary scattering problem. It works directly on every complete actual cell C from D2.

### 5.1 The actual incident field pays real-phase independence on every open set

Fix any real alpha and put, on the same actual field,

    u=Re(exp(-i alpha)V),       v=Im(exp(-i alpha)V).          (5.1)

On a cell C contained in G_j these are the actual corresponding phases of U_j. If a real nonzero linear combination a u+b v vanished on a nonempty real open subset of C, interior unique continuation in connected G_j would make it vanish throughout G_j. Let e be a unit vector perpendicular to the fixed d and evaluate at x=t d+R e, with each real t fixed and R->infinity. The outgoing scattered term is O(R^(-1/2)), whereas p(x)=exp(ikt). Thus

    a cos(kt-alpha)+b sin(kt-alpha)=0 for every real t,

which implies a=b=0. This is a contradiction. It is a spatial test of the one given field, not a new incident direction or illumination.

In particular u and v are both nonzero and linearly independent on each complete cell, and an actual constant-phase relation on any real open set is impossible. Common nodal arcs alone have not been used to infer such a relation.

### 5.2 The tempting argument and the term it misses

On the open set u!=0, a direct calculation gives

    div[u^2 grad(v/u)] = u Delta v-v Delta u = 0.             (5.2)

Since u=v=0 on the complete boundary of C, it is tempting to integrate (5.2) against v/u and declare its boundary flux zero. That would give

    integral_C u^2 |grad(v/u)|^2 = 0                         (FALSE STEP)

and hence a forbidden open-set real-phase relation.

The quotient need not be defined at interior zeros of u at which v is nonzero. These are not normal-derivative zeros on the original walls, and they cannot be omitted from the original cell. The next two results prove that these interior defects necessarily occur for the actual field and quantitatively prevent the proposed zero-energy step.

### 5.3 Exact regularized global identity

**Statement.** Let C be any complete actual cell. For every epsilon>0,

    E_epsilon := integral_C |grad v - (u v/(u^2+epsilon^2)) grad u|^2
       = integral_C epsilon^2 v^2 |grad u|^2/(u^2+epsilon^2)^2
         + k^2 integral_C epsilon^2 v^2/(u^2+epsilon^2).        (5.3)

**Hypotheses.** The actual u,v belong to H^1_0(C), solve the same real Helmholtz equation, and are bounded with bounded gradients near closure(C). The latter follows from their own-wall smooth regularity and smoothness at the other exposed boundary portions. No assumption on the Dirichlet eigenvalue multiplicity is made.

**Dependencies.** Complete-cell geometry D2 and the weak equation; elementary product differentiation. No new external theorem.

**Proof.** For fixed epsilon, use

    phi=u v^2/(u^2+epsilon^2)

as a test in the weak equation for u. It is in H^1_0(C): the denominator is bounded away from zero, u,v are bounded H^1 functions, and the full boundary trace is zero. Its gradient is

    grad phi = [(epsilon^2-u^2)v^2/(u^2+epsilon^2)^2] grad u
               + [2uv/(u^2+epsilon^2)] grad v.

Subtract this weak identity from integral_C |grad v|^2=k^2 integral_C v^2. Complete the square. The remaining coefficient of |grad u|^2 is exactly -epsilon^2 v^2/(u^2+epsilon^2)^2, which, moved to the right, gives (5.3). All boundary terms have already been handled by H^1_0; no wall arc or vertex is dropped.

**Scope.** This is a full-cell equality for the actual phases. Its right side is nonnegative, not zero. It is a quotient calculation, different from the old modulus-source pairing L(|V|1_C) and from a test by |w_c|^2.

### 5.4 Every cell has a regular one-phase nodal arc with the other phase nonzero

**Statement.** For every real alpha and every complete actual cell C, there is x0 in C such that

    u(x0)=0,       grad u(x0)!=0,       v(x0)!=0.             (5.4)

Consequently a compact regular nodal subarc Sigma0 inside C has |v| bounded below and |grad u| bounded below by positive constants.

**Hypotheses and dependencies.** Those of section 5.3, interior analyticity, the same fixed-p independence proved in section 5.1, and the elementary argument below. No boundary analyticity, absence of vortices, spectral simplicity, or finite-dimensional matching is assumed.

**Proof, first: regular nodal points are dense in the interior zero set.** At an interior zero of nonzero u, analyticity supplies a first nonzero homogeneous polynomial P_m. The PDE makes P_m harmonic. In two dimensions P_m=r^m(A cos(m theta)+B sin(m theta)); all its angular zeros are simple. On small circles,

    r^(-m) u(r,theta)=P_m(1,theta)+O(r)

also holds after angular differentiation. The implicit-function theorem near each simple angular root gives nearby zeros whose angular derivative is nonzero, hence grad u!=0. This proves the asserted density without importing a nodal-set theorem.

Suppose (5.4) fails. Then v is zero at every regular interior nodal point of u and, by that density and continuity, at every interior zero of u. Take a nonempty nodal domain D of u in C, changing u to -u on this argument if necessary so that u>0 there. Every point of boundary D in C is a zero of u, and boundary points on boundary C already have v=0. Thus u=v=0 on the entire boundary of D.

Both restrictions belong to H^1_0(D), even without assuming a regular nodal-domain boundary. To see this for v, truncate it to sign(v)(|v|-delta)_+. Since v is continuous on compact closure(C) and zero on boundary D, this truncation has support compactly contained in D. It is H^1 and may be approximated there by smooth compactly supported functions. As delta decreases to zero, the truncations converge to v in H^1(D): the discarded gradient is supported where |v|<=delta, and grad v=0 almost everywhere on {v=0}. The same reasoning applies to u. This is a functional-space argument, not deletion of any part of D.

For eta>0, v^2/(u+eta) is now an admissible test for u on D. Subtract its weak identity from the energy identity for v. Direct completion of the square yields

    integral_D |grad v - v grad u/(u+eta)|^2
        = k^2 integral_D eta v^2/(u+eta).                    (5.5)

The right side tends to zero by dominated convergence. On every compact subset of D, u has a positive lower bound, so (5.5) implies grad(v/u)=0 there. Connectedness gives v=c u on D. Unique continuation then gives that same relation throughout connected G_j, contrary to section 5.1. This contradiction proves (5.4).

The nodal subarc follows from the implicit-function theorem and continuity. All uses of a positive solution in (5.5) occur on one genuine nodal domain; positivity is not imposed on an entire original comparison cell or on the physical complex field.

### 5.5 The missing flux is quantitatively unavoidable

Choose a nonnegative smooth cutoff chi compactly supported near such a nodal subarc, with chi<=1 and positive on part of it. Shrink the support so grad u!=0 throughout. Use local coordinates t=u and a coordinate along the regular level curves. Changing variables gives

    integral_C chi epsilon^2 v^2 |grad u|^2/(u^2+epsilon^2)^2
       = integral epsilon^2/(t^2+epsilon^2)^2 G(t) dt,

    G(t)=integral_{u=t} chi v^2 |grad u| ds.                  (5.6)

Here G is continuous near 0 and G(0)>0. Substituting t=epsilon s and using

    integral_R (1+s^2)^(-2) ds = pi/2

proves the exact asymptotic

    lim_(epsilon->0) epsilon
       integral_C chi epsilon^2 v^2 |grad u|^2/(u^2+epsilon^2)^2
          = (pi/2) integral_{u=0} chi v^2 |grad u| ds > 0.     (5.7)

It follows from (5.3) that

    liminf_(epsilon->0) epsilon E_epsilon
       >= (pi/2) integral_{u=0} chi v^2 |grad u| ds > 0.       (5.8)

Thus the full quotient energy diverges at least like a positive constant divided by epsilon. No global asymptotic over critical nodal points is asserted; the single strictly positive regular patch already suffices. The constants may depend on the cell and phase alpha. No uniform-in-alpha lower bound is claimed.

This supplies a concrete failure of the real-phase attack: the zero-boundary integration in section 5.2 is not merely unproved. Its omitted interior defect is strictly nonzero and in this regularization divergent for **every** chosen real phase of the actual field in **every** complete cell.

The points in (5.4) have V!=0. They are poles of the chosen real quotient chart, not physical singularities, new volume sources, or necessarily phase vortices. The calculation invalidates the specific zero-flux argument; it does not declare every chart-free phase method impossible.

### 5.6 Full-graph use, not one isolated sector

By D2 there are finitely many complete cells in each Q_j. Under X0 the two collections are disjoint in their interiors, since Q1 intersect Q2 would be a bounded common-fluid component. The same global phase alpha in (5.1) may be used throughout. Identity (5.3) holds on each complete cell, and summing it keeps every wall boundary condition and every cell. One can choose one regular patch from section 5.4 in each cell; the corresponding finitely many positive lower bounds add in (5.8).

No normal zero of q1 or q2 is excised. No interior eigenfunction is discarded. All u,v are the actual phases determined by the original p and original q_j, not arbitrary elements chosen from the spectral kernel. The argument has reached the complete original graph, but it has produced an obstruction to this quotient proof, not an inconsistency of that graph.

### 5.7 Phase averaging gives an exact invariant coefficient

The coordinate nature of the preceding poles can be checked quantitatively rather than hidden. Let rho=|V| and j=Im(conjugate(V) grad V), which do not depend on the constant phase alpha. On rho>0 choose a local argument theta. Write a=grad rho and b=rho grad theta=j/rho. For u=rho cos(theta-alpha), v=rho sin(theta-alpha), the first right-hand integrand in (5.3) is

    epsilon^2 rho^2 sin^2(beta)
       |cos(beta) a-sin(beta) b|^2/(epsilon^2+rho^2 cos^2(beta))^2,
    beta=theta-alpha.

Integrating over alpha in [0,pi] makes the mixed term vanish. Put s=sqrt(epsilon^2+rho^2). Direct trigonometric integration gives

    A_epsilon(rho)=pi epsilon (s-epsilon)/[2s(s+epsilon)],
    B_epsilon(rho)=pi (s-epsilon)(s+2epsilon)/[2epsilon(s+epsilon)],
    C_epsilon(rho)=pi epsilon(s-epsilon).                     (5.9)

Here A is the coefficient of |a|^2, B of |b|^2, and C is the phase integral of epsilon^2 v^2/(u^2+epsilon^2). For example, the substitution tan(beta)=t yields

    integral_0^pi 1/(epsilon^2+rho^2 cos^2(beta)) d beta
       =pi/[epsilon sqrt(epsilon^2+rho^2)].

Differentiating this elementary identity with respect to epsilon^2 and rho^2, and writing sin^2=1-cos^2, gives exactly (5.9). There is no asymptotic angular truncation.

Thus (5.3), averaged over mathematical projections of the same single field, is

    integral_0^pi E_epsilon(alpha) d alpha
       =integral_C [ A_epsilon(rho)|grad rho|^2
                     +B_epsilon(rho)|j|^2/rho^2
                     +k^2 C_epsilon(rho) ] dx.               (5.10)

On {rho=0} the first two terms may be set to zero almost everywhere. This is legitimate because V is smooth and the gradients of its components vanish almost everywhere on their common zero set; alternatively the calculation first holds on rho>0 and then extends by the Sobolev chain rule. No nodal point mass is being asserted in (5.10).

For fixed rho>0, epsilon A_epsilon(rho)->0 and epsilon B_epsilon(rho)->pi rho/2. Moreover s-epsilon<=rho, and the formulas give uniform bounds

    0<=epsilon A_epsilon(rho)<=pi rho/4,
    0<=epsilon B_epsilon(rho)<=3pi rho/4.

The sum |grad rho|^2+|j|^2/rho^2 equals |grad V|^2 where rho>0, so rho|grad V|^2 is an integrable majorant on the bounded actual cell. The last term in epsilon times (5.10) tends to zero and is bounded by pi k^2 epsilon^2 rho. Dominated convergence therefore proves the full-cell limit

    lim_(epsilon->0) epsilon integral_0^pi E_epsilon(alpha) d alpha
       = (pi/2) integral_C |j|^2/|V| dx > 0,                 (5.11)

where the quotient on {V=0} is defined as zero. It is bounded by |V||grad V|^2, so no improper integral is concealed.

For strictness, if j vanished everywhere on {V!=0}, then on a small ball with V!=0 the local phase would be constant, contradicting section 5.1. Thus j is nonzero on a real open subset, and the integral in (5.11) is strictly positive. The same limit adds over the full finite cell collection.

This is an exact invariant interpretation of the failed estimate, not a new independent positive-source theorem. Its density is rho^2 times the familiar phase-current density |j|^2/rho^3 occurring in R010's amplitude calculation. The new calculation is the regularized quotient identity and its exact positive divergence coefficient. It does not fabricate a zero modulus-square moment, remove the old body forcing, or produce an incompatibility with the original source.

## 6. Full-source checks for the second attack

The quotient calculation only tests the original actual solutions. In particular, in C contained in G_j,

    u=Re[exp(-i alpha)(p-S_j q_j)],
    v=Im[exp(-i alpha)(p-S_j q_j)],                           (6.1)

with the complete H_0^(1) kernel, its regular part, and the actual q_j on every original wall arc. The other wall's zero trace on the complete-cell boundary comes from actual equality on E, as in D2. Nothing identifies q1 and q2 on their different walls or replaces either by a free density.

The exact zero-extension source remains (1.1). The original incidence is used nontrivially in proving the independent phases and hence the strict lower bound (5.8). It has not been replaced by a homogeneous incident condition.

For comparison, if a proposed alternative pairs against p times a Helmholtz field h, the product identity remains

    L(p h)=p[2ik d.grad h-k^2 h],       when Lh=0.             (6.2)

For an arbitrary h the exact formula is L(ph)=p[Delta h+2ik d.grad h]. These body terms have not been deleted or converted into a zero homogeneous test. Likewise (4.1) retains all annular patch sources. The present argument makes no modulus-square zero-moment assertion.

## 7. New information, reused identities, and scope

| Item | What is actually supplied | Status in this lane |
|---|---|---|
| Standard X0 gluing | Same V on all G1 union G2 | Reused; not a theorem increment |
| B002 factorial obstruction | Exact absolute-integral growth (2.1)–(2.2) | Reused and preserved |
| Full-wall scalar pressure test | Exact fixed-k field plus two actual C-infinity zero curves, with no analytic extension | New author diagnostic beyond B002's wall-free sector test; lacks actual independent phases and incidence |
| Second-phase repair | Exact boundary problem (3.9) | Unsolved; no constructed second phase |
| Global phase quotient | Full-cell identity (5.3), regular nodal defect existence (5.4), strict divergence (5.8), and exact phase-averaged coefficient (5.11), on the complete graph | New author calculation for this packet; the underlying phase-current density is reused, with no global novelty claim or independent acceptance |
| Local filling/source compensation | Entire residual (4.1)–(4.2) | Reused B002/MAIN003; explicitly not source removal |
| Physical exclusions | No complete original class excluded by this lane | Zero |

The scalar construction must not be cited as a counterexample to the actual two-phase continuation claim. Conversely the compulsory quotient defect is not a physical counterexample: it is a necessary property of any hypothesized same-data pair, and identifies why this particular attempted real-phase rigidity proof fails.

R010's accepted exposed orthogonal violating class is not expanded here. No inheritance of B002, C002 or MAIN003 as independently accepted theorems is claimed. X0, general X2, N2, M and original CB2D remain unresolved.

## 8. Exactly one first unpaid arrow

For the selected local-to-global route, the first unpaid arrow is:

> **The original fixed-p, two-independent-phase, complete two-wall X0 data imply analytic continuation of the actual glued V through every exposed transverse vertex.**

The scalar full-wall version of that implication is false by section 3. The actual version is not refuted by that example and is not proved here. The competing global quotient route cannot supply it or bypass it: the proposed zero-energy step is invalid by the proved strictly positive defect (5.8).

Even if this first arrow is later paid, section 4 records subsequent work still needed: legal continuation beyond the vertex neighborhoods on the original full graph and a treatment of the entire nonzero source. These later obligations are not silently included in a local theorem. No complete branch is ready for the required two fresh nonauthor reconstructions, and no complete original blueprint exists for the coordinator's whole-problem verifier.

No missing external theorem is silently used. If a coordinator supplies a continuation result for the first arrow, its exact needed hypotheses are positive fixed k, two independent real phases of the same actual field, two complete one-sided C-infinity zero walls, all allowed transverse angles and normal zeros, with no analytic-wall assumption. A theorem for one scalar solution, a wall-free wide sector, formal jets, or already analytic curves would not address the arrow identified here.

## 9. Reproducibility and self-check boundaries

The mathematical calculations are exact analytic derivations, not floating-point evidence. Reproduce section 3 by differentiating (3.3), applying its exponential bounds, constructing the four actual nodal half-arcs with the explicit nonzero transverse derivative, joining opposite flat graphs, and comparing jets to H. Reproduce section 5 by inserting the two displayed weak test functions, expanding gradients, completing squares, proving the nodal-domain restriction argument, changing variables t=u at a regular nodal arc, and evaluating the elementary trigonometric integral used in (5.9).

Seven denominator-cleared polynomial identities in (5.3), (5.5) and (5.9) were also checked with exact BigInt arithmetic in the available JavaScript V8 execution tool. The executed source is `algebra_check_001.js` and the raw result is `ALGEBRA_CHECK_JS_001.log`; call `runAlgebraChecks()` in a JavaScript engine supporting BigInt to reproduce them. This is author algebra checking only, not an independent mathematical reconstruction or proof-verifier result. The earlier Python launcher attempt returned exit code 9009 with no output, so no Python check was executed; that attempt and its unexecuted source are preserved separately in `ALGEBRA_CHECK_ATTEMPT_001.json` and `algebra_check_001.py`. No empty log file is represented as a successful computation.

The transcript's initial large combined file-read response was truncated. Affected required inputs and status documents were re-read in smaller outputs; the ledger records only conservative ranges for AGENTS.md. Hash checks are separate from text-reading claims. No older reviewer reading has been inherited.

The supplied R008/R009 memory absences and approval denials are preserved as input facts. There is no memory-init/append/search/branch-update or theorem-search retry, no direct memory storage write, no alternative channel, and no invented native persistence success. The visible result files are the only persistence claimed. No service health, Git publication, remote readback, Goal pause, or coordinator action is claimed by this lane.
