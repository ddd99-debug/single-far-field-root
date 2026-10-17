# R004 scoped proof collection

Exact constituent manuscripts are frozen author proofs; two fresh independent reports found no gap. Evidence level AUDIT_FINDING_ONLY. This is NOT a complete original-problem blueprint. The full original statement at the end remains UNRESOLVED.

# R004/M001 v2 — Actual source-action offset from the full original far field

Status: AUTHOR_RESEARCH; candidate scoped proof, not independently reviewed.
RH_MODE=RETHLAS_ONLY. This reconstructs supervisor MATH_002/003 rather than importing their conclusion. It computes the existing invariant K, not a new illumination or density. No N2/X2/CB2D exclusion is claimed.

## Exact statement and hypotheses

Let D, k, d, p, U=p+s, q and F be precisely the original legal sound-soft obstacle data. Use z=x+iy, w=x-iy, and the original fixed global coordinate origin. Let H be the entire actual source transform, H# its swap-conjugate, and let the forms and logarithmic cover be exactly R003/M002:
 alpha(f,g)=g(f_z dz-f_w dw)-f(g_z dz-g_w dw),
 gamma=alpha(U,H#)-alpha(U#,H), eta=alpha(H,H#).
A positive z deck at fixed w adds 2pi i to the source logarithm and changes U,U# by -iH/2,-iH#/2. Its gamma integral b satisfies b=-iK, where K=T-A is the invariant entire action coefficient. These conventions and the exactness/physical period proof were read in full in R003/M002 and B/SOURCE_ACTION_002, and reconstructed below as needed.

Put F_m=(2pi)^(-1) integral_0^(2pi) F(t)exp(-imt)dt,
 lambda_t=(ik/2)exp(-it), mu_t=(ik/2)exp(it).
Then
 T0(z,w)=(4pi^2)^(-1) integral integral F(t)bar(F(s))
          i cot((t-s)/2) {exp[(lambda_t-lambda_s)z+(mu_t-mu_s)w]-1} dt ds
is an entire primitive of eta with T0(0,0)=0, and the ACTUAL coefficient is
 **K(z,w)=T0(z,w)-sum_(m!=0) sign(m)|F_m|^2.**             (1)

The double integral defining T0 is ordinary after removable diagonal cancellation. The sum in (1) is absolutely convergent and signed; it is not the optical norm. The origin need not be in G: only the entire invariant is evaluated there, not the physical field.

## Bearing sources and reading boundary

Fully read in this execution:
R002 math/M_GLOBAL_LOG_LIFT_004.md;
R002 lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md;
R003 math/M_ACTION_DECK_COCYCLE_002.md;
R003 lanes/B/SOURCE_ACTION_002.md.
They specify the actual source, two phases and deck cover; no older acceptance label is used instead of their proofs. The outer-wall analyticity/normalization construction is not needed for (1), only for later application to the given S.

Primary special-function identities: DLMF 10.2.2 (J integer series), 10.8.1 (Y nonnegative integer series), 10.4.1-3 (negative integer parity and H1=J+iY, H2=J-iY), 10.2.5 (fixed-order outgoing asymptotic). Native theorem search M_SEARCH_001 found no directly applicable theorem; no retrieved theorem is imported. These identities are explicit definitions/series; the needed bounds and continuation are derived here. Raw requests and actual returns: input/M_SEARCH_001.json, runtime/M_SEARCH_001_RETURN.json, input/M_WEB_001.json, runtime/M_WEB_001_RETURN.json, input/M_WEB_002.json, runtime/M_WEB_002_RETURN.json. First web persistence failed and was paid in the immediately following call, recorded separately.

## 1. Entire primitive

The actual angular representation is H=(2pi)^(-1) integral F(t)exp(lambda_t z+mu_t w)dt, and H# uses bar(F(s))exp(-lambda_s z-mu_s w). This follows by Fubini from the compact q source and the angular J0 formula (or its exponential power series).

Near t=s modulo 2pi, the exponent difference is O(t-s), uniformly with every field derivative on compact field sets. Thus cot times (exp difference -1) has a removable singularity and uniformly bounded derivatives. Differentiation under the compact angular integral is legitimate. The two algebraic identities
 i cot((t-s)/2)(lambda_t-lambda_s)=lambda_t+lambda_s,
 i cot((t-s)/2)(mu_t-mu_s)=-(mu_t+mu_s)
give exactly dT0=eta. Normalization at zero is immediate. Reality under # follows either directly or from eta#=eta and the real normalization.

## 2. Exact modal normalization for the original fields

Choose a>0 with the original closed source contained in {|y|<=a}. Write h_m=i^m F_m. The original outgoing field, not another scattering problem, has
 H=sum_(m in Z) h_m J_m(kr)exp(im theta),
 s=(i/4)sum_(m in Z) h_m H_m^(1)(kr)exp(im theta).       (2)
The first equality follows by expanding the exponential angular representation. For the second, angular Fourier coefficients of the smooth exterior s solve the Bessel ODE; outgoing behavior removes the H2 coefficient. The original uniform far-field normalization fixes its H1 coefficient: multiplication of
 sqrt(2/(pi kr))exp[i(kr-mpi/2-pi/4)]
by (i/4)i^m gives exactly exp(i*pi/4)exp(ikr)/sqrt(8pi kr). Thus every signed m and m=0 have the asserted coefficients. No termwise asymptotic of an unproved infinite series is used: the ODE/asymptotic argument applies to each fixed Fourier coefficient first.

Reflection is the analytic continuation of the conjugate of this SAME field:
 H#=sum bar(h_m)J_m(kr)exp(-im theta),
 s#=(-i/4)sum bar(h_m)H_m^(2)(kr)exp(-im theta).
For negative m use J_-m=(-1)^m J_m and the same parity for Y and both Hankel functions; it is incorrect to replace signed angular orders by unsigned ones without these factors.

## 3. Paid normal convergence on the fixed deck loop

Set Q=integral_Gamma |q|ds. This is finite for the actual smooth source. Expanding the incident kernel gives
 F_m=-(-i)^m integral_Gamma J_m(k|y|)exp(-im arg y)q(y)ds.
For j=|m| the J series and (j+l)!>=j! give
 |F_m| <= Q exp((ka)^2/4) (ka/2)^j/j!.                 (3)
The expression at y=0 is understood by its polynomial power series, so no angular singularity is introduced.

The integer Y series is
 Y_j(t)=-(t/2)^(-j)/pi sum_(l=0)^(j-1) (j-l-1)! (t^2/4)^l/l!
       +(2/pi)log(t/2)J_j(t)
       -(t/2)^j/pi sum_(l>=0)[psi(l+1)+psi(j+l+1)]
                                  (-t^2/4)^l/[l!(j+l)!].
Here psi(n+1)=H_n-EulerGamma. On any fixed compact lifted annulus 0<c<=|t|<=C with bounded log t, the finite sum is bounded by
 (j-1)! (2/|t|)^j exp(C^2/4)/pi.
The remaining sums are at most a constant times (j+1)(C/2)^j/j!: use |psi(l+1)+psi(j+l+1)|<=C0(j+2l+2), then sum l/l! and 1/l!. Relative to (j-1)!(2/|t|)^j these remainders are uniformly bounded for j>=1, because the ratio has a factorial-squared denominator and at most exponential numerator. Thus on that lifted compact set
 |H_j^(1)(t)|+|H_j^(2)(t)| <= C1 (j-1)!(2/|t|)^j.    (4)
The constant may depend on the chosen compact set, which suffices. First derivatives satisfy the analogous bound with an extra polynomial factor in j, by termwise differentiation of these convergent series (or the directly differentiated series); m=0 is a single bounded mode.

Take a fixed positive z deck loop with |z|=R>a, w=R>a. Along it choose r=sqrt(zw) continuously, theta=(log z-log w)/(2i). Then r makes a positive HALF turn and theta increases by pi. On a sufficiently small compact neighborhood of this loop in its log cover, both |z|,|w| remain greater than a. Combining (3)-(4), for m=j>0 the singular angular factor is
 |r|^(-j)|exp(ij theta)|=|w|^(-j);
for m=-j it is |z|^(-j).
Consequently terms of the outgoing and reflected series and their first derivatives are bounded by C (j+1)^N (a/rho)^j, where rho=min(|z|,|w|)>a on the chosen compact neighborhood. These summable bounds prove normal C1 convergence there. H and H# converge normally on every compact subset of C^2, directly from their entire J series and (3).

The modal series agrees with actual s on the real exterior by its Fourier coefficients. Both are holomorphic on the local complex exterior and then on the connected log cover of the FAR exterior product {|z|>a, |w|>a}; equality on an open physical slice implies equality of all Taylor coefficients in complexified x,y, hence their analytic continuations agree. We therefore integrate the actual field on the fixed allowed loop. No infinite physical expansion is evaluated near or inside the material.

## 4. Remove only the entire incident contribution to this period

Because p,p#,H,H# solve the complex Helmholtz equation, alpha(p,H#)-alpha(p#,H) is closed and entire on C^2. Its projected closed-loop integral is zero by contraction in C^2. Therefore the ACTUAL deck integral b equals the integral of
 gamma_s=alpha(s,H#)-alpha(s#,H).
This is removal of an entire closed-form period, not removal of any regular or mixed trace remainder. The original p remains in every original phase equation and source boundary condition.

The M002 differential law gamma after one deck = gamma-i eta gives db=-i eta and b=-iK. The latter is also Sigma(T_1Q)-Sigma(Q)=-i(T-A). Physical generator periods vanish by the full original source pairing; this exactness was reconstructed in the bearing proof. It fixes K rather than allowing a normalization at will.

## 5. Finite diagonal modes and half-turn constant

For radial f,g and signed m,
 d_minus f=i r f_r dtheta-(i/r)f_theta dr,
 alpha(f(r)e^(imtheta),g(r)e^(-imtheta))
   =(2m/r)fg dr+i r(g f'-f g')dtheta.
For the diagonal coefficient h_m bar(h_m) in gamma_s, insert (2):
 gamma_s,mm=-m|h_m|^2 J_m(kr)Y_m(kr)dr/r,
 eta_mm=2m|h_m|^2 J_m(kr)^2 dr/r.                     (5)
The dtheta coefficients cancel exactly using H1+H2=2J. The positive-z deck is r -> exp(i*pi)r, not a physical circle and not a full radial revolution.

For j=|m|>=1 the displayed integer series gives, uniformly on a shrinking lifted half circle,
 J_m(t)Y_m(t)=-1/(pi j)+o(1).
All polynomial correction terms have positive powers after the leading product, and t^(2j)log t tends to zero. Negative orders have the same product. Since integral dr/r=i*pi on the half circle, the entire extension of its deck integral has
 b_mm(0,0)=i sign(m)|h_m|^2.
For m=0, (5) is identically zero. Thus K_mm(0,0)=i b_mm(0,0)=-sign(m)|F_m|^2.

This shrinking computation is for a single explicit analytic Bessel expression. It is not continuation of the original infinite field through the source.

## 6. Off-diagonal terms and the infinite limit

For each ordered pair (m,n), let gamma_mn be its polarized contribution. It is closed on the log cover of C* x C* and changes by -i eta_mn after a positive z deck, with eta_mn entire. Its physical-generator period is zero: for m!=n the angular factor exp(i(m-n)theta) integrates to zero, and for m=n (5) has no angular component. Consequently its deck integral b_mn is a well-defined holomorphic function; changing its input deck changes the integrand by an entire exact form and does not change that loop integral. Thus b_mn is single-valued on C* x C* and db_mn=-i eta_mn.

An entire normalized primitive T0_mn of eta_mn then makes b_mn+iT0_mn constant on the connected base. This proves extension to C^2 without assumptions about the original physical field inside its source. Under real rotations (z,w)->(e^(i beta)z,e^(-i beta)w), this pair and its deck integral have weight e^(i(m-n)beta). Therefore b_mn(0,0)=0 when m!=n. This covariance is of exact algebraic modal terms, not of a varied physical illumination.

Finite truncation now gives (1). For the original infinite field, normal C1 convergence on the ONE fixed exterior deck loop proves b_M -> b there. Normal entire convergence of H_M and derivatives proves T0_M -> T0, by integration along a fixed finite segment. Evaluate the invariant constants at the fixed exterior basepoint before taking M->infinity. By (3), sum |F_m|^2 converges, so the constants converge to the signed sum in (1). Only after this passage is K evaluated at the origin.

## 7. Actual-data consequence and first unpaid step

Equation (1) pays the previously unspecified offset using only the ORIGINAL complete far field. Its sign is indefinite, and it is not the nonzero norm ||F||^2/(2pi). It gives no proof that K is nonzero on every common H=H# component or that the SAME actual S cannot approach a zero-K component. The full mixed source remainder and actual arrival integers have not disappeared.

The next exact obligation for corner-only tails is a restriction on the actual reachable common components, not merely the computation (1). Positive-mass mixed arrivals remain a separate unresolved obligation. General N2, X2 and original CB2D remain unresolved. Reproduce the source bound (3), fixed-loop bound (4), signed half-turn (5), off-diagonal covariance, then take the limit at the fixed exterior basepoint. No numerical evidence, auxiliary incidence, zero-kernel assumption or finite-mode replacement is used.


## Version note
The v1 proof is preserved. This v2 specifies that the normally convergent outgoing modal series is continued only on the far exterior product, not automatically on all G x G*. This is the domain used by the fixed-loop limit. No conclusion is strengthened.


# R004/M002 v2 — No affine complex common-source component for the original plane source

Status: AUTHOR_RESEARCH. Main derivation of the nonphysical-line cases, joined to A/NO_REAL_LINE_002 (physical-line case), which main read and reconstructed in full. This is a genuine restriction on the actual source for arbitrary legal smooth Jordan D. It does NOT assert that all common components are affine, or exclude curved common components, mixed arrivals, N2, X2 or CB2D.

## Statement

For the original fixed k>0, coefficient-one p, legal nonempty connected Jordan material D, actual q and far field F, let
 H(z,w)=(2pi)^(-1) integral F(t) exp[(ik/2)(e^(-it)z+e^(it)w)]dt,
 H#(z,w)=conjugate(H(conjugate(w),conjugate(z))).
There is no affine complex line L in C^2 on which BOTH H and H# vanish identically. Consequently no one-dimensional common component {H=H#=0}, and hence none of {H=H#=K=0}, is an affine complex line. No assumption on K is needed.

The statement treats actual H from the original source; an abstract entire Helmholtz pair can have such a line. A supplies the actual-boundary argument that excludes the remaining physical line, while the other cases below use the actual smooth angular representation.

## Dependencies and elementary facts

The actual Herglotz representation and F!=0 were reconstructed in the fully read R002/M004: F=0 would force s=0 by outgoing uniqueness, contradicting p nonzero on Gamma. Herglotz injectivity for continuous angular densities follows directly by the pure z and pure w Taylor coefficients, which recover every signed Fourier coefficient. H solves H_zw=-(k^2/4)H. It is entire in independent z,w. Reflection # exchanges coordinates and conjugates coefficients.

Exterior Rellich uniqueness and analytic unique continuation are the same original scattering interfaces used in R002/M004. For the physical gluing step, complete actual Dirichlet trace and connected Jordan geometry are essential. No reflection solution to an additional obstacle problem is constructed.

## 1. Characteristic affine lines

Suppose L={w=b}. Since H# is zero there, H is zero on the reflected line {z=bar(b)} as well. Expand H in a bidisk about (bar(b),b):
 H=sum c_jl (z-bar(b))^j(w-b)^l.
Both axis traces vanish, so c_j0=c_0l=0. The equation implies
 (j+1)(l+1)c_(j+1,l+1)=-(k^2/4)c_jl.
Induction annihilates every coefficient, and entire continuation gives H=0, contrary to F!=0. The case z=constant is identical. No source-wall continuation is involved.

## 2. Complex reflection in a noncharacteristic line

Write L={w=a z+b}, a!=0. Define its affine complex Euclidean reflection
 sigma(z,w)=((w-b)/a, a z+b).
It is an involution, fixes L pointwise, and preserves 4 partial_z partial_w. If an entire Helmholtz f vanishes on L, then f+f composed with sigma has zero value and zero transverse normal derivative on L. To verify this without importing a reflection theorem, use centered linear coordinates u=w-a z-b and v=w+a z (with an irrelevant constant shift). Reflection sends u to -u and fixes v. The PDE is a nondegenerate constant multiple of f_vv-f_uu plus k^2 f=0. Zero u^0 and u^1 coefficients force every u Taylor coefficient to vanish recursively. Thus
 f composed with sigma=-f.                              (2.1)

Apply this to H and H#. Conjugating the second identity gives H composed with sigma#=-H, where
 sigma#(z,w)=(bar(a)w+bar(b),(z-bar(b))/bar(a)).
Therefore H is invariant under rho=sigma# composed with sigma:
 rho(z,w)=(|a|^2 z+bar(a)b+bar(b),
           |a|^(-2)w-(b+a bar(b))/|a|^2).               (2.2)

## 3. |a|!=1: hyperbolic affine scaling is impossible

Put lambda=|a|^2>0, lambda!=1. The affine map rho has a unique fixed point c. The relation sigma rho sigma=rho^(-1) implies sigma(c)=c: sigma(c) is another fixed point of rho^(-1). In centered coordinates Z=z-c_z, W=w-c_w, rho is (lambda Z,lambda^(-1)W).

Write the entire Taylor series H(c+(Z,W))=sum d_jl Z^j W^l. Invariance under rho gives
 (lambda^(j-l)-1)d_jl=0.
Because lambda is positive and not one, only j=l survive. Hence H is a function of ZW in a neighborhood of c and, by its entire series, throughout C^2. The centered reflection sigma sends (Z,W) to (W/a,aZ) and preserves ZW. Consequently H composed with sigma=H, contradicting its oddness (2.1), unless H=0. This excludes every such line.

This step does not assume a coordinate projection of the actual S is proper or that its common component is a graph globally: it only classifies the hypothetical affine line itself.

## 4. |a|=1 but the line is not physical: imaginary translation is impossible

Let A=bar(a)b+bar(b). For |a|=1, (2.2) becomes
 rho(z,w)=(z+A,w-bar(A)).
If A!=0, this is a nonzero purely imaginary translation in complexified physical coordinates:
 x -> x+i Im(A), y -> y-i Re(A).
Write the associated nonzero real vector v=(Im A,-Re A). Invariance of the actual angular representation gives
 integral [exp(-k theta_t.v)-1]F(t)exp(ik theta_t.x)dt=0
for every real x, and hence every complexified x. By Herglotz injectivity,
 [exp(-k theta_t.v)-1]F(t)=0 for every t.
The real factor vanishes only where theta_t.v=0, two directions. A continuous angular density supported at two points must be identically zero. This contradicts the original F!=0.

This uses the original actual F, whose angular regularity follows from its compact smooth source. It does not assert such a conclusion for arbitrary exponentially growing entire Helmholtz solutions.

If A=0, then b+a bar(b)=0. With |a|=1 this is exactly the condition that L is the complexification of an affine physical line (its fixed real slice is a real line). Thus only that case remains.

## 5. Physical affine lines: the original unit plane excludes them

This is A/NO_REAL_LINE_002, with the topology and radiation phase explicitly retained.

Let sigma_real(x)=R x+t be reflection in the physical line, so R t=-t. Vanishing of H on that line and the Taylor recurrence above make H(sigma_real x)=-H(x). Changing variables in the actual angular integral and using injectivity gives
 F(theta)+exp(-ik theta.t)F(R theta)=0.                  (5.1)
The far field of the SAME original s(sigma_real x) is exp(-ik theta.t)F(R theta): expand |r R theta+t|=r+(R theta).t+O(1/r) and retain the project's fixed outgoing constant. Thus s+s composed with sigma_real has zero far field and is zero near infinity by Rellich.

On the line, s=0 on its two sufficiently distant rays. If cl(D) meets the line, choose its last intersection along one oriented ray. The open ray after that point lies in G. Analyticity of s restricted to that ray extends the zero value from infinity to the whole ray. Its continuous physical boundary trace then gives s=0 at the last intersection, while U=p+s=0 on Gamma and |p|=1. This is impossible. Therefore cl(D) is disjoint from the line.

Since D is connected, its compact closure is in one open half-plane. It has positive distance from the line, so cl(D) and its reflected image are disjoint. The complement of two disjoint closed Jordan materials is connected. For two given exterior endpoints choose disjoint slightly larger smooth Jordan collar neighborhoods that avoid those endpoints. Start with any continuous polygonal connecting path. For the first enlarged closed material, if the path enters its interior, replace the whole portion from its first outer-boundary contact to its last such contact by one of the two outer-boundary arcs. Compactness supplies the first and last contacts; no finite intersection or transverse assumption is needed. The new path avoids the first original material. Repeat for the second enlarged material. Its boundary is disjoint from the first enlarged material, so this detour does not undo the first one. The resulting path stays outside both original closed materials. Thus the two open exterior domains have a connected overlap.

On that overlap, s and -s composed with sigma_real agree by analytic unique continuation from infinity. Their domains cover R^2 because the two closed materials are disjoint. They glue to an entire-plane Helmholtz field equal to the original outgoing s near infinity. An entire outgoing field is zero: integrate the imaginary part of Green's identity on a large disk, whose interior has no source; the outgoing far-field flux is a positive constant times its far-field L2 norm, so that norm vanishes, and Rellich plus unique continuation conclude zero. Equivalently the regular J_m and outgoing H1_m radial coefficients cannot both occur nontrivially. Finally s=0 contradicts the original boundary p nonzero.

Only the original p's nowhere-vanishing trace, the original s, and original F entered this argument. Reflected fields are mathematical compositions of that one s, not another physical illumination or matching experiment.

## 6. Scope, remaining obligations and reproduction

The classification of affine common lines is complete: characteristic lines, |a|!=1, unit-slope nonphysical translations, and physical lines are separately excluded. The last case is genuinely source-specific; C's abstract balanced-mode diagnostic has a physical-line common factor and is therefore excluded from the original source class by this proposition.

This does not classify curved analytic common components or establish that any same-S high-sheet cluster lies on an affine one. The new formula for K is not used to invent such a classification. Curved zero-K components and their actual access remain open, as do positive-mass mixed arrivals. No general uniqueness theorem follows.

Reproduce (2.1) by Taylor recurrence; compute the composition (2.2); compare its entire Taylor coefficients for lambda!=1; apply actual Herglotz injectivity for the imaginary translation; then use the original nonzero p trace before any global reflected-field gluing. A legitimate failure point for extending this proof to curved components is that their local analytic reflection need not be an affine Euclidean isometry, so neither global angular covariance nor outgoing Rellich composition follows.

## 7. Elementary radiation interfaces and version/provenance record

Here the needed Rellich statement is only for a smooth Helmholtz solution
outside a circle, outgoing with the uniform original far-field expansion.
Project on each signed angular Fourier mode m. The radial coefficient
solves v''+v'/r+(k^2-m^2/r^2)v=0. The outgoing condition removes H_m^(2)
by its fixed-order incoming asymptotic; the remaining H_m^(1) coefficient
is fixed by that Fourier coefficient of the far field. If the far field
is zero, every radial mode is zero. Fourier completeness on each physical
circle gives zero on the exterior, and analyticity propagates zero on
each connected domain used above. No infinite-mode asymptotic exchange
is involved. This also proves F!=0 from the original nonzero boundary p.

For an entire-plane outgoing solution, its angular coefficient extends
regularly at r=0 and hence is a multiple of J_m (use signed integer parity
for m<0). It is also a multiple of H_m^(1) at large r. The independent
incoming/outgoing asymptotics of J_m=(H_m^(1)+H_m^(2))/2 force both
coefficients to vanish. Completeness gives zero everywhere. The argument
applies to the glued field because both pieces solve the same PDE on
open domains whose overlap agreement was established, not merely matched
in a weak boundary sense. The special-function series, connections and
fixed-order asymptotics are those explicitly recorded in M001 v2.

The earlier v1 is preserved. V2 replaces a generic transverse-path
description by the first-contact/last-contact Jordan collar detour, so
no finite intersection assumption is suggested. It also supplies the
specific radiation uniqueness proof used here. Supervisor MATH_006 and
MATH_007 were read after the initial main/A calculations and give
overlapping author candidates. This manuscript reconstructs the proof;
it claims no priority, accepted historical status, or independent audit.


# Original full target — not proved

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

UNRESOLVED. No complete N2, X2 or original CB2D proof has been assembled. No whole-problem verification call is authorized by this partial collection.
