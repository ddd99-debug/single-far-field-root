# C088 R6: frozen analytic curve-selection dependency

RH_MODE=RETHLAS_ONLY. History-aware author source audit; no independent verification or original-target promotion. Terminal lane verdict: CHECKPOINT. Source audit frozen 2026-09-27.

## Source and exact imported statement

Jesús M. Ruiz, *Basic Properties of Real Analytic and Semianalytic Germs*, Publications de l'Institut de recherche mathématiques de Rennes, 1986, fascicule 4, pp.29–51. Paper identifier PSMIR_1986___4_29_0; theorem identifier Curve Selection (7.2), printed pp.40–41; no arXiv identifier.

Primary PDF: https://www.numdam.org/item/PSMIR_1986___4_29_0.pdf

Local source: `sources/Ruiz_1986_semianalytic_germs.pdf`; extracted full text: corresponding `.txt`.

Complete mathematical statement, in normalized notation: Let Ω be open in R^n and Z a semianalytic subset of Ω. If 0 belongs to Ω and to the closure of Z, then some η>0 and an analytic curve c:[0,η)→R^n satisfy c(0)=0 and c(t)∈Z for every 0<t<η. After shrinking η its image is in Ω. If 0∉Z the selected curve is nonconstant.

The paper's §1 defines real analytic by a convergent power-series expansion at every point. Its semianalytic sets are, locally at each ambient point, finite unions of sets defined by finitely many strict analytic inequalities and one analytic equality (multiple equalities can be summed in squares). The meaning of analytic at the endpoint is substantiated by the proof: each coordinate c_i belongs to the convergent power-series ring R{t}. Thus c extends analytically to an open interval containing zero; analyticity solely for t>0 is not being used.

## Printed proof read and dependency boundary

Read definitions §1–2 (printed pp.29–31), Specialization Lemma (6.1), algebraic Lemma (7.1), and all of the proof of (7.2) (pp.39–41). The proof reduces to one basic semianalytic germ `{g_1>0,...,g_m>0,f=0}`, then an irreducible analytic germ with vanishing ideal p. Local parametrization supplies an exceptional discriminant δ. The germ cannot lie entirely in `{δ=0}` because that would put δ in p. Specialization (6.1) yields an ordering of R{x}/p making the g_i positive. Lemma (7.1) supplies an analytic homomorphism R{x}→R{t}, killing p and preserving positivity in the ordering t>0. The images of coordinate germs are the desired convergent coordinate series. Their compositions with f vanish and with g_i are positive for small positive t.

This is an imported classical theorem. The paper sketches/references the algebraic foundation of Lemma (7.1); this audit reads the actual proof of (7.2), and does not claim to have independently reproved that foundation. No new geometric assumption is present in (7.2).

## Exact application to the full response

Let P⊂R^N be open around0, H a real Hilbert space (a complex Hilbert space may be regarded as real), and Δ:P→H real analytic in the Banach-space sense. Let ε:P→R be real analytic with ε(0)=0. Define J(p)=||Δ(p)||_H^2 and S={p∈P:J(p)=0, ε(p)>0}. The norm square is a continuous quadratic polynomial on the underlying real Hilbert space. Consequently J is real analytic. Also J=0 is exactly Δ=0: there is no angular truncation, finite measurement, or finite collection of residual components here. Thus S is semianalytic with one scalar equality and one strict inequality.

If 0∈closure(S), the imported theorem gives c analytic at0 with c(0)=0 and c(t)∈S for t>0. Then Δ(c(t))=0 exactly, while e(t):=ε(c(t)) is analytic, e(0)=0, and e(t)>0. Its convergent series is not the zero series. If m≥1 is its first nonzero degree, e(t)=a t^m+O(t^{m+1}), with a>0. The finite-order conclusion is elementary and does not require a rate version of curve selection.

For complex ε replace the strict inequality by |ε|^2>0 on the real parameter space. The selected complex analytic germ ε(c(t)) has a first nonzero complex coefficient of finite order; |ε(c(t))|^2 has twice that order. Any phase-dependent obstruction must permit that coefficient, rather than assuming it is positive real.

## Conditional static exclusion and scope

Suppose separately proved wall-jet obstruction excludes *every* such analytic parameter arc having Δ≡0 and a positive finite-order ε. The preceding paragraph then proves that 0 is not in closure(S), equivalently a neighborhood of0 contains no point of S. This is a finite-dimensional analytic-family exclusion. The residual remains the entire Hilbert-valued far response of both actual geometries and their common actual prescribed source. The theorem supplies neither an all-N wall-jet obstruction nor shape analyticity; those are distinct dependencies. It gives no conclusion about arbitrary smooth/infinite-dimensional shape families, a flat smooth ε, or the original coefficient-one single-plane global uniqueness problem.

First unproved arrow in the conditional corollary: the selected arc satisfies the precise hypotheses of the independently proved all-N physical wall-jet obstruction. Root/R4 must check the analytic shape family is analytic in a strong enough function-space topology to supply every required wall jet.

## Reproduction

Download the primary PDF to this task's sources directory and execute the installed `D:/texlive/2023/bin/windows/pdftotext.exe -layout` on it. Inspect printed pp.29–31 and39–41 (PDF pages2–4 and12–14). The text contains `Curve Selection (7.2)` with OCR spacing, and its proof ends with coordinate germs x(t). Read this file alongside the frozen all-N wall-jet statement before importing the conditional corollary.
