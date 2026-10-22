# Pre-submission audit

TERMINAL UPDATE: the sole call was rejected (wrong, zero critical
errors, three source-certificate gaps); no fact was created. See
TERMINAL_STATUS.md and VERIFICATION_REPORT.json. The historical
pre-submission record below is preserved, not a current pending status.

Status: AUTHOR_UNVERIFIED; native call count 0 at creation.
Update: exactly one authorized native call is now pending in cell 24;
see NATIVE_PENDING.md. No second call is authorized.
The sole authorized new object is the complete C135 affine interface.

The source existence input is explicitly exposed in the statement,
discussed in proof §1, and supplied with all of Module I in the
submitted proof. Its final minimally corrected hash was checked.
No old verdict, assistant advice, or missing native identifier is
used to assert or deny its mathematical validity.

The exact interface has been checked as follows.

| Obligation | Written payment |
|---|---|
| Smooth angular density | The ordinary-area identity gives \(j_\ell P_\ell\) the density \(P_\ell/(4\pi i^\ell)\). For the actual degrees zero and three this gives \(h_t=(1-t)e^{i\chi_t}[-i\mathsf h_0(a)+(u_t+i/10)\mathsf h_3(a)P_3(d\cdot\omega)]/(4\pi)\). |
| One actual full-shell field | \(e_t=U_t|_\Omega\) has both whole zero traces and is in \(H^1_0\) by a collar cutoff. The full complex \(E\) remains unchanged, including all multiplicities. |
| Source and signs | The piecewise field \(f_t\) inside / \(-s_t\) outside has derivative jump \(-\partial_\nu U_t\) and distributional equation \(LW=-\partial_\nu U_t\,\delta_\Gamma\). It is the outgoing single layer. Thus the inner germ is \(f_t\), not the exterior \(-s_t\). |
| Both walls | Both conormals belong to the same \(e_t\); complete shell Green identity is \(e_t=S_+r_{e_t}-S_-q_{e_t}\). Both complete layer representations and both FF4 source integrals are kept. |
| Same-geometry reversal | \(\overline e_t\) has conjugate conormals. \(S_{\rm out}-S_{\rm in}=ikH_k\mathcal R/(8\pi^2)\), so its entire profile is \(\mathcal C\alpha_t-ik\mathcal C F_t/(8\pi^2)\). The second term is smooth but is not deleted from the incident field. |
| Actual outgoing reconstruction | \(\overline U_t=H_k\alpha_t^\sharp-S_-\overline q_{e_t}\) on the complete inner exterior; it is not claimed that \(\overline s_t\) is outgoing. |
| Fixed data | Scaling \(y=kO^Tx\) preserves the plane coefficient; conormal, area and kernel factors are \(k,k^{-2},k\). The FF4 far field transforms by \(k^{-1}F_0(O^T\theta)\). |
| Order-zero rank | The columns \((t,0),(0,\overline t)\) live on one fixed pair. No identification of different \(t\)-geometries or finite spectral restriction occurs. |
| Gram statement | The leading diagonal is \(|t|^2\log L/(2\pi)\); smooth cross terms and antipodal pairing are bounded, yielding \(|t|^4(\log L)^2/(4\pi^2)+O_t(\log L)\). This is not an independent new existence statement. |
| Pure-plane boundary | Only \(h_t/t\in K_0\) on the same selected geometry permits cancellation. That membership is not asserted; no continuation to \(t=1\). |

No mathematical computation, new root/radius/mode/donor/material search,
new actor, external write, or old-object submission occurred. The
only programmatic operations were local text extraction, formatting,
hashing, and artifact assembly.

The native request will contain the exact statement and the combined
proof, no native predecessors, and a structured historical external
reference. C135 is source provenance for the candidate and definitions;
the source/time-reversal/Gram calculations are proved directly.

The terminal receipt controls the final status. The submitted
statement/proof match both the saved request and complete run log.
No accepted-fact readback exists. The required round report is written
at a natural UTC timestamp under worker_report/stage11r2b/.
