# R2 first independent report: actual action offset and affine common lines

Terminal verdict: PROVED

This verdict applies only to the two exact scoped statements in the frozen M001 v2 and M002 v2, as a NONAUTHOR MODEL AUDIT. It is not RETHLAS_VERIFIED, a formal proof, a proof-service result, or a proof of the original CB2D target. No repair or additional author theorem is required for these two statements.

Parent RUN_ID: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.
Problem ID: cb2d/CB2D-R001-20261016.
Role: R2, nonauthor, independent source/topology/reflection reconstruction.
RH_MODE: RETHLAS_ONLY. Requested model pair: gpt-6-astra / ultra.
T0: 2026-10-16T23:24:12Z. HARD_END: 2026-10-17T03:24:12Z.
History visibility: original problem, frozen manuscripts, their enumerated bearing sources, and local instructions only. No sibling review, parent mathematical discussion, or author cross-check report was read. No children, Git, Goal, external files, Horizon, proof service, or external literature retrieval were used.

## 1. Exact claims and hypotheses accepted

For every preselected k>0 and direction d, take the coefficient-one incident plane p(x)=exp(ik d.x), a nonempty legal bounded smooth Jordan material D, its actual total field U=p+s, actual normal derivative q=partial_nu U, and complete original far field F with the problem's two-dimensional normalization. The reflected phase is analytic conjugation of this same field, not a second outgoing experiment. The source transform is

    H(z,w)=(1/(2pi)) integral F(t) exp(lambda_t z+mu_t w) dt,
    lambda_t=(ik/2)exp(-it), mu_t=(ik/2)exp(it),
    H#(z,w)=conjugate(H(conjugate(w),conjugate(z))).

Accepted claim M001: with the original fixed coordinate origin and the actual positive-z deck action coefficient K=T-A,

    K(z,w)=T0(z,w)-sum_{m != 0} sign(m)|F_m|^2,
    F_m=(1/(2pi)) integral F(t)exp(-imt)dt,

where

    T0(z,w)=(1/(4pi^2)) integral integral F(t)conjugate(F(s))
       i cot((t-s)/2)
       {exp[(lambda_t-lambda_s)z+(mu_t-mu_s)w]-1} dt ds.

Here dT0=alpha(H,H#), T0(0,0)=0, the angular diagonal is removable, and the signed sum converges absolutely. All signed Fourier modes are retained. The physical outgoing series is used only on a fixed far-exterior lifted loop; the entire extension is an extension of the action invariant, not of the physical outgoing field through its source.

Accepted claim M002: no affine complex line L in C^2 is contained in the simultaneous zero set of H and H#. Thus no affine complex line is a common component of H=H#=0 or of H=H#=K=0. This says nothing about curved common components. The proof covers both characteristic lines and every noncharacteristic affine line.

The original target still has all its original quantifiers and hypotheses. These are single-source conclusions; neither assumes or establishes arbitrary-pair same-data uniqueness. No analytic-wall, finite-intersection, nonresonance, nesting, extra illumination, or adjustable-density assumption was introduced.

## 2. Full reads, byte checks, and dependency boundary

Every file below was read in full. The SHA256 and byte values for all eight manifest entries match the frozen manifest exactly. READ_LEDGER.json records the same information machine-readably. The initial aggregate tool output truncated portions of two source files; both were then reread completely in a separate, untruncated return before this report.

| File (relative to workspace) | Complete line range | Bytes | SHA256 |
|---|---:|---:|---|
| AGENTS.md | 1-238 | 15871 | 8c1464eb610729e451b0aefedfbba126b30d1c48ec0fd943f9ca9cdbd53b38d8 |
| results/cb2d/CB2D-R001-20261016/reviews/source_affine/FROZEN_MANIFEST.json | 1-46 | 1893 | 02c68b4bccb72309a843f880774d74b02c7d6a486968b51908ea6dbc376b562a |
| results/cb2d/CB2D-R001-20261016/reviews/source_affine/frozen/M001_v2.md | 1-126 | 12547 | 4bb70ee55deab79e8f23997a95b041a39539c7d79bc62f0c7ddb3987c0841d09 |
| results/cb2d/CB2D-R001-20261016/reviews/source_affine/frozen/M002_v2.md | 1-120 | 11965 | 19487082ce1f2364af64c017d9eb024483bade5b527fa5a9a8f15c5e8b465b27 |
| data/cb2d/CB2D-R001-20261016.md | 1-60 | 3827 | 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876 |
| data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_ACTION_DECK_COCYCLE_002.md | 1-84 | 6457 | 15eb5b805c2e0255623e5649e854f35304ad32bb6d9db5158676f1e445f56d4a |
| data/cb2d/CB2D-R001-20261016.refs/R003/results/lanes/B/SOURCE_ACTION_002.md | 1-256 | 12725 | a9c60f0c8f7c7d9d3a813863bb95f4f1e91e0ccab8895d363b6054497bb8a525 |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md | 1-134 | 9018 | e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md | 1-327 | 14771 | f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3 |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md | 1-143 | 11959 | 780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea |

The bearing part of the historical chain is the actual source representation, product-domain logarithm, original physical source pairing, physical generator, and the gamma deck law. I reconstructed those parts below. The construction/normalization of the actual S and its arrival theory are not premises of these two single-source claims. Reading their surrounding source files is not acceptance of every unrelated result in those files.

In particular, no M008 boundary-arrival theorem, outer-wall analyticity theorem, curve-normalization theorem, or A/NO_REAL_LINE_002 file is imported as an unread black box. The current M002 contains the complete physical-line proof and radiation uniqueness argument. The physical C1 trace used for the generator period is the original smooth exterior trace; it does not require a product-boundary arrival regularity theorem. The target's standard smooth-boundary elliptic interface supplies smooth q and physical traces. No unresolved external literature claim remained, so no broad search was run.

## 3. Original-source applicability and topology

The compact connected embedded smooth boundary is a Jordan curve. Since D is open and connected with precisely that boundary, membership in D is constant on each component of the complement of the curve. Boundedness and nonemptiness select the bounded Jordan interior. Consequently its own planar exterior G has fundamental group Z, rather than being simply connected in the ordinary plane. The usual smooth Jordan topology also provides arbitrarily thin exterior collars.

The source sign can be checked directly without selecting a boundary-integral inverse. Let W equal U outside and zero inside. The zero Dirichlet trace gives W in H1_loc. In distributional Green's identity the exterior-domain normal on the wall is -nu_D; hence

    (Delta+k^2)W=q delta_Gamma.

With Phi=(i/4)H0^(1) and (Delta+k^2)Phi=-delta, the difference W-p+Sq is globally homogeneous and outgoing outside a large disk. Elliptic regularity and the entire-outgoing uniqueness argument in section 7 below make it zero. Therefore W=p-Sq, s=-Sq in the exterior, and the exact original far field is

    F(theta)=-integral_Gamma exp(-ik theta.y)q(y)ds.

This argument has no interior spectral inversion and deletes no resonant kernel. The original plane remains in W=p-Sq. Compact source support gives smooth angular F and the angular J0 identity gives the displayed Herglotz representation of H.

For a0 inside D, the functions (z-a)/(z-a0), a on Gamma, have zero winding on every loop in G. Their logarithms normalized to zero at infinity are single-valued. The exact integer-Hankel expansion reads

    Phi_k(t)=E_k(t)-J0(k sqrt(t)) log(t)/(4pi).

Its log coefficient has the minus sign displayed in the source manuscript. After inserting the actual q and the fixed incident exponential, this gives

    U=V-H ell/(4pi)
    on X={exp ell=(z-a0)(w-conjugate(a0))} over G x G*.

The original physical log is log|z-a0|^2. A positive z deck changes U by -iH/2. Conjugating the physical kernel changes E_k to its coefficient conjugate, not to the same outgoing kernel, and gives U# -> U#-iH#/2. Thus the outgoing series for s# is the incoming Hankel series with coefficient -i/4; this distinction is retained throughout.

The map on fundamental groups from G x G* to C* is (m,n)->m+n. It is onto, so X is connected and its fundamental group is the kernel, generated by (1,-1). That is the physical exterior loop. There is no assumption that X is simply connected.

## 4. Actual period and identification of K

Set eta=alpha(H,H#) and gamma=alpha(U,H#)-alpha(U#,H). Direct differentiation gives

    d alpha(f,g)=-2(g f_zw-f g_zw) dz wedge dw.

All the fields solve f_zw=-k^2 f/4. Thus these forms are closed, and eta has an entire primitive. The original angular source formula and Fubini give

    integral_Gamma q H# ds
      = integral_Gamma conjugate(q) H ds
      = -(1/(2pi)) integral |F|^2 dt.

Both sides are the same real number. On the counterclockwise physical source wall,

    gamma=i(H# q-H conjugate(q))ds.

The physical generator period is therefore zero. Approximation by smooth exterior parallel loops is justified by the physical smooth trace. Every period on X is an integer multiple of that generator period; hence gamma=dSigma globally on X.

Bilinearity and the actual deck increments give T_1^*gamma=gamma-i eta. If T is an entire primitive of eta, then

    b(Q):=Sigma(T_1 Q)-Sigma(Q)=-iT(Q)+iA=-iK(Q).

This is the actual invariant K=T-A from the R003 coefficient identification. A shift T->T+C produces A->A+C and leaves K unchanged. The additive normalization of Sigma also cancels from b. Therefore the part defining K requires only the single original source; the R003 normalization of Psi on a hypothetical outer wall is not needed here. This is an audit unpacking of the same invariant, not a substitute definition with a free constant.

For the normalized primitive T0, cancellation at t=s is ordinary: both the exponent difference and its field derivatives vanish to first order in t-s when multiplied by the cotangent singularity. The two identities

    i cot((t-s)/2)(lambda_t-lambda_s)=lambda_t+lambda_s,
    i cot((t-s)/2)(mu_t-mu_s)=-(mu_t+mu_s)

give dT0=eta with the prescribed alpha signs. Uniform compact bounds allow field differentiation under the integral. T0(0,0)=0, and its swap-conjugate reality follows from eta#=eta and that normalization.

The contribution alpha(p,H#)-alpha(p#,H) is an entire closed form. Its integral around the projected positive-z closed loop is zero in C^2. Removing that period contribution retains p in every physical source and phase equation. It is not deletion of a mixed trace remainder.

## 5. Signed modes, convergence and the offset

Writing h_m=i^m F_m, the actual fields on the far exterior are

    H=sum h_m J_m(kr)exp(im theta),
    s=(i/4)sum h_m H_m^(1)(kr)exp(im theta),
    H#=sum conjugate(h_m)J_m(kr)exp(-im theta),
    s#=(-i/4)sum conjugate(h_m)H_m^(2)(kr)exp(-im theta).

For each fixed signed Fourier order, the exterior radial ODE and outgoing condition fix the H1 coefficient. Multiplying its outgoing asymptotic by (i/4)i^m yields exactly exp(i pi/4)/sqrt(8pi kr), the problem's normalization. This coefficient check precedes any infinite-series limit. For negative m every J, Y, H1 and H2 obeys the same integer parity (-1)^|m|; replacing signed orders by absolute values without these factors would be wrong.

If the compact source is in |y|<=a, the source kernel expansion gives

    |F_m| <= Q exp((ka)^2/4) (ka/2)^|m|/|m|!,
    Q=integral |q|ds.

For j>=1 the integer Y_j series separates its finite negative-power polynomial, logarithmic J_j term, and convergent regular series. On a compact lifted annulus c<=|t|<=C with bounded log t, the finite part is bounded by a constant times (j-1)!(2/|t|)^j. The regular/logarithmic terms divided by that expression have factorial-squared denominators and hence a uniform bound in j. Differentiating costs only polynomial factors in j, as |t| is bounded away from zero. The m=0 mode is separately bounded.

Choose R>a and the fixed lifted loop z=R exp(i phi), w=R, 0<=phi<=2pi. Its radial coordinate r=sqrt(zw) makes a positive half turn, while theta=(log z-log w)/(2i) increases by pi. On a small compact lifted neighborhood with rho=min(|z|,|w|)>a,

    |r|^-j |exp(ij theta)|=|w|^-j,
    |r|^-j |exp(-ij theta)|=|z|^-j.

Together with the factorial source bound this gives summable C(j+1)^N(a/rho)^j majorants for the outgoing/reflected series and first derivatives. The entire J-series for H and H# converges normally on all compact subsets of C^2. Equality with the actual outgoing field is first obtained from Fourier coefficients on a real exterior annulus, then extended holomorphically to the far-exterior log cover. No convergence of the outgoing series is claimed on arbitrary G x G*, near the wall, or inside the source.

For opposite angular orders the exact polar calculation is

    alpha(f(r)e^(im theta),g(r)e^(-im theta))
       =(2m/r)fg dr+i r(gf'-fg')dtheta.

Substitution gives the diagonal terms

    gamma_mm=-m |h_m|^2 J_m(kr)Y_m(kr) dr/r,
    eta_mm=2m |h_m|^2 J_m(kr)^2 dr/r.

The angular term cancels; this checks the H1/H2 and -i/4 signs. For j=|m|>0, signed parity gives J_m(t)Y_m(t)=-1/(pi j)+o(1). On the lifted half circle integral dr/r=i pi. Thus the entire extension of the individual deck integral satisfies

    b_mm(0,0)=i sign(m)|h_m|^2,
    K_mm(0,0)=i b_mm(0,0)=-sign(m)|F_m|^2.

The m=0 diagonal is identically zero. The calculation concerns one explicit Bessel expression and its extended action, not continuation of the whole outgoing field through the source.

For an ordered cross pair (m,n), the physical period is zero because its angular weight is exp(i(m-n)theta); the diagonal period is already zero. Its deck integral is therefore well-defined. Deck-changing its input adds an integral of an exact entire eta_mn and does not alter b_mn. Consequently db_mn=-i eta_mn, and b_mn+iT0_mn is constant on C* x C*. This supplies the entire extension. Real rotations give weight exp(i(m-n)beta), so b_mn(0,0)=0 for m!=n. This is covariance of fixed algebraic modal terms, not a rotated physical experiment.

For symmetric finite truncations the constant is exactly the displayed finite signed sum. Normal C1 convergence on the one fixed exterior loop gives b_M->b there; entire compact convergence gives T0_M->T0. Taking the constants at that fixed exterior basepoint first, and only then evaluating the extended invariant at the origin, proves the claimed infinite formula. Absolute summability follows from the factorial bound. There is no unauthorized limit near the source and no mode truncation in the final statement.

## 6. Exhaustive affine-line classification

H is nonzero. Indeed F=0 forces s=0 by the mode-wise outgoing uniqueness in section 7, after which the original zero boundary would force p=0. Also Herglotz injectivity follows directly: pure z Taylor coefficients recover F_m for m>=0 and pure w coefficients recover the remaining signed coefficients.

If a characteristic line w=b is common to H and H#, reflection makes z=conjugate(b) a second zero line of H. In a bidisk about their intersection both axis Taylor traces vanish. The recurrence

    (j+1)(l+1)c_(j+1,l+1)=-(k^2/4)c_jl

kills every coefficient, then entire continuation kills H. The line z=constant is treated identically.

Every other affine line is w=az+b, a!=0. Its complex Euclidean reflection is

    sigma(z,w)=((w-b)/a,az+b).

In u=w-az-b and v=w+az coordinates it sends u to -u and fixes v; the PDE has a nonzero coefficient of partial_u^2. Thus f+f composed with sigma has zero value and zero u derivative on u=0, and Taylor recurrence forces it to vanish. In particular H composed with sigma=-H and H# composed with sigma=-H#. Conjugating the second relation makes H odd under

    sigma#(z,w)=(conjugate(a)w+conjugate(b),
                    (z-conjugate(b))/conjugate(a)).

It is therefore invariant under rho=sigma# composed with sigma:

    rho(z,w)=(|a|^2 z+conjugate(a)b+conjugate(b),
              |a|^-2 w-(b+a conjugate(b))/|a|^2).

If lambda=|a|^2!=1, rho has one fixed point c. The involution relation sigma rho sigma=rho^-1 forces sigma(c)=c. In centered coordinates invariance under (Z,W)->(lambda Z,lambda^-1 W) leaves only Taylor monomials Z^j W^j, since lambda>0 is not 1. Hence H is a function of ZW. Centered sigma preserves ZW, which makes H even as well as odd under sigma. This contradicts H!=0.

If |a|=1, put A=conjugate(a)b+conjugate(b). Then rho is translation by (A,-conjugate(A)). For A!=0 this is x->x+i v in physical complexified coordinates, with the nonzero real vector v=(Im A,-Re A). Herglotz injectivity applied to translation invariance gives

    [exp(-k theta.v)-1]F(theta)=0.

The real multiplier vanishes at only two directions. The continuous original F cannot be supported on that two-point set. This again contradicts F!=0. This use of a continuous angular density is paid by the actual compact source; it would not hold for arbitrary distributional angular atoms.

If A=0, the condition b+a conjugate(b)=0 with |a|=1 is exactly the condition that w=az+b complexifies a physical affine real line. For example, after a complex unit rotation the equation becomes conjugate(zeta)=zeta+c with c purely imaginary, which has a real line of solutions. Thus the cases above have left precisely the physical reflection case, with no omitted affine directions or offsets.

## 7. Physical reflection, the original p, and legitimate gluing

Let sigma_real(x)=Rx+t be reflection in that physical line. Then Rt=-t. Oddness of H and a change of angular variable give the exact relation

    F(theta)+exp(-ik theta.t)F(R theta)=0.

For the same original scattered field, s(Rx+t) has far field exp(-ik theta.t)F(R theta), since |rR theta+t|=r+(R theta).t+O(1/r). Its outgoing character is preserved by this real Euclidean isometry. Therefore s+s composed with sigma_real is zero outside a large circle by outgoing uniqueness.

On the fixed line this gives s=0 on both sufficiently distant rays. If cl(D) meets the line, compactness gives a last intersection point in either chosen orientation. The open ray beyond that point lies in the original G. Restricting its real-analytic Helmholtz solution to the ray propagates the zero from infinity to every point on that open ray. Continuity at the last intersection gives s=0 there. That point is on the actual Gamma, where s=-p and |p|=1. This contradiction uses the actual incident plane BEFORE gluing. It requires no transverse intersection, finite intersection set, or analytic source wall.

Thus cl(D) is disjoint from the line. Connectedness puts it in one open half-plane; compactness gives positive distance. Its reflection is a disjoint compact Jordan material. The common exterior is connected: choose disjoint slightly larger smooth Jordan collars avoiding two prescribed exterior endpoints; replace a path's portion between its first and last contacts with each collar by an outer-boundary arc. Compactness supplies the contacts even with infinitely many initial intersections. The collars are disjoint, so the second replacement cannot undo avoidance of the first original material. This proves the needed connected overlap rather than assuming that arbitrary common fluids are connected.

On that connected overlap, analytic unique continuation propagates the equality s=-s composed with sigma_real from infinity. Their two domains, G and sigma_real(G), cover the whole physical plane because the two excluded closed materials are disjoint. They therefore glue on open domains to one entire Helmholtz field equal to the original outgoing s near infinity. No hidden bounded common-fluid component is silently assigned an equal field.

For completeness, the radiation interfaces used here and for F!=0 can be checked mode by mode. Outside a circle, each signed angular coefficient satisfies

    v''+v'/r+(k^2-m^2/r^2)v=0.

The outgoing condition removes H_m^(2); the remaining coefficient is fixed by the corresponding Fourier coefficient of the uniform far field. Zero far field kills every coefficient and hence the field on every exterior circle. Analytic unique continuation gives zero on each connected domain used in the proof. For an entire-plane field, regularity at the origin instead makes each radial coefficient a multiple of J_m, with the usual signed integer parity. Since J_m=(H_m^(1)+H_m^(2))/2, compatibility with outgoing behavior forces that multiple to vanish. This uses fixed-order asymptotics only, with no interchange of an infinite modal sum and the far limit. The glued field is therefore zero; its original boundary condition again contradicts p!=0.

## 8. Defects, repair status, limits, and first open arrow

Within the two precisely stated frozen claims I find no false line or unsupported implication. In particular the physical source period, all constants and signed modes, origin evaluation, convergence domain, affine-case exhaustion, pre-gluing use of p, and connected-overlap proof are all supported by the displayed arguments.

Missing evidence and false statements are not conflated here. I have not verified all other claims in the historical source files, a whole-problem candidate, formalization, or the original conjecture. No proof-service result exists for this review. These absences do not refute either scoped claim, and the present model audit does not supply those missing forms of certification.

Repair status: NONE. The computations and domain/topology unpacking in this report independently reconstruct steps already in the frozen manuscripts or their read bearing proofs. No replacement lemma, changed hypothesis, or new author repair is used to rescue a defect.

The signed offset is not an optical norm and need not be nonzero. The no-affine-line theorem does not classify curved common components. Neither conclusion eliminates mixed arrival remainders, actual sheet integers, corner tails, general N2, X2, or arbitrary-pair CB2D.

Exactly one first open arrow for the attempted continuation is:

    the actual same-source arrival constraints, together with the computed K
    and affine-line exclusion, imply exclusion of every admissible actual
    boundary-accumulation configuration.

No argument in either frozen manuscript pays that arrow. The original uniqueness target must retain its unresolved status.

## 9. Reproducibility

Rehash the eight manifest entries and compare bytes. Reconstruct the physical source sign and the (1,-1) generator period; compute the positive-z deck increment before defining b=-iK. Check the actual far-field/Hankel coefficient, the negative-order parities, the fixed far-exterior bounds, the half radial turn, and the off-diagonal rotational weight. Take the infinite limit at the exterior basepoint.

For the second claim, verify the characteristic Taylor recurrence, the two affine reflection maps and their composition, the centered Taylor restriction for |a|!=1, and Herglotz injectivity for the imaginary translation. For the physical line, retain the radiation translation phase, apply the original boundary p at the last intersection before gluing, prove connected overlap by collars, and use only the original field composed with a real isometry.

No numerical mathematical claim or executable mathematical computation is made. The executable checks are byte counts, line counts, SHA256 comparisons, and artifact bookkeeping; their read ledger and checksums accompany this report.

