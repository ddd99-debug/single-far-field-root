# Whole-candidate self-audit

AUTHOR_UNVERIFIED. This is an author consistency check, not native
verification and not a substitute for it.

1. **Actual data.** Fixed arbitrary \(k,d\) and coefficient-one plane
   precede the geometry. The material, complete boundary and own
   exterior are connected. Every field uses the complete exterior
   inverse, and every observation is a complete closed wall. No
   artificial disconnected target, physical extra illumination,
   finite-mode source, changed frequency or new cavity/port is used.

2. **Kernel sign.** With fluid normal \(-\nu\) at the inner boundary,
   Green gives the inner contribution \(+\int g\bar q\). Thus
   \(\ell(Kg)=-\mathcal M(g)\). The real dual representative of
   \(-\ell\) is \(i(b-\Lambda^-T)\). A36 uses the opposite sign
   for its named functional; the kernels agree. At \(-T\), the
   complete outgoing flux is strictly negative unless \(T=0\).

3. **Adjoint regularity and jump.** The source density is in
   \(H^{-1/2}(\Sigma_a)\), giving a full \(H^1\) incoming field.
   Continuity and jump \(-\lambda\) are retained. Positive source
   separation gives the finite \(H^s(\Gamma)\) conormal bounds.
   No derivative is taken through the source surface when continuing
   the projected field.

4. **The scalar is real and controlled.** The fixed test \(g_*\)
   has moment one. The scalar \(c=[K_ag_*,\lambda]_\mathbb R\) is
   real, satisfies \(|c|\le C\|\lambda\|\), and removes precisely
   the one moment. The residual conormal is bounded in \(H^{-s}\),
   then in \(L^2\) by interpolation with its independent \(H^s\)
   bound. No uncontrolled scalar minimizer is chosen.

5. **Quantitative estimate is proved, not assumed.** The exact
   zero-extension distribution has a small \(L^2\) surface density.
   A small ball at the fixed \(k\) gives a coercive source correction.
   The remaining field is homogeneous through the real smooth wall.
   Harmonic lifting to four dimensions and the explicit orthogonal
   harmonic expansion yield a radius-\(r,2r,4r\) inequality. Two finite
   chains give exponent \(\beta=2^{-(n+1)}\), including the initial
   Sobolev interpolation loss. Interior \(H^1\) estimation adds
   constants, not another exponent loss. The ball choices depend
   only on the fixed geometry.

6. **Complete enclosure is handled by the source jump.** The target
   is outgoing and extends inward only to a specified offset body.
   Green is applied on the complete exterior of \(\Sigma_{2a}\).
   Its term at infinity vanishes because \(Z\) and \(\bar v\) are
   both outgoing. The scalar contribution is exactly \(-c\ell(z)\).
   The annular complement is not assumed connected in a borrowed
   bounded-domain Runge theorem.

7. **Power exponent and target normalization.** The dual inequality
   is valid for every continuous real dual density, with factor
   \(M\|\lambda\|^{1-\beta}\|A'\lambda\|^\beta\).
   Tangent-line Young estimation gives
   \(\mu=(1-\beta)/\beta=2^{n+1}-1\). Separation of the compact
   image of a Hilbert ball plus a closed error ball yields the stated
   norm cost. All errors scale with the direct continuation norm
   \(M\); no weak-residual-to-strong-norm estimate is inserted.

8. **Smooth controls preserve the exact moment.** Approximate in
   the inherited \(H^{m+2}\) norm and subtract the moment times the
   fixed \(g_*\). Norm and trace convergence survive. One sufficiently
   late smooth approximant meets the fixed finite norm and accuracy
   bounds. There is no claimed uniform control of every derivative
   order simultaneously.

9. **Strong output and complex width.** The comparison field outside
   \(B_a\) is exactly the outgoing lift of its trace error.
   The complete original collar stays a positive distance outside
   \(B_a\). Interior factorial derivative bounds give one uniform
   complex radius. Equal-radius complex balls with real centers
   have real open overlaps whenever they intersect; Taylor
   continuations therefore glue to a single field. This does not
   require the wall itself to be analytic.

10. **Source transfer and physical costs remain separate.** The
    target continuation is an independent restriction on a fixed
    collar, not a preimage assumption on the controlled inner wall.
    The \(h,r\) decomposition is only a smooth multiplier identity.
    The packet supplies no physical realization, prescribed-response
    scale, actual residual ratio bound, changing-geometry uniformity,
    exact root or original equal-FF4 pair.

11. **Accepted inputs versus advice.** Only 710f3a7e2925744b at its
    fixed linear exterior scope and edce6d1507222d53's flux
    normalization are accepted inputs. A36 and the source cards
    are labeled advice; the changed carrying steps are internal.
    The primary Rüland--Salo theorem is not invoked under mismatched
    bounded-domain hypotheses.

12. **Administrative boundary.** No verifier call or mathematical
    computation is made. No other worker's private memory, new role,
    root strategy file, Goal, model/account or external messaging/
    publication is touched. The complete proof attempt is published
    as unverified global memory, and the mandatory timestamped report
    is written before the round ends.

No carrying gap was found in this author audit. The most useful
independent check is the complete P.md §§3--7 chain, especially
interpolation of the real quotient dual and the exact sign in (P23).
