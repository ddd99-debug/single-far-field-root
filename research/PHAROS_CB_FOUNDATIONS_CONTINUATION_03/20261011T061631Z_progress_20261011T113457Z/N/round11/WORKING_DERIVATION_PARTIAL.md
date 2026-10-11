# Divisor-sensitive physical energy probe — working derivation

AUTHOR / UNVERIFIED, max controlled round11, same stage20261011T061631Z.
No fact_submit turn is allocated or used. This file is a timely partial
derivation; its final version and scope will be frozen separately.
Accepted dependencies:9777c4cd61c4e2fd and ccec61f8b1a236b2 only.
The round10 bodies are preserved unchanged. MAIN18 is exposed advice,
not a correctness premise. General N/X/CB/SC remain OPEN.

## Objects and the two direct attempts

Keep the original strictly nested matching CB pair, fixed k>0,d in S2,
coefficient-one plane p=exp(ik d.x), complete walls Gamma_-/Gamma_+,
complete shell Omega, actual total field U, q=partial_nu- U and
r=partial_nu+ U. Each normal points out of its own material.
The outgoing inner Dirichlet Green function has L G=-delta, L=Delta+k²,
and P(x,y)=partial_nu_y G(x,y). For real smooth h,

  v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
  w_h=Vh=v_h|Gamma+,  Ah=Im(bar(r)w_h).

Let H=ker A in real L2 and H0=closure_L2(H intersect C-infinity_R).
Do not identify these spaces. Throughout the probe h is the SAME
actual element of H intersect smooth, normalized by ||h||_L2<=1.

On an ACTUAL regular divisor chart x=x(s,t) suppose

  r=rho r0,  rho=e(s,t)t^m,  m>=1,  e and r0 nonzero.

Here rho,e are real analytic, r0 is complex real-analytic, and all
chart and source coefficients are fixed by the original pair.
Accepted9777 gives w_h=r0 c_h with c_h real analytic. Put

  Q=|r|²=rho²|r0|²,  d_epsilon=epsilon²+Q,
  f_epsilon=epsilon²/d_epsilon,
  g_epsilon=-Re(bar(r)w_h)/d_epsilon,
  E_epsilon=w_h+r g_epsilon=f_epsilon w_h.

Every epsilon>0 gives a genuine real smooth outer shape speed, but
neither its norm nor its available deformation interval is uniform.
The sought estimate concerns partial_t^m E_epsilon on a smaller chart.

Attempt 1: commute the actual field with the multiplier f_epsilon and
transverse derivatives, retain the exact collar-metric commutator,
and apply the real Rellich identity on the COMPLETE shell. A cutoff
in the test is permitted; removing part of the physical shell/source
is not. The outer normal-trace term and volume forcing are to be
kept, with their full qP representations.

Attempt 2: if this identity leaves a source term unpaid, test the
smallest moment and then all j<m directly using the actual point/jet
Green functions at (s,0). Retain both Re(r bar(lambda))=0 and
Re(q partial_nu- Z_lambda)=0 whenever a joint transpose is invoked.

The general endpoint remains every coefficient function of every
actual primitive contour remainder, including isolated and singular
real zeros and all multiplicities. A finite regular-stratum Sobolev
order is not substituted for that endpoint.

## First concrete identity, before final sign and scope audit

Use a shell-side Fermi collar X(s,t,n)=x(s,t)+n nu_+(x(s,t)), n<=0.
Write g_ab(n) for its two-dimensional metric, J_n=sqrt(det g_ab),
b=partial_n log J_n and beta^b=J_n^(-1)partial_a(J_n g^{ab}). Then

  L=partial_n²+b partial_n+g^{ab}partial_a partial_b
       +beta^b partial_b+k².

Extend f_epsilon constantly in n. Put p=m-1 and
phi=eta(n) chi(s,t) partial_t^p(f_epsilon v_h), with eta=1 near0
and zero away from the outer collar, chi compactly supported in the
actual chart. Both original walls and the complete source remain.
Let X=gamma(n)nu_+, gamma=1 near0 and zero near the inner wall.

The complete-shell Rellich identity is

  integral_Gamma+ (|partial_n phi|²-|grad_Gamma phi|²+k²|phi|²)
   = integral_Omega R_epsilon,

where

  R_epsilon=2 gamma Re((L phi) conjugate(partial_n phi))
      +(gamma'-b gamma)|partial_n phi|²
      -[gamma partial_n g^{ab}+(gamma'+b gamma)g^{ab}]
                       Re(partial_a phi conjugate(partial_b phi))
      +(gamma'+b gamma)k²|phi|².

The inner flux is exactly zero because the TEST phi vanishes near the
inner wall, not because hq was removed. Every phi and Lphi is obtained
by applying its displayed differential operator to
-integral_Gamma- h q P(X(s,t,n),y), over the full original inner wall.
At the outer wall partial_n phi=chi partial_t^p(f_epsilon zeta_h),
zeta_h=-integral_Gamma- h q partial_nu+ P. This outer term stays.

The exact commutator to be expanded in the final body is

 L partial_t^p(fv)=partial_t^p((Delta f)v+2g^{ab}f_a v_b)
 -sum_(j=1)^p binom(p,j)[(partial_t^j b)partial_n
       +(partial_t^j g^{ab})partial_a partial_b
       +(partial_t^j beta^b)partial_b]partial_t^(p-j)(fv).

All derivatives of the denominator are generated without deletion by
f_0=epsilon²/(epsilon²+Q) and

 f_alpha=-(epsilon²+Q)^(-1)
             sum_(0<beta<=alpha) binom(alpha,beta) Q_beta f_(alpha-beta),
 Q_alpha=sum_(alpha1+alpha2+alpha3+alpha4=alpha)
     multinomial(alpha;alpha1,alpha2,alpha3,alpha4)
     rho_alpha1 rho_alpha2 (r0)_alpha3 (bar r0)_alpha4.

Set delta=epsilon^(1/m), A_*(s)=|e(s,0)r0(s,0)|²,
F_s(u)=1/(1+A_*(s)u^(2m)), and a(s,n)=eta(n)chi(s,0)v_h(X(s,0,n)).
The first singular Rellich layer, integrated in u=t/delta, is

 delta^(2m-1) integral R_epsilon(s,t,n)J_n(s,t)dt
   -> -C_m(s) partial_n[J_n(s,0)gamma(n)g^{tt}(s,0,n)|a(s,n)|²],
 C_m(s)=integral_R |partial_u^m F_s|² du>0.

Indeed the principal Lphi term is g^{tt}a F_s^(m+1), and
integral F_s^(m+1) F_s^(m-1)=-C_m. The remaining principal metric
stress is precisely the derivative of J_n gamma g^{tt}. Thus this
leading signed volume term reproduces the outer |w_h(s,0)|² coefficient;
it does not set it to zero. This will be justified with full tails,
source kernels and cutoff terms in the final version.

An actual-source stress test is available: common translations have
w_h=-r(b.nu_+) and hence vanish to order m on this chart. Nevertheless
some such translation is nonzero on its normal cylinder t=0,n<0.
For that SAME smooth h in ker A, the leading normal total derivative
above integrates to0 but has nonzero absolute integral. Consequently
an absolute-value estimate of the commuted Rellich volume density can
diverge like delta^(1-2m) even when the true boundary H^m error decays.
This tests a specific energy-estimation step, not uniqueness or the
existence of a nonliftable actual source.
