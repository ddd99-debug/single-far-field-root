# N2 primary-source bearing check

No external paper theorem is imported as an N2 proof step. Native theorem queries are retained in raw/search_0001.json onward; they did not return a relevant distributional no-return theorem.

## Albicker--Griesmaier 2020

paper_id: Albicker-Griesmaier-2020-monotonicity

Title: Monotonicity in inverse obstacle scattering on unbounded domains.

Primary source: https://www.waves.kit.edu/downloads/CRC1173_Preprint_2020-6.pdf

Published identifier: Inverse Problems 36 (2020) 085014; DOI 10.1088/1361-6420/ab98a3. No arXiv identifier used.

Local PDF: downloads/Albicker_Griesmaier_2020.pdf, SHA256 3c36d7cfe91057dddc07a032442aeba385691f5ba169fef8f238b5744501ee9f.

Local pdftotext -layout output: downloads/Albicker_Griesmaier_2020.txt, SHA256 db04511a5818776594e90c988fdd7464984d78f17867a86b66884c8af50e7e4a.

Read the complete relevant definitions and proofs in extracted line ranges 111--290, 366--400, 396--546, 785--914: sections2--3.1, Herglotz definition and adjoint relation, Theorem4.1 with Lemmas4.2--4.3 and its full proof, generalized Loewner order, Theorem5.3 and its full proof. The proof of its recalled factorization Theorem3.2 is referred by that paper to a monograph; I have NOT independently retrieved that monograph, so I do not import the factorization solely on this citation.

### Exact statements bearing on the route

For dimension n=2 or3, let D1 and B be open bounded Lipschitz sets and suppose the exterior of D1 is connected. Let F_D1 be the FULL far-field operator on L2(S^(n-1)) for Dirichlet scattering, and H_B:L2(S^(n-1))->H^(1/2)(partial B) send g to the boundary trace of integral exp(ik x dot theta)g(theta)dtheta. For compact self-adjoint operators, A<=fin B means B-A has only finitely many negative eigenvalues.

Theorem5.3 states:

    closure(B) subset D1 implies Re F_D1 <=fin -H_B* H_B;
    B not subset D1 implies this generalized order fails.

Theorem4.1 states that when B is not contained in D1, for EVERY finite-dimensional V subset L2(S^(n-1)) there is a sequence psi_m in V-perp such that ||H_B psi_m||_(H1/2(partial B)) tends to infinity and ||G_D1* psi_m||_(H-1/2(partial D1)) tends to zero. Here G_D1 maps arbitrary Dirichlet trace data to the outgoing far field.

The closure in the first implication was checked directly against rendered PDF pages12--13 (physical pages14--15); plain text extraction dropped overbars. This pair of statements does not assert an unqualified equivalence at touching probing boundaries.

### Proof bearing and failure of transfer to the original source

The proof of Theorem5.3(a) uses a compact transfer between separated boundaries and a coercive modified-frequency single layer plus a compact perturbation. Negative spectral contributions are removed by a finite-dimensional exceptional space. Part(b) is proved by choosing the localized sequence of Theorem4.1 outside that exceptional space. The latter is obtained from a range separation argument and a functional-analytic norm inequality, then subtracting a finite-dimensional projection.

None of these steps singles out the preselected distribution delta_d. A single original column does not reveal the full quadratic order on every psi_m. Replacing delta_d by the constructed localized sequence would replace the physical input. Also the finite-dimensional exceptional space is not harmless: the source being distributional does not force it outside every finite-dimensional distributional kernel, as the exact stress tests show. Thus these theorems diagnose why whole-operator monotonicity does not close N2 from one fixed column.

The paper uses the same two-dimensional far-field prefactor exp(i pi/4)/sqrt(8 pi k). Its S=I+2ik|C_2|² F therefore equals I+i F/(4pi), agreeing with beta=1/(4pi). This is a normalization cross-check, not an independent uniqueness theorem.

## Capacity/support search

A query for logarithmic capacity recovered from high angular coefficients of a single fixed plane-wave far field returned no applicable result. The native results were small-scatterer or corner/multiple-source theorems. Their hypotheses are outside the arbitrary smooth all-scale N2 branch and they are not imported. The independent complex-moment calculation is preserved separately.
