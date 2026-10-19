# R011 coordinator: complementary-current substitution with its actual source

2026-10-19. Author calculation, not independent acceptance and not a new exclusion. Same R011 activation and original fixed `p=exp(ik d.x)`. The original native main and C are independently executing the saved MAIN_002/C_002 prompts; this note does not claim their result in advance.

Let `V=p+s` on a genuine source-free original fluid region. Put `w=conjugate(p)V=a+ib`, `z=1-w=-conjugate(p)s` and `j_f=Im(conjugate(f) grad f)`. Direct expansion gives

```
j_V = j_w + k |w|² d,
j_s = j_z + k |z|² d,
j_z = j_w - grad b,
j_V-j_s = grad b + k(2a-1)d.                    (1)
```

Both `w,z` solve `Delta f+2ik d.grad f=0` inside this region. Thus the divergence of (1) is exactly `Delta b+2k d.grad a=0`. The two complementary zero sets are disjoint, but this algebra supplies no positive sign or bound on their geometry.

For a complete actual comparison cell `C`, `w=0` on its entire boundary. The total current has zero normal trace, while

```
j_s.n = -partial_n b - k d.n.
```

For every legitimate smooth real test `H` on the closure (or its justified Sobolev extension), integration of (1) therefore gives

```
0 = integral_C j_s.grad H
    + integral_C grad b.grad H
    + k integral_C (2a-1)d.grad H.               (2)
```

Substituting the actual scattered-current normal trace and integrating `b` by parts reduces (2) exactly to the weak imaginary drift equation. It is not an independent zero-energy estimate. At cell vertices all quantities are actual own-domain limits; no discontinuous adjacent-arc capacity data are used. The singular real quotient `v/u` from B001 is not a legitimate substitute for `H` without its recorded nodal terms.

On a genuine strict N2 annulus only, take the C001 weighted capacity test `H_epsilon`, equal to one on the inner original wall and zero on the outer wall, with `div(t_epsilon grad H_epsilon)=0` and `t_epsilon=|z|²+epsilon²`. Retain both original outgoing-flux orientations: the annular inner outward flux of `j_s` is `-R`, where `R=||F||²/(8pi)>0`. The integral of `d.grad H_epsilon` is zero, since each complete closed wall has zero integrated normal. Since `b=0` on both walls, the exact substitution is

```
R = integral_A grad b.grad H_epsilon
    + 2k integral_A a d.grad H_epsilon
  = integral_A [ b grad log(t_epsilon) + 2k a d ].grad H_epsilon.   (3)
```

For each fixed positive epsilon, integration by parts and the weighted harmonic equation justify the second line. It implies the ordinary Cauchy bound

```
R² <= C_epsilon integral_A |b grad log(t_epsilon)+2k a d|²/t_epsilon,
C_epsilon = integral_A t_epsilon |grad H_epsilon|².
```

No upper bound incompatible with `R` has been proved. No epsilon-to-zero bound is assumed near zeros of `s`. Formula (3) is a way to see the retained drift/body contribution; it is not a new source exclusion or a replacement for C001's curl/phase accounting. An X0 cell must not be substituted for this two-component annulus.

The full X0 source remains present even in this gauge. Using the old exact zero extension `Z=W1+W2-W* = p-S Sigma`, set `w=conjugate(p)Z` globally. Then

```
Delta w+2ik d.grad w = conjugate(p) Sigma,
Delta b+2k d.grad a = Im(conjugate(p) Sigma),
div j_Z = 0,
div j_(Z-p) = -Im(conjugate(p) Sigma).            (4)
```

Here `Z=0` on the actual source support; the products are interpreted with its continuous zero trace. Every original wall distribution and coincident-piece multiplicity in `Sigma` is retained. Thus the global version of (1) retains exactly the original optical source term. Integrating it cannot turn the nonzero outgoing budget into zero by deleting `Sigma`.

These calculations identify an exact cancellation and the unpaid term. They leave X0, general X2, N2, M and original CB2D unproved. They do not independently review any participant's new theorem, alter R005 C, or reopen the frozen R009 route.
