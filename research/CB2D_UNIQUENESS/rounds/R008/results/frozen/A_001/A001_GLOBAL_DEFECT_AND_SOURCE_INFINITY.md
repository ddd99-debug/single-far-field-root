# R008 A001: complete-source logarithmic defect escapes every finite base compact

RH_MODE = RETHLAS_ONLY. New author derivation; no nonauthor or whole-problem verification is claimed.
All hypotheses, original quantities, history limits, and operational restrictions are as in A001_ORIGINAL_DISK_COMPARISON.md.

## 1. Statement and novelty boundary

Use the SAME actual inner-source normalization S, canonical R, physical base s0, and ORIGINAL disk angular probability mu. Put

    A=R-2 log rho, a=A(s0)>0,
    A_b=x+iy, xi=exp(-A_b)=rho^2/[(z_b-a0)(w_b-bar a0)],
    f_t(y)=t y^2/(t^2+y^2),
    D=a-int x dmu.

Here 0<rho<dist(a0,Gamma_-). There is delta>0 with Re A>=delta. The actual sheet is

    N=(R_b-Log[(z_b-a0)(w_b-bar a0)])/(2pi i).

N is fixed by R; no new integer is chosen. R003 gives finite angular z_b,w_b,R_b almost everywhere and the full two source equations. The proof below gives the following conditional actual-source restrictions:

    int f_t(y) xi^m dmu -> 0,  every integer m>=1,          (1.1)

without assuming bounded x, bounded opposite coordinates, or corner-only mass; and, for every finite B,

    int_{max(|z_b|,|w_b|)<=B} f_t(y)dmu -> 0.              (1.2)

Moreover int f_t dmu -> D, so

    int_{max(|z_b|,|w_b|)>B} f_t(y)dmu -> D.               (1.3)

The same limit D holds if the domain in (1.3) is also restricted to |N|>L for any fixed finite L. For B containing the compact source wall, these are mixed ends with the other coordinate far away.

This is a statement about the positive weighted measures f_t mu. It DOES NOT put ordinary mu mass at infinity, and DOES NOT imply D=0. Every ordinary arrival remains finite almost everywhere.

Old/new separation: R005 C already proves its corner-only contradiction through finite critical source bases and vanishing weighted moments when x is bounded. R005 B/M006 already proves local sheet boundedness at finite mixed bases. Their mathematical arguments are read and reconstructed below; their labels are not promoted. The new parts are the unbounded-x estimate in section 3 and the compactification/moment combination in section 6, followed by the actual source-end height restriction in section 7. This is not a new proof of complete M.

## 2. Scalar defect on the unchanged disk

The exact source/arrival inputs are the full R002 source and logarithmic lift, R003 angular arrivals, fixed detector/corner orientation, R003 frozen M_HARMONIC_DEFECT_006, the exact R005 C_CORNER_EXCLUSION_CANDIDATE_004_v2, and R005 B/M006_MIXED_HIGH_SHEET_COMPACTNESS. All these bodies were read in full. The C candidate has SHA256 b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb. Its old root adjudication is used only to preserve historical scope; this note is not covered by either old C report.

For t>0, tA/(t+A) is bounded holomorphic on the disk. Its mean is ta/(t+a). Positive-harmonic Fatou gives int x dmu<=a, so x is integrable and D>=0. Taking real parts,

    ta/(t+a)
       =int t x(t+x)/[(t+x)^2+y^2] dmu
        +int t y^2/[(t+x)^2+y^2] dmu.                     (2.1)

The first integrand is bounded by x and tends to x. The difference between f_t(y) and the second integrand is nonnegative, tends pointwise to zero, and is at most x/2. Indeed its maximum over y^2 follows from

    sup_{v>=0} v/[(t^2+v)((t+x)^2+v)]=1/(2t+x)^2.

Dominated convergence proves

    int f_t(y)dmu -> D.                                  (2.2)

Let h_G be the bounded harmonic extension of log|z-a0| from the original wall, including its finite value at infinity, and set

    g(z)=log|z-a0|-h_G(z).

The elementary bounded Dirichlet construction and maximum principle give g>0 in G, g=0 on Gamma_-, and g(z)->infinity as |z|->infinity. The bounded means of h_G(z),h_G(bar w) on the ORIGINAL disk yield

    D=2g(z0)-int [g(z_b)+g(bar w_b)] dmu.                  (2.3)

At a mixed end exactly one summand is zero; at a corner both are zero. This formula does not assert positivity of D in the mixed case. It retains the logarithmic loss rather than equating a positive harmonic mean to its boundary integral without proof.

## 3. New unbounded-x weighted moment calculation

Fix m>=1. Define on Re z>=delta

    Q_t(z)=t z^2/(z^2-t^2),
    G_(t,m)(z)=Q_t(z)(exp(-m z)-exp(-m t)).                (3.1)

The pole +t is removed by the exponential difference; -t lies outside the half-plane. For each fixed t,m, G is bounded there: outside a large disk Q_t is bounded and the exponentials are bounded, while on the remaining compact half-plane portion the removed function is continuous. Therefore the original disk mean is legitimate:

    int G_(t,m)(A_b)dmu=G_(t,m)(a) ->0.                  (3.2)

We prove

    int |G_(t,m)(x+iy)-f_t(y) exp[-m(x+iy)]|dmu ->0.     (3.3)

This is the needed extension beyond the old compact corner torus.

### Region I: delta<=x<t/2

For 0<=s<=x<t/2,

    Q_t'(s+iy)=-2t^3(s+iy)/[((s+iy)^2-t^2)^2],
    |Q_t'(s+iy)|<=16.

The bound follows from |(s+iy-t)(s+iy+t)|>=t^2/4+y^2 and rescaling y/t. Since Q_t(iy)=f_t(y),

    |Q_t(x+iy)-f_t(y)|<=16x,
    |Q_t(x+iy)|<=t+16x.

Consequently the integrand in (3.3) is at most

    16x exp(-mx)+exp(-mt)(t+16x) <= C_m+32x.             (3.4)

For fixed finite x,y it tends to zero. The majorant is integrable by section 2.

### Region II: x>=t/2, t>=1

If |z-t|>=t/4, then |z+t|>=3t/2 and

    |Q_t(z)|<=t[1+t^2/(|z-t||z+t|)]<4t.

Thus |G_(t,m)(z)|<=8t exp(-mt/2).

If |z-t|<t/4, the entire segment from t to z has real part >=3t/4. The divided difference obeys

    |(exp(-mz)-exp(-mt))/(z-t)|<=m exp(-3mt/4).

Also |z|<=5t/4 and |z+t|>=7t/4. Hence

    |G_(t,m)(z)|<m t^2 exp(-3mt/4).

The other term satisfies |f_t(y)exp(-mz)|<=t exp(-mt/2). Their sum is bounded, uniformly in t>=1 and Region II, by a finite constant depending only on m. The indicator of Region II tends pointwise to zero because x is finite almost everywhere. Dominated convergence applies here too.

Combining the two regions proves (3.3). Equations (3.2)-(3.3) prove (1.1). In particular the cancellation of the moving +t pole has been paid before any averaging; no bound on x or integrability of |N| has been silently inserted.

## 4. Reconstruct the finite source critical set

Write kappa=k^2/4. The full actual entire transforms satisfy

    H_zw=-kappa H, H#_zw=-kappa H#,
    H#(z,w)=overline(H(bar w,bar z)), H not identically zero.

Nonzero H comes from the actual far-field source pairing, fully read in R001 MONODROMY_SOURCE_PAIRING_001, and is also reconstructed in the R002 lift proof. Define

    Zcrit={H=H#=0, H_z H_w=0}.                            (4.1)

This closed entire analytic set is locally discrete. Here is the bearing proof, including multiplicity. If an irreducible curve B were contained in it, at a generic smooth point write H=chi^r h with h!=0 and reduced chi. For r=1, H_z H_w=0 gives chi_z chi_w=0 on B. For r>=2 the lowest-order term in H_zw=-kappa H gives r(r-1)h chi_z chi_w=0 there. On the irreducible branch one derivative vanishes identically, so B is locally a horizontal or vertical characteristic line. Both entire H and H# then vanish on that complete line by one-variable identity. Reflection makes H vanish also on the transverse conjugate line. At their crossing, its Taylor coefficients satisfy

    (r+1)(s+1)c_(r+1,s+1)=-kappa c_rs,

and both axis traces are zero. Every coefficient is zero, contradicting H!=0.

There cannot be accumulating isolated points either: the finite normalization branch disks for H=0 pull back H# and H_z H_w to holomorphic one-variable functions; an accumulating common-zero sequence makes one entire branch a common zero. The finite branch construction is explicitly in the read R005 C appendix. Thus Zcrit is locally discrete and

    Ecrit=Zcrit intersect (Gamma_- x Gamma_-*)             (4.2)

is finite. No assumption of discrete common zeros of H,H# alone is made; those may have curve components.

## 5. Full-source sheet bounds at finite bases

### 5.1 Finite mixed bases

We reconstruct the previously author-level R005 B/M006 argument rather than importing a status. Suppose actual interior S points have bases tending to (b,c) in Gamma_- x G* with |R|->infinity. Choose one fixed local logarithm L0 of (z-a0)(w-bar a0), and full reference fields

    u0=V-H L0/(4pi), v0=V#-H# L0/(4pi).

Their one-sided C2 bounds are supplied by the complete logarithmic source integrals, with both E and E^c retained; see the fully read N2b and R004 LOCAL_SOURCE_CHART_003. The actual integer n=(R-L0)/(2pi i) tends in modulus to infinity. The exact equations are u0-inH/2=0 and v0-inH#/2=0, so H=H#=0 at the limit.

If H_w(b,c)!=0, take one fixed C2 real extension of u0 and apply the parameter implicit theorem to H+2i epsilon u0_ext=0, epsilon=1/n. Its graphs w=phi_n(z) converge in C1 on one full z disk. Since c stays inside G*, all these graphs have the same genuine z-fluid half-cap, and their images stay a fixed distance from the other source wall. On that true fluid cap the graphs are holomorphic. An open actual S patch fixes the same component and actual n; the second phase vanishes everywhere on the connected cap by the identity theorem. At one fixed interior z_* all graph points lie in one compact subset of G x G*. Normalization properness and holomorphic R bound R there, contradicting R=L0+2pi i n.

Thus a mixed accumulation would require H_w=0 and lie in the discrete set {H=H#=0,H_w=0} subset Zcrit. Surround such a point by a small ball whose closure stays away from the w-source wall and whose sphere contains none of this discrete set. Connect each actual S point inside to a fixed anchor outside the ball and use its first base exit. Before exit its integer n is constant. A subsequence of exit bases converges on the sphere. An interior limit contradicts properness; a z-source limit has H_w!=0 and contradicts the preceding argument. Hence R is locally bounded over every finite mixed base. The reflected proof covers G x Gamma_-*.

This proof keeps actual paths and their entire integer histories; it does not assert properness of a coordinate projection. It applies before averaging, and angular arrivals inherit the local bounds from their original tails.

### 5.2 Finite corners

For good angular corner arrivals the exact R003 C2 theorem gives the negative tangent ratio. The read R005 C Lemma 1 proves that a sequence of such corners with |N|->infinity can accumulate only in Ecrit. Its mechanism is as follows. If H_z H_w!=0 at a proposed limit, the same fixed-extension parameter graphs have a limiting nonzero negative source tangent ratio. Their two genuine exterior inequalities become one connected epigraph

    r>max(0,h_n(s)),

with h_n converging in C1 and with a uniform positive transverse derivative for the second signed distance. A common interior strip lies in all those graphs. Both phases continue from the arriving patch on that connected true-fluid strip, with the same normalization and integer. A fixed strip point lies over a compact ambient-fluid set and contradicts unbounded R by properness. This is exactly why the negative orientation is retained; no continuation through material is used in this corner argument.

The angular exceptional set in the corner theorem is one fixed mu-null set, hence is also null for every f_t mu. Uniform bounds away from Ecrit follow by compactness and a contradicting sequence. No assertion of corner nullity is inferred.

## 6. New combination: all weighted loss is at coordinate infinity

Compactify the finite arrival bases with

    f=rho/(z_b-a0), g_*=rho/(w_b-bar a0).

They lie in a fixed compact product K of the closures of the inverted exterior domains. Set Iinf={f g_*=0}; this represents coordinate infinity. Let lambda_t be the pushforward of the positive measure f_t(y)dmu to K. By (2.2), its masses tend to D and are uniformly bounded for t sufficiently large. Every sequence t_j->infinity therefore has a weakly convergent subsequence; this elementary compact-measure fact is obtained by diagonal convergence on a countable dense family of continuous tests.

Let lambda be such a limit. Outside Iinf, bases remain finite. Section 5.1 bounds actual R locally at any finite mixed base. Section 5.2 bounds the actual good-corner integers locally outside Ecrit. In each such neighborhood |y| is bounded and f_t(y)<=C/t, so its weighted mass tends to zero. Thus

    support(lambda) subset Iinf union Ecrit',              (6.1)

where Ecrit' is the finite reciprocal-coordinate image of Ecrit. No assumption that the unweighted mu is tight uniformly in these growing weights is made.

The continuous function xi=f g_* is zero on Iinf and nonzero on Ecrit'. By (1.1),

    int xi^m d lambda=0 for all m>=1.                     (6.2)

List the distinct nonzero values c_1,...,c_l of xi on Ecrit'. For each j, the polynomial

    L_j(X)=(X/c_j) product_{k!=j}(X-c_k)/(c_j-c_k)

has zero constant term, is one at c_j, and is zero at all other c_k and at zero. On the support (6.1), it is therefore exactly the indicator of the group with xi=c_j. Equation (6.2) forces the positive lambda mass of that group to be zero. If Ecrit' is empty, this step is unnecessary. Hence

    support(lambda) subset Iinf, lambda(K)=D.             (6.3)

For a fixed finite B, the set max(|z_b|,|w_b|)<=B has reciprocal closure separated from Iinf. A continuous nonnegative cutoff equal to one there and zero near Iinf has integral tending to zero along every weakly convergent subsequence, by (6.3). If (1.2) failed, a subsequence with positive mass and then a weak limit would contradict this fact. This proves (1.2) for the whole parameter limit, and (1.3) follows from (2.2).

Finally |N|<=L implies |y|<=2pi L+pi, so its total weighted mass is O(1/t). This proves the asserted simultaneous high-sheet/high-coordinate version of (1.3).

## 7. New conditional source-end restriction and a sharp scope test

If the original arrival bases are essentially bounded, (1.2) gives D=0. Formula (2.3) becomes

    int_Mixed g(other coordinate) dmu=2g(z0).              (7.1)

Here the other coordinate is z_b on a w-source-only end and bar w_b on a z-source-only end; there is no second contribution at a corner. If M_mu=mu(Mixed) and the opposite-coordinate Green height is essentially bounded by L, its proper growth at infinity implies bounded arrival coordinates, and therefore

    M_mu L >= 2g(z0)>0.                                  (7.2)

Thus such a hypothetical pair must satisfy L>=2g(z0)/M_mu. Without any boundedness assumption,

    ess sup_Mixed g(other coordinate) >= 2g(z0),           (7.3)

because an infinite supremum satisfies it, and a finite one reduces to (7.2). This is a restriction on actual global source ends, not a theorem that all mixed ends are absent. For the Delta_det !=0 subclass alone, (7.2) applies only if it carries all mixed mass, or after explicitly retaining the other subclasses' contributions in (7.1).

Scope test: for the purely geometric annulus model zw=R0^2 with inner radius a0_radius<R0, restricted to a0_radius<|z|<R0^2/a0_radius, every end is mixed and its opposite-coordinate Green height is 2 log(R0/a0_radius). A physical middle-oval base has g(z0)=log(R0/a0_radius). This gives equality in (7.2). It is NOT an original-source/equal-data example. It shows only that this height inequality alone is compatible with the standard geometric domain obstruction; it cannot be advertised as uniqueness.

## 8. Executed failure and the remaining arrow

The additional attempted closure was

    finite actual z_b,w_b,R_b almost everywhere
       plus (1.2) ==> D=0.                               (FAIL-2)

It is unsupported. The exact remaining term is (1.3): the positive weighted mass may escape to coordinate infinity although the original unweighted measure has no atom there. An adequate NEW estimate would be, for example,

    lim_{B->infinity} limsup_{t->infinity}
       int_{max(|z_b|,|w_b|)>B} f_t(y)dmu=0.              (8.1)

No such estimate is proved. Ordinary tail bounds for mu alone, pointwise finite layers, and local Delta_det continuation do not justify (8.1). Even D=0 would only give (7.1), not zero mixed mass, as the scope test shows.

This does not assert that the actual source can realize the surviving infinity loss. It identifies its necessary location and the failed inference precisely. All returns, cut integers, corners, singular contacts, and infinity limits were retained by the original S/R/mu formulation; no graph extension was used to replace that measure.

M, general N2, X2, and the original theorem remain unproved. The single selected open arrow is still the original two-wall source exclusion of actual regular Delta_det !=0 collars/arrivals. The infinity estimate (8.1) is a possible additional input, not an asserted sufficient proof of M.

Reproduction: verify (3.4) and the moving-pole Region II estimate, reconstruct the full-source local sheet bounds, then apply the finite interpolation polynomials on the reciprocal compactification. All claims are analytic; no numerical certificate, service verification, or new review is asserted.
