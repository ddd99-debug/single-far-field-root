# R003/A — finite-source, finite-sheet boundary measure for the actual component

RH_MODE=RETHLAS_ONLY. Allowed history: the root task packet and the explicitly named R002 source/component proofs. Model role: gpt-6-astra / ultra. This is an author proof of a scoped necessary condition; it is not a full N2 or CB2D proof and has not received independent review.

## Fixed actual object and notation

Assume the original strict nested equal-data configuration at its preselected k,d and coefficient-one plane wave. Let D be the inner material, Gamma its smooth Jordan wall, G=C minus cl(D), and G* its conjugate. Use exactly M004's irreducible component C carrying the actual outer-wall germ, its connected normalization nu:S->C, its actual source functions V,H,V#,H#, and its canonical holomorphic lift R. Thus nu is proper into Omega=G x G* and, on S,

    exp R = (z-a0)(w-conj(a0)),
    4pi V = H R,       4pi V# = H# R.                 (A.1)

Here z,w mean the coordinate functions pulled back to S; a0 is any fixed point of D. Both original phases, the actual density q, and all of the original source correction remain in (A.1). Choose rho>0 with the closed disk cl B(a0,rho) contained in D, put c=2 log rho, and define

    f=rho/(z-a0),       g=rho/(w-conj(a0)),
    h=1/(R-c+1),       eta=(f,g,h).                    (A.2)

Since Re R=log|(z-a0)(w-conj(a0))|>c, all three coordinates are holomorphic, nonzero, and have modulus strictly less than one. In particular, h is not a new choice of logarithmic sheet. It is a bounded transform of the same R.

For a point xi=(F,G0,H0) with F G0 H0 nonzero, the inverse formulas are

    z=a0+rho/F,  w=conj(a0)+rho/G0,  ell=c-1+1/H0.     (A.3)

The letter G0 in this inverse formula is a scalar coordinate and is distinct from the exterior domain G.

# lemma A.1: harmonic measures on smooth compact exhaustions

## statement

Let S be a connected noncompact Riemann surface. There is an increasing exhaustion by connected relatively compact domains S_n with smooth boundary. If S has an antiholomorphic involution tau and tau(s0)=s0, the exhaustion can be chosen tau-invariant and to contain s0. For each n there is a probability measure omega_n on partial S_n such that

    u(s0)=integral_partial S_n u d omega_n             (A.4)

for every real harmonic u defined on a neighborhood of cl(S_n). Complex harmonic functions satisfy the same identity componentwise. If the exhaustion is tau-invariant, omega_n is tau-invariant.

## proof

A smooth proper exhaustion function exists by a locally finite coordinate cover and a partition of unity. In the present application it can also be obtained by pulling back a smooth proper exhaustion of Omega through the proper map nu. Average this function with its tau-pullback when tau is present. Regular increasing values, and the connected component of each sublevel containing s0, give the claimed exhaustion. Every compact path from s0 is eventually contained in one sublevel, so these components exhaust S. They remain tau-invariant because tau fixes s0.

For completeness, the compact smooth bordered Dirichlet problem used here has the following elementary Perron proof. In a coordinate disk the Poisson kernel solves continuous boundary data. A continuous function is subharmonic if it lies below the Poisson replacement in every relatively compact coordinate disk. For continuous boundary data b on a relatively compact smooth domain Y, take the supremum U of continuous subharmonic functions with boundary limsup at most b. Constants bound this family above and below.

Fix a coordinate disk D0 compactly in Y and an interior point x. Choose a sequence from the Perron family approaching U(x), successively replace it by finite maxima and by its harmonic Poisson replacement on D0. The replacements form an increasing bounded sequence of harmonic functions on D0. The Poisson kernel and its derivatives on smaller disks, or the elementary Harnack inequalities obtained by comparing Poisson kernels, give a harmonic limit v. It satisfies v(x)=U(x). If any other Perron function is inserted into these finite maxima, the new harmonic limit is at least v and agrees at x; the minimum principle forces equality. Therefore v dominates every Perron function on D0 and U=v there. Thus U is harmonic on Y.

Smooth boundary points have exterior tangent disks in a conformal chart. If the tangent disk is B(a,r), touches at b0, and b1=(a+b0)/2, then
    beta(z)=log(r/2)-log|z-b1|
is a local negative subharmonic peaking function at b0. Its negative is a positive barrier. Truncating this positive superharmonic barrier by a small constant and extending it by that constant gives a global barrier. Comparing the Perron envelope with b(b0) +/- epsilon plus or minus a sufficiently large multiple of the barrier shows U tends to b(b0). The maximum principle gives uniqueness, positivity of the solution operator, and norm at most one.

Consequently b -> U_b(s0) is a positive linear functional on C(partial Y) with value one at the constant one. The compact-metric Riesz representation theorem supplies a unique Borel probability measure omega_Y. Its complete statement and bearing proof source are recorded below. Taking b=u|partial Y proves (A.4). Composing a Dirichlet solution with an antiholomorphic involution preserves harmonicity and its pole value at s0; uniqueness of the representing measure proves tau invariance.

This argument uses smooth *exhaustion boundaries inside S*. It assigns no smoothness, collar, finite topology, or puncture structure to the ends of S. QED.

# lemma A.2: no mass at coordinate or logarithmic infinity

## statement

For s0 in S, let omega_n be any exhaustion measures from Lemma A.1, and let mu_n=eta_*omega_n on the compact closed unit polydisk K. Every weakly convergent subsequence has a probability limit mu satisfying

    mu{F G0 H0=0}=0,                                  (A.5)

and, for j=f,g,h and 0<epsilon<1,

    mu{|j_coordinate|<epsilon}
        <= -log|j(s0)| / log(1/epsilon).              (A.6)

For every complex polynomial Q in three variables,

    integral_K Q dmu = Q(eta(s0)).                    (A.7)

For every continuous plurisubharmonic psi on a neighborhood of K,

    psi(eta(s0)) <= integral_K psi dmu.               (A.8)

## proof

Each u_j=-log|j| is nonnegative harmonic on S, because j is holomorphic and nowhere zero. Formula (A.4) gives integral u_j d omega_n=u_j(s0). Markov's elementary inequality then gives

    mu_n{|j_coordinate|<epsilon}
        <= u_j(s0)/log(1/epsilon).

Weak subsequential limits exist on the compact metric space K: choose a countable uniformly dense family in C(K), diagonally extract convergent integrals, extend the resulting bounded positive functional, and apply the same compact-metric Riesz theorem. For the open set {|j_coordinate|<epsilon}, the weak-limit lower bound for open sets gives (A.6). One can obtain that lower bound directly by increasing continuous functions bounded by its indicator. Let epsilon decrease to zero to obtain (A.5).

Since Q composed with eta is holomorphic on S, its real and imaginary parts are harmonic; (A.4) and weak convergence give (A.7). The composition psi composed with eta is subharmonic. Its harmonic extension from partial S_n dominates it by the maximum principle. Passing the resulting inequality to the weak limit yields (A.8).

The coordinate H0=0 means R escapes to infinity in the compactification (A.2), including unbounded deck number. Thus (A.5) controls sheet infinity as well as z- or w-infinity. It does not assert that such escaping sequences do not exist. QED.

# lemma A.3: the surviving support lies on the actual finite source boundary

## statement

Let mu be a limit as in Lemma A.2. Outside a mu-null set, formulas (A.3) produce a finite triple (z,w,ell) with

    (z,w) in [Gamma x cl(G*)] union [cl(G) x Gamma*],
    exp ell=(z-a0)(w-conj(a0)),
    4pi V_e(z,w)=H(z,w) ell,
    4pi V#_e(z,w)=H#(z,w) ell.                       (A.9)

Here V_e and V#_e are the one-sided exterior-product traces of the same source functions, including their full regular parts. No source density, mixed-domain term, arc correction, or phase is removed.

## proof

All base coordinates lie in the exterior-product closure. Consider an escaping sequence s_n in partial S_n for which f(s_n),g(s_n),h(s_n) converge to nonzero limits. The inverse formulas give finite limits z,w,ell. If (z,w) belonged to Omega, the sequence would eventually lie over a fixed compact neighborhood K0 contained in Omega. Properness of nu would put s_n in the compact set nu^{-1}(K0), contradicting exhaustion escape. Therefore at least one limiting coordinate belongs to its source wall.

The same argument excludes any open neighborhood in K of a finite triple with interior base from the weak-limit support: such a neighborhood has preimage contained in a fixed compact subset of S, and hence is disjoint from partial S_n for all sufficiently large n. Countably many such neighborhoods cover the interior-base set. Combined with (A.5), this proves the claimed finite source-boundary concentration without a path or endpoint classification.

The actual single-log source integrals have continuous one-sided traces at every finite point of the product closure. The local proof is already paid in M008 and N2b: split off the two separate integrable log kernels; the smooth-source local contribution is uniformly O(delta(1+|log delta|)), and the complement converges uniformly. There is no product of singular logs. For derivatives, subtraction of the local Cauchy density and integration by parts give the stronger smooth one-sided trace. Only continuity is needed here. A local branch of log P exists near every finite closure point, because a0 stays strictly inside D; normalized V remains the same single-valued source function.

Apply this continuity and the entire continuity of H,H# to the exact equations (A.1) along the sequence. The nonzero H0 limit makes R converge to ell by (A.3), including at H=0. Thus all identities in (A.9) pass to the limit. This does not continue the source through its wall. QED.

## Meaning of the lifted boundary equations

At a mixed source-face point z=gamma(t), w in G*, equation (A.9) is precisely the actual arriving-sheet version of N2b (13)-(14),

    U^{ee}(gamma(t),w)
       = U^{ie}(gamma(t),w) -(i/2) A_t[q](gamma(t),w),
    U^{#;ee}(gamma(t),w)
       = U^{#;ie}(gamma(t),w) -(i/2) A_t[conj(q)](gamma(t),w),

with both left sides zero on the arriving lift. At a corner
(z,w)=(gamma(t),conj(gamma(u))), the two equations retain

    integral_{u}^{t, actual sheet}
       J((gamma(t)-gamma(s))
          (conj(gamma(u))-conj(gamma(s)))) q(s) ds = 0,
    integral_{u}^{t, actual sheet}
       J((gamma(t)-gamma(s))
          (conj(gamma(u))-conj(gamma(s)))) conj(q(s)) ds = 0.           (A.10)

Here J(xi)=sum_{j>=0}(-k^2 xi/4)^j/(j!)^2. The integer count of full turns is determined by ell and the compatible source chart. No integer is selected afterward. This is a restatement of the previously paid source formula on the newly forced measure support, not a new local jump theorem.

# lemma A.4: reflection and harmonic-measure domination

## statement

Choose s0 on the lifted physical outer-wall oval. The measures in Lemmas A.2-A.3 may be chosen invariant under

    iota(F,G0,H0)=(conj(G0),conj(F),conj(H0)).         (A.11)

Use (A.3) to regard mu as a measure on finite lifted source-boundary triples. Define the face sets
    B_z={z in Gamma}, B_w={w in Gamma*}, B_c=B_z intersect B_w,
and the source-wall marginal
    nu_z(E)=mu{z in E}, E a Borel subset of Gamma.
Let omega_G^{z0} be the harmonic measure of Gamma for bounded harmonic functions in G, where z0=z(s0). Then

    nu_z <= omega_G^{z0},
    nu_z(Gamma)=mu(B_z)=mu(B_w)
                  =(1+mu(B_c))/2 >= 1/2.             (A.12)

The analogous reflected statement holds on Gamma*. In particular any Borel source-wall set carrying all z-face arrival mass has omega_G^{z0}-measure at least 1/2. Every omega_G^{z0}-null subset of the source wall carries zero z-face arrival mass.

## proof

The antiholomorphic ambient map j(z,w)=(conj(w),conj(z)) preserves the actual determinant zero set, because D#=-D. It fixes the real outer-wall germ pointwise. Therefore it sends the irreducible component C carrying that germ to itself. It induces an antiholomorphic involution tau of its normalization: on regular points use the unique inverse of nu, and at a singular point map each primitive branch disk to its reflected branch disk. This extends the regular-point map and its square is the identity. The outer-wall germ and its continuation are fixed by tau.

The holomorphic function overline(R composed with tau) equals R on the initial germ, because R there is the physical real logarithm. The identity theorem gives R(tau s)=overline(R(s)) throughout S. Thus eta composed with tau equals iota composed with eta. Choose a tau-invariant exhaustion. Lemma A.1 makes each mu_n invariant under iota, and weak limits preserve this identity. Reflection exchanges B_z and B_w. Lemma A.3 gives mu(B_z union B_w)=1, so inclusion-exclusion yields the mass identity in (A.12).

For domination, let b be a nonnegative continuous function on Gamma and let u_b be its bounded harmonic extension to G. Such an extension is obtained by inversion z -> rho/(z-a0), which maps G plus infinity to a bounded smooth Jordan domain; solve the ordinary continuous Dirichlet problem on that domain. It is continuous at infinity and on the whole compactified exterior, is unique by the maximum principle, and is nonnegative. Its value at z0 is, by definition, integral_Gamma b d omega_G^{z0}.

The function u_b composed with z is bounded harmonic on S. Moreover it is a continuous function of the compact reciprocal coordinate F on the closure of the inverted exterior, including F=0. Hence (A.4) and weak convergence give

    integral u_b(z) dmu = u_b(z0).

The contribution from B_z is integral b dnu_z; the contribution from its complement is nonnegative. Thus integral b dnu_z <= integral b d omega_G^{z0} for every nonnegative continuous b. Approximation by continuous functions, or the uniqueness/order part of Riesz representation, gives the Borel-measure domination in (A.12). No boundary regularity of S is involved.

Only domination by harmonic measure is claimed here. Smooth-wall absolute continuity with arclength is standard but is not needed for this theorem; no uninspected Poisson-kernel regularity result is used to upgrade the conclusion. QED.

# theorem A.5: a global coupled arrival relation for the same actual component

## statement

For the original strict nested equal-data configuration, every point s0 on M004's actual lifted outer-wall oval admits a probability measure on finite actual source-boundary arrivals with finite canonical logarithmic sheet. It satisfies the two full source equations (A.9), equivalently the branch-qualified mixed/corner identities where applicable; the reflection and marginal constraints (A.11)-(A.12); and the coupled moments

    integral [rho/(z-a0)]^m [rho/(w-conj(a0))]^n
             [1/(ell-2log rho+1)]^r dmu
      = [rho/(z0-a0)]^m [rho/(conj(z0)-conj(a0))]^n
             [1/(log|z0-a0|^2-2log rho+1)]^r           (A.13)

for every m,n,r in {0,1,2,...}. The plurisubharmonic Jensen inequality (A.8) also holds. At least half of the mass lies on each characteristic source face, and each source-wall marginal is dominated by the original exterior harmonic measure at z0.

This conclusion assumes no proper coordinate projection, global finite degree, finite topology, regular boundary end, punctured-end classification, or analyticity of the inner wall.

## proof

Apply Lemmas A.1-A.4 to the unchanged actual object defined by (A.1). The physical branch gives R(s0)=log|z0-a0|^2 and w(s0)=conj(z0). Formula (A.13) is (A.7) for monomials. All other assertions are exactly the preceding lemmas. QED.

## Scope, first unpaid implication, and what is new

The new information is a global source-boundary measure with coupled moments and two nontrivial face marginals for the *same* actual component. It rules out coordinate infinity and unbounded logarithmic sheet as carriers of any limiting harmonic-exhaustion mass, even if these remain exceptional topological escape sets. It links different finite arrivals by every moment (A.13), not merely by a local zero equation at an unspecified endpoint.

The measure need not be unique. No claim says every end is controlled, every source point is reached, corners have positive mass, a physical diagonal corner is forced, or a reflected arc pairing is a squared norm. Nor does the proof show the zero set H=0 has zero arrival mass. The finite-sheet conclusion did not require dividing by H.

The first unpaid implication is:

    the complete actual source-compatible boundary set cannot support
    a reflected probability measure satisfying (A.9), (A.12), (A.13).

This is a concrete measure-separation obligation; it has not been proved. The finite annulus stress test in ANNULUS_STRESS_002.md shows that the component/logarithm geometry alone cannot supply it.

## Dependencies and complete external-result statement

R002 bearing files, fully read with hashes/ranges in runtime/A/READ_LEDGER.jsonl:
M_GLOBAL_LOG_LIFT_004.md; I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md;
L/FIRST_REPORT.md; L/ISOLATED_END_ADDENDUM.md;
M_DIAGONAL_CORNER_BARRIER_008.md; N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md.

The only external measure-representation result imported is:

**Compact-metric Riesz theorem.** If X is a compact metric space and T:C(X,C)->C is complex linear and takes nonnegative real values on nonnegative real continuous functions, then there exists a unique finite positive Borel measure m on X such that T(f)=integral_X f dm for all f in C(X,C). In particular m(X)=T(1). Source: V. S. Sunder, *The Riesz representation theorem*, dated September 12, 2007, paper_id=Sunder-Riesz-2007, theorem_id=2.1, arXiv_id=not applicable, https://www.imsc.res.in/~sunder/rrt.pdf. The full compact-metric section, all preparation lemmas and the complete proof including uniqueness were downloaded, extracted, and read at lines 1-260. Here X is either a compact smooth exhaustion boundary or the compact polydisk K; positivity and normalization are proved explicitly.

Armin Rainer's *Riemann Surfaces*, Section 22, was read at extracted lines 4684-4785. Its Theorem 22.7 omits the full Perron proof, so it is not used as an unexamined black box. The specialized Perron proof and smooth-barrier applicability are supplied in Lemma A.1. Only the elementary Poisson kernel, maximum principle, and monotone harmonic convergence enter that proof.

Native theorem queries search_001, search_002, search_003 were run for key claims. No retrieved research theorem is imported. The first query's exact returned object was saved in the next tool call after a serialization-helper failure; this persistence timing gap is recorded in runtime/A/tool_returns.jsonl. It was not replayed or relabeled.

## Reproducibility

Follow (A.2), verify all three functions are bounded and nonzero, integrate their negative logarithms on compact exhaustion boundaries, and pass to a weak limit. Apply normalization properness only to a compact subset of Omega. Pass the two exact source equations through one-sided finite traces. Derive reflection from the actual germ, then test arbitrary nonnegative exterior harmonic extensions to obtain (A.12). No numerical computation, fitted density, added illumination, or deleted resonant mode is used.

Terminal verdict: CHECKPOINT

