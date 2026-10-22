# MAIN08 — complete amplitude-measure cost of the actual quotient response

2026-10-14. Main AUTHOR_UNVERIFIED derivation, not a fact or novelty
claim. This is a full-source domain comparison for the existing N02
question, not another assignment or submission. Native fact_search found
accepted a47c11bc04d476f2 and the narrower e1a550f65eb9c368; the latter's
analytic-wall/simple-divisor assumptions are NOT used here.

## 1. Exact physical inputs and the complete measure

Keep the original strictly nested pair, unit plane, same total U, whole
shell Omega, both q and r, and all shell resonances. Accepted a47 gives,
with rho=|U| extended by zero and a=|J|²/rho³ assigned0 at U=0,

 (Delta+k²)rho=a dx+sigma,
 sigma=2|a_R| H²|R+|q|dS|Gamma_-+|r|dS|Gamma_+.       (1)

Here R is the union of actual regular interior nodal SHEETS at the
precise accepted scope, possibly empty; a_R is their normal derivative.
There is no additional measure on the remaining nodal set or wall-critical
sets. In particular sigma is finite, nonnegative, supported on rho=0,
and a is integrable. It differs from a47's nu by its volume part:
nu=a dx+sigma. No assertion that all zeros are regular is made.

Put mu=rho*a and r_e=sqrt(rho²+e²), e>0. This r_e is NOT zero-extended;
on either actual wall it equals e and has normal derivative0. On Omega,
U is smooth and r_e is smooth, including all U zeros. Define

 V_e=(Delta r_e+k² r_e)/r_e
     =mu/(rho²+e²)+e²|grad rho|²/(rho²+e²)²
                          +k² e²/(rho²+e²).         (2)

This equality holds almost everywhere; grad rho is its Lipschitz weak
gradient. It follows directly by differentiating |U|², using LU=0 and
|grad U|²=|grad rho|²+mu almost everywhere. All terms in V_e are
nonnegative. They are ordinary finite functions for each fixed e.

## 2. A full measure limit, including both complete walls

The useful scalar primitive is explicit:

 G_e(t)=(t/2) arctan(t/e),
 G_e'(t)=(arctan(t/e)+(t/e)/(1+(t/e)²))/2,
 G_e''(t)=e³/(t²+e²)².                              (3)

Thus G_e'(0)=0, 0<=G_e'<=pi/4, and G_e(t) tends uniformly on bounded
sets to (pi/4)t. Applied to the globally zero-extended Lipschitz rho,
the weak chain identity and(1) give

 Delta G_e(rho)=G_e'(rho)(a-k²rho)dx
                         +G_e''(rho)|grad rho|²dx.  (4)

The singular term is zero because G_e'(0)=0. This identity can be
proved directly by testing the measure equation for rho with
eta G_e'(rho): the admissible Lipschitz test is approximated in the
energy integral, is continuous on the measure support, and the product
rule gives the two displayed gradient terms. Equivalently use smooth
Lipschitz approximants and the same bounded derivative. No global
phase, nodal parametrization or unproved regular-sheet exhaustion is
needed beyond the accepted full measure(1).

For each smooth compact test eta, bounded convergence in the first
term and distributional convergence of G_e(rho) now show

 e³ |grad rho|²/(rho²+e²)² dx  -->  (pi/4)sigma.      (5)

These measures are nonnegative. A compact cutoff equal1 on the closed
shell bounds their entire masses and proves convergence for continuous
test functions there too. All measures on the left live inside Omega;
their weak limit includes the actual boundary mass. No boundary layer
has been thrown away.

The other terms in e V_e vanish in L¹: indeed
e mu/(rho²+e²)=a e rho/(rho²+e²)<=a/2 tends to0 almost everywhere,
and k² e³/(rho²+e²)<=k²e. Consequently

                 e V_e dx --> (pi/4)sigma.          (6)

This is the FULL leading measure. At an interior regular sheet it has
coefficient pi|a_R|/2; at either physical wall it has coefficient
pi|q|/4 or pi|r|/4. These are the two-sided versus one-sided constants.
Regular complex vortices, discussed separately in MAIN07, have no sigma
mass here but can still cause slower logarithmic divergence.

## 3. The two large positive terms cancel in the exact full form

Let v be C¹ on the closed shell, for example the actual outgoing response
to a bounded full-shell source with zero inner trace. Put

 E_e(v)=int_Omega r_e² |grad(v/r_e)|²,
 P_e(v)=int_Omega V_e |v|²,
 Q(v)=int_Omega(|grad v|²-k²|v|²).

Integration by parts gives the EXACT identity for each e>0,

                  E_e(v)-P_e(v)=Q(v).               (7)

The boundary term in the ground-state identity is
int_boundary |v|² partial_n r_e/r_e, which is ZERO at BOTH original
walls because partial_n r_e=0 there. No Dirichlet condition on v at the
outer wall was used. The cancellation does not delete either wall:
both reappear in the positive measure limit(6).

It follows, for the entire limit and the actual fixed v, that

 lim_(e->0) e E_e(v)=lim_(e->0) e P_e(v)
      =(pi/4)[2 int_R |a_R||v|²
               +int_Gamma- |q||v|²+int_Gamma+ |r||v|²].       (8)

Weak convergence against |v|² is legitimate by its continuous extension
to a neighborhood of the closed smooth shell and the positive uniformly
bounded measures in(5). No unproved uniformity over varying v is claimed.
In particular all shell modes e_j must retain their individual interior
nodal terms; their zero WALL trace does not make their quotient admissible.

## 4. Actual outgoing source consumer and the unpaid implication

For this immediate physical consumer take the explicitly DIFFERENT
bounded source f=f_mu from MAIN06, with its full comparison to the old
source retained. Let v=G_-f be the actual outgoing inner-exterior response,
Lv=-f in the shell, v|Gamma_-=0, t=v|Gamma_+, r_v=Lambda_+t. Bounded
f_mu has a locally C¹ Newton potential, with the smooth inner Dirichlet
correction, so this v satisfies the regularity used above. The OLD
canonical f_a=a psi_a is NOT asserted bounded: N01 reconstructs its
L¹/H^-1 source and local H¹ response, which do not by themselves pay
this C¹ trace hypothesis. Applying the weighted-measure limit to that
weak response requires an additional trace/approximation argument. The
name G_- or the boundedness of psi_a does not supply it.

The exact real Green identity is

 Q(v)=Re int_Omega f conjugate(v)
                    +Re int_Gamma+ conjugate(t)Lambda_+t.    (9)

Hence(7)--(9) compute the entire regularized source-return form, not a
convenient zero-wall inverse. The leading cost in(8) becomes

 M(v)=(pi/4)[2 int_R |a_R||v|²+int_Gamma+ |r||t|²].  (10)

Uniform boundedness of E_e(v), or even E_e(v)=o(1/e), would force
M(v)=0. In particular t=0 wherever r!=0. Accepted2c98210dc59fde04
implies r has no open zero patch (indeed its zero set has area0), so
continuity forces t=0 on the ENTIRE outer wall. Actual exterior
Dirichlet uniqueness then implies v=0 outside D_+, i.e. nonradiation.
The interior-sheet trace must vanish as well. Thus any proposed bounded
weighted-response argument already owes these actual full-source data.

Conversely M(v)=0 says only e E_e(v)->0; it does NOT establish a finite
weighted quotient form. MAIN07's regular-vortex log cost and other
remaining domain issues cannot be omitted. Nonradiation alone also does
not eliminate the interior-sheet contribution or prove the N reverse
estimate. We do not claim the canonical v radiates or has nonzero nodal
trace: that actual-source question remains open.

Equations(7) and(9) also explain why positivity of E_e and P_e cannot
be used as an opposite bound. They have the SAME leading positive cost
M(v)/e and their finite difference is the original full real return,
including the outer Hermitian boundary work. Removing one large term or
assuming their separate uniform boundedness would import nonradiation,
not derive it. F(E)=0 or the phase pushforward alone supplies no such
bound. All resonances, q/r, nodal measures and physical sources remain.

This pays a complete domain-cost/consumer interface for N02 and replaces
a regular-vortex-only diagnosis by an all-shell leading measure. It does
not lower the central reverse-source inequality to a solved sign test.
General N/X/CB/SC remain OPEN; no native submission is requested here.

## 5. Direct justification of(4), avoiding a general measure chain theorem

For each fixed e>0, G_e(t) is a smooth function of t² for t>=0: near0
it is t²/(2e)-t^4/(6e³)+..., and away0 this is immediate. Thus
G_e(|U|) is smooth throughout Omega, including every nodal stratum.
Its wall value and normal derivative are both zero; its zero extension
has no boundary delta term in its Laplacian. Compute its ordinary
Laplacian off Z using LU=0. This gives exactly the right side of(4),
and hence the whole distributional identity; the nontrivial actual
analytic field has volume-null Z, while the expression is locally
integrable as already bounded. This direct proof uses the actual
Helmholtz field and smooth complete walls. It avoids any unproved
chain-rule assumption for a general Lipschitz function with a measure
Laplacian. Limit(5) still uses the accepted full amplitude measure(1),
including its entire nodal and boundary classification.

## 6. Transparent regularity correction,09:45UTC

The first version incorrectly grouped old f_a with bounded f_mu in the
physical consumer. Main reread N01 section2 and corrected that sentence:
a itself can be unbounded near U zeros, even though psi_a is bounded.
The full regulator identity and measure limit for C¹ v are unchanged.
The immediate response application is now ONLY bounded f_mu (or another
source whose actual C¹ response has separately been proved). No claim
of that regularity for old f_a remains in the current statement. Earlier
v01 and v02-before-correction bytes are preserved. This is an author
correction before review, not a graph change or native verdict.
