# max B28 natural round report — 2026-10-12T18:34:31Z

Execution backend: **PHAROS**. Same project cb-uniqueness-20261010t153933z,
same main/Goal/stage07. This is the natural handoff of controlled round28,
not a stage freeze or authorization for round29.

## Work completed

The complete assigned nonaxial outgoing derivative was derived and used:
\(v_K=KU-Kp=Ks\), with complete own-wall trace \(\kappa q-Kp\).
Each original own exterior was treated separately. The full centered
forward term and all radiation terms were retained. With
\(F_o=e^{ik\omega\cdot o}F\), \(c=e^{ikd\cdot o}\), and
\(\beta=k/(8\pi^2)\), the original source representation gives

\[
\int_\Gamma Kp\,\bar q
=c\,\overline{(K_SF_o)(d)},\qquad
W_K=2\operatorname{Re}[\bar c(K_SF_o)(d)]
-i\beta\int(K_SF_o)\bar F_o.
\]

The center correction was checked against translation of torque by the
complete force. This scalar elimination reproduces common torque; it is
not claimed as an independent separator.

The additional complete object is the radiation matrix of the SAME physical
fields \(v_D=(ik-d\cdot\nabla)U\) and \(v_K=Ks\).
For \(\delta=d\cdot\nu\), \(\kappa=K_{\rm vec}\cdot\nu\),
\(j_d=\operatorname{Im}(\bar q\,d_Tq)\), and
\(j_K=\operatorname{Im}(\bar q\,K_Tq)\), its exact own-wall entries are

\[
E_D=\int_\Gamma\delta(j_d-k|q|^2),\qquad
E_K=\int_\Gamma\kappa j_K-\operatorname{Im}\int_\Gamma K^2p\,\bar q,
\]
\[
Z=(kW_K-J)/2+iQ_{a\times d}/4,\qquad
J=\int_\Gamma(\delta j_K+\kappa j_d).
\]

Every critical zero of \(q\) is retained without division. The nonaxial
source cancellation in the mixed entry was proved by
\((d\cdot\nabla-ik)Kp=0\), after retaining it in the full Green pairing.
A second direct derivation using \((ik-d\cdot\nabla)KU\) checks the complex
mixed identity. The next source commutator is explicitly nonzero:
\((ik-d\cdot\nabla)K^2p=ik|a\times d|^2p\).

The main substantial author result is the physical equality classification:
the matrix is positive definite unless the incidence is axial and the
obstacle is invariant under the exact chosen rotation. The final proof is
shorter than the first posted draft. Gram equality first forces the
proportionality constant to be real by skew-adjointness of \(K_S\).
The resulting real spatial flow would preserve \(|s|\). If it crossed an
original wall, \(|s|=|p|=1\) would hold on an open fluid set, forcing a
nonoutgoing plane. Hence the flow is tangent everywhere. The complete source
trace then forces \(Kp=0\) on the entire wall, excluding nonaxial incidence;
boundedness excludes an axial screw drift. No angular channel is removed.

Under all hypotheses of accepted fact 8648267cb5989c98 the nonrotating cosine
wall excludes that exceptional symmetry. The manuscript also quantifies
the actual wall mismatch
\(\inf_\zeta\|f_K-\zeta f_D\|^2_{L^2(\Gamma_2^s)}\):
it is bounded below by an explicit positive constant times \(s\) in the
nonaxial case and \(s^{2n_*+9}\) in the axial case, where \(n_*\) is the actual
least transverse order. This uses the accepted original-field leading jet,
full metric and actual normal, not a freely selected seed.

## Actual consumer and first unpaid inequality

The translation energy satisfies the exact strict comparison

\[
E_D=k\vartheta_D\mathrm{Fwd},\qquad
\vartheta_D=\frac{\int(1-d\cdot\omega)^2|F|^2}
 {2\int(1-d\cdot\omega)|F|^2}\in(0,1).
\]

Combining the complete mixed matrix with the accepted collar torque gives

\[
|kW_{K,\mathrm{rest}}-J|
\le kMsP_s+\sqrt{4\vartheta_Dk\mathrm{Fwd}\,E_K-Q_{a\times d}^2/4}.
\]

This is the derived joint source/current relation handed to A. The norm
\(E_K\) has its actual source/domain and the proved whole-wall bound

\[
E_K\le\frac{k^3}{12\pi}
 \left(\int_\Gamma|a\times(y-o)|^2dS\right)\|q\|_{L^2(\Gamma)}^2,\qquad
q=\partial_\nu p-\Lambda_Gp.
\]

No small coefficient relative to Fwd or collar pressure was obtained.
The first remaining A2 estimate is
\(L_j\ge-C-E_D/k\); through the exact source identities it is equivalent to
a new two-wall geometric sign \(\int_{\Gamma_j}\delta_jj_{d,j}\ge0\).
The source gives the strictly negative value. The contrary sign is OPEN.

Individual positive definiteness does not make the full joint wall system
injective. The difference radiation block is exactly
\(\left(\begin{smallmatrix}R&-R\\-R&R\end{smallmatrix}\right)\),
which retains its two-dimensional diagonal matching kernel even when \(R>0\).
The actual matching derivatives occupy that kernel. This is an explicit
limitation of a naive positivity consumer, not a no-go theorem for a new
geometric estimate. Nor does the local wall mismatch give a quantitative
radiation lower bound without an independently paid comparison constant.

## Published evidence and artifacts

Final whole proof-attempt finding: **932841cce424d5a2**.
Concrete surviving-load obstacle: **cb1cada9b9d0a55f**.
Early coordination plan: e1d3bcf04a4a0f4a.
Handoff direction: 8ecfdea5883e4c93.
The whole final finding supersedes draft ea4fce3836e774ad, including the
simplified equality proof, second-order source check, and joint block kernel.

All three stage-local artifacts are under
stages/20261012T174825Z/results/max/round28/:

- FULL_ROTATIONAL_SOURCE_AND_JOINT_GREEN.md — SHA256
  f34eb68d29d6ce2f14620d94999c320ec44a78a617f35258d0edd656dd5978f0
- SOURCE_READING_LEDGER.md — SHA256
  9eaac8853c0d12f986353f2a93a1ad40e50787da173f38c400b183bfba012f87
- OBJECT_AND_CONSUMER_STATUS.md — SHA256
  2c6a67f035192ce34655c18d0754d33254b0408b94eee76c3babac20505253ed

The full accepted864 statement/proof and all assigned pinned MAIN notes were
read. ccec61f8b1a236b2 was newly read at its statement interface and proof
Section4 only; its nested accepted statement was not enlarged. The exact
file/hash/depth ledger records this and the source mapping.

Old finding81f9e3fed3308366 already contains generic mixed-angular Gram
positivity, so that is not claimed as new. Main's new f0b8a29f3438c3bd and
public MAIN01 Sections5–6 were read after the worker's diagonal derivation;
the translation phase-current tensor is an explicit overlap. A's plan
ed30ee8c3c1ac3e6 was read. A's manuscript had not appeared in its public
round28 directory at the last check (18:33Z), and no private worker memory
was accessed.

## Verification, route decision, and next step

**AUTHOR/UNVERIFIED throughout the fresh manuscript.** The only accepted
collar premise is 8648267cb5989c98, carrying 24e75b775030b033 at its exact
scope. No fresh fact is claimed. General N/X/CB/SC remain OPEN.

Manual checks included both Green normal signs, FF4 coefficients, center
shift/force calibration, full \(Kp\) cancellation, the retained \(K^2p\)
term, an independent mixed second-order derivation, the physical equality
argument, radial projection constants, and the surviving joint kernel.
Document integrity checks found matching display delimiters, no control
characters, and the three artifact hashes above. These are not a native
mathematical verification.

**Current route worth continuing: yes.** The next useful mathematical
step is to evaluate the full phase-current sign or the mixed source form
on A's actual joint boundary system, with all original \(q_j\), sources,
hidden-fluid traces and resonances. An alternative is an independently
proved quantitative transfer from the actual two-field wall mismatch to
its radiation defect. Defining an inverse finite-dimensional norm from the
same radiation matrix would not pay that step.

Native fact_submit calls: **0**. Helpers: **0**. Mathematical compute calls:
**0**. New accepted facts: **0**. No physical counterpair, radius/donor search,
new illumination, protected-file edit, or outward publication. The installed
CLI did not expose a version through pharos --version; this is recorded as
UNREPORTED rather than fabricated. Successful native graph/GM calls establish
the PHAROS backend actually used.

This report is before the requested 18:58/19:03 natural-return window.
The stage's original absolute stop remains 21:48:25.925401Z. No automatic
round29 or next stage was started.

