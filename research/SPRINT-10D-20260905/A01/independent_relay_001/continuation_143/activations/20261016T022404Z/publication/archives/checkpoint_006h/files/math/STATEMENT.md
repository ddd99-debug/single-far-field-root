Current readable view of immutable006. ACTUAL scoped correct per ACCEPTANCE_PACKET_006.json, not T_Q1 or later research. Frozen pre-review wording below remains historically unchanged. Journal031 is separate AUTHOR_RESEARCH calibration.

# C143: three precise countertests of proposed continuation methods

Candidate T_three_method_countertests_Q1. AUTHOR_RESEARCH; CHECKPOINT.
No independent verdict is inherited. This is not T_Q1 and excludes no new
equal-data competitor class. The original activation and hard end remain.

## Definitions and common physical setup

Put P(y)=sum_i(y_i^2+y_i^4)-1, K={P<0}, rho=sqrt((sqrt(5)-1)/2).
For arbitrary kappa>0 and real unit delta retain exactly
p(y)=exp(i kappa delta.y). The actual reference total field u_K=p+s_K
solves (Delta+kappa^2)u_K=0 outside K, has zero whole boundary trace, and
s_K is outgoing. Write gamma_K=partial_nu u_K, with nu pointing from
material into fluid, and s_K(r theta)=exp(i kappa r)F_K(theta)/r+O(r^-2).
An admissible competitor D is nonempty and bounded, has path-connected
material, compact connected embedded one-sided C-infinity boundary, and
connected exterior. Use its own complete actual field, wall and normal.
No equality is asserted in a hidden fluid component.

For the geometric tests use the real orthogonal coordinates
X1=y1, X2=(y2-y3)/sqrt(2), X3=(y2+y3)/sqrt(2). The SAME polynomial is

 P_X=X1^2+X2^2+X3^2+X1^4+(X2^4+6X2^2X3^2+X3^4)/2-1.

Define b(z)>0 by b^4=(z^4+z^2-1)/2 for z>rho, and
Y(z)=(z,b,ib), n=2z+4z^3, chi=n^2-32b^4>=12.
For a complex target and source write q_Y(a)=(Y-a).(Y-a), bilinearly.
In Wick variables X3=iT write P_M(x,s,T)=P_X(x,s,iT).

## A. A later glancing source defeats the thin exterior-rim step

At z=3/2 let b^4=101/32, n=33/2, chi=685/4, and

 t=(33+sqrt(685))/(16b^3),
 a=(x,s,0), x=3/2-2bt/(1+t^2), s=2b/(1+t^2).

Then a is a real point strictly inside K, with

 P_X(a)<-571/10000,
 q_Y(a)=0,
 grad P_X(Y).(a-Y)=0,
 (partial_z q_(Y(z))(a))|_(z=3/2)=s sqrt(chi)/(4b^3)>0.

For every 0<h<=1/100 the past null-rim point
y_h=(1-h)Y+h a has Wick version y_(h,M) satisfying

 q_(y_h)(a)=0,             P_M(y_(h,M))>(5/2)h^2>0.

Thus this inside-K exit-glancing point remains incident on every sufficiently
short CLOSED EXTERIOR past rim. A thinner time step does not remove it.
It is not a first contact. For each fixed real source separately, there
are at most two real incidence parameters z>rho (with multiplicity not
needed for this count); this does not give finitely many contacts for a
whole smooth source wall.

No actual same-data D containing a, actual field singularity, or identity
of a transported cycle with the original real source wall is asserted.
The failed inference is specifically that later bad contacts necessarily
leave the exterior closed initial patch when its time step is shortened.

## B. The quartic commutator ladder has a nonzero actual wall defect

In the ORIGINAL y coordinates let L=Delta+kappa^2,
C1=[L,P], C_(j+1)=[L,C_j], Q4=sum_i partial_(y_i)^4. Then

 C1=2 sum_i P_i partial_i+6+12 sum_i y_i^2,
 C2=4 sum_i(2+12y_i^2)partial_i^2+96 y.grad+72,
 C3=288 Delta+192 sum_i y_i partial_i^3,
 C4=384 Q4,   C5=0.

Set c_delta=sum_i delta_i^4, B_delta=Q4-kappa^4 c_delta and
m_delta(theta)=kappa^4(sum_i theta_i^4-c_delta). For the SAME actual field,

 v_K=B_delta u_K=B_delta s_K is outgoing,
 F_(v_K)=m_delta F_K is not identically zero,
 f_K=(B_delta u_K)|Gamma_K is not identically zero. 

The conclusion holds for every kappa>0 and every real unit delta. The
complete signed pairing is

 integral_GammaK conjugate(gamma_K) f_K
   =-2i kappa integral_S2 m_delta(theta)|F_K(theta)|^2 dtheta.

For axial delta and for equal-component diagonal delta this pairing is
nonzero; for other delta it may vanish without f_K vanishing. If an arbitrary
admissible smooth CB D has the same full far field, the corresponding full
wall pairing on Gamma_D equals this one. It does not follow that f_D=0.

The exact tangential-operator and smooth quotient formulas in the proof
identify the retained volume and boundary defects. No analytic quotient
or analyticity of D is assumed. Termination of the polynomial commutator
ladder does not preserve even the actual reference zero wall, let alone
an arbitrary second wall or its whole finite eigenspace.

## C. The specified complete tangent flow loses ellipticity in finite time

Put x=X1, eta=X2+iX3, zeta=X2-iX3 and

 V=(zeta^3-3eta^2 zeta-2eta)partial_x+(4x+8x^3)partial_zeta.

Then VP=0, Veta=0, div V=0. Its local holomorphic flow Phi_sigma sends
R=(rho,0,0) along Y(z), with
sigma(z)=integral_rho^z dt/(8b(t)^3). For each finite z the full local
Jacobian exists and has determinant1. Let J be its Jacobian in real
reference X coordinates and g=J^-1 J^-T the complete pullback principal
matrix. At the finite parameter sigma(2), i.e. TARGET x=z=2,

 g11=chi(Y)/n0^2>0,     g11 g22-g12^2=beta<-16,
 n0=2rho sqrt(5),      chi(Y(2))=992.

The entries g11,g12,g22 are real, so the two real covectors

 xi=(( -g12 +/- sqrt(-beta))/g11, 1, 0)

are nonzero and satisfy xi^T g xi=0. This uses the full transverse flow
column and the complete three-variable inverse matrix. The zero principal
symbol persists despite the nonzero Jacobian and positive normal chi.

For a strictly separated nested comparison closure(D) subset K, R is an
interior point of the actual D fluid. Compactly supported smooth functions
on the exterior side of Gamma_K give an H2-normalized weakly zero sequence
with H1 norm tending0 and L_(sigma(2)) image tending0 in L2. Their traces
are zero on both walls. Hence no local elliptic H2 estimate modulo H1 holds.
Any global smooth nonsingular extension of this exact local deformation
that is the identity near D and infinity has a non-Fredholm ordinary
H2-to-L2 realization with inner Dirichlet and outer exact radiation
conditions. The same conclusion holds with the additional zero trace on
Gamma_K imposed on that Sobolev domain.

This is a countertest of ONE specified everywhere-elliptic coordinate
method. It does not exclude actual continuation through a nonelliptic
parameter, a different contour or function space, or any competitor.
The strict-nested hypothesis applies only to this proposed actual-fluid
realization; it is not added to T_Q1. Coordinator036's separate endpoint is
zeta=2, NOT eta=2 (eta stays0), and NOT our target z=2. That separate
calculation is provenance only and is not required for this statement.

## Combined scope and first open arrow

These three tests separate an exterior-rim geometry failure, a nonzero
actual complete-wall defect, and a full principal-form/Sobolev failure.
They are not physical nonuniqueness counterexamples and do not prove
singularities of the actual continued solution. None pays later source
transport, its branch identity, a fixed compact cycle or the far two-phase
bound. All original sources, outgoing branches and angular modes remain.
The old nested-tangency application is excluded as a new contribution;
journal027 preserves that correction.

First open arrow for T_Q1 remains: the actual full zero-wall germ after
the paid first source contact -> a paid later source-cycle/branch law with
its own original-plane-wave far estimate. Hidden starts also remain open.
Correctness, novelty and terminal CB contribution are separate. T_Q1 and
general CB are UNRESOLVED; no Lean claim and no prior verdict inheritance.
