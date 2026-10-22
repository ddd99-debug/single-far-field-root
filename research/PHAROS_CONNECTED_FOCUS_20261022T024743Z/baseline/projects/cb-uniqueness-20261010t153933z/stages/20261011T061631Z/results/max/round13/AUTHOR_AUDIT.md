# Round13 author audit

AUTHOR / UNVERIFIED. This audit does not replace native fact_submit,
and no native submission is allocated or performed in this round.

Current complete proof:
CRITICAL_IMAGINARY_ENERGY_AND_CURRENT.md, v2,918 authored lines.
Current separate original-pair check: GLOBAL_CONSUMER.md.
The full source/reading and operation record is
READING_AND_SCOPE_LEDGER.md. Existing accepted facts are cited there
and in the proof at their precise scopes.

## Algebra and estimates checked

The normal convention is inward at Gamma_+, so a=-r=e t r0.
The root coefficient is
zeta_2=Delta_Gamma t/6+(grad log(e r0).grad t)/3.
Thus Im zeta_2=-gamma. Curvature gives b_n/b=-H_geom/2 at n=0,
which is real; this is why the actual v_h/b has imaginary part nH_h.

For clarity, the exact decomposition underlying proof Section5 is

 B_tau-B^0 =
   (H_h-C_2 eta/n)T/Q - C_1 eta/Q
       +C_0(eta/n)(Q-Q_0)/(Q Q_0),

where C_h=C_0+nC_1+T C_2 and
Q-Q_0=epsilon_0²(n l_1+T l_2).
All coefficients and their derivatives are bounded uniformly by the
fixed geometry and the L² norm of the ACTUAL h. The phrase
"numerator ... as copies" in v2 Section5 refers to this decomposition
of the quotient itself. It does not remove its denominator.

The derivative of the real-error term T²/(nQ) is
[2T Q-T²Q_t]/(nQ²).
For Q_t=2T+O(epsilon_0²), its leading numerator is
2T(eta²+epsilon²), not an unweighted T term. This checks the
current bound without invoking a false bounded real quotient energy.

The finite t interval is indispensable for
integral T²/(T²+ell²)^3:
use min(C ell^-3,C ell^-6), not only the whole-line bound.
Together with ell comparable to n²+tau/n this gives an integrable
normal contribution below n=tau and above n=tau. This check resolves
the potentially spurious tau integral dn/n at arbitrarily small n.

The exact model expressions are

 B^0_t=2C0 eta T/(nQ0²),
 (A^0)_t=C0(ell²-T²)/(nQ0²),
 J_t^0=-G0 n²eta.

Both integrated model energy and current equal
pi G0 C0²eta²/(2ell³), including the tau regulator in ell.
Their pointwise difference is the derivative of
-2G0C0²eta²T/Q0², whose whole-line boundary term is zero.
The exact transverse imaginary forcing vanishes in this model.

Replacing eta by gamma n² costs O(1+|log tau|), because the
logarithmic derivative of eta²/(eta²+epsilon_0²)^(3/2) has
absolute value at most2 and the relative root error is O(n).
Metric and cutoff freezing costs the same logarithm. The
bounded transverse error norm yields the larger but sufficient
energy cross error O(tau^-1/6). Mixed s,t metric terms and normal
derivatives have been bounded separately, not omitted.

The remaining constant follows from
n=(tau/(sqrt(G0)|gamma|))^(1/3)u and z=u^6:
K_*=(pi/12)Beta(4/3,1/6).
Its small-u tail has power7 and large-u tail power-2.
No numerical or symbolic program was used.

As a consistency check, a real change of unit r0->u r0,
e->e/u,c_h->c_h/u leaves b0,G0,C0,gamma unchanged.
Under a constant transverse rescaling t'=lambda t,
j'=j/|lambda|, g^{t't'}=lambda²g^{tt},
G0'=G0/lambda², C0'=lambda C0, gamma'=lambda gamma.
Both the fixed-n and regularized leading coefficients are invariant.
This checks the unit and metric powers in the stated constants.

## Domain and source scope checked

Ah is smooth for L² h by the accepted separated source formula.
Thus its zero L² class is identically zero on the outer wall, so the
phase-compatible real c_h is justified pointwise also for that local
L² statement. The global shell identity is asserted for smooth h;
the local collar identity and estimates extend to all L² h in Hcal.
No inner H¹ trace is assigned to arbitrary L² h.

The limiting source form is a positive quadratic of
c0(s)=-integral_Gamma- h Re[qP/r0](s,0). It contains the entire q,
and its kernel is explicitly given in proof(8.5a).
The full finite-tau kernels for energy/current/forcing are(3.5)--(3.6).
The actual normal trace and every reciprocal-unit derivative remain.

Matched translations and axial rotations have c0=0 and bounded
local imaginary energy. Their exact normal source can be the
nonzero real number -X_T.grad t. Therefore boundedness in this
test has not been justified by throwing away those traces.
No actual nonzero real remainder on H0 has been found.

The full finite-tau identity contains both original walls and all
interior/critical strata. Only the local gamma!=0 simple-divisor
asymptotic has been established in the author argument.
No classification of gamma=0, multiple, singular or interior zeros
and no passage from H0 to Hcal is asserted.

## Original-pair consumer and later exposed overlap

MAIN24's O(sigma³) two-wall arctangent test was checked.
Root639c's stronger |U|-cutoff test was checked in full, including
extension off a possibly irregular nodal component and dominated
convergence of the annulus error. Connected actual G_- and the
fixed plane at infinity, not assumed shell topology, produce
the constant-phase contradiction.

After v2 was authored and published, the updated OPERATOR tail
pointed to OPERATOR_HEARTBEAT_1252_SCHUR_AND_PHASE_VARIATION.md.
That ENTIRE current note, including its later sections6--7, was
read at the final control point. Its N section has the same
fixed-loop phase variation as proof(10.3). It also records MAIN27's
overlap. These are counted ONCE, with no independent native
acceptance or independent-reconstruction credit. MAIN27 itself
was not newly read or used as a premise.

The root note adds the explicit fixed-loop source version:

 beta_h=-integral h(y) d_x Im[q(y)P(x,y)/U(x)]dS_y,
 integral_gamma d_x Im[q(y)P(x,y)/U(x)]=0 for every y.

It follows directly because that real quotient is single valued
on each fixed U!=0 loop and its differentiated source kernel is
uniform there. This retains the complete source but still holds
for every h before Ah=0. It supplies no extra M0 annihilator.
No mathematics in the frozen v2 needed correction after this read.

## Readiness and exact unpaid implication

The coherent local candidate is complete at its author scope;
all proof steps have been written, including the retained
current and signed regulator pairing. It is available for main
to assess as a WHOLE, not as isolated coefficient facts.
This audit is not native verification and cannot authorize a call.

The leading identity is Q_psi(h)=Q_psi(h), not Q_psi(h)=0.
The first unpaid implication is still M0(s,.) perpendicular to H0
for the entire interval, followed by every other factor/stratum.
The phase-period necessity is separate; its first-order variation
on fixed loops is an identity for all controls. No new correlation
forces the source quadratic to vanish.

Route worth continuing: uncertain.
No for the leading energy identity or fixed-loop variation alone.
A new actual-source estimate or an original-pair argument excluding
the forced periods is needed. General N/X/CB/SC remain OPEN.
No fact_submit turn held, calls in flight, new actor, physical
construction, changed account/model or automatic next round.

