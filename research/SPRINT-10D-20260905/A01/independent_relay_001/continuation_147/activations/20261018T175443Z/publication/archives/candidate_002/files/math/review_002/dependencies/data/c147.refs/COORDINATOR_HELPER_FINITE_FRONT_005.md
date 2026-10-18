# C147 finite-front closure and Tsuno side test 005

**AUTHOR_RESEARCH; complementary discovery, not independent review.** Requested Astra / ultra; actual backend/model/effort attestation UNKNOWN. Same C147 T0=2026-10-18T17:54:43.887Z and T_stop=2026-10-19T03:54:43.887Z. No subordinate role, verification, publication, configuration change, Goal mutation or old-task restart was performed.

## 1. Fixed input identity and scope

The following live files were each read twice with identical text and identical SHA-256 values. PROOF section 13 was then separately extracted between two further matching whole-file hashes. No changed identity was observed during these reads.

- `native/generation/results/c147/PROOF.md`: `79dc5b8db653881be677a948e56d9b37fee07f7088904746a92ecf0b5ae1b703`.
- `native/generation/results/c147/PDE_FRONT_ATLAS.md`: `95e0d13b8b7220d02da9b8c17ef380d83249c1732e85a25ede51c9680c112750`.

Paths are relative to `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/`. Section 13 remains post-freeze AUTHOR_RESEARCH conditional on its section 7 construction; this report does not promote it to native acceptance. Its coherent complete fields are consumed in precisely that author-research status. The complete local `native/generation/data/c147.refs/literature/Tsuno_1976.txt` was also read. No new source-cycle construction or external theorem beyond its stated half-side test is introduced.

Use a=z_n-i z_t, b=z_n+i z_t, s=z_l, a0=2B*, R=Rg, and the unchanged R<B*. Write x=Re a, v=Im a, u=Re b, q=Im b, s=p+iy. The principal operator is 4 partial_a partial_b+partial_s^2. The original tube is T={x>0,u>0,xu>y^2}; G has squared Cartesian displacement norm (|a-a0|^2+|b|^2)/2+|s|^2<R^2.

Section 13 supplies the full closed Cartesian eta-neighborhood K_eta of

\[
K_0=\{(a,b,s)=(a_0+A,-B,0):6R/5\le A\le5R/4,
\ R/4\le B\le5R/4\}.
\]

Keep its actual eta and every original witness. In particular

\[
\eta<\frac{(\sqrt2-5/4)R}{4\sqrt2}<\frac R{16},\qquad
\eta<\frac{(1-\sqrt{13}/4)R}{4}.
\tag{F1}
\]

The *entire* K_eta is retained below, not just the narrower faces displayed in the source.

## 2. A complete finite box, all of whose faces really are supplied

Put

\[
x_-=a_0+6R/5,\quad x_+=a_0+5R/4,\quad
u_+=\eta^2/(8x_-),\quad c=a_0/2>0.
\]

Consider the closed finite box

\[
\mathcal B_0=\{x_-\le x\le x_+,\ -5R/4\le u\le u_+,
\ |v|,|q|\le\eta/4,\ |s|\le\eta/4\}.
\tag{F2}
\]

For -5R/4<=u<=-R/4, the same real center belongs to K0 and the complete transverse error has squared Cartesian norm at most

\[
\tfrac12(v^2+q^2)+|s|^2\le\eta^2/8.
\]

Thus every such point is inside K_eta with the explicit remaining distance margin eta(1-1/sqrt(8)). For -R/4<=u<=u_+, note u_+<R/4 by (F1) and x_->2R. The real spine displacement has norm at most sqrt(13)R/4, so the whole transverse box lies in the ORIGINAL G with margin at least

\[
R-\sqrt{13}R/4-\eta/\sqrt8>0.
\tag{F3}
\]

Consequently the complete box, not just its boundary, already has the coherent full fields from section 13 and G. This includes neighborhoods of every intersection of faces. The upper face u=u_+ is additionally strictly in T, since

\[
xu_+\ge\eta^2/8>y^2\quad (|y|\le\eta/4).
\]

The faces x=x_-, x=x_+, v=+/-eta/4 and q=+/-eta/4 have characteristic coordinate conormals, but they are already supplied by the preceding complete-domain inclusion. The circular s-side |s|=eta/4 has principal symbol conj(s)^2, whose modulus is eta^2/16. No inference of data from that symbol is needed. All edges and corners retain the same strict margins (F3) or eta(1-1/sqrt(8)), so no unproved corner smoothing is used.

Inside this box the proposed main face

\[
h_\varepsilon=y^2-xu-\varepsilon(x-c)=0
\]

has its exact principal symbol

\[
4(h_\varepsilon)_a(h_\varepsilon)_b+(h_\varepsilon)_s^2
=\varepsilon c>0.
\tag{F4}
\]

On any specified epsilon interval bounded below by epsilon0>0 the symbol bound is epsilon0*c. Its lower depth is g_epsilon(x)=epsilon(1-c/x), increasing in x. As long as the complete lower face stays within (F2), its whole side and every cap are supplied. This closes a finite geometric configuration, but supplies no new environmental domain: (F2) was already wholly in K_eta union G. It is not a finite middle-arrival theorem.

## 3. The first failed end-face inequality when this box is made useful

Let x_c=(x_-+x_+)/2=a0+49R/40 and prescribe the concrete center depth D=3R/2. Reaching that depth with (F4) requires

\[
\varepsilon_* =\frac{D}{1-c/x_c},\qquad
g_{\varepsilon_*}(x_+)>D.
\tag{F5}
\]

Even retaining the whole original eta-neighborhood, its real right end at x=x_+ reaches at most depth

\[
M_\eta=5R/4+\sqrt2\eta<3R/2.
\tag{F6}
\]

The inequality is strict by (F1). At the real end point (a,b,s)=(x_+,-g_epsilon*(x_+),0), the distance to K0 is greater than R/(4sqrt(2)), so its distance margin beyond K_eta is greater than

\[
R/(4\sqrt2)-\eta>0.
\tag{F7}
\]

Its distance from Y* is greater than sqrt(61/32)R>R. It is outside T because u<0, and outside actual A0 because the original wall point A has q_A=ab+s^2=-x_+g_epsilon*(x_+)<0. Thus a noncharacteristic main face cannot supply this missing right end. Original A1 membership and all old leaf widths remain to be checked using their actual atlas data; they are not declared absent. This is a precise failed inclusion for the specified input family, not a theorem of noncontinuability.

## 4. One repair: retain both paid ends and test Tsuno at the interior cap

Replace the monotone depth by a finite parabolic bulge, preserving the already supplied end depths. Set

\[
d=R/40,\quad k=400/R,\quad
g_t(x)=5R/4+t\{R/4-k(x-x_c)^2\},\quad 0\le t\le1.
\tag{F8}
\]

Here x_- and x_+ are x_c-d and x_c+d, so g_t(x_-)=g_t(x_+)=5R/4 for every t. The upper face and end/corner neighborhoods from (F2) remain supplied. At t=0 the entire box is supplied. At t=1 the center depth is g0=3R/2.

The corresponding main face is y^2-xu-xg_t(x)=0, with exact symbol x^2 g_t'(x)=-2tk x^2(x-x_c). It is characteristic at x=x_c. This calculation is used only to locate the precise Tsuno test; the one-variable maximum observation by itself is already in the author's section 13.1.

The finite lateral input also fails concretely at the deeper middle. For example at t=1, a=x_c+i v, b=-g0+i(g0/x_c)v, s=0, with v=eta/4, the point lies on a lateral v-face and on the main cap. Its distance from K0 is at least R/(4sqrt(2)), hence it is outside the *entire* K_eta by (F7); its distance from Y* is at least sqrt(6001/3200)R>R. Its actual q_A is -g0(x_c+v^2/x_c)<0. Thus that side is outside G, K_eta, T and A0. No A1 or global leaf exclusion is inferred. The paid end pieces alone do not close this bulge.

Now test the proposed Tsuno repair at the real cap center (a,b,s)=(x_c,-g0,0). Define explicit local holomorphic variables

\[
z=a-x_c,\qquad w=b+g0,
\qquad F(z,w,s)=-w+kz^2.
\tag{F9}
\]

dF is nonzero, and the principal symbol on this complex hypersurface is

\[
4F_aF_b+F_s^2=-8kz.
\]

It vanishes at the center but is not identically zero on F=0, where w=kz^2. Thus Tsuno's local nonidentical-characteristic hypothesis is satisfied exactly. Its other indispensable hypothesis, the original field on the *whole* local side Re F<0, is not supplied.

Indeed even if one provisionally granted the full attempted interior at t=1, its local inequality would be

\[
\Re w>k(\Re z)^2+\frac{(\Im s)^2}{x_c+\Re z}.
\tag{F10}
\]

For any sufficiently small nonzero real v put

\[
z=iv,\quad s=0,\quad
g(v)=g0+kv^2/2,\quad
w=-kv^2/2+i\,g(v)v/x_c.
\tag{F11}
\]

Then Re F=-kv^2/2<0, but Re w<0, so (F10) fails strictly. These are arbitrarily near the cap center and lie *deeper than the entire attempted bulge*, not merely beyond one previously chosen transverse cutoff. Taking 0<|v|<=eta/4 small enough also keeps |Im b|<=eta/4.

The points (F11) are provably outside T, G and the entire K_eta: their b depth is at least g0, giving the same positive margins (F7) and sqrt(6001/3200)R-R. They are also outside actual A0, since

\[
q_A=(x_c+iv)\{-g(v)+i g(v)v/x_c\}
=-g(v)(x_c+v^2/x_c)<0.
\tag{F12}
\]

They have not been excluded from unknown portions of original A1 or the complete old leaf atlas. Such a chart could repair the missing side only after its real width, full field and overlap identity are verified. Their membership cannot be supplied by naming an unspecified collar.

There is a stronger local geometric reason that changing the quadratic coefficient in (F9) does not solve this particular side problem. A pluriharmonic side touching (F10) at the center and contained in it would have the same normal dw. Its complex boundary can therefore be written w=phi(z,s), with phi holomorphic and phi(0,0)=0. Containment of the closed boundary in the closed side would require, at s=0,

\[
\Re\phi(z,0)\ge k(\Re z)^2.
\]

The circle average of the left side is zero by the harmonic mean-value property, while that of the right side is k r^2/2>0. This is impossible. Equivalently the attempted side has positive Levi curvature k/2 in the z direction at the cap. Thus no full Re F half-side can be obtained merely by an inscribed pluriharmonic replacement at this parabolic cap. Extra already matched field coverage is required. This conclusion concerns this explicitly attempted domain, not every possible front.

## 5. Q labels and retained atlas conditions

The source section 13 gives coherent complete ambient fields matched radially to G. It does not prove that every Q root in these boxes belongs to the original zero component. A valid new zero tag still needs a chain of relative-open Q overlaps, beginning in that original G component, with the same complete field.

There is a concrete warning against assigning a Q target to the real center boxes. On their spine the physical Cartesian coordinates are

\[
Y=A+\tfrac12(a+b)\nu+i\tfrac12(a-b)t.
\]

Writing C=alpha*t2^3+beta*t3^3 and beta_eff=(a-b)/2>B*, the original endpoint relation L=2(B*)^2 C gives

\[
\Im P(Y)=4\beta_{\rm eff} C\{(B_*)^2-\beta_{\rm eff}^2\}.
\]

For C!=0 none of these real-spine postcontact points lies on Q. A small transverse box is not automatically a Q chart or an intersection with the selected 017 root. For C=0 the remaining real quartic equation still has to be checked. The actual 017 chart, all original A1 projection tests and the compact-path-dependent leaf widths in the fixed atlas remain unchanged. No new zero is inferred from an off-Q radial identity.

**Result:** the genuinely supplied finite faces close only a box already contained in K_eta union G (with its upper face in T). The monotone noncharacteristic main face loses its paid end before the prescribed depth 3R/2. One end-preserving repair was tested: at its interior cap Tsuno's symbol condition succeeds but its complete Re F side fails by the explicit points (F11), with strict exclusion from T/G/K_eta/A0. A1 and whole-leaf exclusions are not claimed. There is no new same-Q old-atlas exit, finite middle bridge, arrival-correction bound, target closure or original-pair exclusion. The first missing input is an actual complete field chart covering the deeper end or the cap's transverse half-side, plus the original Q-component overlap; the main-face symbol alone supplies neither.
