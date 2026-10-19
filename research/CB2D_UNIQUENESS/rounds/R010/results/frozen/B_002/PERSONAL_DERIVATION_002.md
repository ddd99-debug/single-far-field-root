# R010 B stage two — physical germ gluing and the remaining continuation defect

RH_MODE=RETHLAS_ONLY; UNIQUENESS_ONLY; same author B session and problem `cb2d/CB2D-R001-20261016`. Activation `CB2D-R010-20261019T074408Z-a723e674`, T0 `2026-10-19T07:44:08Z`, HARD_END `2026-10-19T13:44:08Z`, unchanged. Requested gpt-6-astra/ultra; backend weights UNKNOWN. Author calculations only, not independent review.

The frozen 001 derivation SHA256 was checked against `00fdba5693c7c0696cc2f42f0abdfdd2e9a3fec8591136a4cbaa8acd36a9fef3` and matches. No 001 artifact is changed. The full-source product, reversal involution, radiation matrix and hidden cross pairing from 001 are not recomputed. The additional source-phase identity is old: the supplied dedup note and the complete carrying R009 B001 section 3, including its second-order computation, were read. Neither is claimed as a new original-source estimate here. The coordinator's projective-jet note was read as a local diagnostic, not accepted as a proof of continuation.

## 1. Actual local domain and the germ which really glues

Fix one exposed transverse vertex x0=0. Choose a sufficiently small ball B_R containing no other intersection of the two original smooth walls. This is a local consequence of transversality, not a finiteness assertion about all hidden intersections. Locally the common fluid G_1 intersect G_2 is one sector belonging to E. Its tangent angle is alpha in (0,pi). The open union

    O_R=(G_1 union G_2) intersect B_R

is the exterior of the local material-intersection wedge. Its fluid tangent opening is omega=2pi-alpha>pi. Define V=U_1 on G_1 intersect B_R and V=U_2 on G_2 intersect B_R. They agree on the overlap because that overlap is in E. Hence V is a well-defined analytic Helmholtz solution on O_R.

Each U_j is smooth up to its own original wall, and all derivatives agree on E and have common limits at 0. Thus V has one common smooth jet at 0, with uniform finite-order Taylor remainders on O_R. This is a statement about the actual fields on their own sides. It does not define a homogeneous field in the missing material-intersection sector.

The boundary of O_R inside B_R has two nonexposed original half-arcs. On each, V=0 and its material-to-fluid normal derivative is the corresponding actual q_j. In the angle convention of 001 these are the rays pi and alpha+pi, with all their actual curvature and higher terms retained. Their density vanishes to at least order m-1, where m>=2 is the common lowest complex field order. No higher projective differentiability is imposed on a perimeter obtained by joining different original walls.

## 2. A complete local source formula, including the regular remainder

Let Z_0 be V on O_R and zero in the local intersection of the two materials. This is a mathematical H1 extension in B_R; it is not a physical homogeneous field in the material. Zero trace, the Lipschitz sector geometry and bounded gradients justify

    L Z_0=lambda_cap,loc,
    lambda_cap,loc=q_1 ds on the first hidden half-arc
                   +q_2 ds on the second hidden half-arc,       (2.1)

where L=Delta+k^2 and each source normal points from the intersection material to O_R. There is no point source at 0. Choose a real smooth cutoff chi supported in B_R and equal to one in B_(2r), with 0<2r<R. Extend chi Z_0 by zero outside B_R. Then

    L(chi Z_0)=chi lambda_cap,loc+f_chi,
    f_chi=2 grad chi·grad Z_0+(Delta chi)Z_0.                    (2.2)

All terms in f_chi are supported away from B_(2r). With the original full Phi_k=(i/4)H_0^(1), L Phi_k=-delta, outgoing uniqueness for the compact extension gives

    V(x)=A_chi(x)-integral chi(y) Phi_k(x,y) d lambda_cap,loc(y),
    A_chi(x)=-integral Phi_k(x,y) f_chi(y)dy,  x in O_R intersect B_r. (2.3)

The same real-sheet right side equals zero inside the local material intersection. That zero is the zero extension, not analytic continuation of V across a nonzero conormal source.

The term A_chi is a genuinely analytic regular remainder near 0 and cannot be discarded. It contains the actual field in the cutoff annulus, hence the original p and all its original scattering-source contributions. For z=x1+i x2 and w=x1-i x2 treated as independent complex variables, write zeta=y1+i y2 and eta=bar zeta. For source points in the annulus, |zeta|>=2r. On |z|,|w|<r, a consistent logarithm of

    t=(z-zeta)(w-eta)

is log|zeta|^2+log(1-z/zeta)+log(1-w/eta). The full kernel there is holomorphic; integrating the compact annular source preserves holomorphy. Consequently, for any fixed smaller bidisk radius r0<r,

    |partial_z^a partial_w^b A_chi(0)|
       <= M_chi a! b! r0^(-a-b).                              (2.4)

M_chi depends on the complete annular source and full kernel, not just its logarithmic term. This establishes a factorial bound for the regular part only.

For clarity, the exact kernel splitting used to justify this holomorphy is

    Phi_k=-(1/(4pi)) J(t) log t + E_k(t),
    J(t)=sum_(n>=0) (-k^2 t/4)^n/(n!)^2,
    E_k(t)=[i/4-(log(k/2)+gamma)/(2pi)]J(t)
           -(1/(2pi))sum_(n>=1)(-1)^(n+1) H_n (k^2t/4)^n/(n!)^2, (2.5)

with H_n=1+1/2+...+1/n. Both series in t are entire. This is the full integer-Hankel expansion, including every regular coefficient. On the physical branch log t=2 log|x-y|. No complex source cut is crossed in (2.4); the near-vertex layer in (2.3) still carries its source singularities.

## 3. A usable continuation criterion and the estimate actually available

Since omega>pi, choose a real unit vector e with tangent angle strictly between alpha and pi. The positive ray then lies in the actual Q_1 side and the negative ray in the actual Q_2 side, after shrinking the ball. Both rays lie strictly inside the tangent cone of O_R. A sufficiently short punctured straight segment te lies in the actual glued fluid. Put e_perp=J e, with this same orientation on both halves, and define

    f(t)=V(te),      g(t)=partial_(e_perp)V(te),  0<|t|<rho.

Thus the positive-half data are from U_1 and the negative-half data from U_2; this is a comparison of two true physical Cauchy traces, not two freely prescribed functions. In particular the derivative defining g is not reversed when t changes sign.

The common actual jets extend f and g smoothly to t=0. A directly testable criterion equivalent to local analytic extension of this actual germ is: for some C,A,rho>0, simultaneously for all integers N>=0,

    sup_(|t|<rho)(|f^(N)(t)|+|g^(N)(t)|)<=C A^N N!.            (3.1)

This is a uniform estimate on actual data on a line, not just on derivatives at the vertex. It does not assume the wall is analytic and does not supply a general Cauchy inverse.

To prove the criterion, take coordinates (t,y) along e,e_perp and form

    H(t,y)=sum_(n>=0) (-1)^n y^(2n)/(2n)! (partial_t^2+k^2)^n f(t)
          +sum_(n>=0) (-1)^n y^(2n+1)/(2n+1)! (partial_t^2+k^2)^n g(t). (3.2)

For example, the first numerator is bounded by

    C sum_(j=0)^n binom(n,j) k^(2n-2j) A^(2j)(2j)!
       <= C(2n)!(A^2+k^2)^n.

The odd series has the same geometric bound. Shrinking the t interval and using the analytic extensions supplied by (3.1) proves joint local convergence; a sufficient y scale is a fixed small multiple of (A^2+k^2)^(-1/2). Termwise differentiation gives LH=0 and the exact Cauchy values f,g. On a segment t>0 contained in O_R, V and H have the same Cauchy data. Local analytic uniqueness there and interior continuation identify H with V throughout the connected small actual sector. H therefore provides the required extension through 0. Conversely, an analytic extension on a full ball supplies (3.1) on a smaller line segment by Cauchy bounds. This proves the criterion, not that the actual data satisfy it.

### 3.1 The complete source estimate does not currently supply (3.1)

Differentiating (2.3) on the actual punctured line gives, without modifying any source,

    f^(N)(t)=partial_e^N A_chi(te)
             -sum_j integral chi q_j partial_e^N Phi_k(te,gamma_j(s))ds, (3.3)

and the analogous formula for g^(N), with one further e_perp derivative. Here gamma_j parameterizes the two actual hidden half-arcs from 0. Because +/-e stay away from their tangents, after shrinking R one has

    |te-gamma_j(s)|>=c(|t|+s),       |q_j(gamma_j(s))|<=C_q s^(m-1).

The full Hankel expansion (2.5), or Cauchy estimates away from its source, gives for N>=1 a bound of the form

    |partial_e^N Phi_k(x,y)|
       <=C C0^N N! |x-y|^(-N)(1+|log|x-y||).

Thus the absolute bound for the near-source part of (3.3) contains

    C C0^N N! I_N(t),
    I_N(t)=integral_0^R s^(m-1)(|t|+s)^(-N)
                           (1+|log(|t|+s)|)ds.               (3.4)

For each fixed N>m, scaling s=|t|u shows growth of this majorant of order |t|^(m-N)(1+|log|t||); at N=m the displayed majorant is O(1+log^2(1/|t|)). The g estimate is one order more singular. These are bounds on absolute integrals, not claims that the actual derivatives diverge. The derivatives are individually bounded because the original fields have common smooth jets. Their boundedness uses cancellation between the complete source contributions. Finite leading order, including the rational-angle cancellation, supplies no uniform bound in N for that cancellation. Replacing (3.4) by a t-independent C A^N N! is the first unproved line in this continuation attack.

More explicitly, for every fixed integer N>m the scaled leading coefficient of (3.4) is

    lim_(t->0) [|t|^(N-m) I_N(t)/log(1/|t|)]
       =integral_0^infinity u^(m-1)/(1+u)^N du
       =(m-1)!(N-m-1)!/(N-1)!.

The last integral follows by u=v/(1-v) and repeated integration by parts on (0,1). This computes the size of the inadequate majorant without assuming any actual field has that singular growth.

### 3.2 Formal Helmholtz jets do not complete the estimate

The common Taylor coefficients c_ab=(partial_z^a partial_w^b V)(0)/(a!b!) satisfy

    4(a+1)(b+1)c_(a+1,b+1)+k^2 c_ab=0,
    c_(n+r,r)=(-k^2/4)^r n!/[r!(n+r)!] c_(n,0),               (3.5)

and the exchanged formula from the other axis. Geometric bounds on both axis coefficient sequences would make the formal series converge: n!/(n+r)!<=1/r! leaves a convergent Bessel-type majorant. Smoothness gives no such geometric bounds. Even convergence of those point jets would leave a potential flat difference between the actual sector field and the resulting analytic function. Criterion (3.1) avoids both omissions by controlling actual data on an interval.

If a candidate analytic H with the same jets is constructed, the exact remaining Cauchy mismatch on a true hidden arc is

    b_j(s)=-H(gamma_j(s)),
    a_j(s)=q_j(s)-partial_(nu_j)H(gamma_j(s)).                 (3.6)

These functions are flat at the vertex but have not been shown to vanish on an arc. They are the Dirichlet and conormal data of V-H. They cannot be erased by replacing the C-infinity original wall with its formal Taylor curve.

### 3.3 Exactly what the available boundary finite-order theorem can remove

Suppose the formal jet does converge to an analytic Helmholtz H and, in addition, H vanishes on a full neighborhood of the vertex in one complete original smooth wall, including both its exposed and nonexposed half-arcs. Then R_j=U_j-H is smooth up to that original wall, satisfies the homogeneous Helmholtz equation and zero Dirichlet trace there, and has a completely flat boundary jet at the vertex. The self-contained R001 boundary finite-order proof, applied to each real component of R_j, forces R_j to vanish on an actual one-sided neighborhood. Equality on E then identifies H with the other original field as well. Thus under this exact additional wall condition the flat remainder is removed; a full Cauchy inverse is unnecessary, and the conormal mismatch in (3.6) vanishes as a consequence.

This uses an available theorem with its exact hypotheses. It does not follow from matching the formal Taylor curve or from H vanishing only on an exposed half-arc. The unproved point is the value b_j(s)=0 on the actual nonexposed half as well, not the validity of boundary finite order. This also identifies precisely where the untouched original-wall information could enter a continuation proof.

## 4. Exact local check on the smooth-jet inference

This check concerns only PDE plus sector regularity, not the original wall problem. It is not a physical configuration, a density search, or an exclusion of the possibility that the actual two walls enforce stronger bounds.

Choose any straight sector of opening omega<2pi and a slightly larger opening omega' with omega<omega'<2pi. Choose a real a>0 with a omega'<pi and a branch of z^(-a) centered on that sector. Then f0(z)=exp(-z^(-a)) is holomorphic and flat at its vertex uniformly on the smaller closed sector. Define holomorphic radial primitives

    F_0=f0,
    F_n(z)=1/(n-1)! integral_0^z (z-t)^(n-1)f0(t)dt, n>=1,

and the convergent independent-variable series

    Q(z,w)=sum_(n>=0)(-k^2w/4)^n F_n(z)/n!.                  (4.1)

The primitives satisfy F_n'=F_(n-1), so 4 partial_z partial_w Q+k^2 Q=0 exactly. Along each radial segment,

    |F_n(z)|<=|z|^n/n! exp(-c|z|^(-a)),
    |Q(z,bar z)|<=exp(-c|z|^(-a)) sum_(n>=0)(k^2|z|^2/4)^n/(n!)^2. (4.2)

Cauchy estimates on proportional-size disks inside the larger sector give the same super-polynomial decay for every fixed derivative on the smaller sector. Hence Q(z,bar z) is a nontrivial smooth flat Helmholtz field on a sector with opening greater than pi if that opening was chosen. On its positive bisector, Q=f0[1+O(|z|^2)] and is nonzero for sufficiently small z. All its vertex jets are zero, so it cannot have a real-analytic extension through the vertex.

This exact fixed-k calculation rules out using only smooth common jets and a wide real sector as a generic removable-singularity theorem. It does not impose the two complete actual zero walls or the original p+s condition, and therefore does not refute the stronger actual-source continuation step (3.1). The unresolved issue is whether the complete actual wall data remove the flat/Cauchy remainder, not whether the Helmholtz recurrence (3.5) has been written down.

The check is not limited to a zero leading jet: adding Q to the entire field J_m(kr)sin(m theta)+i J_n(kr)sin(n theta), with integers n>m>=2, preserves all its nonzero finite-order jets and its two independent leading real phases while retaining a nonanalytic flat perturbation. This addition still does not preserve the prescribed zero walls; it is explicitly a diagnostic of the jet inference, not a model satisfying the full local actual-wall assumptions. In particular it does not contradict the conditional use of boundary finite order in section 3.3.

## 5. Full-graph propagation and fixed-source bookkeeping

This section uses the genuine physical open cover G_1,G_2; it does not use the frozen R009 complex zero surface or its reflection-correction g. It supplies both an exact global obstruction to gluing and a concrete source remainder even if the local continuation problem is granted.

### 5.1 The hidden endpoint-germ mismatch

Let O=G_1 union G_2. It is connected since both original exteriors are connected and meet in E. Decompose the overlap as E together with all bounded common-fluid components H. For each H define the actual analytic function

    delta_H=U_1-U_2 on H
       =-integral_(Gamma_1) Phi_k(x,y)q_1(y)ds
         +integral_(Gamma_2) Phi_k(x,y)q_2(y)ds.              (5.1)

This reuses the full source representation from 001; no new product or radiation calculation is being counted. Its new use here is as the exact obstruction to physical germ gluing. Choose a base point in E and a point in H. There is a path between them inside each connected G_j. Continuing the original common germ along those two actual paths gives the germs U_1 and U_2 at the endpoint, respectively. Their difference is delta_H. The two paths are legitimate, but if the endpoint germs differ, one cannot concatenate a prescribed continuation on the first path with the reversed prescribed branch on the second and call it a completed closed lift. No such loop lift or finite monodromy is claimed.

A single-valued homogeneous field on all O agreeing with the original germ exists if and only if

    delta_H identically equals zero for every hidden H.      (5.2)

Sufficiency is ordinary gluing of the two fields on every overlap component. Necessity follows by UCP in each own connected G_j. The finite exposed graph does not prove (5.2), and the index set of hidden components or hidden intersections is not replaced by a finite one. Equality of source far fields only makes the potential difference vanish on E; it does not set (5.1) to zero on H.

There is also a local PDE form of the same obstruction. On O choose any smooth partition of unity a_1+a_2=1 subordinate to G_1,G_2 and set V_a=a_1 U_1+a_2 U_2. On every overlap patch,

    L V_a=2 grad a_1·grad(U_1-U_2)+(Delta a_1)(U_1-U_2).       (5.3)

It is zero on E but can remain on hidden H. Equation (5.3) is asserted locally on O; no unproved bound for the partition near a rough intersection boundary or global H1 extension of V_a is needed. Changing the partition does not turn the endpoint mismatch (5.1) into equality.

### 5.2 The actual subclass with no hidden common fluid

If G_1 intersect G_2=E, the obstruction (5.2) is absent and V glues homogeneously on

    O=R2\K_cap,       K_cap=cl(D_1) intersect cl(D_2).

This is an additional actual subclass, not a conclusion for general X2. The compact intersection is not silently promoted to an admissible smooth Jordan material. Possible hidden contacts, coincident arcs or thin pieces of K_cap are retained; no global regularity of its whole boundary is required below.

Use the original mathematical zero extensions and the filled-envelope extension to define

    Z=W_1+W_2-W_*,
    Sigma=lambda_1+lambda_2-lambda_*,
    LZ=Sigma,        Z=p-S Sigma.                            (5.4)

Without hidden fluid, Z equals the glued physical field on O and is zero on K_cap. The exposed source arcs cancel in Sigma; its remaining support is on the actual intersection boundary, with multiplicities on coincident original arcs retained. At every exterior circle the incident term is exactly p+p-p=p, and the scattered far field is F+F-F=F. Thus this gluing makes a further legitimate mathematical scatterer/zero extension with the same nonzero far field, rather than an entire zero-source field.

For general X2, (5.4) remains an exact H1 source identity, but on hidden H it has value U_1+U_2. It is not the single-valued physical continuation sought in (5.2). In particular, parts of its source on nonexposed original walls can lie inside O. These are retained internal source sheets, not a boundary that may be deleted by relabeling the material intersection.

The fixed original plane wave gives the exact nonzero source budget in both cases:

    F(theta)=-<Sigma,exp(-ik theta·x)>,
    <Sigma,bar p>=-F(d),
    Im<Sigma,bar p>=-||F||^2/(8pi)<0.                         (5.5)

The last normalization is the supplied R001 optical identity, reused with its original scope. It shows that (5.4) has not made the entire original source disappear. No extra incident direction or DtN column was measured or solved for.

### 5.3 What even successful continuation through every exposed corner leaves

Grant, for this calculation only, an analytic Helmholtz extension H_x of the genuine glued germ through each exposed vertex x. Choose disjoint small balls at the finitely many exposed vertices and cutoffs chi_x equal to one on smaller balls. Their local intersections K_cap are ordinary curved wedges. On those wedges H_x vanishes on the actual two boundary arcs, since it agrees with the outside germ and has the original zero trace. Thus H_x times the characteristic function of the local intersection is H1, and its interior zero-extension conormal has the opposite sign to the exterior source.

Define a purely mathematical patched field

    Z_new=Z+sum_x chi_x H_x 1_(K_cap).

The additions are compactly supported and are not changes to the original physical fields or materials. Direct distributional differentiation gives

    L Z_new=Sigma_new,
    Sigma_new=Sigma-sum_x chi_x lambda_cap,loc,x +sum_x R_x,
    R_x=1_(K_cap)[2 grad chi_x·grad H_x+(Delta chi_x)H_x].     (5.6)

The terms R_x are supported in the actual cutoff annuli and are explicit volume remainders. Near each vertex the source has been canceled because the patched field is H_x on both sides. The remaining original arcs and every internal hidden source sheet are unchanged. The outgoing exterior and original incident coefficient are unchanged, so, exactly,

    <Sigma_new,exp(-ik theta·x)>=-F(theta),
    Im<Sigma_new,bar p>=-||F||^2/(8pi)<0.                     (5.7)

Equivalently, each compact addition has zero pairing of its L-source against the entire test bar p; the annular term exactly compensates the canceled local source moment. Therefore removing finitely many corner singularities does not remove the complete original source. Dropping R_x is an identifiable false algebraic step unless it is separately proved zero. Nothing here states that each R_x must be nonzero individually; (5.7) only ensures the complete residual source cannot vanish.

This is the requested entry of a local continuation statement into the full fixed-source calculation. It applies to the whole X2 source bookkeeping, while honest single-valued physical gluing additionally requires (5.2). It preserves all source remainders and does not treat the filled envelope or K_cap as a replacement target.

### 5.4 A genuine local subcase check

If one original wall is a straight segment on both sides of a given vertex, odd reflection of its actual Dirichlet field across that line gives an H1 Helmholtz solution in a full small ball, with matching first normal derivative and no interface delta. Interior elliptic regularity then makes it analytic. Equality on E and UCP identify this extension with the other original field on the common actual ball. Thus the local continuation demanded above is valid in this concrete subcase. It is only a local tool, not exclusion of an actual pair. Even granting this property at every vertex leaves exactly the residual (5.6)-(5.7). An analytic or straight original wall is not assumed in the general argument.

## 6. Scope, first unpaid implication, and reproducibility

The stage executed one physical-continuation attack from the true concave corner, including a convergent Cauchy formula under an explicit quantitative condition, a complete-source estimate showing precisely what it currently fails to control, an exact flat Helmholtz diagnostic, and the full-graph/source residual after granting local continuation. It did not just propose a continuation theorem or rename the old reflection surface.

The first unproved implication for this route is:

> The complete actual same-p two-wall/source data force the uniform factorial bound (3.1) on a suitable interior line through a general smooth exposed vertex, equivalently a local analytic extension of the actual glued germ.

The failure of the absolute estimate (3.4) is not a proof that the actual estimate is false. The flat construction in section 4 does not satisfy the original two-wall/source assumptions. Even a proof of this local implication would still need to address the explicit global endpoint mismatch (5.1) and residual source (5.6); these later requirements have been calculated, not assumed away. There is no claim that local analytic continuation is logically necessary for every possible uniqueness route.

T=0, S=0, I=0. Grade D only: conditional continuation tool and exact failure/remainder diagnosis. Newly excluded actual classes: 0. M, N2, X2 and the original CB2D target remain OPEN. No complete branch is ready for two fresh nonauthor reconstructions, and no whole-target blueprint or verifier call is made.

Reproduction uses only exact calculations: check the weak conormal sign in (2.1), product differentiation in (2.2), the complete integer-Hankel series in (2.5), the binomial convergence majorant for (3.2), the scaled source integral (3.4), the Taylor recurrence (3.5), termwise differentiation and flat estimates in (4.1)-(4.2), ordinary gluing on the actual open cover, and the compact cutoff-source compensation in (5.6). No numerical approximation, physical matching, auxiliary scattering experiment, or free-density optimization is used.

No external theorem has been silently imported. The foundational facts are those already read in the supplied R001 material: smooth own-wall regularity, interior analyticity/UCP, Sobolev zero extension and distributional Green identities, full Hankel normalization and outgoing uniqueness. The quantitative Cauchy criterion and the flat Helmholtz construction are derived here. The supplied followup packet contains no independent audit of this new continuation calculation.
