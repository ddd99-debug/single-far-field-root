# R004 B: localized actual angular action and an exact kernel diagonal

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH; independently unreviewed.
This uses the same actual q, same S, exact original plane and actual angular
arrival measure. It is a bounded localization of an existing action condition,
with a new explicit source-kernel calculation. It does not exclude mixed mass.

## 1. Precise conditional statement

Suppose the original angular probability mu of R003 M001 assigns positive
mass to mixed arrivals. There is a positive-mass measurable set E of
z-source arrivals lying in one regular mixed collar, with compact source
parameter range and one fixed actual integer. Let
  m=mu(E)>0, nu=mu|E/m.
This nu is the stated conditional restriction of the actual mu, not an
exhaustion limit and not the original full probability.

For every arrival e=(b,c,ell) in E, choose a characteristic path chi_e as
in MIXED_ACTION_FULL_SOURCE_001, in one uniformly controlled local family.
Use its exact original kernels X_a(e),Y_a(e),Z_ah(e).
Write beta=(ik/2)e^(i alpha), to distinguish this plane coefficient from
the angular measure mu.

All terms of the action identity are absolutely integrable over this
localized set after integration in the original source indices. Thus
  -c_minus = -2 beta integral_E(c-conjugate(b))dnu(e)
       + integral_Gamma q(a) Xbar_a ds_a
       + integral_Gamma conjugate(q(a)) Ybar_a ds_a
       + integral_Gamma integral_Gamma
                    q(a)conjugate(q(h)) Zbar_ah ds_a ds_h,       (1)
where a bar over X,Y,Z here denotes nu-average, not conjugation.

Reflecting E by the actual involution produces a disjoint w-source
set of the same original mu mass. On the symmetric conditional union
the quadratic source kernel is exactly
  Zherm_ah=(1/2)integral_E[Z_ah(e)+conjugate(Z_ha(e))]dnu(e),     (2)
so Zherm_ah=conjugate(Zherm_ha). Equivalently (1) can be written
  -c_minus=Re{-2 beta integral_E(c-conjugate(b))dnu
                    +integral q Xbar+integral conjugate(q)Ybar}
                +integral integral q(a)conjugate(q(h))
                                      Zherm_ah ds_a ds_h.      (3)

This is a Hermitian quadratic form, with the complete original linear
source forcing still present. No positive-semidefinite claim is made.

For the specific pointwise source-kernel representative, whenever a!=b,
  Z_aa(e)= -i/(8pi) Delta_chi_e log(w-conjugate(a)),             (4)
and consequently, for arclength-almost every a,
  Zherm_aa=(1/(8pi))integral_E
                  Delta_chi_e arg(w-conjugate(a))dnu(e).       (5)
The angle change is the actual continued angle, with every true turn.
Adding one positive w-turn to a path would add 1/4 to Z_aa; such a
change is not permitted unless it is the actual arriving sheet.

Equations (4)-(5) concern the diagonal a=h in the SOURCE INDICES.
They are not a physical field-diagonal positivity identity. No trace
of an integral operator is asserted from these diagonal values.

## 2. Positive mass can be localized without a global sheet moment

The actual involution preserves mu and exchanges the two disjoint mixed
faces, so each has half the mixed mass. Almost every point on the
z-source mixed face has the regular actual collar given by R003 M004.
The finite-dimensional lifted source-boundary space is second countable,
so these collar neighborhoods have a countable subcover of the good
arrival set. Cover each source interval by countably many compact
subintervals, shrinking charts when needed. At least one resulting
piece has positive mu mass. This gives E.

On one such sufficiently small collar, c=phi(b) lies in a compact subset
of G*, phi has its actual smooth boundary trace, and the local integer
is fixed. To construct a uniformly controlled path family, start from
one actual path at a central source point. For nearby b:
(1) leave conjugate(b) by a short fixed-length outward normal segment;
(2) connect the offset point to the original path inside a tubular
exterior neighborhood;
(3) follow its fixed compact interior portion;
(4) use a short interior endpoint connection to c.
This is a local construction of finitely many smooth pieces. Its
continued logarithm matches the actual one at the central point and
hence throughout a smaller interval, since the difference is an
integer-valued continuous function. Any needed finite deck loop is
part of the fixed original path.

The initial distance-to-source coordinate epsilon gives the uniform
bounds already proved in MIXED_ACTION_FULL_SOURCE_001:
  integral_source |K_a q(a)| ds_a <= C,
  integral_source |K_a' q(a)| ds_a <=C(1+|log epsilon|),
and likewise for the conjugate kernel and source. The source curve
and all remaining field/path parts lie in fixed compact sets.
Thus the source-integrated absolute linear and quadratic integrands
have one uniform integrable path bound. Averaging this bound over a
probability nu proves the Fubini interchanges in (1).

This does not assert integrability of the actual integer N, or of
any unlocalized source expression, over the original full mu.
It also does not transfer the global holomorphic moment identities
from mu to its conditional restriction nu.

## 3. Reflection gives a Hermitian kernel, with all source indices

For a z-source path let K_a(w) be the original outgoing kernel and
K_a^c(w) its reflected-phase kernel. Reflection sends the path to
  (z,w)=(conjugate(w_old),conjugate(b)).
On this reflected path the kernels are respectively
  K_a^ref=conjugate(K_a^c),
  (K_a^c)^ref=conjugate(K_a).
The action on a z-source path is f dg-g df; on its reflected
w-source path it is g df-f dg with z as the varying variable.

The source-quadratic coefficient on the reflected path therefore is
  Z^ref_ah=conjugate(Z_ha).
The exchange of SOURCE indices h,a is essential. Directly averaging
the two path formulas gives (2). The linear terms and the original
plane term likewise average with their conjugates, which gives (3).
This calculation is a signed pairing; it has not changed the
reflected phase into a second outgoing experiment.

## 4. Direct proof of the source-kernel diagonal

Fix a source point a!=b. Set t=(b-a)(w-conjugate(a)) and
  K(t)=E(t)-J(t)log(t)/(4pi)
on the actual continued branch. Write kappa=k^2/4.
The displayed source power series gives
  t J''+J'+kappa J=0,
  t E''+E'+kappa E=J'/(2pi).
For the second identity, write the coefficient of t^j in J as
j_j=(-kappa)^j/(j!)^2, and the nonconstant-kernel part of E as
(1/(2pi))sum H_j j_j t^j. The coefficient calculation uses
H_(j+1)-H_j=1/(j+1), and gives J'/(2pi) exactly.
Since
  (t d^2/dt^2+d/dt+kappa)[J log t]=2J',
the actual K also solves t K''+K'+kappa K=0.

Set W(t)=J(t)K'(t)-K(t)J'(t). The two equations imply
  W'=-W/t.
The original normalization J(0)=1 and K(t)=-(log t)/(4pi)+O(1)
give lim_(t->0)tW(t)=-1/(4pi). Therefore
  J K'-K J'=-1/(4pi t)                                    (6)
on every continued branch. Adding a logarithmic deck multiple of J
does not change this Wronskian.

The conjugate-phase source kernel is K^c=K-iJ/2. Hence
  K(K^c)_w-K^c K_w
   =(i/2)(J K_w-K J_w)
   =-i/[8pi(w-conjugate(a))].                             (7)
Integrating along the actual chi proves (4). Taking the Hermitian
diagonal real part gives (5). Points with a=b can be omitted:
for every fixed arrival they form one arclength-null source point,
so Fubini gives the stated arclength-almost-everywhere assertion.

The continued argument increments are uniformly bounded for the
chosen finite-piece path family. One may take its interior pieces
polygonal with positive source separation, and its initial normal
and tubular pieces in a fixed small source chart. The argument
variation of those finitely many pieces is uniformly bounded.
No bound across all actual arrival sheets is inferred.

Primary cross-check only: DLMF 10.5.E3 states
W{J_nu(x),H_nu^(1)(x)}=2i/(pi x), for x!=0 on a consistent branch.
With nu=0, Phi=(i/4)H_0^(1)(k sqrt(t)), the chain rule gives (6).
The proof here instead uses the exact already-read original series
and proves all constants above. The native search returned no
applicable stronger theorem; its actual response and the DLMF page
read are saved under runtime/search_002* and runtime/web_002*.

## 5. What remains unproved

A positive-mass mixed branch would have to satisfy (3) for the SAME
actual source q and actual collar family. The source-quadratic term
is Hermitian after reflection, but its diagonal is the signed
continued angle change (5). Neither (5), the common action value,
nor the optical physical pairing supplies a sign or a lower bound
for the full off-diagonal kernel in (2), or controls the retained
linear source forcing.

The first unpaid implication is a source-specific inequality or
incompatibility for (3), coupled to both zero-phase equations, which
rules out positive angular mixed mass. A generic assertion that a
Hermitian kernel is positive, or that its diagonal determines its
quadratic form, would be false. No such assertion is made.

This result legitimizes a bounded SAME-mu source average and computes
its exact diagonal. It is a necessary localized relation, not a new
independent exclusion, and does not meet the principal R004 success
criterion.

## 6. Coverage and reproduction

Mixed positive mass: UNRESOLVED.
Corner-only high-sheet tail: separate, not excluded here.
General N2, X2, original CB2D: UNRESOLVED.

Reproduce the countable collar localization, uniform path estimate,
full source-index swap under reflection, and the two coefficient
recurrences preceding (6). All formulas use the original full kernels
and source. No numerical or physical auxiliary computation is used.

Terminal verdict: CHECKPOINT.

