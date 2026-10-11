# Root audit of the actual N15 interior candidate
Status: independent main-thread audit note, NOT a new fact and NOT a second submission authorization.
Time: 2026-10-11T14:02:30.022953+00:00
I first read the complete 28,802-byte revision, then independently read the entire 31,093-byte v3 N15 INTERIOR_NODAL_FLUX.md after detecting a concurrent author update, including the whole geometry, phase integrability, distribution, componentwise limit and source-functional arguments. This is an actual interior result, stronger in coverage than MAIN30's transverse chart or MAIN31's regular-zero argument. Their overlap is counted once.

## Primary source actually opened
Bierstone--Milman, Semianalytic and subanalytic sets, IHES67 (1988), original PDF:
https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf
I independently read local original extraction lines380--480 (Proposition2.10/Corollary2.11 and proof text), lines680--780 (Theorem3.14 and its proof), lines536--600 (Definitions3.1--3.3 and Lemma3.4 text). This does NOT claim the whole paper or every recursively cited proof was independently read by root. Worker's wider reading remains its own ledger.

## Checks and exact scope
1. The sign sets of the analytic numerators of partial_i(U/|U|)_j are relatively compact semianalytic sets, so their projection maps meet BM3.14. Local boundedness on the target becomes uniform on the compact projected cube by a finite cover. Each sign-fiber interval contributes at most2 variation. This establishes integrability of the classical phase derivative OFF the zero set; it is not W^(1,1) across sheets.
2. The six sets T_(g,i), g=ReU/ImU, 3(partial_i g)^2>=|grad g|^2, partial_i g!=0, have discrete coordinate fibers. BM bounds their cardinalities; local projection charts plus countable disjointification give finite sheet area. This avoids importing an unproved tubular estimate.
3. A critical two-dimensional analytic stratum would give zero analytic Helmholtz Cauchy data, and the displayed Fermi recurrence kills all normal jets. Thus the remaining exceptional set is locally H^2-null. The finite-ball product cutoff has integral|grad eta|<=C sum r_j^2; bounded V removes the exceptional flux. Neither this nor finite sheet area needs phase-compatible h.
4. The uniform full epsilon limit is justified AFTER the distribution identity, with one fixed integrable g_U independent of h and C:
 |int psi V_h.grad chi_eps - int psi dmu_h|
 <= C ||h|| int_{K cap {|U|<=2eps}} g_U ->0.
Together with uniform local total variation this also pays continuous tests. No derivative/parameter interchange or arbitrary-wall limit is used.
5. The surviving source is exactly
 K_(psi,f)(y)=int_R psi [f(arg a)-f(arg a+pi)] Im(q(y)P(X,y)bar a(X)) dH^2_X,
 or the explicit component membership bracket. The regular two-sided jump sign and normal reversal agree. The pi-periodic cancellation is full-interior/two-sided only; it does NOT cancel arbitrary component one-sided traces.

I found no substantive mathematical gap in this complete interior candidate at the stated local scope. This is root audit judgment, not native acceptance. First unpaid N step remains annihilation of these exact real-sheet source functionals on the actual smooth-compatible closure H_0 (or separately on full ker A), plus physical-wall limiting controls; neither the interior result nor rigid-control cancellation supplies it.
A complete natural report and exact frozen statement/proof binding are still the original main's gate. If they are complete and the sole X terminal slot is actually released, original main may arrange the one accurate whole-intermediate acceptance within the remaining original reserve. Root does not submit, retry, split, start a helper, allocate a worker, or extend time.
X652aba is terminal accepted. Post-freeze parameter/GH/logarithmic notes are outside that acceptance. Original research reserve14:18:05.888300Z and absolute stop14:21:05.888300Z remain binding.

## Version-binding correction and v3 section9 check
The earlier audit write raced an author update. The fresh complete v3 read includes the cos/sin equivalence: two zero measures give 2cos(theta_a)c_h=2sin(theta_a)c_h=0, hence c_h=0 a.e., then everywhere by continuity. Thus all interior defects vanish on H_0 iff each actual point kernel Im(qP bar a) belongs to H_0^perp. This equivalence does not prove that membership or upgrade to full ker A. The binding below is to the now fully read v3, not an unread version.
