# R005 complete corner-only exclusion candidate C — version 2

Evidence level at freeze: AUTHOR_RESEARCH. Main has independently reconstructed the complete chain below, joining the supervisor's unreviewed MATH_002/003 candidate, B's full geometric reconstruction and main's exact weighted-moment calculation. C's author challenge is not a nonauthor review. No Rethlas whole-problem or Lean verification is claimed.

## Exact theorem under review

Fix any original preselected k>0 and d in S^1 and the coefficient-one plane p=exp(ik d.x). Suppose D_- compactly contained in D_+ is a legal strict nested smooth Jordan pair with equal complete complex far fields. Form the SAME actual inner source q, two characteristic phase fields, irreducible determinant component C carrying a physical outer-wall germ, connected normalization S, canonical global logarithm R, and disk-cover angular probability mu as in the exact R002/R003 dependencies.

Then mu(Mixed)>0; equivalently the corner-only condition mu(Mixed)=0 is incompatible with the complete actual source. This is exactly obligation C. It does NOT prove obligation M, which would require mu(Mixed)=0 from another original-source argument. It does not close general N2, nonnested X2, or original CB2D.

All geometries remain arbitrary smooth Jordan materials within strict nesting. Both phases, original p and q, all original walls and full resonant kernels, all source remainders and every actual sheet integer are retained. Outgoing is imposed only on the scattered field. No auxiliary scattering data or hidden-fluid identification is introduced.

## Established entrance facts to reconstruct in the frozen dependency chain

The exact global source representation is

    U=V-H ell/(4pi), U#=V#-H# ell/(4pi),
    exp ell=(z-a0)(w-conjugate(a0)),
    H=-integral_Gamma J((z-a)(w-conjugate(a)))q(a)ds,
    J(t)=sum_(j>=0)(-k^2t/4)^j/(j!)^2.

V retains the original plane and full regular/logarithmic source integrals. The entire H is nonzero, satisfies H_zw=-(k^2/4)H and the stated # symmetry. For the actual original plane the determinant V H#-V# H is nonzero; the physical far-field pairing selects a component on which H is not identically zero. On its normalization R=4pi V/H extends holomorphically and exp R=P, with BOTH phases zero. The normalization is proper over compact subsets of Omega=G x G* only.

The exact angular construction supplies finite actual z,w,R limits almost everywhere and at least one source coordinate. The fixed detector F, one-sided smooth source traces, angular uniqueness and source marginal nonatomicity yield M005_v2's good-corner orientation and C2 implicit graphs. Only the fixed C2 version is used. The exact proof bodies and clauses are listed with hashes in DEPENDENCIES.md for this freeze. They must be independently read, not inferred from old review labels.

The following complete new proof first localizes high-sheet corners to an entire critical set, proves that set finite on the compact source torus, and then rules out its carrying the positive logarithmic defect. The local normalization facts are also reconstructed in the appendix.

## Lemma 1: regular source zeros cannot be high-sheet good-corner accumulation points

Let b_j be bases of good actual corner arrivals, and suppose b_j tends to a finite corner b while the actual integers satisfy `|N_j|->infinity`. Then

`H(b)=H#(b)=0`, and `H_z(b)H_w(b)=0`.                         (1)

The same argument with the phases interchanged also gives `H#_z(b)H#_w(b)=0`, although that extra condition is not needed below.

### Proof: one fixed reference lift and one fixed extension

Choose a product tubular neighborhood of b and a holomorphic logarithm L0 of `(z-a0)(w-conj(a0))` on a slightly larger full neighborhood. Set

`u0=V-H L0/(4pi)`, `v0=V#-H# L0/(4pi)`.

These are the actual reference-lift fields. They are bounded with their first two one-sided derivatives on smaller product charts. At each sufficiently late b_j, the actual arriving integer

`n_j=(R_bj-L0(b_j))/(2pi i)`

differs from N_j by a uniformly bounded amount, since Im L0 is bounded and the principal product argument lies in a fixed interval of length 2pi. Therefore `|n_j|->infinity`. The complete phase equations are

`u0(b_j)-i n_j H(b_j)/2=0`, `v0(b_j)-i n_j H#(b_j)/2=0`.

Boundedness proves the first two equalities in (1).

Suppose now that both H_z(b) and H_w(b) are nonzero. Choose once a C2 real extension `u_ext` of u0 to a full product neighborhood. One explicit construction is finite normal reflection in the two tubular normal variables successively: for a negative normal coordinate r use `sum_{l=1}^3 c_l u(...,-l r,...)`, where `sum c_l(-l)^q=1` for q=0,1,2. Shrinking the chart keeps all evaluation points in the larger original chart. The invertible Vandermonde system gives a C2 extension with the original one-sided jets. This construction is used only for real implicit functions.

For real epsilon near zero define the real C2 equation

`B_epsilon(z,w)=H(z,w)+2i epsilon u_ext(z,w)=0`.

At epsilon=0,b its real w-Jacobian is multiplication by H_w(b), hence is invertible. The parameter-dependent real implicit-function theorem, applied once at `(b,0)`, gives a C2 graph

`w=phi_epsilon(z,conj(z))`

on one fixed full real z-neighborhood for all sufficiently small |epsilon|. It is the unique nearby zero graph. On compact smaller neighborhoods it converges in C1 to the holomorphic regular graph `w=phi_0(z)` of H=0. Put `phi_j=phi_(1/n_j)`. At all points of this graph that lie in Omega, the equation is the original holomorphic equation `(2i/n_j)U_nj=0`; its nonzero w-derivative and the Cauchy-Riemann equations show that phi_j is holomorphic on that genuine fluid set. Nothing is asserted holomorphic on the extension side.

### Proof: matching the actual corner tangent

For each sufficiently large j, its actual radial tail eventually lies in this product neighborhood on sheet n_j. Near its good endpoint it also has the C2 actual graph provided by the frozen corner theorem. Interior points of that tail satisfy B_(1/n_j)=0. The uniqueness of the preceding implicit graph identifies the two graphs on a nonempty open part of the actual curve there. Their first derivatives agree on that part and hence, by their continuous one-sided extensions and a sequence on the tail, agree at b_j itself.

Writing `b_j=(gamma(s_j),conj(gamma(u_j)))`, the negative ratio of the actual good-corner graph is consequently

`lambda_j=phi_j'(gamma(s_j)) tau(s_j)/conj(tau(u_j)) <0`.

At this boundary point the extension jets satisfy the original Cauchy-Riemann equations, so

`phi_j'=-(H_z+2i (u0)_z/n_j)/(H_w+2i (u0)_w/n_j)`.

The uniform derivative bounds and C1 convergence give

`lambda_j -> lambda_0=-H_z(b)tau(s_0)/(H_w(b)conj(tau(u_0)))`.

This limit is finite and nonzero; as a limit of negative real numbers it is strictly negative. The argument did not assume that the original fixed detector F remains regular at the limiting b.

### Proof: the uniform genuine-fluid epigraph

Use z tubular coordinates `Z(s,r)=gamma(s)+r nu(s)`, with `nu=-i tau` and r>0 the actual z-fluid side. Let delta_*(w) be smooth signed distance to Gamma*, positive in G*. Define

`a_j(s,r)=delta_*(phi_j(Z(s,r)))`, and similarly a_0.

At `(s_0,0)`, the complex-linear differential gives

`D phi_0(nu(s_0))=-lambda_0 conj(nu(u_0))`,

so `(a_0)_r(s_0,0)=-lambda_0>0`. Shrink to one closed rectangle about `(s_0,0)` on which `(a_0)_r>=2c>0`. C1 convergence gives `(a_j)_r>=c>0` there for all sufficiently large j. The parameter implicit theorem, or the intermediate value theorem with this uniform derivative, gives C1 roots `r=h_j(s)` converging uniformly to h_0 on a smaller common s-interval, with

`a_j(s,r)>0 <=> r>h_j(s)`.

Choose a fixed small height eta>0 inside the rectangle, then shrink the s-interval and increase the lower index j so that `|h_j(s)|<eta/2` for every s in that interval. This is possible because h_0(s_0)=0 and h_j converges uniformly. The actual fluid graph domain is exactly

`E_j={(s,r): s in I, max(0,h_j(s))<r<eta}`.             (2)

It is connected: each point can first be moved vertically to height 3eta/4, and points on that horizontal line can then be connected. It contains the SAME nonempty open rectangle `I x (3eta/4,7eta/8)` for all these j. On this rectangle z has distance at least 3eta/4 from Gamma and w has signed distance at least c eta/4 from Gamma*. The graphs stay within fixed bounded coordinate neighborhoods. Hence evaluating them at one fixed z_* in that rectangle yields points in one compact subset K of Omega.

Each actual arriving tail eventually enters E_j: its z-limit has s_j in I and r=0, its w-limit lies on Gamma*, and its late points have both fluid distances positive. The source contact set may have infinitely many components or tangencies; (2) nevertheless has the asserted connectedness. No boundary continuation through material has occurred.

### Proof: both phases, the same component, and properness

On E_j the first full phase is zero by construction. The other full phase `v0-i n_j H#/2` composed with phi_j is holomorphic. It vanishes on a nonempty open actual arriving branch, so the identity theorem on the connected E_j makes it zero everywhere. The determinant is zero there as well. This connected holomorphic graph shares an open part with the selected actual irreducible component C, so it lies in that same component. It cannot change to a different component at a crossing: the analytic parametrized graph already extends the original branch, and C is a closed analytic set.

The graph has its corresponding normalization lift. Locally it is a nonsingular branch, even at a crossing with another branch; continuation of that branch defines the lift. Equivalently the usual normalization lifting property for a holomorphic map from the nonsingular graph gives the same lift. H is not identically zero on this graph, because an open graph subset belongs to C and H is not identically zero on C. Therefore the canonical quotient `4pi V/H` equals `L0+2pi i n_j` on a nonempty open subset, and by holomorphy/removability on its full lift. Thus the points above `(z_*,phi_j(z_*))` have

`R=L0(z_*,phi_j(z_*))+2pi i n_j`.

Their bases lie in K. M004's proper normalization makes `nu^(-1)(K)` compact in S. Its holomorphic R is bounded there, whereas the displayed values are unbounded. This is the contradiction. It proves (1). The same proof applies to H# with the second original phase as the graph equation. QED.

## Lemma 2: the exceptional entire analytic set is discrete

For the nonzero entire reflected Helmholtz pair H,H#, put

`Z={H=H#=0, H_z H_w=0}` in C2.

Then Z is locally discrete. In particular

`E=Z intersect (Gamma x Gamma*)`

is finite.

### Proof including multiplicity and singular branches

Suppose Z contained a positive-dimensional local irreducible curve B. At a generic smooth point of that curve, choose a reduced holomorphic defining function chi with nonzero gradient and write

`H=chi^m h`, with m>=1 and h nonzero nearby.

If m=1, restricting H_z H_w=0 to B gives `chi_z chi_w=0`. If m>=2, substitute this factorization into the exact Helmholtz equation `H_zw=-(k^2/4)H`. After division by `chi^(m-2)` and restriction to B, its lowest-order term gives

`m(m-1)h chi_z chi_w=0`.

Again the product of the two restricted holomorphic derivatives is zero. On the connected irreducible smooth branch, one factor is identically zero. If chi_z=0 there, then chi_w is nonzero generically and the local graph `w=phi(z)` has derivative zero, hence is a segment of a horizontal characteristic line. The case chi_w=0 gives a vertical characteristic line. The identity theorem on that line implies that BOTH entire H and H# vanish on the full line.

This is impossible. For example, if both vanish on `w=b`, the reflection formula `H#(z,w)=conj(H(conj(w),conj(z)))` also gives H=0 on `z=conj(b)`. Expand H about their intersection as `sum c_pq Z^p W^q`. The two zero axis traces give `c_p0=c_0q=0`. The PDE gives

`(p+1)(q+1)c_(p+1,q+1)=-(k^2/4)c_pq`.

Repeatedly reducing both indices to an axis makes every coefficient zero. H vanishes locally and then everywhere, contrary to its original nonzero far-field/source pairing. The vertical case is identical with coordinates interchanged.

For clarity, singular points do not supply an alternative accumulation set. The local finite analytic-curve construction used by M004 gives finitely many normalized branch disks of H=0 near any point (including multiplicities removed from its local equation). If Z had distinct points accumulating there, one of these finitely many disks would contain a sequence of preimages accumulating at its center. The holomorphic pullbacks of H# and H_z H_w would vanish on that sequence and hence identically on that disk. Its image would be a curve B of the forbidden kind. This proves local discreteness directly. Since Z is closed and the source torus compact, an infinite intersection would have an accumulation point; therefore E is finite. QED.

## Uniform localization consequence

Outside any open neighborhood O of the finite set E in the source torus, the actual |N| on good corner arrivals is uniformly bounded. Otherwise a high-sheet sequence has a convergent subsequence in the compact complement of O, and Lemma 1 places its limit in E, a contradiction. This is a statement about the same actual arrivals; no independent source-torus probability is substituted.


## Actual angular variables and positive defect

Assume for contradiction that mu(Mixed)=0. All angular mass is then on the source torus K=Gamma x Gamma*. Let A=R-2log rho, a=A(s0)>0 real and A_b=x+iy. Since 0<rho<dist(a0,Gamma), there are constants 0<delta<=x<=M on this compact torus and Re A>=delta throughout S. Let xi=exp(-A_b)=rho^2/P(z_b,w_b) and f_t(y)=t y^2/(t^2+y^2). xi is a continuous nonzero function of the base, not a chosen logarithmic branch. The scalar defect is D=a-integral x dmu.

Lemmas 1-2 above give the finite set E and uniform boundedness of the actual |N| on good corners outside every neighborhood of E. The following mean calculation uses precisely the SAME mu and actual N; it does not assume any moment of |N|.

The two limits used below are stated explicitly:

    (W0) integral f_t(y) dmu -> D=2g(z0)>0.
    (W1) integral f_t(y) xi^m dmu -> 0 for every fixed integer m>=1.

## Proof of W1

For t>2M+a+1 define, on Re z>=delta,

    Q_t(z)=t z^2/(z^2-t^2),
    G_(t,m)(z)=Q_t(z)(exp(-m z)-exp(-m t)).

At +t the numerator difference has a simple zero. Since
z^2-t^2=(z-t)(z+t), the value extends holomorphically there and equals
-(m t^2/2)exp(-mt). The pole -t is outside Re z>=delta. For each fixed t,m, G is bounded on this half-plane: outside a large disk Q_t is bounded and |exp(-mz)|<=exp(-m delta); on the remaining closed bounded half-plane portion the removed function is continuous. No bound uniform in t is required for the disk mean.

G_(t,m)(A) is therefore bounded and holomorphic on the actual disk cover. Its mean at zero, followed by dominated convergence in the disk radius for this fixed t,m, yields

    integral G_(t,m)(A_b) dmu = G_(t,m)(a).                  (W2)

The right side tends to zero as t tends to infinity, since Q_t(a)=O(1/t) and the exponential difference is bounded.

The exact identity Q_t(iy)=f_t(y) holds. Also

    Q_t'(z)=-2 t^3 z/(z^2-t^2)^2.

For z=s+iy with 0<=s<=M<t/2,

    |(z-t)(z+t)| >= t^2/4+y^2,

so, setting v=y/t,

    |Q_t'(z)| <= 2 sqrt(1/4+v^2)/(1/4+v^2)^2 <= 16.

This coarse constant is sufficient. Integration on the horizontal segment gives

    |Q_t(x+iy)-f_t(y)| <= 16 M.                            (W3)

For every finite x,y the difference tends to zero, since both terms tend to zero. Because |xi|<=exp(-delta), dominated convergence proves

    integral [Q_t(A_b)-f_t(y)] xi^m dmu -> 0.               (W4)

Moreover |Q_t(A_b)|<=t+16M, so

    exp(-mt) |integral Q_t(A_b) dmu|
        <= exp(-mt)(t+16M) -> 0.                           (W5)

Expanding W2, and using W4-W5 and G_(t,m)(a)->0, proves W1. Notice that the DCT majorant is 16M exp(-m delta), not t; the potentially large positive f_t remains in the genuine defect measure.

## Reconstruction of W0 and positivity

For each t>0, t A/(t+A) is bounded holomorphic because Re A>0. Its angular mean is t a/(t+a). Positive-harmonic Fatou implies integral x<=a. Taking real parts gives

    t a/(t+a)
      = integral t x(t+x)/[(t+x)^2+y^2] dmu
        + integral t y^2/[(t+x)^2+y^2] dmu.

The first term tends to integral x by domination by x. The difference f_t(y) minus the second integrand is nonnegative, tends pointwise to zero, and is bounded by x/2, because

    sup_(v>=0) v/[(t^2+v)((t+x)^2+v)] = 1/(2t+x)^2.

Thus integral f_t->a-integral x=D.

Let h be the bounded exterior harmonic extension of log|z-a0| from the original smooth Jordan wall, including its finite value at infinity, and let g=log|z-a0|-h. The maximum principle on truncated exteriors gives g>0 in G and g=0 on Gamma. Pullbacks of h(z),h(conjugate(w)) are bounded harmonic functions on the actual cover, so their angular means are their common physical-base value h(z0). Subtracting gives

    D=2g(z0)-integral [g(z_b)+g(conjugate(w_b))] dmu.

Under corner-only both boundary terms vanish. Therefore D=2g(z0)>0. This is reuse of the exact frozen R003 proof, not a new R005 defect claim.

## Finite high-sheet cluster contradiction

Let K=Gamma x Gamma* be the compact source torus. Discard only the one fixed null exceptional set needed for actual good arrivals. Suppose all subsequential limits in K of good arrivals with |N|->infinity lie in a compact E. Then outside any open neighborhood O of E the good actual |N| is bounded. Otherwise choose a sequence with |N|->infinity outside O and use compactness to obtain a forbidden cluster outside O.

Since y=2pi N+Arg[(z_b-a0)(w_b-conjugate(a0))] with |Arg|<=pi, y is bounded there. Hence f_t(y)->0 uniformly off O. The positive measures f_t(y)dmu have total masses tending to D and are thus uniformly bounded for all sufficiently large t. It follows that for every continuous function B on K with B|E=0,

    integral f_t(y) B(z_b,w_b) dmu ->0.                    (W6)

Indeed choose O so |B|<epsilon there, bound its contribution by epsilon times the bounded total mass, and bound the complement by its uniform f_t decay times ||B||_infinity.

If E is empty, bounded N on all good arrivals already contradicts W0. If E is finite and nonempty, enumerate the finitely many distinct nonzero values of xi on E as xi_1,...,xi_r. Set

    P(X)=product_(j=1)^r (1-X/xi_j).

Then P(0)=1 and B=P(xi) is continuous and zero on E, so W6 says integral f_t P(xi)->0. Expanding the polynomial and using W1 and W0 gives the same limit D>0, a contradiction.

All actual arrival integers remain unchanged. Finite N almost everywhere is never used as an integrability statement. Smooth Gamma is never treated as analytic. This module establishes no estimate for mixed arrivals, whose unbounded second coordinate would invalidate the bounded x premise and compact K argument.


## Appendix: local finite branches and the proper normalization used here

This appendix reconstructs the elementary complex-curve construction rather than importing any three-dimensional historical formula. It is classical reuse, not new R005 progress.

Let f be a nonzero holomorphic function near a point of C^2 where f=0. Make a nonsingular complex-linear coordinate change (u,v) so that f(0,v) is not identically zero. Choose a sufficiently small v-circle on which f(0,v) is nonzero, with only its central zero inside. For all sufficiently small u, f(u,v) remains nonzero on that circle and its number d of zeros inside, with multiplicity, is fixed by the argument principle. The power sums of these roots are holomorphic in u, since they are the contour integrals of v^j f_v/f. Newton identities produce a monic polynomial P(u,v) of degree d, holomorphic in u, with precisely these roots and multiplicities.

For each fixed u, f/P has no singularities or zeros inside the circle. Joint holomorphy is obtained without an assumed preparation theorem by the Cauchy integral of f(u,eta)/[P(u,eta)(eta-v)] around that circle; for fixed u it equals f/P, and the integral is jointly holomorphic. Thus the zero set locally is that of P.

Over the field of meromorphic germs in u remove repeated factors of P by the Euclidean algorithm with its v derivative. The resulting square-free monic polynomial has meromorphic coefficients and a nonzero meromorphic discriminant. On a sufficiently small punctured u disk all coefficients are holomorphic and the discriminant is nonzero. Its distinct roots are bounded because they are roots of the original P and lie in the fixed v disk. They form a finite unramified covering of this punctured disk. Continuation once around the puncture permutes finitely many roots. For each monodromy cycle of length e, substituting u=t^e makes one root v(t) single-valued and holomorphic on a punctured t disk. Boundedness removes the puncture. The map t -> (t^e,v(t)) is one-to-one on the punctured disk for a primitive cycle and parametrizes the corresponding local branch; separate cycles give the finitely many local branches. This includes singular branches and removes multiplicity without deleting their points.

Use one abstract t disk for each such branch. On overlaps their regular-point parametrizations agree, and transition maps extend across added points by removable singularities (as do the inverses); hence they glue to a Riemann surface. The local projection is finite. Over a smaller closed bidisk its preimage is contained in finitely many compact subdisks, because |t|^e=|u|. Finite local covers over any ambient compact set prove properness there. This also proves the normalization lifting fact for an analytic graph branch: the graph selects its primitive branch disk on the punctured regular set and the lift extends at the added point. Other branches at a crossing are separate points, not a license to switch.

Local singular points and branch intersections are isolated after the square-free reduction, by the nonzero discriminant away from u=0 in the chosen chart. If a closed analytic subset of the curve has points accumulating at an interior point, their preimages have an accumulation in one of these finite branch disks. A holomorphic defining function that vanishes along that sequence vanishes on the full disk. This is the exact finite-branch principle used to deduce that the exceptional Z is locally discrete once all its curve branches have been excluded.

For a global irreducible reduced curve C, this construction gives connected normalization: if it were disconnected, the locally finite proper images of its component groups would split C into proper closed analytic curve subsets, contrary to irreducibility. A connected Riemann surface has the ordinary universal cover constructed from homotopy classes of paths from a base point. Coordinate disks are simply connected; attaching their endpoint path extensions gives the covering topology, local homeomorphism, and path lifting, and lifted holomorphic charts make the cover a Riemann surface. This topological covering is not a coordinate projection of C and is not asserted proper.

Its bounded nonconstant holomorphic coordinate rho/(z-a0) makes it hyperbolic. The exact classical uniformization input is: a simply connected Riemann surface admitting a bounded nonconstant holomorphic function is biholomorphic to the unit disk. Source: X. Huang, Lectures Notes on Complex Variables II, Definition 3.3.1, Lemma 3.3.3 and Theorem 3.3.4, with the Perron construction in section 3.2, https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf. Full bearing proof was read through the primary web extraction lines 4701–5017, with raw requests/returns retained. The notes' printed sign/name slips are not imported: the positive Green pole is -log|t|, its conjugate period is -2pi, and exp(-G-iG*) has a simple zero. The actual bounded coordinate supplies the hypothesis; no arbitrary hyperbolic surface is assumed to admit a nonconstant bounded harmonic function. The finite-source angular/Privalov proof and its exact mean are fully in the listed R003 body.

No external algebraic geometry classification, global coordinate degree, end compactification, or source-wall analyticity enters this construction.

## Conclusion, scope, first open arrow and reproduction

The geometric/source lemmas establish the finite-cluster premise used in the last paragraph. The positive defect D=2g(z0)>0 and the vanishing positive weighted moments yield the displayed contradiction. Therefore corner-only arrivals are impossible and mu(Mixed)>0.

This completes the candidate proof of C at author level. The first unproved arrow toward N2 is independent: the full original fixed-source equations exclude positive angular-mu mass of mixed collars. No line of this proof supplies that arrow. General N2 still requires it (or a distinct direct exclusion) and a full original entrance reconstruction; X2 and original CB2D retain their separate obligations.

The new information relative to R003 is the uniform perturbative genuine-fluid escape construction, the entire-source critical finite-set reduction allowing curved common components, and the positive-exponential moment identities. Unchanged source representation, corner orientation, angular construction and scalar defect are reuse.

Reproduce every lemma and the bounded mean, match the actual original source definitions and fixed C2 hypotheses in the dependency packet, and independently check the exact statement above. Numerical agreement, consensus and byte hashes are not proof verification. This version is frozen for two NEW nonauthor full-chain reconstructions. Any later correction requires a new version and new hash binding.
