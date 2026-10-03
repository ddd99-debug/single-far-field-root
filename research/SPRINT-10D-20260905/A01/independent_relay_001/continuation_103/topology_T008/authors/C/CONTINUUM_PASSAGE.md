# Actual local connected zero-control set

AUTHOR_RESEARCH. Grade: OLD_LOCAL_COROLLARY. This is not a new covered interval, a nonlinear fold classification, or an original-plane result. No verifier or nonauthor acceptance is claimed.

## Statement and hypotheses

Retain the COMPLETE C095 local section with its exact seed, cylinder
L=[2/25,9/100] x (R/2pi Z), fixed v=1/10, original normalized p=exp(ix3), complete infinite inverse, corrected analytic estimates, and directed finite certificate. Let S(g,lambda) be precisely its selected continuous map, not an arbitrary nearby state. Write c_sec(t,lambda) for its two real added control coefficients at g=(1-t)q0(lambda)+t p.

There exists T>0 within that same established local-input domain such that the exact selected zero-control set, after physical barycenter centering, contains a compact connected subset K_phys whose t projection is [0,T]. Its positive-t states have c1=c2=0 exactly, strictly separated nested analytic ball-like materials, and the actual full outgoing field. The t=0 slice of this subset lies over seed parameters satisfying C(u)(cos chi,sin chi)^T=0. All angular degrees of the axisymmetric state and field are retained.

No differentiability, rectifiability, continuous graph lambda(t), monotonic parameterization, simple root, or finite angular support is asserted. In particular a connected set is not asserted to be path connected. No particular previously chosen root is guaranteed to belong to this spanning subset.

## Exact physical inputs and boundary computation

C095 an:iteration and an:loop-proof give, uniformly on L,

    c_sec(t,lambda)=t F0(lambda)+R(t,lambda),
    F0(lambda)=C(u)(cos chi,sin chi)^T, |R(t,lambda)|<=K t^2.

The coefficient map is continuous for real parameters. This proof uses only that stated regularity. Choose K>=1 and an old t_loc>0 on which this bound and the full section hold. The entire input is controlled because

    ||g-q0||_L <= t B_L,
    B_L=sup_lambda ||p-q0(lambda)||_L < infinity.

In fact the complete plane coefficients give ||p||_L=sum_(l>=0) L^l/(2l-1)!!, whose successive ratio is L/(2l+1); the monopole and degree-three auxiliary terms are finite. No finite-mode plane substitutes for this sum.

The exact historical compatibility payload, after its complete residual and infinite-tail error enlargement, gives det C(.08)>53365 and det C(.09)<-41181. Its entry intervals imply

    ||C(.08)||_F^2 < 241^2+263^2+873^2+731^2 = 1423740 <1200^2,
    ||C(.09)||_F^2 < 203^2+318^2+407^2+843^2 = 1018631 <1010^2.

For a real 2x2 matrix, sigma_min=|det C|/sigma_max >= |det C|/||C||_F. Thus |F0|>40 on BOTH boundary circles. This is a deliberately coarse OLD-certificate consequence, not a new certificate. The supporting source and exact payload were read; no certificate replay is performed.

Choose any

    0<T<min(t_loc, rho0/(2 B_L), 20/K, 1/2),

also satisfying the old uniform geometry smallness choice. This is a qualitative number: rho0, t_loc, K and the geometry smallness constants were not numerically certified in the staged proof. It is not a claimed enlargement or explicit numerical radius.

Define

    F(t,lambda)=c_sec(t,lambda)/t (t>0), F(0,lambda)=F0(lambda).

The estimate |F-F0|<=Kt proves JOINT continuity at the initial slice. On the lateral boundary |F|>=20. The straight homotopy from F(t,.) to F0 avoids zero there. Identify L with a closed planar annulus via an increasing positive radial coordinate u and angle chi. With orientation du wedge dchi, its total boundary winding is

    winding at u=.09 minus winding at u=.08 = -1-(+1)=-2.

Consequently deg(F(t,.),int L,0)=-2 for every t in [0,T]. The physical fields behind this finite map have already been solved in their full spaces by the stated section; F is not a truncated physical residual.

## Compact separation lemma, with proof

Let Z be a compact metric space and E0,E1 disjoint closed subsets. If no connected component of Z meets both, Z splits into disjoint compact relatively open subsets Z0,Z1 with Ei contained in Zi.

To prove it, for x in Z let C_n(x) be its component under finite chains whose successive distances are <1/n. Each C_n is relatively open and closed: a sufficiently small ball about any point stays in its chain class, as does one about every point of its complement. These are nested compact sets. Their intersection C(x) is connected. Otherwise write that intersection as two nonempty separated compact sets, choose disjoint neighborhoods with positive separation, and use compactness/nesting to put some C_n wholly in their union. For large n a 1/n-chain cannot cross the separation, a contradiction. Thus C(x) is exactly the ordinary connected component of x, since every connected subset containing x lies in every clopen C_n.

For x in E0 the component C(x) misses E1. Compactness and nesting give some C_n(x) missing E1. These clopen sets cover E0; a finite subcover gives their clopen union Z0, disjoint from E1. Set Z1=Z minus Z0. This proves the lemma without any local path connectivity assumption.

## Apply separation to the actual coefficient zeros

Let

    Z={(t,lambda) in [0,T] x L : F(t,lambda)=0}.

It is compact, misses the lateral boundary, and both end slices are nonempty by the nonzero degree. Suppose no component joins those slices. Apply the lemma to obtain Z=Z0 disjoint-union Z1 with all initial zeros in Z0 and all terminal zeros in Z1. Choose a relatively open neighborhood O of Z0 in the slab whose closure avoids Z1 and the lateral boundary and whose relative boundary misses Z. This is possible because the disjoint compact sets have positive distance.

Set O_t={lambda:(t,lambda) in O}. The integer

    d(t)=deg(F(t,.),O_t,0)

is locally constant, including when O_t is empty. Here is the needed varying-domain argument. At a fixed t0, the zeros in O_t0 form a compact set in its interior. Enclose them in a fixed finite union V of small balls with closure in O_t for all t near t0. Compactness and the absence of zeros on the relative boundary of O imply, after shrinking that t interval, that every zero in O_t belongs to V. Otherwise a converging sequence supplies a zero either outside V at t0 or on that relative boundary. Excision and fixed-domain homotopy invariance give d(t)=deg(F(t,.),V,0), constant near t0. If the zero set is empty, the same compactness argument gives degree zero nearby.

Thus d is constant on [0,T]. At zero, excision yields d(0)=-2 because O_0 contains all initial zeros. At T, O_T contains no zero and d(T)=0. Contradiction. A connected component K of Z therefore meets both slices. It is compact, and the continuous image t(K) is a connected compact subset of [0,T] containing both ends, hence equals [0,T]. This argument does not divide by any core minor.

## Lift to complete centered physical states

For (t,lambda) in K, use the ACTUAL selected A,B,w and U=(1-t)q0+t p+w. At t>0, F=0 means c_sec=0, hence the task coordinates c_j=c_sec,j/(1-t) are exactly zero. At t=0 the selected section is the explicit seed and also has zero controls.

Let z=|A|^(-1) integral_A x3 dx and set

    A^c=A-z e3, B^c=B-z e3,
    U^c(x)=exp(-iz)U(x+z e3), w^c(x)=exp(-iz)w(x+z e3).

The actual barycenter of A^c is zero. The incident becomes EXACTLY (1-t)q_z+t p, because exp(-iz)p(x+z e3)=p(x). Translation preserves the full outgoing condition, both entire zero traces, separation and topology. Boundary B^c remains in A^c's actual fluid; no evaluation inside a solid occurs. The same w^c restricts to B^c's exterior.

Barycenter, translations and the chosen section are continuous in the smaller analytic geometry norms and the exterior Cauchy norms guaranteed by C095. Include t,lambda,z as part of the state. The continuous image K_phys is compact and connected and still projects onto [0,T]. It is a SUBSET of the full physical zero set; no assertion identifies it with every zero in a neighborhood.

## Full-tail and geometry budget

The existing construction uses delta_n=delta0*2^(-n-1), H_(n+1)=H_n-8delta_n and

    e_n <= A_*^(-1) 2^(-40n)(A_* e0)^(2^n), e0<=C B_L t,
    ||Phi_(n+1)-Phi_n||_(12,H_(n+1)) <=C delta_n^(-15)e_n.

Thus each point of K_phys uses the same positive H_infinity=H0-8delta0 and the same summable all-mode correction budget, with total map/modulus change O(t). This is a per-state uniform budget. It does NOT establish finite total variation or length when moving through K_phys. No repeated width loss along an unproved curve is being summed or hidden.

For an uncentered inner radial graph r=a+rho, ||rho||_infinity<=delta<a/4, the exact volume formulas give

    z=(3/4) [integral_S2 (a+rho)^4 mu dOmega] /
                  [integral_S2 (a+rho)^3 dOmega],
    |z| <=3 [(a+delta)/(a-delta)]^3 delta <=(125/9)delta.

The constant a^4 term integrates to zero and the mean value theorem bounds the remaining numerator by 4(a+delta)^3 delta. This is the actual geometric center, including all angular modes and area/volume weights, not its seed degree-one surrogate. With the old map-to-radial-chart bound, delta=O(t), hence z=O(t) uniformly on K_phys.

For both real radial graphs within delta of their seed radii, A is contained in the ball a+delta and B contains the ball b-delta; their separation is at least b-a-2delta>0. Translation preserves that bound. The source parameters remain in the old compact cylinder and the real source center is O(t). A fixed smaller analytic width controls all real spatial derivatives and full angular tails. The outgoing fields and their complete Cauchy data on an enclosing sphere remain uniformly bounded and continuous by the full forward proof.

## Fold, rank and endpoint limitations

This result is a definite full-state SET passage on the old slab. Rank drops and all-minor zeros do not invalidate its proof. It does not prove passage through a specified degenerate point, nor show that an encountered fold is a minimum rather than a maximum. A local maximum branch can turn back while the spanning connected set reaches the other slice elsewhere.

Centering leaves t unchanged. Reversing or smoothly reparameterizing a regular physical curve multiplies its nonzero second derivative of t at a stationary point by a positive square. Centering therefore cannot convert a physical maximum into progress toward t=1. The actual complete Hessian sign, including tail/normal/source/area/pullback/modulus terms, remains uncomputed at any reached nontrivial fold.

There is no new state outside old coverage. The first unsupported arrow is extending the attained zero-set region beyond that coverage while retaining the complete nonlinear tail, a lateral degree margin, and positive geometry/width margins. The local number -2 supplies no evidence for those new boundaries. Original-plane CB and SC remain unresolved.

## Dependencies and reproducibility

Reproduce the physical premises from the full staged C095 central.tex; infinite_inverse.tex (all rows, backwards tail, Hilbert completion); analytic_foundations.tex (all forward/real/conformal/iteration bounds); ERRATUM_1364.md; certificate.tex; and the literal seed/radial source plus exact recorded CERT.json/radial_replay.json. Source hashes are recorded in SOURCE_EXPOSURE.json. The only arithmetic added here is the small exact boundary-norm widening in exact_checks.py; it does not replay the certificate.

The topology argument above is proved explicitly using compactness and the standard excision/homotopy/normalization properties of finite-dimensional Brouwer degree. Background source: Bandyopadhyay, Chhetri, Delgado, Mavinga and Pardo, paper_id=arXiv:2105.11890, arXiv id=2105.11890, Proposition 3.4. Its complete stated result: for a compact continuous T:[a,b] x closure(U)->X, X Banach and U bounded open, with no boundary fixed points and nonzero deg(I-T(t,.),U,0) for all t, the fixed-point set has a connected component meeting both endpoint slices. In our finite-dimensional annulus, T(t,x)=x-F(t,x); compactness follows from the compact closure. This paper cites its proposition rather than proving it, so no hidden proof is attributed to it: the full finite-dimensional separation proof needed here is supplied above. The paper's elliptic PDE, positivity and boundary nonlinearity results are NOT imported. Mawhin, paper_id=TMNA_9_1997_179_200, Theorem 1 and its explicit removal of the finite-initial-zero hypothesis on p.181, give the same background context; again the argument used here is written out. Both full downloaded papers and extracted texts are LOCAL_ONLY. The failed Smets download returned an anti-bot HTML page and is not a mathematical source.
