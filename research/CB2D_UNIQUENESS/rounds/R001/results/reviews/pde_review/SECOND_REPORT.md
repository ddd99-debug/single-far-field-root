# Independent PDE and source audit: S8 and S9

Role: new nonauthor PDE/complex-analysis reviewer. RH_MODE=AUDIT_RH. Evidence class: AUDIT_FINDING_ONLY. Terminal verdict: **CHECKPOINT**.

I found no substantive mathematical error in S8 or S9 at their printed scope. The arbitrary-center derivative far fields, real-flow argument, two-dimensional optical and force constants, logarithmic negative-part coefficient, and complete signed wall identity all check. Neither result excludes an original matching pair. This is a scoped independent audit finding, not whole-problem verification or formal verification.

The first report remains unchanged. I have neither read nor discussed the other reviewer's findings. No whole-problem verifier, formalization, new physical illumination, or numerical certificate was used.

## 1. Frozen input and exact reading ranges

The add-on manifest SHA256 is `2536917e85ded9d9e4feb38630e1e896e5c09e18f734b2d7fef084b150269b96`. All five listed files matched their SHA256 and byte lengths before mathematical review; the raw result is `HASH_VERIFICATION_002.json`.

The full original target remains the original problem read in the first frozen packet, SHA256 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`. I retain its preselected k>0 and d in S1, exactly unit incident wave, smooth one-sided Jordan material, connected own exterior, zero trace on every original wall, and outgoing scattered part. Equality of two far fields still gives field equality only in the common unbounded fluid E.

All new paths below are relative to `addon_002/`. `M` abbreviates `results/cb2d/CB2D-R001-20261016/math/`; `P` abbreviates `data/cb2d/CB2D-R001-20261016.refs/sources/Pharos07/`.

| File | Exact range read | Role |
|---|---:|---|
| `M/ROOT_FULL_SOURCE_RADIATION_001.md` | 1–96, full | S8 candidate and all its proof |
| `M/ROOT_TRANSVERSE_STRIP_COST_001.md` | 1–91, full | S9 candidate and all its proof |
| `P/round29/CANDIDATE_STATEMENT.md` | 1–280, full | Exact historical scope and definitions |
| `P/round29/CANDIDATE_PROOF.md` | 238–366, complete section 2; 367–483, complete section 3; 802–978, complete section 6 | Reconstruct source/flow method and distinguish 3D constants and exceptions |
| `P/MAIN_01_COMPACT_RELATIVE_SOURCE.md` | 1369–1462, complete section 18; 1463–1554, complete section 19; 1555–1651, complete section 20; 1652–1707, complete section 20a | Reconstruct exact inherited transverse-stress method and scope |

I did not audit the other historical proof sections, the historical special collar theorem, its acceptance labels, or its numerical bounds. Reading the full historical statement does not certify those unrelated claims. The present candidates supply the arguments used here directly. The imported method is accurately identified as reuse; the reported planar differences are independently recalculated below.

Foundational inputs are local smooth elliptic boundary regularity, interior analytic continuation, two-dimensional outgoing Rellich uniqueness, fixed-order differentiated far-field expansions from the actual compact wall source, the local flow-box/inverse-function theorem, Green and divergence identities, and elementary calculus. No theorem or auxiliary geometry hypothesis was added to repair either candidate.

## 2. S8 — exact statement and dependency reconstruction

S8 concerns the particular two fields `D_d s=(ik-d dot grad)s` and `K_o s=J(x-o) dot grad s`, for every real center o. It is not a statement about every arbitrary choice of a translational differential operator. With the printed A and H, its claim is strict positive definiteness of their complete radiation Gram, together with the printed source, optical, force, and forward-loss identities.

The complete chain is:

1. The original source and outgoing condition give smooth full far fields and differentiated asymptotics.
2. Nonempty original material and the unit plane wave give F nonzero, hence A nonzero.
3. Gram degeneracy gives H=zeta A; integration on the whole circle makes zeta real.
4. Rellich on the original connected exterior turns this radiation identity into the actual differential relation `Y dot grad s=ik zeta s`.
5. A transverse flow from any original wall point would create a true-fluid open set of nonzero constant modulus, forbidden for an outgoing Helmholtz field.
6. Therefore Y is tangent to the whole original wall; the unchanged wall trace then forces K_o p=0 on that whole wall.
7. In the plane, this confines the whole boundary to a line, contradicting a bounded nonempty open material.
8. Separately, the full Green identity determines the two-dimensional constants and all optical/force signs. Same-data pairing retains the diagonal matching kernel.

### 2.1 Arbitrary-center derivative far fields

Write `c2=e^(i pi/4)/sqrt(8 pi k)`. The centered physical expansion is

`s(o+r theta)=c2 e^(ikr) r^(-1/2) F_o(theta)+O(r^(-3/2))`,

with `F_o=e^(ik theta dot o)F`. The sign of the center phase follows from `|o+r theta|=r+theta dot o+O(r^(-1))`. In centered polar coordinates, K_o is exactly the angular derivative, so its far field is H=partial_t F_o. The translation derivative has far field `ik(d dot theta)F_o`; hence D_d has far field `A=ik(1-d dot theta)F_o`. Smoothness of the fixed source justifies differentiating the asymptotics and the radiation condition; there is no factor of r left in the rotational leading term.

The radiation flux of two fields with these amplitudes is `2ik|c2|^2` times the full circular pairing, namely `i/(4 pi)` times that pairing. Thus the norm convention gamma=1/(8 pi), with beta=2 gamma=1/(4 pi), is consistent. No spherical-area factor or 3D inverse-radius amplitude is used.

### 2.2 Real proportionality and legal physical flow

Since F is smooth and nonzero and `w=1-d dot theta` is positive except at one direction, both `integral w|F_o|^2` and E_D are strictly positive. Equality in Cauchy–Schwarz therefore gives a single complex constant zeta with H=zeta A. The real part of `integral (partial_t F_o) conjugate(F_o)` is half the integral of the derivative of |F_o|^2 and vanishes by periodicity. The right side has real part `-k Im(zeta) integral w|F_o|^2`; zeta is consequently real, including the possible value zero.

Both derived fields are outgoing homogeneous Helmholtz fields in the actual connected G. Rellich and interior continuation give `K_o s=zeta D_d s` throughout G. Rearranging gives

`Y=J(x-o)+zeta d`, `Y dot grad s=ik zeta s`.

Y is a real smooth affine field. If Y dot nu is nonzero at a wall point, it has a fixed nonzero sign on a smaller smooth wall arc. The map from that arc and a sufficiently short time interval of the appropriate sign to its ambient flow image has nonzero Jacobian and enters the original fluid. It sweeps an open true-fluid set. Along these curves the differential relation integrates from the smooth wall limit `s=-p`. Since zeta is real and |p|=1, |s|=1 throughout this open set. No division by q, noncritical-normal assumption, global flow preservation, analytic wall, or extension through material is needed.

The constant-modulus lemma is valid: locally write s=C exp(i phi), with real smooth phi, since C>0. Helmholtz gives Delta phi=0 and |grad phi|^2=k^2. The Euclidean identity `Delta |grad phi|^2=2|Hess phi|^2` then gives an affine phase. The corresponding plane wave agrees with s on an open ball and, by actual-domain continuation, throughout connected G. That contradicts the planar outgoing O(r^(-1/2)) decay. Hence Y dot nu=0 on the entire original wall.

The trace calculation keeps K_o p: D_d p=0 and U=0 imply `D_d U=-(d dot nu)q` on the wall, whereas `K_o s=(J(x-o) dot nu)q-K_o p`. Thus `(Y dot nu)q=K_o p` without dividing by q. Tangency gives K_o p=0, hence `d dot J(x-o)=0` on the whole wall. Its nonzero linear gradient makes it impossible for this line to be the entire boundary of a bounded nonempty open material. The extrema argument in line 50 is sufficient. This is exactly where the 3D axial exception disappears in the plane.

### 2.3 Full source, optical and force signs

For an outgoing v with admissible whole-wall traces f and g, the exterior representation has far field

`F_v(theta)=integral_Gamma [-ik(theta dot nu)f-g] exp(-ik theta dot y) ds`.

Apply Green to conjugate(U) and v between the original wall and a large circle. The fluid's inner normal is -nu, so its contribution is `+integral f conjugate(q)`. The plane-wave outer flux is -F_v(d). The scattered outer flux is `i beta integral F_v conjugate(F)`, because `2k|c2|^2=1/(4 pi)`. Therefore

`integral_Gamma f conjugate(q)=F_v(d)-i beta integral_S1 F_v conjugate(F)`.

For v=s, f=-p makes the left side conjugate(F(d)). This yields `Im F(d)=beta ||F||^2/2=||F||^2/(8 pi)` with a positive sign.

For v=e dot grad s, its wall trace is `(e dot nu)q-ik(e dot d)p`, and its far field is `ik(e dot theta)F`. Substitution gives

`e dot Q=ik(e dot d)[F(d)-conjugate(F(d))]+beta k integral (e dot theta)|F|^2`,

and therefore

`Q=-(k/(4 pi)) integral_S1 (d-theta)|F(theta)|^2 dtheta`.

The sign of Q dot d is negative. The gap formula follows algebraically from `2w-w^2=1-(d dot theta)^2`; it is strictly positive because a nonzero smooth F cannot be supported on the two directions where the latter factor vanishes. These are all exact two-dimensional constants for the original unit source.

### 2.4 Matching kernel and finding

For a hypothetical same-data pair, A and H are the same complete far fields for the same center. The difference of coefficient combinations has squared radiation norm `gamma ||(c_D,1-c_D,2)A+(c_K,1-c_K,2)H||^2`. Strict independence says this vanishes exactly when the two coefficient columns agree. Its full diagonal subspace remains; equal actual derived fields on E lie in that kernel. Positivity for one obstacle cannot be reinterpreted as positivity on every nonzero joint pair.

**S8 finding:** no false claim or unsupported load-bearing implication found in the printed scoped theorem. No repair is required. This is pointwise strictness for each fixed actual obstacle and center; no geometry-uniform lower bound, second illumination, hidden-fluid equality, or uniqueness conclusion is obtained. The missing original-problem source-exclusion estimate is acknowledged, rather than supplied by a Green-identity rearrangement.

## 3. S9 — exact statement and dependency reconstruction

S9 fixes a nonzero real h in C_c^infinity(R), takes physical coordinates x=t d+y n with n=Jd, and uses V=h(y)n and a=h'(y). The family is compact only in the transverse coordinate, independent of t, and has no longitudinal vector component. These restrictions are essential to both the conclusion and the dimension comparison.

The complete chain is:

1. The actual compact wall layer produces uniform fixed-strip expansions, including improved transverse derivatives.
2. S8's optical identity and the original nonzero-field argument give F(d) nonzero.
3. The positive zeroth-order cost has a 1/|t| tail whose integral is the stated C_h log T; the transverse derivative term is integrable.
4. The positive-part map's Lipschitz bound gives the same leading coefficient for the negative part of the combined bulk.
5. The exact stress divergence and the full wall values s=-p, grad s=q nu-ik d p give the complete signed wall identity.
6. End fluxes vanish and the leading signed transverse tail cancels because integral h'''=0. This conditional signed integral is not an absolute finite budget.

### 3.1 Uniform strip expansions and derivative improvement

On a fixed compact y interval, r=|t|+O(|t|^(-1)) and the physical direction equals plus or minus d plus O(|t|^(-1)). Substitution into the full differentiable far-field expansion gives

`s=c2 |t|^(-1/2) exp(ik|t|) F(plus/minus d)+O(|t|^(-3/2))`,

and hence

`|s|^2=|F(plus/minus d)|^2/(8 pi k |t|)+O(|t|^(-2))`.

The transverse derivative estimate is not obtained by differentiating an uncontrolled big-O term. It follows from the actual fixed source: for source point z on the compact wall, `partial_y |t d+y n-z|=(y-n dot z)/|t d+y n-z|=O(|t|^(-1))` uniformly. Differentiating the Hankel layer therefore gives `partial_y s=O(|t|^(-3/2))`. Equivalently, the radial derivative has this extra transverse factor and an angular derivative has an extra inverse radius. The same fixed-order expansion gives `partial_t s=plus/minus ik s+O(|t|^(-3/2))`, which is sufficient for the real end-flux estimate below. Smoothness of actual q and compactness of the wall justify uniform integration. The entire fixed strip is actual fluid for large |t|.

Thus `integral_G |h'| |partial_y s|^2` is finite: its tails are O(|t|^(-3)), and its bounded near-field part is finite by smooth wall regularity.

### 3.2 Logarithmic coefficient and strict positivity

The positive potential cost has the exact leading coefficient

`(1/2) integral (h''')_+ |s|^2 = [(|F(d)|^2+|F(-d)|^2)/(16 pi k)] [integral (h''')_+] log T+O(1)`.

Each of the two ends contributes one log T with its own directional intensity; there is no additional factor of two. The O(|t|^(-2)) remainder is integrable uniformly over the compact transverse support.

S8 gives `Im F(d)=||F||^2/(8 pi)>0`; the strict inequality uses the original nonempty wall and unit incident wave, not arbitrary outgoing radiation. Thus F(d) is nonzero. Since nonzero compactly supported h cannot have identically zero third derivative, and integral h'''=0, the positive-part integral of h''' is strictly positive. Hence C_h>0 without any nonvanishing assumption at the backward direction.

Pointwise, set `b=(1/2)h'''|s|^2` and `a=b-2h'|partial_y s|^2`. The inequality `|a_+-b_+|<=|a-b|` bounds the integrated difference by the finite quantity `2 integral |h'||partial_y s|^2`. Therefore the negative part of the full B_h has the same C_h log T+O(1). The separately budgeted derivative-negative term is also integrable and does not alter that coefficient. Finite compact-wall contributions only change the bounded remainder.

### 3.3 Complete stress and wall-source expansion

For the unhalved tensor in lines 53–59, direct Helmholtz differentiation gives div T=0. Expanding div(TV), the scalar correction a Re(conjugate(s)grad s), and the gradient correction cancels the cross derivatives of a and gives precisely

`div J_s=grad conjugate(s) dot [2 sym DV+(a-div V)I] grad s +[k^2(div V-a)-(1/2)Delta a]|s|^2`.

With a=div V=h', only `2h'|partial_y s|^2-(1/2)h'''|s|^2` remains. No incident-plane bulk term is silently dropped: this identity is applied to the actual scattered s, and its incident dependence returns in the full wall terms.

For an explicit sign check, let b=Im(conjugate(p)q). On the wall,

`|grad s|^2=|q|^2+k^2-2k(d dot nu)b`.

Expansion of the tensor term and its scalar subtraction cancels the terms proportional to `(d dot nu)(V dot nu)b`, leaving

`T(s)V dot nu=(V dot nu)|q|^2-2k(V dot d)b+2k^2(d dot nu)(V dot d)`.

Only the last two terms vanish when V dot d=0. The remaining scalar corrections are `-h' Re(conjugate(p)q)` and `-(1/2)h''(n dot nu)`, because s=-p and |s|^2=1 on the whole original wall. Thus the complete wall expression in line 70 is correct. In particular, the actual linear q pairing has not been replaced by zero or mistaken for a homogeneous Helmholtz test.

Choose the side edges beyond the support of h and its derivatives. J_s vanishes there. At t=plus/minus T, `T(s)V dot d=2h Re(partial_t s conjugate(partial_y s))=O(T^(-2))`. Also `Re(conjugate(s)partial_t s)=O(T^(-2))`, since its possible O(T^(-1)) term is purely imaginary. The gradient of a has no d component. The finite-width end fluxes therefore tend to zero. The fluid inner normal is -nu, giving exactly the plus whole-wall term in line 75 after rearrangement.

The signed bulk limit is also independently visible from its cross-section integral: the possible O(1/|t|) coefficient is a constant times integral h'''=0; the remaining tail is O(|t|^(-2)). This statement is about the printed strip truncation or the specified iterated integration. It does not make the positive and negative Lebesgue integrals finite. Indeed both signs have logarithmic tails because integral (h''')_-=integral (h''')_+>0. The stress identity and the divergent negative budget are therefore mutually consistent.

### 3.4 Dimension and scope finding

The historical 3D fixed-cylinder arguments integrate the O(|t|^(-2)) squared amplitude and obtain finite zeroth-order cost. In the present physical plane, squared amplitude is O(|t|^(-1)); S9 correctly replaces that conclusion by the explicit logarithm. The transverse derivative's squared amplitude is O(|t|^(-3)), not the copied 3D O(|t|^(-4)). The geometric loss of a nonzero compact transverse solenoidal vector field is also exact: on a one-dimensional transverse line, divergence-free h(y)n means h'=0 and compact support then means h=0.

**S9 finding:** no false claim or unsupported load-bearing implication found in the printed scoped result. No repair is required. It disproves finite absolute negative cost for this fixed transverse compressible family. It does not exclude longitudinal components, t-dependent or noncompact profiles, exact renormalization, pair subtraction, or other full-source multiplier methods. It neither compares the divergent budget favorably with a filled cell nor identifies hidden-fluid fields.

## 4. Findings classification, limitations, and reproduction

No substantive false scoped claim was found, and no missing load-bearing proof was identified within the stated foundational boundary. No unsupported full-target promotion appears in these add-on candidates. The nonzero constant-modulus step and the one-dimensional transverse degeneracy are genuine planar mechanisms; the source Green identities and the physical-flow method are accurately described as reuse with recalculated constants.

There is no inference here that the original uniqueness claim is false. The exact joint Gram diagonal and the finite signed strip identity show why the new restrictions are compatible with the presently unexcluded pair and why neither should be promoted to uniqueness.

To reproduce: check all five add-on hashes; use the complete original physical normalization; differentiate centered physical asymptotics; test the Gram equality against conjugate(F_o) on the full circle; use the original smooth wall to enter real fluid along a transverse Y-flow; then retain K_o p in the wall trace. For S9, differentiate the actual layer at fixed transverse y, integrate each 1/|t| tail once, use the positive-part Lipschitz estimate, and expand all three wall terms before applying the fluid normal sign. No numerical tests or mode truncation are needed.

Exactly one first open arrow for the original target remains:

> The complete source condition of the preselected unit-amplitude plane wave excludes a second actual zero wall, including every complete filled comparison cell and the strictly nested annulus.

This second report is independently frozen; any later correction must go in a new report. Evidence class: AUDIT_FINDING_ONLY. Terminal verdict: **CHECKPOINT**.
