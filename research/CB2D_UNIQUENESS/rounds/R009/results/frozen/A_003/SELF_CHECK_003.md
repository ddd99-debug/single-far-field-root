# A003 author reconstruction and nonzero collar moment

This is an author self-check, not a FIRST_REPORT, fresh nonauthor audit, Rethlas verification or Lean certificate. Terminal verdict remains CHECKPOINT, grade D.

## 1. Endpoint matching and continuation

The actual path is delta_u=(sigma alpha_u)^(-1)*alpha_u. Its initial point has w=bar(z(s_u)); its final point has z=z(s_u). The two local endpoint sections are allowed to be in different S charts. A fixed middle segment gives an entire evaluation-coordinate contribution. Neighboring prefixes add exactly an initial inverse reflected tail and a final actual tail, so local endpoint sections glue. This proves analytic continuation along the physical path z(alpha), rather than merely asserting it from endpoint existence.

The original inner field has canonical single-valued physical germs all along this path in G_-. Equality at the outer basepoint therefore identifies the continued zero-data integral with the original U. The physical evaluation point is never assumed to lie in S.

The same statement for each inner-wall source kernel uses its full E/Ec/log equation and its actual R-based branch. It is not deduced from closedness of a one-form on a multiply connected source domain. The outer-source kernel is not passed through its own wall without correction: the actual Cauchy jump (2.8) is retained and the long path uses the inner source.

## 2. Tangential cancellation and normal recovery

At the collar, write a_epsilon=F_epsilon,z+i*f_epsilon/(2*tau), and a_ref*z_A'(W)=-conjugate(a_other). Then

\[
 H_Z=a_\epsilon+Q_{z,\epsilon}=\frac{i f_\epsilon}{2\tau},
 \qquad H_W=\overline{a_{\epsilon^*}}+Q_{w,\epsilon}
                         =-\frac{i f_\epsilon}{2\bar\tau}.
\]

Thus the material normal derivative, with nu=-i tau, is

\[
 \partial_\nu H=-i\tau H_Z+i\bar\tau H_W
              =\frac12f_\epsilon+\frac12f_\epsilon=f_\epsilon.
\tag{S.1}
\]

The same half terms cancel in the tangential derivative and add in the normal derivative. No spurious q=0 inference remains after both endpoints are retained.

## 3. An explicit nonzero actual moment on the assumed collar

The paid actual tangency equation is

\[
 (F_{\epsilon,z}+i f_\epsilon/(2\tau))\tau
                           +F_{\epsilon,w}c'=0.
\]

Eliminating c' between the two rows, with
Delta=q F_2,w-bar(q) F_1,w, gives

\[
 F_{1,z}F_{2,w}-F_{2,z}F_{1,w}=-\frac{i\Delta}{2\tau}.
\]

The actual nonlocal moments from (3.5)/(3.7) therefore obey

\[
 \boxed{Q_{z,1}F_{2,w}-Q_{z,2}F_{1,w}
                       =\frac{i\Delta}{2\tau}\ne0.}
\tag{S.2}
\]

All quantities belong to the original fixed source and the actual finite-layer collar. This is not an arbitrary-density model. It specifically rules out erasing both kernel-variation moments in the transported endpoint calculation. The determinant identity itself was already part of the local source system; substituting the new integral representation exposes why the nonlocal terms cannot simply be set to zero. It does not contradict the actual collar or constitute S/I progress.

## 4. Full-source cancellation and period boundary

The ordinary source-kernel form theta_K is only used on its actual transported branch. Applying the same prefix construction and then integrating against the complete q gives (4.4), whose boundary value is exactly the original inner-wall Sq=p. The difference between the two reflected-trace source formulas (5.6)/(5.7) is exactly 2H_delta and hence zero. This is an explicit completed cancellation.

For the plane, ordinary theta_P is entire and closed, but dXi is nonzero by (5.2). The zero-data U period cancellation cannot be imported into the reflected-plane periods (5.3). The actual outer oval cancels with its reflected copy as a path; its individual plane period is the nonzero-or-unknown complete expression (5.4), not an assumed zero.

The physical reflected trace g_alpha now exists on the selected inner arc. Global coverage, path-independence, full-annulus H2 regularity and zero inner trace are not paid. The conditional whole-wall pairing is -conjugate(F(d)), so a later use must preserve all hypotheses rather than promote local traces to a global separator.

## 5. Scope and evidence

No physical model or floating-point computation was performed. All formulas are direct symbolic derivations in the manuscript; file hashes only verify bytes. The local formulas do not change the original angular mu or the original R005/R008 scope. C's original A001 review is not an audit of A002/A003; C's wording note is respected and C9 is not adopted. The actual-oval covariance result remains author D scope.

All 001/002 checksum entries were checked unchanged. No native interface or service was retried, and these files are not native memory records.
