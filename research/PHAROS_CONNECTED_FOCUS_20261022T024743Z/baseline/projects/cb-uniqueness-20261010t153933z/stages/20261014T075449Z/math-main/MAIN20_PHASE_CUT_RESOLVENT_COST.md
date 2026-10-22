# MAIN20 — the complete cost of a resonant phase-cut inverse

2026-10-14. Main AUTHOR_UNVERIFIED. This is a concrete source comparison
for the SAME original nested field, not a new fact or an N exclusion.
It follows the actual N05 calculation of the nonzero projected dual
response to a vartheta. It does not repeat the old mixed Wronskians.
No mathematical computation or new physical input is used.

## 1. Question and exact inputs

Keep the original shell Omega, unit plane p, actual field U, both
material normals, q and r, L=Delta+k^2, rho=|U|, vartheta=U/rho,
J=Im(bar U grad U), a=|J|^2/rho^3 and mu=rho a. Values at U=0 are zero.
Accepted a47 supplies the complete amplitude measure and critical-set
properties; ccec supplies original fluid/phase/response infrastructure.
All original shell resonances remain. N04's complete canonical source
construction and current N05's dual calculation are still unaccepted.

N05 defines z_phi=R_-^in(a vartheta), with L R_-^in f=-f and zero
inner trace, and derives the mixed moment

 M_a=(Q_a p,Q_a z_phi)_a,

where Q_a projects off the full phase space plus ENTIRE shell E. It
also gives a local proof that Q_a z_phi is nonzero. This does not
determine its correlation with the prescribed Q_a p.

A tempting local inverse is L(U theta)=2i a vartheta. A global real
theta is not supplied. Here I replace it by smooth, single-valued
phase cuts, retain their ENTIRE volume and wall loads, and compute
the response cost. This tests that proposed inverse quantitatively.

Overlap searches are saved in control/MAIN20_*SEARCH.json. They locate
the old angular/coarea covariance and dependent Wronskian calculations.
The original prior-stage N05 DERIVATION sections5--6 were opened at
their carrying ranges, as was this stage MAIN06. Their complete angular
load mechanism is reconstructed below; those manuscripts are not facts.

## 2. The uniform current pushforward, with all zeros retained

On U!=0 write beta=Im(dU/U), so J=rho^2 beta, mu=rho^2|beta|^2.
For a smooth circle function H use the spatial test
chi(rho^2/epsilon^2)H(theta), where chi vanishes near zero and equals
one above a fixed larger positive argument. Since div J=0 and J=0
on both walls, integration by parts gives

 int chi mu H'(theta) = -int H(theta) J.grad chi.

The right side is bounded by C_H int_{0<rho<C epsilon}|grad U|^2:
|J|<=rho|grad U| and |grad rho|<=|grad U|. It tends to zero. The left
side is dominated by C_H|grad U|^2. Consequently the positive finite
pushforward of mu has zero pairing with every derivative H'. Its
Fourier moments therefore identify it with

 theta_*(mu dx)=kappa dtheta,   kappa=(2pi)^(-1)int mu>0.       (20.1)

Strict positivity follows from a regular wall phase box where the
actual conormal phase is not constant, or from the accepted nonzero
phase-period input. No global real argument, regular global fibration,
or removal of a critical measure is used.

## 3. Smooth phase cuts and their complete distributional source

Fix any smooth nonnegative eta supported in (-1/4,1/4), integral eta=1.
For 0<delta<1 set eta_delta(t)=delta^(-1)eta(t/delta), periodized with
period pi. Let h_delta be the real, mean-zero, pi-periodic primitive

 h_delta'=1-pi eta_delta,       h_delta''=-pi eta_delta'.       (20.2)

Its mean derivative is zero. Its total variation in one period is
at most2pi, so ||h_delta||_infinity is bounded independently of delta.
Set V_delta=U h_delta(theta) in Omega and zero outside. This is a
single-valued test, with no chosen branch of theta. The map
z -> z h_delta(arg z), extended by zero at z=0, is Lipschitz for each
fixed delta; hence V_delta belongs to H1_0(Omega).

Off U=0, direct differentiation and div(rho^2 beta)=0 give

 L V_delta = a vartheta(h_delta''+2i h_delta')
           =2i a vartheta-D_delta,
 D_delta=pi a vartheta(eta_delta'+2i eta_delta).                (20.3)

Here the periodic functions are evaluated at theta. For each fixed
delta this is an integrable density dominated by C_delta a. No
uniform density or H^-1 bound for D_delta is asserted.

The full distributional formula, with zero extension to R3, is

 L V_delta^0=2i a vartheta-D_delta
              +q h_delta(arg q)delta_Gamma-
              -r h_delta(arg r)delta_Gamma+.                 (20.4)

All conormal expressions are assigned value zero where q or r vanish.
Here is the justification at every stratum. At a regular interior
sheet U=n Q with signed n, pi-periodicity makes
h_delta(arg U)=h_delta(arg Q) on both sides. The first normal
derivatives of V_delta agree, so there is no sheet delta. At a
regular wall, the inward derivative is the original conormal times
the indicated h; on Gamma+ the inward sign is minus, and its phase
shift by pi leaves h unchanged. This gives the signs in(20.4).
At exceptional interior zeros, the a47 H2-null cover has arbitrarily
small sum of squared radii; cutoff gradient L1 norms are correspondingly
small. The bounded gradient of V_delta controls the distributional
residual there. The candidate density is bounded by C_delta a and
has zero mass on the exceptional set. At wall-critical sets grad U=0;
take a sufficiently small neighborhood where |grad U|<epsilon_0,
then use finitely many smooth wall charts with bounded total cutoff
gradient L1 norm. The residual is O_delta(epsilon_0), and tends to
zero. This excludes an omitted critical distribution for EACH fixed
delta. It is not a uniform statement as delta tends to zero.

Thus no uncomputed nodal or physical-wall source is dropped in(20.4).
The all-H1 a-measure trace from the internally reconstructed N04
argument gives a fixed volume extension in H^-1 for its first two
terms. Alternatively (20.4), its bounded surface densities and
V_delta in H1 directly give the required H^-1 meaning of their sum.

## 4. Exact energy: the cut cannot be made a small angular correction

For each fixed delta, test the original weak equation LU=0 by
U h_delta(theta)^2 in H1_0(Omega). Product expansion gives exactly

 Q(V_delta,V_delta)=int mu |h_delta'(theta)|^2,
 Q(v,v)=int(|grad v|^2-k^2|v|^2).                            (20.5)

No spectral positivity is used. The mixed term and h_delta^2 term
are precisely the real weak equation just tested. All compositions
are legitimate Lipschitz homogeneous maps of U at fixed delta.
Using(20.1)--(20.2), and writing I_eta=int_R eta^2>0, gives

 Q(V_delta,V_delta)
     =kappa(2pi^2 I_eta/delta-2pi).                          (20.6)

There are TWO cut peaks on the2pi phase circle; this factor must not
be lost. Since ||V_delta||_L2 is uniformly bounded, (20.6) proves
||grad V_delta||_L2^2=2kappa pi^2 I_eta/delta+O(1). A bounded real
phase function can therefore have an unbounded spatial energy here.
This is a statement for the SAME hypothetical original field, not
an auxiliary obstacle example or a physical parameter search.

## 5. Complete incoming response and its compulsory cancellation

Work now on G_-, so the inner surface lies at its boundary and
V_delta has zero trace there. Let

 B_delta=r h_delta(arg r)delta_Gamma+.

The outer wall is a compact interior surface of G_- by strict nesting.
Equation(20.4), uniqueness of the incoming zero-inner-trace solution,
and compact support of V_delta give the exact identity

 2i z_phi=R_-^in(D_delta+B_delta)-V_delta.                    (20.7)

The same equality holds with all incoming maps replaced by outgoing
maps, and the corresponding z_phi. It is an auxiliary source identity,
not a new physical field or another incident measurement.

Uniform boundedness of h_delta implies B_delta is uniformly bounded
in H^-1 with fixed compact support: pair with H1 and use the ordinary
surface L2 trace. The fixed-geometry incoming inverse is bounded into
H1 on bounded fluid truncations, with the original inner boundary
condition. This can be constructed using its layer potential and
the accepted full exterior Dirichlet correction; no resonant
single-layer inverse is needed. Thus R_-^in B_delta is uniformly H1
near the shell. Since z_phi is fixed, (20.7) yields

 R_-^in D_delta=V_delta+2i z_phi-R_-^in B_delta,
 ||R_-^in D_delta||_H1(Omega) >= c delta^(-1/2)-C.             (20.8)

The cut response has a genuine divergent cost. It cancels the
divergent V_delta in(20.7). Deleting either term, or using the bounded
size of h_delta as a bound for its complete response, is invalid.
Both original walls have been kept: the inner boundary condition is
fixed and the entire outer source B_delta is explicit.

For the canonical source, applying Q_a to(20.7) gives

 2i Q_a z_phi=Q_a R_-^in(D_delta+B_delta)-Q_a V_delta.          (20.9)

Unlike h_delta(theta) alone, V_delta=rho vartheta h_delta(theta)
has an amplitude factor. Q_a V_delta need not vanish. The exact
canonical correlation pairs(20.9) with Q_a p; none of its complete
terms is annihilated merely by phase-space orthogonality. Tracing
(20.7) on the whole outer wall gives

 2i Tr_+ z_phi=Tr_+ R_-^in(D_delta+B_delta),                   (20.10)

since V_delta has zero trace. This pays the complete trace relation,
but supplies no zero or upper bound for the fixed trace.

## 6. What this test advances and what remains

This calculation identifies an explicit mechanism behind the resonant
dual-source obstruction: a local phase primitive requires a full cut
load, whose actual response costs delta^(-1/2) and cancels a matching
Dirichlet energy. The complete outer source stays bounded but cannot
be discarded. It sharpens the proposed phase-cut inverse as a method
test; it does not pay the prescribed mixed correlation, nonradiation,
nodal-image condition, opposite inner return, or general N.

No strict-blind or native correctness claim is made. This is main
carrying mathematics for comparison at the existing N natural return;
it is not an additional assignment, helper or submission. General
N/X/CB/SC remain separately OPEN.
