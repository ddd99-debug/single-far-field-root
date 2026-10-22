# Independent entire-proof audit of the large-weight consumer

Auditor/adopter: max3, 2026-10-21 UTC.
Evidence level: complete author reconstruction and adoption, UNVERIFIED.
No fact_submit is authorized or made. Route worth continuing: **yes**.

The subject is the entire max4 implication GM0cc1cc3d236bc0af,
not just its geometry or its final comparison. I read all 949 source
lines and independently checked its complete chain. I found no
substantive mathematical defect in C1--C2 => the stated all-angle,
all-large-weight conclusion. The complete adopted statement/proof is
drafts/W_large_weight_independently_adopted.md. C1--C2 remain explicit.
This audit is evidence, not a predecessor fact.

## 1. Exact source, reading scope, and independent method

The full_manuscript field of the retrieved GM source has 43010
characters and 949 newline-terminated lines. Its exact local frozen
copy is drafts/W_large_weight_frozen_max4.md, SHA256

    717a4878ba9c25138b367ec5afed80d1ba7dace3f7b54e84cdb7c979468c275a.

The supplied max4 report worker_report/max4/20261021T194550Z.md was
read in full, with SHA256

    a4fb443dd5462a5762550b4559524a7dbf4298b215a24b8277e1a3050fab6e32.

The frozen global source remains my earlier
drafts/W_global_actual_source_residual.md, 1087 lines, SHA256

    5ff0e532eed83a569edffaafdeafca1c8d7b9627be925535c6b73e84cea7bbf5.

Its exact consumer interfaces were reread at lines 1--265,
574--837 and 897--1005, including all (5)--(8), (43)--(53), (57),
(63)--(65). This is not a second global-construction audit.
The shared complete-global audit was read at sections 1, 3, 7 and 8
for its exact source and profile scope. Its frozen 652-line hash is

    f7bad9b026791e695c90bfeebbda8fc1b1a402f284f046836879256a54def6b7.

The three advice notes were read completely; any truncated combined
display was supplemented by targeted reads of the missing portions:

| Advice | Lines | SHA256 |
| --- | --- | --- |
| effective_action_geometry_screen.md | 301 | db3557a299655ab1bbb0154a55dfe0a40cd20ebdffef559c899fff9961d659e3 |
| effective_action_complete_geometry_audit.md | 427 | 2fcd0b082ffa566d2001dc2b8d2d4cdfdaf61d91e94e69a9873a12459b0fc517 |
| finite_shadow_phase_feasibility.md | 320 | da5fd637d293134a774ccba9a107e2b778fb2296fe8b0e6298b04220b4ec5ca7 |

I independently derived the circle comparison, the quantitative margin,
the compactified finite-menu argument, the normalized mode transport,
the actual weighted Gram estimate and the full signed comparison.
The advice was used to identify stress points, never as mathematical
truth. The detailed checks below are the independent content.

I used query-memory and direct-proving. TASK was read at the start and
again after the draft; fixed PROBLEM/current GUIDANCE and my own local
notes/events were read. Indexed fact/GM searches preceded proof work.
No new external theorem, numerical check, symbolic computation or
additional actor was needed.

## 2. Quantifiers and physical scaling

The target is one implication on any once-selected 459d sequence, at
epsilon=1/1000 and any fixed 0<delta<=epsilon/40000. The upper endpoint
delta=epsilon/40000 is included throughout the estimates below. It is
inside 459d's open admissible range.

All physical problems keep k,d and the coefficient-one plane fixed.
With x=LY and K=kL,

    partial_(nu_Y) U(LY)=L q(LY),  K^(-1)L q=q/k=w,
    ds_x=L ds_Y, exp(2tau a.x)=exp(2sigma a.Y), sigma=tau L.

Thus P=k^2 L Pi exactly and sigma=tN means tau=tN/L. No amplitude,
measure or frequency factor is missing. Counterclockwise rotation
acts by R_phi n(theta+phi)=n(theta), so the common laboratory normal
and the actual support formulas are exact, including their signs.
The tangency *angles* remain pi/2 and 3pi/2 for every selected K.

The theorem removes a finite prefix of this already fixed sequence.
It neither asserts every real physical size nor chooses a new root
after a,t. The lower constant may be extremely small and the threshold
extremely large. Neither affects the stated quantifier.

## 3. Full circle envelope and the outer f'' term

For a=cos(alpha)d+sin(alpha)e with 0<=alpha<=pi/2, the complete circle
shadow projects as r sin(u+alpha). The lower half-shadow has the same
shorter action as its upper reflection and a no larger projection.
The maximum over illumination is r sin alpha. Hence the complete
envelope is precisely the maximum over 0<=u<=pi/2 in source (5);
it already includes illumination at u=0.

The derivative tr cos(u+alpha)-lambda r^(1/3) is nonincreasing,
since u+alpha belongs to [0,pi]. This proves both the tangent maximum
and the active maximum u=v_r-alpha, without assuming differentiability
of an unspecified maximizer. For a.d<=0 the illuminated support point
attains tr, the upper bound on the whole circle.

For the actual reference outer shape H_+=R+epsilon f on this half,
f>=0, f'>=0 and f'(0)=0 follow from its displayed trigonometric
polynomial. Crucially rho_+=R+epsilon(f+f'') is positive but
f+f'' need not be positive. Concavity alone gives

    rho_+^(1/3)<=R^(1/3)+epsilon(f+f'')/(3R^(2/3)).

Integrating retains f'(u), so the coefficient of f' in the outer-minus-
circle test action is 1-1/3=2/3. This independently checks the
essential sign in source (8). The remaining adverse integral is at
most u f(u), and u cos v<=v cos v<=sin v. It cannot consume the
positive f sin v term. Thus the outer test value is >=F_R.

The reference outer radius is symmetric about u=pi/2, so the upper
path is the shorter path on the upper half-shadow. There is no
reflection assumption on the asymmetric inner body. Equality of the
two outer actions at the nose is dealt with later by moving the arc,
rather than by discarding one physical carrier there.

## 4. Quantitative circle margin and both complete inner paths

At an active circle optimum the envelope derivative is

    partial_r F_r=t[sin v_r-(v_r-alpha)cos v_r/3]
                    >=(2/3)t sin v_r.

At a tangent optimum alpha>=v_r and the derivative is t sin alpha.
The explicit maximum is continuous and piecewise C1, allowing the
radius integral through the switch. Set r_*=max(1,(lambda/t)^(3/2)).
For t>=T_g, r_*<=r_b<R and lambda/t<=r_*^(2/3). Therefore

    sin v_r>=sqrt(1-(r_*/r)^(4/3))
             >=(2/sqrt(3))R^(-7/6)sqrt(r-r_*).

Integrating gives the exact constant 8R^(-7/6)/(9sqrt(3)).
The rational comparison in the proof gives c_0>1/2, so the gain is
at least c_0 t(epsilon/3)^(3/2). Backward directions have epsilon t.

For the inner body I recomputed

    p+p''=5sin(2theta)-28sin(4theta)-63sin(6theta),
    ||p||<=16/3, ||p'||<=108/5, ||p+p''||<=96.

Consequently |X_--n|<(27delta) and rho_->=99/100.
The cube-root derivative is <11/32 on that interval, giving
|rho_-^(1/3)-1|<=33delta. The two path lengths l_1=u,l_2=pi-u
EACH satisfy the same multiplicative bounds. Taking both minima yields

    |min S_(-,g)-min l_g|<=33delta min(u,pi-u)<=33pi delta/2.

A long path of length almost pi was not replaced by pi/2. This is why
the entire inner envelope costs <(27+52lambda/t)delta t<80delta t.

The fixed epsilon is essential. At its allowed largest delta,

    80delta<=epsilon/500<epsilon^(3/2)/12,
    c_0(epsilon/3)^(3/2)>epsilon^(3/2)/(6sqrt(3)).

The difference exceeds epsilon^(3/2)/84, leaving
m_0=epsilon^(3/2)/100. I checked the elementary sufficient inequalities:
sqrt(epsilon)>1/40, sqrt(3)<7/4, and R^(7/6)<R^2<101/100.
There is no hidden claim uniform as epsilon tends to zero at a fixed
delta/epsilon ratio.

## 5. The entire closed negative outer half-wall

On a.n<=0 the projection a.X_+ has its only interior stationary point
at n=-a. It is a minimum, since its second theta derivative there is
rho_+>0. Hence the maximum occurs at the two zero-normal endpoints.
Their positions are H_+'T because a.n=0. With s=|a.e| and c=a.d,
the absolute value of the derivative of h there is

    s^3 |c| [89/6-(243/20)s^2].

Thus the negative outer projection is <=(89/6)epsilon s<=s.
Subtracting Gamma>=0 only lowers it. The complete bad outer action
is <=t s<=F_1, regardless of which of these points are illuminated.
The formulas remain valid at s=0 and c=0 without division by either.

The good test point also has a.n>=mu_0>0 with
mu_0=sqrt(1-(r_b/R)^(4/3)). This covers both active and tangent maxima.
At a.d=0 the illuminated support point has normal a and action zero;
although it is a glancing point, the next step moves its arc by a
controlled amount. No direction is removed.

## 6. Compactification and finite menu, including q=0 and the actual tie

The parameter q_c=lambda/t ranges over (0,r_b^(2/3)]. Adding q_c=0
is legitimate for the normalized action a.X-q_c S, not for the
unbounded exponential itself. At q_c=0 the support point gives the
strict positional advantage epsilon-80delta>m_0. The same positive
normal margin holds. Thus the full parameter set is compact.

Both minimum actions are globally Lipschitz in theta, including their
ties and tangencies. Fix one h less than pi/64, mu_0/20 and
m_0/(20L_geom). Moving a test point at most 4h and using a radius-h
arc changes its normalized action by <m_0/4 and its normal by
<mu_0/4. It places the whole arc >=3h from both tangencies and
the reference tie. This remains valid when a test point is exactly
one of the forbidden points. Circular arcs crossing theta=0 can be
unwrapped, so they create no coordinate seam issue.

The bad maximum b(a,q_c) is continuous even though its negative
outer set moves with a: rotate a fixed closed normal half-circle to
parametrize that set locally in a. Fixed-arc infima are continuous.
The strict pointwise margin therefore gives open parameter
neighborhoods, and compactness yields finitely many fixed arcs.
No global continuous selection of maximizers or arc labels is needed.

For reference shadow arcs D=S_1-S_2 has D'=2rho_+^(1/3)>0,
D(pi)=0. Distance >=3h yields |D|>=6h rho_lo^(1/3).
The native finite-jet convergence gives O(E_K) for EACH entire
actual path integral. The minimum is 1-Lipschitz in its two inputs.
Thus the normalized action and the complete bad maximum change
by at most C E_K, uniformly even at q_c=0.

Since the normal sets are exactly the same, a single threshold with
2CE_K<=m_0/4 leaves the desired margin c_g=m_0/4.
The actual D_K remains strictly increasing and differs from D by
O(E_K); its zero is pi+O(E_K). Increasing that same threshold gives
the actual short label and gap
Gamma_long-Gamma_short>=3lambda h rho_lo^(1/3)>0
on every shadow arc. Fixed arc lengths remain bounded below.

All perturbations were compared AFTER division by t. The proof never
asserts exp(O(tNE_K))=1+o(1). In particular t growing faster than
any power of K causes no new requirement on K. The optical phases
use Y_K exactly; their O(KE_K) variation is never approximated away.

## 7. Exact periodic comparison, residual order, and source normalization

The theorem explicitly assumes the full residual of e=U_c-V_app.
It retains the complete actual Hankel source, the same incident cutoff
in both fields, zero Dirichlet error at both normal ends, and periodic
H2 membership. Those are precisely the hypotheses needed for 209(R).
All forcing frequencies are allowed. The phase lower bound is not
inferred from a formal global carrier or from a bulk L2 field error.

With A_0=1 and M=Gamma_*+1, the accepted inverse gives

    ||e^(N Gamma)(w-w_app)||_2
       <=C K^(Gamma_*-2/3-M)/log K
        =C K^(-5/3)/log K.

The sign of R_K does not affect this norm. Restriction to one arc
has norm at most the complete norm and introduces no trace loss.
No derivative of the actual error is used.

For C2 I checked the normalized Airy projection independently.
The identity (x Ai(x)^2-Ai'(x)^2)'=Ai(x)^2 gives
||Ai(cy-a_1)||_2^2=D_A^2/c; the zero is simple by ODE uniqueness.
Thus psi=sqrt(c)Ai(cy-a_1)/D_A is real with norm one and
<psi,partial_u psi>=0. Zero boundary values and normal decay in
C2 justify integrating the second coefficient equation against psi.
It gives b_0'=0, with b_0=1/(D_A sqrt(c(g))) from the exact launch.

The resulting wall coefficient is EXACTLY

    B_(0,g)(u)=omega^(-1)c(u)^(3/2)/(D_A sqrt(c(g))).

It is not merely known to be nonzero. The varying factor c(u)^(3/2)
and the constant normalized coefficient b_0 must not be confused.
All needed C1 bounds on B_0 follow from positive curvature and its
first derivative, already uniformly controlled by the fixed family.

I also checked the first two exact operator orders. With h=N^(-1),
y=r/h^2 and carrier exp(iK[d.X(g)+u]-z h^(-1)int E),
z=-i omega/2, multiplication by h^4 gives
T_0=-omega(H-E) and T_1=-2i partial_u.
The radial term uses -omega^(-2)=omega; the metric expansion gives
-2omega kappa y, and the detuning gives +omega E.
Other terms start at h^2. The second equation in C2 therefore has
the stated positive right side 2i partial_u a_0.
Finally partial_r=N^2 partial_y, so
K^(-1)partial_r=N^(-1)partial_y. This verifies the N^(-1)
physical wall scale explicitly.

## 8. Both original phases, long branch, and the actual Gram

The carrier separates exactly as
e^(-N Gamma_g)e^(i vartheta_g), where

    vartheta_g=K[d.X_g(0)+u_g]+mu N S_g,
    vartheta_g'=varsigma_g[K+mu N kappa^(2/3)],
    |vartheta_g'|>=K, |vartheta_g''|<=CN.

Both launch constants d.X_g(0) stay in the phases. Reversing path
orientation only changes varsigma_g; it never conjugates the physical
field or changes the omega^(-1) normal conversion.

On a short branch Gamma_g/A_sh<=1/2, hence beta_g=1 exactly.
The finitely many j>=1 profiles contribute O(N^(-2)) in the same
weighted L2 norm. The whole long branch contributes
O(N^(-1)exp(-Delta_g N)), including any retained cutoff and all
higher coefficients. Terminal and return defects belong to C1.
Combining these with the actual error leaves
z=e^(N Gamma)w=z_0+r, ||r||_2=O(N^(-2)), ||z_0||_2=O(N^(-1)).

The two real components have Gram eigenvalue (T-|chi|)/2, with
T=int|z|^2 and chi=int z^2. The leading trace is >=cN^(-2).
One integration by parts in the ORIGINAL leading phase, including
both arc endpoints, gives |chi(z_0)|<=C N^(-2)/K.
For either invariant the perturbation is bounded by

    2||z_0||_2||r||_2+||r||_2^2=O(N^(-3))=o(N^(-2)).

Thus the actual Gram is >=cK^(-2/3)I_2. This works for every real
phase vector, including ones depending on K.

The long-short chi cross phase cannot be removed by oscillation:
u_1+u_2 and S_1+S_2 are constant on the common shadow arc, so
vartheta_1+vartheta_2 is constant there. Absolute attenuation by the
fixed actual action gap pays this term. The same L2 stability
inequality pays its effects on both trace and chi. This is the
specific reason the finite menu avoids the action tie.

## 9. Illuminated stationary point and unbounded pressure weights

On each fixed illuminated arc, native4a proof 2.1 gives the actual
original-plane expansion w=b exp(iKf)+O(K^(-1)),
b=2i d.nu, f=d.X, with |b| bounded below. This is a compact
illuminated estimate; no fixed-shadow remainder is exponentiated.

It would be false to assume f' never vanishes on a rear arc. In
arclength, X''=-kappa nu and d.nu<0, so
f''=-kappa d.nu>=c_f>0. Set eta=K^(-1/2).
The region |f'|<=eta has length <=2eta/c_f. Off it there are at
most two intervals, and integration by parts costs O(1/(K eta)).
The f''/(f')^2 term has integral O(1/eta) by substitution f'(s).
Hence chi=O(K^(-1/2)), while the trace stays >=c>0.
The O(K^(-1)) actual error is smaller in both invariants, giving
an actual illuminated Gram >=cI_2, hence >=cK^(-2/3)I_2.

These oscillatory estimates have NO pressure weight in their
integrands. The later exponential factor is bounded below on a
positive matrix integral by its infimum on the good arc. Therefore
a pressure weight with t much larger than K does not concentrate
a phase test that the proof has silently treated as unweighted.
The conservative infimum remains useful because it already exceeds
the complete bad-wall maximum by c_g t.

## 10. Complete signed subtraction and the one threshold

For any real unit phase vector v, (v.W)^2<=|w|^2. Drop the
nonnegative outer contributions outside the good arc; bound all
negative outer contributions by their unsigned current integral.
For the subtracted inner wall use its ENTIRE unsigned current,
including the portions whose signs would actually help. This gives

    DeltaPi >= [mu_g c_J K^(-2/3)e^(2N A)
                          -C K^P e^(2N B_K)] I_2.

This does not subtract two separate lower bounds. The exponent B_K
has exactly the complete inner and closed negative outer domain
in the statement. Its common weight is the actual minimum Gamma.

The ratio is bounded by
C K^(P+2/3)exp(-2c_g T_g K^(1/3)).
Its logarithm is a fixed constant plus (P+2/3)log K minus a
positive multiple of K^(1/3), which tends to negative infinity.
One threshold makes the ratio <=1/2 for ALL real K above it.
Taking its maximum with the fixed finite source/menu thresholds
therefore works for every selected later K, every a, and all t>=T_g.
Using A>=B_K+c_g t and the exact physical scaling gives the full
claimed numerical exponent and c_g=epsilon^(3/2)/400 unchanged.

## 11. Exact accepted/deferred source ledger

Freshly fetched accepted inputs used in the proof are 459d, 209,
4a and 2c70, with complete ids and consumer scopes in manuscript
section 8. In particular:

- 209 supplies the precise arbitrary-residual periodic domain and
  the error exponent, not a lower theorem.
- 2c70 supplies global candidate LP through D1/D2/(i)/D4, including
  higher finite launches and normal moments. Its local-only final
  scope excludes C1--C2; its ID_J is not used to extend a local
  expansion to a fixed shadow arc.
- Global (8) alone is not the source contract. Its (43)--(53),
  (57), (64)--(65) and explicit finite profile bounds are necessary
  to match C2. This entire mapping was checked directly.
- The global seam, normal complement and periodic residual proof
  belong to max's independent adoption. At final readback its complete
  GMf2a476d2c35b8b1b was retrieved with status unverified and
  fact_id=null. The helper's favorable audit is not an accepted fact.
- The original source and both real phases are the same on both
  sides of every comparison.

Freshly fetched accepted e046, 842 and 243 are used only for the
future finite-overlap roadmap. During final binding, the complete
low-Airy theorem was accepted as fact_id c5ae9d82b36c6128 from
source44e. Its complete native statement was freshly fetched and
checked against the same data, sequence, actual currents, all-angle
quantifiers and interval S_L<=sigma<=t_L N. The roadmap is updated
to use that accepted fact; no low-Airy premise remains unpaid.
Native a857 was also read to distinguish its narrower earlier
cone/exponent-loss scope; it is not a substitute for 44e.
Native16c and a broad-search hit d485 were read for scope and are
not dependencies of this consumer.

Direct external_refs=[] for the new adoption. No searched external
result is used. Published GO/Fock sources remain inside accepted
4a's own ledger, and the remaining analysis is explicit in the proof.
No claim of re-reading those papers in this round is made.
No new standing glossary notation is introduced.

## 12. Finite-overlap check and evidence boundary

Let S_L,t_L be the constants of accepted complete low-Airy c5ae;
let t_lo,T_hi be those of accepted243. Choose
t_a=min(t_L/2,t_lo/2), t_b=(t_lo+t_p)/2. This one compact
[t_a,t_b] lies inside (0,t_p), reaches below t_L and above t_lo.
Use e046 once at 2S_L and 842 once at [t_a,t_b].
A final fixed threshold t_a N>=2S_L makes the five intervals
in manuscript section 9 cover every sigma>0 with positive overlap.

Thus there is no missing continuum of compact-interval thresholds.
The large-weight range overlaps 243 on [T_g,T_hi] in t, and
the small-weight/low-Airy overlap is [S_L,2S_L] in sigma.
Each source theorem already covers all a, so no angular diagonal
argument or new cone choice is hidden in the synthesis.

At final binding, the unaccepted mathematical premises are explicit:
the whole global construction supplying C1--C2 and the present whole
conditional consumer itself. The low-Airy premise was discharged
only after fetching and matching its newly accepted full statement.
The roadmap has no independent verification status and is not a
request to split these overlaps into routine submitted lemmas.
No equality of full far fields or original uniqueness follows.

## 13. Exact version-diff classification and recommendation

The full unified diff is
drafts/W_large_weight_adoption_changes.diff.
The frozen source is kept byte-for-byte. The adopted mathematical
proof is complete, with these changes:

| Change | Classification |
| --- | --- |
| New adoption header/status and exact source binding | Provenance only |
| Explicit full 459d id at the finite-jet invocation | Citation clarity |
| Launch notation c_g changed to c(g), distinct from geometric c_g | Local symbol disambiguation; same equations and hypothesis |
| lambda/t<=r_*^(2/3) at r_*=1 made explicit | Endpoint explanation of the existing radius bound |
| Circular arcs crossing angle zero are unwrapped | Coordinate explanation, no restriction of arcs |
| Complex inner-product convention and physical N^(-1) wall scaling spelled out | Normalization explanation |
| N K^(-2)<=K^(-1) stated and unbounded-pressure/Gram separation explained | Existing estimate and uniformity explanation |
| Source/accepted/reference ledger rewritten at current verified scope, including fresh low-Airy fact c5ae | Status and clause mapping |
| Whole finite-overlap consumer added | Explicit conditional roadmap, not a new fact |
| Line wrapping | Editorial |

No claimed range is narrowed, no K is chosen after a,t, no source
condition is removed or added, and no phase is reselected.
The original constant c_g and the full complete-wall B_K are retained.
There is no substantive repair to report.

Worth continuing: **yes**. The source contract has exactly sufficient
norm and finite-profile content for this consumer. The next required
work is proper acceptance of the full global source theorem and the
whole large-weight consumer, following the separately serialized
verification schedule. The separate low-Airy gate has now completed.
This worker invokes no gate, launches no actor, and does not duplicate
those assignments.

The report preserves R009/R017's original-source, fixed-root,
complete-wall and two-real-phase discipline. The finite common
configuration and strict margin before error absorption, together
with C1's whole feedback comparison, implement the relevant
C093--C095 methodological input without importing a 3D theorem.
Original R001--R017 materials remain untouched and are not
re-proved wholesale.

The bounded assignment is complete at author level only. The original
fixed-single-plane-wave, arbitrary smooth connected planar uniqueness
problem remains open.
