# Standard-source audit for the filled Dirichlet spectral interface

Main read at20:06UTC, Stage07. This is source accounting, not acceptance.
Original author source: John K. Hunter, Notes on Partial Differential
Equations, revision18June2014, https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Exact browser readback saved alongside this note. Direct PDF download was
attempted once and failed curl35 SSL_ERROR_SYSCALL; no local PDF/hash or
complete-book reading is claimed. Earlier Hunter sources remain preserved.

Hunter Theorem3.45, printedpp.73--74 (PDF78--79), states compact embedding
for bounded W_0^(1,p) families on any bounded open set into L^q for
1<=p<n and1<=q<p*=np/(n-p). Its full translation/interpolation proof was
read. Our specialization is n=3,p=q=2; O is bounded and u is actually proved
H_0^1 by the distance cutoff. No regularity of the entire boundary is needed.

Section4.10, printedpp.108--109 (PDF113--114), Theorem4.25 and full proof,
uses the compact self-adjoint resolvent to give a complete orthonormal
eigenbasis, finite multiplicities and eigenvalues tending to infinity.
Here A=-Delta_D has real identity principal coefficients, zero lower term
and the variational zero-Dirichlet domain. The bounded-open-set form context
and preceding Fredholm proof were read. Complexification preserves the
Hermitian realization. Do not use the display's strict first eigenvalue
inequality when O is disconnected; it is unnecessary for this argument.

The coordinate product/orthogonality and numerical phase-compression
estimates in MAIN01 are separately proved, not imported from Hunter or
claimed novel. A future whole candidate must list these precise standard
inputs in external_refs and check the actual O domain; an empty citation
list plus 'no external input' would not explain the compactness/spectral
steps to an evidence reviewer. Full old accepted scopes remain unchanged.
