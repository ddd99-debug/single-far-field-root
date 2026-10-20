# Original-source gate for the qualitative C153 candidate

Author-assessed status: PAID_FOR_EXACT_SCOPE — the pointwise physical
asymptotic used below. This is a source certificate for review, not an
independent acceptance of the candidate.

## Source identity and actual reading

- paper_id: Majda-PNAS-1976, DOI **10.1073/pnas.73.5.1377**.
- Author/title: Andrew Majda, *The inverse problem for convex bodies*.
- Journal: PNAS 73(5) (1976), 1377–1378.
- theorem_id: **Theorem 1**, printed page 1377; definitions immediately before it.
- arXiv id: not applicable.
- Publisher: https://www.pnas.org/doi/pdf/10.1073/pnas.73.5.1377 .
- Original scan catalogue: https://pmc.ncbi.nlm.nih.gov/articles/PMC430295/?page=0 .
- Actual linked original image:
  https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4828/430295/e625b0a63d0b/pnas00035-0007.png .
- Original image SHA-256:
  `6451b28e8e11c6a0ba3113fd9495fd8103400054e25e42b92da06ad86c70ebd5`.

Both pages were read as publisher-parsed text. The original scanned p.1377,
and separately its enlarged definition and theorem-formula excerpts, were
visually read. The conjugation bar, negative incident exponent, positive
theorem exponent, and normal numerator were checked in those images.
The scanned theorem page and enlarged excerpts are present in this local
workspace under sources/ for visual checking, with exact byte bindings.
The coordinator's private publication filter may omit those article images
from the remote GitHub tree and retain their public URLs, hashes, and this
read record instead. No statement here asserts that an image omitted by
that filter exists remotely. All mathematical definitions, the restricted
theorem actually consumed, and the physical mapping are supplied below
as text and are inline in the native-ready proof field.

The announcement explicitly refers its proof to Majda's CPAM 29 (1976),
261–291, DOI 10.1002/cpa.3160290303. That 31-page proof was not read in this
activation. The announcement's proof-context paragraph was read: it describes
Kirchhoff analysis with a time-dependent parametrix and glancing-ray results.
We use the announced original theorem as the standard external dependency
authorized by TASK. We do not present its proof-method paragraph as a complete
new proof of the outgoing error.

## Complete external statement consumed: three-dimensional Dirichlet case

Let \(B\) be a bounded smooth strictly convex body in \(\mathbb R^3\)
with positive Gaussian curvature \(\mathcal K\).
For a unit \(\omega\), let \(u_s(x,\omega,\lambda)\) be the actual outgoing
solution of
\[
 (\Delta+\lambda^2)u_s=0\quad\hbox{outside }B,\qquad
 u_s|_{\partial B}=-e^{-i\lambda x\cdot\omega},\qquad\lambda>0 .
\]
Define
\[
 a_s(\zeta,\omega,\lambda)
   =\lim_{r\to\infty}r e^{-i\lambda r}u_s(r\zeta,\omega,\lambda),
 \qquad
 s(\alpha,\omega,\lambda)
   =\overline{a_s(-\alpha,\omega,\lambda)} .
\]
For each fixed \(\alpha\ne\omega\) let
\[
 N_M={\omega-\alpha\over|\omega-\alpha|},\qquad
 y^+=\nu_B^{-1}(N_M).
\]
Then there are finite \(C_{\alpha,\omega}\) and
\(\lambda_{0,\alpha,\omega}>0\) such that
\[
 \left|s(\alpha,\omega,\lambda)
   -e^{i\lambda y^+\cdot(\omega-\alpha)}
      \mathcal K(y^+)^{-1/2}R_D^M(\alpha,\omega)\right|
 \le {C_{\alpha,\omega}\over\lambda},
 \qquad\lambda>\lambda_{0,\alpha,\omega}.                    \tag{M}
\]
Here \(R_D^M=R^\infty\) is **the original paper's Dirichlet reflection
coefficient**, not a coefficient inferred from a later convention.
It is real, frequency independent, smooth, and nonzero off the diagonal.

The only property of its displayed normalization consumed in this proof is
the following exact factor structure: a real power of the positive number
\(|\alpha-\omega|\) (hence a strictly positive factor), multiplied by
\(N_M\cdot\alpha\), multiplied by the
Dirichlet limit of
\[
 {N_M\cdot\alpha+\gamma\over -N_M\cdot\alpha+\gamma}.
\]
That last limit is 1, and
\[
 N_M\cdot\alpha
 ={\,\omega\cdot\alpha-1\,\over|\omega-\alpha|}
 =-\tfrac12|\omega-\alpha|<0.
\]
Consequently \(R_D^M\ne0\). A real power of this strictly positive length
is strictly positive and smooth. No numerical simplification of the
original coefficient, and specifically no asserted numerical prefactor
in place of \(R_D^M\), is part of this frozen candidate. This deliberately
avoids making an unnecessary exponent transcription carry the result.
The full coefficient remains exactly the coefficient in (M).

Statement (M), including its nonzero coefficient, is the precise restricted
content consumed. The announcement treats additional dimensions and boundary
conditions, which are not imported. Its modulus-limit assertion follows
from (M); it is not substituted for (M)'s complex estimate.
Only fixed-angle constants are used. No angular uniformity is inferred.

## Physical convention map

| Source object | Physical object and reason |
|---|---|
| \(\lambda>0\) | \(k>0\), with no frequency or unit conversion |
| \(\omega=-\delta\) | \(e^{-i\lambda x\cdot\omega}=e^{ik\delta\cdot x}\), coefficient one |
| \(u_s(x,-\delta,k)\) | \(u_B^s(x;k,\delta)\), by the identical PDE, Dirichlet data and outgoing uniqueness |
| \(a_s(\theta,-\delta,k)\) | \(A_B(\theta;k,\delta)\), since both are the coefficient of \(e^{ikr}/r\) |
| \(\alpha=-\theta\) | \(A_B(\theta;k,\delta)=\overline{s(-\theta,-\delta,k)}\) |
| \(N_M\) | \((\theta-\delta)/|\theta-\delta|\), the outward body normal (into the exterior domain) |
| \(y^+\cdot(\omega-\alpha)\) | \(y^+\cdot(\theta-\delta)\), reversed by the conjugation |

Thus, with \(\nu_B(y)= (\theta-\delta)/|\theta-\delta|\),
\[
 A_B(\theta;k,\delta)=a_B(\theta,\delta)
     e^{ik(\delta-\theta)\cdot y}+O_{\theta,\delta}(k^{-1}),
 \quad
 a_B=\mathcal K(y)^{-1/2}
       \overline{R_D^M(-\theta,-\delta)}\ne0 .                 \tag{P}
\]
The coefficient is specified by the original physical theorem; it is not
freely chosen. The conjugation changes the phase and must not be omitted.
The normal points into the exterior, namely outward from the convex body.
Indeed its dot product with physical incidence is
\(-|\theta-\delta|/2<0\), identifying the illuminated reflection point.

## Instantiation and translation check

For \(P(x)=\sum(x_j^4+x_j^2)-1\), its Hessian is
\(\operatorname{diag}(12x_j^2+2)>0\); its only critical point is 0 and
\(P(0)=-1\). The compact regular level \(P=0\) bounds the smooth strictly
convex \(K\). For a nonzero tangent vector \(v\),
\(\mathrm{II}(v,v)=v^T(\nabla^2P)v/|\nabla P|>0\).
Both principal curvatures and their product are positive. The Gauss map
is a smooth bijection with nonsingular derivative: uniqueness follows
from strict convexity of supporting planes and existence from compactness.
Thus every source hypothesis used in (M) holds for the fixed actual \(K\).
No change of the prescribed \(\delta\) is needed.

For any translation \(b\), uniqueness gives
\[
 u_{B+b}^s(x;k,\delta)=e^{ik\delta\cdot b}u_B^s(x-b;k,\delta),
 \quad
 A_{B+b}(\theta;k,\delta)=
    e^{ik(\delta-\theta)\cdot b}A_B(\theta;k,\delta).           \tag{T}
\]
In source notation the corresponding factors are
\[
 a_{s,B+b}(\zeta,\omega,\lambda)
   =e^{-i\lambda(\omega+\zeta)\cdot b}a_{s,B}(\zeta,\omega,\lambda),
 \quad
 s_{B+b}(\alpha,\omega,\lambda)
   =e^{i\lambda(\omega-\alpha)\cdot b}s_B(\alpha,\omega,\lambda).
\]
They agree with the positive source phase in (M). In (P), the support
point becomes \(y+b\), curvature and \(R_D^M\) are unchanged, and the
phase gains exactly \((\delta-\theta)\cdot b\), as required by (T).

## Scope and source exclusions

The field and limit in (M) are actual single-frequency outgoing objects.
There is no time cutoff, frequency convolution, partial mode projection,
or approximate field in their definition. A local test patch used later
does not alter this complete response.

Petkov–Stoyanov, MSRI 47, §2 was read as a convention/proof-context
cross-check, not as a replacement carrying proof. Its boundary, Green
formula and printed leading sign are not imported to change \(R_D^M\).
No claim that all its cited local-energy/glancing steps were independently
reproved is made. The retrieved arXiv search results are not premises.
CPAM, unfinished Stefanov notes, and filtered-kernel results are not
additional unproved bridges in this candidate: (M) itself supplies the
actual pointwise error as the expressly identified classical dependency.
