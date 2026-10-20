# Post-first-freeze physical-units clarification

Contributor: P. This is a small proposed correction to C002's wording,
not an independently reviewed repair or a change to its normalized
operator theorems.

Reviewed C002 SHA256:
`425cd4e4a54098f64aff52da59db3857d2b72849adc38df5be36b16b3f050f97`.

Preceding first-report SHA256:
`766a20e895486f5cf57a9420cf9473848ff0661ed41e6d11ac69f8dfc2586e2a`.
Its freeze occurred at 2026-10-20T16:37:22.7207183Z.
This correction was written afterward; exact date/hash binding is in
`CORRECTION_BINDING_003.json`. No old file is edited.

## Exact correction

C002 performs the change y=k O^T x, Oe1=d. Its subsequent a,2a are
dimensionless radii. The sentence after C(2.2) should call
C_a Q/a and C_a B/a the **normalized-coordinate** normal derivatives.
If the quantities are instead labelled physical, their formulas are
\[
 q_{\rm in}^{\rm phys}=\frac{kC_a}{a}Q,\qquad
 b_{\rm trial}^{\rm phys}=\frac{kC_a}{a}B,\qquad
 q_{\rm out}^{\rm phys}=\frac{kC_a}{a}Q^+.
 \tag{1}
\]
The corresponding physical normal speeds are
\[
 h_{\rm phys}=\frac akH,\qquad
 g_{\rm phys}=\frac akG.                                   \tag{2}
\]
The derivative products are therefore unchanged:
\[
 h_{\rm phys}q_{\rm in}^{\rm phys}=C_aHQ,\quad
 g_{\rm phys}b_{\rm trial}^{\rm phys}=C_aGB,\quad
 g_{\rm phys}q_{\rm out}^{\rm phys}=C_aGQ^+.
 \tag{3}
\]
Consequently neither complete normalized trace equation changes.
The physical outer DtN and its normalized version satisfy
\[
 \Lambda_s=(a/k)\Lambda_{\rm phys}.
 \tag{4}
\]
This also preserves \(Q^+=B-\Lambda_sT\).

For the scalar optical condition, physical outer arclength is
\(ds=(2a/k)d\theta\). Both its control integral and its flux acquire
the same factor \(2|C_a|^2\). Thus its exact dimensionless form is
\[
 \int_0^{2\pi}G\,\ell\,d\theta
 =-\Im\int_0^{2\pi}(\Lambda_sT)\overline T\,d\theta.
 \tag{5}
\]
Since ell is strictly positive, a real constant G pays this scalar
condition exactly. No conclusion about the full moving-trace equation
is altered.

The endpoint physical radii are \(a(1+H)/k\) and \(a(2+G)/k\).
The original incident coefficient stays one:
\(\exp(i y_1)=\exp(ikd\cdot x)\).
The far field is composed with O^T, without another amplitude power
of k, because the original denominator already contains sqrt(k r).
The physical square inequality has constant \(36a^2/k^2\); combining
it with the physical Helmholtz energy identity again gives 36a²<1.

This resolves only the identified units sentence. P's correction itself
has received no independent check. It does not promote either C002
result to a terminal theorem or certify a larger-scale trial.
