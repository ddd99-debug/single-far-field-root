# The derivative that changed the statement

[Submitted version and dates](../history/README.md) · [corrected proof, Appendix F](appendices/editorial_scope.tex) · [full estimate](appendices/analytic_foundations.tex#L615)

At line 1364 the submitted text assigned an $H^{1/2}\to H^{-1/2}$ small operator bound to the difference of the **whole differentiated expressions**. For $r>0$ this would leave the input undifferentiated. A uniform scaling of the sphere changes the degree-$\ell$ multiplier at order $\varepsilon(\ell+1)$. Rotation derivatives introduce another factor of order $\ell^r$. This rules out the stronger claim.

Set $A(z)=\Lambda_{X_z}-\Lambda_b$ and $f_z=f\circ R_z$. The bound belongs to $\partial_z^q A(z)$ for $0\le q\le r$. The product satisfies

$$
\partial_z^r(A(z)f_z)=
\sum_{j=0}^r {r\choose j}(\partial_z^{r-j}A(z))\partial_z^j f_z .
$$

Consequently the $H^{-1/2}$ output norm is bounded by $C_r\varepsilon\sum_{j=0}^r\|\partial_z^j f_z\|_{H^{1/2}}$. Exact rotation moments give the same-width map

$$
\Lambda_X-\Lambda_b:\mathcal A_\tau^{r+1/4}\longrightarrow\mathcal A_\tau^{r-3/4}.
$$

The uses are $r=0,4$ in the stated twelve-derivative neighbourhood. The smallness estimate feeds the actual normal multipliers, projected inverse and analytic iteration. No extra angular margin is taken. The October audit identified the distinction. A single patch at the hunk starting at line 1361 changed 12 lines of context and text into 22. The revised TeX also makes the interior modulus interval and the terminal regularity range explicit. The new reading edition preserves these mathematical passages verbatim.

The earlier service result covers the submission. The two editorial reports concern equivalence and completeness of the later edition. Neither is an external referee report.

## Reading the original cross-references

Four references in the historical v003 named Proposition 2.2. The current edition labels them **Theorem 2.2**. See lines 172 and 274 of [the physical construction](sections/physical_realization.tex#L172) and lines 110 and 302 of [the compact return](appendices/compact_return.tex#L110). In [line 60](sections/physical_realization.tex#L60) the earlier collective reference to lemmas included Propositions C.4 and C.5. It now reads “Results”. These are naming errors. The numbers and mathematical targets are unchanged.

The full differentiated estimate is [Lemma B.11 on page 25](main.pdf#page=25), especially [equation (B.19)](appendices/analytic_foundations.tex#L673). The base estimate (B.5) alone is insufficient.

[Compare the actual hunk](../examples/line-1364.diff.txt) · [Run the version audit](../docs/revision.md) · [Locate each reader edit](../history/edits.tsv)
