# Actual logarithmic glancing overlap: primary-source and remainder audit

2026-10-21. Sub3; **advisory source analysis only**. No fact submission,
mathematical computation, new physical family, or signed-pressure proof.

## Result for the W consumer

**This search did not locate a theorem that can presently be cited as the
complete logarithmically uniform, coefficient-one plane-wave current interface.**
It did locate and read three relevant primary constructions with
stronger information than an unspecified smooth asymptotic expansion:

| Primary result | Information actually supplied | Unpaid interface for max |
| --- | --- | --- |
| Popov (1987), Theorem 3, p. 3, (0.4) | Actual unit-plane total field and its derivatives are exponentially small in a fixed shadow neighborhood, including in dimension two. | Dependence on distance to glancing as that neighborhood shrinks; complex leading terms. |
| Hargé–Lebeau (1994), Theorems 1–2 and Lemma 6 | Order-uniform Gevrey-3 bounds for the time-domain Dirichlet-to-Neumann operator; curvature action; an explicit weighted complex-collar resolvent inequality. | A real-frequency plane-current estimate uniform at shrinking tangential distance, with controlled constants and the actual source attached. |
| Laubin (1988), §4.1–4.2 | Analytic second-microlocal Dirichlet parametrices with explicit exponentially small local residuals in FBI weights. | Evaluation on the incident plane, inversion back to physical variables, outgoing global correction, normal-trace bounds, and identification of the small parameter with the consumer's overlap. |

These are useful positive inputs, not a proof that the desired theorem is
unavailable. In particular, the Hargé–Lebeau weighted estimate is a concrete
primary input for the weighted-residual direction; it should not be described
as an already proved estimate on the physical current.

The consumer is the full
[max report](../../worker_report/max/20261021T142131Z.md) and
[current assignment](../../tasks/max_actual_logarithmic_transition_20261021.md),
both read completely. Write \(K=kL\), \(N=K^{1/3}\), and \(w=q/K\) in that
consumer's rescaled variables. The required transition concerns

\[
 v\asymp (\log K)/N,\qquad \sigma=tN,
\]

with named fixed finite \(t\)-ranges, on the same fixed analytic positively
curved reference bodies and their stated incidence/scaling/rotation ranges.
The original physical \(k,d\) and incident amplitude remain fixed.

The accepted-family and coarse-tail results cited in the assignment remain
baseline, without rechecking their gates here. W10 remains unverified. The
analytic error-envelope test in the report remains an estimate-level test,
not an actual Helmholtz current or a physical counterexample. No JP bounded
cone regime is counted again.

## 1. Existing Airy theorem: distinguish its domain from its accuracy

The relevant pages were reread in Domínguez–Graham–Smyshlyaev (2007):
Theorem 5.1, Remark 5.2, Corollary 5.3, pp. 493–496, and Theorem 6.5,
Remark 6.6, pp. 503–504. The local Fock expansion is on a **fixed physical
neighborhood** \(I_\Delta\) of both tangencies, not just a bounded Airy-variable
interval. The global remainder statement is

\[
 |\partial_s^nR_{J,M}(s,K)|
 \le C_{J,M,n}(1+K)^{\mu+n/3},\qquad
 \mu=-\min\{\tfrac23(J+1),M+1\}.
\]

It therefore includes \(K^{1/3}|Z(s)|\sim\log K\) as a domain statement.
The constants are independent of \(K\), with no stated growth bound in
\(J,M,n\). Theorem 6.5 supplies the previously recorded exponential upper
estimate on its power-separated shadow region; Remark 6.6 explicitly
distinguishes this from ignoring the Airy remainder. See the
[local primary paper](../papers/dominguez-graham-smyshlyaev-2007.pdf).

**Consumer inference, not an additional theorem:** on any fixed multiple of
the logarithmic layer, the pressure weight costs only a fixed power of \(K\).
Taking a sufficiently high *fixed* algebraic order is therefore not itself
forbidden. This does not control the remaining shadow beginning at a moving
logarithmic cutoff. In particular it does not dispose of the report's
\((\log K)^2/N\) error-envelope test. Choosing an expansion order depending on
\(K\), or choosing the power-exclusion exponent after \(K\), is not justified
by the displayed bounds.

The four requested previous audits were read. Their finite-Green
normalization and inaccessible Appendix A.2 findings are inherited unchanged;
no repetition of those retrieval attempts was made.

## 2. Popov: a genuine unit-plane upper theorem, but at fixed shadow points

G. Popov, *Some estimates of Green's functions in the shadow*, Osaka J. Math.
24 (1987), 1–12. [Institutional full text](https://ir.library.osaka-u.ac.jp/repo/ouka/all/11391/ojm24_01_01.pdf);
[DOI](https://doi.org/10.18910/11391);
[local copy](../papers/popov-1987-shadow.pdf).

The setup on p. 1 is \(\mathbb R^n\), **\(n\ge2\)**, with real-analytic
boundary and a compact nontrapping obstacle. Theorem 3, p. 3, treats directly

\[
 (\Delta+\kappa^2)u_s=0,\quad
 u_s|_\Gamma=-e^{i\kappa x\cdot\omega}|_\Gamma,
 \quad u_s\text{ outgoing}.
\]

For fixed \(x_0\in\operatorname{Sh}(D,\omega)\), there are a neighborhood
\(\mathcal O\subset\overline\Omega\) and \(A>0\) such that (0.4) gives

\[
 |D_\kappa^mD_x^p(u_s+e^{i\kappa x\cdot\omega})|
 \le C e^{-A|\kappa|^{1/3}}
 \quad\text{on }[\kappa_0,\infty)\times\mathcal O,
\]

for every \(\kappa_0>0\), \(m\ge0\), and spatial multi-index \(p\).
Here \(C\) may depend on the derivative orders and fixed choices. The shadow
is defined using absence of incident generalized geodesics. The normal-trace
consequence is noted immediately after the theorem. The proof, §2,
pp. 10–11, uses an exact cutoff-plane resolvent representation and
Gevrey-3 propagation. This is not a remote-source limit.

**Audit of applicability.** This removes the finite-source normalization
problem for this particular upper theorem. It includes the fixed analytic
convex planar bodies, and controls derivatives of the actual total field.
However, it selects \(x_0\) first and then \(\mathcal O,A,C\). No bound there
expresses their dependence on the distance \(v\) to tangency or allows
\(x_0=x_0(K)\) to approach it at the required rate. The proof's compact
separation from the relevant wavefront set does not provide that quantitative
dependence. It supplies neither two creeping amplitudes nor a lower bound.

Consequently this is a clean primary citation for actual fixed-shadow
decay, not a new solution of the logarithmic overlap. Compact incidence
ranges do not by themselves justify taking a shrinking shadow neighborhood.

## 3. Hargé–Lebeau: genuine factorial control and a weighted resolvent

T. Hargé and G. Lebeau, *Diffraction par un convexe*, Invent. Math. 118
(1994), 161–196. [Primary scan](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0118/LOG_0014.pdf);
[catalog record](https://geodesic.mathdoc.fr/item/IM_1994__118_1_144234/);
[local scan](../papers/harge-lebeau-1994-gdz.pdf).

### Exact objects and estimates

The obstacle is smooth and strictly convex with positive principal
curvatures, in \(\mathbb R^n\), including \(n=2\). Their \(N(t)\) is the
causal wave Dirichlet-to-Neumann operator for boundary datum \(f\delta_0(t)\),
not a stationary plane current. Let \(\omega>0\) be the modulus of the first
Airy zero and \(\rho_0\) the minimum curvature.

Theorem 1, p. 162, (3)–(4), for fixed Sobolev orders and compact
\(I\Subset(0,\infty)\):

\[
 \sup_{\tau\in I}\|\partial_\tau^\ell N(\tau)\|_{H^s\to H^{s'}}
 \le A_I B_I^{-3\ell}(3\ell)!,\qquad
 B(\tau)\ge\tau\,2^{-1/3}\omega\rho_0^{2/3}\cos(\pi/6).
\]

\(B(\tau)\) is defined through a local large-order limsup, not as a
jointly uniform prefactor estimate at \(\tau=0\).

Theorem 2, p. 163, concerns \(0<d(x,y)<r\), where \(d\) is boundary
geodesic distance and \(r\) is fixed below the relevant injectivity radius.
Its (5) gives

\[
 B(d(x,y),x,y)\ge 2^{-1/3}\omega\cos(\pi/6)
 \int_0^{d(x,y)}\widetilde\rho(\gamma(s))^{2/3}\,ds.
\]

Its (6), with \(0<\eta<c_3\), is

\[
 |N(d(x,y)+\eta,x,y)|
 \le c_1\eta^{-c_2}
 \exp\!\left[-\frac2{\sqrt\eta}
 \left\{\frac{2^{-1/3}\omega}{3}
 \int_0^{d(x,y)}\rho(\gamma(s))^{2/3}\,ds\right\}^{3/2}\right].
\]

Here \(\widetilde\rho\) is the least principal curvature; \(\rho(\gamma)\)
is the ambient curvature of the boundary geodesic. They coincide for the
planar boundary curve. These are time-kernel estimates.

Lemma 6, p. 176, (37)–(38), is the especially relevant intermediate input.
It concerns the Dirichlet resolvent of the **complex-deformed collar**
\(P_\Sigma^D\), introduced on p. 174, with a second, artificial boundary.
In its notation,

\[
 \begin{gathered}
 |d\psi_0|\le1,\quad \psi_1=G(\psi_0),\quad G\in C^2(\mathbb R),
 \quad 0<\nu<\tfrac13,\\
 \psi=\psi_0+e^{-i\theta/3}h^{2/3}\psi_1,\qquad
 \phi=e^{i\theta/2}\psi/h,\\
 G'(\psi_0)|d\psi_0|^2
 \le \omega2^{-1/3}\widetilde\rho^{2/3}
      +c_0E(1-|d\psi_0|^2),\\
 |\lambda|=h^{-2}+h^{-(2-\nu)},\qquad
 \arg\lambda=\theta=\pi-2Eh^{2/3}.
 \end{gathered}
\]

There are \(c_0,E_0>0\), and for each \(E\ge E_0\), \(h(E),D(E)>0\),
such that for \(0<h<h(E)\),

\[
 \|e^\phi(\lambda-P_\Sigma^D)^{-1}g\|_{L^2}
 \le D(E)|\lambda|^{-2/3+\nu/2}\|e^\phi g\|_{L^2}.
\]

The magnitude notation in this inequality makes explicit the real bound;
the printed (38) writes the power of \(\lambda\). Its proof on pp. 176–179
tracks dependence on the operator, collar deformation and weight
derivatives, then chooses \(E\) and \(h(E)\).

### What can and cannot be transported to the consumer

The factorial estimate is real order control. It is not the invalid step
of optimally truncating an \(O(K^{-M})\) statement with unknown \(M\)-constants.
Likewise Lemma 6 is an actual operator inequality with an admissibility
condition on the weight, not a formal creeping coefficient.

The missing part is quantitative uniformity at the moving interface and
conversion to the actual source. The proof of Theorem 1, pp. 191–192,
fixes a time interval away from zero. The proof of Theorem 2, pp. 192–196,
fixes \(x_0,y_0\). In particular, p. 193, (22)–(23), chooses weights with

\[
 \psi_1(x_0)=\widetilde Z(x_0,y_0)-\varepsilon,
 \qquad M=M(\varepsilon)\text{ sufficiently large}.
\]

Using that rate when the action itself shrinks would require tracking the
choices as \(\varepsilon\) and \(d(x_0,y_0)\) shrink together. The theorem's
limsup rate does not supply that joint estimate. The subsequent saddle
argument also chooses constants after the points/action are fixed.

For max's possible weighted-PDE route, the precise candidate is **Lemma 6,
not an automatic Fourier transform of Theorem 1**. The work still required
is to connect its complex spectral curve and collar to the real-frequency
outgoing problem, attach the unit incident plane and its glancing
excitation, estimate the correction and normal trace in the intended
weight, and retain uniform constants. A pressure weight cannot simply be
substituted for \(\phi\) without checking (37). This audit does not perform
those steps or assert that they follow routinely.

## 4. Laubin: exponential analytic residuals, with a different interface

P. Laubin, *Paramétrix 2-microlocales de la diffraction*, Séminaire EDP,
École Polytechnique, 1987–1988, exposé XVI, 1–24 (19 April 1988).
[Primary full text](https://www.numdam.org/item/SEDP_1987-1988____A16_0.pdf);
[local copy](../papers/laubin-1988-parametrix.pdf).

The setup is a real-analytic manifold with boundary and an analytic
second-order operator with real principal symbol, noncharacteristic
boundary and simple diffraction/gliding. The exterior wave problem of a
strictly convex obstacle is an explicit model; the manifold dimension is
general, so the time-dependent planar problem is included.

Section 4.1, p. XVI-19, gives the unnumbered local construction

\[
 P(Eu)=O(e^{\lambda\Phi_\mu-\epsilon\lambda\mu^2}),\qquad
 (Eu)|_{x_n=0}=u+O(e^{\lambda\Phi_\mu-\epsilon\lambda\mu^2})
\]

in weighted FBI spaces. On p. XVI-20 the boundary amplitude has an Airy
representation with analytic symbols and an \(O(e^{-\epsilon\lambda})\)
term; its second-microlocal expansion uses inverse powers of
\(\lambda\mu^3\). The estimates in §4.2, pp. XVI-22–23, use a fixed chart,
\(0<\mu<\mu_0\), and \(\lambda\mu^3>\lambda_0\).

**Important theorem-number distinction:** Proposition 4.1, p. XVI-22,
handles the *gliding hyperbolic* inversion, including an extra transported
error after \(\lfloor c/\mu\rfloor\) iterations. It is not a numbered
exterior plane-wave creeping theorem. Theorems 1.1 and 1.3 are analytic
wavefront propagation statements.

**Consumer audit.** This supplies an authentic exponential-residual
construction, rather than permission to truncate a smooth expansion for
free. But \(u\) here is input in a microlocal weighted space, not the
coefficient-one incident plane. The parameters \(\mu,\Phi_\mu\) are
second-microlocal objects, not identified in the paper with max's
tangential \(v\) and pressure weight. The displayed residual is not yet a
normal-current error bound. In particular, the local \(O(e^{-\epsilon\lambda})\)
term in one symbol cannot be declared the global physical current error:
the construction also has the \(e^{-\epsilon\lambda\mu^2}\) scale and the
subsequent inversions.

This is a more specific analytic-parametrix lead than a generic appeal to
Melrose–Taylor. Establishing the actual global current from it would be
new proof work, outside this source audit.

## 5. Closest sources whose exact theorem bodies remain unread

These are limited retrieval gaps, not negative mathematical findings.

| Exact source | What was checked | Remaining access/scope limit |
| --- | --- | --- |
| G. Lebeau, *Régularité Gevrey 3 pour la diffraction*, CPDE 9(15) (1984), 1437–1494, [DOI](https://doi.org/10.1080/03605308408820368) | Bibliographic identity; a precise later citation to Proposition 3.1, p. 1451. | Full primary body not obtained; no theorem attributed from title or metadata. |
| O. Lafitte, *The kernel of the Neumann operator for a strictly diffractive analytic problem*, CPDE 20(3–4) (1995), 419–483, [DOI](https://doi.org/10.1080/03605309508821101) | Publisher metadata and author's publication list. | No primary theorem body obtained; whether it pays the physical-source remainder is unresolved. |
| D. Bouche–O. Lafitte, *Simultaneous study of diffraction by a 2D-convex obstacle through boundary layer method and microlocal analysis*, Asymptotic Analysis 79 (2012), 347–378, [DOI](https://doi.org/10.3233/ASY-2012-1137) | Publisher abstract and bibliographic record. | Full text retrieval returned access HTML, not a paper. No claim about its error strength. |

The specific Lebeau locator comes from the mirrored lecture text
*Opérateurs intégraux de Fourier et asymptotiques pour les ondes*,
[local copy](../papers/lafitte-fourier-wave-notes-mirror.pdf), ch. 14,
p. 279: the passage from a local contour to the complete Airy contour
cites that proposition. The mirror's version/date were not authenticated.
The surrounding construction and Theorem 14.2, p. 287, were checked:
the later boundary inversion is for impedance, and a fixed shadow
interval/cutoff is used. This is a useful locator, not a substitute
Dirichlet unit-plane theorem. No further failed retrieval loop was opened.

## 6. Precise remaining source gap

For the active worker, either of the following would be a meaningful
completion of the missing source interface; neither is claimed here.

1. **Actual-current overlap/tail estimate.** A theorem on the exact
   coefficient-one plane solution, beginning at a specified multiple of
   \((\log K)/N\), with a \(K\)-independent polynomial loss and a
   quantified creeping-action upper bound, together with the needed
   Airy matching. If it gives only a pressure interval below an action
   threshold, that interval and its overlap must be named. This would
   already differ materially from a bound outside every fixed
   \(K^{-1/3+b}\) layer.
2. **Actual weighted correction estimate.** A constructed incident-plane
   parametrix with its PDE/boundary/outgoing defects specified, plus a
   theorem controlling the physical normal-current correction in the
   pressure weight. Exponential residuals in an auxiliary FBI norm or a
   complex collar are possible inputs, not the resulting estimate.

In either case the constants and thresholds must be uniform on the
consumer's stated compact parameters; the source normalization must be
unchanged; the error must be strong enough after the weight. An absolute
\(e^{-cK^{1/3}}\) estimate with unspecified \(c\) does not automatically
survive every fixed finite \(t\). Nor is a formal nonzero excitation
coefficient a quantitative lower bound.

For a complex two-path representation, the error can be measured against
the sum of the two attenuations, as the existing SC audit allows. It must
still preserve both orientations and their coherent phases when they
compete. Neither an upper norm on a shadow cap nor either one-path
coefficient supplies the complete signed pressure; its normal factor and
cross term remain max's consumer. None of the new primary estimates above
establishes that signed comparison by itself.

## Reading and provenance record

- Fixed PROBLEM and current GUIDANCE read. Full 298-line max report and
  current task read. Only the four requested prior source notes were used
  as the historical source baseline.
- DGS: the exact theorem/remainder pages identified in §1 reread.
- Popov: complete 12-page article read in extracted text; setup and
  theorem statements checked against page images, including \(n\ge2\).
- Hargé–Lebeau: primary scan obtained; statement/setup pp. 161–168,
  relevant resolvent lemmas/proofs pp. 174–179, and theorem proofs
  pp. 191–196 read visually. The PDF has essentially no article text
  layer; its `.txt` file is not evidence for the formulas.
- Laubin: setup/results §1 and the §4 construction/estimates read;
  displayed residuals and parameter restrictions on pp. XVI-19–23
  checked visually. No claim to have reconstructed every phase argument
  in §2–3.
- PDF/text extraction and page rendering were document access, with no
  mathematical computation. No other actor, proof submission, or outward
  publication was used.
