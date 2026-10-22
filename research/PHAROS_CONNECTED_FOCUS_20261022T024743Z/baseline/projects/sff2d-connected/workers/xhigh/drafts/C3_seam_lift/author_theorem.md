# C3: finite-time short-edge transfer with exact boundary lifts

AUTHOR CANDIDATE — UNVERIFIED. No native submission is authorized.
This replaces the source-identification argument, not the old author's files.
The conclusion is a bounded local propagation unit. It is not the full M return.

The main correction is substantive. A free incident wave is not made a
Dirichlet wave by naming its discontinuous odd extension. The scattered wave
with boundary value minus that incident wave contains a nonzero-boundary
lift. At separated entrance and exit neighborhoods the direct lift vanishes,
but its volume forcing remains. At an extraction boundary, a local time
cutoff creates an additional, generally non-negligible term. All these terms
are displayed below. The original volume-volume kernel is retained verbatim
as a component; it is not relabelled as the complete boundary transfer.

## 1. Fixed geometry and data

Work initially at physical frequency one. Let R tend to infinity and put
kappa=sqrt(R). Fix a finite collection of models with

    t=(-sin(theta/2),cos(theta/2)), A=-ell t, B=ell t,
    b=2ell, 0<b_-<=b<=b_+,
    Gamma=[A,B] union (A+[0,infinity)(1,-1)/sqrt(2))
                    union (B+[0,infinity)(1,1)/sqrt(2)).             (1)

An end model omits the appropriate ray. The physical cluster is
Y_(R,lambda)+kappa Gamma, where Y_(R,lambda)=Y_R+tau(lambda)n,
lambda belongs to a fixed compact real box, n is fixed, and tau is C1 on
a neighborhood of the box. Only one lambda derivative is asserted.
The short edge and both of its endpoints undergo the same translation.
All constants may depend on the fixed collection, box, and finite word list.

Let Omega be the intrinsic slit completion of R^2\Gamma. At an internal
vertex its two fluid sectors are distinct boundary copies. If the infinite
rays separate components, take their direct sum. Let P be the nonnegative
Dirichlet Friedrichs Laplacian, defined by the closed form

    a(u,v)=integral_Omega grad u.grad(conjugate v),
    form domain H_0^1(Omega)=closure of C_c^infinity(Omega) in H^1.

Write D_s=Dom((1+P)^(s/2)), with its graph norm, for s>=0; negative
orders are Hilbert-space duals. Define S(t)=sin(t sqrt(P))/sqrt(P), with
the value t at zero spectral parameter. A double is used only for
Dirichlet-domain localizers: u is identified with (u,-u)/sqrt(2).
A free tip has doubled angle 4pi. Nonzero-boundary lifts below are NOT
put in that odd smooth domain.

Choose 0<r_0<r_1<b_-/20 and a real C-infinity function c on [0,infinity),
equal to one on [0,r_0], zero on [r_1,infinity), and constant near zero.
On each intrinsic sector put

    chi_A(q)=c(|q-A|), chi_B(q)=c(|q-B|),
    C_A=[-Delta,chi_A], C_B=[-Delta,chi_B].                         (2)

These functions are radial near each relevant vertex, smooth across every
straight seam of the double, and constant near all cone points. Their
supports are disjoint. The first-order operators in (2) have support in
the complete annuli r_0<=|q-A|<=r_1 and r_0<=|q-B|<=r_1, respectively.
All boundary faces and every angle in these annuli are included.

The external data are the actual prescribed cone-free unfolded free legs,
as in the old theorem: a fixed finite list of ordinary reflection words,
with the actual sign epsilon_w=(-1)^(number of Dirichlet reflections),
sheet and fluid-sector assignments, and Euclidean image locations Q_w.
No additional reflected word is inserted to force a boundary condition.
The leg hypothesis certifies the external word, not a boundary condition
on the cluster. Certification of a proposed whole-graph word list is not
a conclusion of this local theorem.

Use physical coordinates w in fixed source or target balls. In the physical
Euclidean coordinate of a sector, each image has the form

    Q_w(w)=Q_w(0)+kappa^-1 O_w w,
    |partial_lambda Q_w(0)|<=C/kappa,
    c_- kappa<=|q-Q_w(w)|<=c_+ kappa                         (3)

on both closed cutoff neighborhoods that occur for that leg. O_w is a
fixed orthogonal matrix. We require the elementary extension of (3) from
the old gate to its enclosed r_1-disk; it follows from the gate estimate
by the triangle inequality after increasing the threshold on kappa.
Developments of overlapping charts are related by an isometry J; the SAME
word has Q_new=J Q_old and I_new=J I_old. Distinct physical paths are summed,
not identified by chart overlap. A sector is a physical planar sector, so
the image wave has a single Euclidean continuation across its cutoff disk.
Different intrinsic sectors remain separate summands.

For entrance and exit independently, form the specified finite signed sum

    v_-(s,q,z)=sum_w epsilon_w S_0(s,q,Q_w(z)),
    v_+(s,q,x)=sum_w epsilon_w S_0(s,q,Q_w(x)),
    S_0(s,q,Q)=(2pi)^-1 1_(s>|q-Q|)(s^2-|q-Q|^2)^(-1/2).           (4)

Each summand satisfies (partial_s^2-Delta)v=0 on its whole cutoff
neighborhood. Reflections are used only to develop the given external
leg. The cluster boundary is enforced by the lift construction below,
not by claiming that (4) already has zero trace on either face.

Choose psi_-,psi_+ in C_c^infinity((c_-/4,4c_+)), both equal to one on
[c_-/2,2c_+]. Every member of a represented wave uses the same profile
in every chart; signs and profiles cannot be varied between descriptions
of the same wave. Different entrance and exit profiles are allowed.
Set

    V_-(s)=psi_-(s/kappa)v_-(s), V_+(s)=psi_+(s/kappa)v_+(s),
    g_-=integral exp(i kappa s)V_-(s) ds,
    g_+=integral exp(i kappa s)V_+(s) ds.                          (5)

All integrals involving retarded waves are distributions or their
time-mollified limits. Their frequency transforms in (5) are smooth
ordinary functions of physical q on the indicated neighborhoods.

Define the actual lifts, their forcing, and their frequency transforms by

    ell_-(s,q)=chi_A(q)V_-(s,q), ell_+(s,q)=chi_B(q)V_+(s,q),
    f_-=(partial_s^2-Delta)ell_-, f_+=(partial_s^2-Delta)ell_+,
    L_-=chi_A g_-, L_+=chi_B g_+,
    q_-=(-Delta-kappa^2)g_-, q_+=(-Delta-kappa^2)g_+,
    H_-=C_A g_-, H_+=C_B g_+,
    F_-=H_-+Q_-, F_+=H_++Q_+,
    Q_-=chi_A q_-, Q_+=chi_B q_+.                                (6)

The differential expression in (6) is taken on the physical sides. It is
not P applied to L_+ or L_- as an element of Dom(P). The Q terms are the
EXACT time-cutoff forcing; they will be proved rapidly small at frequency
kappa. In time domain they contain both psi'' v/kappa^2 and
2 psi' partial_s v/kappa. No term is omitted because its trace is small.

Let d_0=b_-/2, T_1=4(1+b_+), T_2=T_1+1. Take

    rho in C_c^infinity((d_0/4,T_2)),
    rho=1 on [d_0/2,T_1].

The supports in (2) have distance greater than d_0. For a smooth compact
time function a write

    M_a=integral_0^infinity a(t)exp(i kappa t)S(t)dt,
    M=M_rho,
    N=(P-kappa^2)M=-M_(rho'')-2i kappa M_(rho').                 (7)

N is a bounded spectral operator in every fixed pair of power domains
with the bounds stated below. The identity in (7) is part of the proof.

## 2. The exact retarded physical attachment

For each entrance leg define

    u_-(s)=-ell_-(s)+integral_0^s S(t)f_-(s-t)dt,
    partial_s u_-=-partial_s ell_-+integral_0^s cos(t sqrt(P))
                                                  f_-(s-t)dt.   (8)

These are the displacement AND velocity of the retarded scattered field
with boundary value -Tr ell_-. They have zero past and solve the homogeneous
wave equation in the physical fluid. The energy boundary convention is
u_-+ell_- in H_0^1 locally. The response is uniquely determined by this
boundary value and the zero past. In particular its density is not free.

Near the exit disk the direct term -ell_- and its velocity are identically
zero. Select exactly the local time window by replacing the convolution
there with

    u_-^rho(s)=integral_0^s rho(t)S(t)f_-(s-t)dt.                  (9)

Thus (9) is the compact-local-time part of the ACTUAL lifted response (8).
It need not itself satisfy the homogeneous wave equation; its window
forcing is retained through N. Let nu be the normal pointing out of the
fluid, on each intrinsic face. The complete boundary-extracted transfer is

    B_R(x,z)=integral exp(i kappa v) Theta(v/kappa)
       integral_(s+u=v) <Tr ell_+(s),partial_nu u_-^rho(u)> ds dv. (10)

Here the boundary pairing uses positive arclength on all exit faces. It is
a weak conormal pairing, defined equivalently by the volume identity (11)
below; thus it includes the vertices without assuming a classical pointwise
normal trace there. Theta is smooth, compactly supported in (0,infinity),
and equals one on [c_-/4,8c_++T_2+1]. It is one on the entire convolution
support. The physical time windows are psi(time/R), rho(time/sqrt(R)),
and Theta(total time/R).

The exact identity, including the extraction window term, is

    B_R = <F_+, M F_-> - <L_+, N F_->.                           (11)

All brackets in this paper are the real-area complex-bilinear pairing,
without conjugation. In particular the old volume kernel occurs as

    K_vol=<H_+,M H_->,
    B_R=K_vol-J_rho+R_ext,
    J_rho=<L_+,N H_->,
    R_ext=<Q_+,M H_->+<H_+,M Q_->+<Q_+,M Q_->
                                      -<L_+,N Q_->.             (12)

J_rho is not declared rapidly small. It has the same required O(kappa^-1)
bound as K_vol. This is the first valid replacement of a volume-only
interpretation of the physical boundary transfer at a compact time window.

To match the old extraction convention exactly, set its incoming cutoff
chi_-=chi_A and its outgoing cutoff chi_+=1-chi_B. Then
D_+=[P,chi_+]=-C_B, and C_+=D_+^t=C_B. Thus H_+ in (6) is precisely the
old transposed first-order extraction source, with this legitimate fixed
choice of cutoff. Other Duhamel conventions change the corresponding signs
consistently; none changes the estimates.

For the direct unreflected source, the UNTRUNCATED version of (8), with
ell_j=chi_j v and f_j=C_j v, is an exact partition term of the original
point-source scattering problem, not a substitute illumination.
Indeed on a finite physical screen choose a smooth chi_tot equal to one
on its complete boundary, zero on the central source and target balls,
and compactly supported. Include chi_A,chi_B in a finite smooth partition
of chi_tot; the remaining members cover every intervening edge and every
remaining vertex. All these functions are chosen before the high-frequency
limit in their respective cluster or macro coordinates. The sum of the
boundary values -chi_j v is exactly -v on the complete screen. Summing (8)
therefore gives its actual retarded scattered wave by uniqueness. In this
partition identity the exterior psi factors have not yet been inserted.
An exit
partition of the boundary Green formula includes (10) as its off-diagonal
entry. The known Dirichlet-data part of that formula is supported on the
input boundary patch and hence is zero on this disjoint exit patch.
The remaining partition entries are retained as other physical terms; no
bound for them is claimed by this local theorem.

For clarity, the exact original-exterior transfer is also defined explicitly.
Let G_-,G_+ be the same signed sums of complete outgoing Phi_kappa legs.
The Abel transform of the untruncated retarded off-diagonal term, with the
same fixed LOCAL window rho, is

    B_out=<C_B G_+,M C_A G_->-<chi_B G_+,N C_A G_->.             (11a)

It has no exterior source cutoff. B_R in (10) is its compact-total-time
realization, and the theorem proves B_out-B_R=O(kappa^-A) for every fixed A
with all the prescribed derivatives. Thus the original physical term is
retained explicitly. This assertion propagates the exterior difference
only through M and N. It does NOT assert that truncating the complete
global boundary drive changes its full-resolvent response by a small amount.

The same local identity is valid for every actual supplied unfolded word:
pulling back by its Euclidean isometry preserves the wave expression,
area, distance, and the trace of ell. Its original sign multiplies the
entire lift and the entire forcing in (8), not only H. A finite sum gives
the prescribed exterior-leg transfer, with all cross pairings on extraction.
This uses the given actual exterior legs and does not manufacture a new
source, phase, or mirror word. It does not assert that such a finite list
is the full exterior wave or that all remaining graph terms have been paid.

## 3. Statement of the estimates

For any preselected finite target-coordinate, source-coordinate, and
source-normal derivative orders on fixed central sets, and at most one
physical control derivative, let D denote any of those mixed derivatives.
All construction orders may depend on this fixed selection. Then

    ||D H_-||_2+||D H_+||_2 <= C_D,
    ||D L_-||_2+||D L_+||_2 <= C_D kappa^-1,
    ||D Q_-||_2+||D Q_+||_2 <= C_(A,D) kappa^-A for every A,      (13)
    |D K_vol|+|D J_rho|+|D B_R|+|D B_out| <= C_D kappa^-1,
    |D R_ext| <= C_(A,D) kappa^-A.                              (14)

The raw H and Q need not belong even to D_1. That part of the old theorem
is withdrawn, as is its raw exterior-tail assertion into arbitrary D_s.
Small nonzero trace is not zero trace.

Let A_- and A_+ be any of the old properly supported compact-frequency,
order-zero microlocalizers in the entrance and exit gates, with smooth
equivariant kernels on the double and fixed compact xi support. They need
not avoid geometric frontier directions. For every fixed j>=0,

    ||A_- D H_-||_(D_j)+||A_+^t D H_+||_(D_j)<=C_(j,D)kappa^j.  (15)

If a finite family of these localizers does not sum exactly to I, retain
the exact complement I-sum A_j. In particular I=A+(I-A) on each end gives
four volume terms and loses no direction. The original selected kernel

    K_A=<H_+, A_+ M A_- H_->                                  (16)

has all the bounds in (14). Complement terms have those same scalar
bounds. They are not advertised as rapidly small. The boundary correction
J_rho and R_ext are retained in addition to these volume terms.

For all fixed real s,t and any fixed smooth time profile a supported away
from zero as above,

    ||M_a||_(D_s->D_t)<=C_(s,t,a) kappa^(t-s-1),
    ||N||_(D_s->D_t)<=C_(s,t) kappa^(t-s).                       (17)

The same estimates hold when sandwiched by the stated domain-preserving
microlocalizers or their exact complements. Fix zeta in C_c^infinity((1/3,3))
equal to one on [1/2,2], and let Pi=zeta(sqrt(P)/kappa). Every resulting
off-band operator, for example

    E=A_+ M(1-Pi)A_-,
    E_N=A_+ N(1-Pi)A_-,                                       (18)

has norm O(kappa^-A) between any fixed D_s and D_t for every A.
This is an exact band/off-band splitting, not a resolvent regularization.

For N_b fixed local blocks T_i of type A_+M_a A_- and fixed smooth-gate
interfaces C_i of differential orders d_i>=0, with fixed identifications
between their physical gate charts,

    ||T_(N_b) C_(N_b-1) ... C_1 T_1||_(D_s->D_t)
               <=C kappa^(t-s+sum_i d_i-N_b).                  (19)

Only the legitimate maps C_i:D_(d_i)->L2 are required; the interfaces may
fail to preserve the odd high-order domain. With d_i=1 and t=s+r the
exponent is r-1. An off-band factor gives arbitrary decay after reserving
enough orders. If some compact-window endpoint factors are N-type rather
than M-type, each such replacement raises the exponent by one. In a scalar
end attachment this is exactly balanced by replacing H=O(1) with L=O(kappa^-1),
as in J_rho. No uniformity in N_b, in growing windows, or in arbitrary
unlisted interface insertions is claimed.

Replacing the exterior truncated waves by their complete outgoing free
legs Phi_kappa(q,Q)=(i/4)H_0^(1)(kappa|q-Q|), with the SAME images and
signs, changes all kernels (11),(12),(16) by O(kappa^-A) with all D.
On raw sources this is an L2 statement and a physical half-chart C^h
statement. After A_- or A_+^t it is a map from any prescribed negative
Sobolev source space on a fixed central ball or circle into any fixed D_j,
with arbitrary decay. After M or N the same arbitrary-decay domain conclusion
holds even for the cone-supported time defects Q. No raw odd-domain claim
is made for a nonzero trace.

For a fixed source circle S_a and compatible outgoing data
(w,partial_nu w) in H^(1/2)(S_a) times H^(-1/2)(S_a), the complete circle
pairing with B_R or B_out and its source normal derivative is O(kappa^-1) in any
prescribed finite C^m norm of the physical target, including one control
derivative. Arbitrary-decay errors have the corresponding operator bounds.
This is a distributional consumer of this local kernel. It is not yet the
whole W_a-to-Y scattering operator, and it does not put the incident plane
or regular entire controls in an outgoing data space.

If the actual graph equals the fixed model throughout the T_2 causal
neighborhood of the two full cutoff disks, (8)-(12) for this window coincide
with the corresponding localized graph terms. In the supplied geometry
other macro-nodes have distance at least c kappa in cluster units, so this
condition holds for all sufficiently large R. Equality concerns the full
time operator, not separately nonlocal spectral projectors on two geometries.

## 4. Proof of exact source identification and the complete gate cover

Start with time-mollified V, so ell is a smooth-in-time H1 lift, compact in
space and zero near time zero. Its ordinary physical Laplacian is L2; its
trace can be nonzero. Its physical forcing is

    f=psi C v+chi[(psi''/kappa^2)v+(2psi'/kappa)partial_s v].     (20)

The second term is supported at exterior times uniformly separated from
the free front. For v uncut in time, simply f=Cv. No differentiation is
taken across an artificial odd jump in writing (20).

Let r=S*f. In the Friedrichs energy sense,
(partial_s^2+P)r=f, r has zero trace, and r and its velocity have zero past.
The physical-side identity for ell is (partial_s^2-Delta)ell=f.
Consequently u=-ell+r has zero interior wave expression, trace -Tr ell,
and zero past. A difference of two such solutions has zero trace and solves
the zero-data Friedrichs wave equation. Its energy is zero, hence it is
zero. This proves (8), including uniqueness and its cosine velocity.
Mollification can then be removed distributionally.

This argument is valid up to a sector vertex. The lift is the restriction
of a smooth ambient wave times a radial cutoff; in each physical sector it
is H1 with ordinary Laplacian L2. The zero-trace response is selected by the
closed form. There is no identification of the two different sectors at
the same planar point. At a free tip the same restriction has a well-defined
value on both faces, and the energy construction uses the full slit domain.
No fictitious smooth odd extension of ell is involved.

The delta-prime seam term in an odd extension is therefore accounted for,
not suppressed: it belongs to the explicit nonzero-boundary term -ell.
The statement that ell=S*f is false when Tr ell is nonzero. The correct
statement is (8). On the region where chi=1, v+u is zero on BOTH incident
faces, irrespective of whether v alone is zero on either one. This solves
the corner compatibility issue without an infinite image-group closure.

For a complete annular gate cover, work on its doubled compact annulus.
Each point has a smooth disk chart missing all cone points. At a seam take
a reflection-invariant disk that meets just that straight seam; at other
points use an interior disk and its reflected partner. A finite subcover
exists by compactness. Choose nonnegative bumps in these disks, include
their reflected copies, and divide by their positive sum near the complete
annulus. The resulting eta_j are a smooth equivariant partition of one.
Choose eta_(j,0)=1 near supp eta_j. Then exactly

    C_A=sum_j eta_j[P,chi_A]eta_(j,0),
    C_B=sum_j eta_j[P,chi_B]eta_(j,0).                          (21)

Derivatives of eta_(j,0) vanish wherever eta_j is nonzero, proving (21).
Taking the full transpose of (21) retains every eta_j derivative; their
sum gives C_A^t=-C_A and C_B^t=-C_B. One must not transpose only the
principal first-order part of a partitioned operator.
There is no physical-boundary contribution in this transpose: each straight
boundary segment in the support passes through the center of its radial
cutoff, so partial_nu chi is exactly zero there. Equivalently, the cutoff
is even in a smooth doubled seam chart. The same zero normal coefficient
holds for each partitioned first-order vector field.

Every direction on both annuli, including their seam crossings and the
frontier covectors, is covered. On a coordinate overlap representing the
same word, |I_new-Q_new|=|I_old-Q_old| by the exact isometry relation in
section 1. Thus the lifts and their traces agree; partitions introduce no
unrecorded mismatch. If two different words give different functions, they
are separate terms of the fixed sum (4), with their own prescribed sign.
The partition is applied to that sum, not used to choose an independent
value on each chart. This is why no missing overlap forcing arises here.
Only the harmless spatial gate partition (21) is used, rather than a
patchwork of unrelated local incident/reflected pairs.

For the exact extraction identity, set h=M F_-. Then h lies in Dom(P)
by section 5 below and has zero trace, while

    (P-kappa^2)h=N F_-.

For a smooth physical lift L_+, integration by parts against the zero-trace
h gives the weak Green identity

    <Tr L_+,partial_nu h>
       =<(-Delta-kappa^2)L_+,h>-<L_+,(P-kappa^2)h>.             (22)

At a vertex this is a definition of the weak normal pairing. It is independent
of the lift: replacing L_+ by a zero-trace difference annihilates (22) by
the weak equation for h. Integration against an H_0^1 approximation proves
the identity without an artificial circle around a cone or a discarded
vertex flux. Here (-Delta-kappa^2)L_+=F_+ exactly, giving (11).

The Fourier transform of (9) is M F_-. Therefore (22) is also the transform
of (10); Theta contributes nothing. For fixed kappa all time-distribution
products can be defined by mollification: their transformed spatial L2
norms and any fixed physical derivatives grow at most polynomially in a
temporary real transform frequency. Dominated convergence against a Schwartz
frequency test function gives the convolution and its support. This avoids
unjustified multiplication of coincident wavefront distributions.

Finally, integration twice by parts in t, with no boundary at either end,
using S''=-P S, yields

    (P-kappa^2)M=-M_(rho'')-2i kappa M_(rho').

Thus the window term in (11) is exact. Dropping it would incorrectly use
the Helmholtz equation for a compact-time transform. The direct entrance
lift at exit is zero because the two cutoff disks are disjoint, not because
its magnitude is estimated small. Both its displacement and velocity vanish
there. No sine semigroup identity is used.

## 5. Spectral and domain estimates with honest interface losses

For a smooth compact time function a supported away from zero let
h_a(eta)=integral a(t)exp(i eta t)dt. Integration by parts any prescribed
number of times gives |h_a^(j)(eta)|<=C_(j,L)(1+|eta|)^(-L).
The spectral multiplier is

    m_a(sigma)=[h_a(kappa+sigma)-h_a(kappa-sigma)]/(2i sigma).  (23)

At zero take its continuous limit. On 0<=sigma<=kappa/2 use the mean-value
formula for the numerator, obtaining O(kappa^-L). On
kappa/2<=sigma<=2kappa the bound is C/kappa. On sigma>=2kappa it is
C_L sigma^(-L-1). For every real e these imply

    sup_(sigma>=0)(1+sigma^2)^(e/2)|m_a(sigma)|
                                             <=C_e kappa^(e-1). (24)

For e<0 the low-frequency estimate is made stronger by selecting L>1-e;
one must not replace kappa^(e-1) by kappa^-1 there. On the high region
choose L larger than |e|+2. On the middle region the weight is comparable
to kappa^e. The functional calculus gives (17) for all s,t, not only
nonnegative gains. The integral defining M_a is bounded on L2 because
||S(t)||<=t on its fixed time support.

Off the plateau [1/2,2] of zeta, (23) and arbitrary choices of L prove
arbitrary decay with any fixed domain weights. Multiplying by
sigma^2-kappa^2 merely spends a finite reserve, proving the N version of
(18). Independently N=-M_(rho'')-2i kappa M_(rho') gives its sharp bound
in (17). This proves every spectral assertion without a resolvent.

In a smooth doubled gate chart an A kernel has the form

    (kappa/2pi)^2 integral exp(i kappa(q-q').xi)
                                      a(q,xi)eta(q')d xi,

with smooth fixed compact spatial and xi supports. Integration in xi bounds
it by C_L kappa^2(1+kappa|q-q'|)^(-L). Absolute row and column integrals
are bounded, giving L2 boundedness. Output derivatives give kappa powers;
commuting a derivative through input and output differentiates only the
smooth amplitude and cutoff and gives uniform H^j-to-H^j bounds.
Negative orders follow by transposition, real orders by interpolation.
Symmetrization under the involution makes the operator preserve oddness.

On compact smooth doubled charts the graph norms of powers of 1+P and
localized Sobolev norms compare by the interior elliptic estimate, iterated
with nested cutoffs. For even integers this follows directly from the
graph norm and elliptic control of 2j derivatives; interpolation and duality
give the other indices. These fixed-chart constants do not depend on kappa.
Hence A:D_s->D_s is uniformly bounded and A:L2->D_j costs kappa^j.
Its transpose has the same properties. This proves (15), (17)-(18) with
the localizers, and the corresponding bounds for I-A. It does not imply
that an arbitrary raw half-chart H has an H1 odd extension.

For a physical smooth-gate differential operator C of integer order d,
localized elliptic control yields ||C u||_2<=C||u||_(D_d).
The output is only asserted L2, not Dirichlet-compatible at higher orders.
For (19), let N_b>=2. Apply T_1:D_s->D_(d_1), then C_1:D_(d_1)->L2;
each middle T_i:L2->D_(d_i), then C_i:D_(d_i)->L2; and finally
T_(N_b):L2->D_t. The exponents add to

    (d_1-s-1)+sum_(i=2)^(N_b-1)(d_i-1)+(t-1)
                                      =t-s+sum_i d_i-N_b.

For N_b=1 use (17). This argument also works for real s,t and for distinct
models at successive blocks. An E factor has arbitrary input/output reserve
and arbitrary decay, absorbing the fixed polynomial costs of all other
factors. Replacing a T by N changes -1 to 0 in the same bookkeeping.
All differentiations of fixed finite products use the full Leibniz rule.

The raw-domain countercheck is explicit. On a straight half-chart n>0 take
chi=n^2 times an even bump that is one near a chosen seam point. Then

    [-Delta,chi]g=-2g-4n partial_n g near that point.

A long free leg has nonzero boundary value there for generic source position,
so the output has nonzero trace and is not H_0^1=D_1. The same is true of
an arbitrarily small nonzero free-tail trace. This does not affect (13),
(15), or (22), which use precisely the domains they claim.
For an explicit nonvanishing check, the endpoint calculation in (25) gives
a_kappa(v)=exp(i*pi/4)(8*pi*v)^(-1/2)kappa^-1+O(kappa^-3), uniformly
on its positive compact v interval. Its leading coefficient follows from
the Abel identity integral_0^infinity exp(i K w)w^(-1/2)dw
=exp(i*pi/4)sqrt(pi)K^(-1/2); subtracting the amplitude's value at zero
leaves a w^(1/2) endpoint and an O(K^(-3/2)) remainder. Taking K=kappa^2
proves that the displayed boundary value cannot vanish for all large kappa.

## 6. The full curved free legs, physical derivatives, and exterior errors

It suffices to estimate one summand, since the signs and number of summands
are fixed. Write r=|q-Q|, v=r/kappa. The exact transform in (5) is

    g(q,Q)=(2pi)^-1 integral_v^infinity
                  exp(i kappa^2 u)psi(u)(u^2-v^2)^(-1/2)du
      =exp(i kappa r)(2pi)^-1 integral_0^infinity
         exp(i kappa^2 w)w^(-1/2)(2v+w)^(-1/2)psi(v+w)dw.       (25)

The last smooth factor and all its fixed v derivatives are uniformly bounded
and compactly supported in w; v lies in a fixed positive compact interval.
On [0,kappa^-2] direct integration bounds the integral by C/kappa.
On the remaining interval integration by parts once gives the same bound:
the integral of the derivative of w^(-1/2) times the smooth factor is
O(kappa), and the integrating factor is kappa^-2. A smooth splitting cutoff
has exactly the same bound. Repeating this argument after any fixed v
derivatives gives

    g=exp(i kappa r)a_kappa(v), |partial_v^j a_kappa|<=C_j/kappa.

No quadratic or planar approximation to r was made. In particular its full
Fresnel curvature and the moving time front remain present. For each fixed
spatial gate order h and each allowed physical derivative D,

    |partial_q^h D g|<=C_(h,D) kappa^(h-1).                     (26)

Indeed partial_q^j r=O(kappa^(1-j)); Q changes by kappa^-1 times a fixed
orthogonal map under physical source/target differentiation, and by
O(kappa^-1) under one control differentiation. Thus every physical
derivative of the extracted phase kappa r is bounded, including the mixed
finite spatial derivatives with one control derivative. Differentiation of
v costs no additional positive power. The front was already moved to w=0
in (25), so this calculation has not frozen its position.

Equation (26) gives H=O(1) in L2 on a fixed gate and L=O(kappa^-1) in L2
on its full disk, even though L is not zero on the boundary. Formula (20)
gives the remaining time defect. Alternatively, put
e=Phi_kappa-g. The Abel transform of the complete Euclidean sine kernel
is Phi_kappa=(i/4)H_0^(1)(kappa r); the normalization follows by its
outgoing radial equation and the logarithmic delta normalization in two
dimensions. In the difference integral 1-psi is zero near u=v. Its smooth
amplitude has u derivatives O(u^-1-j) at infinity, uniformly in the fixed
v interval. One integration by parts makes it integrable; any further
number gives arbitrary powers of kappa^-2. Abel damping makes the initial
operation legitimate and its boundary term vanishes on removal. Consequently

    ||D e||_(C^h(full cutoff disk))<=C_(A,D,h)kappa^-A.          (27)

Since (-Delta-kappa^2)Phi=0 on that disk, q=-(-Delta-kappa^2)e.
This spends at most two spatial derivatives and two powers, absorbed in
(27). It proves the Q estimate in (13) without any odd-domain assertion.
It also proves the full outgoing-leg replacement, including its controls.

For a source distribution in H^-J of a fixed ball, bound its action on the
kernel by the H^J source norm of that kernel; the mixed derivatives in
(26)-(27) bound this norm uniformly. A finite coordinate partition proves
the same for a fixed circle. Thus raw error sources have arbitrary-decay
L2 norms. Applying A costs only kappa^j, and applying M or N costs the
specified finite domain factor. Increasing the arbitrary reserve proves
every source-space remainder assertion. The transpose argument gives the
exit version. Nothing here takes the value of a rough field at a cone.

## 7. Pairing estimates and all attachment terms

The bilinear Cauchy-Schwarz inequality is the Hilbert-space inequality
with the complex conjugate of the first entry as test vector. Therefore

    |<H_+,M H_->|<=C kappa^-1,
    |<L_+,N H_->|<=C kappa^-1.                               (28)

All Q-containing terms in (12) have arbitrary decay by (13),(17).
Exactly the same calculation works with A_+ M A_- or any exact-complement
term. Source derivatives act on the input legs, target derivatives on the
output legs, and the one control derivative on BOTH. In the common material
translation all of P,chi_A,chi_B,rho,A,Pi are fixed. Thus their derivatives
are zero; the two differentiated legs in (28) are the complete derivative.
This is an explicit computation, not differentiability inferred from a
uniform bound.

Normal derivatives on a fixed source curve are finite combinations of
coordinate derivatives with smooth geometric coefficients. Tangential
derivatives also differentiate these coefficients. For a circle z=a nu(phi),
with unit tangent t(phi), for example

    partial_phi(partial_nu B_R)
       =t.grad_z B_R+a(nu tensor t):Hess_z B_R,
    partial_phi^2(partial_nu B_R)
       =-nu.grad_z B_R+a(2t tensor t-nu tensor nu):Hess_z B_R
                          +a^2(nu tensor t tensor t):D_z^3 B_R. (29)

Thus three source-coordinate derivatives control the C2 circle kernels
needed for pairing against all H^(1/2) and H^(-1/2) circle data. Their
Fourier coefficients are bounded by C kappa^-1(1+|n|)^-2 by two integrations
by parts. Weighted Cauchy-Schwarz gives the asserted complete trace-pair
operator bound. For higher prescribed target or circle regularity repeat
with a larger fixed derivative reserve; all positive and negative modes
are present. There is no finite-mode substitute for the trace space.

Under x=Y+kappa q the scalar two-dimensional Green kernel has dilation
factor one. A physical gate commutator is kappa^-2 times its cluster
expression, while each gate area is multiplied by kappa^2. The two factors
cancel in K_vol. For the boundary expression (10), physical arclength
multiplies by kappa and the physical normal derivative by kappa^-1, again
giving no extra factor. The lift/window correction has the same scaling.
Hence (14) is the physical O(R^-1/2) bound. At a preassigned k>0 and d,
the fixed change y=k O^t x, O e_1=d, introduces only fixed constants in
lengths and derivatives; it does not select k or d after the geometry or
alter a coefficient-one incident plane.

## 8. Finite propagation, exact coverage, and the remaining problem

For smooth energy data the local form-energy identity with a Lipschitz
weight phi satisfying phi_t+|grad phi|<=0 shows that
integral phi(|u_t|^2+|grad u|^2)/2 is nonincreasing in a source-free cone
of dependence. The inequality follows from
2|u_t||grad u|<=|u_t|^2+|grad u|^2. Lipschitz multipliers preserve H_0^1;
form approximation gives the result for Friedrichs energy solutions.
There is no omitted vertex flux, since the calculation uses the defining
closed form. Zero data in the backward causal neighborhood therefore give
zero solution there. This proves finite speed and the local uniqueness
used in comparing the actual and model time operators.

The comparison neighborhood must contain the FULL disks, not merely the
annular H supports, because Q and the exit lift are supported on those
disks. Other macro-nodes are c kappa away in cluster units; fixed T_2
therefore suffices uniformly on the whole control box and its neighborhood.
Differentiating this local identity is legitimate and introduces no
unproved global inverse derivative.

The exact S(t) includes all geometric, strictly diffractive, mixed, and
repeated short-edge paths with time inside rho's plateau, and its precisely
weighted transition interval. Its four geometric/diffractive fronts are
not separated or replaced by scalar coefficients. Both sectors, all seam
charts, and the exact microlocal complements were retained. No cutoff
removes a geometric frontier, and no FHH half-axis boundary is dropped.
The new J_rho term records the time edges of this exact selection.

The first remaining WHOLE-GRAPH problem is a uniform macro-time late
construction including arbitrary repeated short-edge visits, right-angle
geometric chains, both exterior Euclidean tails, and a physical material
derivative. In macro variables K=R it must genuinely pay errors such as

    E_R:D_-J,c->D_(J+2),c with norm C_(A,J)K^-A,
    E'_R,j:D_-J,c->D_(J+2),c with norm C_(A,J)R^-1 K^-A.

The local E in (18) is not that error. A small full error must precede
Neumann inversion; a full resolvent retains its diagonal singularity and
cannot be granted arbitrary domain gain. Legitimate domain chains must
reserve the two-order loss of an inserted P'_j and keep both inverse
factors. Fixed finite (19) does not control N_b growing with R.

For clarity, the unrestricted growing-window countercheck remains. If
a(t)=rho_0(t/T), rho_0>=0 nonzero in C_c^infinity((1,2)), (23) at sigma=kappa
has modulus asymptotic to T integral(rho_0)/(2kappa). With T=kappa it is
order one. Euclidean L2 packets with Fourier support in shrinking annuli
about |xi|=kappa approach that multiplier norm. Those packets are NOT
confined to fixed gates. This does not refute actual M-return decay.

No original-plane illumination, actual M-control rank, positive thickness,
whole W_a/Y return, central connected ports, or final pair of distinct
smooth connected obstacles follows from this bounded unit. The accepted
7408e92180c4a7e1 and b878930cfbe3181a concern a different two-arm geometry
and are not predecessors of this proof. No native fact is claimed here.

## 9. Reference scope

The proof above derives its spectral, lift, gate, and leg estimates internally.
The following exact primary sources were read for comparison, not used as
unproved bounds on this family: FHH arXiv:1505.01043v1, Theorems 0.3/0.4/0.7
and complete section 4/Proposition 4.1; BW arXiv:1209.4883v2, Definition 1,
Remark 1, Assumptions 1-3 and Lemmas 3-5 including the proof; FW
arXiv:1411.6913v3, Theorem 3.5, section 4.1 and Lemma 6.1 with its proof.
FHH concerns fixed-geometry intersecting Lagrangians and smooth errors;
the present estimate does not import uniform long-leg constants from it.
FW's cited paths are strictly diffractive. BW's no-three-cone hypothesis
does not cover the repeated right-angle chains of the actual multi-panel
graph. None supplies the unpaid whole-graph estimate.

This is one complete AUTHOR repair candidate, pending independent whole-text
review and any later explicitly assigned native gate.
