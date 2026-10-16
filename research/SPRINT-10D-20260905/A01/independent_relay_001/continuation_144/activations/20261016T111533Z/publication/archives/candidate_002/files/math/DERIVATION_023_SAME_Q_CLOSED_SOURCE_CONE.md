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
