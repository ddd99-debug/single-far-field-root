# Independent analytic review of the optical radial-row elimination

CHECKPOINT

RH_MODE=RETHLAS_ONLY. NONAUTHOR review, no author file edits, no verifier or descendants. This report reviews the analytic optical statement and the complete-response derivation of the radial cancellation. It does not certify the interval rank-seven computation.

## Frozen inputs

- `phase_082/tasks/R3/RADIAL_OPTICAL_COMPATIBILITY.md`, SHA256 `1ec1aabae7c9d583401280b6bad54bd37ebb8d9416d0f69d62afa993217355e7`, read in full.
- `phase_082/tasks/R3/RESONANT_SCHUR_ADDENDUM.md`, SHA256 `b82ad20fb2925926b38a030c72a57713c2d642f63f27cd8e416d8860f695231a`; analytic sections1–4 reconstructed independently. Later sections were inspected only to identify computation and scope boundaries.
- `phase_082/tasks/R1/FINITE_CUTOFF_COST_ADDENDUM.md`, SHA256 `3a58a4feef4bb840e46f165242d0f219622311f85263b86bd10b8e49cf1b2822`, read for the exact actual finite correction, resonance retention and unmatched-tail interpretation.

The seed geometry, true exterior field and phase were already independently checked in the R4 review. The present conclusions are not inherited from a verifier result.

## 1. Complete optical identity and the cap limit

With A=sqrt(4pi), c=k/(8pi²), and the normalization s=e^(ikr)F/(4pi r)+O(r^-2), the smooth Herglotz total field has outgoing coefficient (-2pi i/k)(g+icF_g) and incoming coefficient (2pi i/k)g(-theta). Zero imaginary flux follows from the complete sound-soft boundary, including every component. The resulting norm identity expands to

    c²||F_g||² -2c Im integral F_g conjugate(g)=0.

Thus Im integral F_g conjugate(g)=(c/2)||F_g||². Both its sign and its normalization agree with the explicit radial seed: substituting F0=-(4pi A/k)e^(-ix)sin x yields the same positive value on both sides.

For real epsilon, g_n=(1-epsilon)/A+epsilon a_n with smooth nonnegative unit-mass caps tends distributionally to the desired constant-plus-plane illumination. The incident fields converge with all derivatives on each fixed compact set; continuity of the true exterior problem and smooth angular response kernels give angular C^m convergence of F_(g_n). The term integral F_(g_n)a_n tends to F(d). The two divergent g_n norm terms have already been canceled before this limit. There is no L² norm, self-pairing or evaluation inequality for delta_d anywhere in the argument.

Consequently the exact physical identity

    Im[(1-epsilon) integral F/A+epsilon F(d)]
      =k||F||²/(16pi²)

is correct for each actual obstacle. It uses one common actual incident field; it does not add measured matched illuminations.

## 2. Difference identity, seed normal and projection

Subtracting the two identities uses

    ||F_b||²-||F_a||²=2 Re <Favg,Delta>,

which is correct for the stated first-variable-linear inner product. Since c conjugate(F0)=-(2/A)e^(ix)sin x, the seed real functional is

    Q0(Delta)=A^-1 Im(e^(2ix)Z),   Z=integral Delta.

Explicitly, Im Z+2sin x Re(e^(ix)Z)=Im(e^(2ix)Z). The sign in the exact rearrangement

    Q0(Delta)=-epsilon Im[Delta(d)-Z/A]
                 +c Re <Favg-F0,Delta>

therefore checks independently.

The estimate |Z|/A<=A||Delta||_infinity and the L²-to-C⁰ area factors give exactly

    |Q0(Delta)|<=eta||Delta||_infinity,
    eta=|epsilon|(1+A)+(k/(2pi))||Favg-F0||_infinity.

The point evaluation is controlled in C⁰, not in L². All fields are smooth actual far fields, so these quantities exist.

For n0=i e^(-2ix)/A, direct integration gives Q0(n0)=1 and ||n0||_infinity=1/A. Hence Pi f=f-n0Q0(f) is a bounded real-linear projection onto ker Q0. If the complete Pi Delta vanishes, Delta=t n0 with t=Q0(Delta) real. The exact estimate yields |t|<|t| unless t=0 whenever eta<A. Conversely Delta=0 trivially implies Pi Delta=0. Thus the claimed equivalence is correct.

This is a statement on the actual residual image under the explicit quantitative condition; it is not an equivalence for arbitrary far-field functions. Pi removes one real scalar equation, not a complex mode and not the complete radial harmonic. Pi Delta=0 remains an infinite-dimensional equation. The sufficient bound is local near epsilon=0 and Favg=F0; it cannot itself hold at epsilon=1, since the term |epsilon|(1+A) already exceeds A there. Nothing here reaches the original unit-plane endpoint.

## 3. Analytic two-wall mixed derivative and radial cancellation

The mixed boundary trace in Schur equation(3) is correct in fixed radial graph coordinates:

    B_j=-h_j partial_r v_kappa-kappa_j partial_r v_j^H
                -h_j kappa_j partial_r² U0.

It follows by the two-parameter chain rule on each actual zero wall. There is no missing normal-variation term in these coordinates. The supplied fixed-exterior pullback with exact outer DtN gives a genuine twice-differentiable physical field for fixed finite smooth controls; no arbitrary complex load or field through a material is used. The mixed incident derivative is zero, so the mixed scattered derivative is outgoing.

The real kernel identification is also correct. For a real shell eigenfunction f=c1 j_n+c2 y_n, the outgoing function (c2+i c1)H_n has imaginary part f and real values on both zero endpoints. Conversely a kernel shape pair gives this type of outgoing continuation. The two real wall controls are recovered by dividing its real boundary values by the nonzero constant phased q_j. This retains the shell eigenspace rather than deleting it.

The Wronskian identity gives Im(W'(r_j))=W(r_j)/(k r_j²|H_n(kr_j)|²), and hence f_n'(b)/f_n'(a)=a²/(b²R_n). Substitution into the two-wall boundary functional proves the cokernel formula(6), with the stated sign for Delta=F_b-F_a.

After phase normalization, the only surviving low-degree imaginary contribution is -h_j f_n'Y_n. Products of an input kernel degree n<=3 and output degree m<=3 only see third degrees at most6, so unmatched true modes above L>=6 have zero projection into this finite block. They remain in the full residual. The resulting normal-product matrix is real symmetric. For the radial row, h_bn=(b/a)R_n h_an and the derivative ratio above make its two complete-wall terms cancel exactly. The radial column then vanishes by symmetry. The degree-zero correction itself is zero at both endpoints. No numerical singular-value test is needed for this radial cancellation.

The exact exhaustion E={degrees0,3} and rank exactly seven additionally use the separate interval calculations in sections5–6. I did not replay their code or certify their interval arithmetic. They remain AUTHOR_EXACT_UNREVIEWED in this review; the analytic statements just checked must not be used to promote that grade.

## 4. Independent differentiation of the optical identity

For the actual two-parameter family, at the seed Delta=0, Delta_t=0 and Delta_epsilon=R^L. Differentiate the exact difference identity once in epsilon and once in t. Terms containing Delta or Delta_t vanish, including the derivative of the explicit epsilon-dependent evaluation functional. The remaining terms are exactly

    Q0(Delta_(epsilon,t))=c Re <F_kappa,R^L>.

R1's chosen finite real correction makes the complete residual derivative R^L have zero coefficients in every degree <=L; the actual high tail is retained. The degree0/3 kernel control gives F_kappa only in those degrees. Orthogonality proves the right side is zero for L>=6, independently confirming the radial cancellation.

In fact this optical cancellation does not need the interval proof that the only resonances are0 and3. The already exact bound y²<56 forces every shell resonant degree to be <=6. Thus any actual kernel field has support <=6, still orthogonal to R^L for L>=6. This observation does not certify rank seven; it only isolates the optical-zero conclusion from that computation.

The degree-zero outgoing Hankel multiplier -4pi i/k also gives the same radial functional as Q0, up to its fixed real basis normalization. Its phase is e^(2ix), not e^(ix) alone. Thus the wall and optical normals agree.

## 5. Correct interpretation and first open arrow

No unsupported analytic implication was found in the bound optical statement. The missing radial row represents redundant optical compatibility on the local actual residual image. It does not supply a new static obstruction, and it does not prove that a physical iteration is impossible. The formal unreduced eight-row first-order matrix lacks an inverse; that is a different claim from failure of a correctly reduced nonlinear equation.

Conversely this repair supplies no full function-space right inverse, no uniform-in-L estimate, no nonlinear remainder control and no convergent admissible continuation. Neither the finite correction nor Pi deletes the high residual tail. A potential radial free parameter and a finite nonradial block do not resolve the infinite-dimensional physical problem.

First open arrow: solve the complete projected nonlinear residual with real admissible wall controls and estimates sufficient for actual continuation, rather than finite-mode fits. The original unit-plane uniqueness/counterpair alternatives remain unresolved.

## Evidence and reproducibility

Reproduce the flux cancellation, c conjugate(F0), Q0(n0), area factors and mixed differentiation algebra directly. Reproduce the independent wall cancellation from the radial Wronskian and both source-bearing boundary terms. The present report contains no numerical computation or claimed replay of rank-seven intervals. Native theorem retrieval returned unrelated statements, none imported; the complete exterior flux foundations were already read in staged C087 REQ3 AppendixA. No verifier, model launch, service change or formalization was performed.
