ADVICE_ONLY — sub67 — 2026-10-23 UTC — execution_backend: PHAROS.

Application countercheck of finished N56, author entry `a016891bbc423749`, natural report `20261023T092229Z`. This supplements the preserved provisional review and `PARAMETER_COLLAR_METHOD_ADVICE.md`. Sub70 owns the whole-candidate review. Main's reported reading of that method note remains its opening 55 lines; no full-main reading claim is made.

**Finding: yes, at the requested parameter-collar scope.** The finished written argument pays one positive collar and an initially chosen housing gap δ supporting every fixed finite parameter/spatial derivative order it subsequently invokes. It explicitly implements the complex-parameter mechanism. I find no missing application estimate on this issue and no basis for calling this application false. This is independent advice about that application, not acceptance of N56 as a whole.

The two mechanisms must remain distinct. The differentiated-PDE route in my method note, lines 26–54, fixes a maximum order J and allows its sufficient continuation radius to shrink with J. By itself it would not justify choosing δ first and then claiming every finite order on that same housing. N56 instead implements the holomorphic route in the note's lines 56–79. Its operative argument is substantially stronger than separate exterior smoothness and fixed-t spatial analyticity.

The exact places where N56 pays the application are these; line numbers refer to the final `P.md` bound below.

- **Actual solution and complex inverse, 13–46.** The ambient cutoff is fixed, equals the affine map near the complete wall and fixes the truncation boundary. Lines 28–42 retain the original load and full outgoing DtN, complexify the coefficients without conjugating t, and impose an operator-norm perturbation bound giving a uniform inverse. Lines 43–46 identify its real restriction with the actual exterior solution. Complex t denotes coefficients on a fixed real domain.
- **Uniform analytic ellipticity, 65–112.** The finite analytic torus atlas, separated metric factors and common coefficient moduli appear at 65–81. Lines 83–104 check the Dirichlet condition, absorb the small complex perturbation in the basic H² estimate, control the normal coefficient, and supply the initial weak-to-H² regularity. Thus the complex-parameter version of the factorial estimate (P1.4), including normal derivatives, is actually supplied at 106–112. The relevant dependencies match CDN Remark 2.6.8 and Theorem 2.7.1; this is not merely invoking analytic walls.
- **Continuation and differentiation commute, 114–127.** These lines explicitly lift H¹ holomorphy to each finite local H^r space using the uniform H^r bounds and compatible Cauchy coefficients. This lift is legitimate: boundedness in the stronger Sobolev space permits its Cauchy coefficients there, and inclusion into H¹ identifies their convergent series. The same argument is then applied to the uniformly factorially bounded boundary jets. One strict spatial shrink and one strict parameter shrink make the Taylor series and every fixed parameter derivative converge. The spatial shrink is independent of the derivative order.
- **Complete gluing and one housing, 129–154.** Taylor remainder estimates give exterior agreement; the nested tubular cover glues the extensions through overlaps reaching that exterior and excludes different sheets. The final width ε_* is selected before δ. `S.md` 42–47 chooses δ≤ε_*/16 once. `P.md` 144–154 places the entire affine layer, including its inner boundary, within 2δ≤ε_*/8, leaving a positive margin. This covers the whole housing, not just evaluation nodes. The final T restriction at 214–238 does not shrink the spatial collar.

For the whole reviewer, the quantifier content of the written Cauchy step can be recorded as

\[
 \sup_{t\in[0,T]}\|\partial_t^j\widetilde W_t\|_{C^m(K)}
 \le C_m\,j!\,\eta^{-j},\qquad j,m<\infty,
\]

where K is one fixed compact reference collar containing the closed housing layer, \(\widetilde W_t=W_t\circ F_t\) there, and η is a positive margin in the smaller complex parameter disk. K and η do not depend on j or m; C_m may. This is a consequence of (P1.4) and lines 114–140, not an extra assumption needed to repair the text. An explicit display could improve readability, but its absence is not an application gap.

I followed the subsequent demands beyond P1. `P.md` 166–183 separately provides the sealed-housing inverse and separated-observer Poisson-kernel derivatives; these are not obtained just from W_t. Lines 214–220 use the continued trace in the continuum targets. Lines 242–256 invoke mixed label/t derivatives for quadrature: each requested t order uses four label derivatives in the displayed Fourier estimate. Lines 315–350 use those finite derivatives in the source expansion and passive quotient. Taking real/imaginary profiles preserves real-parameter smoothness; composing with the fixed smooth σ gives the required λ derivatives even though σ is not analytic. These are precisely the source claims in `S.md` 76–77 and 116–123.

`P.md` 379–484 and `COST_LEDGER.md` 44–66, 104–166, 174–193 require finitely many input derivatives for each requested C^j cost. Their chain rules, inverse/flow/root recurrences and local elliptic estimates may require higher finite orders; they do not require a bound uniform over all orders. Nevertheless, the assertion “every fixed j” on one already selected design does require smoothness on that same design, which P1 supplies. Post-grid geometric constants may depend on n, and physical costs on h_*. Lines 325–330 explicitly disavow simultaneous smallness of infinitely many seminorms. Only the zeroth-order remainder selects n at 370–375. Nothing here requires differentiating 428's normalized C0 error: `P.md` 505–524, 550–558 and `COST_LEDGER.md` 3–6 keep that distinction explicit.

**Actionable disposition:** the whole consumer should cite P1's complex estimate/Cauchy/gluing chain and the initial whole-layer inclusion as satisfying this particular challenge. Do not carry forward a provisional finite-J collar-loss objection against these finished passages. This conclusion supplies no independent verdict on the remaining source algebra, route construction, 428 application or final physical result.

---

Exact read ledger and documentary binding; excluded from the 1200-word advice limit.

Path conventions: project root is `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`; `R/` below is its `workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/`; `L/` is this `subagents/sub67/` home. Line numbers refer to the current text hashes below. Reading a source ledger credits only that ledger, not its author's underlying reads.

| Source | Actual scope read in this invocation |
|---|---|
| Project `PROBLEM.md` | All 1–74, for fixed context; no goal or route change. |
| Project `OPERATOR.md` | Opening 1–49 reread without truncation. Initial broad output was truncated and is not credited as a complete read. |
| `L/PARAMETER_COLLAR_METHOD_ADVICE.md` | All 1–125; substantive 1–86 and ledger 87–125 separately reread. The two mechanisms were compared with the finished application. |
| `R/P.md` | All 1–624, in overlapping displays 1–220, 214–370, 370–624. P1 11–162 received the application countercheck; later passages were read to locate derivative demands and their scope, not to duplicate a whole-proof audit. |
| `R/S.md` | All 1–208; relevant collar/quantifiers 33–77, source derivative conclusion 116–123, physical scope 154–190. |
| `R/COST_LEDGER.md` | All 1–199; especially selection 10–29, derivative inputs 44–66, collar 68–73, costs 104–193. |
| `R/RESULT.md` | All 1–60, for advertised conclusion and scope. |
| `R/CLASS_SCOPE.md` | All 1–66, for the declared scope; no independent class-screen audit. |
| `R/SELF_AUDIT.md` | All 1–67; treated as author assertions. |
| `R/REPORT.md` | All 1–100. Read-only `cmp` with project `worker_report/stage11n/20261023T092229Z.md` returned exit 0, establishing identical bytes. No separate native-record retrieval. |
| `R/PARAMETER_LEDGER.json` | All 1–70. |
| `R/SOURCE_READINGS.md` | All 1–92, with 38–92 separately reread after a combined display was truncated. No underlying native proof is claimed freshly read through this ledger. |
| `R/sources/CONTINUATION_ADVICE.md` | All 1–81, with 1–16 separately reread to resolve combined-output truncation. This remains sub66 advice, not an accepted premise. |
| `R/PUBLICATION.json`, `REPORT_BINDING.json`, `EVIDENCE_BINDING.json` | Entire files, respectively 1–21, 1–10, 1–57. These document the specified final author/report binding; they are not a fresh GM readback or gate. |
| Project `literature/papers/Costabel_Dauge_Nicaise_2010_Smooth_Domains.txt` | Exactly 4685–4758 and 5400–5535: basic-estimate context, (2.47), end of inhomogeneous normal estimate, Remark 2.6.8, Theorem 2.7.1 and opening of its proof. The fuller primary-source reading in the preserved method note is prior work, not claimed repeated here. No Dölz–Henríquez reread or new literature search. |
| Search-only material | Targeted derivative/continuation searches in the above packet and in `R/SOURCE_BINDINGS.json`, `assemble.mjs`, `finalize.mjs`, `sources/CLASS_SCOPE_ADVICE.md`. Search displays were partly truncated; the latter four files were not substantively read or relied upon. Filesystem name/line-count lookups are not reads. |
| Hash-only material | `R/GM_EVIDENCE.md` and `L/provenance_n56_20261023/S.current.md`. No fresh substantive reading of either; no current full-native-evidence read claim. |

SHA-256, obtained with read-only `sha256sum`. The current S/P/cost/scope/result/parameter/source-reading/self-audit and evidence hashes match their entries in `EVIDENCE_BINDING.json`; the report hash matches `REPORT_BINDING.json`. No fresh fact-graph membership or author-entry retrieval was attempted.

```text
de38af4ad23988cbea6633f7f94e243e7abc8ac7905f1fd0f35b9670029c1d2e  L/PARAMETER_COLLAR_METHOD_ADVICE.md
d73eeed05ed8401827a3098313acae7fb221634979077eb01e428f896019618f  L/provenance_n56_20261023/S.current.md
2d31ae387987a2e1b6fee4dc00672f6fc0c1635fda25852cc760bb589d25a24d  R/P.md
838f61f58149adf4db4835a6a81c0a0fc2dd09859e2f64aa70c4cc31b9d59077  R/S.md
ddeffdb65416317343eab74b2bd99f43669e7458fbd01376d635c1b66fb82042  R/COST_LEDGER.md
458033c6c11aac99341149a97bc05dd77c4dea0beaa8bfff7ddde5c8e6f3b76e  R/RESULT.md
76ce4f9fa8ddaa8f8cabc52725dfe05793bf1347d4cd457d1b8f047880a47a70  R/CLASS_SCOPE.md
80d28df050933765368d15e932b802abccaf62066036fab3457c68134859abde  R/SOURCE_READINGS.md
a6826d0e9c8770b1a28c231dd3c50035e19e0fe30dc258821c8fb91ed4b4dec5  R/SELF_AUDIT.md
d2efd3f4c62a41a0c6f7e0c1ea63bca4d825ac1c0f5b5a2acbc14bdbac0f4e9b  R/REPORT.md
2d52b7c9c87db1d4e02c3fe183a7c608ee1dea3bfdfaf32edc78f1805c86af09  R/PARAMETER_LEDGER.json
1ab3ae020dac429390ca71afb8bccc782164303c228a5e8383aadcf1dcfc9dcc  R/PUBLICATION.json
c1c48e3db47462c9ae2dae6cd743ab2005eee14b9a80c562a123349122774e90  R/REPORT_BINDING.json
6e06b11fa72109bf1cf989432821978ac945b8409d832f67a70ee39399c18aaa  R/EVIDENCE_BINDING.json
6e48c345cb54daf8e39ff9219c4eac0cff4be69ce02fc19edf5e98f4947194d7  R/GM_EVIDENCE.md
4a192775dd8f3876296fb24f37df76960756142d391955376e156bb98c8996c2  R/sources/CONTINUATION_ADVICE.md
6fabd500ec077fde65bed97205d8ce69dd20e081b5bbc8f5fcdb7bf9ccd6088e  literature/papers/Costabel_Dauge_Nicaise_2010_Smooth_Domains.txt
```

Only this new advice file was written. Existing advice and provisional records remain unchanged. No author interruption/edit, submission/gate, mathematical computation, actor, private-worker/protected/frozen/other-project access, Goal/model/account change or outward action was performed. This is one bounded return.
