# F1 derivation 008 — Green form between the two actual second-order words

This supplements records 006–007 so that a pairing WITH a second-order
word is not confused with the pairing BETWEEN TRU and RTU. Same J-U001,
same transverse a, axial R, c=d cross a, and actual entire q.

## Exact Cauchy data, including the unpaid normal jets

Let W=TRU and Z=RTU. Put

    f=beta t.grad q+alpha r.grad q
                             +(t.grad beta-H alpha beta)q,
    g_R=r.grad q-H beta q,

    g=t.grad g_R-(S t).grad(beta q)
                  -alpha[H g_R+Delta_Gamma(beta q)+k^2 beta q]. (8.1)

All gradients in (8.1) are tangential. This is the actual trace pair of W,
not freely chosen data. It retains derivatives of H, beta and the tangent
fields when the displayed operators are applied. For clarity the second
q-derivative part of g is

    Hess_Gamma(q)(t,r)-alpha beta Delta_Gamma q;

its remaining terms are EXACTLY those in the unexpanded expression (8.1),
including the connection derivatives implicit in t.grad(r.grad q).
No curvature or zeroth-order term is discarded.

Since W-Z=T_c U, define

    f_c=gamma q, gamma=c.nu,
    g_c=c_T.grad q-H gamma q.

Then the complete data of Z are (f-f_c,g-g_c).

The outgoing source representation is correspondingly

    W(x)=integral_Gamma[
              partial_nu_y Phi(x-y) f(y)-Phi(x-y)g(y)]dS_y, x in G,

and the analogous formula with (f-f_c,g-g_c) holds for Z. The original
entire p is annihilated by BOTH words. All densities here are the actual
Cauchy traces of those words; no separate source choice is permitted.

## The full mixed identity and its actual remainder

Writing H for the same Hermitian Green flux, direct substitution gives

    H(W,Z)
      = Im integral conjugate(f)g
           -1/(2i) integral[
                 conjugate(f)g_c-conjugate(g)gamma q].     (8.2)

The right side retains (8.1), hence all tangential source derivatives and
curvatures. These are the exact remaining boundary terms if one tries
to use this mixed form as an independent pressure-moment reconstruction.

The full farfields are G_W=i k(a.omega)R_SF and
G_Z=G_W-i k(c.omega)F, so the same form equals

    k^3/(16 pi^2) integral_S2[
       (a.omega)^2 |R_SF|^2
        -(a.omega)(c.omega) conjugate(R_SF)F].              (8.3)

No incoming modes or tails are removed; (8.3) is the full differentiated
outgoing Green identity. This is a concrete higher-jet source correlation,
but it is individually fixed by F for each obstacle.

## What cancels under noncommutativity

The norm of the commutator combination is exactly

    H(W,W)+H(Z,Z)-2 Re H(W,Z)
       = H(T_cU,T_cU)
       = integral_Gamma gamma c_T.J
       = k^3/(16 pi^2) integral_S2(c.omega)^2 |F|^2.        (8.4)

This cancellation uses the exact BOTH Cauchy jumps
(f_c,g_c); omitting g_c would leave a spurious source term.
Thus the mixed second-word positivity reduces in this particular
noncommutative combination to the known transverse translation radiation
form. It does not isolate C1's symmetric pressure moment.

Other individual entries such as (8.2) still contain (8.1). They are not
identified with integral x_l nu_i |q|^2, and there is no proof here that
their actual jets can be eliminated to determine that moment. The
higher-order source correlations might become useful with a new
geometrical input; their common value alone is not such an input.

## Scope, proof and checks

Equations (8.1) follow from the general Killing Cauchy recurrence (6.3).
Equations (8.2) and (8.4) are expansions of the FULL boundary Green form,
and (8.3) follows by substituting the two exact angular farfields.
The source formula follows from the outgoing exterior Green representation
with material-outward normal. For either obstacle all integrations stay
in its own fluid or on its own wall.

This is a local continuation of the same concrete test, not an abstract
operator countertest or a new physical construction. It makes no
claim that all higher-word combinations have been ruled out.
First open arrow remains the physical elimination/restriction of the
actual jet terms needed to recover or constrain the SAME C1 tensor G.
FRESH_NOT_SUBMITTED; NOT_FORMALIZED; N/X/CB/SC OPEN.

