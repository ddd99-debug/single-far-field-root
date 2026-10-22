# R008 A004 — actual source arcs forced by a high-sheet strip, and a regular-corner layer bound

Author A; RH_MODE=RETHLAS_ONLY; problem_id=cb2d/CB2D-R001-20261016.
Requested model/effort: gpt-6-astra/ultra. Independently exposed backend identity: UNKNOWN.
This is a new author confluence. The R007 first reports cover their exact old bodies only. They do not review this manuscript. The original main alone adjudicates it.


## 0. Revision and interruption provenance

This new file completes the interrupted A003 author manuscript without changing its bytes. A003 was interrupted operationally; it had no delivered final self-check and no independent acceptance. The current delivery is RESULT_003.md, whose manuscript revision is A004. This R008 A004 must not be confused with the old R007 A004 dependency.

Two unconditional phrases saying that the W forcing is nonzero are corrected: the calculation retains that expression but proves neither its universal vanishing nor its universal nonvanishing. The earlier research log's sentence "Thus W is not a homogeneous Helmholtz solution" is likewise read only as a failed attempt to establish homogeneity; it is not a proved impossibility for every original source. The exact failed shortcut is preserved in Section 3.2. The second mechanism does not use any such nonvanishing assertion.

The additions below make the same-S lift and fixed-point/domain quantifiers explicit. They do not enlarge the theorem to critical corners, arbitrary finite contacts, infinity, a global finite projection degree, or original-mu nullity. They are author self-checks; the frozen first reports cover only their stated R007 manuscripts.
## 1. Statement, exact hypotheses, and scope

Work conditionally with the original strictly nested equal-data pair, and with the SAME inner actual source, normalized component S, canonical logarithm R, physical anchor, and original disk measure mu of M_GLOBAL_LOG_LIFT_004. In particular:

* k>0 and d were fixed before the obstacles; p=exp(ik d.x) has coefficient one. The second phase is the conjugate of this original field, not another illumination.
* Both complete original walls and their distinct actual densities q_- and q_+ remain. The original source representation retains E, E^c, J, all logarithms, actual integers and fixed/remote arcs.
* The ambient domain is Omega=G_- x G_-^*. S is the connected normalization of the irreducible determinant component carrying the physical outer-wall germ. H restricted to S is not identically zero. Normalization is proper over compact subsets of Omega, not over either coordinate projection.
* Both full phase equations hold on S, with its original R. No extension constructed below replaces S or changes mu.

**Theorem A004-R (new author derivation).** There is no sequence of actual interior points s_j of this S such that

    nu(s_j) -> b=(gamma(t0),conjugate(gamma(u0))),
    |R(s_j)| -> infinity,
    H_z(b) H_w(b) != 0.                                      (1.1)

Consequently R is locally bounded over every such regular finite corner base. This also bounds the actual integers of finite mixed arrivals sufficiently near that base, by approximation along their original interior tails.

This is a statement about high-sheet accumulation at REGULAR finite corners. It does not exclude a single bounded-sheet mixed collar, prove mu(Delta!=0)=0, settle critical corners, control infinity, or prove M, general N2, X2 or the original theorem. No weighted-support or Green-height conclusion is asserted here. A001's withdrawn argument remains withdrawn; its old bytes are not repaired by a new result.

The proof has two genuinely different parts. The direct Helmholtz/source-jump attack in Section 3 retains a forcing term not proved to vanish and does not close. The second part uses a path in the original S to force an entire actual source interval, then compares infinitely many actual layers in one coordinate extension supplied by the original source.

## 2. Bearing inputs and fixed objects

The complete bodies used are listed with exact hashes in READ_LEDGER_003.json. The crucial current reads are:

1. R008 A002_GLOBAL_DEFECT_CORRECTION.md, Sections 4–5: positive-real tangency and shared entire branch at a regular high-sheet corner cluster. Its local proof is checked below; its weighted-moment section is not needed here.
2. R002 M_GLOBAL_LOG_LIFT_004.md: the proper determinant, H not identically zero on the chosen component, the canonical R, and properness over genuine fluid compacts. The actual unit plane and BOTH walls enter these facts.
3. R002 N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md: full fixed-cut source integrals and all four side jumps, including their corner and derivative formulas.
4. R007 B002_SOURCE_REGULARITY_ATTACK.md and the actual R1_B_CONTINUATION_003/FIRST_REPORT_003.md: exact full-history continuation at Delta!=0, including analytic actual densities. Both were reread fully.
5. R007 A004_SINGULAR_HISTORY_ATTACK.md and the actual C_SINGULAR_004/FIRST_REPORT_004.md: the explicitly qualified OPEN Delta-zero arc theorem. Both were read fully, including the full history ODE, domain estimates and boundary matching. Only its P!=0 sector is needed in this new application; no exceptional-set result is imported.
6. R007 B003_ACTUAL_SOURCE_CLASS_TEST.md: the complete source decomposition and smooth source traces uniform on compact sets of the entire other coordinate. Its proof is read, not replaced by its review label. No C005 acceptance is asserted for our use or for this confluence.

The prior same-session full source growth/interface bodies remain hash-bound in READ_LEDGER_001.json. R005 C retains exactly its old same-source/S/original-mu scope; its positive mixed-mass theorem is not a premise of the new local layer bound. MAIN005's new jets are not a premise.

Write kappa=k^2/4, Lc=partial_z partial_w+kappa, and

    H=-int_Gamma J((z-a)(w-bar a)) q(a) ds_a,
    H#=-int_Gamma J((z-a)(w-bar a)) bar q(a) ds_a,
    U=V-H L/(4pi),   U#=V#-H# L/(4pi),   exp L=P,
    P=(z-a0)(w-bar a0),   D=V H#-V# H.                    (2.1)

The original source gives Lc H=Lc H#=0. In a fixed finite corner chart choose ONE L0 and put

    u=V-H L0/(4pi),    v=V#-H# L0/(4pi).

Both are the complete fixed reference fields, smooth to the product source faces at every fixed finite derivative order. The logarithms enter additively: the source splits into an entire-in-z part with smooth w traces and an entire-in-w part with smooth z traces. This pays the joint corner bounds used below; no analytic source wall is assumed.

At actual S points in this chart,

    n=(R-L0)/(2pi i) is an integer,
    U_n=u-inH/2=0,   U_n#=v-inH#/2=0,
    H+2i u/n=0,      H#+2i v/n=0.                        (2.2)

The integer is locally constant on S over this chart. A source-parameter cut crossing transports its arc and full-wall term together; equivalently use overlapping unwrapped endpoint charts. The integer is never chosen to create a zero. Since L0 is bounded near the finite base, (1.1) implies |n_j|->infinity. Pass to distinct nonzero integers when needed.

### 2.1. Why the original determinant cannot vanish identically

The exact source proof in M004 uses U=p+O(r^-1/2) on the physical exterior and

    H(r theta)=[A(theta)e^(ikr)+B(theta)e^(-ikr)]/sqrt(2pi kr)
                    +O(r^-3/2),
    A=e^(-i pi/4)F(theta), B=e^(i pi/4)F(-theta).

If D were identically zero, its physical restriction would be U bar H-bar U H=0. For c=d.theta outside {-1,0,1}, multiplication by sqrt(2pi kr) leaves four distinct frequencies c-1,c+1,1-c,-1-c. Averaging against each frequency on [T,2T] makes its coefficient zero. Thus F vanishes outside finitely many directions and then everywhere. Rellich would give U=p, contradicting its zero wall and |p|=1. Hence

    D is not identically zero on Omega.                  (2.3)

The outer ACTUAL source gives

    int_Gamma+ q_+ bar H ds=-||F||^2/(2pi)<0.

Thus an outer-wall germ with H!=0 exists and specifies the original component with H|S not identically zero. This is the use of the second complete wall. It is not an identification of q_- with q_+, nor of the outer interior zero branch with the inner annular field.

## 3. First substantive attack: the quotient PDE and the complete source jump

### 3.1. What A002 really supplies

At a hypothetical regular cluster, H(b)=H#(b)=0 follows from (2.2) and the bounded reference traces. The first-equation graph converges at every fixed finite jet order to the entire simple H-zero graph w=phi_0(z). Differentiating the second equation on actual interior graph patches, and then taking the limit, gives every Taylor derivative of H#(z,phi_0(z)) equal to zero. That limiting function is holomorphic. Therefore H# vanishes on this local H-zero branch, and

    H#=h_ent H,   h_ent(b)=H#_w(b)/H_w(b)                 (3.1)

by holomorphic division. This argument concerns an ENTIRE limiting graph, not convergence of source jets to an analytic density. It gives W=v-h_ent u=V#-h_ent V=0 at the actual high-sheet points and at their limit. It does not give W=0 on an ambient neighborhood.

### 3.2. The actual differential equations

For h=h_ent, product differentiation of (3.1) gives

    H h_zw+H_w h_z+H_z h_w=0.                            (3.2)

On the H-zero curve this is H_w h_z+H_z h_w=0. If phi_0'=-H_z/H_w, the tangent derivative is

    d[h(z,phi_0(z))]/dz=h_z+phi_0' h_w
                         =-2(H_z/H_w)h_w.              (3.3)

It need not vanish. For the FULL branch U_n,

    W=U_n#-hU_n,
    Lc W=-(h_z (U_n)_w+h_w (U_n)_z+h_zw U_n).           (3.4)

The right side is independent of n because (3.2) cancels its period term. Its remaining value has not been shown to be zero. The first unsupported shortcut in this attack would be

    W=0 on a zero branch  ==>  Lc W=0 and zero Cauchy data. (FAIL-003-PDE)

Neither implication is established by these branch and PDE identities. No original-source counterexample is claimed. The older one-variable multiplier formula L(ph)=4 eta p h' is likewise retained, with lambda eta=-kappa; this argument supplies no homogeneous replacement for ph.

### 3.3. The source jump has not disappeared

Let A_t[f](z,w)=int_t^T J((z-gamma(a))(w-bar gamma(a)))f(a) da, with the original endpoint and cut. The exact jumps are

    [W]_(z:e-i)=-(i/2)(A_t[bar q]-h A_t[q]),
    [W]_(w:e-i)=+(i/2)(A_u[bar q]-h A_u[q]).             (3.5)

At an off-physical corner P_tu=(gamma(t),bar gamma(u)), the full compatible reference gives

    W(P_tu)=(i/2) int_u^t J(t_a(P_tu))
                            [bar q(a)-h(P_tu)q(a)] da.   (3.6)

An extra full source turn contributes zero to this particular residual by H#=hH. The separate U_n equations still carry their actual n. Formula (3.6) is not a positive norm and is not pointwise density cancellation.

For example, on a source correspondence u=u(t) with u'=lambda>0, differentiating a zero trace in (3.6) gives exactly

    0=r_t-lambda r_u
      +int_u^t [tau(t) J_z+lambda bar tau(u) J_w]
                    [bar q(a)-h(P_tu)q(a)] da
      -(d h(P_tu)/dt) int_u^t J q(a) da,                (3.7)
    r_t=bar q(t)-h(P_tu)q(t),
    r_u=bar q(u)-h(P_tu)q(u).

Endpoint kernels equal J(0)=1. All field derivatives are evaluated at the same off-physical P_tu. Equation (3.2) does not erase the integral or the last term. Thus this first route reaches an exact surviving source condition, but no Cauchy-uniqueness contradiction. No arbitrary-density example is used to declare the original source impossible.

## 4. Second substantive attack: a first exit in the SAME S forces an actual source interval

### 4.1. The sign and graph qualification

Assume (1.1). By A002's reconstructed graph argument the only regular possibility is

    lambda_0=-H_z(b) tau(t0)/(H_w(b) bar tau(u0))>0 real. (4.1)

Here is the relevant check. Let Z(t,r)=gamma(t)+r nu(t), nu=-i tau, with r>0 in the actual fluid. Let a_j(t,r) be the signed distance of the first-equation root w=phi_j(Z(t,r)) to Gamma*, positive in G*. A fixed finite smooth extension and the implicit theorem give phi_j->phi_0 in C^1 on a fixed small chart, with

    (a_0)_t=Im lambda_0,   (a_0)_r=-Re lambda_0

at b. A transverse pair (r,a_j), or the common epigraph when lambda_0<0, connects the actual graph patch to a fixed fluid compact. Both phases continue on that connected graph and keep n_j, contradicting bounded R over that compact. No old good-corner orientation is assigned to mixed limits. Thus only (4.1) remains.

After shrinking, (a_j)_r<-c<0. The genuine product portion of the first graph is exactly

    D_j={Z(t,r): |t-t0|<delta, 0<r<ell_j(t)},
    ell_j -> ell_0 in C^1, ell_0(t0)=0.                 (4.2)

Use ell for thickness to distinguish it from h_ent and the actual field derivative ratio below. Fix the r ceiling so ell_j is strictly below half that ceiling throughout the chart. Choose the w chart a little larger than all graph values over the closed z rectangle, and choose the physical anchor outside this chart. These choices are possible before j is large, since the limiting root is regular and the anchor lies in Omega.

### 4.2. A path cannot disappear through a source face

For every j join s_j to the fixed anchor by a continuous path in connected S. Until its first exit from this chart the actual integer is n_j, so its base remains on the unique first-equation graph. It cannot switch normalization branches: the first equation has nonzero w derivative here, and the original graph lift is fixed by continuation. It cannot leave through the w boundary, since graph values lie in the smaller w chart. It cannot reach the r ceiling by (4.2). It cannot leave through either actual source face, because a compact path in S has image in Omega.

The first exit must therefore have t=t0+delta or t=t0-delta. Select one exit side on an infinite subsequence; write it as the right side. If the starting source parameter is t_j->t0, the connected component of {ell_j>0} traversed by the path contains every parameter between t_j and t0+delta. In particular

    ell_j(t)>0 for every fixed t in I=(t0,t0+delta)
    once j is large enough for that t.                  (4.3)

On compact subintervals of I, (4.3) holds for all sufficiently large j. A local component trapped between two interior zeros of ell_j would have no allowed chart exit and cannot be the component containing an actual s_j joined to the anchor. This is a deduction from the actual path, not a thin-strip assertion about an arbitrary surface.

### 4.3. The limiting gap vanishes on an interval

Uniform convergence and (4.3) give ell_0(t)>=0 on I. If ell_0(t1)>0 at some fixed t1 in I, choose one fixed r1 strictly between 0 and ell_0(t1). The graph points (Z(t1,r1),phi_j(Z(t1,r1))) lie in one compact subset of Omega for large j.

They belong to the SAME connected D_j component as the actual starting point: the intervening t interval has ell_j>0, and vertical intervals 0<r<ell_j(t) are connected. The second full phase, zero on the starting open patch, vanishes throughout this component by the one-variable identity theorem. The lifted graph lies in the original component, with R=L0+2pi i n_j. Properness over the fixed fluid compact now contradicts |n_j|->infinity.

Therefore

    ell_0(t)=0 for all t in I.                           (4.4)

The entire H-zero graph consequently satisfies

    phi_0(gamma(t))=bar gamma(u(t)),
    u'(t)=-H_z tau(t)/(H_w bar tau(u(t)))>0              (4.5)

on this actual one-sided interval. Both endpoint arcs stay inside their fixed source charts. Every sufficiently large j, on each compact subinterval, has a genuine original-S mixed collar at r=0, since ell_j(t)>0 puts phi_j(gamma(t)) strictly in G*. Its graph is holomorphic on the fluid side, smooth up to the source and has nonzero derivative.

This is the new interval input. No measurable set was promoted to an arc, and no estimate of the original harmonic mass was used.


### 4.4. Why regular graph continuation keeps the original component and integer

Fix j. On the original S over this simply connected corner chart, exp(R-L0)=1, so (R-L0)/(2pi i) is a continuous integer and is constant along the path segment. The full first equation F_j=H+2iu/n_j has nonzero w derivative on its genuine product portion. Its zero set there is the single graph phi_j. Locally the actual normalized branch must map into that graph, since F_j composed with its parametrization vanishes identically. Its image has complex dimension one, and hence contains an open graph germ. Continuing that graph germ retains the same irreducible component of the reduced determinant curve. At a determinant crossing the normalization retains this germ: two different local branches both contained in a single smooth graph would be the same reduced branch. Thus no branch change is available while remaining in this chart on the same integer.

On a connected positive strip component, its graph is holomorphic and the second phase is zero on a nonempty open part. The identity theorem extends that second zero to the whole component. Lifting this graph to the normalization extends the initial lift; R=L0+2pi i n_j there, first where H is nonzero and then by continuity. If H vanished identically on such a graph patch, it would already contradict H restricted to the original connected S not being identically zero. This pays the membership and integer assertions used in the fixed-fluid-compact contradiction.

The graph charts are obtained by a smooth extension of the fixed reference fields for the real implicit construction only. On their actual product portions the original fields are holomorphic, so the resulting roots are the original holomorphic roots there. No phase equation outside the actual product is asserted at this stage. The ceiling and lateral chart sizes are fixed before selecting a tail of the sequence. A compact path in S cannot meet a source face; a hypothetical component trapped between two zeros of ell_j therefore cannot be the path component joining the actual starting point to the physical anchor.
## 5. An analytic actual source arc is incompatible with this infinite family of layers

### Lemma A004-E: the one-coordinate comparison

Suppose that at ONE point t* of I the actual source arc and the two actual densities q,bar q extend analytically in their source coordinate. Then the family from Section 4 is impossible.

Only the z-source arc is extended. The second coordinate remains in its original fluid exterior; neither its wall nor the whole source contour is assumed analytic.

### 5.1. Construct the extension from the complete source

Let t(z) be the local analytic inverse of gamma. Keep the original fixed-end reference X_f, the fixed real remote arc to T, and the appropriate fixed integer. Define

    Utilde_f(z,w)=X_f(z,w)
       -(i/2) int_(t(z))^T J((z-gamma(a))(w-bar gamma(a)))f(a) da
       +(i nu_ref/2) B_f(z,w).                          (5.1)

The short initial source segment is complexified using the continued ACTUAL densities and geometry; the remaining real arc and all reference terms remain fixed. In this formula bar gamma and bar q mean analytic continuations of their original conjugate traces. They are not pointwise conjugations at complex a.

For z=gamma(t), (5.1) has the complete original vertical source trace for every exterior w in the chosen local branch, by the fixed-end jump. For each fixed such w the difference from the original field is holomorphic in the exterior z cap, continuous to its edge and zero there. Gluing that difference to zero across the smooth edge and applying Morera and the identity theorem identifies (5.1) with the original exterior field. After the prescribed fixed entire period correction it therefore extends the fixed references u,v to

    Dz x W+,  W+=Dw intersect G*,                       (5.2)

where Dz is a FULL disk and W+ is a connected true exterior cap near bar gamma(u(t*)). The extensions and their fixed z derivatives are uniformly bounded up to the source edge of W+ on smaller Dz. The entire-in-z reference has the smooth w trace established from the original additive logarithms; the moving arc term in (5.1) is entire in w. This pays the uniform bounds used next.

No continuation has been identified with U^ii=0. The actual n_j dependence is still exactly u-in_jH/2 and v-in_jH#/2.

### 5.2. Compare actual layers at a fixed other-coordinate point

Because H_z is nonzero near this corner, write its zero graph inversely as z=chi_0(w). Shrink Dz,Dw so these roots stay in a smaller z disk and H_z stays separated from zero. Uniform implicit inversion (or the single-root contour count) gives, for every large j, a holomorphic root

    z=chi_j(w),  H(chi_j(w),w)+2i u(chi_j(w),w)/n_j=0,
    chi_j -> chi_0 uniformly on W+.                     (5.3)

For a direct uniform justification, factor H=(z-chi_0(w))a_H with a_H bounded away from zero. On a fixed small circle about chi_0, the H term is bounded below, while 2iu/n_j tends uniformly to zero by (5.2). The unique simple root is holomorphic in w and matches the original first-equation graph wherever that graph is in the genuine exterior product.

The latter overlap is a nonempty open w set because the original strip has phi_j'!=0. Both phases vanish there. Identity on connected W+ extends the second zero equation, and hence

    D_ext(chi_j(w),w)=0,  D_ext=uH#-vH,                 (5.4)

to all W+. This is analytic continuation of the two equations for comparison, not a new surface or measure.

Put f(w)=u(chi_0(w),w). If f is nonzero at any point, it is nonzero on an open set W0. For a fixed w in W0 the roots chi_j(w) are pairwise distinct: equality for two different n would, by subtracting their equations, force u=H=0 and hence z=chi_0(w), contradicting f(w)!=0. They accumulate at an interior point of Dz. Equation (5.4) and the one-variable identity theorem then make D_ext identically zero in z for every w in W0, and hence on the connected product. Its genuine exterior overlap would make the original D identically zero, contradicting (2.3).

It follows that f is identically zero on W+. Holomorphic division gives u=H a on a smaller product. The quotient a is uniformly bounded up to the W+ edge: divide u(z,w)-u(chi_0(w),w) by z-chi_0(w), use the uniform z derivative bound, and divide by the nonzero unit a_H. Thus, for large j,

    H+2iu/n_j=H(1+2ia/n_j),  |2a/n_j|<1.               (5.5)

The actual graph must then have H=0 on an open patch of the original S. This contradicts H|S not identically zero. The two alternatives exhaust the holomorphic f, proving Lemma A004-E.

The comparison does not require a common ORIGINAL fluid compact after extension; it uses identity of the actual full determinant on a common ANALYTIC domain, followed by its original genuine overlap. Confusing those two mechanisms would be a gap.


### 5.3. Fix the analytic point first; then choose the tail of the original sequence

This is a quantifier statement about the interval I forced by Section 4, not a uniform analyticity assertion near the original limiting base b.

Choose an interior point t* of I at which the ACTUAL geometry and both ACTUAL densities extend analytically. If this comes from B002 or the open-arc argument, choose one fixed layer j0 giving that continuation. Fix its positive source radius once and for all. Choose a compact interval J containing t* in its interior, inside both I and that source radius. Only after this choice fix Dz and the exterior cap W+ in (5.2), centered respectively at gamma(t*) and c*=bar gamma(u(t*)). The latter boundary point need not have an analytic wall; its original C-infinity source trace suffices.

For every sufficiently large index j of the ORIGINAL subsequence, Section 4 gives ell_j>0 on J. The point

    z_j*=Z(t*,ell_j(t*)/2),  w_j*=phi_j(z_j*)

lies in the original fluid product, on the same original S and integer n_j. Since ell_j(t*) tends to zero and phi_j tends to phi_0, this pair tends to (gamma(t*),c*). It therefore belongs to the FIXED Dz x W+ for all sufficiently large j. Both its coordinates are interior fluid points, however small their distances to the walls are. Since phi_j' is nonzero, a small interior graph neighborhood projects onto a nonempty OPEN set O_j in W+.

The fixed-source extension u in (5.2), including its prescribed fixed period correction, is independent of j. Uniform bounds on that one extension construct chi_j on the whole fixed W+ by (5.3). The unique first root identifies chi_j with the inverse of the actual graph on O_j. The second phase vanishes on O_j and hence, by holomorphic identity, on the whole connected W+. The open sets O_j need not share a point or have any uniform size. The root comparison at a common w in Section 5.2 is performed only AFTER this identity step.

Thus the argument uses:

    one original cluster sequence -> one forced interval I
    -> one analytic source point t* and one fixed radius
    -> a tail of THAT original sequence in the fixed comparison domain.

It does not use "each point has some radius, therefore there is a uniform radius." In particular it neither extends the source analytically at the original base b nor claims that the continuation radius at t* covers b. A contradiction for the tail at t* contradicts the original sequence that forced I.

The matching of (5.1) to u,v holds for every w in the fixed exterior cap with one fixed cut/refined lift. Their boundary traces agree on a smaller z-source interval for all these w. Continuous-trace Morera and the identity theorem identify the holomorphic functions on the exterior z cap. The entire J arc, E/Ec reference, both actual density extensions and the fixed period correction remain. Consequently D_ext agrees with D on a nonempty OPEN subset of the original Omega. That is the domain bridge used to contradict (2.3); it does not equate the continued physical field with a zero interior source integral.
## 6. The actual fixed unit plane supplies a good source-phase subarc

The actual q cannot vanish on an open source arc. Otherwise U has zero Dirichlet and Neumann data there. Its zero extension through that local wall has no distributional source, solves the constant-coefficient Helmholtz equation, and is zero on an open set; unique continuation gives U=0 in the connected exterior, contrary to the incident plane at infinity.

More generally, bar q/q cannot be constant on any open arc where q!=0. If bar q=cq there, U#-cU has zero Cauchy data on that arc and the same zero-extension/unique-continuation argument gives U#=cU in G. On x=s d+t d_perp, let |t| tend to infinity with s fixed. The two scattered remainders tend to zero, giving

    e^(-iks)=c e^(iks) for every real s,                 (6.1)

which is impossible for k>0. This uses only the ONE original unit incident wave and its conjugate, and retains the actual radiation condition. No source Gram matrix, free density or auxiliary input is introduced.

Choose a compact subinterval J of I where q!=0. The smooth ratio bar q/q is nonconstant on J, so its t derivative is nonzero at some point and remains nonzero on a smaller interval. This is an existence of a good subarc, not an assertion that all zero or critical sets are null.

## 7. Close the regular-corner contradiction using the exact source histories

### 7.1. Delta is forced to vanish on an ACTUAL interval for every layer

For each sufficiently large j, the mixed collar from Section 4 has actual arriving fields U_nj and U_nj#. Write on its source edge

    A_j=(U_nj)_w,   B_j=(U_nj#)_w,
    Delta_j=q B_j-bar q A_j,
    v_j=phi_j',
    P_j=(U_nj)_z-iq/(2tau).                             (7.1)

P_j is the z derivative of the fixed-END history; it is not the ambient phase derivative. The source jump term in (7.1) is retained.

If Delta_j(t) were nonzero at ANY point in the fixed interior interval, B002 would provide analytic continuation of the actual source arc and both actual densities there. Lemma A004-E would contradict the entire high-sheet family. Therefore

    Delta_j identically zero on each fixed compact
    subinterval of I, for every sufficiently large j.  (7.2)

This is not a claim that Delta is holomorphic on the original disk or that positive measure contains an arc. The interval arose from the same-S path and the regular limiting graph.


The order of quantifiers in (7.2) is also essential. Fix a compact J contained in I. Section 4 supplies N_J such that every j>=N_J has an actual collar on the entire J. For any one such j and any t in its interior, Delta_j(t)!=0 would produce an analytic actual source point at that fixed t. Section 5.3 would then select a further tail of the original sequence and contradict it. Hence Delta_j=0 throughout the interior of J for every j>=N_J. There is no simultaneous lower bound for the B002 continuation radii in this argument.
### 7.2. Every good factor for the open-arc theorem is paid

On a fixed compact subinterval, the full smooth reference bounds and the root convergence give

    A_j/n_j -> -(i/2)H_w,
    P_j/n_j -> -(i/2)H_z,
    v_j -> -H_z/H_w,                                   (7.3)

uniformly at the source edge, evaluated on the limiting correspondence. Hence A_j, P_j and v_j are nonzero for all sufficiently large j. The finite q/(2tau) correction in P_j has not been omitted.

Choose the subarc from Section 6 where q and d(bar q/q)/dt are nonzero. By (7.2),

    h_j:=B_j/A_j=bar q/q,
    B_j!=0,   h_j'=tau^-1 d h_j/dt !=0.                 (7.4)

The ratio h_j is the actual holomorphic exterior graph ratio, smooth to the source edge; it is not h_ent. Its derivative is well defined there since A_j is nonzero. Thus all of q,A_j,B_j,v_j,h_j',P_j are nonzero on a smaller interval, and Delta_j is identically zero there. No exceptional-set theorem or genericity claim is used.


For the P!=0 history theorem, fix one sufficiently large j AFTER selecting the actual q-nonzero and phase-derivative-nonzero interval. Its mixed w value lies strictly in G*. Its full field bidisks, root margins and state ball may shrink with that chosen j; they are now fixed positive quantities. No constants uniform over the infinite layer family are needed for this ODE. The only uniform estimates in (7.3) concern the original fixed reference u,v on a fixed corner chart. The phase variation argument is applied to this actual OPEN interval, not to an angular arrival set, a single point, or a measurable zero set.
### 7.3. Reconstruct the required open-arc continuation

Fix ONE such large j. The exact histories F_t=(F_q,F_barq), with its actual integer, satisfy

    partial_t F_f(xi)=(i/2)J((xi_1-b)(xi_2-bar b))f(t),
    F_t(b,phi_j(b))=0.

Let X=(z,phi_j(z)), L=DF(X)(1,v_j), and let C be coefficientwise reflected history with Y=(bar b,bar phi_j(b)). With Pi swapping phases, the actual endpoint equations give

    F'(xi)=-J((xi_1-z)(xi_2-Y_1))L,
    C'(eta)=+J((eta_1-Y_1)(eta_2-z))Pi L.                (7.5)

Both density components have been divided by the SAME tau. On the whole interval (7.4) gives |h_j|=1. Set, at Y,

    R_c=C_1,eta2,
    T_c=C_2,eta2eta2-h_j^-1 C_1,eta2eta2,
    P_c=C_1,eta1.

Differentiating C_2,eta2-h_j^-1 C_1,eta2=0 on that WHOLE interval keeps its h_j' term and gives

    Y_2'=-h_j' R_c/(h_j^2 T_c),
    Y_1'=(-L_2-R_c Y_2')/P_c.                          (7.6)

The source eta2 endpoint term is zero because its kernel derivative contains eta1-Y1; the field mixed derivative is -kappa C(Y)=0. At the actual state

    T_c=conjugate(A_j h_j'/v_j)!=0,
    P_c=conjugate(P_j)!=0.                             (7.7)

These are precisely the P!=0 open-arc equations in A004, not an inverse of the singular DC matrix. On fixed full field bidisks about this ONE mixed point, all derivative evaluations are bounded by Cauchy estimates with a positive root margin. The full J kernels remain. Shrink the state ball so the displayed denominators stay separated from zero. The resulting vector field is holomorphic and locally Lipschitz in the full H-infinity histories and Y.

On a small genuine exterior cap, primitives of bounded holomorphic functions, normalized at the boundary base point, have norm at most C times the cap diameter times the original norm. Picard contraction therefore gives holomorphic exterior states continuous to the edge. Their traces and the actual histories solve the same real-parameter equation Z_t=tau G(b(t),Z), on the ENTIRE interval, with the same initial values. Real-parameter Lipschitz uniqueness gives Y_1(b)=bar b and Y_2(b)=bar phi_j(b).

The derivative Y_1'(b)=bar tau/tau is nonzero. The antiholomorphic map bar Y_1 fixes the wall and reverses its normal; its local inverse gives the opposite-side Schwarz map. Continuous-trace Morera gluing yields a full holomorphic Schwarz function sigma. A nonzero holomorphic coordinate real on the wall proves that the original wall arc is analytic. The same inverse/reflection construction for Y_2 extends the SAME phi_j. This is A004's precise open-arc proof, with every good factor established in (7.3)–(7.4).

### 7.4. Actual density continuation, without an assumed analytic regularity theorem

For completeness, the density consequence needed in Lemma A004-E can be paid directly after this reflection. On the source edge h_j has modulus one. The map r(z)=bar sigma(z) takes the opposite side to the original exterior cap. Define there

    (h_j)_i(z)=1/conjugate(h_j(r(z))).                  (7.8)

It is holomorphic, nonzero after shrinking, and has the same boundary value as h_j. Morera gluing extends h_j to a full disk, and hence also h_j'. The continued phi_j and its derivative are already available. Thus (7.5)–(7.6) now have full-disk holomorphic coefficients and the same nonzero state denominators. Full-disk Picard continuation agrees on the exterior with the previously constructed histories by uniqueness.

Since sigma'(b)=1/tau^2, choose the analytic square root T=(sigma')^-1/2 agreeing with the actual tau. The exact source equations then give

    q_an=2i T L_1,   barq_an=2i T L_2.                  (7.9)

They extend the original two density traces. The primitive with derivative 1/T supplies the original analytic arclength coordinate. This is an author-explicit density addendum to the reconstructed open-arc proof; it is not assigned an inherited independent acceptance label.

We have obtained precisely the analytic source premise forbidden by Lemma A004-E at a point of the interval. This contradiction proves Theorem A004-R.

## 8. Actual-source limits of this conclusion

1. The exclusion concerns |n| tending to infinity at a finite corner where H_z H_w!=0. A bounded-sheet mixed collar does not supply the infinite-root comparison and is untouched, whether Delta vanishes or not.
2. The proof does not bound n near critical corners H_z H_w=0, does not identify all possible infinity ends and does not prove a global finite degree. It does not revive A001's unsupported support formula by citation.
3. No original-mu mass is transported, conditioned, deleted or replaced. The corollary about arrival sequences follows by choosing actual interior points on their original tails with the same finite local n. It is not a zero-mass theorem for the whole regular class.
4. The outer physical wall enters the original S and its nonzero H pairing. The inner source enters every history and the phase contradiction. No new equality in hidden fluid or elimination of an annular resonance kernel is used. The outer interior zero source integral is never substituted for the actual inner annular field.
5. W's ambient forcing, its full arc jump, and the ph body forcing from Section 3 remain. The proof avoids no source term by extending a reflection to a different problem.
6. R005 C is neither strengthened by an audit label nor freshly reaudited here. The new theorem is an author confluence of exact read proofs and the new path/analytic comparison. New nonauthor review, if arranged by the original main, must reconstruct these new joins.

## 9. First failure, first open arrow, and reproducibility

The first failed formula in the first attack is FAIL-003-PDE in Section 3. The exact forcing expression, whose vanishing is unproved, and the full arc residual are preserved. For the new regular-corner derivation the author self-check has not identified an unsupported implication; SELF_CHECK_003.md records the specific challenges, including the two different notions of common compact and the interval quantifiers. This is not an independent review.

The first open arrow toward the original assigned objective remains:

    the complete original double-wall source, with all actual bounded-sheet
    mixed collars, critical corner alternatives, cuts/returns/layers and
    infinity retained, excludes the existence of the regular Delta!=0
    original-S collars (and hence their original-mu witness).

M, general N2, X2 and the original fixed-k,d theorem remain UNPROVED. There is no whole-target blueprint and no whole-target verification submission.

To reproduce, first check the input hashes and the exact B002/R1 and A004/C004 scopes. Then: retain the actual local integer in (2.2); check the material-to-fluid normal sign in (4.1); follow a path in the original S to its first chart exit; derive the interval before using any rank-one arc theorem; establish the uniform one-coordinate extension using the full fixed-end trace; run the two exhaustive alternatives f!=0 and f=0 in Section 5; use the unit plane for Section 6; and check all six nonzero factors in (7.3)–(7.4) before (7.6). No computation, optimization or numerical certificate is used. General literature retrieval was diagnostic only; no unread external theorem is imported.

T0 remains 2026-10-19T01:20:24.343136Z and HARD_END remains 2026-10-19T07:20:24.343136Z. This author checkpoint does not end R008.
