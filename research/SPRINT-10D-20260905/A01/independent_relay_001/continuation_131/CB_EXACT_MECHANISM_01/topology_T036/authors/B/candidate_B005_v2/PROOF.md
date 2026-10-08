# Complete author proof of the printed implication

## 1. Actual target and exterior equality

The hypotheses explicitly give a global weak homogeneous Helmholtz field on G_T. Elliptic regularity makes it smooth and analytic in its actual fluid. The full target Dirichlet condition and exterior equality U0 make it the original-p outgoing target solution and give its entire FF4 output F0. All field evaluations below are in their own available fluid.

Because closure(T) is contained in K, the connected E is contained in G_T intersect G_D0. Equality V=U0 outside a sphere continues throughout E. No equality is thereby inferred in a bounded common-fluid component.

## 2. Identical material case

If D0=D1, connected G_D0 gives K=closure(D0). No open subset of D0 can lie in G_T, because neither donor is available there and the stated cell cover cannot represent the nonzero physical V there. More explicitly, any open cell there has both coefficients zero; then V vanishes on an open set and by connected G_T everywhere, contradicting its coefficient-one plane at infinity. Thus D0 is contained in closure(T). Together with T contained in closure(D0), regular openness of both smooth one-sided materials gives T=D0. This conclusion uses only availability, without needing a new forward uniqueness theorem.

## 3. Exposed donor patch by a LAST continuous-path contact

Assume D0!=D1. They have equal finite volume because rho is rigid. Regular openness shows D0 cannot be contained in D1: a proper inclusion between these distinct regular-open materials leaves a nonempty open strict difference and hence strictly different volumes. There is therefore x in D0 intersect G_D1. If an initial difference point lies on Gamma_D1, the open D0 and D1's exterior half-chart supply such a strict exterior point.

The open connected G_D1 is path connected. Choose a continuous path gamma:[0,1]->G_D1 from x to a point outside a ball containing both closures, with a continuation to infinity avoiding that ball. The set {t:gamma(t) in closure(D0)} is nonempty compact, and excludes1. Let t_* be its MAXIMUM. Then z=gamma(t_*) belongs to Gamma_D0 strictly inside G_D1, and every gamma(t), t>t_*, lies in G_D0 intersect G_D1 and connects to infinity along the remaining path. Thus these points belong to E.

Shrink a smooth boundary half-chart about z to avoid closure(D1). Its outward D0 half is connected and meets gamma(t) for t>t_* sufficiently near t_*. It therefore lies entirely in E. A smaller relatively open wall patch P has a whole outward collar in E, and K equals closure(D0) in that local chart. No transverse perturbation, finite crossing number or global common-fluid connectivity is assumed.

## 4. Retained exposed patch or actual one-survivor cut

No point of P can be interior to T, since its every ambient neighborhood meets the outward E side, disjoint from T.

If P is contained in closure(T), then P is contained in Gamma_T. Smooth equal-dimensional embedded-surface inclusion gives local equality on a nonempty smaller patch. The material sides agree, since T has no material on the outward side. The common fluid collar lies in E and hence in the unbounded component of G_D0 intersect G_T. Their full complex far fields agree by section1. Apply the complete C033 exposed-common-patch theorem: the shared patch propagates to full connected boundary components, and ENTIRE connected boundaries and the same inward side give T=D0. The exact full proof and its assumptions are carried in DEPENDENCIES.md.

Otherwise choose z in P outside closure(T), so z is in G_T. Take a small ball B contained in G_T intersect G_D1, meeting Gamma_D0 in one smooth sheet with its outward half in E. The inward open half B intersect D0 is true target fluid where U0 is unavailable. An open representation cell meets this half; on a nonempty open subcell V=c U1 for a constant c. The coefficient is nonzero, since a zero physical V on an open subset of connected G_T would contradict its original incident plane.

Both V and cU1 solve Helmholtz on the entire B, so analytic continuation gives V=cU1 throughout B. On its outward half V=U0, whence U0=cU1 on an open subset of E and therefore everywhere in connected E. At infinity,

    0=U0−cU1=(1−c)p+O(1/r).

Since |p|=1, c=1. Thus U0=U1 on E and F0=F1 as the COMPLETE FF4 angular functions. No angular truncation, bounded-row sum rule, freely chosen density or continuation of U0 through D0 was used. Since the identical-material case was already handled, a distinct T forces D0!=D1 as well.

## 5. Logical and physical limitations

The proof DEDUCES donor matching from the fully realized target. It does not assume matching was known before construction and does not prohibit such a construction from establishing the first counterpair.

K is a diagnostic envelope, not a substituted physical obstacle. It retains all hidden common fluid. A target outside K may contain an exposed donor patch in its interior, so section4's dichotomy can fail. More than one surviving donor in the inward cut likewise changes the conclusion to a full actual linear relation; no pairwise equality follows automatically. Arbitrary variable coefficients require their volume commutator, and rough interfaces require their complete weak-source analysis. None is silently covered.

First open physical arrow: realize or exclude T under the complete printed physical conditions. The implication provides a necessary output test and reduction, not that missing realization.
