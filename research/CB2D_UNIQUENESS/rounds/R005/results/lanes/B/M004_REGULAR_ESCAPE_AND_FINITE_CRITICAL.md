# R005 B M004: regular high-sheet escape and a finite critical arrival set

Status: AUTHOR_RESEARCH. This is a reconstruction of supervisor MATH_002 and the first two steps of MATH_003, not a nonauthor audit or a proof of C by itself. It uses the same actual S, R and angular arrivals throughout.

## Hypotheses and precise dependencies

Retain the original legal source, both original phases, source-separated product `Omega=G x G*`, actual determinant component C, connected normalization `nu:S->C`, and canonical holomorphic logarithm R of R002 `M_GLOBAL_LOG_LIFT_004.md`. In particular, nu is proper over compact subsets of Omega and H is not identically zero on C. No coordinate projection is assumed proper.

Use the actual angular arrival measure from R003 `M_ANGULAR_ARRIVALS_001.md`. The exact frozen R003 `M_CORNER_ORIENTATION_005_v2.md` supplies one fixed full-measure good-corner set: its fixed global detector F has nonzero F_z,F_w at those corners, the local actual branch has a C2 implicit graph, and its compatible ratio is strictly negative. The complete bodies of `M_MIXED_COLLAR_004.md` and `M_GENERIC_SOURCE_ARRIVALS_003.md` were also read. The latter's only needed input here is the source-point nonatomicity used in the frozen corner proof, not its separate boundary-phase theorem.

The full actual reference fields have C2 one-sided source traces on a product tubular chart. This is the complete source regularity reconstructed in R004 `LOCAL_SOURCE_CHART_003.md`, using R002 N2b's exact source jumps. No regular source remainder is removed. The relevant full bodies have been read, including the exact C2 choice in the frozen corner theorem. Supervisor notices are a proposed proof source, not authority for the following lemmas.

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

## Exact scope and first remaining arrow

The two lemmas and localization do not by themselves exclude a critical tail concentrated near E. The first remaining arrow here is the weighted actual-measure contradiction that prevents a finite base set with nonzero product coordinate from carrying the strictly positive harmonic defect. The parent is separately reconstructing that step. M, N2, X2 and the full target are not promoted by this artifact.

## Reproduction

Fix one actual reference log and one C2 extension; apply the real implicit theorem with epsilon as a parameter; match its derivative to the actual good-corner graph; check the signed-normal derivative and the common positive-height rectangle; continue both original phases only on the connected actual epigraph; then apply normalization properness. For discreteness, check the multiplicity term, the characteristic cross-axis recurrence and the finite local normalized branches. No numerical evidence, proper coordinate projection, analytic source wall, omitted original source term or nonauthor certificate is used.
