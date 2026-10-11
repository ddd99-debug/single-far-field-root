# Literature applicability check and the remaining analytic obligation

Author max2, round18. This is a route audit, not a new accepted result.

## Exact reading and retrieval

The targeted question was whether an analytic Cauchy/Fuchsian theorem
already supplies the missing uniform complete-column estimate after the
joint normalization. Two statement-level Matlas searches found no theorem
with a checked match to the present composition-and-integral operator.
Those search results are not cited as mathematical premises.

The exact primary source read is M. S. Baouendi and C. Goulaouic,
*Problèmes de Cauchy pseudo-différentiels analytiques*, Journées EDP
(1975), pp. 27--41, also printed in Astérisque 34--35 (1976).
DOI: [10.5802/jedp.123](https://www.numdam.org/item/10.5802/jedp.123.pdf).
The downloaded PDF and once-extracted text are
`workers/max2/downloads/baouendi-goulaouic-1975.{pdf,txt}`. The full text
was read, including the proof outline and its explicitly deferred steps.

Their Theorem 1 concerns an evolution equation with analytic
pseudodifferential spatial operator of order one on a compact analytic
manifold. Proposition 2 provides a Banach-scale norm bound of the form
C/(s-s')^d for analytic pseudodifferential operators of order d.
The abstract evolution theorem on p. 38 requires the uniform first-order
loss C/(s-s') and continuity in the time parameter; joint holomorphy
requires holomorphic operator and source dependence. Their spaces are
defined using factorially weighted iterated analytic vector fields.
The proof controls commutators and analytic kernels; it does not assign
order one to an arbitrary formal differential-operator series.

Mandai's *The method of Frobenius to Fuchsian partial differential
equations*, J. Math. Soc. Japan 52 (2000), was located at its primary
publisher, but the attempted full PDF download failed. No theorem or
definition from that paper is used. The unrelated locally cached arXiv
paper 2311.09844v3 was excluded after checking its title.

## Applicability outcome

There is no paid application of the above theorem here. The exact
normalized Schur equation is not an evolution equation with a supplied
analytic order-one generator. FULL_SYSTEM.md(10) even rules out treating
that natural operator itself as a fixed finite-order differential
operator. This does not rule out an analytic pseudodifferential or
compatible reduction; its actual operator bounds still have to be proved.

For the complete logarithmic alternative, an adequate theorem application
would have to identify an analytic generator in an explicit Banach scale,
prove its uniform loss estimate, and control the complete reconstruction
on the particular canonical solutions. The finite formal logarithm and
its first coefficient do none of those things. All mixed integral words
and both nonresonant characters belong to those obligations. This is the
same interface isolated in the fully read accepted fact and historical
recovery audit; it is not a new claim that every separate factor must
be bounded on arbitrary inputs.

The positive first-row result in FULL_SYSTEM.md(19g) is consistent with
an eventual order-one organization, but supplies only one transverse
coefficient. Its constant is not an all-gap analytic symbol bound.
Consequently no external theorem is imported into the candidate proof,
and no external reference entry is needed for an eventual submission of
that candidate as presently written.

## Concrete next closure test

Use the complete right-reduced system

    Tcal'=(I-Z')[diag(T_p)-Bred'].

Its first off-diagonal row is now explicitly linear on the whole cone.
The useful open question is an all-gap estimate on the actual reduced
rows together with the full nonresonant reconstruction, or a direct
estimate of their signed complete columns. Every quotient must continue
to act on the entire preceding equation and its source. A calculation of
another isolated strip is worthwhile only if it identifies or falsifies
a proposed general closure law. No further coefficient expansion was
performed merely to accumulate cases.
