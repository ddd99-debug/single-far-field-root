# MAIN31 — regular real-component charts, including tangential complex zeros

Main personal derivation, same finite stage, 2026-10-11 13:46UTC.
AUTHOR / UNVERIFIED; no submission or general source-annihilation claim.
Native overlap searches before MAIN30 also locate max14's precise first
unpaid flux. This note develops that same outstanding question, not an
additional worker assignment. All actual source kernels stay unchanged.

## 1. The two cases in a regular real-component chart

Let U solve the actual Helmholtz equation on a compact interior chart.
Suppose one fixed real phase projection of U has nonzero gradient there.
Rotate that phase only as mathematical notation and choose analytic
coordinates (s1,s2,t) in which Re U=t. Their Jacobians and inverse
Jacobians are bounded on a smaller compact box. Write exactly

 U=t+i[g(s)+t b(s,t)],

where g=Im U(s,0) is real analytic and b is real analytic, obtained by
integrating the t derivative. The coordinate choice is local and its
nonzero-gradient hypothesis is explicit. It imposes no new physical
wall, incidence, source or matching family. If the nonzero projection
is Im U instead, the same calculation changes the phase argument of f
by a fixed constant and changes nothing else.

Either g vanishes identically on the connected analytic base chart, or
it does not. In the first case U=0 is the whole regular real sheet t=0;
the complete two-sided source jump is precisely max14/operator1322.
Do not discard it. The following argument treats the second case,
including points where grad_s g=0. They need not be transverse rank two.

## 2. Elementary quantitative sublevel estimate for g

Near each fixed zero of a nonidentically-zero analytic g, choose a real
direction x in the s plane and finite integer m>=1 with
|partial_x^m g|>=c>0 on a smaller box. A nonzero homogeneous Taylor
polynomial has a direction on which it is nonzero; continuity then
gives this bound, uniformly in the other coordinate. No general
analytic stratification or volume theorem is needed for this step.

For each fixed other coordinate, let E={x:|g(x)|<=a} have length L.
If L>0, choose m+1 points of E whose adjacent distances are at least
L/[2(m+1)], by successive measure quantiles (or limits of such points).
The m-th divided difference at these points is at most C_m a/L^m:
use its explicit sum g(x_j)/product_(i!=j)(x_j-x_i).
Repeated Rolle's theorem gives that divided difference as g^(m)(xi)/m!
at an intermediate point. Hence L<=C_(m,c) a^(1/m).
Passing from strict sublevels to closed ones follows by a decreasing
sequence of a's. Integrating the other coordinate proves

 area{s:|g(s)|<=a}<=C a^(1/m).                         (31.1)

Any compact portion is covered by finitely many such smaller boxes
and boxes with |g| bounded below; a positive exponent can be taken as
the minimum of their reciprocal orders. The constants depend on U and
the fixed compact set, NEVER on h. In particular log^-|g| is integrable,
since its layer-cake integral is bounded by
integral_0^infinity C exp(-y/m)dy plus a finite initial interval.

## 3. The complete source variation is integrable here

Use actual v_h=-integral_Gamma- h qP, M=||h||_L2, compact interior
kernel bounds |v_h|+|grad v_h|<=CM, and max14's exact definitions
S=|U|^2, J=Im(bar U grad U), W=Im(bar U grad v_h-v_h grad bar U),
A=Re(v_h/U), B=Im(v_h/U),
V_f=f(arg U)W+f'(arg U)BJ,
ell_f=f'' B |J|^2/S+f'[2A|J|^2/S+2J.grad B].
Off U=0, div V_f=ell_f follows by direct product differentiation.

On the fixed chart,

 |V_f|<=C_f M,
 |ell_f|<=C_f M(1+1/|U|),
 c(|t|+|g(s)|)<=|U|<=C(|t|+|g(s)|).                  (31.2)

For the last equivalence use |t|<=|U| and
|g|<=|Im U|+|t||b|, and the reverse triangle bound. The density estimate
uses |J|<=C|U| and the actual quotient derivative of B; all normal and
tangential derivatives are included. Integrating in t bounds
integral dt/(|t|+|g|) by C[1+log^-|g|] whenever g!=0.
Its exceptional zero set has base measure zero by(31.1), so Fubini and
(31.1) prove local L1 control of ell_f by C_f M.

## 4. The ACTUAL |U| cutoff flux tends to zero

Let chi be the same fixed cutoff and psi a compact spatial test.
The support of grad chi(S/epsilon^2) satisfies |t|<=2epsilon and
|g|<=Cepsilon. By(31.1)-(31.2) its volume is at most
C epsilon^(1+1/m). The derivative is at most C/epsilon because
|grad S|<=C|U|. Consequently

 |integral psi V_f.grad chi(S/epsilon^2)|
       <=C_f,psi M epsilon^(1/m) ->0.                (31.3)

Dominated convergence using(31.2) in the exact finite-cutoff identity
gives integral psi ell_f=-integral V_f.grad psi. Thus tangential
rank-deficient complex zeros in these charts create NO additional
source measure. The bound holds for every actual compactly separated
source v_h, before Ah=0; it supplies no new annihilator.

## 5. Precise synthesis and remaining gap

At every zero where grad U is not the zero complex vector, a real
component has nonzero gradient. On its analytic regular sheet either
the other component vanishes identically, giving the explicit full-qP
real-sheet jump, or(31.3) applies. This extends MAIN30 beyond transverse
rank two and deals with all noncritical complex-zero charts locally.

The remaining interior exceptional set is {U=0,grad U=0}. A separate
original-source audit of Hardt--Simon Lemma1.9 suggests it is contained
in the singular nodal set of a nontrivial real Helmholtz component,
hence has H^2 measure zero in three dimensions. That source theorem
is literature, NOT a current fact or a premise of Sections1--4.
Even H^2-nullness alone does not prove global L1 control of ell_f or
permit summing infinitely many local sheet jumps. The bounded-vector
capacity argument also needs integrability/local finiteness to pass
the other terms. Those steps, and physical critical wall strata, stay
explicitly unpaid. No finite smooth global nodal decomposition is
silently assumed. No vanishing of the real-sheet source functional,
local divisor remainder, or general N/X/CB/SC is inferred.
