# Why the derivative of the input matters

[Original sentence](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/SUBMITTED_PROOF_REQ1.md#L1364) · [Correction](../examples/line-1364.diff.txt) · [Lemma B.11](../edition/main.pdf#page=25) · [Appendix F](../edition/main.pdf#page=46)

Line 1364 of the original draft bounded a differentiated product using only the norm of the undifferentiated input. A small change in the radius of a sphere shows why that bound fails.

Uniform scaling changes the degree-$\ell$ multiplier by a term of order $\varepsilon(\ell+1)$. Taking $r$ rotation derivatives can introduce a further factor of order $\ell^r$. For $r>0$ the proposed $H^{1/2}\to H^{-1/2}$ bound for the whole differentiated expression cannot hold uniformly in $\ell$.

## The correction

Write $A(z)=\Lambda_{X_z}-\Lambda_b$ and $f_z=f\circ R_z$. The small operator bound holds for $\partial_z^q A(z)$ with $0\le q\le r$. Applying the product rule gives

$$
\partial_z^r(A(z)f_z)=
\sum_{j=0}^r {r\choose j}(\partial_z^{r-j}A(z))\partial_z^j f_z .
$$

The output norm in $H^{-1/2}$ is therefore bounded by $C_r\varepsilon\sum_{j=0}^r\|\partial_z^j f_z\|_{H^{1/2}}$. The rotation moments give the estimate at the same angular width,

$$
\Lambda_X-\Lambda_b:\mathcal A_\tau^{r+1/4}\longrightarrow
\mathcal A_\tau^{r-3/4}.
$$

The argument uses $r=0,4$ in the stated twelve-derivative neighbourhood. The input norm here already includes the derivatives needed for the normal multipliers, projected inverse and analytic iteration. This is why the correction preserves the angular width. See [equation (B.19)](../edition/appendices/analytic_foundations.tex#L673) and the [October reconstruction](https://github.com/ddd99-debug/single-far-field-root/blob/97593d915cfe8ff095c889f64cd5d113aa6d0c26/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/J1364_EXPOSITION_SCOPE.md).

## Which text changed?

The [patch](../examples/line-1364.diff.txt) replaces a 12-line passage beginning at line 1361 with 22 lines including context. The October editors also clarified the interior modulus interval and the range of regularity. [Two subsequent readers](../docs/revision.md) checked the edited argument and the contents of the package.

The 25 December reading edition corrected four references to Theorem 2.2 in the [physical construction](sections/physical_realization.tex#L172) and [compact return](appendices/compact_return.tex#L110). It also changed a collective reference to “Results” at [line 60](sections/physical_realization.tex#L60) because the list included Propositions C.4 and C.5. The [edition table](../history/editions.tsv) identifies the files.
