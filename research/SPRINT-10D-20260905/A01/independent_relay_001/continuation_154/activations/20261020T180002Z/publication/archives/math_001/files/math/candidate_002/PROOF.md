# Complete proof boundary and angular corollary

AUTHOR_RESEARCH. The full unchanged candidate_001, including its carrying
physical foundation, is supplied in `carried_candidate_001/`.
Its proof is consumed in full, not its author status or any historical verdict.
The regional source estimate, threshold algebra, principal branches,
physical zero propagation, and complete-space pairing are proved there.
This file supplies the only refinement.

## Lemma: a collision forces a nonzero component with angular degree at least two

Assume a collision for the original plane \(p\). The actual field \(U_D\)
vanishes on both walls. Signed coordinate permutations preserve both walls,
the Helmholtz equation, and the outgoing condition. Thus every finite
linear combination of spatial transforms of \(U_D\) is still zero on
both walls and is the actual field for the corresponding transformed
incident combination. These are consequences of the assumed original
collision; no new illumination measurement is hypothesized.

If at least two coordinates \(d_i,d_j\) are nonzero, apply the odd parity
projectors in \(x_i,x_j\) and the even projector in the remaining coordinate.
The projected incident field is
\[
 -\sin(kd_i x_i)\sin(kd_j x_j)\cos(kd_h x_h),
\]
which is not identically zero. The projected total field is odd in both
\(x_i,x_j\). No spherical harmonic of degree 0 or 1 has these parities.
Orthogonality under the two sign changes therefore removes those degrees
on every sphere where the field is defined.

If only one coordinate of \(d\) is nonzero, say \(d_i=\pm1\), first take
the even projection in all coordinates and then subtract its transform
under the swap of coordinates \(i,j\), with \(j\ne i\). The resulting
incident field is
\[
 \cos(kx_i)-\cos(kx_j)\ne0.
\]
The total field is even in all coordinates, so has no degree-one part.
Its spherical average is zero, since a coordinate swap preserves spherical
measure and the field is a difference under that swap. Thus it also has
no degree-zero part.

Call the projected shell field \(w\). It is nonzero. Otherwise unique
continuation would make its total field zero in the connected exterior
of \(D\), so its nonzero entire incident combination would be outgoing.
The entire outgoing uniqueness theorem from the carried foundation
forbids that. Therefore \(w\in H^1_0(\Omega_\rho)\) is a nonzero
Helmholtz eigenfunction at the original \(k^2\).

Extend \(w\) by zero outside the shell. Zero trace makes this an
\(H^1(\mathbb R^3)\) function. The extension preserves every parity and
permutation used above, because the shell is invariant. For almost every
radius its angular slice belongs to \(H^1(S^2)\) and has no degree 0 or 1.
This justifies using the full-sphere angular inequality even where a
sphere only partly intersects the shell.

## Lemma: adding the retained angular energy

The spherical harmonic eigenvalues of \(-\Delta_{S^2}\) are
\(\ell(\ell+1)\). The preceding degree exclusion gives
\[
 \int_{S^2}|\nabla_S w(r,\theta)|^2\,d\theta
        \ge6\int_{S^2}|w(r,\theta)|^2\,d\theta
\]
for almost every \(r\), using the zero extension.
Consequently
\[
 E_{\rm ang}:=\int_0^\infty\!\int_{S^2}|\nabla_S w|^2\,d\theta\,dr
       \ge {6\over R_{\max}^2}\|w\|_{L^2(\Omega_\rho)}^2 .          \tag{A1}
\]
The last step uses \(r\le R_{\max}\) on the support.

The calculation in Lemma 6 of the carried regional proof applies to the
RADIAL energy alone:
\[
 E_{\rm rad}:=\int\!\int r^2|\partial_r w|^2\,dr\,d\theta
  \ge\int_{\Omega_\rho}
       {\pi^2|w(x)|^2\over(1-\rho)^2R(\widehat x)^2}\,dx
  >{\pi^2\over(1-\rho)^2R_{\max}^2}\|w\|_2^2.                    \tag{A2}
\]
Strictness uses \(R<R_{\max}\) away from the eight body-diagonal
directions, which have volume measure zero. A nonzero \(L^2\) function
cannot be supported there. Density from compactly supported smooth
functions justifies A2 for \(H^1_0\), as in the carried proof.

The exact energy decomposition is
\(\int|\nabla w|^2=E_{\rm rad}+E_{\rm ang}\).
Since \(w\) is a nonzero shell eigenfunction, A1--A2 prove
\[
 k^2>{\pi^2/(1-\rho)^2+6\over R_{\max}^2}.                         \tag{A3}
\]
No angular energy was counted twice.

## Theorem

### statement

The complete scoped theorem is the three claims in `STATEMENT.md`.
It retains the original plane, physical object, and every eigenspace
multiplicity. It is not a claim to solve the unresolved full C154 target.

### proof

The complete carried regional proof proves claim 1 at every positive \(k\).
Thus a remaining collision must have \(\rho\ge\rho_*\).
In that interval the right side of A3 is at least \(k_\dagger^2\),
contradicting \(k\le k_\dagger\). The strict A3 proves the closed frequency
endpoint. This proves claim 2.

Lemma 7 of the carried proof is an identity for the actual full responses
and the entire eigenspace. Its strictness requires only noncollision,
which claims 1--2 now provide in the stated ranges. It therefore proves
claim 3 with exactly the same signs and complete-space distance bound.

No unproved local-density or source-cycle theorem enters this proof.
The remaining-regime research notes are explicitly outside its premises.
