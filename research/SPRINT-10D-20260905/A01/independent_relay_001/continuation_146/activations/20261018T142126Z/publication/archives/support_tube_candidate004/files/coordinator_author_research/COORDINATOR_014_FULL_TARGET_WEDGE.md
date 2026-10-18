# C146 input014: pay FULL ambient target openness, not only s_target=0

AUTHOR_RESEARCH calculation for the current actual tube/cap test. This addresses a possible scope gap in input013: a target slice s_target=0 is not an ambient neighborhood. Check the calculation before using it.

Let a target be (A_t,B_t,S_t) with Re A_t>0 and t=Re B_t<0, and S_t arbitrary complex. These are OPEN ambient conditions near the post-contact portion. For source coordinates in T_A set
 B=b-B_t, x=Re b>0, X=Re B=x-t>0, Y0=Im B, v0=Im S_t,
 q=(a-A_t)B+(s-S_t)^2.
Put z=s-S_t. The source-tube inequality is exactly
 Re A_t+Re(q/B) > Q(z),
 Q(z)=Re(z^2/B)+(Im z+v0)^2/x.
Its positive-definite quadratic part is the one in input013, with determinant -t/(x|B|^2)>0. Its unique minimizer is
 z_*(b)= i v0 B/t,
 and direct substitution gives Q(z_*)=v0^2/t.
Thus with zeta=z-z_*(b),
 Q(z)=Q_quad(zeta)+v0^2/t,
 Q_quad(zeta)>=0.

The q-preserving homotopy which contracts zeta to zero therefore remains in T_A. In explicit source variables:
 s_lambda=S_t+z_*(b)+lambda*(s-S_t-z_*(b)),
 a_lambda=A_t+[q-(s_lambda-S_t)^2]/B,
 b_lambda=b.
It lifts with w fixed on w^2=q. At lambda=0, after choosing sqrt(B) on Re B>0 and setting Z=w/sqrt(B), the domain is
 Re(Z^2)>-A_eff,   A_eff=Re A_t-v0^2/t>0,
 times the b right half-plane. This is the same contractible strip, now for EVERY target in the stated ambient open wedge. All source points during the contraction remain inside the ACTUAL paid tube; this is not a supplied new target-field domain.

The global primitive uses the translated source coordinate s-S_t and B=b-B_t in place of s and b; target constants are held fixed under source derivatives. The full source Helmholtz metric and Green form are unchanged by these translations. Check the exact global regularization. If it works, the compact CLOSED lifted tube-period zero statement is an ambient-target result on this wedge and can legitimately be used to reject a full-germ cap shortcut, rather than merely a slice restriction.

This still does not show that a particular arriving correction is such a closed lifted tube cycle. Preserve that membership test, the complete boundary root labels and the original Cauchy charge. Do not promote a static cap comparison to the actual target/source transport or a new Q-zero arrival. Do not infer control at the balanced far target merely from this post-contact wedge.

