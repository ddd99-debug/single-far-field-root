# R002 完整精确证明汇编（原始目标未闭合）

本文件保存本轮最强完整范围证明及其实际失败边界。终局 CHECKPOINT；原题 UNRESOLVED。这不是完整原题 blueprint，不得提交整题验证器。所有原始文件与失败草稿均保留，拼接索引及 SHA256 在 PROOF_MANIFEST.json。

阅读顺序为实际源、规范对数分支、完整穿孔端、几何限制、源角点与全类分支存在、冻结 Hardy 源类、实际隐藏转移、交叉势屏障、实际非线性切换与正性失败。M013 的 harmonic-lifting 简写必须由紧接的 M014 替换；不保留稠密点简写作为承重论证。最后重现原题完整输入，明确其证明缺口。

独立审查范围：M004 与 M005 分别由 lanes/L 的冻结报告支持；冻结 Hardy/M011 由 reviews/source_scope/FIRST_REPORT.md 支持，均只是 AUDIT_FINDING_ONLY。M008/M010/M012/M013/M014、X1 和后续 X2 推导没有继承这些批准。R001 基础与外部来源的精确依赖见 DEPENDENCIES、TRANSFER_LEDGER 和完整源文件。

以下各段是完整文件内容，不把其中的局部结论冒充总体结论。

---

Source: lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md
SHA256: e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc

# Global characteristic product domain and exact source-growth boundary

RH_MODE=RETHLAS_ONLY. Lane I author derivation. This pays the analytic domain and source correction for arbitrary original smooth Jordan geometry; it is not merely a formal log determinant. It still does not provide the zero-curve endpoint exclusion needed for N2.

## 1. Physical geometry and globally available characteristic domain

Identify the physical plane with the complex z-plane. Let D be any original material, Gamma its smooth Jordan boundary, G=C\cl(D), and choose a0 in D. Write G*= {conjugate(z): z in G}. The two complex characteristic variables are independent:

    z=x+iy, w=x-iy,
    Omega=G x G*.

No Schwarz function of Gamma is used. The own exterior G has fundamental group Z; its generator winds once around every a in cl(D). The source point a lies on Gamma and is never in G.

For each a in Gamma, the nonvanishing holomorphic function (z-a)/(z-a0) on G has winding zero around every loop. It therefore has a single-valued holomorphic logarithm l_a(z), uniquely normalized by l_a(infinity)=0. Explicitly its derivative is

    l_a'(z)=1/(z-a)-1/(z-a0).

The normalization and path-integral construction show that l_a depends smoothly on the source parameter a, uniformly on compact subsets of G. Define l_a*(w) analogously with conjugate(a),conjugate(a0).

On the universal cover of Omega, put

    L(z,w)=log(z-a0)+log(w-conjugate(a0)).

The branch is chosen to satisfy L(z,conjugate(z))=log|z-a0|² on a physical starting neighborhood. The deck group is Z². A deck (n_z,n_w) changes L by 2pi i(n_z+n_w).

## 2. Entire kernel decomposition and actual-source continuation

Put t_a=(z-a)(w-conjugate(a)) and

    R(t)=sum_{j>=0}(-k²t/4)^j/(j!)².

The exact integer Hankel expansion gives

    Phi_k(t)=E_k(t)-(1/(4pi))R(t) log t,                 (G.1)

where

    E_k(t)=[i/4-(log(k/2)+gamma)/(2pi)]R(t)
             -(1/(2pi))sum_{j>=1}(-1)^(j+1)H_j(k²t/4)^j/(j!)²,

H_j=1+1/2+...+1/j. Both R and E_k are entire in t. This follows directly from the Y_0 power series, and the sign corresponds to Phi=(i/4)H_0^(1), L_k Phi=-delta.

For t_a, choose

    log t_a=L+l_a(z)+l_a*(w).

For real physical points this equals log|x-y|² because l_a(z)+l_a*(conjugate(z)) is the real logarithm of |(z-a)/(z-a0)|². Thus the resulting germ agrees with the actual physical kernel, rather than an arbitrarily chosen incoming kernel.

For the actual q=partial_nu U, define the entire function

    H(z,w)=-integral_Gamma R(t_a)q(a)ds_a.

On the physical slice this is exactly H_F, the full far-field plane-wave average. Define the single-valued holomorphic function on Omega

    V(z,w)=p(z,w)-integral_Gamma E_k(t_a)q(a)ds_a
            +(1/(4pi))integral_Gamma R(t_a)
                                      [l_a(z)+l_a*(w)]q(a)ds_a,

with the EXACT original incident exponential

    p(z,w)=exp[(ik/2)(exp(-i alpha)z+exp(i alpha)w)].

All integrals and their compact-subset derivatives converge uniformly because Gamma is compact and is separated from each compact subset of G or G*. Consequently the actual total-field germ has the global continuation

    U(z,w)=V(z,w)-(H(z,w)/(4pi))L(z,w).                 (G.2)

This includes the full source correction, its fixed p term, and the complete logarithmic covering. Its deck action is

    U -> U-(i/2)(n_z+n_w)H.                            (G.3)

The old large radial loop has (n_z,n_w)=(1,1), giving -iH. A physical loop has (n,-n), giving zero. This is valid globally on the stated source-separated product, including arbitrary smooth nonanalytic Gamma.

The companion physical phase U#=conjugate(U) on real points has the same logarithmic coefficient convention and its own H#; it is obtained by conjugating the actual q and exchanging characteristic variables. Formula (G.2) is applied to both phases, not only one. No outgoing property of U# is assumed.

## 3. What strict nesting adds

For a hypothetical nested original pair, take D=D_-. The entire physical annulus A=D_+\cl(D_-) lies in G. Its complex characteristic product A x A* is a subdomain of Omega. The actual outer wall Gamma_+ lies strictly inside this domain on the physical slice and is analytic by the independently reconstructed interface.

Therefore its common two-phase zero-curve germ is a legitimate complex analytic germ INSIDE Omega. It is not defined only by an arbitrary wall model. The full inner source gives (G.2) throughout the universal cover of Omega, so the zero germ can be tracked until it meets an actual zero-set singularity, the characteristic source boundary, or an end at infinity.

However, Omega has source boundaries

    (Gamma_- x G_-*) union (G_- x Gamma_-*).

An endpoint may reach one such boundary while the other characteristic coordinate remains a different, external complex point. This is not a physical point on Gamma_-; no given wall condition identifies it. Two-wall real topology therefore does not remove these off-physical endpoints.

## 4. A genuinely source-specific growth bound

Fix a compact K contained in G*. On any fixed logarithmic sheet at sufficiently large |z|, the actual outgoing source term s=U-p obeys, uniformly for w in K,

    |s(z,w)| <= C_K (1+|z|)^N (1+|log(z-a0)|)
                          exp(C_K sqrt(1+|z|)).        (G.4)

The same bound holds for s#=U#-p#. Here N can be chosen as a fixed small integer; its value does not matter for the order statement. The sheet index must remain fixed, or its contribution must be added explicitly to the logarithm factor. This is not a bound uniform over arbitrarily many deck turns.

Proof: t_a is O_K(1+|z|) uniformly in a. The Bessel power series is bounded by exp(k sqrt(|t_a|)); the harmonic-number correction is bounded by a polynomial in |t_a| times the same exponential, since H_j<=j+1 and the differentiated majorant series has that bound. The normalized l_a(z)=O(1/|z|), while l_a*(w) is uniformly bounded on K. Inserting these estimates into the ACTUAL layer integral proves (G.4). The conjugated kernel has the same majorants. The analogous bound holds with z,w exchanged.

Thus the prescribed plane wave is of linear exponential order in either characteristic variable, while its compact-source correction has at most square-root exponential order when the other variable remains in a fixed source-separated compact set. This is extra input absent from an arbitrary angular operator model.

At a common two-phase zero on the same legal sheet,

    s=-p, s#=-p#,  p#=p^(-1).

Let lambda=(ik/2)exp(-i alpha), mu=(ik/2)exp(i alpha). If |z| tends to infinity while w stays in K, (G.4) for both phases implies

    |Re(lambda z+mu w)|
           <= C_K sqrt(|z|)+O(log|z|).                 (G.5)

Both exponential inequalities are needed. A single phase would give only one side. The source amplitude one is retained in p p#=1.

## 5. Attempted global exclusion and the exact endpoint obstruction

The intended strategy was to continue the outer common zero curve to characteristic infinity, then use (G.5) and its w version to contradict the geometry of a full Jordan oval.

The first unsupported implication is:

    the actual outer common zero-curve component has a controlled
    characteristic end at infinity rather than terminating on the
    off-physical inner-source boundary.

There is no topological proof of that implication. Even the geometric circle model shows why a source-separated product can trap a complexified outer oval at finite characteristic coordinates. If D_- is the disk |z|<a and the outer model curve is |z|=R>a, its complexification zw=R² lies in Omega only for

    a<|z|<R²/a.

Its two ends meet |z|=a or |w|=a; neither reaches infinity in Omega. This is a geometric domain model, not an actual same-data obstacle construction. It isolates precisely the continuation debt, rather than suggesting that the source growth estimate itself fails.

Moreover, (G.5) is an allowed asymptotic restriction rather than a contradiction by itself. A further analytic-curve theorem would be needed even after an end is found. The argument does NOT replace the full source relation by its necessary determinant V H#-V#H=0 and does NOT claim that determinant makes U=U#=0.

## 6. Reproducibility, source records and dependencies

The only special-function import is the exact Y_0 expansion DLMF 10.8.E2 and H_0^(1)=J_0+iY_0. The relevant primary page lines 32-69 and continuation identities 10.11.E6-E7 were read; raw returns are in logs/web_0003.json. Formula (G.1) and its sign are rederived above. The logarithm existence uses zero winding, proved by the Jordan exterior topology and the ratio derivative; no conformal mapping theorem is required. Native theorem search returned no applicable stronger theorem and is preserved in logs/search_0005.json.

Reproduce (G.1), substitute log t_a=L+l_a+l_a*, verify physical branch equality, integrate with the actual q, and derive the elementary series majorants. No numerical computation or changed illumination is used.



---

Source: math/M_GLOBAL_LOG_LIFT_004.md
SHA256: 780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea

# M / R002 / actual-source logarithmic lift of the full wall component

RH_MODE=RETHLAS_ONLY. Author theorem with an exact scope: legal continuation on the normalization of an entire irreducible component inside the actual source-separated product domain. This is not N2 or X2 exclusion. It strengthens a necessary determinant calculation by retaining and proving the original exponential compatibility.

## 1. Physical hypotheses and definitions

Fix the original k>0, d=(cos alpha,sin alpha), and p=exp(ik d·x) with coefficient one. Suppose, conditionally, that a strict nested original pair D_- compactly contained in D_+ has the same complete complex far field. Put G=C\cl(D_-), G*={conjugate(z):z in G}, Omega=G x G*, and choose a0 in D_-. The actual inner field U=p+s is zero on the complete outer wall Gamma_+. Its actual inner density is q_-=partial_nu- U, and its common far field is F.

Use independent characteristic variables z=x+iy,w=x-iy. Define

    P(z,w)=(z-a0)(w-conjugate(a0)).

P is nowhere zero on Omega. The complete source construction in I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md gives single-valued holomorphic V on Omega, entire H on C², and

    U=V-H L/(4pi),       exp L=P,                       (1)
    H=-integral_Gamma- J0(k sqrt((z-a)(w-conjugate(a))))q_-(a)ds.

Here the J0 expression means its entire power series, and L is the logarithm continued from L(z,conjugate(z))=log|z-a0|². In particular (1) uses the actual source and actual physical branch. It is not an arbitrary solution with a logarithmic term. The same source proof retains the full unit plane exponential inside V, all integer Hankel logarithms and both characteristic windings.

For any holomorphic f define

    f#(z,w)=conjugate(f(conjugate(w),conjugate(z))).

Then f# equals conjugate(f) on the physical slice, P#=P, and the actual conjugate phase has representation U#=V#-H#L/(4pi). It is not asserted outgoing. Set

    D=V H#-V# H.                                        (2)

The outer wall is analytic, including its critical zeros, by the full signed-radius argument in I/INTERFACE_CHECK.md. Its complexified arc is therefore an actual common zero germ of U and U# inside Omega.

## 2. The determinant is a proper holomorphic equation

### Lemma 1

D is not identically zero on connected Omega for the actual original source of any nonempty legal material.

### Proof

First F is nonzero. If F=0, Rellich and outgoing uniqueness give s=0 in G, while the original trace would require p=0 on the wall, contrary to |p|=1.

Suppose D=0 identically. On the physical slice L is real. Substituting (1) in (2) gives

    U conjugate(H)-conjugate(U)H=0                     (3)

at every physical exterior point.

We compute the physical large-radius behavior of H directly from its actual source. The exact fixed-order Bessel asymptotic needed here is

    J0(t)=sqrt(2/(pi t))cos(t-pi/4)+O(t^(-3/2)), t->+infinity.

This is DLMF 10.17.3 with nu=0, a0=1 and omega=t-pi/4; the real positive argument conditions and remainder bounds are recorded in DLMF 10.17(iii). Because the wall is compact, |r theta-y|=r-theta·y+O(1/r) uniformly in y. Inserting this formula into the source integral and using F(theta)=-integral exp(-ik theta·y)q_-(y)ds gives

    H(r theta)=[A(theta)exp(ikr)+B(theta)exp(-ikr)]/sqrt(2pi kr)
                   +O(r^(-3/2)),
    A(theta)=exp(-i pi/4)F(theta),
    B(theta)=exp(+i pi/4)F(-theta).                      (4)

The constants and phases in (4) are not three-dimensional radiation constants. Also U(r theta)=exp(ikrc)+O(r^(-1/2)), where c=d·theta.

Fix theta for which c is not -1,0,1. Multiply (3) by sqrt(2pi kr), and put t=kr. Equations (3)-(4) imply

    conjugate(A)exp(i(c-1)t)+conjugate(B)exp(i(c+1)t)
       -A exp(i(1-c)t)-B exp(-i(1+c)t)=O(t^(-1/2)).     (5)

The four real frequencies are distinct. To isolate any coefficient, multiply (5) by the negative of its frequency exponential and average over [T,2T]. The matching term remains that coefficient; each other exponential has average O(1/T), and the right side averages O(T^(-1/2)). Letting T tend to infinity proves A=B=0. Hence F(theta)=0 away from the four exceptional directions. Continuity of the actual source far field gives F=0 everywhere, contradicting the first paragraph. Thus D is proper. QED.

The same proof shows why the single original incoming atom matters: its frequency c is not replaced by an arbitrary superposition for which the four-frequency separation would fail.

## 3. A physical wall component on which H is not identically zero

The actual outer density q_+=partial_nu+ U has the same F. The identity

    H(x)=(1/(2pi))integral_S1 exp(ik omega·x)F(omega)domega

follows from the J0 angular formula and the original source representation. Therefore Fubini on the smooth compact wall gives the exact pairing

    integral_Gamma+ q_+ conjugate(H)ds
        =-(1/(2pi))integral_S1 |F|² domega <0.           (6)

In particular H cannot vanish on all Gamma_+. Choose an outer-wall arc on which H is nonzero. The actual complex zero germ along this arc lies in D=0 by (1)-(2). Since D is a proper holomorphic equation in a complex surface, choose the global irreducible analytic curve component C of D=0 carrying this germ. H is not identically zero on C.

We use its connected normalization nu:S->C. The precise local facts needed are finite Puiseux branch disks at every point, obtained by a transverse root-count polynomial, removal of repeated factors, a finite power substitution and removable bounded roots. Gluing the regular branches with these disks gives the normalization. Over a compact subset of the ambient Omega, only finitely many such local branches occur; the normalization map is finite and proper there. Irreducible continuation gives connected S. These are the dimension-independent local curve constructions fully read in C138 section 4 and C139 section 2.2, not their spherical field formulas. Equivalently this paragraph specifies the usual normalization construction for a reduced analytic curve. No global finite covering degree for either coordinate projection is assumed.

At a singular point the normalization distinguishes different branches. The theorem below concerns the component carrying the actual germ, not every determinant component and not arbitrary branch switches at a crossing.

## 4. Exact logarithmic lifting theorem

### Statement

On the connected normalization S of the above component C, the meromorphic function

    R=4pi (V o nu)/(H o nu)

extends to a holomorphic function everywhere and satisfies

    exp R=P o nu,
    V o nu=(H o nu)R/(4pi),
    V# o nu=(H# o nu)R/(4pi).                            (7)

Consequently s->(nu(s),R(s)) is a holomorphic lift into the logarithm cover {((z,w),ell):exp ell=P(z,w)} on which BOTH actual phase fields vanish. It agrees with the original physical branch on the starting wall arc. There is no loss of phase or amplitude and no substitution of D=0 for U=U#=0.

### Proof

The quotient defining R is meromorphic on the nonsingular Riemann surface S, because H o nu is holomorphic and not identically zero. Its zeros form a discrete set Z. On a starting open part of the lifted actual wall germ, H is nonzero and (1) gives R=L exactly. Thus exp R=P o nu there.

The complement S\Z is connected: a path in connected S can be locally detoured around the finitely many points of Z it meets on a compact subpath. On S\Z the two sides exp R and P o nu are holomorphic. The identity theorem therefore proves their equality throughout S\Z.

Fix any t0 in Z. In a local coordinate t at t0, R is meromorphic. On the punctured disk differentiate exp R=P o nu and divide by the nonzero right side:

    R'(t)=(P o nu)'(t)/(P o nu)(t).                     (8)

The right side is holomorphic through t0 because P has no zero anywhere in Omega. If R had a pole of order m>=1, its derivative would have a pole of order m+1 with nonzero leading coefficient, contradicting (8). Thus R has no pole and extends holomorphically. This argument works at every point of Z. The exponential identity extends by continuity.

The second identity in (7) holds where H is nonzero and extends holomorphically. The determinant equation D o nu=0 gives the third identity there, and it too extends across Z. Substituting these identities into (1) and its # companion with ell=R proves both zero equations on the lifted entire S. At the original arc R=L, so this is the actual lift, not a different deck chosen afterward. QED.

This is the additional step missing from a determinant-only argument. It uses an actual common-zero germ, properness of D, nonvanishing of H on that germ, the identity exp R=P, and pole removal on the normalization. Without those hypotheses a component of D=0 need not represent an actual zero field.

## 5. Consequences and exact end control

Every closed loop in S has zero winding of P o nu, since R is its global logarithm. Thus

    wind(z-a0)+wind(w-conjugate(a0))=0.                 (9)

This recovers the earlier homology restriction for a canonically constructed full curve component, rather than assuming an unspecified legal zero-continuation surface. The physical wall loop has winding (1,-1), which is allowed.

In addition, singularities of the determinant curve and zeros of H in the INTERIOR of Omega do not terminate the actual lift. The normalization is proper over compact ambient subsets, and R is holomorphic there, so no sequence can escape through infinitely many logarithmic decks while its base stays in a compact subset of Omega. This does not say that a coordinate projection is proper or has finitely many global sheets.

The meromorphic-end exclusion in M_ZERO_CURVE_HOMOLOGY_003.md now applies to S: a punctured-disk end wholly in Omega with meromorphic z,w and at least one pole would have negative winding sum. A removable coordinate cannot limit into the inner material or its boundary, by continuity and the open mapping theorem. Hence such an end contradicts (9).

No conclusion here permits passage across (Gamma_- x G*) union (G x Gamma_-*). P may remain nonzero there, but V is only proved holomorphic on Omega; the preceding pole argument is not a continuation theorem for V through its source boundary. Ends at characteristic infinity also need not be meromorphic punctures.

## 6. First unpaid implication toward complete N2

**The actual single-source two-wall geometry forces the now legally lifted full zero component to have a controlled end or a boundary constraint incompatible with (7)-(9).**

The circle domain model zw=R0² restricted to |z|>a,|w|>a has two finite characteristic boundary ends and satisfies (9). It demonstrates why the lifting theorem alone does not furnish this implication. It is a domain model, not a same-data construction. No claim about a full nonnested system is made.

## 7. Dependencies, source reading and reproduction

Bearing current proofs: I/INTERFACE_CHECK.md and I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, both fully read; the original source/far-field normalization; the exact outer pairing (6), rederived here; the curve constructions from fully read C138/C139. DLMF primary source: https://dlmf.nist.gov/10.17.E3 and §10.17(iii), fixed nu=0, positive real argument. The real return is runtime/M_log_lift_DLMF_004.json. Native theorem search was performed for the curve/logarithm step; its normal-family results are not imported.

Reproduce (4) from the actual compact source and the displayed J0 asymptotic, isolate all four frequencies in (5), normalize only the component containing the original wall germ, and use the differentiated exponential identity (8) at each zero of H. No numerical certificate, arbitrary incidence, inner-wall analyticity, uniform spectral inverse, or omitted resonant mode is used.

Status: author derivation, independently unreviewed. Original CB2D and complete N2/X2 remain UNRESOLVED; whole-problem verification remains NOT_COVERED.


---

Source: lanes/L/ISOLATED_END_ADDENDUM.md
SHA256: bc190cd32cdb5b3ced0a4df009f52c6107abb0017c1cdf02491b3d1791486a34

# R002/L — isolated punctured ends are automatically meromorphic

RH_MODE=RETHLAS_ONLY. This is a separate scoped derivation accompanying the independent M004 audit. It is not a full-target proof and is not a correction to the validity of M004's lifting theorem.

## Statement

Let D be a nonempty bounded planar Jordan material, G=C minus cl(D), a0 in D, Omega=G x G*. Let C be a closed reduced analytic curve in Omega, nu:S->C its proper normalization, and suppose P o nu has a global holomorphic logarithm on S, where P(z,w)=(z-a0)(w-conjugate(a0)).

Then S has no punctured-disk end in the following precise sense: there is no holomorphic map phi:Delta*->S such that phi(t) leaves every compact subset of S as t->0. In particular there is no conformally punctured-disk end of S. Any holomorphic map Delta*->Omega has coordinate functions meromorphic at 0. Thus an essential singularity of either coordinate at an isolated puncture is unavailable even before imposing the logarithmic condition.

## Hypotheses and dependencies

The material contains a disk centered at a0 of positive radius rho. The map nu is proper into Omega and P o nu has a global logarithm. Only bounded removable singularities, local orders of holomorphic zeros, the open mapping theorem and the elementary argument principle are used. The proof does not assume a proper coordinate projection, finite global sheet degree, analytic material boundary, or finite topology of S.

The normalization and logarithmic hypotheses are exactly the scoped output of M004. The conclusion is conditional on that output. Native theorem retrieval was run for this key claim and is saved in SEARCH_PUNCTURE_RETURN.json; none of its research-paper results is used.

## Proof

First let j=(z,w):Delta*->Omega be holomorphic. Because B(a0,rho) is inside D, |z(t)-a0|>=rho. Hence
    f(t)=1/(z(t)-a0)
is holomorphic and bounded on Delta*. It extends holomorphically to Delta. This extension is not identically zero because it was nowhere zero on Delta*. If f(0)=0, its zero has finite positive order m, so z=a0+1/f has a pole of order m. If f(0) is nonzero, z extends holomorphically at 0. Applying the same argument to 1/(w-conjugate(a0)) proves that w too is meromorphic. This excludes isolated essential coordinate singularities without a Picard theorem.

If z is removable, its limit cannot lie in D, by continuity from G. It also cannot lie in Gamma=partial D. Indeed, if the extension is nonconstant then the open mapping theorem says every sufficiently small parameter disk maps onto a set containing a neighborhood of its boundary value; that neighborhood contains a material point distinct from the center value, whose preimage is necessarily nonzero, contradicting z(Delta*) subset G. If the extension is constant equal to a boundary value, the original map did not lie in G. Thus every removable coordinate has its limiting value in G; analogously for G*.

Now take j=nu o phi and a small positive parameter circle. A pole of z of order m_z contributes -m_z to the winding of z-a0. A removable coordinate contributes zero because its limiting value lies in G and differs from a0. The same applies to w. A global logarithm of P o nu implies that the sum of these two windings along the image loop is zero. Consequently neither coordinate can have a pole.

Both coordinates therefore extend to a point of Omega. Choose a compact polydisk K contained in Omega around this point. For all sufficiently small nonzero t, j(t) lies in K. Properness of nu makes nu^(-1)(K intersection C) compact in S, so phi(t) cannot leave every compact set. This contradiction proves the assertion.

## Scope limitation and first open arrow

The theorem excludes isolated punctured-disk ends, including a hypothetical essential-coordinate version. It does not assert that an arbitrary end has a punctured-disk parameter domain. Ends with a finite-modulus annular collar, boundary continua, infinite topology, or approaches to characteristic infinity without such a punctured neighborhood remain possible.

For example C={zw=R0^2} in {|z|>a,|w|>a}, a<R0, normalizes to the finite annulus a<|z|<R0^2/a. Its ends are boundary circles, not isolated punctures. It satisfies the product-log condition and demonstrates the surviving domain obstruction. It is not a physical same-data example.

The first open arrow is unchanged: the actual fixed-source two-wall geometry must force an incompatible boundary constraint or a controlled end.

## Reproducibility

Choose rho with B(a0,rho) subset D, apply bounded removal to each reciprocal, compute the two local orders, and apply properness only to a compact subset of Omega. No numerical claim is involved.

Terminal verdict: CHECKPOINT



---

Source: math/M_ELLIPSE_FOCAL_RESTRICTION_005.md
SHA256: ef2c9d004dbfc2c79cf6b03dcce7fe2b817eb8a96a1cf9ec9dfbd0dcfd2bb96f

# M / R002 / an actual-source focal restriction for a nested ellipse

RH_MODE=RETHLAS_ONLY. Complete scoped author theorem; independently unreviewed. This is a global necessary restriction for a subclass of the original nested problem, not COMPLETE N2 and not the general target. No claimed novelty against the full literature. It uses the original unit plane wave, both actual phases, all original walls and all resonant modes.

## Statement and hypotheses

Fix any preselected k>0 and d in S1, with p(x)=exp(ik d.x) of coefficient exactly one. Let D_- be any legal smooth Jordan material with closure strictly inside D_+. Suppose D_+ is the interior of a noncircular ellipse, and the two obstacles have the same complete complex far field for this p and k. Then BOTH foci of the ellipse belong to closure(D_-).

Equivalently, the entire class of such strictly nested pairs for which at least one ellipse focus lies in the open exterior of D_- cannot have equal data. No regularity of the inner wall beyond the original C-infinity assumptions is added. A focus on the inner boundary is not excluded by the theorem.

All positions and orientations are allowed. Rigidly rotate and translate coordinates with the incident wave transformed exactly; the source then has the same unit amplitude and an overall unit complex phase from translation. The proof below uses only that nonzero fixed unit incoming plane wave. Alternatively retain that phase explicitly in V. Write the ellipse in these coordinates as x^2/a^2+y^2/b^2=1, a>b>0, and let

    A=(a+b)/2, B=(a-b)/2, c=2 sqrt(A B)=sqrt(a^2-b^2).

The foci are c and -c on the real axis. Put G=C\closure(D_-), G*={conjugate(z):z in G}, Omega=G x G*. Choose any a0 in D_- and use the actual inner field and actual density as in M_GLOBAL_LOG_LIFT_004.md.

## Dependencies and exact use

1. The original Rellich/source interface: equal data implies U_-=U_+ in the exterior of D_+, and therefore U_- vanishes on the complete ellipse, by smooth traces from its neighborhood. All of this neighborhood is in G because of strict nesting.
2. I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, fully read: on the logarithm cover of Omega the ACTUAL field has U=V-H L/(4 pi), exp L=P=(z-a0)(w-conjugate(a0)); V is single-valued holomorphic on Omega and H is entire. Its conjugate physical phase has the same L and V#,H#. This is the complete source representation, not a logarithm-eliminated necessary condition.
3. The actual pairing integral_Gamma+ q_+ conjugate(H) ds=-||F||_2^2/(2 pi)<0. The proof is the J0 angular integral and Fubini, displayed in M004 section 3. F is nonzero because otherwise outgoing uniqueness gives s=0 and p cannot vanish on the wall.
4. Elementary identity theorem, meromorphic pole differentiation, path lifting for the explicit rational degree-two map below. The needed covering assertion is proved below. No global normalization theorem, properness of a coordinate projection, or the determinant-properness lemma of M004 is needed for this special parametrized curve.

## 1. The explicit complex ellipse and the actual zero lift

Its parametrization is

    z(zet)=A zet+B/zet,  w(zet)=B zet+A/zet,  zet in C*.

For |zet|=1, w=conjugate(z) and this is precisely the physical ellipse. Let

    O={zet in C*: z(zet) in G, w(zet) in G*},

and let O0 be its connected component containing the unit circle. Such a component contains the entire circle: the circle is connected, and strict nesting gives a neighborhood of it in O.

On O0 the compositions v=V(z,w), h=H(z,w), v#=V#(z,w), h#=H#(z,w) are holomorphic and P0=(z-a0)(w-conjugate(a0)) is nowhere zero. By dependency 3, h is not identically zero on the unit circle. Choose a small arc on which h is nonzero. The actual physical zero condition and its complex conjugate extend holomorphically from this arc to its complex neighborhood with the physical logarithm L. There,

    v=h L/(4 pi), v#=h# L/(4 pi).

It follows by the identity theorem on connected O0 that v h#-v# h=0 identically. Define the meromorphic function R=4 pi v/h. Near the starting arc exp R=P0. The complement of the discrete zeros of h in connected O0 is connected; detour a compact path around the finitely many zeros it meets. The identity theorem gives exp R=P0 on that complement. Near each zero of h,

    R'=P0'/P0.

The right side is holomorphic; a pole of R would give a pole of its derivative. Thus R has no poles, is holomorphic throughout O0, and exp R=P0 everywhere. The determinant identity also gives v#=h# R/(4 pi), including all zeros of h by continuity. Consequently both ACTUAL phases vanish on this lift and

    (1/(2 pi i)) integral_loop dP0/P0=0                (1)

for every closed loop in O0. This step retains the original exponential relation and source amplitude; it does not assert that every determinant zero is an actual field zero.

## 2. A focus in G forces a forbidden end into O0

Assume at least one focus, say c or -c, is outside closure(D_-). Since the foci are real, it also lies in G*. Consider the rational map on the Riemann sphere

    f(zet)=B zet+A/zet.

It has degree two, distinct simple poles at 0 and infinity, critical points zet=+/-sqrt(A/B), and corresponding critical values +/-c. Let Hbase=G* union {infinity}, an open connected domain of the sphere. At least one critical value belongs to Hbase.

We prove that T=f^-1(Hbase) is connected. Remove from Hbase the critical values which it contains. The remaining base is path connected. Every component of its preimage is an unbranched covering of it: a path lifts by the locally invertible quadratic roots, and the lift cannot terminate over a compact base subpath because the sphere map is proper. Thus each component contains some preimage of a chosen regular base point. A small circle around an included critical value has the two roots interchanged: explicitly the roots of B zet^2-w zet+A=0 contain sqrt(w^2-4 A B), which changes sign once around that simple zero. Join this small circle to the chosen regular base point by a path avoiding the critical values. Its monodromy interchanges the two points of the fiber. They therefore belong to the same component; every component meets that fiber, so there is only one. Adding the removed critical preimages preserves connectedness. This proves the assertion without an unproved global covering hypothesis on an arbitrary curve.

T contains the entire unit circle (its image is the physical ellipse outside the inner wall), as well as 0 and infinity. Removing these two isolated points leaves a connected open surface. Therefore choose a finite path in T\{0,infinity} from the unit circle to a point of arbitrarily large modulus. A compact path can be chosen piecewise smooth. Take the last parameter on this path at which its modulus is one. Its remaining part has modulus greater than one and still lies in T.

For |zet|>1, z(zet)=A zet+B/zet belongs to the exterior of the physical ellipse. Here is a direct verification: z maps the exterior unit disk conformally onto that exterior. Its derivative A-B/zet^2 is nonzero there. If z(zet1)=z(zet2), then either zet1=zet2 or zet1 zet2=B/A<1; the second option is impossible when both moduli exceed one. Its boundary image is the ellipse and it tends to infinity at infinity, so its image is the exterior component, by this injectivity and the quadratic inverse (equivalently the winding number of the boundary). Since closure(D_-) is strictly inside the ellipse, this image is contained in G.

On the final segment of the path, w=f(zet) is in G* by its construction and z is in G by the preceding paragraph. Thus this final segment is in O and starts on the unit circle; it is in O0. For some Rlarge, every |zet|>Rlarge is in O, because both z and w tend to infinity there and the inner material is bounded. Choose the path endpoint in this connected exterior disk. Hence the ENTIRE punctured neighborhood |zet|>Rlarge is contained in O0.

## 3. Contradiction from the actual logarithm

For a sufficiently large circle |zet|=R in O0, each of z(zet)-a0 and w(zet)-conjugate(a0) winds once about zero. Indeed their leading terms are respectively A zet and B zet; the remaining terms are smaller on a large circle, so a straight-line homotopy through nonzero values gives these winding numbers. Therefore

    (1/(2 pi i)) integral_|zet|=R dP0/P0=1+1=2.

This contradicts (1). Thus neither focus can lie in the open exterior G, and both belong to closure(D_-). QED for the stated subclass restriction.

## 4. Scope and exact method boundary

If both foci lie in closure(D_-), the branch values used in section 2 are absent from Hbase; the monodromy interchange argument is unavailable. The preimage can split into two components. The physical-wall component can have only finite characteristic source-boundary ends, for which the actual representation is not proved to continue across the inner source. This is not a defect patched by assuming the inner wall analytic: that is not an original hypothesis and would not by itself identify the branches across source jumps.

For illustration of the geometric obstruction only, if c<b one can choose a circular inner material with radius r satisfying c<r<b. The annular physical portion of the complex ellipse can be separated from infinity by the forbidden set w^-1(closure(D_-)). This illustrates the continuation-domain blockage, not same far fields or a physical counterexample. No parameter search or alternative physical illumination is used.

The proof does not exclude all strictly nested ellipses, arbitrary analytic outer walls, general smooth outer walls, or any full nonnested switching graph. It introduces no outer-wall analytic reduction beyond the exactly stated ellipse class. It uses the actual source, not an invented holomorphic physical U(z), and no radial deck loop is identified with the physical Jordan loop.

First unpaid implication toward the original target: the complete actual single-plane-source comparison geometry must still exclude a two-wall component that terminates only at the characteristic inner-source boundary, and its full nonnested analogue. This result closes only the focus-outside-inner-material subclass of that implication.

## 5. Reproduction and status

Reproduce the two rational maps, differentiate to get the branch values, verify the explicit quadratic-root interchange, use the last unit-circle crossing to keep z in the actual exterior, and compute the two winding numbers. Independently reproduce the actual-source exponential lift in section 1 from the listed full source proof. No computation, numerical residual, finite Fourier truncation, nonresonance or spectral simplicity is used.

Status: complete scoped author proof, awaiting independent checking. Original CB2D target UNRESOLVED. Whole-problem verify_proof_service NOT_COVERED. No claim of RETHLAS_VERIFIED or HORIZON_LEAN_VERIFIED.


---

Source: math/M_RATIONAL_MAP_EXTENSION_010.md
SHA256: ae665c91c23fb4aa718d6dd38311a12047f1e3c6c6266fa95f3229a4b26acf58

# M / R002 / rational exterior maps: remove the finite-Laurent restriction

RH_MODE=RETHLAS_ONLY. Exact scoped author theorem, not COMPLETE N2. This strengthens M007 by allowing an arbitrary rational exterior conformal map with any finite collection of interior poles. The earlier proof is preserved unchanged.

## Statement

Assume an original strict nested equal-data pair, with the same preselected k,d and coefficient-one plane wave. Suppose explicitly that the exterior conformal map f from {|zeta|>1} onto G_+ is rational on the sphere, normalized f(zeta)=a zeta+b+O(1/zeta), a>0, and extends regularly and injectively across the unit circle. Then the inverse exterior coordinate f^(-1) extends holomorphically, injectively and without zeros to all finite points of G_-, and has its original simple pole at infinity.

No rationality assumption is made on the inner wall. Rationality of the OUTER exterior map is an added scope hypothesis, not inferred from smoothness or from the analytic outer-wall reduction. For an affine f the conclusion is automatic; the theorem does not claim a contradiction in that case.

## Complete proof

Put z(zeta)=f(zeta) and w(zeta)=conjugate(f(1/conjugate(zeta))). These are rational maps. Every pole of f except infinity lies strictly inside the unit circle. Therefore w has a simple pole at zero, and all its other poles, if any, lie outside the closed unit disk, possibly at infinity. On |zeta|=1 the two coordinates are the actual physical outer wall and its conjugate. For |zeta|>1, z is finite and in G_+; for 0<|zeta|<1, w is finite and in G_+*.

Let O consist of parameter points where both coordinates are finite and belong to G_- and G_-*, and let O0 be its component containing the unit circle. Strict nesting supplies a whole collar of that circle. Composing the SAME actual source functions V,H of M004 with (z,w), the nonzero physical source pairing ensures that h=H(z,w) is not identically zero on O0. The actual zero-wall identity initially gives

    exp(4pi v/h)=(z-a0)(w-conjugate(a0))=:P0.

The quotient is meromorphic on O0. The identity theorem off its discrete poles, followed by R'=P0'/P0 at each candidate pole, gives a global holomorphic logarithm R of P0 on O0. Thus every parameter loop in O0 has winding zero for P0. This is the paid actual-source step; rational geometry alone would not supply it.

Now set Hbase=G_-* union {infinity} on the sphere, T=w^(-1)(Hbase), and let T0 be the component containing zero. It contains the closed unit disk and a collar, since w is the reflected exterior conformal map there.

We claim T0 contains neither infinity nor any pole of w other than zero. Suppose first it contains a finite pole xi of w with |xi|>1. Choose a path in T0 from the unit circle to near xi, avoiding the finitely many poles and infinity. Take the last unit-circle crossing. On the remaining segment z is in G_+ subset G_-, and w is in G_-*. Thus the segment belongs to O0. A sufficiently small punctured disk about xi is entirely in O: w tends to infinity and z tends to the finite value f(xi) in G_+. It therefore belongs to O0. Around a small positive circle, P0 has winding minus the pole order of w, since f(xi)-a0 is nonzero. This contradicts the logarithm.

If infinity belongs to T0, use the same last-crossing path to large modulus. Since w(infinity) belongs to Hbase, either it is a pole or it is a finite point of G_-*. In the first case, w has some pole order N>=1 at infinity and P0 has growth order 1+N. In the second, w tends to a finite value different from conjugate(a0), and P0 has growth order one. In either case an entire sufficiently large exterior disk belongs to O0, and a large positive circle gives nonzero winding, again impossible. This proves the claim.

The rational restriction w:T0->Hbase is proper. For compact K in Hbase its full inverse image in the sphere is compact and lies in T; intersection with the component T0 is closed in that compact set. The map is open and its proper image is closed, hence it is onto connected Hbase. Its finite degree, counted with local multiplicity, is constant by the local polynomial root-counting argument. Above the target infinity, the only point of T0 is zero, which is a simple pole. The degree is therefore one. Thus w:T0->Hbase is biholomorphic, with inverse g.

For finite z in G_-, define

    Psi(z)=1/conjugate(g(conjugate(z))).

The inverse g never takes the value zero at a finite target, and never takes infinity anywhere because infinity is not in T0. Hence Psi is finite, holomorphic and nonzero on all finite G_-. It is injective. The reflection identity shows that Psi=f^(-1) on G_+, and the simple pole at infinity follows from the simple pole of w at zero. QED.

## Scope, dependencies and first unpaid line

The source representation, strict actual pairing and quotient pole removal are the same proved steps as M004/M007. The remaining argument is a finite rational covering calculation supplied in full. This result removes the finite-Laurent assumption from M007; it does not remove rationality. It does not claim that all critical values on all rational sheets lie inside the inner material. Only the sheet containing zero has been shown to have degree one over the inner exterior.

For a general analytic exterior map, reflected continuation may have nonisolated singularities or a natural boundary. The finite proper covering argument is unavailable. Even in this rational class, a univalent extension of the exterior coordinate through G_- is consistent with many strictly nested geometries. The first unpaid step remains an exclusion of their actual full fixed-source compatibility, not a missing pole count.

This is a necessary restriction on the same physical objects, not an auxiliary illumination or a counterexample search. No literature novelty is asserted. Native retrieval for the rational-cover claim was already recorded in M_rational_native_search_007.json and supplied no theorem imported here. Independent review remains pending; original target UNRESOLVED, whole-problem verifier NOT_COVERED.



---

Source: math/M_DIAGONAL_CORNER_BARRIER_008.md
SHA256: 1bda437630ff3671790a918fe82fb9d48010cbab29efc9c1dc4c75798f790e6f

# M / R002 / physical diagonal corner barrier for the actual lifted component

RH_MODE=RETHLAS_ONLY. Author scoped theorem, not independently reviewed. This is a further boundary restriction on M004, not COMPLETE N2 and not the original target.

## Statement and hypotheses

Assume the original strict nested equal-data configuration, with actual inner exterior G, smooth Jordan wall Gamma, original unit plane wave p, actual field U=p+s and q=partial_nu U. Use M004's source functions V,H, the source point a0 in the material, the proper analytic component C carrying an actual outer-wall arc, and its global logarithmic lift R on the normalization S. Thus exp R=P=(z-a0)(w-conjugate(a0)) and V=HR/(4pi), with both actual phases zero on this lift.

If a is a point of Gamma for which q(a) and H(a,conjugate(a)) are both nonzero, then (a,conjugate(a)) is not in the closure of C from G x G*. More strongly, a product neighborhood of this corner contains no points of C.

This assertion makes no analyticity assumption on Gamma. It does not exclude mixed endpoints (a,w) with w different from conjugate(a), off-diagonal corners, points with q=0 or H=0, or nonisolated ends at infinity.

## Dependencies

1. The exact actual-source representation and M004 logarithmic lift. No arbitrary zero component is substituted for C.
2. Smooth boundary regularity of the actual Dirichlet scattering field, so q is C-infinity. This is an unchanged original smooth-wall elliptic consequence.
3. The elementary one-sided regularity argument below for the characteristic source integral. The proof is given rather than relying on an unexamined tangential-limit theorem.
4. No Schwarz function for the smooth inner wall, no analytic continuation through that wall, and no finiteness of the zeros of H on the wall.

The R001 boundary-jet proof gives finitely many zeros of q if desired, but that stronger fact is not needed for this theorem.

## One-sided source regularity at a characteristic corner

Choose a local branch L0 of log P near (a,conjugate(a)), real on the physical diagonal. Let U0=V-H L0/(4pi) on the local exterior product. It agrees with U on the physical exterior diagonal. The actual source construction expresses U0 as the entire kernel contribution plus a sum of single logarithmic integrals

    integral J((z-gamma(s))(w-conjugate(gamma(s)))) q(s) log(z-gamma(s)) ds,
    integral J((z-gamma(s))(w-conjugate(gamma(s)))) q(s) log(w-conjugate(gamma(s))) ds,

with the continued branches and smooth terms fixed by the actual physical sheet. There is no product of the two logarithms. A smooth partition localizes the singular integrals to a wall arc; the rest is holomorphic across the corner.

These integrals are C2 up to the one-sided product closure, in fact C-infinity. Here are the needed estimates. For a C-infinity contour gamma and smooth density f, the Cauchy integral with kernel 1/(gamma(s)-z) has continuous one-sided limits. Choose the nearest contour point gamma(s0) to z and subtract f(s0) from the density written against dgamma. In a fixed tubular neighborhood,

    |gamma(s)-z| >= c sqrt((s-s0)^2+t^2),
    |f(s)-f(s0)| <= C |s-s0|,

where t is signed normal distance. Thus the subtracted integrand is uniformly bounded locally, its integral over an arc of length delta is O(delta), and on the complementary arc ordinary dominated convergence applies. The constant density part is the Cauchy index plus a locally smooth cutoff remainder. This proves the full one-sided limit, including tangential approach, uniformly for smooth parameters.

Higher derivatives are handled before taking limits. In the localized integral the identity

    partial_z [1/(z-gamma(s))]
       = -(1/gamma'(s)) partial_s [1/(z-gamma(s))]

and integration by parts transfer each additional Cauchy-kernel derivative to a smooth density; cutoff derivatives are nonsingular. Derivatives falling on J are smooth, uniformly in the other characteristic variable up to its boundary. The same argument applies separately in w. The original logarithmic kernel itself is locally integrable with a uniform O(delta |log delta|) bound. These facts yield the claimed joint C2 one-sided extension of U0. Differentiation along the physical diagonal agrees with the original physical C2 derivatives.

For literature orientation only, Young arXiv:2301.12287, Theorem 1.4.3, states the Holder-density jump formula on a smooth contour away from its endpoints. Its proof and Basic Lemma were read in extracted lines 1155-1422. The text refers the tangential geometric step to another source; the nearest-point estimate above pays that step directly for the stronger smooth data used here. No uninspected theorem from that referenced source is imported.

## Corner calculation

Orient Gamma counterclockwise by arclength gamma(s), write tau=gamma'(s), and nu=-i tau, the material-to-fluid normal. In Wirtinger coordinates the wall identities are

    U0_z tau + U0_w conjugate(tau)=0,
    -i U0_z tau + i U0_w conjugate(tau)=q.

Consequently, on the physical diagonal,

    U0_z tau= i q/2,       U0_w conjugate(tau)= -i q/2,
    U0_z nu=q/2,          U0_w conjugate(nu)=q/2.          (1)

Use product tubular coordinates

    z=gamma(s+delta)+t_z nu(s+delta),
    w=conjugate(gamma(s-delta))+t_w conjugate(nu(s-delta)),

where t_z,t_w are nonnegative and strictly positive in G x G*. Taylor expansion of the one-sided C2 extension about (gamma(s),conjugate(gamma(s))) and (1) give

    U0(z,w)=q(s)/2 [t_z+t_w+2i delta]
                 + O((t_z+t_w+|delta|)^2).                (2)

The constant is uniform on a sufficiently short closed wall arc. If |q(s)|>=c0>0 there, the modulus of the linear term is bounded below by

    c0/(2 sqrt(2)) [t_z+t_w+2|delta|].

After shrinking the neighborhood, the quadratic remainder is strictly smaller whenever t_z+t_w+|delta|>0. Thus U0 has no zero in this local exterior product. Its only zeros in the corresponding small product closure lie on the physical diagonal wall. This is a one-sided barrier, not an assertion of analytic continuation across Gamma.

## Why the arriving component is on this sheet

Since H(a,conjugate(a)) is nonzero, it remains nonzero in a product neighborhood. On C in that neighborhood M004 gives

    R=4pi V/H,       exp R=P.

The one-sided trace U0(a,conjugate(a))=0 implies
4pi V/H tends to L0(a,conjugate(a)) at the corner. Hence on C sufficiently near the corner, R-L0 lies in 2pi i Z and has modulus less than pi. It must equal zero. Therefore U0=0 at every such point of C, contradicting the local barrier (2). The neighborhood contains no points of C. QED.

## Consequence and exact unpaid step

The same physical source pairing used on the outer wall gives on the inner wall

    integral_Gamma q conjugate(H) ds
        = -(1/(2pi)) integral_S1 |F|^2 dtheta <0.

Therefore qH is not identically zero on Gamma, and there is a nonempty open wall arc on which the theorem excludes physical diagonal corner accumulation. This pairing is reuse of the actual-source identity, not a new positivity law for off-diagonal endpoints.

The first unpaid implication for this route is: the actual component must encounter a prohibited regular diagonal corner, or another endpoint with an incompatible exact source constraint. Nothing here forces that implication. Nonlocal mixed traces in N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md remain present. In particular an arriving logarithmic sheet at H=0 cannot be replaced by the physical sheet by this argument.

## Reproduction and scope

Read M004 and its actual-source definitions, apply the displayed tubular-coordinate derivatives, and retain the H-nonzero sheet identification. The theorem remains valid with a general smooth Dirichlet field admitting the same source lift; it alone does not exploit enough of the single incoming atom to close N2. Status: author proof / AUDIT_FINDING_ONLY pending independent checking; original target UNRESOLVED, whole-problem verifier NOT_COVERED.



---

Source: math/M_FULL_CLASS_ZERO_COMPONENT_012.md
SHA256: beae13275800d2550634d4c6d4464dc029c12a7ba8fd0c67a3ec40d5b2af6ed5

# M / R002 / a canonical actual zero component for every remaining comparison geometry

RH_MODE=RETHLAS_ONLY. Exact scoped author theorem. This removes strict nesting from the EXISTENCE of the M004 source-compatible component. It does not remove the unresolved exclusion of that component and does not prove COMPLETE N2 or COMPLETE X2.

## Original hypotheses and conclusion

Assume two distinct original smooth Jordan materials have equal complete complex far fields for the same preselected k>0,d and coefficient-one plane wave. Let E be the common unbounded fluid, let Omega_fill be its filled Jordan envelope supplied by the exact R001 reduction, and retain all hidden common-fluid fields separately.

Then at least one original index j has a nontrivial analytic zero-arc germ of its ACTUAL field U_j, lying strictly in G_j and belonging to the OTHER original wall. For that index, put

    Omega_j=G_j x G_j*,  P_j=(z-a_j)(w-conjugate(a_j)),  a_j in D_j.

The same actual-source functions V_j,H and reflected phase as in M004 have a proper determinant. A closed irreducible component C_j carrying the selected germ has connected proper normalization S_j on which

    R_j=4pi V_j/H is globally holomorphic,
    exp R_j=P_j,
    V_j=H R_j/(4pi),  V_j#=H# R_j/(4pi).

Thus this is a canonical ACTUAL two-phase zero lift, not merely a zero of an eliminated determinant. Every loop has characteristic winding sum zero. No escaping full punctured-disk end is possible. At any physical diagonal source corner with q_j H nonzero the component cannot accumulate.

In the strictly nested case one can choose j to be the inner material and the initial arc on the outer wall. In the nonnested case at least one exposed arc of the filled envelope supplies such a germ. No claim is made that the entire other wall lies in G_j, that a physical closed oval exists in the nonnested component, or that either field is identified in hidden fluid.

## Dependencies, with exact scope

- R001 B/BOUNDARY_JET_PROOF_001.md, C/EXPOSED_GEOMETRY_DRAFT.md and C/ACTIVE_FILLED_CELLS.md, with ROOT_ERRATA_001.md: full-class finite exposed-vertex reduction, connected filled envelope, actual weak source q_* on its full piecewise smooth boundary. The historical BO placeholder is supplied by B's self-contained planar proof; no unread C033 acceptance is used.
- Original two-dimensional source identity and Rellich/UCP.
- I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md: actual V_j,H on Omega_j, retaining the original incoming plane and integer-Hankel logarithms.
- M004 sections 2 and 4: determinant properness for ANY one actual original obstacle, and quotient continuation from ANY actual nonzero-H common-zero germ. These proofs do not use strict nesting after the germ has been supplied.
- L/ISOLATED_END_ADDENDUM.md: its explicit reciprocal-coordinate proof of the full punctured-end exclusion; this is a mathematical dependency, not an acceptance label.
- M008: the one-sided actual source corner calculation. Its proof applies to any selected actual zero component, without an outer closed loop.

The first three R001 files and errata were read in full by root before this synthesis. Boundary/source normalizations and weak spaces remain unchanged.

## 1. One actual entire source function for both obstacles and the envelope

Let F be the common far field. For either actual source,

    H(z,w)=-integral_Gamma_j J0(k sqrt((z-y)(w-conjugate(y))))q_j(y)ds.

The entire power series and angular identity show that its physical values equal

    H(x)=(1/(2pi))integral_S1 exp(ik theta dot x)F(theta)dtheta.

Hence the two entire complexifications are identical. The same identity holds with the envelope source q_* because its actual far field is F. This is equality of an entire source function, not equality of hidden total fields.

The actual F is nonzero: otherwise outgoing uniqueness would force s_j=0, contradicting the zero trace of the unit-modulus plane on the nonempty original wall.

The envelope pairing is therefore

    integral_boundary(Omega_fill) q_* conjugate(H) ds
        =-||F||_2^2/(2pi)<0.                              (1)

Here q_* is L2 on the finite-length Lipschitz boundary, equals the corresponding original q_k on each exposed open arc, and has no separate point-source contribution at the finitely many vertices. The integral is legitimate in precisely these actual weak/source spaces.

## 2. Select a genuine arc strictly inside the other exterior

The vertices have arclength measure zero. Thus (1) implies some exposed open arc contains a point where both q_* and H are nonzero. Shrink to an arc on which both remain nonzero.

Suppose this arc belongs to Gamma_k. It contains no exposed intersection vertex and lies locally outside the closure of the other material D_j, j different from k. Indeed, an exposed point not on the other wall cannot be inside the other material, because no common exterior points would then approach it. A smaller neighborhood is contained in G_j.

The field U_j is consequently analytic throughout that neighborhood. On the E side it equals U_k; taking the genuine exterior limit gives U_j=0 on the arc and its normal derivative there equals q_*=q_k. The gradient is nonzero. A nonzero real projection of that gradient and the analytic implicit-function theorem make the whole selected smooth arc real analytic locally. Its complexification is a common zero germ of U_j and U_j# inside Omega_j. The nonzero H condition holds on this germ.

This reasoning uses the OTHER actual exterior at an exposed arc only. It imposes no zero trace on hidden wall arcs.

In the nested case the envelope is the outer material, so the other index is the inner material. In the nonnested case no change of field inside hidden fluid is needed to select this one arc.

## 3. The global actual lift

For this actual j, the source formula is

    U_j=V_j-H L/(4pi),  U_j#=V_j#-H# L/(4pi), exp L=P_j.

M004's properness proof uses only this single actual obstacle: if D_j^hol=V_j H#-V_j# H vanished identically, the physical asymptotics of U_j and the entire J0-source H would give four distinct frequencies c-1,c+1,1-c,-1-c for c=d dot theta outside {-1,0,1}. Averaging each frequency forces F(theta)=0 and then F=0, impossible. Therefore the determinant is proper on the connected product Omega_j.

Choose its global irreducible component containing the selected complex wall germ, with connected proper normalization S_j. H is not identically zero on it. The meromorphic quotient R_j=4pi V_j/H equals the actual logarithm on the initial open germ. The identity theorem gives exp R_j=P_j off the discrete zeros of H. At any candidate pole, R_j'=P_j'/P_j is holomorphic because P_j never vanishes on Omega_j; hence no pole exists. Both zero equations extend, including through H=0 and determinant singularities.

All steps are the complete M004 proof with the newly justified germ replacing the nested outer oval. No global coordinate projection degree or smooth-wall Schwarz function is inferred.

## 4. End restrictions and what changes in the nonnested case

The global logarithm gives wind(z-a_j)+wind(w-conjugate(a_j))=0 on every loop. Proper normalization prevents escape over a compact subset of Omega_j.

For a holomorphic map from a full punctured disk into Omega_j, reciprocal coordinates 1/(z-a_j) and 1/(w-conjugate(a_j)) are bounded because the material contains a disk about a_j. They extend over the puncture; consequently the original coordinates are meromorphic. A finite limiting source-boundary value is excluded by the open mapping theorem. A pole has negative order, and no coordinate can have a positive zero order relative to an interior a_j. The zero winding sum therefore excludes all poles. Both coordinates stay in a compact subset of Omega_j, and properness excludes an escaping punctured end. This proof does not apply to a general annular boundary continuum.

M008 additionally excludes physical diagonal limits (a,conjugate(a)) where q_j(a)H(a) is nonzero. At an exposed transverse vertex, however, the R001 reduction gives q_j=0. Such vertices are exactly among the allowed exceptions. This links the global continuation restriction to X1's actual critical endpoint problem; it does not solve that problem.

Unlike the nested case, the chosen germ in the nonnested case need not continue along a complete physical zero oval in G_j. It may meet a source boundary at a switch. Its existence and global lift remain valid, but one may not assign it the winding of the full other wall.

## First unpaid arrow and reproduction

The full original comparison system must force an incompatibility of this actual component or of the complete remaining source/cell coupling. The construction alone does not force an impossible end, a nonzero radial deck, an interior/exterior branch identification, or equality of hidden fields.

To reproduce, first verify the exact R001 envelope source and the pairing (1), select the other-exterior arc as in section 2, then replay all of M004's actual-source and normalization arguments. Retain the q_j=0 exception at every exposed switch when applying M008. This is a full-class necessary continuation structure; original target UNRESOLVED, complete N2/X2 NOT_COVERED, no whole-problem verifier called.



---

Source: reviews/source_scope/frozen/ACTUAL_SOURCE_HARDY_SPLIT_001.md
SHA256: 2c1ae9bf56d93253f48d44aa23352c8823aeac695448fbdae15043008412d6f5

# Actual source characteristic branches and the universal plane-wave Hardy part

R002 X2 author derivation. RH_MODE=RETHLAS_ONLY. Exact source structure; no complete switching-graph exclusion. Terminal verdict: CHECKPOINT.

## 1. Statement

Let D be any one of the original smooth Jordan obstacles, q its actual material-to-fluid normal derivative, and p(x)=exp(ik d dot x) with coefficient exactly one. Let S q use Phi=(i/4)H_0^(1), so S q=p in D. Choose a physical center o in D and characteristic coordinates z=x_1+i x_2, w=x_1-i x_2, with a=o_1+i o_2 and b=bar a.

Split the actual single layer into its two characteristic logarithmic parts, with compatible interior branches as in section 2. Each interior part has an entire extension to C^2. There is an entire Helmholtz wave H_q, represented by an actual analytic Herglotz density determined by q and the branch choice, such that
\[
A_q^{\rm in}=P_+ +H_q,\qquad B_q^{\rm in}=P_- -H_q.
\tag{1.1}
\]
Here P_++P_-=p, and P_+ is the nonnegative angular Fourier-Bessel part of the exact plane wave, with half of mode zero; P_- is its nonpositive counterpart, also with half of mode zero. Every signed angular coefficient is retained. Neither P_+ nor P_- has an L^2 incoming density: their nonzero half-sequence of incoming Fourier coefficients has constant modulus fixed by the unit plane-wave amplitude.

For an actual same-data pair, the difference of the two exterior A-parts is single-valued on E and extends to an entire Helmholtz wave with analytic Herglotz density; the B-difference is its negative. This follows from the full far-field equality and retains all actual source densities. If the interiors overlap, the difference of the two interior A-parts is also such an analytic Herglotz wave (using a common center in the overlap).

This isolates the original incoming atom in the individual interior branches. It does not identify an interior branch with an exterior branch, and it does not prove the complete X2 exclusion.

## 2. Exact split kernel and branch choice

Put lambda=k^2/4, t=z-u, s=w-v, and H_0=0, H_n=sum_{j=1}^n 1/j. Define
\[
R(t,s)=\sum_{n=0}^\infty\frac{(-\lambda)^n t^n s^n}{(n!)^2},
\]
\[
K_z(t,s)=\sum_{n=0}^\infty
 \frac{(-\lambda)^n t^n s^n}{(n!)^2}(\log t-H_n),
\quad
K_w(t,s)=\sum_{n=0}^\infty
 \frac{(-\lambda)^n t^n s^n}{(n!)^2}(\log s-H_n).
\tag{2.1}
\]
Let
\[
c_k=\frac i4-\frac{\gamma+\log(k/2)}{2\pi}.
\]
The required fundamental solution is exactly
\[
\Phi=-\frac1{4\pi}(K_z+K_w)+c_k R.
\tag{2.2}
\]
Thus set
\[
A_q(z,w)=\int_\Gamma q(y)
 \left[-\frac1{4\pi}K_z(z-u,w-v)+\frac{c_k}{2}R(z-u,w-v)\right]ds_y,
\tag{2.3}
\]
and define B_q by replacing K_z with K_w.

The logarithms are branches, not a Schwarz function of Gamma. For each source u on Gamma, choose a holomorphic logarithm ell_u(z) of z-u on D. Such a logarithm exists because D is simply connected and u is on its boundary. Its value at a can be chosen measurably with bounded argument; along the source curve a branch discontinuity at a chosen source cut is allowed. Define the w-branch by ell_u^*(w)=overline{ell_u(bar w)}. Then on the physical interior diagonal w=bar z,
\[
\ell_u(z)+\ell_u^*(\bar z)=2\log|z-u|.
\]
On compact subsets of D the logarithms are uniformly bounded in the source parameter: use their fixed values at a and integrate 1/(z-u) along finitely many paths compactly contained in D. Consequently A_q is holomorphic on D times C, and B_q is holomorphic on C times D^*, where D^* is the reflected complex-plane domain.

Termwise differentiation is legitimate locally. The identity H_n-1/n=H_{n-1} gives
\[
(\partial_t\partial_s+\lambda)K_z=0,\qquad
(\partial_t\partial_s+\lambda)K_w=0
\]
away from their respective logarithmic cuts. Each split layer therefore solves the complex Helmholtz equation on its stated domain.

Since the full actual layer equals p on D, the two holomorphic functions satisfy
\[
A_q+B_q=p\quad\hbox{on }D\times D^*.
\tag{2.4}
\]
To justify the product identity, first it holds on the real interior diagonal. In a small neighborhood of a diagonal point, substitute the complex linear coordinates z=x+iy,w=x-iy; the holomorphic difference has a Taylor expansion and vanishes for real x,y in an open set, so all coefficients vanish. The identity theorem then covers the connected product.

## 3. Entire extension from the infinite cross, proved directly

Define F=A_q on D times C and F=p-B_q on C times D^*. Identity (2.4) makes F holomorphic on their union.

Here is an elementary proof that this cross has an entire extension in this situation. Choose a small r>0 such that the disks |z-a|<=r and |w-b|<=r lie in D and D^*, respectively. Expand F at (a,b):
\[
F(z,w)=\sum_{m,n\ge0}c_{mn}(z-a)^m(w-b)^n.
\]
For every large R, the two bidisks with radii (R,r) and (r,R) belong to the cross. Cauchy estimates give
\[
|c_{mn}|\le M_R\min(R^{-m}r^{-n},r^{-m}R^{-n}).
\tag{3.1}
\]
For a prescribed target radius rho, choose R>rho and Rr>rho^2. In the half-plane of indices m>=n, use the first bound:
\[
|c_{mn}|\rho^{m+n}\le
M_R(\rho/R)^{m-n}(\rho^2/(Rr))^n.
\]
This is summable. Use the other bound when n>m. Hence the Taylor series converges absolutely on every target bidisk and defines an entire function. It agrees with F by uniqueness on the connected cross.

Call this extension A_q^in, and set B_q^in=p-A_q^in. Both are entire Helmholtz solutions by the identity theorem. The result uses no analyticity of Gamma and no continuation across an actual exterior source cut.

## 4. Growth on characteristic axes from the actual compact source

For fixed z=a in D, the logarithm ell_u(a) is uniformly bounded over Gamma. Using H_n<=n for n>=1 and
\[
\sum_{n\ge0}\frac{T^n}{(n!)^2}\le e^{2\sqrt T},
\qquad
\sum_{n\ge1}\frac{nT^n}{(n!)^2}\le T e^{2\sqrt T},
\]
the actual integral (2.3) gives constants C,A,M such that
\[
|A_q^{\rm in}(a,w)|\le C(1+|w-b|)^M e^{A\sqrt{|w-b|}}.
\tag{4.1}
\]
The analogous bound holds for B_q^in(z,b). Only compactness of Gamma, integrability of actual q, and a positive distance from o to Gamma are used. Branch choices change the constants and an entire R-source term but not the growth class.

Write d=(cos alpha,sin alpha) and p_0=exp(ik d dot o), so |p_0|=1. Define the entire Helmholtz solutions P_+,P_- by their characteristic-axis data:
\[
P_+(z,b)=p_0\left(e^{(ik/2)e^{-i\alpha}(z-a)}-\frac12\right),
\quad P_+(a,w)=\frac{p_0}{2},
\tag{4.2}
\]
\[
P_-(z,b)=\frac{p_0}{2},
\quad P_-(a,w)=p_0\left(e^{(ik/2)e^{i\alpha}(w-b)}-\frac12\right).
\tag{4.3}
\]
Their entire existence follows directly from the Fourier-Bessel series in section 5, and uniqueness from the coefficient recurrence for the Helmholtz equation. Their sum is the original p.

Let H_q=A_q^in-P_+. Then
\[
H_q(a,w)=A_q(a,w)-p_0/2,
\quad
H_q(z,b)=p_0/2-B_q(z,b).
\tag{4.4}
\]
Both characteristic-axis functions satisfy the order-one-half finite-type bound (4.1). These are explicit actual-source formulas for H_q; no remainder is chosen freely.

## 5. Axis bounds imply an analytic Herglotz density

Let H be any entire Helmholtz solution with characteristic-axis bounds of the form (4.1) on both axes. Write
\[
H(z,b)=\sum_{m\ge0}f_m(z-a)^m,\qquad
H(a,w)=\sum_{m\ge0}g_m(w-b)^m,\quad f_0=g_0.
\]
Taking a Cauchy circle of radius m^2 (or a fixed larger scaling of it) gives, for m>=1,
\[
|f_m|+|g_m|\le C B^m m^{-2m},
\tag{5.1}
\]
after absorbing the fixed polynomial factor into B^m. Thus the angular coefficients
\[
c_m=m!(2/k)^m f_m,\quad
c_{-m}=m!(2/k)^m g_m,\quad c_0=f_0
\tag{5.2}
\]
obey
\[
|c_m|+|c_{-m}|\le C B_1^m/m!.
\tag{5.3}
\]
Indeed m!<=m^m implies (m!)^2<=m^{2m}, which is enough for this estimate.

The entire Helmholtz solution is therefore
\[
H(o+r(\cos\theta,\sin\theta))
=\sum_{m\in\mathbb Z}c_mJ_{|m|}(kr)e^{im\theta}.
\tag{5.4}
\]
This is checked by expanding each Bessel function; the prescribed two axis series determine every Taylor coefficient through
\[
(m+1)(n+1)h_{m+1,n+1}=-\lambda h_{mn}.
\]
Consequently (5.4) agrees with H on all of C^2, not only on real points.

Define
\[
g_H(\beta)=\frac1{2\pi}\sum_{m\in\mathbb Z}
 i^{-|m|}c_m e^{im\beta}.
\tag{5.5}
\]
The factorial bound makes this a periodic entire function of the complex angular variable beta, hence in particular an analytic L^2 density. Expanding the plane wave and integrating termwise gives the exact representation
\[
H(x)=\int_0^{2\pi}g_H(\beta)
 e^{ik(\cos\beta,\sin\beta)\cdot(x-o)}\,d\beta.
\tag{5.6}
\]
This is the Herglotz representation used in (1.1).

For P_+, the coefficients in the basis (5.4) are
\[
c_0=p_0/2,\qquad
c_m=p_0 i^m e^{-im\alpha}\ (m>=1),\qquad
c_m=0\ (m<=-1).
\tag{5.7}
\]
For P_- the signs of m are reversed. Thus their incoming Fourier coefficients do not tend to zero on the indicated half-axis. Their sum has exactly the single Dirac mass at alpha with the original unit coefficient, translated by p_0. In particular neither half can be replaced by an L^2 density or by finitely many modes.

## 6. Actual equal-data exterior differences

Now take the two original sources and write sigma=q_1 delta_Gamma1-q_2 delta_Gamma2. Full far-field equality gives
\[
\int R(z,w;u,v)\,d\sigma(u,v)=0\quad\hbox{for all }(z,w)\in C^2.
\tag{6.1}
\]
For real observation x this follows by expressing R(x-y)=J_0(k|x-y|) as the angular average of plane waves and using the exact far-field source formula; the entire identity follows by analytic continuation.

Take exterior split branches on a common cover of E and its reflected domain. The actual R001 filled envelope has connected closure and a single Jordan boundary, and both original source curves lie in that closure. For every closed loop in E, its winding number is constant on this connected filled set. Thus all source points acquire the same integer logarithmic increment. This connected-envelope input is essential: on an arbitrary multiply connected common exterior, vanishing of the total R-source would not cancel separately weighted component windings.

A loop of winding number n therefore changes the A-difference by

\[
-\frac {in}2\int R\,d\sigma=0.
\]
Thus A_1^out-A_2^out is single-valued on E times C. The B-difference is single-valued on C times E^*. Their sum is zero on the real exterior diagonal, hence on E times E^*. Apply the cross-extension proof in section 3, using any small disk contained in E and its reflection. The A-difference extends to an entire Helmholtz function H_out, and the B-difference to -H_out.

At a center o_E in E the actual integral for the A-difference has the characteristic-axis bound in w, and the B-difference has it in z. Section 5 therefore gives an exact analytic Herglotz density for H_out.

If D_1 intersection D_2 is nonempty, use a common center in that overlap for the interior splittings. Then
\[
A_1^{in}-A_2^{in}=H_{q_1}-H_{q_2}
\]
is likewise an entire analytic-density Herglotz wave. This conclusion needs no assumption about equality of hidden-fluid fields.

The exterior and interior entire functions need not agree. They are extensions of different branches. Identifying them across the full graph, or identifying an individual interior half with an exterior half up to an analytic Herglotz wave, would require a new global continuation theorem.

## 7. Why this does not yet exclude the incoming atom

The actual coefficient-one atom has been isolated exactly in P_+ and P_-. It disappears automatically when subtracting the two interior source representations because they have the same p. The equal-data exterior difference is also regular in the Herglotz sense, by (6.1). Therefore comparing only these two differences does not leave a nonzero atom to contradict.

One would need a graph-driven branch relation that retains an individual P_+ or P_- while all remaining terms have analytic Herglotz density. Such a relation is not proved. Endpoint logarithmic coefficient cancellation gives only finite-jet information and cannot identify those actual branches. A physical Green-form period is also insufficient, as GLOBAL_GREEN_PERIODS_001.md shows.

This is not an abstract finite-dimensional or factorial-norm exclusion: the source kernels and full unit-amplitude Hardy coefficients are explicit, but the global branch connection remains unpaid. Hidden-fluid cross traces remain in the complete Cauchy/source system.

First open arrow for this source route: derive a valid global relation connecting the actual interior and exterior characteristic branches, with its continuation domains and hidden sheets specified, that retains a nonzero plane-wave Hardy component.

First open arrow for complete X2 remains the actual fixed-source simultaneous conormal-range nonmembership. Coverage: NOT_COVERED.

## 8. Search, source audit, and reproduction

Native search_arxiv_theorems for the axis-growth/Herglotz and cross-extension claims is saved as raw/search_008.json; no matching theorem was returned. Every assertion used here is proved by the displayed series, two-radius Cauchy estimate, and Fourier-Bessel reconstruction.

The characteristic kernel split agrees with the structure discussed in Savina arXiv:1009.1262, whose complete proof was previously read, but the required normalization and all calculations are derived here. No reflection theorem or Schwarz function for the smooth wall is imported.

A separate range-regularity search (raw/search_007.json and raw/web_003-005.json) returned Herglotz approximation results and penetrable-medium non-scattering criteria. Hovsepyan and Vogelius, Scattering of plane waves, arXiv:2509.19716, was downloaded and read completely, including every proof. Its constant positive material parameters (a,q), transmission Cauchy conditions, and resulting positive volume integrals are absent from this two-obstacle source system. Its results are not invoked.

Reproduce (2.2) from the convergent Bessel series, verify the harmonic-number recurrence, and follow the cross Taylor estimate (3.1). Compute the actual axis source integrals (4.4), then use Cauchy radii m^2 to obtain (5.3). Finally use exact same-data moments to check (6.1) and its exterior monodromy cancellation. No new measured illumination, truncation, physical same-data optimization, or numerical inference is used.

No whole-problem verifier was called. This is an author source decomposition, not a claimed complete proof.


---

Source: reviews/source_scope/frozen/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md
SHA256: a3da0a1871925ba18258d82f0f021c180235483ab5e531e75ccf94bbe90b5be4

# M / R002 / an intrinsic Hardy source class and its exact cancellation rule

RH_MODE=RETHLAS_ONLY. Author synthesis using X2's actual-source split. The theorem below removes dependence on the chosen physical expansion center. It does not supply the missing global branch relation.

## Hypotheses and statement

Fix the original k>0 and d=(cos alpha,sin alpha). For a physical center o, let P_+^o and P_-^o be the entire Fourier-Bessel halves of the SAME coefficient-one plane p(x)=exp(ik d dot x), with half the zero mode, as defined in X2/ACTUAL_SOURCE_HARDY_SPLIT_001.md. Let Hcal be the vector space of entire Helmholtz waves represented by periodic entire angular densities whose Fourier coefficients satisfy C B^|m|/|m|! for some C,B.

Then:

1. P_+^o-P_+^{o'} and P_-^o-P_-^{o'} belong to Hcal for every pair of physical centers, with explicit densities below.
2. For finite scalars t_j and centers o_j, sum_j t_j P_+^{o_j} belongs to Hcal if and only if sum_j t_j=0. The same assertion holds for the negative halves.
3. Therefore the actual interior source branch A_q^in has one center-independent nonzero class [P_+] modulo Hcal for EVERY original obstacle. Branch changes of its logarithms alter only the Hcal remainder. Subtracting two interior branches cancels that class, independently of source geometry.

No exterior branch is identified with an interior branch. No extra illumination is measured.

## The distributional density with exact normalization

Put omega(beta)=(cos beta,sin beta), t=beta-alpha, and define the periodic distribution

    h_+(t)=(1/(2pi)) [1/2+sum_(m>=1) exp(i m t)].

The series is understood as its Abel limit, or equivalently by pairing its bounded Fourier coefficients with rapidly decreasing Fourier coefficients of a smooth periodic test function. The exact physical angular density of P_+^o, expressed against exp(ik omega(beta) dot x), is

    g_o(beta)=M_o(beta) h_+(beta-alpha),
    M_o(beta)=exp(ik [d-omega(beta)] dot o).               (1)

Indeed the centered density has coefficients p0 exp(-im alpha)/(2pi), m>0, with half its constant term and p0=exp(ik d dot o). Multiplication by exp(-ik omega(beta) dot o) converts the centered Herglotz kernel into the physical kernel. This is exactly (1); it is not an arbitrary distribution chosen to match one trace.

For reference, the same distribution is

    h_+(t)=delta_per(t)/2+(i/(4pi)) PV cot(t/2).           (2)

This identity follows directly from the Abel kernels: the real part is half the Poisson approximate identity, while the imaginary part tends to the periodic principal-value cotangent. Alternatively its Fourier coefficients give (2) term by term. The Abel formula alone suffices below.

## Center changes cancel the pole, with no remaining atom

Let a(beta)=M_o(beta)-M_o'(beta). It is periodic entire and a(alpha+2pi l)=0 for every integer l. Multiplying the Abel kernels by a and taking the limit gives the ORDINARY function

    g_o-g_o'
      = a(beta)/(4pi) * [1+exp(i(beta-alpha))]/
                         [1-exp(i(beta-alpha))].         (3)

At every apparent pole beta=alpha+2pi l the numerator a has a zero, so all such singularities are removable. There is no delta term, since a(alpha)=0. One can justify the ordinary-function limit without a distribution shortcut: after factoring a by 1-exp(i t), the remaining ratio (1-exp(i t))/(1-r exp(i t)) is uniformly bounded for r near one, and tends to one away from t=0. Dominated convergence applies on the compact real circle. Formula (3) thus defines a periodic entire density.

It has factorially decreasing Fourier coefficients. On the horizontal lines Im beta=+/-Y with Y>=1, the rational factor in (3) is uniformly bounded and

    |M_o(beta)|+|M_o'(beta)| <= C exp(C0 exp Y).

The entire removable extension is bounded on the intervening compact strip. Shift the Fourier contour to the sign giving exp(-|m|Y), and choose exp Y proportional to |m| for large |m|. This gives a bound C(B/|m|)^|m| and hence C B^|m|/|m|!, since |m|!<=|m|^|m|. Therefore (3) represents a wave in Hcal, proving the first assertion for P_+. The P_- difference is its negative because P_+^o+P_-^o=p is independent of o.

## Nonzero total coefficient cannot be regular

By the first assertion,

    sum_j t_j P_+^{o_j}
       = (sum_j t_j) P_+^{o_0} + H,   H in Hcal.         (4)

The positive angular coefficients of the centered incoming density of P_+^{o_0} have constant nonzero modulus; they do not tend to zero. In contrast, an Hcal density has factorially decreasing coefficients. These properties cannot cancel if sum_j t_j is nonzero.

For completeness, the angular representation of an entire Helmholtz wave is injective on periodic distributions of this type. Its centered Fourier-Bessel expansion has coefficient i^m J_m(kr) times the density's m-th Fourier coefficient. If the entire wave is zero, the coefficient vanishes for every r; J_m is not identically zero, so every density coefficient is zero. This argument does not divide by J_m at one possibly resonant measurement radius. Thus the nonregular density cannot represent an Hcal wave. Equation (4) proves the iff assertion.

The argument for P_- uses its negative half-axis. The zero-mode convention is retained throughout; changing it only adds a multiple of the regular entire J0 wave.

## Actual source interpretation and both phases

X2 proved from the exact compact actual density and the interior identity S q=p that

    A_q^in=P_+^o+H_q^o,      B_q^in=P_-^o-H_q^o,
    H_q^o in Hcal.

That proof uses all signed modes, the actual plane amplitude, and a two-radius cross-extension argument; no Schwarz function is assumed. Equations (3)-(4) now make its nonregular class intrinsic even when different local constructions use different centers.

Changing the source logarithm branches adds a bounded measurable integer multiple of the compact J0 source kernel. Its angular density is an integral of exp(-ik omega(beta) dot y) against that fixed compact source. The same contour estimate proves factorial coefficient decay. Hence this changes only Hcal. This statement is about actual allowed branch choices, not a free source adjustment.

Conjugating the physical field sends the unit direction d to -d and reverses angular signs. Thus the reflected positive half is the negative half for the opposite incident direction, modulo the corresponding regular center correction. The two original phases must both be retained; this operation does not identify the two incoming atoms or add a new experiment.

## Exact method boundary

Any valid identity that equates a finite sum of INDIVIDUAL interior A branches with a wave in Hcal must have total coefficient zero. In particular a legally proved relation retaining one uncancelled individual branch would contradict the original unit source.

However, the identities currently established by equal data have balanced coefficients: A_1^in-A_2^in is regular, and A_1^out-A_2^out is regular on its separately proved continuation. Neither supplies the missing identification between interior and exterior branches. A formal graph that assumes this identification would simply put the desired contradiction into its edges.

The first unpaid step remains a legal full-geometry continuation or source relation with an uncancelled class, or a different incompatibility in the actual complete comparison system. The present theorem pays center and branch-choice ambiguity, not that step.

## Reproduction and dependencies

Reconstruct X2's full source split first. Then verify (1) from the signed Jacobi-Anger coefficients, cancel the simple cotangent poles in (3), shift periodic Fourier contours, and use all radii rather than a nonresonance assumption for injectivity. Native search is saved in runtime/M_hardy_center_native_search_011.json; its three returned results were not applicable and none was imported. Every additional assertion is proved above. Original target UNRESOLVED; whole-problem verifier NOT_COVERED.



---

Source: lanes/X2/ACTUAL_BRANCH_COCYCLE_001.md
SHA256: b282c8266397b2559362b7ed76059cab4b0a398ec6dba67cc24816e1edeec588

# Actual characteristic branch transitions and the hidden-component cocycle

R002 X2 author calculation. RH_MODE=RETHLAS_ONLY. This is a complete diagnostic of the proposed cocycle route, not a complete switching-graph exclusion. Terminal verdict: CHECKPOINT.

## 1. Exact setting, dependencies, and statement

Keep the original coefficient-one plane p=exp(ik d dot x), k>0, and both original actual sources q_j ds on their entire smooth Jordan walls. Use precisely the characteristic split A_j,B_j of ACTUAL_SOURCE_HARDY_SPLIT_001.md, with Phi=(i/4)H_0^(1) and the material-to-fluid q_j. Every source integral below uses these actual densities.

Let Hcal denote the vector space of entire Helmholtz waves represented against exp(ik omega(beta) dot x) by periodic entire angular densities whose Fourier coefficients obey C B^|m|/|m|! for some C,B. Its constants may depend on the wave. The full proof of M_INTRINSIC_HARDY_SOURCE_CLASS_011.md was read: it proves that this class is unchanged by physical center shifts, that [P_+] is a nonzero center-independent class, and that a finite sum of individual interior A branches is in Hcal exactly when the sum of their coefficients is zero. The parent theorem does not identify any interior and exterior branches.

The results proved here are:

1. A fixed compact source arc, including any bounded integer source-branch weighting, gives an Hcal wave through its R=J_0 kernel. But crossing an analytic source arc gives an additional MOVING-ENDPOINT R integral. Being an R integral does not make that term an Hcal wave.

2. For EVERY one of the actual obstacles, its exterior A branch minus its entire interior A extension cannot agree with an Hcal wave on any open exterior chart. This follows directly from the unit plane wave and characteristic-axis growth. It needs no extra wall analyticity, no auxiliary illumination, and no free density.

3. On each actual hidden common-fluid component C, the exact defect from the known E transition is
       T_C^A = J_1^C-J_2^C+(H_in-H_out),
where J_j^C=A_j^{out,C}-A_j^{in}. Its B counterpart is retained and
       T_C^A+T_C^B=U_2-U_1
on the physical diagonal in C. No argument here makes either defect an Hcal wave.

4. The available continuation across an exposed wall identifies an exterior branch of one source with an exterior branch of the other source plus H_out. It does not identify the continued branch with that source's interior extension. Thus the currently justified relations remain balanced in the intrinsic Hardy class.

The complete global exclusion is NOT_COVERED. The first missing step for this route is a legally established relation on the actual full graph that either controls the hidden defects or retains an unbalanced individual Hardy class.

## 2. Fixed-source R terms really are regular

Use z=x_1+i x_2,w=x_1-i x_2 and u=y_1+i y_2,v=y_1-i y_2. Then
    R(z,w;u,v)=J_0(k sqrt((z-u)(w-v)))
is defined by its entire series, not by a square-root branch.

For any fixed finite measure mu supported on a compact physical source subset,
\[
 {\cal R}_\mu(x)=\int R(x;y)\,d\mu(y)
 =\int_0^{2\pi}g_\mu(\beta)e^{ik\omega(\beta)\cdot x}\,d\beta,
 \qquad
 g_\mu(\beta)=\frac1{2\pi}\int e^{-ik\omega(\beta)\cdot y}\,d\mu(y).
 \tag{2.1}
\]
This follows by expanding the angular plane wave and integrating its constant Fourier coefficient; the resulting Bessel series is exactly R. Compactness permits all exchanges of integrals and the entire continuation.

For |Im beta|=Y,
    |g_mu(beta)| <= C exp(C_0 exp Y).
Shift the Fourier contour toward the sign giving exp(-|m|Y), and choose exp Y proportional to |m| when m is large. It follows that
    |hat g_mu(m)| <= C (B/|m|)^|m| <= C B^|m|/|m|!.
The last inequality uses |m|! <= |m|^|m|. Thus R_mu belongs to Hcal.

In particular this applies to q_j restricted to ANY fixed source arc, and to n(y)q_j(y) ds with bounded measurable integer n. Allowed changes of fixed logarithm branches, or full-source logarithmic monodromy, have precisely this form. This proves their regularity; it does not apply to an integral whose upper endpoint is the observation coordinate z.

## 3. The exact moving-endpoint term at an analytic arc

This section is a local calculation under the stated additional local analyticity. It is not an assertion that an arbitrary smooth hidden wall has a complexification.

Suppose an actual wall segment admits u as a holomorphic parameter and v=T(u), with T and the actual measure density rho(u)=q ds/du analytic near a subarc from u_0 to u_1. Freeze w in a complex neighborhood, and write
    f(z,w;u)=rho(u) R(z,w;u,T(u)).
This is holomorphic in all its variables. The only branch-changing part of A on this arc is
\[
 -\frac1{4\pi}I(z,w),\qquad
 I(z,w)=\int_{u_0}^{u_1} f(z,w;u)\log(z-u)\,du.
 \tag{3.1}
\]
The harmonic-number part of K_z and the c_k R term are entire and have no crossing jump.

Define
\[
 F(z,w;\xi)=\int_{u_0}^{\xi} f(z,w;u)\,du.
\]
Integration by parts gives
\[
 I(z,w)=F(z,w;u_1)\log(z-u_1)
       +\int_{u_0}^{u_1}\frac{F(z,w;u)}{z-u}\,du.
 \tag{3.2}
\]
The endpoint u_0 term vanishes. For a crossing away from u_0,u_1, keep the same endpoint logarithm. Fix the orientation convention that the deformed Cauchy contour in the second term acquires a positive small circuit about u=z. Its residue is -F(z,w;z). Therefore the continuation difference of I is
\[
 -2\pi i F(z,w;z).
\]
With this convention the continuation difference of A is
\[
 \frac i2\,{\cal V}_{u_0}(z,w),\qquad
 {\cal V}_{u_0}(z,w)=
 \int_{u_0}^{z}\rho(u)R(z,w;u,T(u))\,du.
 \tag{3.3}
\]
The reverse crossing changes the sign. Changing the choice of local starting point or the bookkeeping of a fixed logarithm cut adds a FIXED-source R integral, covered by section 2.

This proves the signed local formula directly. The source segment traversed between two fixed starting points must be one on which the indicated continuation is defined; there is no assumption that a whole smooth wall has a Schwarz function.

The moving-endpoint expression is a local Helmholtz solution. Indeed its z derivative contains the endpoint term rho(z), since R(z,w;z,T(z))=1. That term has zero w derivative. Differentiating the remaining integral gives
    (partial_z partial_w+k^2/4) V=0.
The identity is local and gives no entire continuation or growth estimate.

At an exposed regular wall arc, the common exterior field has an analytic continuation across the arc through the other obstacle's fluid. The original field vanishes on that arc, so the actual zero arc and conormal density are analytic at a point where the gradient is nonzero. On such a segment, the closed characteristic Green form from ENDPOINT_LOG_CANCELLATION_001.md applies and gives, with its stated orientation epsilon,
\[
 {\cal V}_{u_0}(z,w)=\epsilon i\,{\cal P}_U(z,w),\qquad
 {\cal P}_U(z,b_0)
       =2U(z,b_0),\quad b_0=\overline{u_0}.
 \tag{3.4}
\]
The full formula is
\[
 {\cal P}_U(z,w)=2U(z,b_0)
   -2\int_{u_0}^{z}U(u,b_0)\,\partial_u R(z,w;u,b_0)\,du,
\]
using U(u_0,b_0)=0. This shows that the moving primitive contains characteristic Cauchy data of the ACTUAL field. It is not merely a fixed-source moment. If it inherits singularities or nonregular growth from those Cauchy data, the entire nature of R does not remove them.

All-jet endpoint cancellation proved in the earlier draft cancels the formal germs of such primitives at a switch. It does not turn a flat remainder into an analytic continuation and does not establish (3.3) on a nonanalytic hidden arc.

## 4. An actual-source obstruction to regularizing individual wall transitions

Let D be ANY one original obstacle. Choose o in D, a=z(o), b=bar a, and an exterior logarithm chart for A_q^out. Let A_q^in denote the entire extension proved in ACTUAL_SOURCE_HARDY_SPLIT_001.md. On the available exterior chart define
\[
 J_D=A_q^{out}-A_q^{in}.
 \tag{4.1}
\]
This is an existing difference of two holomorphic functions on that chart; its definition assumes no analytic passage of A_q^out across the wall.

Claim: J_D cannot agree there with an Hcal wave on any nonempty open chart.

First, on the characteristic axis w=b, the full interior identity gives
\[
 A_q^{in}(z,b)=p_0 e^{c(z-a)}-B_q^{in}(z,b),\quad
 c=(ik/2)e^{-i\alpha},\quad |p_0|=1.
 \tag{4.2}
\]
The actual compact-source formula for B at the interior base point b proves
\[
 |B_q^{in}(z,b)|\le C(1+|z-a|)^M e^{C\sqrt{|z-a|}}.
 \tag{4.3}
\]

Second, continue the exterior A branch within the connected physical exterior to a sector at large |z|. There each source logarithm has the form
    log(z-u)=log z+log(1-u/z)+2pi i n(u),
with a bounded measurable integer branch correction n on the compact source. Along any fixed ray in that sector its modulus is bounded by C+log(2+|z|). The same series estimate used for the actual Hardy split then gives
\[
 |A_q^{out}(z,b)|
 \le C(1+|z-a|)^M[1+\log(2+|z-a|)]e^{C\sqrt{|z-a|}}.
 \tag{4.4}
\]
A finite continuation path to a selected exterior ray changes the branch only by a fixed-source R term. Such a change satisfies the same growth estimate.

Choose the ray z=a+R e^{i\vartheta} with c e^{i\vartheta}=k/2. All sufficiently large points lie outside the bounded obstacle. Equations (4.2)-(4.4) imply
\[
 J_D(a+R e^{i\vartheta},b)
 =-p_0 e^{kR/2}
  +O\!\left((1+R)^M[1+\log(2+R)]e^{C\sqrt R}\right).
 \tag{4.5}
\]
This retains the exact nonzero coefficient p_0.

Every Hcal wave, in contrast, has order-at-most-one-half finite-type growth on this characteristic axis. To check this without a growth theorem, write its entire angular density at the center o as coefficients bounded by C B^|m|/|m|!. The plane-wave Taylor series on w=b gives coefficients bounded by
    C (kB/2)^m/(m!)^2
for powers (z-a)^m. Their sum is bounded by C exp(C sqrt(|z-a|)). Center changes preserve this class, as independently proved in the parent theorem.

If J_D agreed with an Hcal wave on an open exterior chart, the identity theorem would preserve that equality along every chosen continuation path in the connected exterior, with w entire. Evaluating at w=b and along the selected far ray contradicts (4.5). This proves the claim.

The proof does not say that an arbitrary smooth wall has analytic crossing maps. When such crossing maps do exist, for example on a regular analytic exposed arc, their relation to the physical interior branch must retain a nonregular term of the type (3.3); one cannot replace every wall transition by a fixed-source R monodromy.

This is an exact obstruction inside each actual coefficient-one scattering problem. It is not a same-data counterexample and does not prove that J_1-J_2 is nonregular for an actual same-data pair.

## 5. Actual chart domains and the hidden transition formula

Let E be the actual common unbounded fluid. Let C be any connected component of the hidden common fluid
    H=(G_1 intersection G_2) minus E.
Choose actual exterior logarithm sheets on each G_j and their continuations to C; keep those choices fixed. For each j couple the w logarithms to the conjugate z paths, so that their sum on the physical diagonal remains 2 log|x-y| and A_j+B_j is the actual single layer. Different compatible source branch choices add opposite Hcal terms to A_j and B_j and do not change the regularity question.

The source-split theorem gives on E
\[
 A_1^{out,E}-A_2^{out,E}=H_{out},\qquad
 B_1^{out,E}-B_2^{out,E}=-H_{out},
 \tag{5.1}
\]
where H_out is an entire Hcal wave. The proof uses the connected filled envelope: each loop in E has constant winding on all original source points. Vanishing of the TOTAL R-source then cancels that winding. No componentwise-winding assertion on an arbitrary multiply connected domain is being made.

The intrinsic interior theorem gives an entire Hcal wave
\[
 H_{in}=A_1^{in}-A_2^{in}
       =-(B_1^{in}-B_2^{in}).
 \tag{5.2}
\]
This is valid independently of local expansion centers. H_in and H_out are separate continuations; they have not been identified.

On the chosen hidden chart define
\[
 T_C^A=A_1^{out,C}-A_2^{out,C}-H_{out},\qquad
 T_C^B=B_1^{out,C}-B_2^{out,C}+H_{out}.
 \tag{5.3}
\]
Write J_j^C=A_j^{out,C}-A_j^{in}. Direct subtraction gives the exact cocycle identity
\[
 T_C^A=J_1^C-J_2^C+(H_{in}-H_{out}).
 \tag{5.4}
\]
Thus modulo Hcal the hidden defect is the difference of the TWO actual individual wall mismatches. Neither mismatch may be deleted: section 4 proves each one is nonregular on every actual exterior chart.

On the physical diagonal, using S_j=p-U_j in G_j, all splits sum exactly and
\[
 T_C^A(x)+T_C^B(x)
   =S_1q_1(x)-S_2q_2(x)=U_2(x)-U_1(x).
 \tag{5.5}
\]
This is the actual hidden-fluid difference, not an auxiliary unknown free to choose. Its full Cauchy traces remain in JOINT_CAUCHY_RANGE_001.md and in the compactly supported field h=W_1-W_2.

Equation (5.1) says T_E^A=T_E^B=0. It does not imply (5.3) vanishes, or belongs to Hcal, because C and E are distinct components of G_1 intersection G_2. Continuing each individual source in its own connected exterior does not put both continuations on a common path that avoids both walls.

## 6. Which crossings are actually legal?

Take a regular open portion of Gamma_1 lying in G_2 and exposed to E. The exterior A_2 part is holomorphic in z across this portion and entire in w. Equation (5.1), on the E-side neighborhood, therefore provides an analytic continuation of A_1^out through that arc as
    A_2^out+H_out.
This is a justified edge between two EXTERIOR sheets.

On the inside side of Gamma_1 the actual entire A_1^in is also defined. But no identity just proved says
    A_2^out+H_out=A_1^in.
The discrepancy is a wall-crossing term, locally of the moving-endpoint form (3.3) wherever the arc is analytic. The fact that the full physical single layer is continuous, and equals p on the material side, constrains the SUM A+B. It does not identify its two individual characteristic parts.

An analogous continuation exists across a Gamma_2 exposed arc. At a finite switch, these continuations glue on the common exterior wedge. The remaining material wedge and the possible hidden overlap cannot be added to their domains by the identity theorem. The all-jet equality at the vertex does not pay that missing passage; the flat-remainder example in ENDPOINT_LOG_CANCELLATION_001.md explicitly separates these issues.

For a hidden wall segment there may be no analytic zero arc of the OTHER field and no analytic complexification of the actual source density. Even when a local analytic segment is available, (3.3) retains its moving endpoint. If a path changes source labels through a hidden component, (5.3) is the actual transition which must be inserted.

Consequently a proposed global closed relation must list actual continuation domains and these transition functions. Treating all edges as Hcal terms because full-source logarithmic monodromy lies in Hcal omits the moving-endpoint terms. It would replace the desired geometric theorem with an assumed edge.

## 7. The complete failed implication and what remains possible

The attempted proof was:

(a) full-source logarithmic periods are Hcal;
(b) E-side source differences are Hcal;
(c) therefore all graph transitions are Hcal;
(d) a closed graph relation isolates one interior [P_+];
(e) the intrinsic nonzero class contradicts that relation.

Steps (a) and (b) are proved in their actual domains. Step (c) is unsupported for hidden transitions and is false as a general assertion about individual actual wall transitions, by section 4. Step (d) is also not supplied by topology alone: the currently established relations have coefficient sum zero and automatically cancel the class.

There is no contradiction in both J_1^C and J_2^C being individually nonregular while their difference is regular on a particular component. Indeed this happens on E after inserting (5.2). Conversely no theorem here forces that cancellation on a hidden C. Thus this calculation is a precise boundary of the proposed proof, not a refutation of a still-possible same-data-specific compatibility theorem.

The route is stopped in its blanket form. A new route would have to prove a SAME-PAIR relation involving the actual moving primitives or the exact hidden defects (5.3), with all continuation paths justified, and then derive an unbalanced class or another incompatibility. Simply reusing fixed-source monodromy, formal endpoint cancellation, or center invariance would repeat already paid steps without addressing this one.

First open arrow for complete X2: the original coefficient-one source q_* cannot belong simultaneously to the two complete conormal trace ranges on complementary exposed arcs. All resonant kernels and all hidden-fluid cross traces remain retained.

## 8. Reproduction, search, and limits

Native search_arxiv_theorems for the branch-crossing/cocycle subgoal is saved as raw/search_009.json. Its returned Cauchy jump and unrelated monodromy material was not imported as a theorem. Formula (3.3) is proved directly by integration by parts and the residue of the explicitly displayed Cauchy integral; all growth and Herglotz claims are proved by convergent series and contour estimates.

To reproduce: reconstruct the actual split kernel; verify (2.1); apply the integration by parts in (3.2) with the stated circuit convention; evaluate the actual exterior and interior source expressions at w=b to obtain (4.5); then insert the definitions into (5.3)-(5.5). Finally inspect the actual domains at each crossing before using an identity theorem.

The local analytic-arc calculation is conditional exactly as stated. No Schwarz function for a general smooth original wall is used. No missing hidden field is identified, no measured derivative or new illumination is added, and no source is chosen freely. No finite-mode truncation, physical optimization, or whole-problem verifier call is involved.

Original full target unresolved. Whole-problem verification: NOT_COVERED. Terminal verdict: CHECKPOINT.


---

Source: math/M_HIDDEN_CROSS_BARRIER_013.md
SHA256: fcea998afa4fc25a35d2a815902297c8cd8a211b7c6f98506dfce1790a140a73

# M / R002 / hidden-fluid barrier for the ordinary cross-domain route

RH_MODE=RETHLAS_ONLY. Complete elementary potential-theoretic calculation on the actual full comparison geometry. This is a method boundary, not COMPLETE X2, and does not identify any hidden fields.

## Statement and hypotheses

Use the original hypothetical distinct equal-data pair and the exact R001 full-class reduction. Write G_j for each original connected exterior, E for their unbounded common fluid, and Omega_fill for the bounded Jordan filled envelope. Its exposed switch set V is finite. No finiteness, transversality, or analyticity of hidden intersections is assumed.

For j=1,2 define the upper regularized relative subharmonic envelope

    h_j = (sup {v subharmonic on G_j: v<=1 on G_j, v<=0 on E})*.

Then 0<=h_j<=1, h_j=0 on E, and h_j is harmonic on the interior of G_j\closure(E). At every a in Gamma_j lying strictly inside Omega_fill,

    lim_(z->a,z in G_j) h_j(z)=1.                        (1)

For every hidden common-fluid component C of (G_1 intersect G_2)\E,

    h_1(x)+h_2(x)>1 for all x in C.                     (2)

Thus no hidden physical diagonal (x,conjugate(x)) belongs to

    Y={ (z,w) in G_1 x G_2*: h_1(z)+h_2(conjugate(w))<1 }. (3)

The same assertion holds with indices interchanged. This is an exact statement about the displayed potential envelope and sublevel set. It is not a statement that a special actual Helmholtz source cannot continue farther.

## Dependencies

The only geometric inputs are: each original material is a smooth Jordan interior with connected exterior; E has the filled-envelope description; closure(C) meets the exposed boundary only at the finite exposed switches V. The last assertion follows directly from the local structure of an exposed open arc: on its material side one original material is present, so common fluid cannot approach that arc. Arbitrary hidden contacts and infinitely many hidden intersections remain allowed.

R001 bearing proofs read in full: B/BOUNDARY_JET_PROOF_001.md, ROOT_TWO_PHASE_CONTACT_001.md, C/EXPOSED_GEOMETRY_DRAFT.md, C/ACTIVE_FILLED_CELLS.md and ROOT_ERRATA_001.md. These are reused geometric inputs, not new R002 results. No outgoing uniqueness, new illumination, eigenvalue exclusion, or source substitution enters the potential calculation.

## Proof of the elementary envelope properties

The admissible family contains 0, is bounded above by 1, and is closed under finite maxima. Its upper regularization is subharmonic. One elementary proof of this last envelope fact is to select finite maxima approximating the supremum at a countable dense set in each disk, apply the submean inequality, and take the upper regularized increasing limit; local upper boundedness permits the submean limit. On any open disk contained in E every competitor is <=0, so the envelope is identically 0 there.

On a disk compactly contained in G_j\closure(E), harmonic replacement from the disk boundary increases any admissible competitor and remains admissible: the replacement is <=1 and the altered disk misses E. Apply replacement to an increasing sequence of finite maxima. Bounded harmonic replacements have a locally uniformly convergent subsequence (the disk Poisson formula gives uniform derivative bounds on smaller disks). At the chosen dense points the limit dominates the original supremum. Its upper regularization therefore dominates h_j, while admissibility of the replacements gives the opposite inequality. The limit equals h_j on the disk. This proves harmonicity. This is the local Perron lifting argument, with the needed closure and bounds specified; no cross extension theorem is used.

For (1), fix a strictly hidden wall point a. It has positive distance from closure(E). Smooth one-sidedness provides an interior tangent disk B(c,r) contained in D_j with a on its circle; shrink r so that a slightly larger disk B(c,R), R>r, misses E. On G_j set

    v(z)=max(0, log(R/|z-c|)/log(R/r)).

Because |z-c|>=r on G_j, this is between 0 and 1. It is the maximum of two subharmonic functions on G_j (the logarithm has no pole there), hence subharmonic. Its support misses E. It is an admissible competitor and tends to 1 at a from G_j. Squeezing by h_j<=1 proves (1). No analytic boundary or harmonic measure theorem is required for this barrier.

## Proof on arbitrary hidden components

A hidden component C is bounded and lies in Omega_fill. Each h_j is harmonic on C. At a boundary point a not in V, a belongs to at least one original wall and lies strictly inside Omega_fill. Formula (1) therefore gives

    liminf_(x->a,x in C) (h_1+h_2)>=1.

If a lies on both walls the lower bound is 2. This reasoning does not require a finite decomposition of the hidden boundary.

The finitely many possible exceptional points in V are removed from the minimum-principle argument by explicit logarithmic barriers. Choose R larger than the diameter of closure(C) union V. For epsilon>0 the function

    h_1+h_2-1 + epsilon sum_(v in V) log(R/|x-v|)

is harmonic on C, bounded below, has nonnegative lower boundary limit at every nonexceptional point, and tends to +infinity at an exceptional point that belongs to closure(C). Terms with v outside closure(C) are harmless nonnegative harmonic functions. A negative infimum would be attained in a compact interior subset, contradicting the harmonic minimum principle. Let epsilon decrease to 0. This proves h_1+h_2>=1.

To obtain strictness, suppose h_1+h_2=1 at one interior point. The strong minimum principle gives equality throughout C.

The boundary of C must meet each Gamma_j outside V. Otherwise, for example if it did not meet Gamma_2 outside V, C would have no relative boundary in G_1\V. It would be both open and closed there. Removing finitely many points from a connected planar open set leaves it path connected: a polygonal path can be detoured in small disks around those points. Hence C would be all of the unbounded set G_1\V, impossible.

Consequently h_2 is positive somewhere in C by (1) at a Gamma_2 boundary point outside V, and the strong minimum principle makes it positive on C. If a Gamma_1 boundary point outside V also belongs to Gamma_2, (1) makes the sum tend to 2, contradicting the assumed equality. Otherwise that point lies inside G_2\closure(E). There h_2 extends harmonically and remains positive in a neighborhood meeting C, whereas h_1 tends to 1. Again the sum has limit greater than 1. This proves (2), and (3) follows by definition.

## Why this was a genuinely different global attack

Choose a common material center a in D_1 intersect D_2 when working with the nonnested overlapping configuration. The common entire J0 source H is the same for both obstacles. After removing the same integer-Hankel logarithm L with exp(L)=(z-a)(w-conjugate(a)), the actual single-valued source functions V_j agree on E x E*. This equality follows from physical equality on E and analytic uniqueness in the two independent variables; it is not an assertion about hidden products.

There is therefore a legal holomorphic cross function on

    X=(G_1 x E*) union (E x G_2*),

equal to V_1 on the first arm and V_2 on the second. Its two pieces agree on E x E*. The analogous cross with reversed indices also exists. The attempted global step was that extension in independent variables would force the two original fields to agree on every hidden component.

The standard relative-extremal sublevel associated with this cross is exactly (3). The calculation above shows that this proposed automatic extension domain excludes every hidden physical diagonal, by a strict inequality. Thus the ordinary cross sublevel does not supply the desired hidden-field identification. Source-specific extension beyond that sublevel would be a new unpaid theorem; it is not provided by separate holomorphy alone.

For strictly nested materials E=G_outer. The corresponding cross only propagates the already known inner-source function to G_inner x G_outer*. There is no hidden component to contradict and no source-boundary entry is paid. This route does not close N2 either.

## External source screen: stated formula is not imported as a proved theorem

Downloaded primary source: Marek Jarnicki and Peter Pflug, Cross theorem, arXiv:math/0102136v1, https://arxiv.org/pdf/math/0102136. The complete eight-page text was read, including definitions, Theorem 4, and all six proof steps of its singular-set extension theorem.

Its Theorem 4 states: if D,G are domains of holomorphy, A subset D and B subset G are locally pluriregular, and A is Borel, every separately holomorphic function on (D x B) union (A x G) has a unique holomorphic extension to {omega_A,D(z)+omega_B,G(w)<1}. Here omega is defined by exhaustion and regularized relative plurisubharmonic envelopes. In one complex dimension plurisubharmonic means subharmonic. The open sets E,E* satisfy local regularity and Borel hypotheses.

Crucially, this paper cites the classical Theorem 4 to Nguyen Thanh Van and A. Zeriahi (1991) rather than proving it. The full 1991 proof was not obtained in the bounded primary search. Accordingly this draft does NOT import the classical extension or maximal-envelope theorem as an independently checked dependency. It proves (1)--(3) directly, and tests the explicitly displayed classical candidate sublevel only. Neither the identity of an unbounded-domain exhaustion envelope nor a maximal-envelope conclusion is needed for (1)--(3). Do not relabel this screen as a fully audited application of the cross theorem.

The actual native theorem search and web returns are runtime/M_cross_native_search_013.json, M_cross_web_013.json and M_cross_primary_search_013.json. The native returns supplied no applicable theorem. No search snippet is a proof dependency.

## First unpaid implication, scope and reproduction

To obtain the original target from this attack, the actual fixed coefficient-one sources must force continuation or a compatibility contradiction beyond the barrier just computed, while retaining the moving-endpoint source terms and the separate hidden branches. The present argument supplies no such forcing.

Reproduce by constructing the explicit tangent-disk competitors, applying the local disk harmonic replacement, and checking the hidden-component boundary limits with the finite exposed-vertex logarithmic corrections. Then inspect the actual cross arms before any continuation claim. This is a full-geometry method stress test, not an obstacle counterexample, not a new scattering illumination, and not a standard circular calibration.

Original target UNRESOLVED. COMPLETE N2/X2 NOT_COVERED. Whole-problem native verifier NOT_COVERED. Author derivation, no inherited nonauthor approval.



---

Source: math/M_CROSS_PERRON_REPAIR_014.md
SHA256: 4687ee15825627eef50c51c86a12ab44f998a28ac5f77766d0a15a6f50680444

# M / R002 / precise harmonic-lifting repair for M013

This correction is part of the proof dependency of M_HIDDEN_CROSS_BARRIER_013.md. Preserve the original draft. Its countable-dense-point shorthand does not by itself justify domination of an arbitrary upper semicontinuous subharmonic envelope. Replace that paragraph by the following point-based Perron argument. No conclusion of M013 is strengthened.

Let F be the family of subharmonic v on G with v<=1 and v<=0 on E. Replacing v by max(v,0) permits 0<=v<=1 without changing its supremum s. Fix a disk B compactly contained in G\closure(E) and x0 in B.

For a bounded subharmonic v, let T_B v be its harmonic replacement in B, patched to v outside B. It dominates v, is bounded by 1, and is subharmonic on G. These assertions follow from the disk Poisson solution for bounded upper semicontinuous boundary data and the comparison characterization of subharmonicity. More explicitly, Poisson upper approximation gives boundary limsup at most v; interior subharmonic comparison gives v<=T_B v; comparison against any harmonic test function crossing the circle then proves the patched submean/comparison inequality. The boundary data can be decreased through continuous majorants, so no smoothness of v is assumed. Since B misses E, the patched function is still admissible.

Choose v_n in F with v_n(x0) tending to s(x0). Replace the sequence by its successive finite maxima with 0, so it increases. Set H_n=T_B v_n on B. The H_n increase, are harmonic and lie in [0,1]; their limit H is harmonic by the Poisson formula and local derivative bounds. Admissibility gives H_n(x0)<=s(x0), while H_n(x0)>=v_n(x0), hence H(x0)=s(x0).

For ANY fixed v in F, set K_n=T_B max(v,v_n) on B. These again increase to a bounded harmonic K. They satisfy K>=H and K(x0)<=s(x0)=H(x0). Thus K-H is nonnegative harmonic with an interior zero, so K=H. Since v<=K_n, it follows that v<=H throughout B. Taking the supremum over all v gives s<=H. Conversely every patched H_n is admissible, so H_n<=s and H<=s. Therefore s=H on B.

It follows that the raw supremum is already continuous harmonic on G\closure(E), and so agrees there with its upper regularization h. It is 0 on E because the entire admissible family is <=0 there and contains 0. The explicit tangent-disk competitors in M013 prove its wall limit 1. These are all properties of h used in the hidden-component proof; a global pluripotential envelope theorem is not needed.

Scope: the strict hidden inequality h_1+h_2>1 is still an author derivation, dependent on M013 with this repaired lifting proof. The classical cross extension theorem remains screened but NOT imported because its full bearing proof was not acquired. No original scattering exclusion or hidden-field identity follows.



---

Source: lanes/X1/NONLINEAR_WALL_JET_COMPATIBILITY_018.md
SHA256: db39deaacc646eb40c3eac271c04142e3267c50d629bc639ca7f036362ce7721

# A nonlinear positive-frequency wall-jet constraint for actual order-two switches

Round R002, role X1, RH_MODE=RETHLAS_ONLY. This is a necessary finite-jet condition on an actual two-phase pair. It does not assume analytic walls, a convergent reference solution, or continuation outside the true fluid union. It does not exclude the whole order-two branch, let alone X2.

## Statement and hypotheses

Suppose an actual smooth two-phase switch has smaller real-phase order m=2 and larger order n>2. The R001 angle and order statements imply alpha=pi/2 and n is even. Rotate and scale the real phases so that their leading terms are

    u_2=Im z^2=2xy,   v_n=Im z^n.

Write kap=k^2>0. The homogeneous Helmholtz jets of u through degree four are uniquely expressible as

    u_2=Im z^2,
    u_3=A Re z^3+B Im z^3,
    u_4=C Re z^4+D Im z^4
            -(kap/12)(x^2+y^2) Im z^2.

Then the necessary nonlinear identity is

    C=(5/2) A B.                                        (18.1)

Equivalently, if the two original smooth complete walls are written near the switch as

    y=f_2 x^2+f_3 x^3+O(x^4),
    x=g_2 y^2+g_3 y^3+O(y^4),

then

    f_3=g_3=2 f_2 g_2.                                 (18.2)

The equations are statements about actual wall jets, not independently assigned cell eigenfunctions. The same k is used for both phases.

## Why formal common divisibility is legitimate here

The two complete smooth wall germs are transverse, and both actual phases vanish on them. Their Taylor series therefore vanish on both formal wall series. The formal change from physical x,y to two defining functions of these walls has invertible linear part. In those formal coordinates, both u and v are divisible by the product of the two coordinates. Since u begins with 2xy, its remaining factor is a formal unit. Consequently

    v=u R

in the real formal power-series ring. This assertion uses only jets of the actual fields and walls. It claims neither analytic divisibility at the vertex nor convergence of R. For m>2 the remaining factor of u need not be a unit, which is why this proof is not silently extended to higher m.

## Exact coefficient scheme

Every formal Helmholtz solution is uniquely determined by its real harmonic coefficients. The radial completion of Re z^ell or Im z^ell is multiplication by

    A_ell(r^2)
       =sum_{j>=0} (-kap/4)^j ell! r^(2j)/[j!(ell+j)!]. (18.3)

This follows by applying the Laplacian to each homogeneous term; hence it is an algebraic identity for jets, with no convergence hypothesis needed.

To impose v=uR degree by degree, suppose all lower degrees have been fixed. At total degree N, subtract the known contributions sum_{j>=3} u_j R_(N-j) from the radial completion of v's already fixed harmonic coefficients. The two still free harmonic coefficients of v_N multiply Re z^N and Im z^N. The remainder must be divisible by u_2=2xy, so its coefficients of x^N and y^N must vanish.

If N is odd, those two harmonic coefficients solve the two conditions uniquely. If N is even, the Re coefficient cancels the x^N term, the Im coefficient remains free, and one compatibility residual remains at y^N. The quotient of the remaining polynomial by 2xy then determines R_(N-2).

At N=n+2 this residual vanishes identically. At N=n+4 the exact residual is

    kap beta_n [C-(5/2)AB],                             (18.4)

where

    beta_n=(-1)^(n/2) n(n-2)(n+6)
                  /[30(n+1)(n+3)].                    (18.5)

In particular beta_n is nonzero for every even n>2. Since actual common divisibility makes the residual zero and kap>0, (18.1) follows.

## Proof of the residual formula for every even n

Assign weight j-2 to each free harmonic coefficient of u_j, weight N-n to a harmonic coefficient of v_N, and weight two to kap. The residual at degree n+4 is a polynomial of weight four. At kap=0 it vanishes for arbitrary u harmonic data: write u=Im F(z), F=z^2+..., and construct v as the imaginary part of a real-coefficient formal series in F, beginning with F^(n/2). Its next real coefficient realizes any free Im v_(n+2) coefficient. Therefore the residual is divisible by kap.

The remaining weight-two expression can only involve C,D, the free Im v_(n+2) coefficient tau, kap, A^2, AB and B^2. The coefficients of D,tau and kap vanish because when A=B=C=0 and all other u harmonic coefficients are zero, arbitrary D and tau are realized by sums of the axis-vanishing modes (18.3).

The A^2 coefficient also vanishes. With u containing only Im z^2 and A Re z^3 harmonic data, the full formal Helmholtz u is odd in x. Its other zero wall is a formal even graph y=f(x). The exact formal Cauchy recurrence in draft 015, with x and y interchanged, constructs a second formal Helmholtz solution vanishing on this graph and odd in x, with leading term Im z^n. Hence this case has zero residual for all A and kap. The same argument with the variables exchanged eliminates B^2. This use of the Cauchy recurrence is purely formal; it does not invoke realization of a divergent series.

It remains to compute the C and AB coefficients.

### The C coefficient

Linearize at the axis pair u=Im z^2 A_2 and v=Im z^n A_n, using the u perturbation Re z^4 A_4. On the x axis the common-wall displacement condition is

    delta v=(n/2) x^(n+2) A_n A_4/A_2.

The leading harmonic coefficient of delta v is therefore (n/2) Re z^(n+2). At degree n+4 its required additional Re coefficient is

    t_n=(n kap/8)
             [1/3-1/5-1/(n+1)+1/(n+3)]
       =kap n(n-2)(n+6)/[60(n+1)(n+3)].

The y-axis sign of the required trace is (-1)^(n/2-1), whereas Re z^(n+4) has sign (-1)^(n/2) there. After the x-axis cancellation the residual is 2(-1)^(n/2)t_n=kap beta_n. This proves (18.5).

### The AB coefficient: an exact positive-k family

Use a local conformal coordinate eta=s+it and the polynomial physical map

    z=eta+gamma eta^2,   gamma=gamma_R+i gamma_I.

Its derivative is nonzero near zero. The pulled-back physical Helmholtz operator is

    Delta_eta+kap |1+2gamma eta|^2,

and its potential separates exactly:

    |1+2gamma eta|^2
      =[1/2+4gamma_R s+4|gamma|^2 s^2]
       +[1/2-4gamma_I t+4|gamma|^2 t^2].

Let S_lambda and T_lambda solve the two scalar equations

    S''+[kap(1/2+4gamma_R s+4|gamma|^2s^2)-lambda]S=0,
    T''+[kap(1/2-4gamma_I t+4|gamma|^2t^2)+lambda]T=0,
    S(0)=T(0)=0,  S'(0)=T'(0)=1.

Their coefficient recurrences produce analytic functions: for a polynomial coefficient a_0+a_1 s+a_2 s^2, the recurrence divides the next coefficient by (j+2)(j+1), and a geometric majorant on a sufficiently small disk closes directly. The same majorant is uniform for lambda in a bounded small disk, permitting parameter differentiation. No external PDE existence theorem is being imported.

The physical pullbacks of S_lambda T_lambda solve the SAME Helmholtz equation and vanish on BOTH COMPLETE images of the axes. Put u=2S_lambda T_lambda. For r=(n-2)/2, use

    v=(n!/r!) partial_lambda^r(S_lambda T_lambda).

The leading term of partial_lambda^r(S_lambda T_lambda) is

    (r!/n!) Im eta^n,

as is seen by multiplying the leading lambda coefficients of the two ODE series. Thus u and v have precisely the required orders 2 and n and are independent.

The inverse coordinate starts eta=z-gamma z^2+2gamma^2 z^3+..., so its square is z^2-2gamma z^3+5gamma^2 z^4+.... The degree-four contribution of 2ST in eta is a combination of Im eta^4 and |eta|^2 Im eta^2. Consequently

    A=-2gamma_I,  B=-2gamma_R,
    C=10gamma_R gamma_I=(5/2)AB.

Choose gamma_R gamma_I nonzero. Since this exact family must have zero residual, and its C coefficient is already known to be kap beta_n, the AB coefficient is -(5/2)kap beta_n. This completes the proof of (18.4).

The same weight argument proves the earlier degree n+2 residual vanishes: after its harmonic kap=0 part vanishes, it is kap times a constant, and the axis pair makes that constant zero.

## Translation to actual wall geometry

Substitution of y=f_2x^2+f_3x^3+... and x=g_2y^2+g_3y^3+... into the u jets gives

    f_2=-A/2,  g_2=B/2,
    f_3=g_3=-C/2+3AB/4.

Using (18.1) proves (18.2). For example, two curved circles meeting orthogonally have nonzero f_2,g_2 and zero f_3,g_3, so they fail this necessary order-two switching condition. This example is only a local intermediate exclusion, not a construction or exclusion of a physical obstacle pair in every order.

## Exact computation and reproducibility

The independent multivariate rational calculation in src/check_common_factor_020.js retains A,B,C,D and all free u harmonic coefficients through degree six, kap, and the free Im v_6 coefficient tau. It obtains at n=4:

    residual_6=0,
    residual_8=(8/105) kap C-(4/21) kap AB.

The full intermediate quotient and v coefficient polynomials are saved in raw/check_common_factor_020.json. src/check_common_factor_021.js repeats the same exact scheme for a supplied even n; its saved return checks n=4,6,8,10,12 and agrees with (18.5). Replace its N0_PLACEHOLDER token by the desired integer and execute the file body as a JavaScript function. Arithmetic is BigInt rational polynomial arithmetic; there is no floating-point threshold. Earlier numerical-parameter exact rational diagnostics are preserved in src/check_common_factor_018.js and 019.js with their raw returns.

The general proof above is independent of extrapolating those finite tests. Native search 016 returned no applicable result and is not a dependency.

## Scope and first unpaid line

This is a nonlinear necessary compatibility condition for actual smooth original walls in the m=2 branch. It genuinely uses two phases and kap>0; it disappears at kap=0. The separable family also shows that the condition admits pairs with BOTH wall curvatures nonzero. Thus it cannot be promoted to exclusion or to forced straightness.

The first unpaid line remains the control of all higher nonlinear compatibilities and flat freedom, with convergence/actual realization distinguished from formal algebra. In particular this finite jet constraint does not repair the failed finite-free-coefficient premise in draft 015, does not yield an analytic reference, and does not settle any m>2 switching branch.


---

Source: lanes/X1/INFINITE_FREE_TRIANGULAR_RECURRENCE_019.md
SHA256: 80c86e7687f9815fb949b159695d763d63f2951e85a6f8f637740f262e3e742d

# A uniformly invertible nonlinear formal recurrence with infinitely many free data

Round R002, role X1, RH_MODE=RETHLAS_ONLY. This sharpens the negative conclusion in draft 015: the recurrence is not finitely determined, but in the actual m=2 branch one identifiable sequence of coefficients is determined triangularly with a uniform high-order gap.

## Hypotheses and notation

Use the normalized order-two setup of draft 018, with any even higher order n>2 and kap=k^2. Write a_L for the free harmonic coefficient of Re z^L in u, and b_L for that of Im z^L. The full homogeneous jets are completed by (18.3). Thus a_2=0,b_2=1. The free even-degree Im coefficients in v are denoted tau_N, with tau_n=1.

Use exactly the degree-by-degree division algorithm in draft 018, including its convention that at an even degree the Re v_N coefficient first cancels x^N and the remaining y^N coefficient is the compatibility residual. As a purely algebraic diagnostic this algorithm can be run even before compatibility is imposed: remove the two axis monomials and divide the remaining polynomial by 2xy. This defines polynomial expressions in the data; on a compatible pair it is precisely ordinary formal division.

## Statement

For every even L>=4, the residual at total degree n+L, after the earlier compatibilities have been imposed, has the form

    kap [beta_(n,L) a_L + P_L],                         (19.1)

where P_L depends only on kap, u harmonic coefficients of degrees <L, and the free Im v coefficients of relative degree <L-2. It does not depend on b_L, on any higher u coefficient, or on the newly available free Im v_(n+L-2) coefficient. Its coefficient of a_L is

    beta_(n,L)=(-1)^((n+L)/2) n(n-2)/4
                [1/(3(n+1))
                    -1/((L+1)(n+L-1))].               (19.2)

In particular

    |beta_(n,L)| >= |beta_(n,4)| >0,
    lim_(L->infinity) |beta_(n,L)|
          =n(n-2)/[12(n+1)].                           (19.3)

Hence the exact formal hierarchy determines a_L=-P_L/beta_(n,L) successively for every even L>=4, once the infinitely many remaining free sequences are specified.

This is a nonlinear triangular statement about the formal compatibility algorithm, not merely a linearized equation at a fixed reference. The formula for its top coefficient is computed by linearization because weight excludes every nonlinear occurrence of that newest coefficient.

## Proof

Assign weights as in draft 018. At degree n+L the residual is a polynomial of weight L. At kap=0 it vanishes identically: for any harmonic u=Im F, the harmonic v can be built as the imaginary part of a real formal series in F, with its real coefficients successively realizing all the free even Im v coefficients. Thus the residual is divisible by kap at every degree, not only in the first calculation.

After division by kap the residual has weight L-2. A coefficient of u_j has weight j-2. Consequently no u coefficient above degree L can occur, and each degree-L coefficient can occur only linearly with a constant coefficient. A free Im v_N coefficient has weight N-n; hence none above relative degree L-2 can occur, and the one of relative degree L-2 also can occur only linearly with a constant coefficient.

The coefficient of b_L is zero: with only u_2 and b_L Im z^L present, the full radial completions vanish on both axes, as does the reference v_n. The coefficient of the newest free Im v_(n+L-2) is zero for the same reason, using u=u_2 and a sum of two axis modes for v. These observations are valid for arbitrary kap and so identify the corresponding polynomial coefficients exactly.

It remains to calculate the a_L coefficient. Linearize at the axis modes, now with perturbation delta u=Re z^L A_L. The x-axis trace condition gives

    delta v=(n/2)x^(n+L-2) A_n A_L/A_2.

After taking the leading harmonic coefficient (n/2) Re z^(n+L-2), the next required Re coefficient is

    t_(n,L)=(n kap/8)
       [1/3-1/(L+1)-1/(n+1)+1/(n+L-1)].

The same x/y sign comparison as in draft 018 makes the residual 2(-1)^((n+L)/2)t_(n,L). Factoring the bracket gives (19.2). The bracket is positive and increasing for L>=4, proving (19.3).

The earlier solved a_j have j<L and do not involve a_L, b_L or higher coefficients. Substituting them therefore preserves the top coefficient and the triangular dependence. It also introduces no negative power of kap, because each earlier residual had the displayed common kap factor before solving. This completes the induction.

## What remains free

The recurrence leaves, among other choices, both odd-degree harmonic u coefficients, every even-degree Im u coefficient, and the even-degree Im v coefficients free. Thus infinitely many scalar data remain. Their coefficients may be arbitrary formal numbers. Draft 015 supplies complete divergent formal examples, so the uniform lower bound (19.3) cannot by itself prove convergence.

Even if these free sequences happened to satisfy analytic coefficient bounds, convergence would still require an explicit estimate on the nonlinear polynomials P_L. The statement above does not substitute a geometric majorant for that missing estimate. For actual smooth original fields, analytic bounds for the free sequences have not been obtained from the true fluid union.

## Computation and reproducibility

src/check_triangular_coefficient_022.js executes the complete exact rational division algorithm for n=4,6,8 and L=4,6,8,10,12 with only the tested Re u_L coefficient nonzero. Every earlier residual is zero and every final residual agrees exactly with (19.2). The full return is raw/check_triangular_coefficient_022.json. Execute the file body as a JavaScript function. All arithmetic is BigInt rational arithmetic.

The computation verifies the coefficient formula on those cases; the weight and induction proof above establishes the general triangular statement. Native searches 015--016 were diagnostic and no external theorem is used.

## Scope and first unpaid line

This author result covers the m=2/right-angle branch and all even higher phase orders. It keeps the infinite free data exposed and is consistent with draft 015. It does not prove a finite-resonance theorem, convergence of actual jets, flat uniqueness, or endpoint analyticity. Higher m and other angles remain outside this recurrence.

The first unpaid line is an actual analytic bound on the free coefficient functions (followed by a nonlinear majorant and a separate flat-uniqueness argument), or another estimate on the complete intrinsic system that bypasses this formal decomposition.


---

Source: lanes/X2/PLANE_GAUGE_COUNTEREXAMPLE_001.md
SHA256: 9aa8f574665a9c5b868ebc22f5fa0ae600c34d53ec68c588d5f6d7a5415568bf

# The plane-wave gauge maximum-principle route fails for an actual disk

R002 X2. RH_MODE=RETHLAS_ONLY. This is an exact diagnostic of a proposed intermediate global inequality. It is NOT a same-data obstacle pair and does not refute the original uniqueness target. Terminal verdict for the original X2 task: CHECKPOINT.

## 1. Proposed global mechanism and the exact result

For the ORIGINAL prescribed k>0 and direction d, let p=exp(ik d dot x), with coefficient exactly one. For any actual obstacle put
\[
 v_D=p^{-1}U_D,\qquad f_D=p^{-1}S_Dq_D=1-v_D.
\]
The facts that p never vanishes and has modulus one on physical space give
\[
 \Delta v_D+2ikd\cdot\nabla v_D=0\quad\hbox{in }G_D,
 \qquad v_D|_{\Gamma_D}=0,\qquad v_D=1+O(r^{-1/2}),
 \tag{1.1}
\]
and f_D=1 throughout D while f_D tends to zero at real infinity. This uses the actual fixed source, not an independently chosen boundary load.

A global inequality Re v_D>0 in G_D would exclude EVERY additional zero wall in the same fluid, and hence all exposed switching arcs. It would therefore cross a real unpaid step of X2 if true. No maximum principle for (1.1) was assumed.

The proposed inequality is false even for the actual circular obstacle
\[
 D=\{|x|<R\},\qquad R=2/k.
\]
At the boundary point x=R d the actual conormal derivative satisfies the rigorous enclosure
\[
 -0.045054
 <
 \operatorname{Re}\frac{q_D(Rd)}{k\,p(Rd)}
 <
 -0.043829 .
 \tag{1.2}
\]
Both displayed decimal endpoints are rational numbers and safely enclose the stronger exact rational interval in raw/gauge_disk_certificate.json.

Since v_D is smooth to this original smooth wall and v_D(Rd)=0,
\[
 \operatorname{Re}v_D((R+t)d)
 =t\,\operatorname{Re}\frac{q_D(Rd)}{p(Rd)}+o(t)<0
 \quad(0<t<\epsilon).
 \tag{1.3}
\]
Thus Re f_D>1 immediately outside that point. The unit-plane-wave gauge does not supply the desired real maximum principle.

This conclusion holds for every preselected k and d after choosing the admissible radius 2/k and rotating coordinates. It does not claim that U_D itself has another zero curve. In particular it does not assert a counterexample to uniqueness.

## 2. Full actual circular source, with every signed mode retained

Rotate so that d=(1,0); then p=exp(ikr cos theta). The Jacobi-Anger series and the unique outgoing disk solution give
\[
 U_D(r,\theta)=\sum_{m\in\mathbb Z}i^m
 \left[J_m(kr)-\frac{J_m(kR)}{H_m^{(1)}(kR)}
 H_m^{(1)}(kr)\right]e^{im\theta}.
 \tag{2.1}
\]
It has the original unit incident wave, vanishes on the full circle, and only the second term is outgoing. The source density is
\[
 q_D(R,\theta)
 =-\frac{2i}{\pi R}
   \sum_{m\in\mathbb Z}\frac{i^m e^{im\theta}}{H_m^{(1)}(kR)}.
 \tag{2.2}
\]
Indeed the Wronskian is
    J_m(x) H_m'(x)-J_m'(x) H_m(x)=2i/(pi x).
Its x dependence follows directly from the Bessel ODE, and its constant follows from the defining small-x J_m,Y_m series (or, for m=0, J_0=1+O(x^2) and Y_0'~2/(pi x)); the adjacent-order recurrences preserve the same constant. Differentiating (2.1) therefore gives exactly (2.2), including its sign.

At x=kR=2, using H_-m=(-1)^m H_m, the signed series pairs as
\[
 S=\frac1{H_0^{(1)}(2)}
   +2\sum_{m=1}^{\infty}\frac{i^m}{H_m^{(1)}(2)}.
\]
Consequently
\[
 \frac{q_D(Rd)}{k p(Rd)}
 =-\frac{i}{\pi}e^{-2i}S,\qquad
 \operatorname{Re}\frac{q_D(Rd)}{k p(Rd)}
 =\frac1\pi\operatorname{Im}(e^{-2i}S).
 \tag{2.3}
\]
There is no unspecified plane-wave amplitude or arbitrary source normalization in this formula.

The computations use all modes m in Z. The finite partial sum below is only one part of a proved enclosure of (2.3), with an explicit infinite remainder.

## 3. Exact defining series used in the certificate

At argument 2,
\[
 J_n(2)=\sum_{\ell=0}^{\infty}
       \frac{(-1)^\ell}{\ell!(\ell+n)!}.
 \tag{3.1}
\]
Let H_\ell=sum_{j=1}^\ell 1/j. The logarithmic Bessel series already used in ACTUAL_SOURCE_HARDY_SPLIT_001.md gives
\[
 Y_0(2)=\frac2\pi\left[
    \gamma J_0(2)+
    \sum_{\ell=1}^{\infty}
     \frac{(-1)^{\ell+1}H_\ell}{(\ell!)^2}\right],
 \tag{3.2}
\]
\[
 Y_1(2)=\frac2\pi\left[
    \gamma J_1(2)-\frac12J_0(2)-
    \sum_{\ell=1}^{\infty}
     \frac{(-1)^{\ell+1}\ell H_\ell}{(\ell!)^2}\right].
 \tag{3.3}
\]
Equation (3.3) is minus the derivative of the full Y_0(x) series at x=2, using J_0'=-J_1. Higher orders are computed by the exact recurrence
\[
 Y_{n+1}(2)=nY_n(2)-Y_{n-1}(2).
 \tag{3.4}
\]
The displayed logarithmic series follows by the Frobenius construction for the second Bessel solution with the normalization of H_0^(1) already fixed in the problem. Substitution gives the harmonic numbers, and the constant term is the usual gamma+log(x/2). No unnormalized second solution is substituted.

For (3.1) the code sums through ell=32 and encloses the alternating remainder by the absolute value of the next term. The two harmonic-number series are summed through ell=32 and bounded by twice the first omitted absolute term. This is valid because the successive absolute-term ratios are at most 4/(ell+1)^2 once ell>=32, hence below 1/2. All harmonic numbers in this calculation are enclosed by directed rational arithmetic.

## 4. All transcendental constants are enclosed by rational series

No floating-point value of pi, gamma, sin(2), or cos(2) enters the certificate.

Pi is enclosed using
\[
 \pi=16\arctan(1/5)-4\arctan(1/239),
 \qquad
 \arctan t=\sum_{j=0}^{M-1}\frac{(-1)^j t^{2j+1}}{2j+1}
             +\hbox{remainder}.
\]
The alternating remainder is bounded by its first omitted term. The identity itself follows by the tangent addition formula:
    tan(4 arctan(1/5))=120/119,
    tan(4 arctan(1/5)-arctan(1/239))=1,
with the angle in (0,pi/2), so it equals pi/4. The code uses M=60 and 20 respectively.

For gamma use the elementary bounds, with N=4096,
\[
 H_N-\log N-\frac1N<\gamma<H_N-\log N.
 \tag{4.1}
\]
To verify them, the positive error H_N-log N-gamma is the sum over m>=N of
    log(1+1/m)-1/(m+1),
which is less than the telescoping sum of 1/m-1/(m+1), namely 1/N. This proves the stated bounds without an asymptotic approximation.

Here log N=12 log 2, and
\[
 \log2=2\sum_{j=0}^{M-1}\frac1{(2j+1)3^{2j+1}}+\tau_M,
 \quad
 0<\tau_M\le
 \frac9{4(2M+1)3^{2M+1}}.
\]
The code uses M=64. Sine and cosine at 2 are enclosed by their Taylor series through j=40 plus the first omitted absolute term. These tails are on their decreasing portions.

The intentionally loose gamma interval is sufficient for the strict negative sign; no apparent floating-point precision is used as a substitute for an enclosure.

## 5. Uniform bound for the complete omitted Hankel tail

Write a_n=-Y_n(2). The certificate proves the interval-separated base inequalities
\[
 0<a_1<a_2.
\]
By (3.4),
\[
 a_{n+1}=n a_n-a_{n-1}\ge(n-1)a_n\quad(n\ge2),
\]
and induction gives positive nondecreasing a_n for all n>=1. Therefore
\[
 \left|\frac1{H_n^{(1)}(2)}\right|
 \le\frac1{|Y_n(2)|}=\frac1{a_n}.
\]
For a cutoff N>=2 this implies
\[
 \sum_{n>N}\frac1{a_n}
 \le\frac{N}{(N-1)^2 a_N}.
\]
Indeed the first term is at most 1/((N-1)a_N), and each subsequent ratio is at most 1/N.

The contribution of ALL omitted positive and negative modes in (2.3) thus has absolute value at most
\[
 \frac2\pi\frac{N}{(N-1)^2 a_N}.
 \tag{5.1}
\]
The calculation uses N=12 and an outward-rounded LOWER bound for a_12. It returns
    tail < 0.000000004536853.
This also proves absolute convergence of the paired source series needed in (2.2)-(2.3).

## 6. Directed rational arithmetic and actual output

The standalone source is code/gauge_disk_certificate.cjs. It uses JavaScript BigInt integers and represents every interval endpoint as an integer multiple of 10^-60. Addition and subtraction are exact on this lattice. Every multiplication and division rounds its lower endpoint down and upper endpoint up, using explicitly implemented signed integer floor and ceiling. Denominator intervals are checked not to contain zero. All finite calculations therefore enclose their exact real values.

No numerical package, floating-point special function, randomized computation, or external executable is required apart from Node running the displayed integer program. The code's floating-free core uses BigInt throughout; the small integer loop counters only choose exact factorial/series indices.

The actual run produced:

- a_1 in (0.1069876,0.1070773);
- a_2 in (0.6173458,0.6174704);
- a_12 in (13916222.50,13925691.46);
- finite partial value in (-0.045053199,-0.043829732);
- full value in
  (-0.045053202761,-0.043829728231).

The complete decimal rational endpoints and the exact setup are in raw/gauge_disk_certificate.json. The program exits unsuccessfully unless the base recurrence inequalities, positive a_12 lower bound, and strict negative final upper bound are all certified.

Initial floating-point exploration is retained separately in raw/gauge_scout_*.json and code/gauge_scout.cjs. It is only a locator for the fixed disk test and is not evidence for (1.2). No physical same-data pair was optimized or claimed.

## 7. Where the proposed global proof fails

The exact gauge equation (1.1) has an imaginary first-order drift. Its real part is coupled to the imaginary part:
\[
 \Delta \operatorname{Re}v_D
       -2k d\cdot\nabla\operatorname{Im}v_D=0.
\]
The discarded coupling has no favorable sign. The actual disk certificate proves this is a real obstruction, not merely an absent proof of a maximum principle.

A weaker integrated consequence was also considered. If Re v_D>=0 held in G_D, its outward boundary derivative would satisfy Re(q_D/p)>=0, and the original source formula would imply
\[
 \operatorname{Re}F_D(d)
   =-\int_{\Gamma_D}\operatorname{Re}(q_D/p)\,ds\le0.
\]
Floating-point disk checks did not violate this integrated sign. That did not justify the pointwise inequality: (1.2) directly disproves the boundary sign at one actual point while its integral may still have the other sign.

The proposed positivity-to-graph-exclusion route is therefore stopped. The weaker assertion that U_D cannot have a second complete zero wall has NOT been proved or disproved by this calculation.

The first open arrow for complete X2 remains: the actual coefficient-one fixed-plane-wave envelope source cannot belong simultaneously to both complete conormal ranges on complementary exposed arcs. The compact source, every resonant kernel, and all hidden moving primitives remain retained in the source/cocycle drafts.

## 8. Search, reproduction, and scope

Native theorem search for this gauge/global-inequality subgoal is saved as raw/search_012.json; the returned physical-optics and unrelated source expansions are not imported. The exact circular series, Wronskian normalization, elementary rational-series bounds, and the complete Hankel tail are displayed above.

Run from the authorized workspace:
    node results/cb2d/CB2D-R001-20261016/lanes/X2/code/gauge_disk_certificate.cjs results/cb2d/CB2D-R001-20261016/lanes/X2/raw/gauge_disk_certificate.json

Inspect the emitted rational intervals and the sign assertions; reconstruct (2.2) before interpreting the output. All source files and raw output are included in CHECKSUMS.sha256. The final sign follows from exact integer arithmetic plus the proved infinite tail, not from a small residual.

This is an author-side exact diagnostic, not an independent whole-problem verification. No whole-problem verifier was called. Original target NOT_COVERED. Terminal verdict: CHECKPOINT.



---

# 原始完整目标（最后列出）

## statement

# 固定二维问题 — CB2D / UNIQUENESS_ONLY

## 1. 几何与量词

对每个在选择障碍之前已经固定的 k>0、d∈S¹，仅使用系数严格为一的入射

    p(x)=exp(i k d·x), x∈R²。

允许的材料 D⊂R² 是非空有界连通开集，其完整边界 Γ_D 为紧致、嵌入、单侧的 C∞ 一维流形，并且 Γ_D 连通；其自身外域 G_D=R²\cl(D) 连通。不新增凸性、星形、实解析性、对称性、嵌套、距离、小尺寸、非共振、简单谱或有限维参数假设。

在此约定中，Γ_D 是一条光滑 Jordan 曲线，D 是其有界内部，因而材料单连通。CB2D 与同类 SC2D 的相同性须以准确的平面拓扑论证落实。G_D 在 R² 中通常不是单连通；加入无穷远点后的 Riemann 球面外域与普通平面外域须区分。两件材料各自单连通，不自动消除共同流体的有界隐藏分支或比较域的孔。

主要目标：对全部这样的 D_1,D_2，

    F_D1(θ;d,k)=F_D2(θ;d,k) 对所有 θ∈S¹
        => D_1=D_2。

这是任意预先固定的一个 k,d 的单列完整复数据，不是针对每一障碍对重新选择输入，也不是所有频率、所有入射的多测量定理。刚体旋转或全局尺度归一化可用，但须精确恢复入射、位置与 k，不能从 k=1 归一化得到任意物体都“小”的结论。

## 2. 方程、出射与本项目二维归一化

每件材料的实际总场 U_D=p+s_D 满足

    (Δ+k²)U_D=0 in G_D,
    U_D=0 on ALL Γ_D,
    sqrt(r)(∂_r-ik)s_D(rθ) -> 0 as r->∞。

只要求散射部分出射。采用如下独立二维归一化：

    s_D(rθ)=exp(iπ/4) exp(ikr) F_D(θ;d,k)/sqrt(8πkr)
                +O(r^(-3/2))。

其他正确归一化允许通过明确常数转换使用；不能复制三维 FF4 的 r^-1、4π 或 S² 因子。完整数据空间为 L²(S¹,dθ)，没有配点或有限 Fourier 输出替代。

基本解

    Φ_k(x,y)=(i/4) H_0^(1)(k|x-y|),
    (Δ+k²)Φ_k=-δ_y。

材料法向 ν_D 从材料指向流体，q_D=∂_ν U_D 是同一 D,p 的实际法向，而非自由加载。数学零延拓 W_D=U_D on G_D, W_D=0 on D 属 H¹_loc，分布上

    (Δ+k²)W_D=q_D δ_Γ,
    W_D=p-S_D q_D,
    F_D(θ)=-∫_Γ exp(-ik θ·y)q_D(y)ds_y。

这些是待在二维基础中核对的标准源接口，不是新唯一性定理；不把 W_D 当作材料内的物理无源场，不自动称其 H²。完整迹使用 H^(1/2)，法向用 H^(-1/2)；粗糙比较域须使用实际可成立的弱空间。

在围住两件材料的同一物理圆 C_R(o) 上保留完整源条件

    (∂_r-Λ_out)U_j=(∂_r-Λ_out)p。

零远场差只先给共同无界流体 E 上 U_1=U_2。其他真实流体单元上的场相等、零延拓、反射或解析延拓必须另有证明；内部共振核不能删去。

## 3. 允许与禁止的研究方向

本项目 UNIQUENESS_ONLY。可以寻找拟议引理的精确反配置、检查不定性及提出替代证明；不开展原题反例优化、几何匹配根搜索、增加物理入射或介质参数的研究项目。若发现明确否定原命题的证据必须如实记录，不因预期证明方向而隐瞒，但不得据此擅自开启另一目标。

允许共形映射、复化、Schwarz/Riemann 函数、Carleman/CGO 数学测试、源与流函数方法、谱与平面拓扑，以及有确切适用性的三维方法迁移。每一工具必须使用同一份原数据；不能从一次输入推出完整 DtN 图像、全 Green 核或输入方向导数。

完整定理必须覆盖任意两件原障碍。圆盘/椭圆/解析壁/有限交点等子类结果有准确独立价值，但不改写主要目标。一般光滑壁不能用保持同数据的“无失一般性解析近似/横截微扰”替代；这一步若需要，须证明它确实保存所需性质。


## proof status

UNRESOLVED。唯一第一开放箭头：完整固定单位源/单元兼容条件推出余下任意严格嵌套双壁及整个可实现非嵌套切换系统均不可能。上列范围证明尚未推出它。整题 verify_proof_service 为 NOT_COVERED。

