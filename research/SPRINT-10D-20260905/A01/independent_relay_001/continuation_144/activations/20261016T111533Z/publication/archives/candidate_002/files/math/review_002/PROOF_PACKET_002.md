# Complete proof of T_Q_closed_cone

AUTHOR_RESEARCH; no verdict is asserted for this packet. The exact independent statement is STATEMENT_PACKET_002.md. Part I proves the actual all-contact geometry; Part II supplies the full original-root/field match and complete closed-cone continuation. Both complete new calculations follow verbatim, so no claim in a coordinator note is an imported premise. The complete reverse-strip proof reused in Part II is supplied under dependencies/C144001/.

## Part I: actual same-Q geometry

# A contracting swept-disk test for a Q apex with all contacts transverse

AUTHOR_RESEARCH. This is a new geometric argument, not covered by the native acceptance of review_001. It uses the actual D and the actual first empty disk. No genericity, regular-value choice, differentiability of a minimizing front, or independently loaded source is assumed. Coordinator011 and012 are preliminary inputs, not premises. No frozen bytes are changed.

## Proposed precise conclusion

Let Y_*=(z_*,b_*,i b_*) be the actual first-incidence point and B_* the unchanged full005 output ball. For every sufficiently small parameter neighborhood of (z_*,0), there is an apex Y_c on the SAME quartic Q, inside B_*, with the following properties. Writing R_c=Re Y_c, I_c=Im Y_c, B_c=|I_c|, e_c=I_c/B_c, its real planar disk

    E_c={v: e_c.(v-R_c)=0, |v-R_c|<=B_c}

has interior disjoint from closure(D), meets closure(D) on its circle, and EVERY contact v satisfies

    nu_D(v).(R_c-v)/B_c>0.                           (T1)

If the old disk already has no critical-plane contacts, Y_c=Y_* is allowed. Otherwise the construction below has z_c<z_* and a_c nonzero. This is an author proof candidate for the geometry only. Matching the full actual fields and using the disk in a forward source chain remain separate tasks.

## Exact dependencies and initial facts

The complete C143 packet005 proof, particularly its first-disk and strict-past-cone geometry, has been read. Its supplied disk E(z,0) is disjoint from closure(D) for rho<z<z_*. At z_* its open disk is disjoint from closure(D); all its contacts S with closure(D) are on its circle. S is nonempty and compact. These are actual first-incidence facts, not consequences of genericity. Complete002 supplies the finite first incidence in this strictly nested setting. The smooth embedded one-sided Gamma_D supplies the local material graphs used below. No field equation or assertion of T_QN is used in the geometric argument.

In the adapted real orthonormal coordinates,

    P(X)=X1^4+X1^2+X2^2+X3^2
                      +(X2^4+6 X2^2 X3^2+X3^4)/2-1,
    b(z)^4=(z^4+z^2-1)/2.

Set n=2z+4z^3, ell=2b+4b^3. Since z>b>0, n>ell>0. Indeed z^4-b^4=(z^4-z^2+1)/2>0.

## 1. The actual two-parameter disks and a uniform height estimate

Solve P(Y)=0 with

    Y(z,a)=(z+i beta(z,a), b(z), a+i t(z,a)),
    beta(z,0)=0, t(z,0)=b(z).

At a=0 the (t,beta) Jacobian of (Re P,Im P) is diag(-ell,n), so the real analytic implicit theorem gives this family on a rectangle near (z_*,0). Direct differentiation gives beta_a=-ell/n and t_a=0. Put

    R=Re Y, I=Im Y=(beta,0,t),
    F(z,a;v)=I.(R-v)=beta(z-x)+t(a-u),
    G(z,a;v)=|R-v|^2-|I|^2,
    E(z,a)={v real: F=0, G<=0}.

For an old circle point v=(x,s,0),

    F_a=b-(ell/n)(z-x)>=b(1-ell/n)>0.                (T2)

Choose a relatively compact neighborhood N of the WHOLE S and then a sufficiently small parameter rectangle. The bound F_a>=c>0 holds there. The equations F(z,H_z(v);v)=0 define a unique smooth H_z on N, with a uniform small range; shrink N if necessary. At every actual incidence in this neighborhood H_z(v)=a.

On F=0, a-u=-(beta/t)(z-x). Since beta(z,0)=0 identically in z, beta and beta_z are O(|a|). Consequently

    F_z=beta_z(z-x)+beta+t_z(a-u)=O(|a|),
    |partial_z H_z(v)|=|F_z/F_a|<=C |H_z(v)|.        (T3)

This estimate is for a fixed real source v. It is not an asserted derivative of an unknown minimizing front.

Define g_z(v)=G(z,H_z(v);v). At (z_*,v in S),

    grad_v H_z=I/F_a,
    grad_v g_z=2(v-R),

because G_a=0 on the old height-zero circle. These two nonzero vectors are orthogonal. They remain linearly independent near S after shrinking the rectangle and N. Thus (H_z,g_z,one tangential coordinate) are valid local coordinates there. Also a plane-critical point of Gamma_D is exactly a critical point of H_z restricted to Gamma_D, since grad H_z is proportional to I on its incidence plane.

All intersections of nearby E(z,a) with closure(D) are in N. To justify this localization, a contrary sequence of parameters tending to (z_*,0) and source points outside N has a convergent subsequence in the compact closure(D); its limit lies in E(z_*,0) intersect closure(D)=S, a contradiction. This is only localization of real geometric intersections, not arrival or boundedness of an analytically continued field.

## 2. The swept solid and its two endpoints

If every v in S is plane-regular, disk emptiness already implies(T1); the proof is in section4. Otherwise fix one plane-critical v0 in S. Choose sigma in {+1,-1} such that the material lies locally on the increasing side of

    h_z(v)=sigma H_z(v).

At v0, the tangent plane of Gamma_D is h_(z_*)=0. The material-side graph is C2 and has zero first derivative in the two tangent directions.

Fix M>C from(T3). Choose z_-<z_* sufficiently close that the entire construction stays in the above rectangle and Y stays inside B_*. For a small A0>0 define the explicitly prescribed function

    A(z)=A0 exp(-M(z-z_-)),  z_-<=z<=z_*,
    W_z=union_(0<=lambda<=A(z)) E(z,sigma lambda).   (T4)

Near all possible material contacts,

    W_z={0<=h_z<=A(z), g_z<=0}.                     (T5)

Choose A0 small enough that W_(z_-) is disjoint from closure(D). This is possible because E(z_-,0) is compact and disjoint from the compact closure(D), and the disks depend continuously on a. The same A0 can be decreased arbitrarily.

For EVERY sufficiently small A(z_*)>0, int W_(z_*) meets D. Here is the actual material test. At v0 choose a tangent vector w with dh(w)=0 and dg(w)<0; it exists by the independence above. Choose a vector m pointing into material with dh(m)>0. For small r>0, v0+r w+K r^2 m lies in D for a fixed sufficiently large K by the C2 graph. Its g value is negative and its h value is positive O(r^2); by choosing r sufficiently small it is strictly between0 and A(z_*). If needed increase K to make the leading h coefficient strictly positive. Thus the point is in D intersect int W_(z_*). This pays the endpoint for the chosen sign using the SAME material; no box-wide first-hit function is assumed.

The sets W_z are compact and continuously parameterized by a fixed compact disk times [0,1] (use lambda=A(z)theta and a smooth orthonormal frame for I-perpendicular). Therefore the set of z for which W_z meets closure(D) is closed. Its first point z_c satisfies

    z_-<z_c<z_*,
    W_z intersect closure(D)=empty for z<z_c.        (T6)

The strict upper inequality follows from the interior material intersection at z_*, which persists for nearby z. At z_c there is no point of D in int W_(z_c): such an intersection would likewise persist at smaller z. Every contact belongs to Gamma_D; an interior material point on a boundary face of W would have nearby interior W points still in D. The contact set is compact.

## 3. Excluding EVERY critical contact at this first swept-solid time

The bottom h=0 has no contact because z_c<z_* and E(z_c,0) is disjoint from closure(D). Suppose v is any plane-critical contact. If 0<h(v)<A(z_c), the local material normal changes h while a tangential radial move decreases g. This produces a point of D in int W_(z_c), a contradiction. Thus h(v)=A(z_c).

If the material is locally on the decreasing-h side at this v, the same inward radial move and a small material-side normal move give h<A and g<0, again a contradiction. Hence the only remaining possibility is material on the increasing-h side of the top face. This includes the corner g=0; a fixed source point alone is not sufficient there.

Let z_s=z_c-s. At the fixed v, h_(z_c)(v)=A(z_c)>0 and(T3) gives

    partial_z(h_z(v)-A(z)) at z_c
          >= (M-C) A(z_c)=gamma>0,
    h_(z_s)(v)-A(z_s)=-gamma_v s+O(s^2),
          gamma_v>=gamma.                           (T7)

At z_c choose w tangent to Gamma_D with dh(w)=0 and dg(w)=-1. Choose m into material with dh(m)>0. For a fixed L>0 and a sufficiently large fixed K>0, the C2 material graph gives

    v_s=v+L s w+K s^2 m in D,                       (T8)

for all sufficiently small positive s. Choose L large enough to dominate the O(s) change of g caused by z_s. Then

    g_(z_s)(v_s)<0,
    h_(z_s)(v_s)-A(z_s)=-gamma_v s+O(s^2)<0,
    h_(z_s)(v_s)>0.                                (T9)

The O(s) tangential displacement has NO first-order h cost precisely because the contact is critical. The necessary material normal displacement is O(s^2), and the change of dh with z contributes only O(s^2). Thus this argument retains the rim correction instead of silently keeping a source that has left the disk. Equations(T8)-(T9) put actual material inside W_(z_s), contradicting(T6).

This contradiction applies to any critical contact, without selecting a differentiable front or a unique minimizer. Therefore ALL contacts of W_(z_c) are plane-regular. They also all satisfy g=0: a regular contact in the interior g<0 could only touch the smooth top face, which would force its normal to be parallel to grad h; alternatively the local material tangent directions directly give an interior-W point. Either argument contradicts regularity or(T6).

## 4. Selecting one actual disk; all its contacts have the required sign

Pick any contact v_c and set a_c=H_(z_c)(v_c). It is nonzero and sigma a_c in (0,A(z_c)]. The whole E(z_c,a_c) is contained in W_(z_c). Its open disk is disjoint from closure(D): otherwise an interior-disk boundary contact that is plane-regular would yield actual material in that disk, hence in W, and openness of the material intersection would yield an interior-W point. A plane-critical contact was already excluded. The same reasoning excludes interior material points.

Every contact of this disk is a contact of W_(z_c), so all are regular and on its rim. Restrict Gamma_D to this plane. Its material-to-fluid normal in the plane is the nonzero planar projection of nu_D. Since the open disk is in fluid and touches the slice boundary at a closest point, that projection is a positive multiple of R_c-v. Thus nu_D(v).(R_c-v)/B_c>0, proving(T1) for EVERY simultaneous contact, even if the contact set is infinite.

The parameter rectangle can be taken inside any prescribed neighborhood of (z_*,0), then z_- and A0 chosen as above. The resulting apex is on Q by its defining IFT, and in the unchanged B_* by the initial choice. This conclusion uses no Sard theorem and no smoothness or continuity claim about a first-height minimum function.

## Status, hostile checks, and first continuing arrow

This is an AUTHOR_RESEARCH proof candidate, not an accepted extension of review_001. The critical old contact is used only to pay an interior material point at the right endpoint of the swept-solid construction. The top-face sign is deduced at the first swept-solid contact, not inherited from005's incoming circle sign. The rim displacement(T8) pays the source that a fixed-point argument would lose.

Coordinator011 supplied the Q family and uniform F_a observation; both were computed here. Coordinator012 highlighted the rim correction and suggested a nonsmooth front argument. The prescribed exponential barrier(T4) permits a direct first-contact proof without an assumed minimum-front derivative. Neither coordinator note is treated as accepted evidence.

The next mathematical arrow is to match the full actual U^+,U^- and original kernel roots at this Q apex through a common lower-imaginary-height source-gap corridor, then adapt the accepted reverse-strip proof to this real-rotated empty disk. This must be done explicitly: the frozen theorem's statement names the original first disk, so its verdict is not automatically widened to the new apex. After that, all original pieces, Cauchy rim completion and outer plane compensation must still be retained in a genuine forward source transition. No h=0 limit, uniform limit of collars, strict endpoint budget or T_QN exclusion follows from the geometry alone.

Reproduction: differentiate the displayed P and F; construct h,g local coordinates from(T2); check the material graph in(T8) and the two signs in(T9). These are exact finite-dimensional calculations with C2 remainders, not floating-point tests or parameter search.


## Part II: actual matching and full source data

# Full actual matching and closed source-cone data at the tilted Q apex

AUTHOR_RESEARCH. This uses the new geometry proved as a candidate in022 and adapts the COMPLETE accepted reverse-strip proof in review_001. The verdict on that original statement is not widened. The conclusion here is a new candidate for an actual same-Q source cone, not a forward terminal chain or T_QN.

## 1. Fix a physical-side open match before choosing the new apex

Let B_*=B(Y_*,r_*) be the ACTUAL unchanged005 ball, with full U_*^+,U_*^-. Write Y_*=R_*+i I_*, |I_*|=b_* and I_*=b_* e3. The complete005 source-gap and open-identification argument, repeated in accepted proof001 section2, matches these fields with the original D-source fields on the strict old cone intersect B_*.

First choose ONE lambda0 in (0,1), sufficiently close to1 that

    Z_*=R_*+i lambda0 I_* in B_*.

At Z_* every original source kernel q=(Z_*-v)^2 avoids both zero and the negative real axis. The closed disk of radius lambda0 b_* in the old real source plane is strictly separated from closure(D). Compactness of the original Gamma_D supplies a source gap at this ALREADY matched point. Hence there is a full open neighborhood O_* of Z_*, inside B_*, on which the original principal-root Green formula and U_*^sigma agree as full holomorphic fields. No scalar-only matching is used.

Now choose the parameter neighborhood in022 small enough that its resulting apex Y_c=R_c+i I_c satisfies BOTH

    Y_c in B_*,
    Z_c=R_c+i lambda0 I_c in O_*.                    (M1)

This order matters: lambda0 and the paid source neighborhood are fixed first. There is no comparison between an unknown new source collar and a disappearing apex displacement.

Let B=|I_c|, e=I_c/B, and Pi={v real: e.(v-R_c)=0}. The new E_c has empty interior, all its source contacts are on its circle, and all have positive radial normal projection by022. For lambda0<=lambda<1 put

    Z(lambda)=R_c+i lambda I_c.

For any actual real source v,

    Im (Z(lambda)-v)^2=2lambda I_c.(R_c-v).

If this vanishes, v lies in Pi and disk emptiness gives |R_c-v|>=B. Therefore

    Re (Z(lambda)-v)^2>=B^2(1-lambda^2)>0.           (M2)

Thus all original roots are the same principal roots, continuously lifted from O_*, throughout this segment. Convexity of B_* puts the whole segment from Z_c to Y_c in B_*. The full Green fields and U_* agree on open source-gap neighborhoods along every compact subsegment with lambda<1, by analytic identity starting in O_*. At Y_c the original formula is incident, but the actual full germ is the already given U_*. This proves the required incoming root AND two-phase field identification, without evaluating the singular formula at its endpoint.

The strict new cone

    H_c={R_c+X+i T e: X.e=0, 0<T<B, |X|+T<B}       (M3)

has the same original principal-root formula everywhere: an incident real source must lie in Pi, and its required radius is strictly inside E_c. Decrease T at fixed X to reach the real fluid disk, which lies in the actual connected exterior. This fixes the physical label. The intersection H_c intersect B_* is convex and connected on its real Wick slice. The open match from(M1)-(M2) therefore extends over that intersection by real-analytic identity and then the holomorphic identity theorem. Both phases retain their full sharp relation before any restriction.

## 2. Rotation and translation preserve the actual illumination and traces

Choose a real O in SO(3) with O e3=e and write physical sources/targets as

    v=R_c+O xi, delta'=O^T delta.

This is a coordinate change of the SAME field. The original planes become exactly

    p_+(R_c+O xi)=exp(i kappa delta.R_c) exp(i kappa delta'.xi),
    p_-(R_c+O xi)=exp(-i kappa delta.R_c) exp(-i kappa delta'.xi). (M4)

The constant factors are retained; their product is1 and neither constitutes a new incident loading. Translation is real and O is real, so full sharp commutes with this change. The actual q_D and bar(q_D), material-to-fluid normals, surface measure, both Green terms and the Helmholtz operator transform covariantly. In particular the complete scattered formula remains

    s_sigma=-D_sigma p_sigma-S_sigma q_D^sigma
                                      +S_sigma partial_nu p_sigma,      (M5)

and only its already matched exterior reduction U_sigma=p_sigma-S_sigma q_D^sigma is continued. P is pulled back by this same coordinate change; it is not replaced by another quartic or assumed to have its original coefficient pattern. The only wall fact needed below is the supplied full germ at Y_c and its zero trace on the actual Q near Y_c.

## 3. Explicitly adapting the accepted reverse-strip proof

The frozen statement T_RN_transverse names the old first disk, so applying its verdict as a black box at Y_c would be invalid. Here are the precise inputs and formulas that allow its proof to be reused.

Fix one contact A in E_c intersect Gamma_D, set n=(R_c-A)/B, and choose a real unit t perpendicular to n and e. By022, nu_D(A).n>0. In physical coordinates set

    v=A+(zeta/2)(n+i e)+(eta/2)(n-i e)+w t,
    x=A+xi n+tau t+u e  for an ORIGINAL real source x.

Exactly as in proof001 sections2-3,

    L=4 partial_zeta partial_eta+partial_w^2+kappa^2,
    q_v(x)=xi^2+tau^2+u^2+zeta eta-(zeta+eta)xi
                         -i(zeta-eta)u-2w tau+w^2.              (M6)

The new empty disk gives xi^2+tau^2-2B xi>=0 at u=0. The new strict transverse normal gives the actual smooth source graph xi=f(tau,u), fluid xi>f, with

    f(tau,0)<=B-sqrt(B^2-tau^2),
    f(tau,u)=f(tau,0)+m u+O(|u|(|tau|+|u|)).         (M7)

For every fixed compact h interval in (0,1), zeta=2Bh and eta=epsilon>0, the real/imaginary subtraction in accepted proof001 section3 now gives, with constants depending on this actual disk/contact/interval,

    |q|>=c(epsilon+tau^2+|u|),
    |partial_zeta q|<=C(epsilon+tau^2+|u|).          (M8)

The off-patch gap uses the identical null-segment formula

    (A+h(Y_c-A)-x)^2
         =h (Y_c-x)^2+(1-h)|A-x|^2.                (M9)

At u=0 both terms in its real part are nonnegative, and if x is outside the chosen A patch the second is strictly positive on a compact h interval. At u nonzero the imaginary part is nonzero. Thus every original source outside that patch also has its paid uniform gap. No first-contact derivative sign, special quartic coefficient, or source-wall analyticity is used in(M6)-(M9).

The same perturbation estimates as in proof001 give the side chart radii

    d_zeta, c_eta epsilon, c_w sqrt(epsilon)

for the original actual source data. Both Green terms have bound C(1+|log epsilon|); the matched single-layer value has bound C_A, by the same integrals of (epsilon+tau^2+|u|)^(-3/2) and (-1/2). All normal traces in(M5) are retained.

The Goursat equation and its double-Volterra construction are unchanged:

    U=D-(1/4) I_zeta I_eta (partial_w^2+kappa^2)U,
    Q_ratio=L_zeta L_eta(1+kappa^2 d_w^2)/d_w^2.      (M10)

Take d_w=c_w sqrt(epsilon)/2 and L_eta=2epsilon. A fixed Delta>0 satisfying

    8Delta(1+kappa^2 c_w^2 epsilon0/4)/c_w^2<=1/2

pays longitudinal steps independent of epsilon. The two integration factorials and the transverse (2j)! derivative cost are exactly those in the FULL supplied proof001; nothing is replaced by a characteristic existence theorem. Its finite epsilon_{j+1}=epsilon_j/64 recursion, norm bound M_{j+1}<=2(M_j+2C_A), retained Cauchy radii and formal Taylor uniqueness therefore apply verbatim after replacing (b,e3,Y_*) by (B,e,Y_c).

The initial side charts at h<1 sufficiently close to1 are inside the UNCHANGED B_* and H_c. Their full original-root/field match has just been proved in section1. At later steps the positive-eta corridor remains in H_c and retains those roots. Taylor uniqueness is used near each already paid corner, then analytic identity on overlaps; no output is assumed to have the input's transverse radius. These are exactly the two matching obligations that cannot be supplied by a scalar value at Y_c.

Consequently each contact A has full actual U^+,U^- germs along every compact positive-h part of A+h(Y_c-A), with finite chart and first-derivative bounds. This is a proof adaptation, separately AUTHOR_RESEARCH, rather than an automatic extension of the old accepted theorem's statement.

## 4. Every point of the closed truncated cone is paid before gluing

Fix ANY T0 with 0<T0<B. Define the compact Wick-real cone

    C_(T0)={R_c+X+i T e: X.e=0, T0<=T<=B,
                                             |X|<=B-T}.        (M11)

Its apex is in B_*. Its strict interior is in H_c and has the original source formula. A lateral point with T<B has the unique circle foot

    A=R_c+B X/(B-T),
    v=A+(T/B)(Y_c-A).                               (M12)

If A is an actual source contact, section3 pays the full germ there. If A is not a contact, no original source can be incident at that lateral point: equality in the disk triangle inequality would force that same unique A. Hence the compact original wall has a source gap and its principal-root formula pays the germ. The same argument includes the bottom rim. Thus EVERY point of(M11) has an actual full neighborhood and finite local bounds before any compactness argument is used.

For each such point p choose a full Euclidean ball B(p,r_p) carrying its two fields. Shrink it if necessary so that its intersection with H_c is nonempty and the fields agree there with the original principal-root formula. This property holds initially for the reverse-strip balls by their positive-eta matching, and extends over the convex H_c intersection by analytic identity. At the apex use a subball of B_* centered at Y_c.

These balls have compatible fields on ALL their nonempty pairwise intersections. Indeed two intersecting open balls whose centers lie in the convex set C_(T0) contain a point on the segment between their centers. That point belongs to C_(T0). An arbitrarily small inward perturbation in the Wick-real slice lies in H_c and still in both balls. There the two fields have the same original source formula. A real-open piece of this totally real three-dimensional slice determines the holomorphic germs, and the intersection of the two balls is connected. Holomorphic identity therefore identifies the two entire overlap fields. This glues the ACTUAL source labels, not only kernel root signs.

Choose finitely many inner balls B(p_j,r_j/4) covering C_(T0), retaining the full balls and their already supplied bounds M_j. Let d=(1/8) min_j r_j. Every point at distance at most d from C_(T0) lies in some B(p_j,r_j/2), where the glued value and gradient bounds are paid by M_j and Cauchy, for example C M_j/r_j for the gradient after fixing a norm convention. Thus a full complex neighborhood of this fixed closed cone carries both fields and both complete Green traces, with a finite bound obtained from the explicit source and Volterra estimates. Compactness is used ONLY after pointwise arrival and local norm payment; it supplies no uniform bound as T0 decreases to0 or as Y_c varies.

The resulting single-valued neighborhood is built from balls centered on this cone. It is a continuation of U_* through the matched apex subball. No claim is made about arbitrary other branches, all disconnected components of overlap with B_*, or unrelated source chains.

## 5. Exact comparison and the remaining transport question

On each contact ray, q_v(A)=0 and

    |Im v|=|Re v-A|,

so these germs are outside the original sufficient physical tube. Relative to the unchanged OLD ball, the exact distance is

    |v-Y_*|=|(Y_c-Y_*)+(1-h)(A-Y_c)|.               (M13)

It exceeds r_* if and only if that explicit norm exceeds r_*; a convenient sufficient inequality is sqrt(2)B(1-h)>r_*+|Y_c-Y_*|. Nothing is enlarged merely by shrinking the old ball. Compared with the cone, the output also gives full neighborhoods on its formerly incident lateral boundary. Any claim of being outside all previous mixed holomorphic collars needs its own domain check.

Because Y_c belongs to the actual Q inside B_*, U_*^sigma(Y_c)=0 and the same full local Q trace is zero. There is no off-Q real-height transfer and no unproved rate comparison with d_j from019-021. This is the specific new input supplied by022 plus the matching above.

The next calculation is the COMPLETE relative Green system on a bottom disk of(M11), including its two sheets, annular rim, closing comparison period and the physical outer plane cap.020 supplies an explicit construction to adapt, but is not imported as an accepted theorem here. Even after that construction the first added footprint beyond the paid cone collar and any strict two-phase terminal estimate remain open. No h=0 limit, uniform sequence of cones, far-core arrival, or T_QN proof is asserted.

Dependencies used completely: C143002/005 and local-C048 as in frozen review001; its complete proof, statement and dependency boundary; new author022. Coordinator013 was read after022 was written: its C2 rim support term agrees with(T8), while the actual argument here uses the explicitly prescribed swept-solid barrier and does not require a Dini derivative or continuity theorem for a minimizing front.


## Scoped theorem conclusion

Part I supplies the selected apex and every simultaneous transverse contact. Part II proves original-root and full-field matching, checks the real coordinate factors, adapts all used reverse-strip estimates with their changed inputs, pays every point of the closed positive-height cone, and glues its full germs with finite paid bounds. Together these prove precisely the candidate statement T_Q_closed_cone. They do not prove the subsequent forward relative Green transition, a terminal estimate, or T_QN. Independent disposition belongs to the outer coordinator; the same activation continues after this freeze.
