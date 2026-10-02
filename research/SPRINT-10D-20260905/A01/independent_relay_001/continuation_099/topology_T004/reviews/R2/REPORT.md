# R2 independent nonauthor boundary audit — C099 / T004

Terminal verdict: **CHECKPOINT**.

The frozen object supports **NO_NEW_TERMINAL_BRIDGE** as a researched-boundary conclusion. This is not service acceptance, numerical certification, or a proof of either original CB/SC target. I found no fatal unsupported implication in the scoped constructions and conditional calculations reconstructed below. There are literal wording qualifications and superseded claims to retain explicitly; they do not close the target or justify broader exclusions.

## 1. Exact object and audit scope

Object: `results/c018_topology/T004/review_packet01/`.

`MANIFEST.json` SHA256:

```text
168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f
```

All **152** listed files match their declared SHA256 and byte length. Checks were repeated after reading and reproduction, with no mismatch. `PACKET_INTEGRITY.json` records each result. This binds the packet, not unlisted originals, live author queues, or global service history.

The four complete lead core documents have these bindings:

| Packet path | SHA256 |
|---|---|
| `lead/REAL_PAIR_AND_FIELDS.md` | `a786ae01513e6474dd0bbb7561ab748b73750585b77a9b43a671d7c480f44d36` |
| `lead/SECOND_PHASE_MECHANISM.md` | `4c216e027fa2d963d4ca23ab8df9c41ab3090d222f49ff3026e4bda2961863f5` |
| `lead/ATTEMPTS_AND_FAILURES.md` | `3f8ed1fb909a84b70373506cda4aaa49232a083df6706fbbfa048cd475c92e49` |
| `lead/DEPENDENCY_SCOPE.md` | `b7697669e1325c9699201c03c254f3271248a4efd5e359a5e267902dc3601694` |

`READ_BINDINGS.json` and append-only `read_events.jsonl` distinguish substantive full reads, source-section reads, saved-data inspection, and integrity-only hashing. In particular I read the full supplied A geometry proof and errata; B scoped statement/proof, general proof, parallel-wall derivation and conditional geometry check; C statement/proof, topology, axial attempt and all three scope corrections; complete C033; complete C069 req2 and C065 phase059 statements/proofs; complete historical T002 B statement/proof/source comparison; complete C089 attachment; and both PRE-N2 provenance documents. Historical status language was exposed but was not used as a mathematical premise.

No peer review files, peer verdicts, memory, other agents, or verifier service were consulted. No child context was created. Requested role configuration is `gpt-6-astra`, `ultra`, no fork; backend identity remains **UNKNOWN**. R2 cannot independently attest hidden model configuration. Only this R2 directory was written. The user supplied the fact that three authors had returned/closed; I did not query their live state.

## 2. Independently reconstructed physical interface and signs

**Hypotheses.** Throughout the nested calculations, the materials are smooth, bounded, strictly separated, with connected physical exteriors; B's full adjoint statement also assumes a connected shell. The incident is the same literal coefficient-one plane

\[
p(x)=e^{ikd\cdot x},\quad k>0,\quad |d|=1.
\]

Each physical total field is \(U_j=p+s_j\); only \(s_j\) is outgoing. With material-to-fluid normals, set

\[
a=\partial_{\nu_-}U_-|_\Sigma,\quad F=U_-|_\Gamma,
\quad q=\partial_{\nu_+}U_-|_\Gamma,
\quad q_+=\partial_{\nu_+}U_+|_\Gamma.
\]

The shell is actual fluid for \(U_-\). Its inner normal is \(-\nu_-\). Exterior uniqueness applied to the **outgoing difference** gives

\[
U_--U_+=E F,\qquad q-q_+=\Lambda F.
\]

Thus the derivative used in outer transport is \(q\), not the outer obstacle's physical density \(q_+\). No shell-membership inference replaces this identity. Under strict nesting only, \(F=0\) is equivalent to equality of the full complex far fields; no small-\(F\) stability estimate follows.

For the prescribed \(e^{ikr}f/(4\pi r)\) normalization, the outgoing flux is

\[
\operatorname{Im}\int_\Gamma\overline F\Lambda F
=\gamma\|f_--f_+\|_2^2=:M,
\qquad\gamma=\frac{k}{16\pi^2}.
\]

The actual total-field current on the bounded shell gives \(\operatorname{Im}\int\overline Fq=0\). Consequently

\[
\operatorname{Im}\int_\Gamma\overline{q_+}F=M.
\]

Reversing this conjugation order reverses the sign. Applying an outgoing sign to \(U_-\) itself would be invalid; the packet does not do that.

For real normal velocities, \(Kh=C[-ah]\), \(C=\operatorname{Tr}_\Gamma P_-\), and \(L(h,t)=Kh+qt\). Under \((\psi,g)_R=\operatorname{Re}\int\overline\psi g\), direct adjoint calculation gives

\[
L^*\psi=(-\operatorname{Re}(\overline aC^*\psi),
\operatorname{Re}(\overline q\psi)).
\]

The complete shell Green identity with \(v=P_-[-ah]\), \(g=Kh\), is

\[
\int_\Gamma(\overline F\Lambda g-\overline qg)
-\int_\Sigma h|a|^2=0.
\]

Therefore \(\psi_F=i(q-\Lambda^*F)\) satisfies

\[
(\psi_F,Kh)_R=0,\quad (\psi_F,F)_R=-M,
\quad L^*\psi_F=(0,-b_F),
\quad b_F=\operatorname{Im}(\overline{\Lambda^*F}q).
\]

These signs agree with B and the lead. Since outgoing zero radiation forces zero boundary data, \(M>0\) off root. This excludes \(Kh=cF\) for real nonzero \(c\) with fixed outer wall. Joint motion only inherits the necessary moment \(\int tb_F=cM\). When \(b_F\ne0\), its least-\(L^2\)-norm scalar solution is \(t=cMb_F/\|b_F\|_2^2\); that does not solve \(L(h,t)=cF\).

I also checked the finite-change identity \((\psi_0,F_1-F_0)_R=\gamma\|T(F_1-F_0)\|_2^2\), the alternatives \(\lambda=0,1\) for a real chord \(F_1=\lambda F_0\), and the displayed quadratic error floor. The zero chord remains possible; these are curved-image constraints, not global uniqueness. C089 Appendix A2–A3 already supplies their optical antecedent.

**Complete adjoint and zeros.** The incoming Green layer has derivative jump \(-\psi\). Its nonradiating part is represented by the entire shell Dirichlet eigenspace with both real boundary phase constraints. It does not exhaust radiating dual states. In fact the explicit off-root layer is \(iU_-\) in the shell and \(iE_{\rm in}F\) outside, and radiates. No eigenvalue simplicity follows.

At \(q=0\), the complete complex equation is still \(Kh=cF\). Globally, \(cF-Kh\in qC^\infty(\Gamma;\mathbb R)\) is necessary. The local algebraic test \(q=x^2+y^2, e=x\) has zero perpendicular projection and vanishes on the zero set, but \(e/q\) is not continuous. This is an algebraic countertest, not a realized scattering density. The separate smooth planar-patch construction in B supplies a physical \(q=0, |F|\ge1/2\) example: reflection fixes the inner ellipsoid and plane incidence, and the two specified ambient diffeomorphisms give a separated ball-like outer wall with normal \(\pm e_1\). Odd inner controls and outer transport vanish there. This does not extend to analytic walls, even controls, or finite nonlinear moves.

**Dependencies and limits.** The complete C069 outgoing/variational and shape-response proofs were read, including the full spherical DtN, Fredholm uniqueness, fixed-chart perturbation and rough-data arguments. The C065 foundation was also read. At an artificial sphere the correct total-field condition is \((\partial_r-\Lambda_{\rm out})U=(\partial_r-\Lambda_{\rm out})p\), with every mode. Kirsch's supplied extraction contains its complete Section 2 prose/proof but omits some displayed formula images; its theorem display is not independently visually authenticated in this packet. I therefore rely on the explicit local boundary differentiation and full C069 proof, not on a missing OCR formula or the lead's visual-check claim. GMS Definition 1.7 and the surrounding normal/source definitions agree with the setup; its numerical convergence theorems are not applied to MFS.

## 3. A: exact finite geometry versus executable diagnostics

The whole box, not just the numerical nodes, satisfies

\[
0.825\le R_-\le12.3,\quad2.3\le H=R_+-R_-\le5.5,
\quad |R_-'|\le29.7.
\]

These follow from \(P_2\ge-1/2\), \(|P_j|\le1\), and derivative bounds \(3,6,10\). The positive radial embeddings bound smooth ball-like solids with connected boundary and exterior, so the asserted SC/CB geometry is supported. Nonzero \(P_2\) coefficients are at least \(0.75\) and \(0.5\). If an axial sphere had polynomial radius of degree \(n\ge2\), \(R(t)^2-2ctR(t)+c^2-b^2=0\) would have an uncancelled term of degree \(2n\). This checks genuine nonsphericity, including shifted spheres.

For points on different rays, let \(s=|\omega-\eta|\), \(a=R_-(\omega)\), \(b=R_+(\eta)\). Then \(2.3\le|b-a|+29.7s\), while the squared Euclidean separation is \((b-a)^2+abs^2\), and \(ab\ge0.825(0.825+2.3)\). The resulting squared bound is

\[
\frac{43642500}{2830938000}>\left(\frac3{25}\right)^2;
\]

the integer cross-product margin is **1,798,120,500**. This is an all-point bound, not a mesh distance.

For the piecewise-linear coefficient path, \(\|\dot R_-\|_\infty\le2.05|\dot a|+6(|\dot\alpha|+|\dot\beta|+|\dot\eta|)\); add \(\sum|\dot g_j|\) for the outer radius. Normal speed is bounded by radial speed divided by \(k\). All 25 exact-decimal nodes are in the convex box. The exact cost upper bounds are

\[
6.988931913448226955/k<6.989/k,
\quad8.232070088141662065/k<8.233/k.
\]

**Required reproduction.** I created fresh `R2/reproduction01/code/` and `logs/`, copied only the immutable executable and optimization input, checked the output was initially absent, and ran the copied executable. It returned exit code 0. Code, input and output bindings are:

| Item | SHA256 |
|---|---|
| code, original = copy | `b8b1192ea921aedd794fa33e18ec2560c594b9927b0918dc4884fb47629d6206` |
| input, original = copy | `47de178f89491d493455c4bf316440c0fc19d19cf363421d902fe6cc8d68a259` |
| output, frozen = reproduced | `756494a5ac4835da803ccc30a202d78ff5c9b265115a1705d0ee09bf78c8a5f2` |

`REPRODUCTION_BINDINGS.json`, stdout, stderr and the output are retained there. The output is byte-identical. My separate `static_counterchecks.js` computed variation costs from the literal JSON geometry decimals, checked that all saved `z` decimal tokens round-trip unchanged through the author's JSON-number/string conversion, and obtained the same integers. Thus there is no hidden floating-to-decimal discrepancy for these inputs. This check is still geometry arithmetic only.

**Numerical inspection, no MFS rerun.** In `joint_mfs.js`, the real radius parameters determine source positions strictly inside the radial solid. Least squares solves coefficients against the fixed \(-e^{iZ}\); they are not extra physical controls. In `joint_second_phase_v2.js`, the four central-difference columns evaluate newly approximated inner fields at fixed old outer points. The normal formula is the correct radial-graph normal, and \(q\) differentiates that same inner approximate field. The projected sign and real recovery formula agree with the exact interface.

The saved values support only the stated diagnostics: full direction \(P_4\) change \(-1.9848063519\), outer speed maximum \(9.7838853913/k\), predicted sampled RMS \(0.5733776297\), and sampled full-step radial gap \(-2.0765693962/k\). At damping \(1/16\), saved RMS changes from \(0.9806659108\) to \(0.9379236730\), with sampled remainder RMS \(0.0135468656\). These are read from the bound log, not independently certified fields. The damped recovered wall is not the certified 25-node polynomial path.

Missing estimates include angular quadrature error, complete wall residual, solver error amplification, derivative/finite-difference error, all-angle normal-graph regularity and separation, and a nonlinear endpoint budget. A sampled minimum \(|q|\) does not control its whole-wall zeros. A QR diagonal ratio is not a condition-number bound. The saved flux diagnostics increase from roughly 336.38 to 390.66 while a sampled trace objective improves; even these flux values are uncertified. No enlarged optimization was run.

## 4. B: complete parallel-wall calculation and its conditional limit

The actual triaxial ellipsoid has semiaxes \((1,6/5,7/5)/k\), axis three parallel to \(d\). Its small outward parallel body is analytic, strictly convex, nonspherical, separated by exactly \(\delta\), and ball-like. Distinct support-axis lengths remain distinct after adding \(\delta\).

In normal coordinates, \(\Delta=\partial_t^2+H(t)\partial_t+\Delta_{\Sigma_t}\). Since the whole trace of \(U\) is zero at \(t=0\), its first three normal derivatives are

\[
U_t=a,\quad U_{tt}=-Ha,\quad
U_{ttt}=(H^2-H'-k^2)a-\Delta_\Sigma a=:b.
\]

The derivative of \(\Delta_{\Sigma_t}\) acting on the identically zero trace contributes zero here. Hence

\[
F_\delta=\delta a-\tfrac12\delta^2Ha+\tfrac16\delta^3b+O(\delta^4),
\quad q_\delta=a-\delta Ha+\tfrac12\delta^2b+O(\delta^3).
\]

The imaginary product at third order is \((1/6-1/2)\operatorname{Im}(\overline ab)\), giving the **positive** coefficient

\[
\operatorname{Im}(\overline{q_\delta}F_\delta)
=\frac{\delta^3}{3}\operatorname{Im}(\overline a\Delta_\Sigma a)+O(\delta^4).
\]

For fixed smooth real \(h\), \(K_\delta h=-ah-\delta\Lambda_0(ah)+O(\delta^2)\), so the perpendicular operator is \(-\delta\mathcal Ah+O(\delta^2)\), with

\[
\mathcal Ah=\operatorname{Im}(\overline a\Lambda_0(ah)),\qquad
\int_\Sigma h\mathcal Ah=\gamma\|(P_0[ah])^\infty\|_2^2.
\]

Radiation uniqueness gives \(ah=0\) when \(\mathcal Ah=0\). Actual-wall Cauchy uniqueness shows that \(a\) cannot vanish on an open patch; continuity then forces \(h=0\). This proves injectivity in the stated smooth real class, without a coercivity constant or surjectivity.

Under the explicitly assumed regular exact-Newton expansion in strong enough fixed norms, the order-\(\delta\) controls obey \(t_1=h_1-1\) and the projected next order forces \(\mathcal Ah_1=0\). Thus \(h_1=0,t_1=-1\). At the next order,

\[
\mathcal Ah_2=\frac13\operatorname{div}_\Sigma
\operatorname{Im}(\overline a\nabla_\Sigma a),\qquad
t_2=h_2-H/2.
\]

The coefficient \(1/3\), sign and curvature term are supported. Constant nonzero \(h_2\) is excluded by integrating the divergence and using the radiation form. Nonconstant \(h_2\) is not excluded or produced. Irregular controls with blowing-up derivatives are outside these expansions.

The independent scalar moment calculation gives \(\int b_\delta=\delta J+O(\delta^2)\), \(M_\delta=\delta^2J+O(\delta^3)\), with \(J=\gamma\|(P_0a)^\infty\|^2>0\). Thus a real constant outer speed compensates that moment. It demonstrates why the inner-only obstruction cannot be promoted to a joint obstruction.

For the conditional **finite straight-normal unit update**, both new walls are graphs over the same reference surface. Their signed difference is exactly \(\delta+t_\delta-h_\delta=-H\delta^2/2+O(\delta^3)\). Uniform C1 remainders and \(H_{\min}>0\) imply reversed nesting for small \(\delta\), making the formerly outer-wall evaluation inside the new inner solid illegal. For fixed \(0<\tau<1\), however, the gap is \((1-\tau)\delta-\tau H\delta^2/2+O(\delta^3)>0\). No damped obstruction follows. Existence of the direction, useful norms, nonlinear reduction and a positive limiting gap are all unproved.

The remote-wall estimate was also checked: the three plane/scattered error terms give \(\operatorname{Im}(\overline qF)\le-k\beta/2\) on its selected cap and \(|q|\le9k/8\), leading to the stated \(4\beta/9\) constant. Its bounded-background and distant-wall quantifiers do not cover general nonremote pairs.

## 5. C: overlap, hidden fluid, source projection and old contact applicability

**Actual topology.** For the unscaled bowls \((r-R)^2<a^2(c-\sigma t)\), at \(r=R,t=0\) both inequalities are strict. Thus the materials have open overlap. They are neither disjoint obstacles nor a strict-nesting pair. The stereographic substitution

\[
t=\frac{|y|^2-1}{1+|y|^2},\quad
v=\sqrt{1-c}\,y,\quad
w=\sqrt{1+|y|^2}(r-R)/a
\]

gives \(|v|^2+w^2<1+c\), a smooth closed-ball certificate on the whole material. Reflection gives the other bowl. Positivity of the radial multiplier preserves topology and component counts, with no need for smoothness at the origin because the materials avoid it.

The union on each ray is the single interval bounded by \(s(\omega)[R\pm a\sqrt{c+|t|}]\). Its complement consists precisely of unbounded \(E\) and bounded \(H\), both connected. The two physical boundaries meet along two closed curves, with no common open wall. On equal-data hypotheses the fields agree only in \(E\).

For \(\Omega=\operatorname{int}(\mathbb R^3\setminus E)\), \(V=\Omega\setminus\overline{D_1}\) is actual fluid for one field and includes hidden fluid. Its boundary consists of own-wall pieces and exposed opponent pieces where a zero trace follows by limits from \(E\). Hidden-facing opponent patches in \(G_1\) are interior to this comparison region, not illicit extra zero walls. The continuous zero-boundary \(H^1\) function belongs to \(H^1_0(V)\) by the supplied truncation argument, even with seams. Its zero extension is an energy device; it is not homogeneous continuation through material.

**Character/source calculation.** The finite cyclic projection has infinite rank and retains every \(m=\ell+jN\). Zero extension and Parseval give \(\int|\nabla w|^2\ge q_\ell^2B^{-2}\int|w|^2\). Under exact common symmetry, Helmholtz energy forces the sector to vanish when \(q_\ell>kB\). The nonaxial plane has a nonzero Bessel coefficient in each character and fixed nonzero modulus along a suitable line parallel to the axis. It cannot equal an outgoing \(O(1/r)\) field. These facts reconstruct the scoped nonnested theorem; they do not supply arbitrary nonsymmetric uniqueness.

For \(N=12,\ell=6\), all retained positive orders \(6+12j\) have \(i^n=-1\), giving \(P_6p=-2\sum_{j\ge0}J_{6+12j}(1)\). Alternating-series bounds give \(2J_6(1)>3/71680\). Also \(kB<231/40<6\). This is a source bound, not a far-field residual lower bound. The real cosine/sine wall velocities generate the two products displayed in C's attempt record; they cannot both have zero character-six forcing if the actual character-five and -seven densities are nonzero. That proves only a forced channel, without its quantitative complete response or correction cost.

The complete historical T002 B proof already supplies the character inequality and nonoutgoing source mechanism for nesting. C's filled-envelope comparison is a scoped extension, not a new character method. Borges–Lai Theorem 3.1 (arXiv:2005.01541v1) was read with its definitions and complete proof. Its statement is a continuous-axis/nonaxial-incidence uniqueness antecedent; its raw-complement equality sentence is not valid evidence of equality in hidden fluid. Current C explicitly avoids relying on that sentence. The complete phase059 proof supplies its own differently scoped continuous-rotation argument.

**C033 application, reconstructed from its full proof.** The pinned C033 hash is

```text
afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c
```

I checked its finite-order lemma rather than importing the angle assertion by label. For the harmonic lift, its weighted identities give the boundary term with the stated plus sign. Moving the center inward by \(Ar^2\) makes \((x-y)\cdot\nu\ge0\) over the relevant graph. The weight comparisons yield a dyadic doubling bound with a finite product \(\prod(1+CAr_j)\), excluding infinite-order boundary vanishing. The no-tangent-sheet and exposed-set arguments retain accessibility through \(E\). At a transverse exposed contact, the actual common finite jet has a nonzero harmonic homogeneous leading polynomial vanishing on both tangent planes. Its highest intersection-axis coefficient is a two-dimensional harmonic homogeneous polynomial, so the plane angle is rational times \(\pi\). Continuity makes it constant on each connected exposed intersection circle. This argument does not require analytic physical walls or equality in \(H\).

For C's outer equatorial contact, \(r=s(0,\phi)r_0\), \(r_0=R+a\sqrt c\). Increasing radius accesses \(E\); the inner contact bounds \(H\) and is not used. Directly differentiating the defining functions gives

\[
\nabla f_\sigma=A[e_r-(s_\phi/s)e_\phi]+\sigma Be_t,
\quad A=2a\sqrt c/s,\quad B=a^2/(sr_0),
\]

so the intersection is transverse and

\[
\tan(\theta/2)=\frac{a}{2r_0\sqrt c\sqrt{1+(s_\phi/s)^2}}.
\]

For \(s=1+0.1\cos12\phi\), the ratio is zero at an extremum and nonzero elsewhere, hence the angle varies. Multiplication by \(1+\delta\cos\phi\), \(|\delta|<1\), retains the nonzero order-12 coefficient and the same conclusion. The complete stated corrugated and first-harmonic families therefore fail C033's necessary contact condition, for any incidence direction.

For the axial un-corrugated pair, \(\tan(\theta/2)=1/(4\sqrt2+1)\). Independently,

\[
2\cos\theta=\frac{480+8\sqrt2}{257},\qquad
257X^2-960X+896=0.
\]

The discriminant is exactly 512 and the primitive quadratic is irreducible. A rational multiple of \(\pi\) would make \(2\cos\theta\) an algebraic integer via the monic recurrence for \(z^n+z^{-n}\), impossible for this primitive irreducible polynomial with leading coefficient 257. The irrational exposed angle excludes this axial pair as well. This is an old-result application, not a new C099 carrying theorem.

The axial identity \(\Delta f=2O_Jf_c+2iE_Jf_s\) and norm \(4(\|O_Jf_c\|^2+\|E_Jf_s\|^2)\) are correct: odd/even observation subspaces are orthogonal, so the two actual channels cannot cancel by a phase choice. The last saved MFS holdout maxima are about 0.06973 and 0.01462 and its QR diagonal ratio is about \(1.20\times10^8\); these remain diagnostics. Improving their numerics cannot evade the exact contact exclusion.

## 6. Errors, qualifications and countertests

1. **Already corrected literal error:** A `PROOF.md:13` contains `P2(t)>==-1/2`. It is not a valid written inequality. `PACKET01_ERRATA.md:4` explicitly corrects it to `>=`; the reconstructed arithmetic uses that correction. The six-versus-seven active-face count is likewise explicitly corrected. No original was changed by R2.
2. **Minor unresolved wording:** B `PROOF.md:156` says “The nonzero constant residual persists.” The construction proves a nonzero residual on the patch, not a spatially constant residual. Indeed constant complex Cauchy value together with its zero transverse normal derivative would locally force the corresponding cosine solution and contradict the specified plane at infinity. Suggested lead correction: delete “constant,” or say “the nonzero residual of this fixed pair.” The actual B3 obstruction needs only \(|F|\ge1/2\) and is unaffected.
3. **Quadrature/PDE qualification:** C `AXIAL_FINAL_ATTACK.md:54` is exact for a finite linear combination of the displayed *exact ring integrals*. It must not be read as proving that the meridional quadrature evaluator, rotationally extended, is an exact axisymmetric Helmholtz field. A finite fixed polygon of point sources is a genuine three-dimensional outgoing solution but generally not continuously axisymmetric; rotating the polygon with the evaluation point is a different function. Moreover C's far-field code uses the continuous-ring Bessel formula, so the polygon interpretation does not make all saved quantities one exactly certified field. The packet already labels the results uncertified and identifies missing angular quadrature bounds; retain that distinction or qualify the sentence. This is not a finding that the ideal MFS ansatz violates Helmholtz.
4. **Superseded eligibility claim:** C's old axial heading “Actual surviving geometry” and the earlier symmetry-breaking continuation arrow cannot survive the C033 scope check. The packet's additive correction explicitly withdraws that meaning. Absence of a high-character obstruction was not evidence of geometric eligibility. This is a concrete route exclusion, separate from the missing numerical error certificate.
5. **Historical source overreach not imported:** Borges–Lai's proof says equal far fields identify fields throughout the complement of the union. The available argument only gives its unbounded component. The packet recognizes this and supplies the filled-envelope proof; importing the raw sentence would be unsupported. I do not promote the historical label to repair it.
6. **Chronological geometry wording:** A `RESULT.md:20` says “All trial paths stay in a box.” Read literally across the later joint addendum this is false: its recorded unit direction leaves the box, and its damped outer graph has only sampled checks. The claim is supported for the original 25-node polynomial path. `FINAL_AUTHOR_BOUNDARY.md` and `JOINT_SECOND_PHASE_TEST.md` explicitly separate that path from the later test; downstream summaries must preserve the qualifier.
7. **Inference countertests:** fixed-outer optical nonmembership does not forbid joint controls (the parallel-family moment escapes); injectivity of \(\mathcal A\) does not prove range membership; projected phase plus zero-set values does not prove smooth real divisibility; undamped reversal does not exclude damping; exact geometry arithmetic does not validate an MFS trace or a matched endpoint. These are distinct gates, not interchangeable negative verdicts.

The later final summaries govern the earlier author drafts as the README specifies. The supporting B and C files do contain complete scoped author arguments; it would be inaccurate to say there are no complete subsidiary proofs at all. What is absent is a **selected new carrying result** closing the declared target/control boundary. The packet supplies no service request or service return, and no accepted or rejected complete terminal candidate was found in the reviewed object. R2 did not query a service or global database and does not certify absence outside this object.

## 7. Evidence classification and one first unsupported arrow

| Evidence | Boundary finding |
|---|---|
| A full-box topology, nonsphericity, separation and exact decimal path | Supported scoped geometry; exact arithmetic reproduced |
| Actual source, adjoint, optical and divisibility calculations | Supported scoped derivations; no real inverse supplied |
| B scalar parallel-family escape | Supported necessary-moment test; not full attainability |
| B third-order equation and unit-step reversal | Supported conditional calculation with explicit regularity assumptions |
| C nonnested filled-envelope/finite-character proof | Supported scoped author argument extending an old mechanism; not general uniqueness |
| C concrete bowls/contact calculations | Supported applications of complete old C033; stated candidates excluded |
| Optical means/chords and continuous/finite symmetry methods | Duplicate antecedents or scoped extensions, not newly accepted bridges |
| All MFS fields, derivatives, phase steps and far-field digits | UNCERTIFIED numerical diagnostics |
| Original CB and SC targets | Unproved here; no status promotion |

**One first unsupported arrow:** an admissible actual finite pair not already excluded by the applicable geometry gates **→** attainable complete source-specific second-phase correction by joint real controls, with full-response error and nonlinear cost bounds yielding a smooth distinct positive-gap endpoint.

The packet does not supply this implication. This formulation describes the missing arrow of the researched construction route, not a necessary characterization of every possible future existence or uniqueness proof. No new research branch, carrying theorem, verifier request or automatic continuation is proposed by this audit.

## 8. Reproducibility and return state

The only frozen executable run was the byte-identical A geometry script under fresh `R2/reproduction01/`; neither the packet nor original author directories were executed in place. For another reproduction, create another fresh directory under R2 with `code/` and `logs/`, copy those same two bound inputs, leave the output absent, and run `node <fresh>/code/exact_geometry_cost.js`. Its overwrite guard must remain intact. Compare the resulting hash with the value above.

`static_counterchecks.js` performs independent literal-decimal arithmetic and selected saved-log inspection without importing or executing MFS code. Its exact and diagnostic outputs are separated in `STATIC_COUNTERCHECKS.json`. `audit_io.js` records reads and verifies the manifest. The initial Python helper invocation returned exit 1 without output because an available working Python runtime was not established; no package was installed and the successful audit used Node. This operational probe has no mathematical meaning.

All R2-owned requests have returned; no child, background computation, review request or verifier request is pending. Global Goal and other-role status remain unqueried/UNKNOWN. R2 returns normally to the lead. Root alone owns Goal pause, archive and any downstream decision.
