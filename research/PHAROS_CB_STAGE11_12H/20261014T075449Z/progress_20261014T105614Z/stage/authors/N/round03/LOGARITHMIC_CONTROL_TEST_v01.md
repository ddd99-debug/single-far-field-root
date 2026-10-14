## The original rho-weighted control form has the same unpaid boundary return

The preceding single-scale cutoff made the rho^2-weighted extension
energy small. The conditional-fiber calculation instead uses the
rho-weighted gradient energy. A logarithmic test pays that distinction
on the SAME actual collar; it is not a change of physical geometry.

Fix the collar width delta>0 and smooth real h on the complete outer
wall. Choose smooth Phi:R->[0,1], zero on (-infinity,0], one on
[1,infinity), with bounded derivative. For 0<epsilon<delta/8 put

 L_e=log(delta/epsilon),
 zeta_e(n)=Phi(log(delta/n)/L_e),
 H_e(y,n)=h(y)zeta_e(n),

with zeta_e=1 at n=0 and for n<=epsilon, and zero for n>=delta.
All transition derivatives are included; zeta_e is smooth at both
ends because Phi is constant on the neighboring intervals. One has

 |zeta_e'|<=C/(n L_e) on epsilon<n<delta,
 |zeta_e|<=min(1,C log(delta/n)/L_e).

Since rho=n|Q|<=C n on this WHOLE collar, including critical r zeros,
the exact normal/tangential decomposition gives

 int rho|grad H_e|^2
 <=C||h||_2^2/L_e
      +C||h||_H1^2(epsilon^2+delta^2/L_e^2) ->0,          (15)
 int a|H_e|^2 ->0.                                      (16)

The second limit is dominated convergence using the accepted finite
measure a dx; no pointwise bound on a at critical wall points is used.
The elementary integrals behind (15) are
int_e^delta n^-1 dn=L_e and
int_0^delta n log(delta/n)^2 dn=delta^2/4.

Set M_e=H_e conjugate(U)_ext and
c_e=[L,H_e]conjugate(U), extended by zero as before. Product
differentiation gives

 ||M_e||_H1^2<=C_h(epsilon+delta/L_e^2) ->0,
 c_e=L M_e+h conjugate(r)delta_Gamma+
             ->h conjugate(r)delta_Gamma+ in H^-1.       (17)

Here int_0^delta log(delta/n)^2dn=2delta and
int_e^delta n^2|zeta_e'|^2dn<=Cdelta/L_e^2; tangential
product terms have still higher powers of n. The complete Fermi
formula (4) applies with h chi'/delta replaced by h zeta_e' and
h chi''/delta^2 by h zeta_e''. Thus no curvature term, transition
layer, or cross derivative has been suppressed in (17).

The ACTUAL source also obeys the stronger small direct-pairing estimate

 |int H_e f conjugate(U)|
       <=C_h||psi_a||_infinity(epsilon^3+delta^3/L_e) ->0, (18)

using mu<=C n^2 from (2) and
int_0^delta n^2 log(delta/n)dn=delta^3/9. Nevertheless,

 int c_e v=int_Gamma+ h conjugate(r)t-int H_e f conjugate(U),
 Tr_+R_-c_e=Tr_+W_h,
 FF4(R_-c_e)=FF4(W_h),
 partial_nu- R_-c_e=partial_nu- W_h.                    (19)

These are exact before the limit. Smallness in BOTH weighted control
forms therefore leaves the same full surface correction.

This identifies a precise source-specific continuity criterion, not
a new estimate. For smooth real H on the closed shell, vanishing near
the inner wall, define

 N_rho(H)^2=int a|H|^2+int rho|grad H|^2,
 K=v grad conjugate(U)-conjugate(U)grad v,
 L_f(H)=int H f conjugate(U)+int grad H.K.

The full divergence identity is

 L_f(H)=int_Gamma+ (Tr_+H) conjugate(r)t.                 (20)

It follows that the following statements are equivalent for this
PARTICULAR canonical response:

 (i) There exists a finite C_f such that
     |L_f(H)|<=C_f N_rho(H) for every such smooth real H.
 (ii) conjugate(r)t=0 as a distribution on the whole outer wall.
 (iii) t=0 on Gamma_+ and v=0 in G_+.

To prove (i)->(ii), insert H_e for every smooth real h; (15)--(16)
make its norm tend to zero, whereas (20) has the same fixed boundary
pairing for all e. Real tests annihilate both real and imaginary parts
of the complex density. The implication (ii)->(iii) uses the proved
continuity of the original moment and the dense nonzero set of r.
The reverse implication makes L_f identically zero. Thus a proposed
weighted-control continuity bound is already equivalent to the
nonradiation assertion it was meant to prove. No such bound is being
assumed here. The direct source term alone DOES obey

 |int H f conjugate(U)|
 <=(int a rho^2|psi_a|^2)^(1/2)(int a|H|^2)^(1/2),

so the entire unpaid continuity resides in its explicitly computed
commutator/current term. This pinpoints the source-specific missing
estimate, rather than requesting a universal Green invariant space.

For the ACTUAL real functions h=s,c in (14), use smooth bounded L2
approximants and a diagonal epsilon sequence in (15)--(18). The
imaginary return for s tends to C_perp and the real return for c to
C_parallel. Hence a continuity estimate only for these two actual
test sequences would already force the whole C_out to vanish.
No smooth divisibility at critical r zeros is inserted.

There is an exact local cost check on a compact noncritical outer
patch Sigma. Here a=O(n), so the original f=a psi_a is bounded in a
full neighborhood of that wall patch, after extension by zero into
G_+. The potential of a bounded source has continuous first derivatives:
the derivative kernel O(|x-y|^-2) is locally integrable, and its
near/far difference estimate gives continuity. Subtracting that local
potential leaves a homogeneous smooth field. Thus v is C1 there.
At the actual wall,

 K=t conjugate(r)nu_++O(n), rho=n|r|+O(n^2).

Consequently on the fixed normal patch epsilon<n<delta,

 int |K|^2/rho
       =log(delta/epsilon) int_Sigma |r||t|^2+O(1),
 int |Im K|^2/rho
       =log(delta/epsilon) int_Sigma |r|s^2+O(1),
 int |Re K|^2/rho
       =log(delta/epsilon) int_Sigma |r|c^2+O(1).         (21)

The complete surface Jacobian is included in the O(1) remainder.
These are conditional coefficient identities for the actual trace,
not assertions that any coefficient is nonzero. The inner wall has
zero current boundary trace because both v and U have zero trace.
All other interior and critical strata remain in the exact whole-shell
identities; (21) makes no claim of a global regular-stratum exhaustion.
It explains why Cauchy--Schwarz against a presumed finite
int|K|^2/rho would silently spend the desired outer nonradiation.

