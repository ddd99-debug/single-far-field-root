# R008 C — independent reconstruction of the frozen regular-corner candidate

Terminal verdict: CHECKPOINT. Evidence level: AUDIT_FINDING_ONLY. RH_MODE=AUDIT_RH.

Object: `input/frozen_A004_R008/A004_FULL_DERIVATION.md`, SHA256 `13d0096c735419e5056e6ef96465af4d8b8251b462ba6220c7e33a6ee70d1347`. Line references below refer to this immutable object. This is a nonauthor reconstruction of that object's existing argument, not a new C repair or a proof of the original problem. The findings and scope are frozen with FIRST_REPORT_002.

## 1. Exact proposition, hypotheses and dependency boundary

Conditionally suppose the original fixed-k,d, coefficient-one-plane Dirichlet scatterers form a strictly nested equal-data pair, with the entire inner closure in the outer material. Keep the actual inner density q, the distinct actual outer density q_+, both conjugate phase data, and the component selected in M004. Let nu:S->C be that connected normalization, with the canonical holomorphic logarithm R. Then the proposition to check is:

There is no sequence of actual interior points s_j in this same S for which

    nu(s_j) -> (gamma(t0), conjugate(gamma(u0))),
    |R(s_j)| -> infinity,
    H_z(b) H_w(b) != 0.                                      (C1)

The last inequality is at the limiting finite base b. The original wall is smooth, not assumed analytic. No condition on arrival measure, a boundary path, or a global projection degree is added. The conclusion only gives a local bound over regular finite corners. In particular it is conditional on the nested configuration and does not change the original arbitrary-pair quantifier.

Bearing bodies: the original problem and physical source identity; R002 M004, GLOBAL_PRODUCT_SOURCE_GROWTH_002, INTERFACE_CHECK and N2b CHARACTERISTIC_BOUNDARY_JUMPS_001; the source-trace part of R004 LOCAL_SOURCE_CHART_003; the full R007 A002 reference and B003 splitting; B002 and its exact R1 first report; R007 A004 and its exact C004 first report/scope; and the new R008 A002 Sections 4–5 as reconstructed here. The current A004 body and phase note are audit objects. The old C mass theorem, its nineteen premises, MAIN005 jets, and C's earlier author calculations are not premises. The old reports provide scope information; all mathematical steps used below are reconstructed.

## 2. Actual fields, all source terms and the two phases

Write G=C\cl(D_-), G* its conjugate, Omega=G x G*, kappa=k^2/4, and p(z,w)=exp(lambda z+eta w), lambda eta=-kappa. Positive arclength b(t)=gamma(t) has tau=b'(t), |tau|=1, and material-to-fluid normal -i tau. The actual zero extension satisfies distributionally

    (Delta+k^2)W=q delta_Gamma,
    W=p-Sq.

The sign follows by Green's formula on G: its outward normal is -nu_material and its Dirichlet trace is zero, so the boundary distribution is +q. Since the fundamental solution solves L Phi=-delta, p-Sq has the same source. Their entire homogeneous outgoing difference is zero. Consequently the interior identity Sq=p is available for the same q, without solving away any interior resonance.

Use the entire series

    J(v)=sum_m (-kappa v)^m/(m!)^2,
    E(v)=[i/4-(log(k/2)+EulerGamma)/(2pi)]J(v)
         -(1/(2pi))sum_{m>=1}(-1)^(m+1)H_m(k^2 v/4)^m/(m!)^2.

Here H_m in this one kernel formula is the harmonic number, not a history jet. The full kernel is E(v)-J(v)log(v)/(4pi). The conjugate phase uses E^c=E-iJ/2, p^{-1} and bar q. This follows by conjugating the actual physical field, not by imposing outgoingness on its conjugate. The exact Y_0 expansion was checked against [DLMF 10.8.E2](https://dlmf.nist.gov/10.8.E2); it is the existing special-function identity in the source proof, not a new regularity theorem.

Choose a0 strictly inside D_- and normalized logs of (z-a)/(z-a0), and of their w counterparts. Their winding vanishes since each exterior loop winds equally about a and a0. Thus the original source gives, on its actual logarithm cover,

    U=V-H L/(4pi),      U#=V#-H# L/(4pi),
    exp L=(z-a0)(w-bar a0)=:P_amb,
    H=-int_Gamma J((z-a)(w-bar a))q(a)ds,
    H#=-int_Gamma J((z-a)(w-bar a))bar q(a)ds.           (C2)

V contains p, the complete E integral and both additive normalized log integrals. V# contains their exact conjugate-phase counterparts. No terms are deleted on taking a derivative or changing a reference. H,H# are entire and solve (partial_z partial_w+kappa)H=0, as follows by substituting the J series. Define D=V H#-V# H on Omega.

## 3. Rebuilding the M004 component and logarithm

The original far field F is not zero: otherwise exterior Rellich uniqueness makes s zero and the nonempty wall requires p=0, impossible since |p|=1. Rellich here concerns only the outgoing scattered field. It can also be read from its outgoing cylindrical expansion on a circle containing the obstacle: zero far-field Fourier coefficients kill every outgoing Hankel coefficient, followed by connected continuation.

For the actual compact source, the fixed-order positive-real expansion

    J_0(t)=sqrt(2/(pi t)) cos(t-pi/4)+O(t^(-3/2))

gives

    H(r theta)=[A(theta)e^(ikr)+B(theta)e^(-ikr)]/sqrt(2pi kr)
                   +O(r^(-3/2)),
    A=e^(-i pi/4)F(theta),  B=e^(i pi/4)F(-theta).       (C3)

The error is uniform on the compact source because |r theta-y|=r-theta.y+O(1/r). The fixed order, positive argument and remainder conditions are those of [DLMF 10.17.E3 and 10.17(iii)](https://dlmf.nist.gov/10.17). The fields use the problem's two-dimensional normalization throughout.

If D vanished identically, its physical trace would give U bar H-bar U H=0. With c=d.theta, multiplying by sqrt(2pi kr) leaves coefficients of the four frequencies c-1,c+1,1-c,-1-c, with error O(r^(-1/2)). These are distinct for c outside {-1,0,1}. Averaging against each exponential over [T,2T] makes each coefficient zero; cross averages are O(1/T). Continuity then makes F zero everywhere, a contradiction. Hence D is not identically zero on connected Omega.

The angular J_0 representation yields

    H(x)=(1/(2pi))int_S1 exp(ik omega.x)F(omega)domega.

The distinct actual outer source has the same F, so Fubini gives

    int_Gamma+ q_+ bar H ds=-||F||^2/(2pi)<0.            (C4)

Thus some outer-wall arc has H nonzero. It specifies the original component. No identification of the two densities or of inner annular fields with an outer interior zero field occurs.

For completeness the outer zero wall has an actual analytic common-zero germ. It lies inside G_-. A nonzero real projection of U is analytic there. Its first nonzero homogeneous Taylor polynomial at a zero is harmonic, with simple angular zeros. Write both halves of the smooth regular curve as x0+t omega(t), using a signed radius t. The analytic implicit theorem applied to t^{-m}h(x0+t omega(theta)) makes its direction theta(t) analytic, including at a critical field zero. This is the full signed-radius argument of INTERFACE_CHECK; it is not applied to the inner source wall. Complexification gives the common-zero germ of U and U# used in M004.

A proper holomorphic equation D=0 has locally finitely many reduced curve branches. One can see the required normalization fact locally by a transverse projection, a contour root-count polynomial, removal of repeated factors, and a punctured parameter disk avoiding the remaining discriminant. Its finitely many root branches have finite permutation monodromy; a finite power substitution makes a branch single-valued. Bounded roots extend across the puncture. These branch disks give the normalization. On smaller ambient neighborhoods their inverse images are finite unions of compact subdisks; a finite cover of an ambient compact gives properness there. This local construction supplies no finite degree for a global coordinate projection. It is a reconstruction of M004's curve construction in the present two-dimensional complex domain; no three-dimensional field result is used.

Take the global irreducible component C containing the selected germ and its connected normalization S. Since H is nonzero on the selected germ, H o nu is not identically zero. On S put R=4pi V/H initially meromorphically. The zero set of H o nu is discrete; its complement is connected by detouring a path around finitely many points in its compact neighborhood. On the physical starting germ exp R=P_amb o nu, so the identity theorem extends this equality to that complement. Near a possible pole in a local coordinate t,

    R'=(P_amb o nu)'/(P_amb o nu).

The right side is holomorphic and P_amb never vanishes in Omega. A pole of R would give a pole of R' and is impossible. Hence R is holomorphic on all S, exp R=P_amb o nu, and both full fields vanish at the canonical lift. The second identity follows from D=0 off the discrete zeros and then extends. Properness over a compact K in Omega therefore bounds R on nu^{-1}(K).

These are all the M004 conclusions used below. End classifications, old corner mass claims and punctured infinity arguments are not used.

## 4. Source regularity and the actual characteristic histories

With the fixed arclength cut a_*=b(0)=b(T), retain

    ell_z(t;z)=log(z-a_*)+int_0^t b'(s)/(b(s)-z)ds,
    ell_w(t;w)=log(w-bar a_*)+int_0^t bar b'(s)/(bar b(s)-w)ds.

The source formula is Core+Z^sigma+W^rho: Core=p-int E J-independent-density term (that is p-int E(t_s)q(s)ds), Z=(1/(4pi))int J ell_z q, and W=(1/(4pi))int J ell_w q. The second phase uses E^c and bar q. Logs occur additively, with no product of two singular logs. Both source branches and all endpoints are fixed, away from the local cut after refinement.

The source increments give the exact side jumps

    [U]_(z:e-i)=-i A_t[q]/2,
    [U]_(w:e-i)=+i A_u[q]/2,
    A_t[f](z,w)=int_t^T J((z-b(s))(w-bar b(s)))f(s)ds.  (C5)

For either phase U^ii=0 on D_- x D_-*. Its equality on the physical interior diagonal extends by the real Taylor uniqueness argument in two independent characteristic variables. This algebraic source identity is used only to prove the decomposition; it does not prescribe a zero analytic continuation of the exterior field.

Each fixed finite derivative of the fixed reference has continuous one-sided traces on a product source chart. A local differentiated log integral has Cauchy singularities. Subtract the smooth source value, or a sufficiently high Taylor polynomial, at the nearest contour point; the remainder has an integrable differentiated kernel. Higher pole powers can also be transferred to smooth source coefficients by integration by parts, using b' nonzero and a local cutoff. The cutoff/remote terms are regular and retained. The other field variable is an entire compact parameter in each of the two additive integrals. This proves the needed local uniform finite-derivative bounds, including simultaneous source-face limits. It proves no analytic or factorial bound for the original smooth source.

B003's extension can be reconstructed without a theorem about analytic source walls. Core+Z^i=-W^i on D_- x D_-*. The two sides define a common holomorphic function T_f on (D_- x C) union (C x D_-*). At interior centers take a radius r in the respective interiors. Its common Taylor coefficients obey, for every R,

    |a_mn| <= min(M1(R)r^(-m)R^(-n), M2(R)R^(-m)r^(-n))
           <= sqrt(M1(R)M2(R))(rR)^(-(m+n)/2).

For any desired finite polydisk choose R larger than its squared radius divided by r. The series converges there, so T_f is entire. Identity on the original connected sets gives

    X_f=T_f+W_f^e,    Y_f=Core_f+Z_f^e-T_f,
    U_0=X_f+Y_f.                                         (C6)

X_f is entire in z with w on its actual exterior logarithm cover. Y_f is entire in w on the z cover. The preceding one-sided log estimates for W_f^e are uniform on compact z sets, also after fixed z derivatives. This specifically supplies the uniform bounds at the second, only smooth, wall in Section 5 of the new proof. Initial normalization and integer increments remain those of the source: a refined shift (a,b) changes X,Y by iaB_f/2, ibB_f/2, with B_f=A_0[f]=-H_f.

At an actual fixed mixed collar, keep its prescribed integer nu_arr and define the full frozen-field history

    F_f(t;xi)=X_f(xi)-i A_t[f](xi)/2+i nu_arr B_f(xi)/2.

It is holomorphic on a fixed full bidisk around that one mixed point, differentiable in t in its sup norm, and satisfies

    partial_t F_f=(i/2)J((xi1-b)(xi2-bar b))f(t),
    F_f(t;b(t),phi(b(t)))=0.                              (C7)

The vertical identity F_f(t;b(t),w)=U_arr(b(t),w) holds for every w in the actual exterior transverse disk. Differentiating it tangentially and then at fixed field variables gives

    F_f,w=(U_arr)_w,
    F_f,z=(U_arr)_z-i f/(2tau).                           (C8)

In particular P_j of the new proof is the fixed-end F_q,z, not merely (U_nj)_z. The remote integral, E/Ec, plane, logarithms and whole-wall period are part of F and its initial state throughout.

## 5. High-layer graph, orientation and component preservation

Assume (C1). Choose one sufficiently small full corner chart and a holomorphic L0 with exp L0=P_amb. Set u=V-H L0/(4pi), v=V#-H#L0/(4pi). These are the complete fixed references, with the one-sided regularity just proved. At actual S points,

    n=(R-L0)/(2pi i) in Z,
    u-inH/2=0,      v-inH#/2=0.                           (C9)

L0 is bounded, hence |n_j| tends to infinity. Select distinct nonzero integers. Bounded u,v imply H(b)=H#(b)=0. On each connected path portion in this chart n is a continuous integer and remains the actual one.

Extend the reference functions smoothly only for the real implicit construction. The equation H+2iu/n_j=0 then has a unique nearby real-smooth root w=phi_j(z); at the limit the derivative in w is invertible because H_w(b)!=0. On a fixed smaller rectangle phi_j converges in C^1 to the simple holomorphic H-zero graph phi_0. On the true fluid-product portion the original equation is holomorphic and the root is its genuine holomorphic root. No exterior field equation is asserted on an artificial continuation across either wall.

Let Z(t,r)=b(t)-ir tau(t), r>0 on the true z fluid side. Let a_j(t,r) be signed distance of phi_j(Z(t,r)) to Gamma*, positive on G*. With

    lambda0=-H_z(b)tau(t0)/(H_w(b)bar tau(u0)),

direct pairing with the conjugate outward normal i bar tau gives

    (a0)_t=Im lambda0,   (a0)_r=-Re lambda0.              (C10)

If Im lambda0 is nonzero, the map (t,r)->(r,a_j) has a uniformly invertible real Jacobian on a fixed small chart. Its inverse maps a fixed connected positive quadrant into the actual graph domain and contains the actual starting point for all large j. A fixed positive target (epsilon,epsilon) yields graph points in one compact subset of Omega. If lambda0 is negative real, a_j increases with r, and a connected epigraph r>max(0,threshold_j(t)) likewise contains both the actual starting point and a common fluid strip. In both cases the propagation argument below carries both zeros and the same integer to that compact, contradicting bounded R there. Since lambda0 is finite and nonzero, only lambda0>0 real remains.

Here is the propagation justification needed also for the next section. On an actual S germ the first equation has nonzero w derivative; its image is a one-dimensional analytic subset of a smooth graph, hence an open graph germ. It belongs to the selected reduced determinant component. On a connected actual graph domain, the second phase vanishes on that germ and thus everywhere by the one-variable identity theorem. The connected graph remains in the same component. At a determinant crossing the chosen graph germ fixes the normalization branch: two different reduced local branches cannot both be that single smooth graph. Locally the lift is unique, and on the strip domains below it continues along the whole connected graph. Where H is nonzero its canonical R is L0+2pi i n_j by (C9); it remains so by continuity at isolated zeros. If H were zero on an open graph germ belonging to S, H|S would be identically zero already. This is a contradiction, not a permissible branch switch.

Thus the smooth extension is only a device for uniform real graph coordinates. Membership in S and the integer are paid on the genuine holomorphic portions. This reconstructs lines 197–203, rather than assigning physical significance to the extension.

## 6. Every possible first exit and the fixed open interval

In the surviving positive case, shrink to make (a_j)_r<-c<0 uniformly. A real implicit solve for a_j=0 gives a smooth thickness ell_j(t), converging in C^1 to ell_0 with ell_0(t0)=0. The true product portion is exactly

    D_j={Z(t,r): |t-t0|<delta, 0<r<ell_j(t)}.            (C11)

Choose the r ceiling rho and then delta sufficiently small that ell_j<rho/2 throughout for all large j. Choose the w chart larger than every graph value over the closed z rectangle. Finally keep a fixed physical anchor outside this small corner chart. These are fixed choices before taking the tail; a fixed anchor in Omega has positive distance from the limiting corner.

Connect each s_j to the anchor by a continuous path in S. A Riemann surface is locally path connected, so connected S has this property. The path's compact image lies in Omega; it cannot meet either source face. Before first exit the integer is n_j and the first equation confines its base to the unique graph. The w edge is excluded by the graph margin. The r ceiling is excluded by (C11). There is no extra internal branch exit, because the selected normalized branch is the unique smooth first graph. Consequently the first exit is through t=t0-delta or t=t0+delta.

Select an infinite subsequence with the same exit side, say right. Its initial tangential coordinates t_j tend to t0. The continuous t coordinate along the path assumes every value between t_j and t0+delta. At every such value there is a point with 0<r<ell_j(t). Hence for each compact J inside I=(t0,t0+delta),

    ell_j>0 throughout J for every sufficiently large j. (C12)

This is an entire interval assertion, not a positive-measure assertion. No lower bound uniform in j for ell_j is obtained or needed. A component between two interior zeros of ell_j could not reach the outside anchor through any of the permitted edges and is excluded for the component containing s_j.

Uniform convergence gives ell_0>=0 on I. If ell_0(t1)>0, choose a fixed r1 with 0<r1<ell_0(t1). All large-j points over Z(t1,r1) stay in a common fluid compact. The interval component of {ell_j>0} connecting t_j to the right edge contains t1. Its strip is connected (indeed homeomorphic to an interval times (0,1) by r/ell_j(t)), so the propagation in Section 5 places these points on the same S with R=L0+2pi i n_j. Properness gives a contradiction. Therefore

    ell_0=0 on I,
    phi_0(gamma(t))=bar gamma(u(t)),
    u'(t)=-H_z tau/(H_w bar tau(u(t)))>0.                (C13)

Every large j on any fixed smaller J has an actual smooth mixed collar at r=0, with its second coordinate strictly inside G*, not on its wall. Both equations and the original integer are inherited by limits of that actual graph. phi_j' is nonzero after shrinking, because H_z,H_w stay nonzero. This proves the open-interval input required later.

An abstract diagnostic shows why one must not skip the path argument. For upper z and lower w half-planes, H=w-z and u=1/2 give roots w=z-i/n with genuine domains 0<Im z<1/n. They have no common fluid compact. This first-equation model does not have the actual two phases, determinant, canonical connected S or source identities and is not a physical counterexample. It refutes only the shortcut from positive narrow thickness to a common fluid compact. The frozen proof uses the fixed outside anchor, then (C12), and later a different analytic-domain comparison.

## 7. One analytic source point, all original layers and the exact common domain

Assume one t* in I has analytic actual arclength geometry and both actual density traces. This premise will be supplied by a single fixed layer, not by a uniform regularity theorem. Fix its positive radius first. Select J compactly inside I and that radius, with t* interior. Then choose a full z disk Dz about b*=gamma(t*) and a disk Dw about c*=bar gamma(u(t*)), with connected true exterior cap W+=Dw intersect G*. The second wall remains only smooth.

Let t(z) be the inverse of the analytic source parametrization. Define, for each phase,

    u_ext,f(z,w)=X_f(z,w)-i/2 int_{t(z)}^T
          J((z-gamma(a))(w-bar gamma(a)))f(a)da
          +i nu_ref B_f(z,w)/2.                          (C14)

The path first traverses a short complex segment within the proved source neighborhood, then the unchanged real remote arc to T. The analytic continuations of bar gamma and bar q mean continuations of their original traces, not pointwise conjugation at complex arguments. X_f retains the entire regular source part through (C6). nu_ref is the fixed comparison integer of the original reference logs. On the connected true exterior overlap, the source reference and L0 differ by a constant integer; no integer is chosen anew for a layer or a root.

For each exterior w, (C5) makes the trace of (C14) on the z-source interval equal to the complete u or v with that fixed reference correction. Their difference is holomorphic on the exterior z cap, continuous to the edge, and zero there. Gluing this difference to zero across the smooth arc and using Morera proves it is zero on the exterior cap. Thus u_ext,v_ext agree with u,v on a nonempty OPEN product inside the original Omega. In particular

    D_ext=u_ext H#-v_ext H = D on that actual open set.   (C15)

Formula (C14) is holomorphic on Dz x W+. It and fixed z derivatives are uniformly bounded on smaller Dz up to the w source edge: X_f has exactly the uniform entire-z/one-sided-w bounds of (C6), the complex endpoint portion has compact analytic data, and the retained remote and period terms are entire. Neither analyticity of the second wall nor analytic continuation in w across it is assumed.

Now use H_z!=0. On a smaller product factor H=(z-chi_0(w))a_H with a_H separated from zero and chi_0 inside a smaller Dz. On a fixed-radius circle around chi_0(w), uniform lower bounds for H and uniform upper bounds for u_ext give, for every sufficiently large |n_j|, one simple root

    H(chi_j(w),w)+2i u_ext(chi_j(w),w)/n_j=0,
    chi_j -> chi_0 uniformly on W+.                     (C16)

The contour count equals one including multiplicity, so the root is simple and holomorphic in w; the local roots agree globally by uniqueness. Constants here concern one fixed extension (C14), not a family of shrinking B002 radii.

It remains essential to connect every large j to this domain. From (C12) form the ACTUAL points

    z_j*=Z(t*,ell_j(t*)/2),  w_j*=phi_j(z_j*).            (C17)

They are in Omega on the same S and on the same integer as the original s_j, by the connected strip argument. They tend to (b*,c*) and therefore lie in the fixed Dz x W+ for all large j. A small actual graph patch around each point projects biholomorphically, since phi_j'!=0, to a nonempty OPEN set O_j in W+. The root (C16) equals the actual inverse graph there. Both phase equations vanish on O_j, so the identity theorem on connected W+ gives

    D_ext(chi_j(w),w)=0 for every w in W+.               (C18)

The O_j may be pairwise disjoint and may shrink without a lower size bound. Their role is to start an identity for each j separately. A common w is chosen only after these identities hold on the common connected domain.

Precision about lines 270–276: the raw s_j still approach b; they need not enter Dz about a different b*. What enters is the sequence (C17) obtained on their original connected graph portions, with the same n_j. The frozen text constructs precisely these points at lines 264–268. Its phrase “tail of that original sequence” is justified in this transported-family sense, not as literal convergence of the unchanged base points to b*. No added assumption or new repair is required.

## 8. The two infinite-root alternatives exhaust the comparison

Set f(w)=u_ext(chi_0(w),w), holomorphic on W+.

If f is nonzero somewhere, it is nonzero on a nonempty open W0. At fixed w in W0, roots chi_j for distinct n_j are distinct: equality in (C16) for two integers forces u_ext=0 and H=0, hence the root is chi_0 and f(w)=0, contradiction. Infinitely many distinct roots accumulate at the interior point chi_0(w) of Dz. Equation (C18) makes D_ext identically zero in z for this w. This holds for all w in W0, hence on the connected product by holomorphic identity. By (C15), D vanishes on an actual open subset of Omega and then on Omega, contradicting Section 3.

If f is identically zero, holomorphic division gives u_ext=H a. This quotient is uniformly bounded up to the W+ edge: divide u_ext(z,w)-u_ext(chi_0(w),w) by z-chi_0(w) using its uniformly bounded z derivative on a convex smaller disk, then divide by the uniformly nonzero a_H. For sufficiently large |n_j|,

    H+2i u_ext/n_j=H(1+2i a/n_j),   |2a/n_j|<1.

On the original actual graph patch over O_j, H=0. Its lift is an open patch of the original S, so H|S is identically zero, again contradicting Section 3. This second alternative cannot be discarded merely because infinitely many roots might coincide; it handles precisely that case.

Thus ONE analytic actual source point in I, with its own fixed positive radius and both actual density extensions, contradicts the hypothesized family. This proves the comparison lemma with the required quantifier order. It gives no zero-mass theorem and does not enlarge S or replace its original measure.

## 9. Rebuilding the nondegenerate continuation and the Delta split

For a fixed actual mixed collar let X(z)=(z,phi(z)), v_g=phi', F=(F_q,F_barq), and L=DF(X)(1,v_g)^T, with F's endpoint held fixed in DF. Equation (C7) gives

    (q/tau,bar q/tau)^T=2iL,
    det DF=-i(qB-bar q A)/(2tau)=-i Delta/(2tau),
    A=F_q,w, B=F_barq,w.                                (C19)

Reflect coefficients only: C(eta)=overline(F(bar eta)), Y=(bar b,bar phi(b)). This reflection does not swap the two field coordinates. Conjugating the actual source derivative swaps the two density components, by Pi, and changes the sign of i. After division by the SAME tau in both components the exact state system is

    F_z(xi)=-J((xi1-z)(xi2-Y1))L,
    C_z(eta)=+J((eta1-Y1)(eta2-z))Pi L,
    Y_z=-[DC(Y)]^{-1}Pi L.                              (C20)

At the initial actual state DC(Y)=overline(DF(X)), so Delta!=0 supplies the inverse. Use full fixed field bidisks, with roots a positive distance delta inside them, and H-infinity histories. Cauchy's formula bounds derivative evaluations, and their changes with the root, by constants times delta^{-m} times the sup norm. Entire J and its state derivatives are bounded on these bounded bidisks. Matrix inversion is analytic and Lipschitz on a small state ball. No whole-space differentiation operator is claimed bounded.

On a small simply connected smooth exterior cap, bounded holomorphic integrands have primitives normalized at the boundary base point, of norm at most C rho times the integrand norm. This follows by short quasiconvex interior paths and continuous limits to the edge. Picard contracts if C rho times the Lipschitz constant is less than one and preserves the state ball when C rho times the vector-field bound is less than its radius. The trace solves Z_t=tau G(b(t),Z). The actual full histories and Y solve this same real-parameter equation on a whole source interval with the same initial data. Real ODE uniqueness in both directions gives the actual reflected boundary values.

Set sigma_0=Y1. On the edge sigma_0(b)=bar b and sigma_0'(b)=bar tau/tau!=0. On a smaller quasiconvex cap its derivative is close enough to its nonzero base value to make it injective up to the edge. The anti-holomorphic map bar sigma_0 fixes the edge and reverses its normal; its inverse covers an opposite-side neighborhood. There define sigma_i(z)=overline(sigma_0^{-1}(bar z)). Matching continuous traces glue by Morera. The resulting full holomorphic sigma gives a nonzero holomorphic coordinate real on the source wall and thus analyticity of that same wall. The function overline(Y2(bar sigma(z))) on the other side similarly extends the same phi.

After phi and v_g extend, (C20) has full-disk holomorphic coefficients. Its full-disk Picard solution agrees with the exterior one by the same boundary-cap uniqueness. Choose T=(sigma')^{-1/2} with the original tangent sign. Then 2iT L_1 and 2iT L_2 extend q and bar q. This reconstructs B002's density conclusion as well as its graph conclusion; it does not rely on a point-independent radius or an analytic boundary theorem imported without proof.

For the high-layer family fix any compact J inside I. Each sufficiently large j has an actual collar throughout J. If Delta_j is nonzero at any point in its interior, (C20) gives one analytic source point with both actual densities. Sections 7–8, applied to a further tail of the original family, contradict it. Therefore, separately for every sufficiently large j,

    Delta_j=0 throughout the interior of J.             (C21)

The quantifiers are: fix J, obtain its tail, then test any j in that tail and any point. This neither assumes holomorphy of Delta on a disk cover nor turns a measurable set into an interval.

## 10. The original unit plane and every open-arc denominator

If q vanished on an open source arc, the actual U would have zero Dirichlet and Neumann data. Its local zero extension across the smooth arc has no distributional boundary source and solves the constant-coefficient equation. Interior analytic regularity and uniqueness then make U zero on connected G, contrary to its unit plane at infinity.

If q!=0 and bar q=cq on an open arc, apply the same argument to U#-cU. The result on physical G is U#=cU. For x=s d+t d_perp, take |t| to infinity with any fixed real s. Both actual scattered remainders tend to zero, including the conjugated one. Thus e^(-iks)=c e^(iks) for every s, impossible for fixed k>0. This uses one plane and its conjugate; it does not add an illumination.

There is consequently a smaller open subarc where q!=0 and d(bar q/q)/dt!=0. Existence follows from continuity and the elementary fact that a C^1 function with identically zero derivative on an interval is constant; no null-set assertion is used.

Uniform one-sided reference bounds and graph convergence give, on a fixed compact subarc,

    A_j/n_j -> -iH_w/2,
    P_j/n_j -> -iH_z/2,
    phi_j' -> -H_z/H_w,
    P_j=(U_nj)_z-iq/(2tau).                             (C22)

All limits are on the limiting correspondence (C13). H_z,H_w stay nonzero, so A_j,P_j,v_j are nonzero for every sufficiently large j. The endpoint correction is finite and remains explicitly in P_j. Equation (C21) gives h_j=B_j/A_j=bar q/q, whence B_j and h_j'=tau^{-1}d h_j/dt are nonzero on the selected subarc. The quotient is the boundary trace of the actual exterior holomorphic graph ratio; (C8) identifies it with the fixed-history ratio. It is not h_ent from division of H# by H.

Fix ONE sufficiently large layer now. At its mixed point the other coordinate is strictly exterior, so its full field bidisks and nonzero denominators have positive margins, however small. This supplies every hypothesis of the OPEN Delta-zero, P!=0 sector of R007 A004: an actual open interval, q,A,B,v,h' nonzero, and P!=0. The P=0 sector, measurable flatness claims and old exceptional-set theorems are unused.

## 11. Rebuilding the OPEN rank-one history and the new density addendum

Keep the first two equations of (C20), without its singular matrix inverse. h=h_j,h',phi,v_j are known exterior holomorphic functions, smooth to the source edge. At Y define

    R_c=C_1,eta2,
    T_c=C_2,eta2eta2-h^{-1}C_1,eta2eta2,
    P_c=C_1,eta1.

Since h=bar q/q has modulus one on the WHOLE interval, the reflected identity is C_2,eta2-h^{-1}C_1,eta2=0. Differentiate it along z, including the varying h. Its explicit state eta2 derivative contains eta1-Y1 and vanishes at Y. Its field mixed derivative equals -kappa(C_2-h^{-1}C_1)=0 there. Thus

    Y2'=-h' R_c/(h^2 T_c),
    Y1'=(-L_2-R_c Y2')/P_c.                             (C23)

The second equation differentiates the actual C_1(Y)=0, retaining its +L_2 source term. To verify denominators, the moving w derivative of F has zero endpoint contribution and zero mixed field contribution at its root. Hence

    A_t=tau v F_q,ww,    B_t=tau v F_barq,ww,
    F_barq,ww-hF_q,ww=A h'/v,
    T_c=overline(Ah'/v)!=0,    P_c=bar P!=0.             (C24)

This recovers the exact old OPEN theorem, with its stated hypotheses. It does not differentiate an interval identity that is available only at one point. The known h^{-1} is legitimate on the smaller cap since h is nonzero at the boundary base point.

First and second derivative evaluations in (C23) are bounded on the same fixed bidisks as before. Shrink the state ball to keep h,T_c,P_c nonzero. The right side is holomorphic and locally Lipschitz in the full histories and Y. The boundary-cap Picard argument of Section 9 applies. Actual states satisfy it on the entire open arc; real-parameter uniqueness gives Y1(b)=bar b and Y2(b)=bar phi(b). Reflection then constructs the same sigma and same graph continuation. The field Helmholtz equations are preserved because the entire J right sides solve them. If one checks reflected zero constraints off the edge, they follow by continuous-trace Morera uniqueness from their actual zero values on the entire edge. No extraneous constraint is imposed on arbitrary nearby states.

The new density addendum in lines 366–378 is necessary for the chosen comparison. It can be checked directly. On the opposite side r(z)=bar sigma(z) maps into the original exterior cap. The formula

    h_i(z)=1/overline(h(r(z)))

is holomorphic and nonzero there. On the wall its trace is 1/bar h=h, since |h|=1. Morera therefore extends h, and then h', to a full disk. phi and phi' already extend. The same full-history ODE (first two lines of (C20), plus (C23)) now has full-disk holomorphic coefficients and the same nonzero denominators. Full-disk Picard uniqueness matches the earlier exterior solution. Its F is the analytic continuation of the ACTUAL history, because boundary uniqueness had already identified that history on the entire source interval.

At the wall sigma'=bar tau/tau=1/tau^2. Choose the nonvanishing analytic square root T=(sigma')^{-1/2} agreeing with tau at the base point; continuity fixes its sign on the smaller arc. Then

    q_an=2i T L_1,    barq_an=2i T L_2                    (C25)

agree with the original two densities by (C19). They are holomorphic functions, not values related by pointwise conjugation at arbitrary complex points. The primitive t(z) with derivative 1/T and original source origin satisfies d[t(b(t))]/dt=tau/T=1. Its inverse supplies the original analytic arclength parametrization, with its orientation unchanged. Also bar gamma continues as sigma composed with gamma. Thus every datum used in the complex endpoint of (C14) is now paid for the SAME actual source.

Section 8 forbids this analytic point under the alleged family. The resulting contradiction establishes the candidate implication (C1) at the audited scope. No new C repair was needed in this reconstruction; Section 7.4 is already present in the frozen author object.

## 12. Local bound and arrivals: the precise consequence

If R were unbounded over every sufficiently small neighborhood of a fixed regular corner b, choose an actual point within distance 1/j with |R|>j. That is exactly a sequence forbidden by (C1). Thus R is bounded over one such neighborhood, on the original S. Since L0 is bounded there, the actual integers are bounded as well.

Finite mixed arrivals near that base inherit the integer bound by approximating each arrival on its original interior tail, where the same finite local integer occurs. This is not a new arrival surface and uses no changed angular measure. The argument does not estimate the mass of any bounded-layer class and does not even need mu for its local conclusion. Critical corners or infinity cannot be included by compactness without a separate theorem.

## 13. Shared entire branch, phase locking and the preserved PDE failure

This is a separate check of lines 88–143 and the phase note, not an input needed to skip the interval proof. At each actual interior graph point P_j, differentiate the second equation H#+2iv/n_j=0 along the first graph any fixed number m of times. Implicit differentiation of the first equation expresses its finite graph jets through finite derivatives of H,u and a denominator tending to H_w(b)!=0. The complete one-sided smooth bounds make these jets converge to those of phi_0. For each fixed m the differentiated v/n_j term tends to zero. Therefore every Taylor derivative of the HOLomorphic function H#(z,phi_0(z)) is zero at b_z. This limiting function, not the original smooth source, is analytic. It vanishes as a germ and holomorphic division gives

    H#=h_ent H.

No convergence of an infinite source-jet series is being asserted. On the local whole I one may shrink the chart so the same simple division is valid. At actual graph points W=v-h_ent u=0 follows from the two equations; the corresponding source traces and their limits also vanish on the forced interval.

Under the same hypothetical family, (C21) and (C22) give

    0=lim Delta_j/n_j
      =-i/2(q H#_w-bar q H_w).

On H=0, H#_w=h_ent H_w and H_w!=0, so

    q(t)h_ent(gamma(t),bar gamma(u(t)))=bar q(t).         (C26)

This is the asserted first-endpoint phase locking. It follows from actual Delta_j identities and complete reference bounds. It is not inferred from the source jump of W being zero, and it makes no statement about all H-zero branches or the other endpoint. At q!=0 the holomorphic a(z)=h_ent(z,phi_0(z)) has unit modulus on the actual source arc. The original-plane argument makes it nonconstant on that arc, so at some point a'!=0. Its local inverse maps a circle arc to the same wall, giving the phase note's geometry-only consistency check. This alone does not supply the density extension used in Section 7; (C25) does.

The quotient PDE must retain all product derivatives. From Lc H=Lc H#=0,

    H h_zw+H_w h_z+H_z h_w=0,
    d[h(z,phi_0(z))]/dz=-2(H_z/H_w)h_w on H=0,
    Lc(U_n#-hU_n)=-(h_z(U_n)_w+h_w(U_n)_z+h_zw U_n).    (C27)

The right side is independent of n by the first equation, but neither its universal vanishing nor its universal nonvanishing has been proved. It has not been discarded. The first failed shortcut remains precisely

    W=0 on a common zero branch
       ==> Lc W=0 AND zero Cauchy data.                  (FAIL-003-PDE)

A zero trace is not a normal derivative. Even adding homogeneity does not make the derivative zero: the abstract Helmholtz solution sin(kx) vanishes on x=0 and has normal derivative k there. This is an elementary nonphysical countertest to the shortcut, not an original-source counterexample. The stronger assertion of homogeneity in this problem also requires eliminating the displayed forcing, which the quotient relation has not done.

From the full jumps (C5), h being a single entire local quotient,

    [W]_z=-i(A_t[bar q]-h A_t[q])/2,
    [W]_w=+i(A_u[bar q]-h A_u[q])/2.

At the compatible corner,

    W(P_tu)=i/2 int_u^t J(t_a(P_tu))[bar q(a)-h(P_tu)q(a)]da.

A complete extra turn contributes zero to this residual since H#=hH; the separate U_n equations still retain n. For a zero trace along the forced correspondence u=u(t), lambda=u'>0, differentiation gives

    0=r_t-lambda r_u
      +int_u^t [tau(t)J_z+lambda bar tau(u)J_w](bar q-hq)da
      -(d h(P_tu)/dt)int_u^t Jq da,
    r_t=bar q(t)-h(P_tu)q(t),
    r_u=bar q(u)-h(P_tu)q(u).                            (C28)

Both endpoint kernels are J(0)=1. Phase locking (C26) cancels the first endpoint on its qualified interval; it does not cancel the second endpoint or the displayed integrals. All remote arcs, kernels and field derivatives remain. A003's phrases claiming “nonzero forcing” and the log's categorical nonhomogeneity are thus correctly withdrawn in A004. Their old bytes remain as failure evidence; no universal nonvanishing theorem is adopted. The complete ph body forcing is also unchanged.

## 14. First unsupported arrow, coverage and reproduction

Within the frozen A004-R implication and the qualified source-phase/PDE claims reconstructed above, no unsupported implication was found. This is an AUDIT_FINDING_ONLY for one fixed candidate, not an external verifier result, Lean certificate, full-target proof or root adoption. The literal transported-family distinction in Section 7 is recorded to prevent a later radius misuse; the author already supplies the connecting points and paths, so it is not a reviewer-added repair.

The single first open arrow toward the assigned larger target is:

    this regular finite-corner high-layer bound, together with the full
    original source and actual returns/cuts, excludes positive ORIGINAL
    mu mass of the regular mixed Delta!=0 arrival class.

That implication is not paid here. Bounded-layer actual collars remain possible within what is proved; critical corners, infinity and other ends also remain outside this local exclusion. M, general N2, X2 and the original fixed-k,d uniqueness theorem remain unproved. No full blueprint is available or submitted.

Reproduce in this order: hash the fixed object and dependency bodies; rebuild (C2)–(C8); obtain the actual logarithm and ambient-compact bound; check both signs in (C10); enumerate every first-exit edge before deriving (C12); fix t* and its radius before (C17); obtain each separate OPEN O_j before using the connected W+ identity; split f!=0 and f identically zero; check (C19) and the endpoint P term; pay all open-arc denominators from (C22); match actual boundary histories before either reflection; and verify (C25) in the original arclength coordinate. Then check the separate conditional phase limit and all terms of (C27)–(C28). No numerical or physical search is used.

The generic native theorem search returned no applicable strengthening and contributes no imported theorem. Only the pre-existing explicit DLMF special-function formulas were checked against their primary pages. All other local arguments above are elementary reconstructions of the frozen source, curve, implicit, identity, and Banach contraction steps. No outside-workspace file, main proof, new review, model, agent, verifier, Goal, service or Git operation was used. The original T0 and hard deadline remain unchanged, and this role return does not end R008.
