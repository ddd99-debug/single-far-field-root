# Actual secant normalization error — do not inherit the old draft

Lead direct algebra check, 2026-10-05 current C115 turn. Original B drafts002–004/current DERIVATION snapshot, C005/C006 and received root steering002 are preserved byte-exact in lead/failures/001_SECANT_BETA_ORIGINALS with path/hash binding. The finding is mathematical, not a tool error or independent review.

Set eps=1-t0, w=t0+(eps^-1-i t0 C)z, q=|w|, t=q/(eps+q), phi=-arg w. The raw diagnostic residual requires the SAME factor as C114,

    beta_true=(1-t)/eps=1/(eps+q).

The drafts instead defined beta_old=eps/(eps+q). This gives beta_old(0)=eps, not1, and 1-t=beta_old, not eps beta_old. Also

    t exp(-i phi)=w/(eps+q)=beta_true w,

not beta_old w. With the displayed fixed J0,J1, the correct whole identity is

    R=beta_true M_current[J0+z J1].

The old printed right side is eps times this raw residual. At the anchor both zero residuals conceal this error, so a zero check alone does not validate it. The t,u,phi path itself and their derivatives do not change, but every beta-prefactored finite residual, return, source budget and endpoint coefficient must be checked. The local quadratic return derived directly from the actual path agrees with beta_true(0)=1, not beta_old(0)=eps.

For D=|eps^-1-i t0 C| the actual real endpoint coefficients are

    beta_true z ->1/D,
    (1-t)u(z) ->eps U/D.

Thus the qualitative U!=0 persistent auxiliary-load caveat survives; the printed eps^2 U/D coefficient is wrong. U=0 remains an essential exception. No nonzero U or new physical obstruction is inferred.

The corrected finite source norm and complex-domain estimates must be rebuilt, not merely have one beta symbol replaced. For example at C=0, beta_true=1/(1+z/eps), with the same possible pole -eps and a removable radicand zero; at general C the physical phase/source curve still has the same radicand zeros. The fixed-source geometry response M[J0+z J1] remains an available object for a larger geometry-parameter domain, but its physical restoration uses beta_true and the actual flux line.

This is an author-side repair gate. No current draft has independent or service acceptance. Preserve originals, freeze repaired versions separately, and rederive every affected physical identity before adoption.
