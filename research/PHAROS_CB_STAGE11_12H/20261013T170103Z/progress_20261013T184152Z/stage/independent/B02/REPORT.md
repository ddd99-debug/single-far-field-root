# B02 whole-extension nonauthor audit

**Whole scoped advice verdict: no substantive mathematical gap found in the
frozen enlarged B02 theorem.** The all-tower argument proves the necessary
order and flatness restrictions; the regular-singular classification and
complete first-successor row prove the stated Q=1 residue exclusion. The
only concrete correction identified is a stale section cross-reference.

Substantive findings were first saved at 2026-10-13 18:12 UTC and expanded
below after the source-identity, order, parity, and residue checks.
Reviewer: the same native Pharos helper `sub39`, execution backend PHAROS.
This is exposed-author NONAUTHOR advice on the enlarged frozen B02 object,
not a duplicate B01 vote, blind reconstruction, native acceptance, or permission
to submit. Stage11 ALLSTOP remains 2026-10-14T05:01:03.796838Z. The present
launch is recorded as 2026-10-13T18:10:41.474752Z in
`control/B02_HELPER_LAUNCH.json`; its 30-minute limit is
18:40:41.474752Z. This helper occupies the sixth authorized actor slot;
no verifier, descendant, or additional actor was started.

## 1. Scope and principal findings

The entire frozen B02 STATEMENT.md, FIRST_FORMULA.md, and PROOF.md Sections
1–10 have now been read. The new all-tower argument does address the main
flatness concern: its smooth triangular load at even degree j depends only
on lower sections, and the forbidden order inequality makes multiplication
by delta the unique lowest Taylor-order term in T_j. Induction therefore
forces every coefficient of every transverse section to be flat, not merely
the first amplitude. The same reasoning covers flat tau with nonflat delta.
This contradicts the accepted full boundary-order statement for any nonzero
actual real projection. It does not assert anything further when both are flat.

The regular-singular reduction is made only after that order inequality is
established. Its two-sided generator contains the essential factor
|b0|^(-1/2), allows alpha_n=0, and yields exact order(delta)=h-1 and the
printed rational parity. Full section germs, rather than point values, are
used for the two-origin elimination.

The printed raw-source divisibility by t^(h-1) is a separate necessary
condition. The proof explicitly keeps all h-1 excess negative powers as
well as the residue; it does not infer smooth solvability from the residue
alone. The full algebra in Sections 2–5 is byte-for-byte unchanged from B01,
as confirmed by an exact section diff. Those sections were also reread in
this turn. One nonmathematical stale cross-reference is visible: Section 5
says Section 6 proves punctured nonvanishing; the relevant proof is now
Section 7.

The verdict covers all three numbered parts of STATEMENT.md under its
complete original-pair hypotheses: the coefficient-one plane with fixed
k,d; both complete sound-soft walls and own connected exteriors; equality
of the complete complex far fields; and the actual exposed orthogonal
curve. At each selected finite-order twist zero it covers exact order,
rational parity, every nonzero real projection's least section germ, the
one-dimensional homogeneous kernels, and two distinct actual origins.
At a flat twist zero it covers only the necessary flatness of delta. At a
finite-order zero with Q=1 it covers both geometric residues and the
conditional exclusion when their pair is nonzero.

It does not show that a general original pair has this geometry or an
applicable nonzero residue pair. The simultaneous-zero residue case,
simultaneously flat tau/delta, other reduced denominators, nonorthogonal
intersections, and the general nested branch remain outside the exclusion.
No nowhere-zero periodic theorem is applied at the selected zero. B01's
optional whole-loop principal-value matching theorem is not a premise of
B02. The developing Q=3 delayed block is expressly excluded by PROOF.md
lines 7–8 and does not occur as a theorem or proof premise in frozen S/P.
FIRST_FORMULA.md lines 53–58 were read as an out-of-scope future-work
pointer; this verdict does not validate that delayed block.

## 2. Frozen identity and actual reading ledger

All four B02 hashes were checked against FROZEN_MANIFEST.json:

| Input | Actual current reading | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| STATEMENT.md | FULL, lines 1–151, all enlarged quantifiers checked | 6519 | `8ee5124632b076c1690c58c71512454c20710bf642c5e2fac905af6f8bfd5287` |
| PROOF.md | FULL, lines 1–724, read in consecutive untruncated ranges | 31966 | `00d02029e1b53bf384af3d85729405e8fc0d762863088a11bd7d4e017673fba6` |
| FIRST_FORMULA.md | FULL, lines 1–58, including its scope boundary | 2504 | `2b06df62bbad356c0370a37703a3e3e62bc80c246211fcf099e7327ac19c70a7` |
| B01_DEPENDENCIES_CONTEXT.md | FULL, lines 1–37, historical context only | 2053 | `a96117be87de759b74843dedda7121068425c5a556a254e04f8ff0a0b6411b43` |

The last item is explicitly the old B01 ledger, read as context; it is not
represented as a newly finalized B02 author's dependency ledger. A fresh
`cmp` also confirms it is exactly B01/input/DEPENDENCIES.md. The source-use
ledger below is this reviewer's ledger, not a substituted author document.

The three accepted carrying statement/proof copies have exactly the hashes
recorded in this helper's completed B01 audit. Their full personal reading
and native-body comparison from that session are reused honestly; a new full
read of these unchanged accepted bodies is not claimed here:

| Accepted source | Prior personal FULL reading, reused | Bytes | Current SHA-256, equal to B01 |
| --- | --- | ---: | --- |
| e134fee5ad2d6fa8 | Lines 1–651 | 31451 | `37687c5d8af32eedf7f6d68806be5f973d319743df2a6aad58b35e290788ea89` |
| 2c98210dc59fde04 | Lines 1–868 | 44664 | `caccc2333e7f40f599199a8b8c8226f7d1b96ebac995a5d142f4d4950926d4a2` |
| 5c672a0e2a039ba2 | Lines 1–874 | 37522 | `5e86eaf49f5aebe3faa89dcf1b836ba8791ecfe5d60c43f7bab76b517932ff1b` |

In this turn, all three copies were also compared by `cmp` against the
complete statement/proof strings in their corresponding cached
`baseline/native/<id>.json`, including the copy header, separators, and
terminal LF. All comparisons passed. This is an exact cached-body binding,
not a new live fact retrieval or new acceptance. The prior B01 report's
completed audit at 17:58:32 UTC is the personal-read record being reused.
No truncated tool output was credited as a complete reading; the B02 proof
was read separately in ranges 1–180, 181–360, 361–545, and 546–724.

The changed/unchanged division is exact:

| Portion | Comparison and current treatment |
| --- | --- |
| B02 proof header and Section 1 | Exact diff inspected; new germ formulation fully read and checked. |
| B02 proof Sections 2–5, lines 67–364 | Byte-for-byte identical to B01 Sections 2–5; exact section diff empty. Also fully reread now. The extracted common block has SHA-256 `142a4784ffb73663967c34809933771e31ad717fd212c5be7798b10b4e1d9619`. |
| Geometric definitions and complete B,R in the statement | Entire statement diff inspected. The inherited ell0-to-B block changes only Jop indentation and the space in `tau^2 xy/2` to `tau^2xy/2`; no term, sign, coefficient, or derivative changes. |
| B02 proof Sections 6–10 | Fully read and independently checked as new/reworked material; no B01 vote substituted for this check. |
| B02 FIRST_FORMULA.md | Fully read as the current summary and future-work boundary. |
| Accepted e134/2c/5c bodies | Unchanged hashes and exact native-cache comparisons; prior complete personal reading reused. |

For the common proof block, the extraction begins at `## 2.` and ends just
before `## 6.`, retaining intervening blank lines. The B01 full proof hash
was freshly confirmed as
`97a510a2e8f4520b9f7a89493d9f3f6d2323d100411dd86918b7becf39125dc9`.
Thus the inherited algebra comparison did not omit changed terms by merely
comparing a final formula or selected denominators.

The mathematical source use remains precisely bounded:

| Source | Carrying use | Boundary |
| --- | --- | --- |
| e134fee5ad2d6fa8 | Equality on E, common exposed one-sided jets, undivided leading transport | Its nowhere-zero loop corollary is not used at a zero. |
| 2c98210dc59fde04 | Full finite boundary order of every nonzero actual constant real projection, and common-jet entrance | Its specialized nowhere-zero application is not substituted for the new germ/tower argument. |
| 5c672a0e2a039ba2 | Swapped-frame conventions and the complete finite-row algebra | Its theorem requiring nowhere-zero twist and its periodic inverse are not applied here. |
| B01 and main advice | Exposed drafts and prior audit context | Neither is an accepted mathematical predecessor. |

No additional external theorem is imported for the new scalar ODE or
finite-jet arguments. C044, source11/12 navigation, B1, N37, source15/16,
the Stage10 higher obstruction, and the developing Q=3 block are not
mathematical premises of this verdict. The transitive source scope already
recorded in B01 remains unchanged; this is not a claim to have reopened the
entire predecessor graph or all external literature.

## 3. Independent all-tower and germ reconstruction

The exposed positive quadrant is an open connected subset of the two own
fluids and meets E; it therefore lies in E. Taking own-fluid derivative
limits gives the common jet on which both actual wall substitutions act.
This uses no equality in a hidden component or Helmholtz continuation into
material. Multiplication by the real smooth unit `(1-xX-yY)^(1/2)` and the
coordinate diffeomorphism preserve whether the full jet vanishes.

If all transverse coefficient germs of a nonzero real projection were
zero, every one of their tangential derivatives at s0 would be zero.
Accepted 2c part 1 forbids this. The set of nonzero section germs is
therefore nonempty and has a finite least degree n. Only finitely many
lower germs need be represented as zero on a common small arc. No common
neighborhood for infinitely many zero germs is assumed. The lowest PDE
and both wall rays give even n>=2 and W_n=A H_n. At this point A could in
principle be flat; the proof does not prematurely exclude that possibility.

For every r, the full gauged operator gives

    Delta_perp W_r = -sum_(a=0)^(r-2) Q_a W_(r-2-a).

Each Q_a has smooth geometric coefficients and finite tangential
derivative order. The polynomial inverse in (6.2) is valid: its X-second
derivative terms telescope against its Y-second derivative terms. It
uses only a fixed finite linear map on normal polynomial coefficients.
Both this inverse and every finite wall substitution preserve flatness.
Odd-degree harmonic coefficients are fixed by the two ray values; an
even degree j has one free coefficient z_j H_j.

The variation caused by that free coefficient in the next odd section is
exactly `-j z_j(a C_(j+1)+e H_(j+1))`. Independently checking its next
compatibility, put sigma=(-1)^(j/2). The lower wall shifts contributed by
this variation and z_j H_j are

    wall1: j b z_j-j(j+1)ae z_j,
    wall2: sigma[j f z_j+j(j+1)ae z_j].

At total degree j+2 the projection uses wall1 plus sigma times wall2.
The ae terms cancel, leaving j(j+2)delta z_j after the endpoint factor.
The C_j component of the PDE source is j(2tau z_j'+tau'z_j); its angular
integral is multiplied by (j+2)/(2(j+1)). Their sum is exactly K_j T_j z_j.
The z_j'' H_j component has zero projection. Hence the complete row is

    K_j T_j z_j + F_j(W_0,...,W_(j-1))=0,

where F_j is a smooth linear differential expression in the lower
sections. This is a decomposition of an actual tower, not an existence
claim for arbitrary lower data. No earlier compatibility was discarded.

If ord(tau)=h and ord(delta)=l<h-1, a nonflat z_j of Taylor order m gives
a nonzero leading term `(j+1)d_l(0)z_m t^(l+m)` in (j+1)delta z_j. Both twist
terms have order at least h+m-1; when m=0 the derivative term has still
higher or equal admissible order, never a lower one. There is no
cancellation at order l+m. Thus T_j z_j flat implies z_j flat. If tau is
flat but delta is nonflat, both twist terms are flat and the same
implication follows from multiplication by a nonzero Taylor series.

Starting with W_0=W_1=0, the j=2 row makes z_2 flat. Its particular and
next odd sections are flat. Induction through every even j makes every
coefficient of every W_r flat at s0. That annihilates the entire actual
boundary jet, contradicting 2c part 1. This proves both the lower order
bound for finite h and the flat-tau implication. It is an all-coefficient
argument; a single leading amplitude's flatness would not suffice.

## 4. Exact order, parity, and both-sided matching

The preceding bound allows smooth division
`tau=t^h b0`, `delta=t^(h-1)d0`. Removing t^(h-1) from the homogeneous
equation gives

    t b0 A'+[h b0/2+t b0'/2+(n+1)d0]A=0.

The divided equation holds at zero by continuity. A smooth function
supported at the single point zero cannot supply a lost solution. With
`c=d0(0)/b0(0)` and `mu=(d0/b0-c)/t`, ordinary Taylor division makes mu
smooth. Solving on each punctured half gives a constant times

    |t|^alpha_n |b0|^(-1/2) exp(-(n+1)M),
    alpha_n=-h/2-(n+1)c.

Negative alpha gives an unbounded nonzero half-solution; nonintegral
nonnegative alpha gives a singular derivative. For alpha a nonnegative
integer, matching its alpha-th derivative forces the left constant to be
(-1)^alpha times the right constant. This includes alpha=0, where it is
just continuity. The full smooth kernel is consequently the single real
span of `t^alpha |b0|^(-1/2)exp(-(n+1)M)`, with no flat or one-sided
nonzero extra solution. The absolute value treats negative b0 without
introducing a complex square root; integer powers of t handle t<0.

If d0(0)=0, alpha=-h/2<0, contradicting the existing nonzero leading germ.
Thus ord(delta)=h-1 exactly. Furthermore

    lambda=(2alpha_n+h)/(n+1)>0.

The denominator n+1 is odd. Reduction cancels only an odd divisor, so Q
is odd and P has h's parity; coprimality gives Q|(n+1). These conclusions
apply to every nonzero real projection. The converse in Section 7 is
correctly limited to a homogeneous scalar germ, not a physical field.

## 5. Complete source, pole bounds, and all negative-power conditions

For Q=1, beta=alpha_(n+2)=alpha_n+P is a nonnegative integer, and in fact
beta>=1 for an actual origin. The quotient of the two generators is

    w=t^-P exp(2M),       w'=2delta w/tau.

The inherited complete raw row retains the unknown z, its entire next
odd response, all k^2/frame/wall terms, and the higher free harmonic:

    T_(n+2)z=f_raw=-Rraw_n[A]/K_(n+2).

The raw differential expression is smooth, with no division by A or tau.
Using A=c_n h_n on the punctured arc gives the exact nonzero prefactor

    (z/h_(n+2))'
      =-c_n n(n+3)/(n+2) * (w/tau)F_n.

Write h_(n+2)=t^beta g with g a smooth nonzero unit. For smooth z the
left side is the derivative of t^-beta times a smooth function. It has
no power below -beta-1 and has zero coefficient of t^-1. On the right,

    f_raw/(tau h_(n+2))=t^(-h-beta) f_raw/(b0 g).

Therefore all h-1 coefficients at powers

    -h-beta, -h-beta+1, ..., -beta-2

must vanish. Multiplication by the unit 1/(b0 g) makes this equivalent
to `f_raw^(r)(0)=0` for `0<=r<h-1`, namely full raw-source divisibility
by t^(h-1). The remaining negative powers -beta-1 through -2 are
permitted derivatives; t^-1 is separately forbidden. No extra negative
power has been forgotten, and residue vanishing alone supplies none of
the h-1 divisibility conditions. For h=1 that list is empty. The theorem
needs only necessity; it does not assert full tower or physical
solvability from these scalar conditions.

Since tau'/tau has pole order at most one, tau''/tau at most two, and
delta/tau exactly one, every term of B and R has pole order at most two.
Multiplication by w/tau gives the stated common upper bound P+h+2.
The auxiliary Vaux can have order h+1; that larger pole is explicitly
retained, and w Vaux is still finite Laurent-smooth. A finite real Taylor
expansion proves both independence of a larger pole bound and zero
residue for derivatives. No complex analyticity or distributional
principal-value differentiation is being used.

The exact inherited identity is

    F_n=(d_1-d_2)+n Lcal+B+2R/[(n+1)(n+3)]+Sder/(n+3).

The identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)Sder=(w Vaux)'

eliminate their residues, not their complete source terms or their
divisibility requirements. It follows that every actual origin obeys

    J_h+2R_h/[(n+1)(n+3)]=0.

The lowest origin n=2 remains included: C_0's projection is 1/3, H_0=0,
and none of the raw or rational formulas divides by n-2. A smooth
particular-coordinate change contributes T_(n+2)chi; it is divisible by
t^(h-1) and changes the divided expression by `(chi/h_(n+2))'`, whose
residue is zero. Homogeneous freedom is retained, while a higher free
H_(n+4) cannot change this compatibility.

As a further coefficient check, the fifth-wall contribution is exactly
the t^(P+h-1) coefficient of `exp(2M)(d_1-d_2)/b0`. Its highest derivative
has coefficient `1/[b0(0)(P+h-1)!]`, nonzero for either sign of b0.
This checks the printed geometric expression; it prescribes no physical
source or deformation.

## 6. Two-origin consumer and B01 normalization

The original plane at infinity makes Re U_1 and Im U_1 independent over
the reals. If two independent projections initially have the same germ
degree n, their leading sections are c_1 h_n and c_2 h_n on a common
small two-sided arc. The nonzero original field
`v_2-(c_2/c_1)v_1` cancels that whole section germ, not merely its value
at zero. All sections through n vanish on that arc. The accepted finite
full boundary order at s0 forces a finite later nonzero section germ,
with degree m>n; its leading amplitude undergoes the same regular-singular
classification. This supplies two actual origins even when either
leading amplitude vanishes at s0.

Applying the residue identity to n and m gives two distinct coefficients
2/[(n+1)(n+3)] and 2/[(m+1)(m+3)]. Subtraction forces R_h=0 and then
J_h=0. No homogeneous approximation to a forced later row is substituted
for this argument. On the two actual walls the leading source section
coefficients remain nA and -(-1)^(n/2)nA, respectively. Smooth real gauge,
actual unit normals, and wall substitutions act triangularly. Both
sources and both phases are those of the one original field, not freely
prescribed densities or additional incidences.

At h=1, comparison with B01 is exact. With its primitive based at zero,

    mu_old=mu+(P/2)b0'/b0,
    M_old=M+(P/2)log(|b0(t)|/|b0(0)|),
    w_old=tau^-P exp(2M_old)=b0(0)^(-P) w.

Thus `(Jloc,Rloc)=b0(0)^(-P)(J_h,R_h)`, also for negative b0 and on
both sides of t=0. For the leading generator the constant ratio is
`b0(0)^alpha_n |b0(0)|^(1/2)`, again nonzero and real. The pole bound
specializes to P+3. This is an actual specialization of B01's signed
normalization, not merely agreement of a zero set after an unspecified
change of weight.

## 7. Concrete correction and disposition

**No substantive proof repair is required for the printed scoped
implication.** The concrete editorial correction is PROOF.md lines
292–293: change “Section 6 proves nonvanishing there” to “Section 7 proves
nonvanishing there.” Section 6 supplies the necessary order bound, and
Section 7 supplies punctured nonvanishing. This stale inherited reference
does not create a logical circularity: the raw formulas divide by neither
A nor tau, and the rational formula is used only after Section 7.

The copied B01 dependency ledger must continue to be labelled historical
context. It is not a finalized B02 author ledger, and this advice does not
silently upgrade it. FIRST_FORMULA's Q=3 paragraph must likewise remain
outside the scoped verdict. Neither point requires changing frozen inputs
for the present advice result.

Only this report was written. No frozen author input, accepted source,
fact graph, or global memory was modified. No fact submission, verifier,
descendant, Goal, model/account action, publication, or mathematical
computation was performed. File reading, hashing, exact diffs, and cached
body comparisons were the non-prose checks. This favorable review creates
no native acceptance and no authority to submit; main retains those
decisions under the unchanged stage control and actor cap.

Audit completed at `2026-10-13T18:21:38Z`, within the launch-bound
30 minutes. The full report was read back, and all four frozen input
hashes were rechecked unchanged at completion.
