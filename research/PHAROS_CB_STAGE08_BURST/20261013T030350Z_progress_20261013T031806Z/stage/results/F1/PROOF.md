# F1: signed pairing for the existing actual cosine-model field

Status: exploratory helper candidate, no native submission or acceptance.
First formula saved at the first natural derivation point on 2026-10-13.

Use the exact X25 circle chart and put V=(1-kappa X)^(1/2)U.
The full equation is

    V_XX+V_YY+a(X)V_theta theta+c(X)V=0,
    a(X)=kappa^2/(1-kappa X)^2,
    c(X)=k^2+a(X)/4.

For any two EXISTING solutions V,W in the common real analytic collar,
with no projections or deletion of their lower Taylor coefficients,

    partial_X(bar W V_X-V bar W_X)
    +partial_Y(bar W V_Y-V bar W_Y)
    +partial_theta[a(X)(bar W V_theta-V bar W_theta)]=0.       (F1.1)

This follows by multiplying the V equation by bar W and subtracting V
times the conjugate W equation. Both coefficients are real and a does
not depend on theta. If both fields vanish on either actual sheet, the
normal flux there vanishes exactly, including its theta-normal component.
Thus the Green pairing on transverse cuts of the complete local sector
is conserved; its inner-cut limit is zero at the intersection circle.
This is a correlated signed identity for the actual full field. It is
not a positive norm bound and by itself does not imply V=0.

Next task: derive the exact row form, test whether a lawful second
solution or differentiated field yields a coercive pairing, and keep
the complete second-wall defect and original DtN source visible.
