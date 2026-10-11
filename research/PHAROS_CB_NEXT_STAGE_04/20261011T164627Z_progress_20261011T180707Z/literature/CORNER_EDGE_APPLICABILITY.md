# Original analytic corner/edge theorems and the complete X column gap

2026-10-11, native source helper **sub15**. **EXPOSED / UNVERIFIED SOURCE
ADVICE**, not a fact, fresh reconstruction or additional acceptance review.
Same stage04, main/thread/Goal. Helper report deadline 18:15 UTC; stage reserve
20:47:15.982444 UTC and absolute stop 20:50:15.982444 UTC are unchanged.

**Conclusion.** Neither of the two original sources audited here supplies
the missing implication from the prescribed complete compatible formal X
seeds to convergent canonical columns with a fixed radius and constants at
most exponential in their initial degree. Costabel–Dauge–Nicaise gives
weighted analytic estimates for **already existing solutions**, with an
additional coefficient/geometry mismatch for the exact X model. Costabel–Dauge
1993 covers analytic curved edges but supplies **finite-order expansions and
finite corrections**, without the required uniform realization. This is a
bounded source-applicability conclusion, not a claim that no theorem anywhere
could help, and not a divergence result for X.

## 1. Exact frontier checked

Read project `PROBLEM.md`, `OPERATOR.md`, current `expert_guidance/GUIDANCE.md`,
the complete concise stage `X_FRONTIER.md`, and all of
`math-main/MAIN_03_COMPATIBLE_SCALE_PROBE.md` and
`math-main/MAIN_04_SECOND_GAP_AUDIT.md`. Retrieved and read the complete
**statement** of accepted fact `11da2d95328e9c19` using native `fact_get`.
Its historical candidate banner is part of the stored statement; current
acceptance is the main's reported terminal acceptance. I did not conduct
a new review or newly read its full proof.

Scope retained: closed circular edge, angle \(\pi/3\) or \(2\pi/3\), the
full analytic metric/potential, first quartic wall and second quartic wall
with \(\epsilon\cos(r\theta)t^5\), \(D<0\),
\(\mu'(x)\ge r/3+\delta\) for \(x\ge n\), both signs, every actual
later resonant kernel coordinate. The set \(A_n\) is **not assumed infinite**.
The raw all-gap quadratic envelope is refuted; the first fully right-reduced
row has linear growth. Neither fact settles the signed full columns.

The precise unpaid estimate, using the accepted notation, is

\[
 \sum_{d=q}^{N}s_0^d
 \left\|[H'(I-K')^{-1}e_{q,\sigma}]_d\right\|_{\tau'}
 \le C R^q e^{\tau\mu(q)},
 \quad q\in A_n,\quad \sigma\in\{-1,+1\},\quad N\ge q,
\]

with fixed positive radii and constants, \(\tau\ge\tau'\ge0\), and the
entire nonresonant reconstruction included. Signed contributions must be
combined before norms. The already accepted reconstruction becomes usable
after this bound. Finitely many existing origins would still leave
convergence through arbitrarily many later degrees unpaid.

## 2. The two carrying source results

**CDN 2011/2012.** The current version is
[arXiv:1002.1772v3, 28 October 2011](https://arxiv.org/abs/1002.1772v3),
published in *M3AS* 22(8) (2012), 1250015,
[DOI](https://doi.org/10.1142/S0218202512500157).
Theorem **5.10**, manuscript pp.28–30, with assumption **5.3**, p.24,
is the local edge estimate. For a straight dihedron, homogeneous
constant-coefficient elliptic boundary operators, zero face data, the stated
Peetre estimate and an **existing** \(u\in K^1_\gamma\), it controls
\(r^{\gamma+|\alpha_\perp|}\partial^\alpha u\) by factorial constants
times the corresponding source norms and a low norm of \(u\).
Its proof uses dyadic annular rescaling and nested sets for tangential
differentiation. The low norm remains on the right-hand side.
Theorem **7.8** / corollary **7.9**, p.48, combine this machinery with
external weighted regularity of existing variational solutions.

The [supplied author PDF](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_2010_art1.pdf)
is an older 46-page February 2010 draft. Its corresponding local theorem is
**4.9**, not 5.10. The author's current
[article page](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2010_art1.html)
links the 54-page October 2011 version. The current source's **§8.1,
pp.51–52**, explicitly leaves three-dimensional variable-coefficient
analytic estimates to further commutator work. Precise formulas,
hypotheses, proof mechanism and reading scope are in
`literature/notes/1002.1772v3_corner_applicability.md`.

**CD 1993 I.**
[Original author manuscript](https://dauge.pages.math.cnrs.fr/publis/CoDa_GenI.pdf),
*Proc. Roy. Soc. Edinburgh A* 123 (1993), 109–155,
[DOI](https://doi.org/10.1017/S0308210500021272).
Theorem **6.1**, manuscript p.42, and geometric statements **1.1/1.3**,
pp.5–8, start with an existing \(H^1\) Dirichlet solution of an analytic
second-order elliptic operator satisfying hypothesis **4.2**.
For a fixed Sobolev threshold they give a finite singular expansion plus a
more regular remainder. The Mellin resolvent produces residues; divided
differences handle coincident exponents. Proposition **5.1**, pp.37–40,
constructs finite corrections to singular forcing, with a remainder.
The proof of **6.1**, pp.45–46, successively decreases the edge interval
and transverse radius. It gives no uniform limiting radius for all orders.
Exact hypotheses and reading limits are in
`literature/notes/Costabel_Dauge_1993_General_edge_I_applicability.md`.

## 3. Hypothesis and interface audit

The following are **helper inferences** from the inspected statements and
the accepted X model, not newly accepted mathematical claims.

| Required interface | What maps / what remains unpaid |
|---|---|
| Local ellipticity and analytic geometry | The prescribed circular model has analytic walls and an analytic elliptic physical PDE. General smooth CB geometry need not. |
| Straight dihedron and constant coefficients | The printed CDN local theorem has these restrictions. In Euclidean coordinates the walls are curved; straightening both faces introduces variable coefficients. The actual fifth-wall term causes dependence on the edge coordinate. These two descriptions cannot simply be combined as if both restrictions held. |
| Curved analytic edge | CD 1993 admits it. This repairs the geometric fit for its **finite-order** expansion theorem, not its conclusion into an analytic realization theorem. |
| Frozen edge spectrum | For the scalar Dirichlet Laplacian the principal transverse exponents are \(j\pi/\alpha\). At the two angles their positive spacings are 3 and 3/2. This spectrum and the associated weight windows are not X's delayed compatibility operator \(T_q\), nor its quartic/fifth-wall resonance relation \(\mu(q)\). The strict slope gap cannot be substituted for the source's Peetre or realization hypotheses. |
| Weighted analytic versus ordinary analytic | CDN's transverse derivative weights grow with derivative order. They accommodate edge singularities; they do not assert a Taylor germ through the edge. At angle \(2\pi/3\), even the principal wedge admits noninteger exponents. CD's expansions explicitly retain logarithmic terms when needed. Formal log-free compatibility does not by itself construct a solution in which every such term is absent. |
| Quantifiers | Source implication: existing solution plus source regularity gives regularity of that solution. Needed implication: each prescribed complete compatible seed has an actual realization. Neither source reverses this implication. |
| Constants | CDN controls growth in **differentiation order** for fixed domain/operator/weight. It does not bound the low norm of an unknown column in terms of its leading normalized coefficient. Changing the weight with \(q\) also leaves unestimated weight dependence. CD's finite-order constants/radii are not uniform all-order seed bounds. |
| Complete coordinates and both signs | Neither source constructs the X map assigning the leading \(e^{\pm i\mu(q)\theta}/(2i)\) coefficient while setting every later independent canonical kernel parameter to zero. A prescribed leading edge coefficient alone does not impose those conditions. |
| Full circle and full field | Local edge charts for an existing field can be patched; this does not supply existence with globally periodic prescribed kernel data. A solution only in one wedge also does not automatically give the full analytic field through all sectors, or the accepted \(H'\) reconstruction. |

Two tempting shortcuts therefore remain invalid interfaces. Applying the
estimate to polynomial truncations leaves their full PDE and wall residuals
on the right-hand side; uniform control of those residuals is precisely
missing. Solving a standard boundary problem on an artificially capped wedge
would choose its own edge coefficients and singular terms; no audited result
selects the entire desired canonical coordinate vector with the required norm.

The sources also do not act directly on the normalized Schur matrix:
their operators are local elliptic differential boundary operators.
Accepted `11da2d95328e9c19` retains the full composition/integral operator and
does not identify its normalization with a fixed finite-order differential
operator. No such identification is introduced here.

## 4. A precise alternative interface, still unproved

If main wants to test a PDE realization route, a **sufficient missing lemma**
would be the following. It is an interface specification, not a result or a
recommended duplicate assignment.

Fix one full real tubular neighborhood \(\mathcal T\) of the complete
circle, with radius independent of \(q,\sigma,N\), on which the exact
analytic model coefficients and both wall surfaces are defined. For each
existing origin \((q,\sigma)\) and each \(N\ge q\), construct a weak
solution \(V_{q,\sigma,N}\in H^1(\mathcal T)\) of the **full** homogeneous
model PDE throughout \(\mathcal T\), with zero traces on both full model
walls, whose canonical coordinates after the accepted gauge and coordinate
changes, through degree \(N\), equal the unit origin vector and zero for
every other independent kernel coordinate
(and whose lower jet is zero). Require

\[
 \|V_{q,\sigma,N}\|_{H^1(\mathcal T)}
       \le M A^q e^{\tau\mu(q)}
\]

with \(M,A,\tau\) independent of the origin and cutoff.

The ordinary **interior** analytic estimate on a smaller full tube would
then provide fixed analytic radii and bounds; formal uniqueness identifies
the finite jet with the canonical column. The analytic coordinate changes
and full reconstruction must be the accepted ones. This would imply the
displayed column estimate with fixed losses. The relevant ordinary estimate
is distinguished from edge-weighted regularity; CDN proposition **2.1**,
p.13, records the local smooth/interior analytic estimate, referring its
proof to the authors' smooth-domain work.

The difficult new input in this proposed lemma is the controlled realization
of **all** these finite coordinate constraints on a full tube. It is not
proved by CDN or CD, and is not claimed easier than the signed-column
problem. Replacing the full tube by one wedge would additionally require a
proved extension/removal of all edge singularities. This audit therefore
provides no reason to interrupt X19's current all-gap/full-column work.

## 5. Search, acquisition and reading ledger

Shared memory was searched **before external work**. Relevant full entries
read: `10203e471807dd90` (arbitrary-input analytic inverse failure and exact
coupled-range warning) and `06c96f647d8430ad` (earlier actual-input analytic
regularity audit). These are UNVERIFIED awareness, not predecessors.
The latter's historical `literature/analytic_boundary_1137` path was not
present at this helper's check; I do not claim the book proof read there.
Native calls with an explicit project-name argument initially errored;
the pinned-project calls succeeded. No service/model/configuration changed.

The targeted native theorem query
`Analytic elliptic edge boundary value problem convergent expansion prescribed
formal solution analytic singular coefficients` returned unrelated conic,
Euler–Darboux and algebraic-function results. No hit was treated as evidence
of an applicable theorem. Primary web checks covered the given CDN source,
its current version, author/publisher publication records, and CD I/II
locations. The theorem search's previous `1907.02620` lead was checked only
at its primary arXiv metadata: current v1 (4 July 2019). Its theorem C and
proof were **not** newly read and no applicability is claimed. The
`1703.01124` and `2408.02387` perturbed-domain leads were not acquired or
used. Part II was located, not proof-read or downloaded: no precise
convergence statement from it was used to carry an implication.

| Source | Read / merely acquired |
|---|---|
| CDN v3, 54 pages | Complete §5.1–5.3, pp.22–30, with proofs through theorem 5.10; definitions 6.3–6.4 and assumption 6.5, pp.35–36; variational setup pp.43–44; theorem 7.8 and whole printed proof, corollary 7.9 / example 7.10, pp.47–49; §8.1, pp.51–52; proposition 2.1 and attribution, p.13. Not the entire paper or all externally cited proofs. |
| CDN 2010 draft, 46 pages | Acquired/extracted; title date, matching theorem numbering and §7.4, p.44 read. Its full proof was not reread. |
| CD I author manuscript, 52 pages | Introduction/§1 through pp.1–8; local \(\dot H^1\) definition p.12; §4 setup, hypothesis 4.2, tangential argument and Mellin residue step, pp.24–30; proposition 5.1 / lemma 5.3 and their proofs, pp.37–40; full §6, pp.42–46. Not every auxiliary coefficient estimate, §7 or appendix. |
| CDN current author mirror | Current link/version/header checked on web; not redundantly downloaded. |
| CD II; 1907.02620 | Locations/metadata only; no proof claim. |

Existing filenames in the shared literature area were checked before
download. Each downloaded PDF was extracted once with `pdftotext -layout`.
No mathematical computation was performed. Downloaded files and SHA256:

```text
3cf557972809253c6d902fce3146741b1ce07de7c7786d16dc8674374a5a8182  literature/papers/1002.1772v3.pdf
93f811f6c2315fff6bedec1af91250ee3fd0fe6a19c46feec2e3ae3a13da236e  literature/papers/1002.1772v3.txt
fb25957fcc932fd5a0591c51a1c776642c4f34125714bbb2143107a746cf2b9e  literature/papers/Costabel_Dauge_1993_General_edge_I.pdf
68f644bc2b07062900fb77efdea1ec5d344cb8d2eddbb1ff0adbb413f34b79d5  literature/papers/Costabel_Dauge_1993_General_edge_I.txt
605e140245356c34dd1a9cd6a80c043057d93f5ff77a69d7a583f8b7b5361ddd  literature/papers/Costabel_Dauge_Nicaise_2010_author_draft.pdf
f7d062a8ddaf007ed24405bf571425c0ecda63c4a90b60365ac06fc4683f5ccb  literature/papers/Costabel_Dauge_Nicaise_2010_author_draft.txt
```

No withdrawn `1610.03237v8` or obsolete v7 was used. No new fact submission,
review, worker round, child/helper, physical construction/search, Goal,
model/account/configuration change, Git action or outward publication was
performed.

**Shared-memory handoff.** The helper's native MCP surface has only
`gm_search`, `gm_get`, `fact_search`, `fact_get` and theorem search. The
deployment's `pharos/gateway/roles.py` assigns this surface to `reader`.
The official `pharos/orchestration/mcp_call.py` recovery client explicitly
forces `PHAROS_ROLE=main` and `PHAROS_AUTHOR=main_agent`; I did not use it
to impersonate main. Therefore **no GM entry ID is claimed**. The exact
authorized UNVERIFIED direction body is prepared in
`CORNER_EDGE_GM_DIRECTION_REQUEST.json` beside this report for main-owner
publication through `gm_add`. This is the one remaining delivery action;
the mathematical source audit is complete. The request preserves sub15
attribution and does not ask for a model, configuration or role change.

Actual native ownership remains `subagents/sub15`; stdout remains
`subagents/sub15/logs/20261012T015033.log` (Asia/Shanghai filename, launch
2026-10-11 17:50 UTC). No replacement home/log was created.

Report complete and all six downloaded-source hashes checked successfully
at 18:02 UTC, before the helper's 18:15 UTC end deadline. The GM request
JSON was checked as a non-verifiable `direction` with an explicit
UNVERIFIED claim. Main-owner GM publication remains pending as stated.
