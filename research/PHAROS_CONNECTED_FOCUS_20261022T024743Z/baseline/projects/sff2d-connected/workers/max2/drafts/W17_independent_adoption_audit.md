# Independent whole-theorem adoption audit: W17 all-angle subcritical pressure

Worker max2. Project sff2d-connected. Date 2026-10-21 UTC.
Status: complete worker-owned preparation, UNVERIFIED.
Route worth continuing: yes.

This is an independent mathematical read of the entire candidate, including
the accepted source interfaces it uses. It is not a native verifier verdict.
The prior sub4 advisory audit was read; this is not a blind review.
The original author remains max. The present task is adoption of that whole
argument, not an independent construction or an additional pressure interval.
No mathematical edit or restriction has been made.

## 1. Source and version binding

The source is GM ff7cc0e47ccb8949, author max, timestamp
2026-10-21T18:01:11.643538+00:00, kind proof_attempt, status unverified,
fact_id null. It was fetched through gm_get in this round.

The full 857-line source manuscript was read in consecutive portions
1-230, 231-440, 441-660 and 661-857. Its SHA256 is
4b7290a52cb55e7d5f3bbc93892562346a26f3b9645cbc4cf2bd1bf651ea1620.
The JSON payload SHA256 is
3c286d58c4544f422b6bf3ed43a2f814890f69766bedbebd8fa6814ce4b90951.
The complete 1016-line report SHA256 is
f669fce50dff077689d07b51202847229fa461594445165628fa29d90eb18f2b.

Exact string/object checks passed:
- GM evidence parsed as JSON equals the entire source payload object.
- GM evidence plus one terminal LF equals the payload file.
- complete_manuscript equals the entire manuscript file.
- statement equals manuscript section 1, lines 9-95.
- proof equals sections 2-11, lines 96-857.
- Report text from its reproduced manuscript heading equals the complete
  manuscript plus one terminal LF.

The report's distinct first 158 lines were read separately in full.
Its remaining mathematical text is covered by the exact binding to the
entire read manuscript; this repetition is not a second mathematical input.

The task calls the shared independent audit 203 lines. The actual file read
has 207 lines, including its final 18:17:55 source-recheck paragraph and
closing no-repair sentence. Its entire content was read in portions,
including lines 196-207 after noticing the count. SHA256:
876f2f943c5f61a845e72affc0f967742a201ff4498b1dc337bd057e261eed96.
This four-line bookkeeping difference changes no mathematical scope.

Early batched displays were truncated. No complete-reading claim relies on
those displays: the affected source/audit/history portions were displayed
again without truncation. The source objects used for the exact comparisons
were retrieved without truncation.

## 2. Exact statement retained

Fix k>0, the unit incident direction d, epsilon=1/1000, and one
0<delta<=epsilon/40000. Define the same two reference support functions
specified in the statement and choose once an entire actual balanced
sequence from fact_id 459d8bd60c5aab79. No later choice modifies its roots,
geometries, similarities, or coefficient-one incident phases.

For every fixed I=[t_0,T] compactly contained in (0,t_c(1+epsilon)),
the retained conclusion gives one c_I>0 and one finite K_I such that

    DeltaP(tN/L,a) >= c_I k^2 L N^(-4) I_2,
    N=K^(1/3), L=K/k,
    t in I, a in S^1, every selected K>=K_I.

Both total fields solve their complete exterior Dirichlet problems.
The matrix uses the complete physical current q=partial_nu U,
positive physical arclength, the material-to-fluid normal and the signed
factor a.nu. It is a real two-phase matrix inequality.

All-direction uniformity includes directions depending on K. Dependence
of constants on the fixed delta, geometry, sequence bound and I is allowed.
No uniformity as delta tends to zero is claimed. A singleton I is enlarged
within the same open subcritical range before applying the proof.

## 3. Accepted inputs and actual reading

All five full native statements were retrieved and read this round.

| Native fact | Exact content consumed |
| --- | --- |
| 459d8bd60c5aab79 | The once-selected exact physical balance sequence, strict nesting, finite geometric jets O(E), actual tangency heights O(E^3)/O(E^2), radius and transverse gaps, original-phase unsigned local Gram uniform over t and a. |
| 4a6b18fc73ef4082 | Full-current finite fixed-order expansion, logarithmic coordinate/coefficient control, differentiable Airy envelopes, exact two profile integrals, global algebraic GO bound, and both-path action geometry. |
| afc7bf50e4a69c17 | Strict signed scalar radius margin and its actual consumer for every fixed finite Z when the exact tightness condition holds. |
| 16c7be934476f547 | Complete fixed-eta action-weighted current upper bound with exponent 7/3 and the exact same-sequence compact-subcritical, fixed-Z tightness conclusion. |
| 51d952a7eaff5c6e | Complete unweighted current norm, fixed illuminated-margin GO with original phase, and uniformity over a finite reference list under compact similarities. |

For techniques not separately displayed in the statements, read the actual
native proof of 4a, lines 1-421 and 634-750: sections 2.1-2.4, 3-4 and 8-9.
This includes the complete coefficient matching and source-normalization
discussion, not only the final asymptotic formula.
Read 51d proof lines 1-142 and 335-411, sections 1 and 5-6.
Only its physical-current part and similarity transformation are needed;
its analytic continuation/cap machinery is not imported into W17.

The verified dependency lists actually returned are:

    459d -> f6548348a72fbee7
    4a -> 459d, 0cd40f0fda527b7d
    afc -> 4a
    16c7 -> 0cd40f0fda527b7d, 51d, 459d, 4a
    51d -> empty

The complete energy proof of 16c7 and the scalar certificate of afc were
not re-proved. The transitive small-rate fact 0cd is not used to claim a
sharp rate. No new assumption comes from an advisory audit or another
unverified manuscript. In particular e0460bad3d8c889a, the current endpoint
candidate, a local bulk construction and any outer-pole candidate are
not premises.

## 4. Physical normalization and complete geometry

For u(y)=U(Ly), K^(-1)partial_nu_y u=q/k=w. Physical arclength is
L ds_Y, so Pi=P/(k^2 L) exactly. Both factors in the quadratic current
and the single arclength factor are accounted for. V=e^(-iKd.Y)w is only
an algebraic representation; the actual multiplier is restored in every
complex-square integral.

The normal-angle convention is internally consistent: n'=T, T'=-n,
Y'=rho T. In the lower chart theta=-pi/2-u/N, reversing the coordinate
still gives positive ds_Y. In both charts,

    partial_u(d.Y)=rho cos(u/N)/N,
    partial_u(e.Y)=-h rho sin(u/N)/N.

Thus the signs in (25) are correct.

The reference support bound h>=1 follows since
89/24-(81/40)x>0 for 0<=x<=1. The elementary coefficient sum gives
|p|<=16/3. The O(E) actual jets then give (15) uniformly.
The two-sided inequality (16) follows from integrating rho sin(v) over
the shorter normal-angle arc; it holds over the entire wall, not just
near a support point. In particular every negative signed outer point
has a support-height deficit at least rho_*.

The actual tangencies have normals +e and -e, hence are the exact
global extrema of e.Y on each strictly convex wall. This proves (18)
over the complete boundary. The large endpoint exponentials retain
the actual heights, including their O(E) transverse changes.

## 5. Whole-shadow and illuminated-tail estimates

Each curvature action bounds its path arclength below by
lambda (rho^*)^(-2/3). Taking the minimum preserves
Gamma>=gamma_0 ell. The 4a action inequality applies to both actual
paths. The endpoint longitudinal heights are O(E^2), so their
contribution after multiplication by N tends to zero.

Fix eta with 1-eta>T/t_c(r_+), independently of K. In the forward
sector c=a.d>=kappa, transverse extremality and c<=1 yield

    (1-eta)Gamma-t(a.Y-b_f)>=a_*ell-C_I E^2.

The margin a_*>0 is fixed. This covers the whole shadow, with both
paths and their interference in the current. No exp(C|z|) is lost.
Outside the angular strips of width D log K/N,
ell>=rho_*D log K/N. Dividing by E_Sigma d_N costs at most N^4.
Together with the complete K^(7/3) source bound the result is

    C exp(C_I NE^2) K^(11/3-2a_*rho_*D).

Choose D so this exponent is less than -2. This absolute estimate
controls trace, chi and operator norm, including cross-path contributions.

On illumination, choose the angularly nearer tangency. Its angular
distance v is at most pi/2. The longitudinal loss is at least
rho_*sin(v)>=2rho_*v/pi, whereas its path length is at most rho^*v
and at least the nearer arclength ell_g. This proves (21) globally.
The algebraic current bound gives |w|<=C(ell_g+N^(-1)), and
|a.n|<=q+C ell_g. The substitution v=N ell_g cancels the N factors
against d_N=N^(-3)(q+N^(-1)). The remaining factor is bounded by

    C(1+v)^3 exp(-2t_0 kappa c_g v).

It is uniformly integrable, so (24) includes the whole illuminated tail.
No estimate valid only on shadow or on fixed compact u is used here.

## 6. The core growing-angle transfer, (25)-(40)

Write U_K=D log K and retain E_(j,h)=exp(2tN a.Y_j(theta_h)).
On either strip the relative exponent error is
O_I(E|u|+u^2/N)=o(1), uniformly even for q=|a.e| of order one.
The term q u^2/N remains small because q<=1; z=tN a.e need not be bounded.

The positive normalized measure has the exact dimensional bound

    dmu<=C N^2(1+|u|) exp(2tc r_j u) du.

For u<0 the fixed decay margin is 2t_0 kappa r_-; for u>0 it is at
least 2 min_j(beta b_(r_j)-T r_j)>0. Hence every fixed polynomial
times the squared envelope is uniformly integrable.

Only after fixing D choose
M>1/3+T r_+D+2. The squared additive source remainder has normalized
integral bounded by

    C K^(2/3-2M+2T r_+D)(1+log K)^2=o(1).

Its power is strictly below -4. No relative error near a zero is used.
For the retained finite sum the leading coefficient error is
O(E+|u|/N), and its real argument error is O(E|u|+u^2/N).
The differentiable Airy envelopes control the mean-value segment:
its exponential envelopes have bounded ratio, while derivatives only
add fixed powers of |u|. Each nonleading retained term has at least
K^(-2/3) extra decay. Once M is fixed, its finite polynomial degree B_M
is fixed, and

    (E+N^(-1)+K^(-2/3))(1+D log K)^(B_M) -> 0.

This establishes the weighted L2 transfer (31)-(32) without choosing
D after M. Current zeros are harmless because every estimate is additive.
The outer-product difference inequality (33) and Cauchy-Schwarz
transfer the full real matrix, with both its trace and complex square.

For the geometric replacements, the signed-normal error divided by
A_N=q+N^(-1) is at most C(|u|^2+|u|^3)/N^2. The metric error and
relative exponential error also have polynomial majorants with
coefficients tending to zero. The same integrable measure handles all.
In particular the case q=0 does not cause a division loss.

The leading trace at endpoint h is

    E_(j,h) r_j N^(-3)
      integral exp(2tc r_j u)(hs+cu/N)|A_(r_j)(u)|^2 du.

Both normal signs persist. The accepted two integral identities give
8hs J N^(-3) and 2r_j c J' b_(r_j)^(-4) N^(-4), before dividing
the trace by two to form the scalar matrix part.

For chi, retain the actual phase phi=2K d.Y(theta_h+h u/N).
Its derivative is >=c_1N^2 and its second derivative is O(N).
The normalized amplitude and its first derivative have uniform L1
bounds on the entire logarithmic strip: |hs+cu/N|/A_N<=1+|u|,
and the derivative of that ratio is <=1 in absolute value.
The Airy envelope pays all other factors. Integration by parts,
including both finite-interval endpoint terms, therefore gives O(N^(-2));
the phi'' term is O(N^(-3)).
No phase rotation, inter-endpoint cancellation or distant-shadow
nonstationary assumption is used.

Since r=2b_r^3, the scalar coefficient from the trace half is
2c J'/b_r. Combining all full-boundary tails gives exactly (39)-(40)
with denominator

    (E_(j,+)+E_(j,-))(N^(-4)+qN^(-3)).

This is a new internal argument of the adopted whole proof, not a
substitution of Z(K) into a bounded-Z native theorem.

## 7. Forward signed comparison and the full inner upper norm

The p range for t in I and c>=kappa is a fixed compact subset of
(0,beta), so J_min>0, J_max and B_max are finite.
No sign of J' is imposed.

The actual longitudinal endpoint errors are O(E^2), and the transverse
gaps are at least epsilon/2 between outer/inner favored endpoints
and at least one between opposite endpoints of a fixed body.
Consequently (43) holds uniformly:

    E_(-,f)/E_(+,f)<=2e^(-epsilon|z|),
    E_(j,u)/E_(j,f)<=2e^(-2|z|), E_(j,f)>=1/2.

For either sign of s,
s(E_(j,+)-E_(j,-))=q(E_(j,f)-E_(j,u)).
For |z|>=Z_*, 1/(qN)=t/|z|<=T/Z_*.
Taking absolute values of both scalar terms and the entire remainder
proves the full inner operator-norm upper bound (44).
This bound includes unfavorable endpoints and all signed moments.

The four losses are individually at most J_min/2:
unfavorable outer endpoint, signed J' term, full outer remainder,
and the complete inner subtraction. Their sum leaves 2J_min.
Thus (47) follows with coefficient J_min Z_*/T at scale N^(-4).

The complementary estimate uses afc only at the fixed finite 2Z_*,
with the exact tightness supplied by 16c7 on the same sequence and I.
This gives (48). The two statements genuinely overlap on
Z_*<=|z|<=2Z_*, with uniform thresholds and no varying-Z premise.

## 8. Transverse sector

When |c|<=2kappa, q>=1-4kappa^2. The complete inner support lies below
the favored actual outer tangency by at least

    epsilon-4r_+kappa^2-(16/3)delta-CE >= epsilon/2.

The numeric reserves follow from (17) and delta<=epsilon/40000.
The outer support exceeds that tangency by at most
4rho^*kappa^2<=rho_*/16, so every negative signed outer point is
lower than the tangency by at least 15rho_*/16.
These full-boundary gaps are proved before invoking the local Gram.

On the fixed scaled cutoff, a.n>=q-1/N>=1/2. Hence the unsigned
459d Gram may be used with this positive factor. Every other positive
outer contribution can be dropped. The two complete adverse pieces
are bounded by 2M_0 E_(+,f)e^(-2tN g_0).
For one threshold independent of a, this is below half the
N^(-3) local contribution. Since E_(+,f)>=1 and N>=1, (52) follows.
The argument remains uniform across c=0.

## 9. Backward sector and the stationary direction

The fixed cap depth (53) yields |n-a|<=kappa/8,
d.n<=-kappa/2 and a.n>=15/16. The actual GO formula is therefore
uniform on the cap. The cutoff is centered at the support normal a,
but its width v_0 and all constants are fixed.

The trace of its unweighted real Gram is at least
kappa^2 L_chi/2. Its leading complex-square amplitude has uniformly
bounded supremum and derivative L1 norm. In arclength,

    f''=(d.Y)''=-rho^(-1)d.n>=kappa/(2rho^*)>0.

This includes a=-d, where the first derivative may vanish.
The region |f'|<=K^(-1/2) has length O(K^(-1/2)).
On its at most two complementary intervals integration by parts and
the monotone substitution f' bound the remaining integral by the same
order. The GO source error costs O(K^(-1)).
Thus |chi|<=kappa^2 L_chi/4 for one threshold, and the real smallest
eigenvalue is at least b_cap=kappa^2 L_chi/8.

Taking the minimum positive weight and normal factor over the cap
gives its full matrix contribution. The complete inner wall and
negative outer wall lie at least 4r_cap below the outer support.
After division by the cap weight their combined bound is
2M_0 e^(-6tN r_cap). This proves (60)-(61) uniformly.
No e^(-CK) general-cap lower bound has been used at the Airy scale.

## 10. Quantifier closure and limitations

The choice order is geometry and the entire selected sequence;
fixed geometric bounds, kappa and cutoffs; I; eta; D; M and the
finite source constants; Z_*; finally one maximum of the finitely
many uniform K thresholds. Every estimate is uniform before this
maximum is taken. There is no compactness argument applied to
pointwise eventuality in a.

The fixed angular overlaps are kappa<=c<=2kappa and
-2kappa<=c<=-kappa. The forward overlap is Z_*<=|z|<=2Z_*.
The final c_I is the minimum of the four positive margins explicitly
listed in section 10. Restoring k^2L gives the complete statement.

This does not give endpoint uniformity as t tends to zero or t_c,
growing t, supercritical comparison, or all weights on one finite
physical member. Neither equal far fields nor original uniqueness is
proved. The separate verified compact theorem e046 and its allowed
larger-delta negative witness do not conflict with this fixed
small-delta conclusion.

## 11. References and historical interfaces

Direct external_refs is the empty list, exactly as in the source.
All non-elementary external source machinery is inherited through
the five listed native facts, particularly 4a and 51d. Their cited
ER06/ER09/DGS07 statements, conventions and remainder orders were
checked in the accepted proof passages specified above. This round
does not claim a new reading of those external papers or a new
literature theorem. The backward oscillatory estimate is proved
within the candidate. No citation metadata is invented.

Read all three requested shared maps: planar_positive_history_coverage
(142 lines), history_r017_interfaces (163 lines), and
c093_c095_positive_interfaces (115 lines), including their evidence
and correction boundaries. Their linked historical original proofs
are not counted as read this round.

R009's actual covariance and fixed-root transport remain positive
baselines; they do not replace 459d's exact root selection.
R017's complete signed pressure, two real phases and complete source
compensation are retained in the physical integrals and adverse
bounds above. C093-C095 contributes the method of fixing an actual
response before later thresholds and preserving joint strict margins.
Its full feedback and the known high-derivative correction remain
part of that historical baseline. No three-dimensional theorem,
shared remote source construction, or equal-data counterexample is
imported as a planar fact.

## 12. Change ledger and finish

Mathematical statement: byte-for-byte unchanged.
Mathematical proof: byte-for-byte unchanged.
Direct native predecessors: unchanged, in the same order.
Direct external references: unchanged empty list.
Standing glossary introductions: empty, as no new notation is introduced.
No internal repair was found necessary.

The changes are solely the worker-owned adoption wrapper, this independent
audit, explicit source binding, reference ledger and complete round report.
The frozen submission JSON contains only supported fact_submit fields;
its future source_id is this adoption's GM entry. It has not been submitted.

Skills used: query-memory and direct-proving. Indexed gm_search and
fact_search preceded proof work; own notes/events were recalled.
Mathematical computations and certificate replays: zero.
fact_submit calls: zero. New agents, Goal/model/account changes: zero.
No shared source file or another worker's private memory was edited.

The first unverified step is acceptance of this complete candidate.
The current assignment reserves the only active gate to max's separate
endpoint task and expressly gives this worker no submission authority.
This round therefore ends after publishing the whole adoption and writing
the full report. A later authorized whole-candidate review is the next step;
no automatic gate transfer or successor pressure interval is presumed.
