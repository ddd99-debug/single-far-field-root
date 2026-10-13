# A2 self-review and explicit real-source bound

AUTHOR self-review only; not independent acceptance. Old derivation bytes
are preserved. This note qualifies the dependency wording in section 6 of
DERIVATION_002 and supplies the short direct calculation it needs.

## Exact correction of the read interface

A1 record 002 equation (7) states formulas for Re f_R and Re f_I, rather
than by itself for the full complex germs. Its equation (6) also makes their
imaginary parts smooth Herglotz fields; together these imply the limiting
statement used in A2 record 002. Referring to equation (7) alone there is
imprecise. The limits are valid, and the following direct calculation removes
that optional A1 real-component dependency entirely. It does not use an
antiunitary closure argument or finite-dimensional regularity inference.

## Actual real paired sources and full correction factors

Write S_j=C_j+i I_j for its real kernels at real observation points. Here

    I_j a(x)=int_Gamma_j sin(k|x-y|)/(4pi|x-y|) a(y)dS_y
            = H b_{j,a}(x),
    b_{j,a}(omega)=k/(16pi^2) int_Gamma_j exp(-ik omega.y)a(y)dS_y. (20)

The factor follows by integrating exp(ik omega.(x-y)) on S2, which gives
4pi sin(k|x-y|)/(k|x-y|). Both sides extend entirely. In particular

    ||b_{j,a}||_infinity <= k ||a||_L1/(16pi^2).               (21)

All source integrals use the complete walls. Let a1=q=q_R+i q_I and
a2=r=r_R+i r_I be the ORIGINAL actual normal data. From S_j a_j=p inside
Dj, taking real and imaginary parts there gives

    C_j a_{j,R}=cos(kd.x)+I_j a_{j,I},
    C_j a_{j,I}=sin(kd.x)-I_j a_{j,R}.

Consequently the continued germs associated to the real shell components
e_R and e_I are EXACTLY

    f_R=cos(kd.z)+I_j a_{j,I}+i I_j a_{j,R},
    f_I=sin(kd.z)-I_j a_{j,R}+i I_j a_{j,I}.                 (22)

These formulas hold with j=1 AND j=2. To check they are the same continuation,
apply (2)-(3) of DERIVATION_001 to e_R and e_I at real zeta=k omega. It gives

    I_1 q_R=I_2 r_R,       I_1 q_I=I_2 r_I                    (23)

as entire functions. Thus both separated sources and both actual real
Cauchy datasets are retained, not independently selected real densities.

Put N_j=||a_{j,R}||_1+||a_{j,I}||_1. Bound (10) of DERIVATION_002 and (21)
give, for z_t=x0-itd,

    |exp(-kt)f_R(z_t)-exp(ik d.x0)/2|
      <= exp(-2kt)/2 + min(N1,N2)(1-exp(-2kt))/(8pi t),

    |exp(-kt)f_I(z_t)-exp(ik d.x0)/(2i)|
      <= exp(-2kt)/2 + min(N1,N2)(1-exp(-2kt))/(8pi t).        (24)

The exponentially small opposite-direction plane component and the complete
smooth correction are both displayed. None is silently omitted. This proves
the two nonzero limits of record 002 with explicit source factors, without
assuming positivity or using a one-wall regularity assertion.

For each j define endpoint integrals B_{j,R},B_{j,I} by (12) with its real
source. Their deficits J_{j,R}=f_R-B_{j,R} and J_{j,I}=f_I-B_{j,I} obey

    |exp(-kt)J_{j,R}-exp(ik d.x0)/2|
       <= exp(-2kt)/2 + min(N1,N2)(1-exp(-2kt))/(8pi t)
          +||a_{j,R}||_1/(4pi sqrt(t^2-Rj^2)),

    |exp(-kt)J_{j,I}-exp(ik d.x0)/(2i)|
       <= exp(-2kt)/2 + min(N1,N2)(1-exp(-2kt))/(8pi t)
          +||a_{j,I}||_1/(4pi sqrt(t^2-Rj^2)).               (25)

This is a direct real-source hostile check: reality, the full paired normal
constraints, and the complete outgoing-layer imaginary corrections preserve
the common atomic contribution. It does not show that the original same-data
pair exists. A genuinely new conormal restriction would have to contradict
(25), rather than claim that taking real sources already deletes its limit.

## Self-review coverage and remaining boundary

Read A2 DERIVATION_001 and DERIVATION_002 FULL after saving. Checked the
distribution sign, characteristic exponential factors, support separation,
sphere-integral constants, square-root modulus inequalities, and distinction
between null kernel loci and solution singularities. This is author checking,
not an independent reviewer or service verdict. No executable calculation,
floating-point scan, search call, or new source was used.

The sole first open arrow remains a new actual paired-source estimate making
exp(-kt)J1 tend to zero. The present equations quantify why taking the
difference of the two continuations does not provide it. No N/X/CB/SC claim
is promoted.

Terminal verdict: CHECKPOINT.
