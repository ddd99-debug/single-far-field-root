# R007 C — frozen nonleading challenge, stage 002

RH_MODE = RETHLAS_ONLY. Same native C identity; problem_id = cb2d/CB2D-R001-20261016.
This is a nonauthor algebra/domain challenge of the frozen A_001, B_001 and MAIN_001 packets. It is not a whole-problem verification, a review of R1, or independent certification of C001 or of any C-authored addition to the endpoint erratum. No author response or R1 finding was read before this report was saved and hashed.

## 1. Frozen objects, hypotheses, and decision

The complete proof bodies and their packet metadata were read. All 23 manifest-listed files matched their frozen hashes. Principal review objects:

* A001_FULL_SOURCES_AND_CONTINUATION.md: 7f5a70a42934ebe39cff599975e24a024f950e4e1196cf2b807d1f86709736c5.
* B001_ACTUAL_MIXED_SYSTEM.md: f5bc6aa25974d4282eec731f8cbf833bf959bc6b60bc5bd2ea2e27c88ccc5c79.
* PERSONAL_DERIVATION_001.md: bd341b3795612a7f3b84f296a68554d3c30663679716fa426fc2ffe87346d64a.

The original fixed k,d, coefficient-one p, distinct actual q_- and q_+, both complete walls, both phases, complete E/J/log terms, actual sheet changes, full resonance spaces, and hidden fluid remain binding. The inherited R005 C assertion is only positive mixed mass on the same actual source/S/original disk measure under hypothetical N2. It is not reaudited or enlarged here.

**Scoped decision:** no false algebraic or domain implication was found in A's conditional local contact equivalence, B's exact rank/residual reduction, or main's expressly nonphysical natural-boundary construction. The detailed challenges below reconstruct the sensitive steps rather than accepting the authors' conclusions. Their explicit limitations are necessary: none of these results excludes an actual source class or removes a positive-original-mu set.

The first unsupported promotion, if any of these packets is used to claim M, is:
the complete original two-wall source system excludes the same-S positive-original-mu mixed witness.
More specifically, outer analytic Cauchy data have not supplied graph continuation at the inner source; and even paid local continuation does not erase an endpoint of the original restricted surface.

## 2. Goursat calculation and the actual Volterra domain

Write L=partial_z partial_w+kappa and J(t)=sum (-kappa t)^j/(j!)^2. Then
tJ''+J'+kappa J=0 and J(0)=1.
For g(z)=u(z,c), h(w)=u(z1,w), g(z1)=h(c), define

\[
u(z,w)=h(c)J((z-z_1)(w-c))
+\int_{z_1}^z J((z-\zeta)(w-c))g'(\zeta)d\zeta
+\int_c^w J((z-z_1)(w-\eta))h'(\eta)d\eta.                 \tag{C.1}
\]

For the middle term, its z derivative has endpoint g'(z); this endpoint is independent of w. The remaining mixed derivative has integrand
[J'(t)+tJ''(t)]g'=-kappa J(t)g'.
The last term works with coordinates interchanged. The first term is killed by L directly. At w=c the expression is h(c)+g(z)-g(z1)=g(z); at z=z1 it is h(w). A zero-data difference has Taylor recurrence
(m+1)(n+1)a_(m+1,n+1)=-kappa a_mn and hence vanishes. Thus the full J formula, including its endpoints, is correct.

Integration by parts in the middle integral gives

\[
\int_{z_1}^z J((z-\zeta)(w-c))g'(\zeta)d\zeta
=g(z)-J((z-z_1)(w-c))g(z_1)
+(w-c)\int_{z_1}^z J'((z-\zeta)(w-c))g(\zeta)d\zeta .
\]

The second term cancels the first term of (C.1). On a graph w=phi(z) that ALREADY extends to a full disk B about the source base, this yields

\[
g+Tg=-\mathcal H(z,\phi(z)),\quad
(Tg)(z)=\int_{z_1}^z(\phi(z)-c)
 J'((z-\zeta)(\phi(z)-c))g(\zeta)d\zeta .                 \tag{C.2}
\]

Here h is not an unknown boundary density: z1 is in the actual fluid, and h is known holomorphically on an interior w disk W0 containing phi(B). This is the decisive domain distinction from the full-source equation in MATH_START.

**Challenge:** does the Volterra equation secretly assume the analytic continuation of g which it claims to prove? No. Its kernel and right side extend because phi extends and h is an interior datum. On a convex disk containing z1, iterating bounded kernel K gives the ordered-simplex estimate
|T^n f(z)| <= ||f|| (M|z-z1|)^n/n!.
The resulting holomorphic solution agrees with the old g first on a small open disk about z1 wholly inside the fluid, where both solve the same analytic equation. The identity theorem then matches the connected one-sided overlap. This avoids integrating the original g through an unavailable material region.

At z1, the new datum equals
-\mathcal H(z1,phi(z1))=h(c)-h(phi(z1))=h(c),
because the actual graph vanishes at z1. Hence the two characteristic initial values really match.

Main's series version has the same kernel:

\[
(\phi(z)-w_0)J'((z-\xi)(\phi(z)-w_0))
=\sum_{n\ge1}\frac{(-\kappa)^n(\phi(z)-w_0)^n(z-\xi)^{n-1}}
{n!(n-1)!}.
\]

The factorials in main (3.2)-(3.3) are correct. The norm bound
sup|K| <= kappa M exp(kappa ML) is valid by termwise majorization.
Its small-convex-fluid-cone argument matches the old bounded solution before extending by identity. Both approaches require a genuine w interior disk and an extendible graph; C-infinity boundary traces alone do not supply either extension.

A's propagation lemma also survives a domain challenge. Keep a z disk through b and one actual z1 in its exterior half. Formula (C.1) uses the extended horizontal datum and the original h(w)=u(z1,w) along a specified finite path in G*. A finite chain of path neighborhoods and the entire J kernel transport the extension without an a priori infinite-distance bound. This is pathwise continuation, not a globally single-valued assertion or a properness theorem.

## 3. Reflection and the actual deck integers

Let ell denote the chosen log lift. In a reference chart

\[
U_n=U_0-\frac{in}{2}H,\qquad
U_n^\#=U_0^\#-\frac{in}{2}H^\# .                         \tag{C.3}
\]

The reflected phase on a nonphysical point is not conj(U_n(z,w)).
The lift map is (z,w,L) -> (bar w,bar z,bar L).
Relative to conjugate-compatible initial charts, it reverses the imaginary log increment:

\[
\overline{U_{-n}(\bar w,\bar z)}=U_n^\#(z,w).            \tag{C.4}
\]

In particular replacing -n by n would introduce an entire in H# discrepancy, generally nonzero. A's notation bar(ell) encodes this reflection, and main first calibrates the reference branches before reflecting. Their arguments do not require H or H# to be nonzero.

Here is the complete matching test. Transport the first mixed extension to the horizontal arm through (b,w1), and reflect/transport the second to the vertical arm through (z1,bar b), choosing w1=bar z1 in the exterior. Let the resulting U arms differ from the original physical branch near their common exterior point by
-im_h H/2 and -im_v H/2 respectively. The integers are determined by the paths and log comparisons. Add +im_h H/2 and +im_v H/2 to the respective arms. These corrected analytic data both equal the physical original U on their genuine exterior overlaps, and agree at (z1,w1). Since H is entire and solves L H=0, this correction preserves the PDE. Formula (C.1) then fills a full product neighborhood of (b,bar b).

**Attempted objection:** this correction changes the zero graph and could be an illicit choice of a favorable sheet. It does change the values and need not preserve the mixed zero. But the authors use the actual arriving zero equation BEFORE correction, to obtain extension. They use correction only to identify an already extendible germ with the prescribed physical branch. They do not assert that the corrected physical arm vanishes on the old mixed graph. Consequently this objection does not defeat the stated continuation theorem. It would defeat a proof that silently retained that zero equation after correction.

Conversely, a physical continuation complexifies near (b,bar b), and finite-path propagation carries each phase to any prescribed finite (b,c), c in G*. Its determined deck multiple is then added back. Extendibility is invariant under these entire differences; zero values are not.

To recover the SAME actual zero graph from jointly extendible phases, A uses the old detector
D=U_n H#-U_n# H and F=partial_z^(m-1)D.
At a good regular collar F_w(b,c) != 0. Extension of both fields extends F; the implicit-function theorem gives a unique graph matching the old one on the exterior overlap. Both actual fields vanish on that open graph segment and therefore on its extension. This requires the preexisting regular detector condition. It does not hold for arbitrary determinant roots or unqualified critical contacts.

## 4. Critical physical zeros and what continuation does not do

I fully read the R002 signed-radius proof rather than assume a nonvanishing normal derivative. If a nonzero physical Helmholtz germ extends through b, choose a real phase h=Re(e^{-i beta}U) with nonzero germ there. Let P_m be its first nonzero Taylor term. The lowest-degree PDE gives Delta P_m=0, so

\[
P_m(r\cos\theta,r\sin\theta)
=r^m(A\cos m\theta+B\sin m\theta),\quad (A,B)\ne(0,0).
\]

Every zero of its angular factor is simple, even when m>1.
For a smooth regular wall gamma(s), put
v(s)=(gamma(s)-b)/s, a(s)=|v(s)|>0, t=s a(s).
This is a smooth signed local coordinate and gamma(s(t))=b+t omega(t).
The normalized equation

\[
Q(t,\theta)=\sum_{j\ge m}t^{j-m}P_j(\cos\theta,\sin\theta)=0
\]

is real analytic and has Q_theta(0,theta0) != 0.
Its analytic implicit solution Theta(t) equals the smooth wall angle by local uniqueness on BOTH signs of t. Thus b+t(cos Theta(t),sin Theta(t)) parametrizes the original wall analytically. This is an argument about the curve as a set; it does not assert an arbitrary original smooth parameter is analytic. The original unit plane and outgoing decay rule out an identically zero exterior germ. Critical zeros are therefore covered.

There is nevertheless no contradiction with the original hypotheses: they permit analytic inner-wall portions. A physically continued field generally has nonzero values on the material side, whereas the physical zero extension W=1_G U_tilde still satisfies

\[
(\Delta+k^2)W=q\,\delta_\Gamma .
\]

To verify the sign, integrate U Delta psi over the fluid side. Its domain normal on the wall is -nu, U=0, and the remaining term is -psi partial_n U=+psi q. No source disappears. The conjugate phase has source bar q. Consequently p-Sq on the physical ii branch cannot replace the nonzero analytic continuation.

Moreover S was defined in G x G*. A zero graph continued beyond that product still has an endpoint when restricted to the ORIGINAL S. Changing the ambient domain or renormalizing a larger surface changes the boundary/measure problem. No theorem here makes the original arrival set null. A nonanalytic source base obstructs this analytic bypass, not the original one-sided arrival.

## 5. Full source comparison and endpoint consistency

The common-domain identity uses actual physical equality on G_+ first. Equality of the full far field gives equality of the entire H coefficients. Real-diagonal uniqueness in complexified x,y and the identity theorem then identify the complete sources on the common exterior lift, with distinct q_- and q_+. No density equality follows.

A's displaced analytic contour representation keeps both g partial_nu K and -K r. With positive tangent tau and normal -i tau,

\[
\partial_{\nu_a}K=i\tau K_z-i\bar\tau K_w .
\]

For Q_f=integral K f, the fixed-cut jumps are
[Q_f]=i A_f/2,
[Q_f,z]=-if/(2tau)+i integral J_z f/2,
[Q_f,w]=i integral J_w f/2.
Multiplying the derivative formulas by i tau g and -i bar tau g BEFORE integrating gives

\[
[\mathcal G]=\frac{g(t)}2
-\frac12\int_t^{P_\Sigma}
\{\tau gJ_z-\bar\tau gJ_w+irJ\}\,ds .
\]

The local g/2 term is real in coefficient, with the displayed sign; it would be missed by treating the double layer as a simple arc integral. A retains it. Both companion densities use E^c, not E. An actual whole-log turn changes the entire field by -imH/2. The domain outside Sigma contains the outer germ but not the inner source base; moving this integration contour does not supply the later crossing.

For B define P_f,Q_f exactly as in its (4.1), including V_f and both n derivatives. Fixed-w differentiation at z=gamma(t) gives

\[
Z_{f,t}=\tau P_f+\frac{i}{2}f,\qquad Z_{f,w}=Q_f,
\quad U_{f,z}=P_f+\frac{if}{2\tau}.
\]

The positive lower-end contribution follows from
d_t integral_t^P J((gamma(t)-gamma(s))(w-bar gamma(s)))f(s)ds
=-f(t)+tau integral_t^P J_z f.
On the actual graph, f=2i tau(P_f+phi'Q_f), and

\[
m_f=f-2i\tau P_f
=f-\tau\int_t^P J_z f-2i\tau V_{f,z}+n\tau B_{f,z}.
\]

Thus the same positive n tau B_z term survives in the conormal; it is not canceled by treating a sheet label as a free integer.

## 6. B's residual: independent reconstruction and degenerate cases

At fixed real t let
W=Z_barq+conj(Z_q), a=Q_barq, b=conj(Q_q).
As a real-linear map in a variation v of w,

\[
D_wW(v)=av+b\bar v,\quad \det_\mathbb R D_wW=|a|^2-|b|^2=d .
\]

The endpoint terms in W_t are +i bar q/2 and -i bar q/2, so they cancel exactly:

\[
W_t=\tau P_{\bar q}+\bar\tau\,\overline{P_q},\qquad
C=-W_t.
\]

When d != 0, solving the system and its conjugate gives

\[
\chi'=\frac{\bar a C-b\bar C}{d},\qquad
\mathcal R_q=\tau P_q+Q_q\chi'+\frac{i}{2}q.
\]

This is B's expression, with the same conjugations. Since W=0 implies
Z_barq=-conj(Z_q), the full pair of zero equations is preserved from an initial common zero exactly when R_q=0 on the connected interval. One real-conjugacy constraint is not the two complex constraints.

As an adversarial check, B's affine data give tau=1, q=-2i, bar q=2i, P_q=P_barq=0, Q_q=1, Q_barq=2. They satisfy the displayed derivative identities, d=3, C=0, chi=0, but R_q=1 and the two values are t and -t. Thus the omitted residual cannot be an algebraic consequence of the displayed rank formula. This is an abstract algebra check, not physical realization.

When d=0 and (a,b) != (0,0), both a and b are nonzero. The image has real dimension one and the exact compatibility is

\[
\bar a C-b\bar C=0.
\]

This is necessary by eliminating v; it is sufficient because it characterizes the one-dimensional real image. The homogeneous solutions satisfy av=-b bar v, leaving one real parameter. If a=b=0, solvability instead needs C=0 and gives no velocity constraint. In both cases the full derivative residuals remain. B does not discard these cases or prove their original-mu measure zero.

B's other nonphysical countertest also survives reconstruction. A nonnegative smooth g with zero set a positive-measure nowhere-dense perfect E yields a disk-holomorphic smooth H with Re H=g on the circle. The Fourier coefficients decay faster than any power, so H and all derivatives extend continuously to the boundary. For small epsilon,
h=z exp(epsilon H) has h'=exp(epsilon H)(1+epsilon zH') nonzero, while theta=t+epsilon Im H(e^{it}) has positive derivative. The smooth trace q0=exp(-i theta/2) has bar q0/q0=exp(i theta), but h(e^{it})=exp(epsilon g)exp(i theta); equality occurs precisely on E. The mismatch is not a single holomorphic function. Privalov uniqueness cannot be applied to it. The construction imposes none of the actual source equations, and removes no actual source class.

## 7. Main's nonphysical natural boundary: complete challenge

Let N_j=j!, j>=4 and a_j=exp(-sqrt(N_j)). For each derivative order r,
sum a_j N_j^r converges: eventually r log N_j <= sqrt(N_j)/2 and sqrt(j!) grows at least geometrically. Therefore all complex and real derivatives of
g(t)=sum a_j t^{N_j}
converge uniformly on the closed disk. Termwise derivative calculations at its boundary are legitimate. Interior normal convergence gives holomorphy.

Fix a root of unity omega of order l. All N_i for sufficiently large i are divisible by l. Let m_j=floor sqrt(N_j), and choose j so m_j exceeds the degrees of every exceptional early term. Multiplication by omega^{m_j} makes all remaining terms in g^(m_j)(omega) positive real:

\[
|g^{(m_j)}(\omega)|\ge e^{-\sqrt{N_j}}(N_j)_{m_j}.
\]

For large N=N_j, sum_(r=0)^(m-1) log(1-r/N) >= -2, since m<=sqrt N and log(1-x)>=-2x for small x. Hence (N)_m>=e^-2 N^m. For any fixed analytic radius rho>0,

\[
\log\frac{|g^{(m)}(\omega)|\rho^m}{m!}
\ge-\sqrt N-2+m\log(\rho N/m)\longrightarrow+\infty .
\]

No analytic germ at omega can satisfy this. A putative continuation through any other boundary point contains a boundary arc and hence a root of unity, so the unit circle is a natural boundary everywhere. This argument uses no unexamined gap theorem.

For f(zeta)=zeta+epsilon g(1/zeta), the disk is convex, and

\[
|g(1/\zeta)-g(1/\xi)|
\le M_1|1/\zeta-1/\xi|
\le M_1|\zeta-\xi|,\quad |\zeta|,|\xi|\ge1 .
\]

Thus |f(zeta)-f(xi)| >= (1-epsilon M1)|zeta-xi| and
|f'-1| <= epsilon M1 <1/4. These are global exterior univalence and nonvanishing derivative, not just boundary injectivity. The boundary curve is smooth and regular. The homotopy zeta+s epsilon g(1/zeta) never passes through 0 on |zeta|=1, so its winding about 0 is one. This confirms 0 is inside. The image is the unbounded complementary component: f is locally open and an injective boundary-continuous map with the stated behavior at infinity; an image boundary point finite and away from the boundary curve would have a compact subsequence of preimages in the open exterior, a contradiction. No missing image slit remains.

For every R>1, f(Re^{it}) is analytic and regular and bounds a Jordan region strictly containing the inner region, since f maps the intervening annulus injectively. No analyticity of the inner curve is inferred.

On 1<|zeta|<R^2, set
z=f(zeta), w=f(R^2/zeta).
The coefficients of f are real; G=G* and the antiholomorphic involution
iota(zeta)=R^2/bar zeta
satisfies z(iota)=bar w and w(iota)=bar z. On |zeta|=R, w=bar z. Both derivatives are nonzero. The map is injective by its z coordinate, so the smooth graph itself is its normalization. It is relatively closed in G x G*: approaching either parameter boundary makes one coordinate leave the ambient product. This is the actual normalization of THIS TEST SURFACE, not the physical S.

The winding of z along a positive parameter generator is +1 and of w is -1. Since neither vanishes, zw has zero winding and a holomorphic log. It can be normalized as log|z|^2 on the central physical oval. One can check boundedness without assuming a log on a multiply connected domain: write
f(zeta)=zeta[1+epsilon g(1/zeta)/zeta].
Each bracket has distance less than 1/4 from 1, so
log(zw)=2log R+log[1+epsilon g(1/zeta)/zeta]
+log[1+epsilon g(zeta/R^2)/(R^2/zeta)]
is single valued and smooth bounded up to both ends. This verifies the authors' global-log assertion.

For the canonical disk covering based at the central oval, put t=log zeta and L=2log R. The strip 0<Re t<L maps bijectively to the upper half-plane by exp(i pi t/L). Its two infinite directions give 0 and infinity; after mapping the chosen interior base to disk center these are two angular-null boundary points. At every other disk boundary point t has a finite limit on one strip side. Consequently the two source faces have total angular mass one. The bounded harmonic function Re t/L has boundary values 0 and 1 and value 1/2 at that base, so each face has mass 1/2 with the ORIGINAL disk angular measure of THIS TEST. There is no conditioning or exhaustion replacement.

Finally phi(z)=f(R^2/f^{-1}(z)). Its exterior boundary derivative is nonzero. If it extended holomorphically through z_b=f(zeta_b), its local inverse would be holomorphic. W(zeta)=f(R^2/zeta) is already holomorphic with nonzero derivative near |zeta_b|=1. The identity
f(zeta)=phi^{-1}(W(zeta))
would continue f, and then g, through the corresponding unit-circle point, contradicting the established natural boundary.

**Scope challenge:** this surface is not a common zero set of the original two full Helmholtz sources; its log is not the source quotient 4pi V/H. The authors say so. It refutes only the geometric implication that an analytic outer oval, reflected regular normalization, a bounded global log and positive canonical angular mixed mass force graph continuation. It is not an original-source or physical counterexample.

## 8. A's auxiliary local example and retained open-path data

For completeness, A's half-plane series F=sum e^-sqrt(n) exp(-nz+kappa w/n) satisfies L F=0 termwise and every finite derivative converges uniformly for Re z>=0 and bounded w. F(c,z) and H_N(z,c) are entire in z. At z=0,w=c>0 the nth positive term with n=4m^2 gives
|F_z^m(0,c)| >= (4m^2)^m e^-2m,
violating every analytic factorial bound. The selected H_N subtraction arranges the common zero and leaves both first derivatives nonzero for sufficiently large N exactly as claimed; when T_w(0,c)=0 the strictly positive (H_N)_w/H_N prevents a zero u_w. If the smooth graph extended, section 2 would extend u and contradict this derivative growth. Its reflected phases coincide and it is not actual scattering data.

B's full source primitive is reused at its previously read scope: for an open path the primitive endpoint difference and actual log increment both remain. This review constructs no new closed cycle from positive original mu, and none from the contact theorem. The zero-set contours, signed circulation and every resonant component remain available and unremoved. The forced equation for U#-hU and the ambient ph volume term are not altered by any calculation above.

## 9. Dependency and reproducibility boundary

New bearing historical bodies read in full: R002 I/INTERFACE_CHECK.md (signed-radius proof, all kernel scope) and I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md (full source product/deck). The previously fully read N2b fixed-cut source body, R003 mixed-collar detector body and R006 B002 primitive body were reused after exact hash checks. All 26 prior read files were unchanged. The new ledger records precise paths, hashes and uses; author packet ledgers are provenance, not substitutes for reading a proof relied upon.

Reproduce this challenge by checking (C.1) derivatives and characteristic traces, the integration-by-parts sign and matching value in (C.2), reflected label reversal in (C.4), the two determined physical-arm corrections, signed-radius continuation at critical zeros, B's real 2x2 elimination including d=0, and the positive factorial-tail estimate and disk-cover mass computation in section 7. There is no numerical theorem claim.

No repair of a false author line is incorporated here: no false line within the stated conditional claims was found. The explicit log formula above and the expanded matching calculation spell out the claimed steps for challenge purposes; any stronger theorem proposed by C on their basis would be author work requiring another checker.

M: open. General N2: open. X2: open and not excluded by these local calculations. Original CB2D: open. R1's independent review remains separate and unread. Whole-problem verifier and Lean: not called.

Terminal verdict: CHECKPOINT.

