# Direct physical sphere critical-circle test — continuation 005

Status: bounded diagnostic search with rigorous finite-point enclosures; no root-existence theorem and no region-wide nonvanishing theorem.

The exact task was to test whether the physical normal derivative on a sound-soft sphere, for the coefficient-one incident wave $e^{ikx\cdot d}$, can vanish on a latitude. A zero at $a=kR>0$ and $-1<t<1$ would give a closed critical circle on the actual sphere boundary. It would not give two obstacles with equal data.

## Prior work checked before computation

The existing relevant files are under **independent_relay_001/sphere_test/**, not the stale continuation_001/sphere_test/ paths quoted in parts of the historical report. The complete RESULT.md, EXACT_SERIES_AND_LIMIT.md, and the scan/Arb source were read.

They already contain a whole-angle float scan to $a=100$, a high-frequency near-axis scan to $a=1500$, a rigorous small-radius nonvanishing theorem, and a rigorous rejection of one low-residual floating-point candidate at its exact input. The new search deliberately covers the previously omitted high-frequency middle-angle and grazing regions, and replaces finite-difference Newton derivatives with full-series Arb analytic derivatives. None of the old acceptance labels is used as a mathematical premise.

## Exact physical series and full tails used in the new computation

By rotating coordinates let $d=e_3$. Set $t=\cos\theta$, $a=kR$, and let $h_l=j_l+iy_l$ denote the outgoing spherical Hankel function. Separation of variables and its Wronskian give

\[
\frac{g_R(t)}k=-\frac{i}{a^2}
\sum_{l=0}^{\infty}\frac{(2l+1)i^lP_l(t)}{h_l(a)}.
\]

Thus the root-equivalent normalized function is

\[
G(a,t)=a e^{ia}\frac{g_R(t)}k
=\sum_{l=0}^{\infty}c_l(a)P_l(t),\qquad
c_l=\frac{(2l+1)i^l}{s_l},\quad s_l=\frac{h_l(a)}{h_0(a)}.
\]

The recurrence actually implemented is

\[
s_0=1,\quad s_1=a^{-1}-i,\quad
s_{l+1}=(2l+1)s_l/a-s_{l-1}.
\]

It is differentiated algebraically with respect to $a$. The Legendre recurrence is likewise differentiated with respect to $t$, so the Jacobian does not use finite differences.

Here are the error estimates, to make explicit what the finite-point enclosures cover. Write $A_l=(2l-1)!!$, $A_0=1$. The exact positive-coefficient identity is

\[
|h_l(a)|^2=\frac1{a^2}\sum_{m=0}^{l}
\frac{(2m)!(l+m)!}{2^{2m}(m!)^2(l-m)!a^{2m}}.
\]

This follows from the finite Hankel formula; equivalently, put $f=ah_l(a)$ in its radial ODE and use
\[
(|f|^2)'''+4(1-l(l+1)/a^2)(|f|^2)'
+4l(l+1)a^{-3}|f|^2=0.
\]
The constant term is one, and comparison of inverse powers gives the successive coefficient ratio
$(2m-1)(l+m)(l-m+1)/(2m)$, proving the displayed identity.

Retaining its highest term yields $|h_l(a)|\ge A_l a^{-l-1}$, and comparing its coefficients for $l$ and $l-1$ gives $|h_{l-1}/h_l|\le1$. For $0<\alpha\le a\le A$ define

\[
b_l(A)=\frac{(2l+1)A^l}{A_l},\qquad
L_l=2+l/\alpha.
\]

Since $|P_l(t)|\le1$ on $[-1,1]$,
$|c_lP_l|\le b_l$.
The exact identity
$s_l'/s_l=h_{l-1}/h_l-l/a-i$
gives $|c_l'|\le L_l b_l$.
Also $|P_l'|\le l(l+1)/2$, by the finite identity
$P_l'=\sum_{j=l-1,l-3,\ldots}(2j+1)P_j$.

For truncation through $N$, put $M=N+1$ and

\[
\rho=A\frac{2M+3}{(2M+1)^2}<1.
\]

The subsequent ratios of the positive $b_l$ decrease, so the following bounds include the entire uncomputed series:

\[
E_0=\frac{b_M}{1-\rho},
\]

\[
E_a=b_M\left[
\frac{2+M/\alpha}{1-\rho}
+\frac{\rho}{\alpha(1-\rho)^2}\right],
\]

\[
E_t=\frac{b_M}{2}\left[
\frac{M(M+1)}{1-\rho}
+\frac{(2M+1)\rho}{(1-\rho)^2}
+\frac{\rho(1+\rho)}{(1-\rho)^3}\right].
\]

The code adds an interval of radius $E_0$ to each component of the partial complex sum, and similarly adds $E_a,E_t$ to both components of the corresponding derivatives. This rectangular enclosure contains each possible complex tail. All finite arithmetic, trigonometric evaluations, and divisions in these checks use Arb balls.

For Newton, the coordinates are $(a,b)$ with $b=a\theta$ and $t=\cos(b/a)$. The exact chain rule implemented is

\[
\partial_a G(a,\cos(b/a))=G_a+G_t\,b\sin(b/a)/a^2,
\qquad
\partial_bG=-G_t\sin(b/a)/a.
\]

The second comparison applies Newton to
$\exp[-i(1+\pi/2)a]G(a,\cos(b/a))$, differentiating this multiplier as well. Its zeros are identical to those of $G$ because the multiplier never vanishes. This is only a search normalization; no asymptotic theorem is inferred from it.

The special-function formulas agree with the primary NIST identities previously opened directly: [DLMF 10.49](https://dlmf.nist.gov/10.49), [10.50](https://dlmf.nist.gov/10.50), and the definitions in [10.47](https://dlmf.nist.gov/10.47). The tail reasoning is reproduced above rather than imported from a status summary.

## Actual new experiments

1. **scan_new_region.py** evaluated **1,602,601** points with $a=100.125,100.625,\ldots,600.125$ and $\theta=j\pi/1600$, $j=0,\ldots,1600$. The full-angle coverage goes beyond the old high-frequency restriction $\theta\le30/a$. It found **zero sampled winding candidate cells**. These are double-precision grid diagnostics, with no interval enclosure of cell edges or interiors.
2. **arb_newton.py** ran ten analytic-Jacobian trajectories, each with eighteen evaluations, starting at $a=30,100,300,600,1200$ and $b=2.4,5.5$. These runs did not produce a converged root candidate. The saved complete-series interval enclosures exclude zero at every evaluated point. This is a collection of finite-point statements, not a statement about the paths between them.
3. **phase_newton.py** completed eight phase-normalized runs with 163 evaluated points. Four reached the fixed 24-evaluation budget; four proposed a next radius beyond the fixed upper bound $a=2500$ and stopped. No run produced a root candidate. Every evaluated point again has a full-series Arb enclosure excluding zero. The smallest terminal magnitude was about $1.35\cdot10^{-12}$ at $a\approx2371.96$, with a rigorously nonzero enclosure. Exact final points and stops are in SUMMARY.json and phase_newton_results.json. No further search loop was run.

The float grid minimum was near $a=600.125$, $\theta=0.003926990816987242$. A rigorously evaluated nearby point uses the exact decimals

\[
a=600.125,\qquad b=2.3566853640444685,\qquad t=\cos(b/a).
\]

At precision 5648 bits, truncation $N=1284$ and full-series tail
$E_0<2.90\cdot10^{-249}$, the computed enclosure is

\[
|G|=
[1.2929910363589464245325868673282752\cdot10^{-7}
\ \pm1.55\cdot10^{-42}],
\]

strictly excluding zero. Its complete complex enclosure and derivative tails are in arb_newton_results.json. This exact decimal $(a,b)$ point is deliberately distinguished from the original binary floating-point grid coordinates. The physical normal magnitude at that point is $k|G|/a$.

## Scope and exact remaining question

No sphere critical circle was found or certified. Consequently no interval Newton/Krawczyk root-existence certificate was produced; there was no converged candidate to validate. Small residuals and the increasing-radius trajectories are not existence proofs.

The new grid, the nonvanishing sampled points, and failure of these Newton searches do **not** prove $g_R(t)\ne0$ throughout any two-dimensional search region, much less for all radii and angles. The possibility

\[
\exists\,a>0,\ -1<t<1:\quad
\operatorname{Re}G(a,t)=\operatorname{Im}G(a,t)=0
\]

remains unresolved by this bounded test. Its falsification would require an actual all-parameter theorem; its verification would require an exact existence proof including the infinite tail. The original unrestricted inverse-obstacle uniqueness problem remains unresolved.

## Reproduction and retained files

Use the existing bundled NumPy interpreter for scan_new_region.py, then the existing generation virtual environment containing python-flint for arb_newton.py and phase_newton.py. Exact executable paths, versions, source hashes, output hashes, and aggregate counts are retained in RUN_MANIFEST.json and SUMMARY.json. The scripts write only beside themselves. The three .log files are actual command output.

No dependency was installed, no native verifier was invoked by this worker, no recursive worker was launched, and no old frozen source was edited. The historical source hashes and current noncyclic checksums accompany the results.
