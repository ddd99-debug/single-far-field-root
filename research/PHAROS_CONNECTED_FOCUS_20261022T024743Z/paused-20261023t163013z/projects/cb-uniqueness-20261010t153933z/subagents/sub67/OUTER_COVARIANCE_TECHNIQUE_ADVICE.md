# R25 outer covariance: an actual PDE technique and its remaining barrier

ADVICE_ONLY · sub67 · 2026-10-23 UTC. One bounded literature/architecture return.

**Recommendation.** A focused continuation is justified: combine **high-azimuth centrifugal coercivity for the complete outgoing boundary problem** with **analytic Poisson WKB/FBI calculus for the actual composed covariance**. The first component has a concrete entry through the already available sphere at `45/k`; the second must prove a source-specific lower real signal while retaining the Cartesian H² couplings. None of the papers read supplies that final statement as a ready theorem. I have not proved `J_->0` or `J_0>0`.

This is a different mathematical input from R41's interim inward whole-housing exit, GM89207b5cc8d532d5. That work remains in flight, with no residual/controller bridge inferred here. `FINITE_BRIDGE_ARCHITECTURE_ADVICE.md` is retained unchanged. No worker was duplicated, assigned or replaced.

## 1. Exact object kept in view

Read the complete R25 S and SOURCE_READINGS, P §6 in full, and additionally P §§2–3 and relevant observer passages. Its whole AUTHOR is GM517130d73d83847e; its status is incomplete real target coupling, not a fact. Read the current shared INTERFACE and current guidance, plus the existing `REAL_SHAPE_CONTROL_LITERATURE_ADVICE.md`. I did not repeat its Harbrecht–Hohage or finite-waveguide survey.

All objects below are the fixed R25 objects: actual torus B, fixed inward housing C and accepted δ, fixed source `ȳ=Y(θ_*+π,π)`, fixed `c=c_del`, actual `q=q_B`, and

\[
X=H^2(50/k<|x|<52/k)\oplus H^2(\mathbb S^2)
\]

with precisely the once-counted Cartesian derivatives and full FF4. Write

\[
H(\theta,\phi)=
\langle P^C_{\bar y}-P^C_{T\bar y},\kappa_B(x(\theta,\phi))\rangle_X.
\]

Then the actual real adjoint signal is

\[
b_-(\theta,\phi)=\tfrac12\Re\{\overline c\,q(\theta)H(\theta,\phi)\},
\qquad J_-=\int_\Sigma\chi b_-^2\,dS.
\]

This keeps both complete boundary inverses, every annulus derivative and the far-field term. Neither a free Green kernel nor an arbitrary complex physical density replaces it. The half-turn reduction is already in R25. Continuous rotational invariance of X is not assumed.

## 2. A concrete sufficient lemma to test

Use `M` for a mathematical azimuthal test index; it is neither the finite source-grid n nor the physical aperture h. For odd M define the **actual** cosine coefficient

\[
C_M(\theta)=\frac1\pi\int_0^{2\pi}H(\theta,\phi)\cos(M\phi)\,d\phi.
\]

The following is a proposed worker-level target, **not an established lemma**:

There are a fixed meridional interval I, constants `a0,c0,S>0`, a finite N, and an unbounded sequence of odd M such that

\[
|\Re(\overline c q)|\ge a_0\quad\hbox{on }I,
\]
\[
\|\Re C_M\|_{L^2(I)}\ge c_0 M^{-N}e^{-SM},\qquad
\|\Im C_M\|_{L^2(I)}=o(M^{-N}e^{-SM}).                 \tag{RC}
\]

A superfactorial imaginary bound would suffice, but is stronger than necessary. Any proved relative bound that makes the second quantity smaller than `a0 ||Re C_M||/(2 sup_I |Im(c̄q)|)` suffices when that supremum is nonzero. The real coefficient may change sign; no pointwise positive-kernel assertion is needed.

Here L²(I) only measures a coefficient of the already fixed X covariance. It is not a replacement observer, a new physical control norm, or an additional illumination.

This would give a nonzero cosine coefficient of b_- by the ordinary triangle inequality. To conclude positivity for the already fixed cutoff χ, include the actual boundary real-analyticity of b_-: nonvanishing somewhere on the connected torus prevents vanishing on χ's open core. This is a local analytic-regularity obligation, not a genericity argument or a change of support.

The phase input in (RC) is also to be proved for this q and c. A promising short argument uses zero Dirichlet data on B, one real Cauchy component, and the nondecaying original plane at infinity. The phase condition on g at θ_* is not, by itself, this assertion about q_B at I.

The lemma is deliberately stronger and more structured than merely asking for J_->0. Its failure would not prove J_-=0; it would not exclude the even part of J_0 either. If established, one sufficiently large **finite** M would give a fixed signal before the initial n,h qualification. R25's conditional price ledger would still need its proper consumer and native correctness gate. Full H and first geometric reentry do not follow from this signal alone.

## 3. How the complete outgoing inverse can enter

The existing sphere `R=45/k` is a useful exact boundary, not a replacement observer. In azimuthal sector M the meridional differential expression is

\[
-\partial_\rho^2-\rho^{-1}\partial_\rho-\partial_z^2
       +M^2/\rho^2-k^2.
\]

For large M, the centrifugal term is positive throughout the bounded region inside that sphere. The exact spherical outgoing DtN eigenvalues are

\[
t_l=k\frac{(h_l^{(1)})'(kR)}{h_l^{(1)}(kR)},\qquad l\ge |M|.
\]

NIST's spherical Wronskian and fixed-argument large-order formulas identify a concrete calculation to rebuild:

\[
\Im t_l=\frac{1}{kR^2|h_l^{(1)}(kR)|^2},\qquad
\Re t_l\sim-(l+1)/R.
\]

See the [DLMF reading note](../../literature/notes/DLMF_spherical_DtN_outer_covariance_20261023.md). The imaginary part has the prospective superfactorial scale at fixed kR. This is a radiation-boundary calculation for the actual exterior problem, not just the imaginary part of the free Green kernel.

The next proof would retain **all** `l≥|M|`, prove weighted tail estimates and a coercive inverse for B and C with `Re DtN` at the sphere, then use an inverse identity to compare with the outgoing problems. It must include the torus hole/axis regularity, distributional point-Poisson data, trace spaces and the observation derivatives. Exterior spherical extension from 45/k to the fixed annulus and the full FF4 gives the remaining observation transfer. No finite truncation or omission of far field is legitimate.

This is a plausible way to pay R25 P§6.3's **inverse-phase** issue. It is not a proof of it in this report. In particular, coercivity does not make a nonlocal real-DtN Poisson kernel positive, and it does not give a lower bound for the B/C cross-covariance.

## 4. The decisive lower bound is still a composed-source problem

Sjöstrand–Uhlmann's analytic Poisson representation retains the correction from the complete boundary problem. Galkowski–Toth uses such a representation and an FBI-localized left inverse to prove lower transmission bounds. These are actual PDE tools capable of keeping exponentially small signals in view. Their exact ranges and the proof passages read are recorded in the notes below.

For this source they still leave four concrete obligations:

1. **Whole propagation.** The lower amplitude must travel from the fixed C point source to the actual observation annulus and back through the B adjoint. A local collar parametrix does not automatically cover these legs or their possible multiple stationary paths. No smaller δ or different source point is selected.
2. **Relative errors.** If the composed real signal is of size `e^{-SM}`, a smooth `O(M^{-N})` remainder is inadequate. Even an analytic `e^{-cM}` remainder is inadequate unless its exponent and amplification make it smaller than this signal. The analytic remainder cannot just be renamed a relative error.
3. **The exact observer block.** The once-counted Cartesian second derivatives can couple azimuthal indices separated by four. The natural calculation should derive the `M-4,M,M+4` contributions explicitly and retain their sum; the exact band structure must itself be checked. A positive diagonal term or a positive principal symbol of a quadratic norm is not noncancellation of this cross-source block. The full far-field contribution remains in C_M.
4. **Actual source localization.** High azimuth does not bound the meridional frequencies of a boundary delta. Any use of a frequency-localized inverse must establish localization or a frequency quotient for the actual trace transmitted from C to B, not for a freely selected wave packet.

Wang–Zhang's frequency-function method is potentially useful for the fourth obligation: it supplies a lower norm estimate in terms of the actual boundary energy frequency rather than only for exact Steklov eigenfunctions. Its harmonic, self-adjoint setting and its smooth remainders still need transfer. Most importantly, two lower field norms never imply a lower real cross pairing. Wu's reverse-Agmon theorem has a specific homogeneous Neumann hypothesis absent here; its proof loses its concentration input without that condition.

The most valuable next result would therefore be (RC), or a direct alternative real pairing for this L. Merely proving another upper inverse estimate or a general Poisson transmission lower norm would leave the main barrier untouched.

## 5. Why a direct adjoint point-singularity argument does not yet close it

For the true X pairing, a weak adjoint representation is driven by the observation functional: annulus volume/derivative terms, the boundary distributions created if one integrates those derivatives by parts, and the full far-field functional. The point source on C has already passed through the forward observation map. It is not automatically a delta source of that adjoint at ȳ.

Consequently the adjoint is homogeneous and smooth near B. Its zero shape pairing yields the familiar boundary relation `a=iβq`, with an unknown real function β, rather than vanishing Cauchy data. Unique continuation does not eliminate that variable weight. Nor does the singularity of the original C Poisson field contradict smoothness of the *composed* adjoint at B.

A genuine singularity route would have to locate a nonremovable **complexified singularity of the actual covariance**, propagate it through the complete B adjoint, and show that the relation with this actual q cannot have it. That may be another expression of the analytic Poisson-composition problem, not a shortcut around it. Sjöstrand–Uhlmann analyzes a whole boundary-input family; its injectivity theorem does not yield a fixed-point-source or single-plane real-shape theorem here.

## 6. Primary readings and version control

Four new papers were saved once in `literature/papers/`, with one text extraction each. Each note gives the actual reading ranges and transfer limits.

| Primary source | Relevant mechanism and exact note |
|---|---|
| [Sjöstrand–Uhlmann, arXiv:1312.4065v2; published 2016](https://arxiv.org/abs/1312.4065) | Complete analytic Poisson kernel and composition calculus; [note](../../literature/notes/1312.4065v2_outer_covariance_20261023.md). The v1 lemma was removed after a gap; published numbering/formulation differs from v2. |
| [Galkowski–Toth, arXiv:2112.11415v1](https://arxiv.org/abs/2112.11415) | Analytic microlocal inverse and lower propagation; [note](../../literature/notes/2112.11415v1_outer_covariance_20261023.md). |
| [Wang–Zhang, arXiv:2412.13955v1](https://arxiv.org/abs/2412.13955) | Frequency quotient and complete smooth Poisson parametrix; [note](../../literature/notes/2412.13955v1_outer_covariance_20261023.md). |
| [Wu, arXiv:2108.08519v1](https://arxiv.org/abs/2108.08519) | Analytic lower-bound mechanism with a nontransferable Neumann condition; [note](../../literature/notes/2108.08519v1_outer_covariance_20261023.md). |

The exact existing R25 `downloads/2104.12241v1` copy was read at pp.3–6, with no duplicate download or extraction. Its limited free-kernel scope remains as in R25; [reuse note](../../literature/notes/2104.12241v1_outer_covariance_reuse_20261023.md). A newer separate free-modal-kernel paper, 2605.09952v2, was only abstract-screened and is not a theorem source.

The current arXiv version records and targeted correction searches were checked. No statement of global literature absence follows from those searches. Search and reading provenance is in [OUTER_COVARIANCE_SEARCH_RECORD.md](OUTER_COVARIANCE_SEARCH_RECORD.md); input and paper hashes are in `OUTER_COVARIANCE_INPUTS.sha256`.

**Decision for main.** The new usable idea is the existing-sphere centrifugal reduction of the **complete** inverse, paired with a concrete real cross-block lower-bound test. The latter is the decisive unproved ingredient. I recommend treating it as one bounded mathematical probe if main chooses to allocate it, rather than importing a claimed generic controllability theorem. No allocation is made here. There were no computations, theorem submissions, fact promotions, Goal/model/account changes, frozen edits or outward publication.
