# Creeping-wave constants and normalization: primary-source audit

sub3, 2026-10-21. Advisory literature report; no fact submission or new transfer theorem. The fixed problem and current expert guidance were read. This continues [the completed two-path source audit](two_phase_creeping_source_audit.md); its retrieval work is not repeated. The books below are external sources, not accepted project facts.

**Result.** The exact Russian books cited by Zayaev–Filippov are publicly readable and now saved locally. They determine the outgoing Airy normalization, the complex first zero, the curvature action, and explicit formal excitation coefficients. They do **not** supply the missing quantified, coefficient-one plane-wave remainder theorem in the passages read. The printed negative curvature power has strong internal evidence against it, but no documented correction was found. A separate frequency-power discrepancy in the printed leading coefficient remains unresolved.

## 1. Sources and notation

**BB72:** V. M. Babich and V. S. Buldyrev, *Асимптотические методы в задачах дифракции коротких волн. Метод эталонных задач*, Nauka, 1972. [Public original](https://eqworld.ipmnet.ru/ru/library/books/BabichBuldyrev1972ru.djvu); [saved original](../papers/babich-buldyrev-1972-eqworld.djvu), [searchable text](../papers/babich-buldyrev-1972-eqworld.txt). This is reference [3] in ZF84.

**BK74:** V. M. Babich and N. Ya. Kirpichnikova, *Метод пограничного слоя в задачах дифракции*, Leningrad University, 1974. [Public original](https://eqworld.ipmnet.ru/ru/library/books/BabichKirpichnikova1974ru.djvu); [saved original](../papers/babich-kirpichnikova-1974-eqworld.djvu), [searchable text](../papers/babich-kirpichnikova-1974-eqworld.txt). This is reference [4] in ZF84, explicitly cited for its Friedlander–Keller waves. The English translation is *The Boundary-Layer Method in Diffraction Problems* (1979), DOI [10.1007/978-3-642-88391-0](https://doi.org/10.1007/978-3-642-88391-0); the translation's body was not read.

**ZF83/ZF84:** the already retrieved Russian originals [1983](../papers/zayaev-filippov-1983-creeping-gdz.pdf) and [1984](../papers/zayaev-filippov-1984-friedlander-keller-gdz.pdf). Page numbers below are printed pages. ZF84's [MathNet record](https://www.mathnet.ru/znsl4071) identifies the original and translation.

Use \(K>0\) for Helmholtz frequency, \(s\) for actual boundary arclength, \(\rho(s)>0\) for radius of curvature, and \(c(s)=1/\rho(s)\) for curvature. The book's symbol \(c_0\) is **wave speed**, not this curvature. Formulas below specialize the books' planar homogeneous Dirichlet problem to speed one. They concern a smooth strictly convex wall and shadow rays; they do not change the fixed project's admissible geometry.

## 2. Exact outgoing Airy branch and creeping action

BB72, Appendix 1, [p.412](../papers/babich-buldyrev-1972-pages/page-412.png), (Д1.5), defines

\[
w_1(z)=\frac1{\sqrt\pi}\int_{\mathcal L_1}
                 e^{zt-t^3/3}\,dt,
\qquad
\mathcal L_1:\ \infty e^{-2\pi i/3}\longrightarrow0\longrightarrow+\infty.
\tag{A1}
\]

Its companion \(w_2\) uses the contour starting at \(\infty e^{2\pi i/3}\). BB72 pp.413–414, (Д1.9)–(Д1.10), (Д1.13), give

\[
v(t)=\frac{w_1(t)-w_2(t)}{2i}
     =\frac1{\sqrt\pi}\int_0^\infty\cos(ty+y^3/3)\,dy,
\qquad
w_1(te^{-2\pi i/3})=2e^{i\pi/6}v(t).
\]

Thus the conversion to the ordinary Airy convention is

\[
v(t)=\sqrt\pi\,\operatorname{Ai}(t),\qquad
\boxed{w_1(z)=2\sqrt\pi\,e^{i\pi/6}
             \operatorname{Ai}(e^{2\pi i/3}z).}
\tag{A2}
\]

This conversion follows from the displayed integral definitions; it does not replace the outgoing root by a real root. BK74 ch.3 §3, p.44, (3.3)–(3.5), selects this solution by decay under limiting absorption, with \(n>0\) on the exterior side and

\[
w_1(-\nu)\sim \nu^{-1/4}e^{i\pi/4}
                  e^{(2i/3)\nu^{3/2}},\qquad \nu\to+\infty.
\tag{A3}
\]

BB72 [p.418](../papers/babich-buldyrev-1972-pages/page-418.png) and BK74 [p.45](../papers/babich-kirpichnikova-1974-pages/scan-46.png), (3.9), locate the zeros on \(\arg z=\pi/3\). If \(t_1>0\) is the smallest positive number with \(\operatorname{Ai}(-t_1)=0\), then

\[
\boxed{z_1=t_1e^{i\pi/3},\quad
\Re z_1=t_1/2,\quad \Im z_1=\sqrt3\,t_1/2.}
\tag{A4}
\]

BB72's printed table gives \(t_1=2.33811\ldots\). The books sometimes number modes starting at zero; \(z_1\) here always denotes ZF's first zero, by smallest modulus. The roots are simple: BK74 p.37 explicitly uses the absence of multiple Airy roots. Consequently \(w_1'(z_j)\ne0\). This also follows from uniqueness for the Airy ODE. No numerical calculation was used.

For an oriented creeping arc \(s_0\to s\), set

\[
S(s_0,s)=\int_{s_0}^{s}\rho(u)^{-2/3}\,du
        =\int_{s_0}^{s}c(u)^{2/3}\,du.
\]

The first-mode factor is

\[
\boxed{
e^{iz_1(K/2)^{1/3}S}
=e^{-[\sqrt3t_1/2^{4/3}]K^{1/3}S}
 e^{i[t_1/2^{4/3}]K^{1/3}S}.}
\tag{A5}
\]

Precise source locations: BB72 ch.10 p.313, (3.3); BK74 ch.3 p.51, the matching formula immediately before p.52; BK74 ch.5 p.100. These give both the attenuation and the subleading phase. The action is a source-level input beyond an unspecified exponential upper estimate. It does not by itself bound a phase determinant of the complete current.

## 3. Which leading constant is fixed, and by what normalization?

### 3.1 An arbitrary outgoing creeping mode has an arbitrary coefficient

BK74 ch.3 p.45, (3.10), has a free constant \(C\); p.52 retains \(C_p\) in the continued outgoing wave. Selecting \(w_1\) only fixes radiation. A physical excitation coefficient is fixed later by matching the incident wave at tangency, not by radiation or the Airy zero alone.

### 3.2 Normalized Green mode in BB72

BB72 ch.10 p.303, (1.1), uses \((\Delta+K^2)G=-\delta\), zero Dirichlet trace and outgoing limiting absorption. In its chosen normalization of \(u_p^\pm\), pp.317–318, (4.4)–(4.6), give

\[
A_p=\frac1{2i[w_1'(z_p)]^2},\qquad
\Gamma_p(M_0,M)=
\frac{u_p^-(M_0)u_p^+(M)}
     {2i(K/2)^{1/3}[w_1'(z_p)]^2},\quad s\ge s_0.
\tag{C1}
\]

The product is reversed for the opposite orientation. Here \(\Gamma\) is the Green function on the unfolded boundary; it is not already the complete closed-obstacle Green function. BB72 pp.320–321, (4.10)–(4.14), periodizes it, retaining both orientations and additional turns. A single term of (C1) must not replace that complete response.

The absolute coefficient \(A_p\) is fixed by comparison with the circle in the book's formal construction. It is nonzero because \(w_1'(z_p)\ne0\). **It is not the unnamed “const” in ZF84 (1.5): the fields and mode normalizations differ.** BB72 p.304 explicitly describes the chapter's constructions as formal; the general construction is assumed on pp.312–314. Its formulas are useful normalization evidence, not an independent rigorous remainder theorem.

The leading part of BB72 [p.319](../papers/babich-buldyrev-1972-pages/page-319.png), (4.8), is especially useful. Let \(M_0=(s_0,n_0)\) lie in the boundary layer, let the tangency from the shadow point \(M\) have arclength \(\sigma\), and let \(r>0\) be its outgoing tangent distance. Put \(\nu_0=K^{2/3}n_0\). In the same normalization,

\[
\begin{split}
\Gamma_{p,\mathrm{lead}}(M_0,M)
={}&\frac{e^{-i\pi/4}}{\sqrt{2Kr}}
\left(\frac{\rho(\sigma)}{\rho(s_0)}\right)^{1/6}
\frac{w_1\!\left(z_p-(2/\rho(s_0))^{1/3}\nu_0\right)}
     {[w_1'(z_p)]^2}\\
&\times e^{iK(\sigma-s_0+r)+iz_p(K/2)^{1/3}S(s_0,\sigma)}.
\end{split}
\tag{C2}
\]

The actual printed formula includes additional phase and Airy-argument terms. (C2) deliberately displays only its leading formal term. The paragraph introducing (4.8) explicitly allows the exterior point to be arbitrarily far away. For two exterior points, p.320, (4.9), displays the leading amplitude

\[
\frac{[\rho(\sigma_0)\rho(\sigma)]^{1/6}}
 {2^{1/3}K^{2/3}\sqrt{r_0r}\,[w_1'(z_p)]^2},
\tag{C3}
\]

with optical phase \(K(r_0+r+\sigma-\sigma_0)\) and the action along \(\sigma_0\to\sigma\). These formulas explicitly retain the source-distance factors.

### 3.3 Incident-wave excitation in BK74

BK74 ch.5 §8, [p.100](../papers/babich-kirpichnikova-1974-pages/scan-101.png), gives a matched coefficient, rather than the arbitrary \(C_p\) of ch.3. Let \(C\) be the incoming tangency, \(s=0\) there, \(a(C)=u_0(C)\) the incident leading amplitude. The book sets the incident eikonal to zero at \(C\), p.75. With speed one, its near-wall deep-shadow formula specializes to

\[
\begin{split}
u_{p,\mathrm{lead}}(s,n)
={}&-2i\sqrt\pi\,a(C)
\left(\frac{\rho(C)}{\rho(s)}\right)^{1/6}
\frac{w_1\!\left(z_p-(2/\rho(s))^{1/3}K^{2/3}n\right)}
     {[w_1'(z_p)]^2}\\
&\times e^{iKs+iz_p(K/2)^{1/3}S(0,s)}.
\end{split}
\tag{C4}
\]

This is one incident tangency, one oriented path and one Airy mode of the **total field**. Its excitation coefficient is nonzero when \(a(C)\ne0\), \(0<\rho(C),\rho(s)<\infty\), and the stated regular ray geometry applies. The field term vanishes on the wall, as required by Dirichlet; its formal normal-current coefficient does not. A unit plane wave has nonzero incident amplitude, but its omitted phase at \(C\) must be restored as \(e^{iKd\cdot C}\). This is a convention conversion for the formal source formula, not a proof that it approximates the actual normalized current with the desired error.

BK74 p.100, (8.1), also gives the continued outgoing coefficient with the geometric spreading factor \(\sqrt{c(\tau,\alpha)/J(\tau,\alpha)}\). Immediately below it the authors explain an apparent discrepancy with BB72 ch.12 (7.12) by **different normalizations of \(J\)**. That is a documented normalization comment. It is not an erratum for ZF84, and it does not resolve the frequency power in ZF84 (1.5). BB72 ch.12's surface/geodesic formula is not imported as a planar coefficient here.

### 3.4 A separate unresolved frequency-power mismatch

ZF84 [p.50](../papers/zayaev-filippov-1984-pages/p50-detail.png), (1.4)–(1.5), visibly prints

\[
\Phi_3^\pm=r^{-1/2}q^\pm e^{iK(\alpha+r)},\qquad
q^\pm=\mathrm{const}\,K^{1/2}
e^{iz_1(K/2)^{1/3}\int_0^\alpha c^{2/3}+O(K^{-1/3})}
[1+O(K^{-2/3}r^{-2})].
\tag{C5}
\]

For comparison only, differentiating the **displayed leading term** (C2) in the exterior-increasing normal coordinate at \(n_0=0\) gives its formal coefficient

\[
-\frac{2^{-1/6}e^{-i\pi/4}K^{1/6}}{\sqrt r\,w_1'(z_p)}
\rho(\sigma)^{1/6}\rho(s_0)^{-1/2}
e^{iK(\sigma-s_0+r)+iz_p(K/2)^{1/3}S(s_0,\sigma)}.
\tag{C6}
\]

This is normalization bookkeeping on a formal term, **not differentiation of an established error estimate**. The \(K^{1/6}\) comes from \(K^{-1/2}\) in (C2) and the \(K^{2/3}\) normal Airy scale. It differs from the printed \(K^{1/2}\). Green or normal sign changes cannot change this power. No inspected source specifies a hidden \(K^{-1/3}\) in ZF's “const”, nor was a correction located. Accordingly (C6) is a precise diagnostic, not a corrected quotation of (C5). One cannot yet identify an exact \(K\)-independent, shape-dependent ZF “const” from these passages alone.

## 4. Green sign and normal orientation

Let \(\nu\) point from the obstacle into its exterior, and let \(n_\Omega=-\nu\) be the outward normal of the exterior domain. The convention ledger is:

| Source/object | Equation or normal convention actually read |
|---|---|
| BB72, p.303 (1.1), and unfolded kernel p.317 (4.3) | \((\Delta+K^2)G_-=-\delta\); outgoing limiting absorption |
| BK74, p.44 | \(n>0\) is the exterior side; normal Airy variable increases with \(n\) |
| ZF83, p.48 (1.1); ZF84, p.52 (1.14) | \((\Delta+K^2)G_+=+\delta\), zero Dirichlet trace, outgoing radiation |
| ZF84, p.49 (1.1) | Boundary-source kernel \(\Phi\) has positive boundary Dirac trace |
| ZF83, p.50 (1.7); ZF84, p.58 (3.7) | Printed identity \(\Phi(M,\xi)=\partial_{n_\xi}G_+(\xi,M)\) |
| DGS07, pp.474–475, §2 and p.496 | Free kernel \((i/4)H_0^{(1)}(K|x-y|)\); current uses the normal outward from the scatterer |

Thus \(G_+=-G_-\). In invariant notation the positive-trace Poisson kernel is

\[
P(M,\xi)=\partial_{\nu_\xi}G_-(\xi,M)
         =-\partial_{\nu_\xi}G_+(\xi,M)
         =\partial_{n_\Omega,\xi}G_+(\xi,M).
\tag{N1}
\]

This sign conversion is Green-identity bookkeeping. It identifies the convention under which ZF's printed identity agrees with its positive trace. ZF introduces \(n\) as normal distance but the inspected defining passages do not explicitly reconcile the derivative orientation in (3.7) with that distance coordinate. **Do not equate ZF's printed \(\partial_nG_+\) with the project's exterior-increasing derivative without this sign check.** The record supports a conditional convention interpretation, not a claim that the authors explicitly stated it. No pressure-sign conclusion is taken from this audit.

## 5. The printed \(c^{-2/3}\): evidence and status

ZF84 [p.51](../papers/zayaev-filippov-1984-pages/page-03.png), (1.11), really prints

\[
\lambda_{0,\mathrm{print}}=
\exp\left[-\Im z_1(K/2)^{1/3}
                 \int_0^{\alpha_M}c(u)^{-2/3}\,du\right].
\tag{W1}
\]

The exact conflicting passages are:

| Passage | Curvature power and role |
|---|---|
| ZF84 p.50, (1.5), (1.6) | \(c^{2/3}\) in both outgoing and near-wall complex phases |
| ZF84 p.52, (1.15) | \(c^{2/3}\) in the scaled boundary arc |
| ZF84 p.55, (2.17)–(2.19) | \(c^{2/3}\) in the proof's exponential majorant; specifically \(\Psi_M=-\Im z_1(K/2)^{1/3}\int_0^{\alpha_M}c^{2/3}\) in (2.19) |
| ZF84 p.57, (3.4) | \(c^{2/3}\) in the two-point near-wall Green phase |
| ZF83 p.51, (1.15) | \(I(M,\xi)=\int_0^s c^{2/3}\,ds\) in the weighted norm |
| ZF83 p.63, (5.11) | The analytic-approximation weight again uses the approximating curvature to power \(2/3\) |
| BB72 / BK74, locations in §2 above | \(\rho^{-2/3}=c^{2/3}\) in the creeping action |

**Internally supported interpretation:** the weight used by the ZF84 attenuation proof is \(e^{\Psi_M}\), with positive curvature power, consistent with (A5) and the 1983 mechanism. A radius/curvature relabeling cannot explain the isolated negative power: the same paper defines \(c=1/\rho\), uses the same arclength, and explicitly writes (2.19). This is strong evidence of a typographical error in (1.11).

**Documentation limit:** no original erratum or inspected translation correcting (1.11) was found. The English 1986 translation's corresponding equation remains unread. Therefore cite both the printed formula and this proof-based interpretation; do not present \(c^{2/3}\) as a documented publisher correction. This conclusion neither repairs the separate \(K^{1/2}\) issue nor proves shape-uniform remainder constants.

## 6. Source distance and coefficient-one normalization

For the free kernel \(g_-(x,y)=(i/4)H_0^{(1)}(K|x-y|)\), a source at \(y_R=-Rd\) has, for fixed \(K\) and bounded \(x\), the normalization

\[
g_-(x,y_R)\sim b_R e^{iKd\cdot x},\qquad
b_R=\frac{e^{iKR+i\pi/4}}{\sqrt{8\pi KR}},\qquad
a_R=b_R^{-1}=\sqrt{8\pi KR}\,e^{-iKR-i\pi/4}.
\tag{D1}
\]

The constant is the usual Hankel leading term, [DLMF (10.17.2), (10.17.5)](https://dlmf.nist.gov/10.17#E5), combined with DGS07's explicit \(i/4\) convention. For \(g_+=-g_-\), the unit-incident normalization is \(-a_R\). Equation (D1) is only free-source bookkeeping; it asserts no scattering-error limit or interchange with \(K\to\infty\).

If \(E_R\) denotes the finite-source error, the quantity needed after normalization is \(a_RE_R\). A bound merely uniform in \(R\) of the printed form

\[
|E_R|\le C K^{-N_1}\lambda_0
\]

does not control that quantity as \(R\to\infty\). It must retain at least the appropriate \(R^{-1/2}\) decay, with its frequency normalization tracked; for example an explicit \(b_R\)-scaled error would survive multiplication by \(a_R\). This is the missing factor question, not a claimed failure of the physical limit.

The exact source audit gives the following answer:

* **Formal leading waves:** yes. BB72 (4.8)–(4.9), reproduced as (C2)–(C3), retain \(r^{-1/2}\) and \((r_0r)^{-1/2}\). ZF84 (1.4) also retains \(r^{-1/2}\) in the leading outgoing wave.
* **Printed rigorous additive error:** no source-distance factor is displayed in ZF84 Theorem 2, (1.13), \(\Phi=\Phi_3^++\Phi_3^-+O(K^{-N_1}\lambda_0)\). Its inspected proof endpoints (2.11), p.54, and (2.31), p.57, likewise state powers of \(K\) times the exponential weight without \(r_M^{-1/2}\). The narrow-ray discussion (2.29)–(2.31) acknowledges omitted algebraic details; it does not state the required normalized error estimate. These observations do not rule out refining that proof.
* **Explicit later uniformity assertion:** DGS07 Remark 6.6, p.504, calls the ZF error “uniform” in source location and invokes remote, magnified sources to obtain its plane-wave result. Its Corollary 5.3 discussion, p.496, points to Babich–Dement'ev–Samokish–Smyshlyaev, §A.2, for that procedure. The remark gives no formula for the distance-scaled complex remainder needed here. The cited §A.2 was not accessible in this bounded reading; see the exact unread entry below. DGS07's established upper estimate is not repeated or upgraded.

**Shape-family uniformity:** ZF84 pp.52–53, (1.19)–(1.20), assumes analytic curvature extended into a strip \(\Im s=O(1)\) with \(c(s)=O(1)\) for its first proof stage. ZF83 §5, especially p.63, controls analytic approximants in a shrinking strip and gives the finite-smoothness reduction. Neither inspected statement quantifies common remainder constants over a compact analytic shape family. Common strip bounds, positive curvature, admissible ray margins and the correction-operator constants would have to be tracked. The sources do not state that compactness alone pays those dependencies. Max's W7 report separately says its uniformity is for compact scaling/rotation/phase transformations, not an arbitrary infinite-dimensional analytic shape class; this audit does not enlarge it.

## 7. Remaining interfaces for W

1. **Exact theorem normalization:** reconcile the named formal waves in ZF84 with (C1)–(C6), including \(K^{1/2}\) versus \(K^{1/6}\), the boundary Dirac normalization and the Green/normal sign. Keep the \(c^{-2/3}\) transcription and proof-based interpretation visibly separate.
2. **Normalized complex remainder:** obtain the source-distance factor and the required joint bounds in source position, frequency and the actual shape/parameter family. The formal coefficients and DGS's source-uniformity assertion do not alone state this theorem.
3. **Complete-current phase control:** retain both shadow paths, their incident phases and the true complete source. Nonzero single-path coefficients do not exclude cancellation or give a smallest real two-phase cap Gram eigenvalue. No lower phase bound, growing-weight pressure sign, or closure of \(S<\sigma<AK\) is claimed here.

The new usable source content is (A1)–(A5), (C1)–(C4) and the explicit convention ledger. The actual transfer and pressure questions remain max's task; the original-μ and singular-balance tasks are untouched. No fixed-σ interval proof or C093–C095 argument was replayed.

## 8. Full reading and access ledger for this continuation

This is the ledger of this bounded constants audit. The earlier Russian-article retrieval ledger remains in [the previous report](two_phase_creeping_source_audit.md); its failed routes and full-paper reads were not repeated.

| Item | Reading/access performed and what remains unread |
|---|---|
| Project context | Fixed `PROBLEM.md`; current `expert_guidance/GUIDANCE.md` (including its current history/version notes); relevant operator reporting preference. No worker-local memory read. |
| Max | `worker_report/max/20261021T125607Z.md`, including source import, family-uniformity limitation and unverified W7/growing-interval gap. No draft, worker memory, or sibling proof reproduced. |
| Previous sub3 report | Entire `two_phase_creeping_source_audit.md`, including prior retrieval ledger. Used as the completed baseline; original PDFs reused locally. |
| BB72 retrieval | Exact-title/author searches led to the [EqWorld PDE book catalogue](https://eqworld.ipmnet.ru/ru/library/mathematics/pde.htm). Public original DjVu downloaded once, validated as a multipage DjVu, text extracted once. Catalogue HTML saved as `eqworld-pde-source-index.html`. |
| BB72 ch.10 | Read the setup/formal-status discussion on pp.303–304 and the targeted construction/normalization passages pp.312–321. Visually checked pp.303–304, 313, 316–321. The full chapter, intervening special-case derivations and all higher corrections were not re-proved. Saved page images are in `babich-buldyrev-1972-pages/`. |
| BB72 Appendix 1 | Read the Airy definitions/rotation formulas pp.412–414, the zero discussion pp.417–418; visually checked pp.412–414 and 418. Formula provenance comes from these scans, not OCR alone. Page 413's image is `babich-buldyrev-1972-page413.png`. |
| BB72 ch.12 cross-reference | Read p.408, (7.12)–(7.13), and the accompanying interpretation solely to locate BK74's geometric-spreading normalization comment. No 3D geodesic diffraction coefficient imported. Rendered pp.405–407 were not used as read evidence. |
| BK74 retrieval | The same EqWorld catalogue publicly links the exact 1974 Russian book. Original DjVu downloaded once, validated; text extracted once. English Springer book record consulted for version identity; attempted public book/PDF access did not supply its body. Russian original supplies the equations used here. |
| BK74 ch.3 | Read §3–§5, pp.44–52, for outgoing selection, the arbitrary constant and continuation/matching; visually checked pp.44–45 and 51–52. Read the explicit simple-root observation p.37 in extracted text. |
| BK74 ch.5 | Read the incident-wave setup/matching in §§1–3, pp.75–81 and 84–86, and the summarized leading formulas p.100; read the residue-recovery discussion p.103 in extracted text. Visually checked the relevant setup and summary pages, especially pp.75 and 100. This is targeted reading, not a claim to have read the entire book. |
| BK74 dimensional exclusion | The ch.6 opening, p.104, concerns a point source in three dimensions; it was recognized and excluded from the planar normalization. |
| ZF83 targeted recheck | Existing scan only: pp.48–51, (1.1), (1.7), (1.11), (1.15), for signs, normal-distance notation, outgoing zero and curvature weight; p.63, (5.9)–(5.12), for the analytic-approximation weight and strip. Prior complete-paper reading remains in the earlier ledger. |
| ZF84 targeted recheck | Existing scan only: pp.49–53 for definitions, (1.4)–(1.5), (1.11)–(1.20); pp.54–57, especially (2.11), (2.17)–(2.19), (2.29)–(2.31), for the actual proof weight/distance factors; p.58 (3.5)–(3.7) for signs; p.60 bibliography for exact book citations. The exponent and frequency power were checked in high-resolution p.50/p.51 images. |
| DGS07 targeted recheck | Existing text: §2, pp.474–475 (unit plane wave, current and free Green normalization); Corollary 5.3 discussion p.496; Remark 6.6 pp.503–504. No new upper-bound proof attempted. |
| Hankel normalization | Read [DLMF (10.17.2), (10.17.5)](https://dlmf.nist.gov/10.17#E5), order zero and positive real argument. Public equation TeX saved as `dlmf-10.17.E2.tex` and `dlmf-10.17.E5.tex`. Used only for (D1). |
| ZF correction search | Bounded exact-title/DOI searches with correction/erratum and Russian correction terminology found no original correction. No claim of exhaustive absence. The old inaccessible English-translation retrieval was not repeated. |
| Friedlander–Keller original — unread | *Asymptotic expansions of solutions of (∇²+k²)u=0*, CPAM **8** (1955), 387–394, DOI [10.1002/cpa.3160080306](https://doi.org/10.1002/cpa.3160080306). Exact-title search and publisher access did not yield readable full text; the Wiley PDF endpoint was inaccessible. **Unread:** its own definitions, prefactor/ray normalization and any source-distance uniformity passage throughout pp.387–394. No equation number is attributed without the body. A 1954 NYU report identifier was only a bibliographic lead, not a read source. |
| ZF English translation — unread | *Rigorous justification of the Friedlander–Keller formulas*, J. Soviet Math. **32** (1986), 134–143, DOI [10.1007/BF01084150](https://doi.org/10.1007/BF01084150). Prior publisher access supplied only a preview. **Unread:** the translation's counterparts of (1.5), (1.11), (1.13), and any translator correction/normalization note. No corrected English exponent is asserted. |
| DGS's source-limit appendix — unread | Babich–Dement'ev–Samokish–Smyshlyaev, *On Evaluation of the Diffraction Coefficients for Arbitrary “Nonsingular” Directions of a Smooth Convex Cone*, SIAM J. Appl. Math. **60**, 536–573, DOI [10.1137/S003613999833366X](https://epubs.siam.org/doi/abs/10.1137/S003613999833366X). Exact-title search located the primary publisher record; the public PDF endpoint redirected to the abstract/access page. **Precisely unread:** Appendix §A.2, the remote-source magnification procedure cited by DGS07. Its 3D cone results are not imported. The search stopped at this bounded access failure. |

The book files are full readable originals; selected PNG scans make the decisive formulas directly inspectable without a DjVu viewer. BB72 image numbers equal printed pages. BK74 `scan-N.png` corresponds to printed page \(N-1\).

Archive checksums (SHA-256):

```text
e678acfd0d4829f924f905639db0880823f5c1ca86d5ac33db44889777e6399f  babich-buldyrev-1972-eqworld.djvu
48df305cc02f2a90c97e70d045c19953c2f0e7e90cde1bf25561660c2b1ddd3f  babich-kirpichnikova-1974-eqworld.djvu
```

Document handling used public downloads, DjVu text extraction and page rendering only. Missing DjVu/rendering utilities were unpacked locally under this helper's `source-tools/`; no mathematical script, numerical probe, worker, additional helper, fact submission or outward publication was run.
