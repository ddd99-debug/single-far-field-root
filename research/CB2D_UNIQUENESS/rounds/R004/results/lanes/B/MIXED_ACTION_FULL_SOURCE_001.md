# R004 B: the complete mixed action and its endpoint cancellation

RH_MODE=RETHLAS_ONLY. Role R004_B_MIXED_SOURCE. AUTHOR_RESEARCH.
The original fixed k,d, coefficient-one plane wave, actual q, source curve,
logarithmic lift and connected normalized S remain unchanged.
This is a publicly checkable calculation and a paid failure of a proposed
closure. It is not a positive-mass mixed-end exclusion.

## 1. Statement and hypotheses

Assume the conditional strict nested configuration of R002 M004. Write
d=(cos alpha,sin alpha), lambda=(ik/2)e^(-i alpha), mu=(ik/2)e^(i alpha),
p(z,w)=e^(lambda z+mu w). The companion is p^#=p^(-1).
Let gamma(t) be the positive unit-speed original inner source, and let
(b,c,ell_c) be a regular actual z-source mixed arrival:
b=gamma(t), c in G*, U(b,c)=U#(b,c)=0 on the arriving actual sheet.

Choose a piecewise smooth characteristic path chi in the closure of G*
from conjugate(b) to c, otherwise inside G*, whose continued logarithm
realizes the actual arrival ell_c. Its initial departure can be chosen
transverse to the smooth source wall. The path is finite; no global
bound on all arrival integers or path lengths is assumed.

Use the actual source kernels on this continued branch:
  t_a=(b-a)(w-conjugate(a)),
  K_a(w)=E(t_a)-J(t_a) Log_a(b,w)/(4pi),
  K_a^c(w)=E^c(t_a)-J(t_a) Log_a(b,w)/(4pi)
         =K_a(w)-(i/2)J(t_a).
Here Log_a is the full original source logarithm continued along chi,
J(t)=sum_{j>=0}(-k^2t/4)^j/(j!)^2, and E is the full entire kernel from
R002 I/GLOBAL_PRODUCT_SOURCE_GROWTH_002. Values at a=b are interpreted
under the source integral. Both regular E terms are retained.

Set
  L(w)=integral_Gamma K_a(w) q(a) ds_a,
  M(w)=integral_Gamma K_a^c(w) conjugate(q(a)) ds_a,
  f(w)=p(b,w)-L(w),
  g(w)=p(b,w)^(-1)-M(w).
These are the complete one-sided actual traces U(b,w),U#(b,w).
They are not free-source fields.

Normalize the primitive Psi of alpha(U,U#) to be zero on the actual S;
let its physical original source value be the same real constant c_minus.
Then the following exact identity holds:
  -c_minus = -2 mu (c-conjugate(b))
             + integral_Gamma q(a) X_a ds_a
             + integral_Gamma conjugate(q(a)) Y_a ds_a
             + integral_Gamma integral_Gamma
                    q(a) conjugate(q(e)) Z_ae ds_a ds_e,          (1)
where
  X_a = integral_chi p(b,w)^(-1) [K_a'(w)+mu K_a(w)] dw,
  Y_a = integral_chi p(b,w) [mu K_a^c(w)-(K_a^c)'(w)] dw,
  Z_ae = integral_chi [K_a(w)(K_e^c)'(w)
                             -K_e^c(w)K_a'(w)] dw.                (2)

All source turns are in the continued kernels along the actual chi.
Formula (1) does not replace the entire path by an endpoint integer.
It determines the same real value for every actual mixed arrival of S.

If such paths and endpoints vary locally along one regular mixed collar
with its fixed actual sheet, the derivative of the full left-side action
is identically zero through an endpoint-Wronskian cancellation:
  d/dt integral_chi_t (f dg-g df)
    =gamma'(t)[U# U_z-U U#_z]_(start)^(end)=0.                   (3)
Thus differentiating (1) adds no local independent equation beyond the
two actual zero phases at both endpoints. Its undifferentiated global
constant remains an additional component-selection datum.

## 2. Dependencies reconstructed

- R002 I/GLOBAL_PRODUCT_SOURCE_GROWTH_002: the exact original source
  kernel, original coefficient-one p and actual branch.
- R002 N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001: both complete mixed traces,
  full E/E^c remainders, source cut and actual integer turns.
- R002 M_GLOBAL_LOG_LIFT_004: same connected normalized S and canonical R.
- R003 M_MIXED_COLLAR_004: actual local smooth one-sided graph with both
  zero phases and fixed arriving integer; no smooth-wall continuation.
- R003 B/SOURCE_ACTION_002: exact global primitive and its finite-sheet
  boundary trace; the derivation of its exactness and trace was read.
- R003 M_ACTION_DECK_COCYCLE_002: branch bookkeeping only.
- R003 M_ANGULAR_ARRIVALS_001: the particular angular probability mu,
  used only to state the positive-mass application, not to integrate (1).

No external result retrieved in this lane is used as a theorem. No
Horizon or whole-problem verification is called. No independent review
of this author calculation is claimed.

## 3. Proof of the complete source identity

On z=b, alpha(U,U#)=f dg-g df. The primitive difference between the
actual arrival and the physical source basepoint is -c_minus, so
  -c_minus=integral_chi(f g'-g f')dw.                            (4)
This is the unchanged global source-action relation.

Because p_w=mu p and (p^(-1))_w=-mu p^(-1), direct expansion gives
  f g'-g f'
   =-2mu
     +p^(-1)(L'+mu L)
     +p(mu M-M')
     +(L M'-M L').                                              (5)
This expansion uses the coefficient of p exactly equal to one.
Substituting the complete original layer integrals into (5), and
integrating, proves (1)-(2).

The interchange is legitimate, including the initial endpoint.
On a compact path away from its initial point all kernels and w
derivatives are uniformly integrable in source arclength. Near the
initial point take a transverse departure with distance epsilon
from Gamma*. The logarithmic source integrals are uniformly bounded,
while the absolute source integral of the derivative Cauchy factor
1/(w-conjugate(a)) is O(1+|log epsilon|). Indeed a smooth local
arclength chart bounds it by a constant times
integral_{-delta}^{delta} (s^2+epsilon^2)^(-1/2) ds.
The z=b logarithm log|b-a| has finite arclength integral.
All remaining entire-kernel factors and derivatives are bounded on
the compact field/source set. Consequently
  integral_Gamma |K_a| |q(a)| ds_a <= C,
  integral_Gamma |K_a'| |q(a)| ds_a
                                     <=C(1+|log epsilon|),
and the same holds for K^c and conjugate(q). Products needed in Z
are bounded after the two source integrations by
C(1+|log epsilon|), integrable along the initial path.
Finite extra turns lie in a compact interior path and cause no
endpoint problem. Truncate at epsilon>0, apply ordinary Fubini,
then use these absolute bounds as epsilon decreases to zero.

No assertion that all arrivals share one such constant C or that
the action pieces are integrable against the angular measure is made.

## 4. Proof of the first-variation cancellation

Take a sufficiently short original source interval on an actual
mixed collar. Its z(t)=gamma(t), c(t)=phi(gamma(t)) and actual local
integer are fixed by that collar. Characteristic paths can be varied
locally with a smooth initial outward departure, a fixed interior
part, and short endpoint adjustments. Their homotopy type preserves
the actual lift. The complete source fields have the one-sided
regularity needed for this local differentiation.

Write now f(t,w)=U(gamma(t),w), g(t,w)=U#(gamma(t),w).
Both endpoint values of f and g vanish. Thus the moving upper and
lower endpoint terms in the derivative of (4) vanish individually:
the multiplier is f g_w-g f_w at either endpoint.

The interior variation is
  A'(t)=gamma'(t) integral_chi_t
       [U_z U#_w+U U#_zw-U#_z U_w-U# U_zw]dw.
The two PDE terms cancel because
  U_zw=-(k^2/4)U, U#_zw=-(k^2/4)U#.
The remaining integrand is
  partial_w(U# U_z-U U#_z).
Both endpoints are common zeros, so its integrated endpoint values
vanish. This proves (3), retaining both endpoint motions and all
regular, logarithmic and original-plane terms.

This argument can equivalently be made on truncated paths and
passed to the boundary using the actual C1 trace and the PDE.
It does not require Gamma to possess a Schwarz function.

## 5. Exact relation to the mixed-mass question

Let E_mix be the actual angular arrivals with exactly one source
coordinate. The prior collar theorem gives the preceding identity
at almost every z-source mixed arrival, and reflection gives its
w-source companion. The pointwise right side of (1) equals one real
constant. Reflection swaps the characteristic coordinates and
conjugates the full expression. It does not turn Z_ae into a
positive kernel or the quadratic term into a squared norm.

A possible closure would require a new estimate or incompatibility:
the actual q from the original plane wave cannot make the right
side of (1) equal the same real constant on a positive-mass set of
actual same-S mixed collars, while retaining both zero-phase
equations and the canonical arriving sheets.

The attempted derivative closure fails at an exact, paid line:
(3) is automatic. In particular it cannot remove the complete M'
forcing in R003 A/MIXED_COLLAR_BRIDGE_004, prove q=0, or constrain
the action constant's sign.

Formula (1) is an explicit source evaluation of an existing global
condition, not a newly proved independent exclusion. It exposes the
original plane's affine term and the full surviving signed terms.
It is archived as a calculation/failed closure, not principal
terminal progress.

## 6. Separate coverage and reproducibility

Positive-mass mixed ends: UNRESOLVED.
Corner-only high-sheet tail: not addressed by this calculation.
General N2, general X2 and full original CB2D: UNRESOLVED.
No source, incoming coefficient, wall regularity, kernel or
resonant mode has been changed.

Reproduce by substituting f=p-L and g=p^(-1)-M in (4), checking
(5) term by term, establishing the displayed absolute source
bounds on one compact actual path, and then differentiating with
both endpoints present before invoking the Helmholtz equation.

First open arrow for this lane: the complete original-source
coupled mixed-collar equations imply that E_mix has angular mass zero.

Terminal verdict: CHECKPOINT.

