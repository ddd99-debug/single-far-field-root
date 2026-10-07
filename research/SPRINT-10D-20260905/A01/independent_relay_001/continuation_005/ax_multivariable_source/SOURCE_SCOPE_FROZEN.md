# Ax source audit: verified single-variable statement and unverified multivariable extension

Date: 2026-09-09. Status: bounded source audit closed at the parent author's instruction. This is a source-scope record, not a proof of the obstacle-uniqueness problem or of the proposed general finite-center argument. No native verifier was called.

## 1. Primary material actually read

James Ax, *Transcendence and differential algebraic geometry*, Actes du Congrès International des Mathématiciens, Nice 1970, tome 1, pp. 483–485. The complete three-page article was read from the official proceedings extraction. The image of printed p. 483 was also inspected, because its OCR misrepresents the inequality signs. The article occupies zero-based PDF pages 520–522 in the 578-page volume. [Official ICM proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

Printed p. 483, statement (SF), gives the following assertion in normalized notation:

> For rationally linearly independent \(y_1,\ldots,y_N\in t\mathbb C[[t]]\),
> \[
> \operatorname{trdeg}_{\mathbb C}\mathbb C(y_1,\ldots,y_N,e^{y_1},\ldots,e^{y_N})\ge N+1.
> \]

The lower bound is **at least** \(N+1\), not strictly greater than \(N+1\). Ax identifies (SF) as a consequence of Theorem 1, whose statement starts on p. 483 and continues on p. 484. The short proceedings article states that theorem but does not provide a full proof of it.

Immediately after Theorem 1 on p. 484, Ax indicates extensions to several variables and to exponentials of commutative algebraic groups. However, these pages do **not** display the multi-derivation hypothesis, a common-constant-field definition, or the claimed Jacobian-rank lower bound. The indication of a several-variable extension is not a substitute for checking its exact formulation.

## 2. Direct one-variable germ corollary

The following is a direct normalization of the verified (SF), with its short justification supplied here. Let \(h_j\in\mathbb C\{t\}\) be holomorphic germs. Assume

\[
\sum_{j=1}^N q_jh_j\in\mathbb C,
\quad q_j\in\mathbb Q
\quad\Longrightarrow\quad q_1=\cdots=q_N=0.
\]

Then

\[
\operatorname{trdeg}_{\mathbb C}\mathbb C(h_1,\ldots,h_N,e^{h_1},\ldots,e^{h_N})\ge N+1.
\]

Indeed, \(y_j=h_j-h_j(0)\in t\mathbb C[[t]]\) are rationally linearly independent. Replacing \(h_j\) by \(y_j\) and \(e^{h_j}\) by \(e^{y_j}=e^{-h_j(0)}e^{h_j}\) does not change the generated field over \(\mathbb C\). Inclusion of convergent germs into formal series is injective, so the algebraic relations and their transcendence degree agree. This corollary needs no multivariable theorem.

## 3. What was not verified from Ax's original text

The desired stronger assertion was the following differential-field statement: for a characteristic-zero field \(F\), a family of derivations \(\Delta\), common constants \(C=\bigcap_{D\in\Delta}\ker D\), and elements \(h_j\in F,z_j\in F^\times\) satisfying \(Dz_j=z_jDh_j\) for every \(D\in\Delta\), rational independence of the \(h_j\) modulo \(C\) should imply

\[
\operatorname{trdeg}_C C(h_1,\ldots,h_N,z_1,\ldots,z_N)
\ge N+\operatorname{rank}_F(Dh_j)_{D\in\Delta,1\le j\le N}.
\tag{M: not source-verified here}
\]

This audit **does not certify (M)** or its exact scope. In particular, it does not certify from original text whether arbitrary families of derivations are allowed, whether commutation is required, or whether additional ambient-field hypotheses appear in the original formulation.

Ax's Annals article is bibliographically confirmed as *On Schanuel's conjectures*, Annals of Mathematics 93 (1971), issue 2, pp. 252–268, DOI 10.2307/1970774. Its publisher page and abstract were read, but the full article and the asserted Theorem 3 were **not obtained or read** in this audit. The abstract does not supply (M). [Publisher record](https://annals.math.princeton.edu/1971/93-2/p03).

The ordinary JSTOR PDF link returned a landing page rather than the full text. Other search results and a previous source note describing a later paper's restatement were not promoted to an original-text verification. At the parent's instruction, this bounded search stops here. No actual argument in this packet invokes (M).

## 4. Dormant two-variable applicability check

These elementary facts were checked independently of (M). They identify how an appropriately verified theorem could be applied later; they do not establish that theorem.

Let \(F=\operatorname{Frac}\mathbb C\{s,t\}\), the field of meromorphic germs at the origin of \(\mathbb C^2\). The partial derivatives \(\partial_s,\partial_t\) extend to \(F\) by the quotient rule and commute. Their common constants are exactly \(\mathbb C\).

For the last claim, write \(f=p/q\in F\), with \(q\ne0\), and suppose both partial derivatives vanish. Choose a connected small ball on which \(q\) is nonzero. On that ball the holomorphic function \(f\) has zero differential, so equals some \(c\in\mathbb C\). The identity theorem applied to \(p-cq\) on a connected representative polydisc then gives \(f=c\) as a germ. This argument does not require proving that the complement of the pole divisor is connected.

For holomorphic \(h_j(s,t)\), the germs \(z_j=e^{h_j}\) are units and satisfy both differential equations. The relevant rank would be the rank over \(F\) of the \(2\times N\) matrix with columns \((\partial_sh_j,\partial_th_j)^T\). Rank two means that one \(2\times2\) minor is a nonzero germ. Its value at the base point may still vanish. Thus generic germ rank must not be replaced by pointwise rank at one selected point.

The ordinary field \(\mathbb C(h,z)\) need not be closed under these derivatives. A theorem of the form (M) is applied in an ambient differential field and estimates the ordinary generated subfield. One should not silently assert that this subfield is itself a differential field.

Using only one partial derivative changes the common constant field; for example, \(\partial_s\) annihilates all meromorphic germs in \(t\). Consequently the two-variable \(N+2\) bound cannot be justified merely by replacing the two derivations with one or by citing (SF) without a separate slicing argument.

## 5. Limits of any later use

Even after an exact version of (M) is independently sourced, a proposed upper bound from two algebraic equations requires a separate height or independence argument. Two displayed equations can define the same relation. Nor does an arbitrary meromorphic function field on a two-dimensional analytic chart automatically have transcendence degree at most two over \(\mathbb C\).

The parent's replacement strategy uses the verified single-variable (SF) on slices and a separate analytic continuation argument. This source audit does not check that slicing argument, the finite-center determinant calculation, algebraicity of a zero surface, or any final uniqueness conclusion. The unused generic-rank route remains an unverified proposed application.

## 6. Artifact boundary

No downloaded full text is included in this public audit directory. The five existing private source artifacts and their exact byte hashes are recorded in `PRIVATE_SOURCE_MANIFEST.json`. This packet contains only this audit, that metadata, and a local hash record. Earlier source records and frozen mathematical packets were not modified.
