# D002 — actual-source remote-response sign test and its finite-geometry gap
AUTHOR_RESEARCH. Derived by M after D001; not a carrying theorem, protected state, or CB result. No inverse/near-root assumed. This is a possible nonmultiplicative response input to route C, not a completed device.

## Same actual object
Take any two lawful current CB materials, the original unit plane p, and their entire actual far-field difference F=F1-F2 in the convention exp(ikr)F/(4pi r). Suppose F is nonzero. Fix D=D1 and its complete original-p response U. For each theta let U_D(x;-theta) be the auxiliary mathematical response to exp(-ik theta.x) on the SAME D. These are not additional physical incidences or independently chosen loads. Define
  Z(x)=integral_S2 conjugate(F(theta)) U_D(x;-theta) dtheta.
All x used below are in the genuine exterior of D. Thus Z is the actual forward response to H(x)=integral conjugate(F(theta))exp(-ik theta.x)dtheta. It includes the complete scattering of that incidence by D.

## Source-specific sign calculation
For x=r omega beyond an enclosing sphere, gamma=d.omega,
  U(r omega)=exp(ikr gamma)+O(r^-1),
  Z(r omega)=r^-1[exp(ikr)A(omega)+exp(-ikr)B(omega)]+O(r^-2),
where
  B(omega)=-2pi/(ik) conjugate(F(omega)),
  A(omega)=2pi/(ik) conjugate(F(-omega))+F_Z(omega)/(4pi).
F_Z is the outgoing far field of Z-H; it is not discarded. The H expansion follows by two integrations by parts in the smooth latitude average, exactly as in FULL-read C082 section3 (blob0056ca470586723a45b06af3b1dc438a5540ef4b). No expansion of a plane atom as L2 data is used.

Choose omega with F(omega) nonzero and gamma outside {-1,0,1}. Such omega exists because F is continuous and nonzero somewhere, whereas these forbidden latitude sets have empty interior. Then
  r Re(U Z)(r omega)
    = Re[A exp(ikr(1+gamma))+B exp(ikr(gamma-1))]+O(r^-1).
The two absolute positive frequencies are distinct, and B is nonzero. The leading real trigonometric polynomial T has Cesaro mean0 and mean square
  s=(|A|²+|B|²)/2 >0,
while |T|<=M=|A|+|B|. For any c<s/(2M), T cannot stay above -c on a tail: otherwise the zero mean makes mean(T_+)=mean(T_-)<=c, hence mean(T²)<=M mean|T|<=2Mc<s, a contradiction. The same argument applies to -T. Therefore the ACTUAL Re(UZ) takes both signs at arbitrarily distant genuine-fluid points, with nonzero values. The O(r^-1) error in r Re(UZ) preserves chosen signs along appropriate sequences.

This uses the original plane and its actual adjoint source. It is not an arbitrary indefinite-form counterexample. It also gives no useful uniform radius or lower magnitude over varying geometry/F: A,F_Z and the needed ray/location are all current physical quantities.

## Where this might enter a finite response
For a small sound-soft ball centered at such an x, separated from D, the expected full outgoing perturbation is
  delta F_D(theta)=-4pi epsilon U(x) U_D(x;-theta)+O(epsilon²)
in a complete angular norm. Hence its first residual-cost term would be
  2 Re <F,delta F_D> = -8pi epsilon Re(U(x)Z(x))+O(epsilon²).
The ball is a physical material addition, not a free point source. However this displayed asymptotic is NOT yet a carrying import in this record. A full proof must use the actual Dirichlet Green kernel of D, rescale its sphere single layer, prove the uniform all-mode inversion/remainder, and only then identify the complete far field. It must include the fixed forward inverse and actual distance margins.

Even a proved detached-ball step is not CB: D union ball has disconnected material/boundary. A finite positive-thickness connected extension needs an actual whole-exterior response estimate, all new tube/root walls, and exact topology. Old C068 thin-tree convergence is a possible scoped tool to inspect, not a fresh theorem or free strong-norm control. A limiting zero-thickness curve is not an allowed endpoint.

## Attempted terminal implication and present failure
Both signs of this true scalar response could give a strict local residual decrease after the missing physical realization. That is NOT a controlled non-diagonal near-root, a fixed-factor all-tail contraction, or an exact match. Repeating steps may drive locations to infinity, tube radii to zero, strong derivatives to infinity, or destroy a uniform inverse/reach budget. No compact family, cumulative strong cost, or complete residual contraction is proved.

First presently unpaid physical arrow: establish a lawful finite whole-CB response correction with a complete all-angle error bound and useful finite cost from this actual-source sign, rather than only a detached-ball derivative. If that arrow merely yields one small negative derivative, the next global cost/compactness arrow remains open and this must remain secondary mechanism research.

## Prior and literature scope
The sign proof above is a direct actual-field calculation; targeted whole-library novelty UNKNOWN. Public generic search returned primary topological-sensitivity literature (Samet–Amstutz–Masmoudi2003, DOI10.1137/S0363012902406801; Kress–Päivärinta1999, DOI10.1137/S0036139997332257). Only abstracts/metadata were read, no theorem imported. Standard small-obstacle/adjoint formula is not credited as new. No public query contained private candidate text. No numerical scattering or exact computation was run.

