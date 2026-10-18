# C147 bounded input/front audit 001

Status: **AUTHOR_RESEARCH**. This is a helper's direct reconstruction, not native independent acceptance, not a formal proof, and not a claim of new middle arrival. Requested role: Astra / ultra; actual backend/model/effort attestation: **UNKNOWN**. C147 clock inherited: T0=2026-10-18T17:54:43.887Z; hard stop=2026-10-19T03:54:43.887Z. No model spawning, native launch, old validation rerun, Goal mutation, or external lookup was performed.

## 1. First rigorous actual calculation: exact ball margins

Use precisely the proposed constants, with the original radius R unchanged:

\[
0<\mu=|w\cdot w|/R^2\le1,\quad
\Lambda=4\sqrt2 e/\mu,\quad
r=R/(8\Lambda),\quad h=R/(16\Lambda^2),\quad
\rho=R/[32\Lambda(\Lambda+1)].
\]

The complete closed slice has strict squared-distance margin

\[
R^2-[(R-h)^2+3r^2]
=\frac{R^2(20\Lambda^2-1)}{256\Lambda^4}>0.
\]

Thus its closure, including all of its tangential edges, lies in the old open ball. The original U and its first normal derivative, and indeed all their derivatives, exist in one genuine open neighborhood of that entire compact slice. There is no free choice of Cauchy data.

For every |z|<rho,

\[
\max(|z_2|,|z_3|)+\Lambda|\Re z_1+h|
< (\Lambda+1)\rho+\Lambda h=3r/4<r,
\qquad |\Im z_1|<\rho<r.
\]

The proposed new ball therefore has at least r/4 cone slack. These two geometric calculations are unconditional and use the stated Hermitian norm.

For Y=Y0+Az with A unitary and first column w/R, the transformed principal matrix is H=conj(A)^T conj(A), which is symmetric and unitary, and H11=conj(w dot w)/R^2. In particular |H11|=mu. After division by H11 the mixed normal/tangential absolute coefficient sum is at most 2 sqrt(2)/mu. The tangent second-order sum with multi-index factorial weights is

\[
2(|H_{22}|+|H_{23}|+|H_{33}|)/\mu\le6/\mu.
\]

This distinguishes the factorial-weighted sum from the unweighted operator coefficients H22, 2H23, H33. The lower-order coefficient is kappa^2/H11; it must remain in the theorem substitution.

**Literature boundary:** neither the six C147 inputs nor the allowed local C146 dependencies found here contain Persson's full statement/proof. Their assertion of its coefficient convention, its precise cone, and independence of the existence domain from kappa is not itself an independently checked theorem. The displayed geometric constants and operator normalization are verified; the Persson-to-cone implication remains conditional until the author reads the exact original theorem/proof. A filename search under continuation_146 found no Persson PDF. No source outside the authorized reading scope was opened.

Once that implication is verified, matching is uncomplicated: the proposed cone and the original ball are convex, hence their nonempty intersection is connected. Cauchy uniqueness near the actual slice and the identity theorem identify the entire functions throughout this intersection. Zero on a new Q component still requires a relative-open overlap with the original zero component.

## 2. Original witnesses recovered without changing them

C145_COMPLETE_PROOF, calculation 003, defines the original compact convex set

\[
F=\{R_c+X+iTe_c:0\le T\le B_c,\ X\cdot e_c=0,
\ |X|\le\min(B_c-T,B_c-T_c)\},
\quad A_1=\{\operatorname{dist}(Y,F)<d_1\}.
\]

Its radius is an existential chosen d1>0 from the full-germ finite-cover construction, additionally smaller than the real base's distance from the material. The inspected source gives no numeric d1. Its original apex is not the later supported endpoint Y*.

Calculation 015 uses the original endpoint ball G=B(Y*,Rg), with an already chosen restriction Rg<B* and positive Re z_n on it. It then chooses lambda0=1-Rg/(4B*) and 0<d<Rg/32. Its contracted pieces lie in A0 union G. These are old choices, not authorization to shrink G or d1 during C147. The inspected sources do not provide a numerical Rg or a complete numeric list of compact-leaf widths. The leaf corollary pays full ambient germs along actual compact leaf paths and expressly does not label other Q roots zero.

For a boundary point of A1 the unique real Euclidean projection C onto convex F gives B(C,d1) subset A1 exactly. Put w=Y0-C=a+ib. The actual ball test is

\[
\mu=\frac{\sqrt{(|a|^2-|b|^2)^2+4(a\cdot b)^2}}{d_1^2}.
\]

Convexity does not exclude mu=0. For example, at a relative-interior C of F, take a real unit t perpendicular to e_c and w=d1(e_c+i t)/sqrt(2). This w is normal to F's containing real three-plane, so C is the projection, but w dot w=0. Thus an arbitrary A1 exit is not automatically usable.

## 3. Actual 017 calculation and a stricter real-ray screen

The original fixed terminal t and branch give, for real tau=B-B*,

\[
d=Y(B)-Y_*=(\Delta x,i\tau t_2,i\tau t_3),\quad
|d|^2=|\Delta x|^2+\tau^2,\quad d^2=(\Delta x)^2-\tau^2.
\]

The preserved G exit must satisfy |Delta x|^2+tau^2=Rg^2; it is this actual point, not an arbitrarily smaller sphere, where d^2 must be tested. The draft's derivative computation is correct: with m2=alpha^2 t2^2+beta^2 t3^2 and c4=t2^4+t3^4,

\[
\Re x'(B_*)=((12m_2+2)B_*-4c_4B_*^3)/P_x(Y_*),
\quad -1<\Re x'(B_*)<1.
\]

The two positive expansions in MATH_NOTE establish this inequality, hence x'(B*) is neither +1 nor -1. It proves a positive limiting radial noncharacteristic ratio near the center, but not at the unchanged Rg boundary.

There is a useful further exact screen. For the real post-contact ray B>B*, the candidate Delta x=+(B-B*) would force x=r+B. However the original calculation 009 gives

\[
H(B)=\Re P(r+B,\alpha+iBt_2,\beta+iBt_3)
=P(A)+(4r^3+2r)B+6(r^2-m_2)B^2+4rB^3+(1+c_4)B^4.
\]

Here H(B*)=0 and H'(B)>0 for B>0. Therefore H(B)>0 for B>B*, so the plus candidate is impossible there, on every algebraic root. Only Delta x=-(B-B*) remains. Its substitution polynomial is quartic with leading coefficient 1+c4 and has B* as a simple root; consequently there are at most **three** additional algebraic candidates on that real ray. This refinement says nothing about complex detours and still does not certify the particular original G exit.

## 4. Precise first substantive geometric arrow

The first substantive PDE task is to produce one specified same-Q target patch outside the complete original zero atlas, using a genuinely paid full-sided input front. For a first G or A1 step this entails: retain the original witnesses; locate the actual exit on the selected original algebraic branch or an explicit same-Q detour; compute its nonzero radial symbol with an actual margin; apply the completely checked cone theorem to its full slice; and show that a resulting relative-open Q patch is outside every applicable original zero-labeled chart. Exiting T or even G alone is not sufficient.

The subsequent finite-family obligation is independent: show a finite succession of paid full inputs reaches a preselected middle target, with symbol bounds, positive widths, edge coverage, complete ambient matching, and the same Q component at each link. Neither a finite exceptional set for the quartic projection nor chi=grad P dot grad P pays this obligation.

The exact local failures already visible are:

- The smooth T front has characteristic symbol -r_T, hence zero on its boundary.
- At a regular A0 one-source contact, the conormal is (1+i ell)(Y-A), hence null. The inspected SOURCE_FRONTIER further gives m(Y(B*+h))<0 and two stable rank-two source incidences for small h>0. Those points lie strictly inside the incidence cloud, while still inside G; they are not new regular A0 frontier points with the required integral half-side.
- The original ball or A1 inner ball can have null exits; Q noncharacteristicity does not change this.
- Keeping mu uniformly positive does not keep the radii positive. If one consumes only each newly supplied ball, its radius is multiplied by at most a=1/[32 Lambda_min(Lambda_min+1)]<1. The total subsequent center displacement is bounded by aR/(1-a). A larger already proved union may improve this, but that requires additional geometry.
- The explicit test V_sigma=2z1 exp(sigma i kappa z3)/(z1^2+z2^2) has Q0={z1=0}, full zero germs for z2 nonzero, and divergent normal trace 2 exp(sigma i kappa z3)/z2^2. On the real path (0,t,0), usable balls have radius at most |t|/sqrt(2). Even radial exits with mu=1 can converge to the characteristic pole with vanishing radii. This is a mechanism counterexample, not an original CB obstacle pair.

No first new middle point, finite middle bridge, actual arrival correction bound, T_QN closure, general-CB closure, or new original-pair exclusion is established by this audit. The six-input Cauchy-cycle candidate remains a separate unaccepted author construction; its unit class and finite Lie-type gain cannot replace the above finite front certificate.

## 5. Exact local read ledger

The six current inputs read were:

- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/c147_bootstrap_20261018T175443Z/inputs/TASK.md`
- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/c147_bootstrap_20261018T175443Z/inputs/MATH_NOTE.md`
- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/c147_bootstrap_20261018T175443Z/inputs/CAUCHY_CYCLE_CANDIDATE.md`
- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/c147_bootstrap_20261018T175443Z/inputs/DESIGN_REVIEW.md`
- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/c147_bootstrap_20261018T175443Z/inputs/SOURCES.md`
- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/c147_bootstrap_20261018T175443Z/inputs/SOURCE_BINDINGS.json`

Needed C146 dependencies inspected (full 017 and SOURCE_FRONTIER; targeted original-domain/009/011/015 portions and searches in the two proof files):

- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_146/activations/20261018T142126Z/inputs/prior/C145_COMPLETE_PROOF.md`
- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_146/activations/20261018T142126Z/inputs/prior/C145_PROOF_003.md`
- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_146/activations/20261018T142126Z/inputs/prior/C145_017.md`
- `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_146/activations/20261018T142126Z/native/generation/results/c146/SOURCE_FRONTIER.md`

Other continuation_146 paths were listed only by a bounded filename search for the relevant dependency names and a local Persson PDF; their contents were not read. No web-design review statement was promoted to accepted mathematics.
