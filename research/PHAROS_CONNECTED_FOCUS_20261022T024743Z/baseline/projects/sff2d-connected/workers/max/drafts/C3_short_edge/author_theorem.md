# Exact finite-window two-node transition by an energy pairing

Status: AUTHOR PROOF, UNVERIFIED. No native gate is assigned or used.
This is one local transition theorem, not a theorem about the complete M graph.
All auxiliary claims below are internal steps of this theorem.

The point estimate is obtained for the exact time-cutoff propagator, without
replacing it by its geometric or diffractive principal symbols. In particular,
no angular gap from a geometric diffraction direction is assumed.

## 1. Geometry, domains, and the precise operator

Work first at physical frequency 1. Put kappa=sqrt(R). Fix a finite collection
of the following models before R increases. In physical coordinates the local
screen is Y_(R,lambda)+kappa Gamma, where

    t=(-sin(theta/2),cos(theta/2)),
    A=-ell t, B=ell t, b=2ell,
    Gamma=[A,B]
       union {A+s(1,-1)/sqrt(2):s>=0}
       union {B+s(1, 1)/sqrt(2):s>=0}.

Thus the physical short edge has length b_phys=kappa b. The fixed numbers
theta and ell lie in the finite collection supplied by the
actual panel geometry; in particular 0<b_-<=b<=b_+<infinity. At an end panel
omit the corresponding attached ray. Both faces of every retained segment
remain present. The center has the form Y_(R,lambda)=Y_R+tau(lambda)n, with n
fixed and tau C1 on a fixed compact real control box Lambda, with a C1 extension
to a neighborhood of that box. Finite collections of such physical controls
are allowed, but only one control differentiation is taken at a time.

Let Omega=R^2\Gamma with its intrinsic slit completion, and let P be its
nonnegative Dirichlet Friedrichs Laplacian. Its form domain is the closure of
C_c^infinity(Omega) in H1 and its form is integral |grad u|^2. For the two-ray
model Omega can have two components: P acts on their direct sum. This does not
identify the two fluid sectors at a physical node. Equivalently, double each
intrinsic boundary component, use the conic Friedrichs Laplacian, and restrict
to the odd subspace. The odd identification is u -> (u,-u)/sqrt(2).
The statement below can be read in that realization, which permits smooth
charts across a straight seam. A free tip has doubled angle 4pi.

Write H=L2(Omega),

    D_s=Dom((1+P)^(s/2)) for s>=0,
    ||u||_(D_s)=||(1+P)^(s/2)u||_2,

and use Hilbert-space duals for s<0. In the doubled description take the odd
subspaces. The exact sine propagator is

    S(t)=sin(t sqrt(P))/sqrt(P), t>=0,

with value t at spectral parameter zero. These are the actual domains;
ordinary H^s at a cone is not substituted for D_s.

Choose finitely many entrance and exit gate charts with compact closures in
the smooth part of this intrinsic/doubled surface. Charts may cross a straight
seam. Each chart has a fixed Euclidean development I_j. Every gate and every
spatial cutoff is fixed in cluster coordinates, independently of R and lambda.
For the two-node passage one can take entrance gates on a small annulus about
A and exit gates on a small annulus about B, with radii less than b_-/10.
Their closed spatial supports then have intrinsic distance at least
d_0=b_-/2>0 (pairs in different components have infinite intrinsic distance).
Use all the required angular patches and both sector copies, without identifying
them. Gates on a larger fixed neighborhood work as well whenever the supports
are separated by d_0. No restriction on the diffraction angles occurs here.

Let A_(+ ,kappa), A_(-,kappa) be properly supported order-zero microlocalizers
whose input and output spatial supports lie in the respective exit and entrance
gates. In smooth coordinates they are finite sums of

    (kappa/2pi)^2 integral exp(i kappa(q-q').xi)
            a(q,xi) eta(q') f(q') dq' dxi.                 (1)

Here a and eta are fixed smooth compactly supported symbols/functions; xi is
in a fixed compact subset of R^2. A finite sum can cover every required
direction, including the two geometric frontier directions. The symbols may
equal one near those directions; no cutoff is required to vanish there.
Choose the cutoffs equivariantly in the double so that they preserve oddness.
The same result permits a uniformly bounded finite family of these symbols.

The exterior legs are the ACTUAL prescribed cone-free unfolded legs leading
from the fixed physical central source/target balls to these gates. A reflection
word is finite, all its reflecting line directions are fixed, and it carries
its actual Dirichlet sign. This theorem does not certify that a proposed word
is unobstructed in the whole graph: only words that are actual exterior legs
are attached. Their developed source positions Q_(j,R,lambda)(z), and target
positions Q_(j,R,lambda)(x), obey on every relevant gate

    c_- kappa <= |I_j(q)-Q_(j,R,lambda)(w)| <= c_+ kappa,   (2)
    Q_(j,R,lambda)(w)=Q_(j,R,lambda)(0)+kappa^-1 O_j w,
    |partial_(lambda_l) Q_(j,R,lambda)(0)|<=C/kappa.         (3)

The matrices O_j are fixed orthogonal matrices. Constants c_-,c_+ are strictly
positive and fixed. These conditions are precisely a/R,c/R in positive compact
intervals, after allowing a bounded distance from a vertex to its gate. A finite
word of reflections in the actual fixed-direction lines satisfies (3), since
their physical offsets have bounded first control velocities. The endpoints
A and B translate together; no interpolation across their short separation is
introduced. Conditions (2)-(3) also cover direct legs and one-free-tip models.

Here is an explicit retarded attachment. The Euclidean sine kernel is

    S_0(s,y,Q)=(2pi)^-1 1_(s>|y-Q|)(s^2-|y-Q|^2)^(-1/2).

In each gate choose a real smooth spatial cutoff chi, constant near every cone,
and a gate partition eta supported where derivatives of chi occur. Define the
first-order gate operator

    C=eta[P,chi]eta_0,
    [P,chi]v=-(Delta chi)v-2 grad chi.grad v,                (4)

where eta_0 is supported in the same smooth chart and equals one on a
neighborhood of supp eta. To fix the extraction convention completely, set
C_-=eta_-[P,chi_-]eta_(-,0), D_+=eta_+[P,chi_+]eta_(+,0), and C_+=D_+^t,
where transpose is with respect to the real area bilinear pairing. Both are
compactly supported first-order operators. Each unfolded leg with m ordinary
Dirichlet reflections carries the explicit sign (-1)^m; each odd lift is
(f,-f)/sqrt(2). For a single such leg, including its sign, put

    f_-(s,q,z)=C_- [S_0(s,I_-(q),Q_-(z))],
    f_+(s,q,x)=C_+ [S_0(s,I_+(q),Q_+(x))].                 (5)

Finite sums of (5), with their fixed signs and sheet assignments, give the
full chosen entrance and exit. Thus these are deterministic point-source
attachments, not arbitrary densities assigned to separate tips. Formula (4)
is the source created by commuting a spatial partition with the wave operator;
its use is an exact retarded Duhamel attachment: if a local homogeneous
exterior wave v is cut off spatially, then
(partial_s^2+P)(chi v)=[P,chi]v on that source-free chart. The retarded
response to this specified force is S*[P,chi]v. Partitioning its gate
support gives (4), and transposition at the last gate gives C_+ as above.
Thus (7) below is exactly this chosen twice-attached term. No assertion
that it alone equals the entire central Green kernel is part of the theorem.

Choose psi in C_c^infinity((c_-/4,4c_+)), equal to one on
[c_-/2,2c_+]. After increasing the lower R threshold, the front s=|I(q)-Q|
is in that plateau. Different fixed profiles on the two legs are permitted.
For the annular gates specified above take, explicitly,
T_1=4(1+b_+) and T_2=T_1+1. The two-node front times between such gates
are at most b_++2b_-/10, and are therefore inside this interval. A larger
fixed T_1 (and T_2=T_1+1) is also permitted. Choose

    rho in C_c^infinity((d_0/4,T_2)),
    rho=1 on [d_0/2,T_1].                                 (6)

If larger gates are chosen, increase T_1 once to cover their two-node front
times, before R varies. Finite propagation and spatial separation imply that
A_+ S(t) A_-=0 for 0<=t<d_0; hence the lower cutoff in (6) removes no arrival.

Define, as a compactly supported retarded time distribution,

 B_R(v,x,z) = integral_(s+t+u=v; s,t,u>=0)
       psi(s/kappa) psi(u/kappa) rho(t)
       integral f_+(s,q,x) [A_+ S(t) A_-](q,q')
                      f_-(u,q',z) dq dq' ds dt.            (7)

The q integrals are bilinear kernel pairings, without complex conjugation.
This convention agrees with the symmetric scalar Green-kernel convention;
the estimates below also apply with any of the fixed Duhamel signs.
One may first regularize the exterior time distributions and then pass to
their distributional limit. Their frequency transforms, proved smooth on
the gates below, give the same definition.

For a literal total-time cutoff choose Theta in C_c^infinity((0,infinity))
equal to one on [c_-/4,8c_++T_2+1]. Define

    K_R(lambda,x,z)=integral exp(i kappa v)
                            Theta(v/kappa) B_R(v,x,z) dv. (8)

The Theta factor is one on the support of (7) for kappa>=1. In physical time
the exterior cutoffs are psi(time/R), the local cutoff is rho(time/sqrt(R)),
and the total cutoff is Theta(time/R). Formulas (7)-(8), not a product of
principal diffraction coefficients, are the transition object of the theorem.

Every propagation in the exact local sine kernel between the gates with
0<t<=T_1 is retained: geometric, strictly diffractive, mixed, and repeated
visits to the short edge, on either available face. Those with T_1<t<T_2
have the explicit weight rho(t); those later than T_2 are not included.
There is no first-visit projection and no truncation of either FHH half-axis
variable. Paths outside this local window, passages through other macroscopic
nodes, and reentry after a long exterior excursion remain for the whole-graph
construction. The exterior cutoffs retain their complete free sine tails up
to their stated times; their omitted tails are estimated below, not set to zero.

## 2. The theorem

For the definitions above, fix any finite orders of physical target and source
coordinate derivatives, any finite source-normal derivative order with a
fixed smooth normal extension near a fixed central source curve, and at most
one derivative in a physical real
control. Constants and all construction orders may depend on these choices.
Then, uniformly on the fixed real control box and the fixed central balls,

    |partial_lambda^mu partial_x^alpha partial_z^beta K_R|
          <= C_(alpha,beta,mu) kappa^-1 = C R^-1/2,
    |mu|<=1.                                               (9)

The same assertion holds for the specified source-normal derivatives. No
positive angular distance from any geometric frontier is needed.

Here are the explicit operator and remainder estimates. Put

    M_kappa=integral_0^infinity rho(t) exp(i kappa t) S(t) dt,
    T_kappa=A_+ M_kappa A_-.

For every fixed s in R and r>=0,

    ||T_kappa||_(D_s -> D_(s+r)) <= C_(s,r) kappa^(r-1).    (10)

Let zeta in C_c^infinity((1/3,3)) equal one on [1/2,2], and put

    Pi_kappa=zeta(sqrt(P)/kappa),
    T_kappa^band=A_+ M_kappa Pi_kappa A_-,
    E_kappa=A_+ M_kappa(1-Pi_kappa) A_-.                    (11)

This is an exact decomposition, T_kappa=T_kappa^band+E_kappa.
The band term is still the complete exact transition on that spectral band,
not a geometric-optics approximation. For every fixed A>0 and J>=0,

    ||E_kappa||_(D_-J -> D_(J+2)) <= C_(A,J) kappa^-A.      (12)

More generally any fixed pair of domain orders is allowed in (12). Its
regularity belongs to this spectral off-band remainder of a smooth compact-
time transform, not to a full outgoing resolvent. In the material cluster
coordinates P, rho, A_+, A_-, and Pi_kappa are independent of lambda, so their
first material derivatives vanish. All physical derivatives in (9) act on
the exact legs and on their complete phases/coordinate maps.

These estimates suffice for a fixed finite composition with first-order gate
commutators. If T_1,...,T_N are such fixed-window blocks and C_1,...,C_(N-1)
are fixed compactly supported first-order interface operators in smooth gates
(with the necessary fixed chart identifications), then

    ||T_N C_(N-1) T_(N-1) ... C_1 T_1||_(D_s -> D_(s+r))
                    <= C kappa^(r-1).                    (13)

The power domains are those of the respective models; chart identifications
are confined to smooth gates. A remainder term in which at least one factor
T_i is replaced by E_i satisfies O(kappa^-A) between any preselected fixed
domain orders, after choosing that remainder's reserve sufficiently large.
The number N is fixed before R; constants are not asserted uniform in N.
For interfaces of orders d_i>=0 the explicit replacement for (13) is
kappa^(r+sum d_i-N). This permits honest bookkeeping if additional operators
are inserted. In particular (13) does not assert that the entire graph has
already been expressed as a fixed finite sum of these terms.

Replacing either time-truncated exterior leg in (7) by its complete outgoing
Euclidean Green leg changes (9) by O(kappa^-A) for every fixed A. The exterior
tail errors also map any fixed negative-order Sobolev space on a compact
physical central ball into any fixed D_s on its gate with O(kappa^-A) norm;
the transpose version holds for extraction. This is a separate quantified
smooth remainder, not an appeal to a uniform symbol with an unspecified
shrinking-separation constant.

Finally, if the actual scaled M graph agrees with the model in the entire
T_2-neighborhood of the two gate supports, its exact sine propagator gives
the same T_kappa. For the assigned geometry this holds for sufficiently large
R: other macro-nodes are a distance at least c kappa in cluster coordinates.
This is equality of the complete finite-window block. No assertion of equality
of the full resolvents, or of the separately nonlocal spectral projectors, is
made.

## 3. Proof: the scalar multiplier and the actual domains

Use sigma>=0 for the spectral variable, distinct from the real control
vector lambda. Define

    m_kappa(sigma)=integral rho(t)e^(i kappa t)
                                   sin(t sigma)/sigma dt,
    h(eta)=integral rho(t)e^(i eta t)dt.

At sigma=0 use the continuous limit. Then

    m_kappa(sigma)=[h(kappa+sigma)-h(kappa-sigma)]/(2i sigma).
                                                               (14)

Every derivative of h has arbitrarily fast decay. Indeed, integration by
parts L times has no endpoint terms because rho is smooth and compactly
supported in (0,infinity), and gives

    |h^(j)(eta)|<=C_(L,j)(1+|eta|)^(-L).                    (15)

If sigma<=kappa/2, the mean-value formula in (14) bounds m by
C_L kappa^-L, uniformly down to zero. If kappa/2<=sigma<=2kappa,
the integral bound for h gives |m|<=C/kappa. If sigma>=2kappa,
(14)-(15) give |m|<=C_L sigma^(-L-1). Thus

    sup_(sigma>=0) (1+sigma^2)^(r/2)|m_kappa(sigma)|
                  <= C_r kappa^(r-1), r>=0.              (16)

Outside the plateau of zeta(sigma/kappa), the first or third of these
estimates applies. By choosing L>A+max(r,0)+3, for example, one obtains

    sup (1+sigma^2)^(r/2)
           |(1-zeta(sigma/kappa))m_kappa(sigma)|
                  <= C_(A,r) kappa^-A.                   (17)

For negative r replace the weight by its upper bound 1 and increase L if
necessary. Spectral functional calculus now proves (16)-(17) between D_s
and D_(s+r). The operator M_kappa is a convergent bounded-operator integral
on H because ||S(t)||<=t on its bounded time support. Its identification
with m_kappa(sqrt(P)) therefore involves no limiting absorption assertion.

We justify the microlocalizer domain bounds used to sandwich this estimate.
The kernel of (1) is bounded by

    C_L kappa^2(1+kappa|q-q'|)^(-L)

in every fixed smooth chart, by integrating in xi. Its absolute row and
column integrals are uniformly bounded for L>2. The elementary Schur
inequality gives a uniform L2 bound. Commuting coordinate derivatives
through (1) replaces a or eta by their derivatives, with the same bounds.
Integer H^s bounds follow by induction, negative orders by transposition,
and intermediate orders by interpolation. The output and input localizers
are compactly supported away from conic points. In such charts the D_s
norms and localized ordinary H^s norms compare uniformly for each fixed s:
for nonnegative even orders use the graph norm of (1+P)^j and interior
elliptic estimates with nested smooth cutoffs; duality and interpolation
give the other indices. P is fixed, so these local constants do not depend
on R. This proves uniform A_kappa:D_s->D_s for every fixed s needed.
Equations (10)-(12) follow. The same argument proves that every compact
smooth gate operator of order d maps D_s to D_(s-d).

For (13), give the first N-1 propagator factors one order of output reserve
each, consumed by the following first-order interface. Each such propagator
has norm O(kappa^(1-1))=O(1); give the last factor gain r, with norm
O(kappa^(r-1)). This also proves the formula for general d_i by allocating
d_i orders before the corresponding insertion. A factor E has arbitrary
fixed domain gain and decay by (17). Allocate to it enough gain for all
later losses and increase its decay reserve beyond all polynomial factors
from the remaining finite product. This proves the asserted smoothing
remainder statement, including the explicit D_-J -> D_(J+2) case.

Notice the distinction: even the exact band term has a D_s->D_(s+r) bound
with a GROWING factor kappa^(r-1) when r>1. This is not a weak-Huygens gain
uniform at high frequency and is not being used as one.

## 4. Proof: the complete exterior legs and all physical derivatives

Set r=|y-Q|, v=r/kappa. On the gates v lies in a fixed positive compact
interval by (2). The time-truncated free leg is exactly

    g_kappa(y,Q)=integral psi(s/kappa)e^(i kappa s)S_0(s,y,Q)ds
      =(2pi)^-1 integral_v^infinity
                  e^(i kappa^2 u) psi(u)(u^2-v^2)^(-1/2)du. (18)

Set w=u-v. The integral becomes

    e^(i kappa r)(2pi)^-1 integral_0^infinity
       e^(i kappa^2 w) w^(-1/2)(2v+w)^(-1/2)psi(v+w)dw.    (19)

For v in its compact interval the last smooth factor and all its v
derivatives are uniformly bounded and compactly supported in w. Its value
at w=0 is smooth because psi=1 there. Splitting at w=kappa^-2 and
integrating by parts on the remaining interval bounds (19)'s integral by
C/kappa. The same proof applies after any fixed number of v derivatives:
differentiate the smooth factor, not the extracted exponential. A cutoff
at w=kappa^-2 has derivative contributions of the same size, while the
integral of |partial_w(w^-1/2 a)| from kappa^-2 to a fixed upper endpoint
is O(kappa). The factor (kappa^2)^-1 from integration by parts gives
O(kappa^-1). This supplies the required bound without replacing the field
by its leading Fresnel coefficient.

Consequently

    g_kappa(y,Q)=e^(i kappa r) a_kappa(v),
    |partial_v^j a_kappa(v)|<=C_j/kappa.                   (20)

On the fixed gates, r is of order kappa. Its j-th spatial derivatives
are O(kappa^(1-j)) for j>=1. Equations (3) imply that differentiating
kappa r once in a physical central variable or once in a control produces
a bounded factor. Higher fixed central derivatives remain bounded; a mixed
first control derivative obeys the same bound. Differentiation of v adds
no loss. For every fixed gate derivative order h and every fixed physical
derivative collection D of this kind, (20) therefore gives

    |partial_q^h D g_kappa|<=C_(h,D) kappa^(h-1).          (21)

The domain of the integration is not frozen when differentiating: (19)
has already incorporated its moving lower endpoint. In particular the
front's movement and the full phase are included.

Apply the actual first-order commutators (4), with their fixed smooth
coefficients and the finite sheet/reflection sums. The transformed leg
sources

    H_-(q,z)=integral psi(s/kappa)e^(i kappa s)f_-(s,q,z)ds,
    H_+(q,x)=integral psi(s/kappa)e^(i kappa s)f_+(s,q,x)ds

satisfy, for every selected physical derivative collection D,

    ||D H_-||_2+||D H_+||_2 <= C_D,                       (22)
    ||D H_-||_(D_j)+||D H_+||_(D_j)<=C_(D,j)kappa^j,
                                                       j>=0. (23)

Here every function is compactly supported in smooth gates. If the leg
is lifted oddly to the double, the normalization changes only a fixed
factor, and the even microlocalizers preserve the subspace. Separate
sector copies remain separate terms in these finite sums.

For completeness, the omitted exterior free tail is also quantitative.
The Abel transform of the complete free sine kernel is the outgoing
Euclidean resolvent kernel Phi_kappa(y,Q)=(i/4)H_0^(1)(kappa|y-Q|).
This identity can be taken directly from the free wave equation: its Abel
time transform solves (-Delta-(kappa+i epsilon)^2)G=delta with exponential
outgoing decay, and the radial outgoing solution has the displayed
normalization. Subtract (18) from that integral. Since 1-psi(u) vanishes
on a fixed neighborhood of u=v, the difference has no endpoint singularity.
Its amplitude is smooth, and at infinity its j-th u derivative is
O(u^-1-j), with the same control after every fixed v derivative.
One integration by parts makes the tail absolutely integrable; L further
integrations give O((kappa^2)^(-L)) uniformly with every fixed v derivative.
Abel regularization justifies the integrations before its removal; the
boundary at infinity vanishes. Gate derivatives and physical derivatives
introduce at most finitely many polynomial factors, absorbed by increasing L.
Thus

    ||D(Phi_kappa-g_kappa)||_(C^h(gate))<=C_(A,D,h)kappa^-A (24)

for every preselected A,D,h. Applying (4) preserves (24) after increasing h.

The source-ball operator statement follows as well. On a fixed compact
physical central ball all mixed source and gate derivatives of its kernel
obey (24). A finite coordinate partition and the definition of negative
Sobolev norm bound pairing with an H^-J source by the H^J norm of that
kernel in the source variable. Integration of the gate derivatives yields
the desired H^s, hence D_s, gate bound. Transposition proves the extraction
statement. This identifies the spaces and pays arbitrary fixed derivative
orders; no estimate on a conic point evaluation is being invoked.

## 5. Proof: the exact point-kernel bound and its physical meaning

The Fourier transform of the retarded convolution (7) is its product.
All cutoff time supports are compact and the resulting transformed gate
functions are smooth; distributional convolution therefore gives exactly

    K_R(lambda,x,z)=integral H_+(q,x)
                         [T_kappa H_-(.,z)](q)dq.         (25)

One can verify the distributional statement without multiplying spatial
wave-front distributions directly. For fixed R, replace the transform
frequency kappa temporarily by a real omega. The proof of (19)-(21), with
bounded frequencies handled directly, gives polynomial growth in |omega|
of every fixed gate Sobolev norm. The spectral argument of Section 3 gives
the corresponding polynomial bound for the middle transform. Regularize
each time-cutoff exterior leg by a compact smooth time mollifier. Its
Fourier multiplier is uniformly bounded and tends to one. The product
pairing then converges against every Schwartz frequency test function by
these polynomial bounds, independently of the mollifier. This defines the
retarded convolution (7) and proves (25). Its support is contained in the
sum of the three compact time supports.

The total cutoff in (8) is one on that support and contributes no derivative.
For the bilinear pairing, Cauchy-Schwarz is applied with conjugate(H_+)
as the Hilbert-space test vector. Equations (10) at r=s=0 and (22) imply

    |K_R|<=||H_+||_2 ||T_kappa||_(2->2) ||H_-||_2
                  <=C/kappa.

Every physical target derivative acts on H_+, and every physical source
derivative on H_-. The first control derivative is the sum of these two
terms. In the translated cluster coordinates the exact P and T_kappa do
not vary. This is an explicit derivative computation, not a deduction of
parameter differentiability from uniform boundedness. Equations (21)-(22)
prove (9) with all the stated mixed derivatives. Source-normal derivatives
on a fixed smooth curve are finite combinations of source-coordinate
derivatives with bounded geometric coefficients. Tangential differentiation
also differentiates those coefficients, which are retained. Increasing the
fixed coordinate order supplies every requested source-normal collection.

In two dimensions a scalar Green kernel has dilation factor one under
x=Y+kappa q: both the differential operator and its delta source acquire
kappa^-2. The same accounting holds for (25). Each physical gate commutator
is kappa^-2 times its cluster-coordinate expression; each of the two gate
area integrals supplies kappa^2. The three scalar frequency kernels have
dilation factor one. The two commutator factors and the two volume factors
therefore cancel. Thus the estimate in (25) is the physical central scalar
kernel estimate O(kappa^-1)=O(R^-1/2), with no missing volume factor.

There is a useful check in physical L2 units. A point-source exterior wave
is O(kappa^-1) on a gate of physical area O(kappa^2). Its physical first
gate commutator is O(kappa^-2) pointwise and O(kappa^-1) in L2. The physical
finite-window resolvent transform has norm O(kappa), because its time
window has length O(kappa) at fixed frequency 1. Pairing the two physical
gate sources consequently gives kappa^-1*kappa*kappa^-1=kappa^-1.

Splitting (25) by (11) gives the claimed smooth remainder. Inserting (24)
on either exterior leg and using (10) gives arbitrary polynomial decay,
even after all fixed physical derivatives. Fixed finite first-order-interface
compositions are handled by (13), so these remainders remain negligible
after any preselected finite composition. No asymptotic amplitude depending
on a shrinking cone separation has entered the proof.

## 6. Exact local comparison, retained paths, and the first unpaid arrow

For this Friedrichs wave equation finite propagation follows directly in
the form space. A bounded Lipschitz spatial weight preserves H_0^1(Omega).
For a nonnegative moving weight phi with phi_t+|grad phi|<=0, the weak
local energy identity and 2|u_t||grad u|<=|u_t|^2+|grad u|^2 show that
integral phi (|u_t|^2+|grad u|^2)/2 is nonincreasing in a source-free region.
Approximate distance cutoffs and form-domain data to obtain the inequality
for the Friedrichs solution. There is no extra vertex flux: the identity
uses the defining closed Dirichlet form, not integration over an artificial
conic boundary. Vanishing initial data in a causal neighborhood imply
vanishing energy there, and integration of u_t with the zero initial
displacement gives u=0. The same proof applies on the intrinsic double.
Local uniqueness follows from this zero-data estimate. Hence two such
domains/metrics that coincide on the entire
T_2 causal neighborhood of both compact gate supports have identical sine
kernels there for 0<=t<=T_2. Compact input and output spatial supports of
(1) preserve this assertion even though microlocalization is not pointwise.

In the assigned M graph the rays are actually finite but extend at least
c kappa in cluster coordinates before the next macro-node. At each fixed
T_2 the local comparison therefore holds uniformly for all sufficiently
large R and for the complete control box. The actual nodes A and B have
their prescribed fixed separation b in these coordinates. The comparison
holds also in a neighborhood of the control box, so differentiating its
identity introduces no unproved global inverse derivative. All the local
operator dependence was removed by the common translation, and the physical
endpoint/source dependence is the one already computed in (21).

This proof is deliberately a bound for the exact whole transition in a
fixed LOCAL time window. It retains its four fronts even at their mutual
intersection and includes all local repetitions that fit in that window.
It does not declare a bare full resolvent infinitely smoothing, does not
use the false no-three-cone hypothesis for the actual right-angle connectors,
and does not estimate arbitrary strictly diffractive chains by geometric
escape. The local model's spectral measure is not required to be known.

The first unpaid WHOLE-GRAPH arrow is still a uniform weak-smoothing/late
construction at physical times of order R and beyond, including the actual
right-angle geometric chains, both free Euclidean tails, and their material
derivatives. In the notation K=R of the macroscopic scale, one still needs
errors such as

    E_R:D_-J,c -> D_(J+2),c, ||E_R||<=C_(A,J)K^-A,
    E'_R,j:D_-J,c -> D_(J+2),c, ||E'_R,j||<=C_(A,J)R^-1 K^-A,

before the full Neumann inverse and the same-order resolvent remainder
chains can be used. Equations (11)-(12) are LOCAL off-band remainders and
are not those late-time errors. Distinguishing them is essential.

The energy argument itself shows where a direct long-window extension fails.
Let rho_0>=0 be nonzero, smooth and supported in (1,2), and replace rho(t)
by rho_0(t/T). At spectral parameter sigma=kappa, formula (14) gives

    m_(kappa,T)(kappa)
       = [T h_0(2kappa T)-T h_0(0)]/(2i kappa),
    |m_(kappa,T)(kappa)|
       = (T/(2kappa)) integral rho_0 + o(T/kappa).         (26)

For T comparable to kappa this is order one. On a Euclidean model whose
spectrum contains every positive frequency, L2-normalized functions with
Fourier support in arbitrarily thin annuli about |xi|=kappa attain this
spectral multiplier norm to arbitrary accuracy. These test functions are
not asserted to be supported in the fixed spatial gates.
Thus no O(kappa^-1) GLOBAL L2 bound for that growing time transform follows
from nonnegative self-adjointness alone. This is a countercheck on the
proposed proof extension, not a nondecaying central-return example for the
assigned graph: spatial propagation and actual source pairing may improve
the complete graph, but those additional estimates are still owed.

Returning to a preassigned physical k>0,d uses y=k O^T x with Oe1=d.
All lengths and controls are rescaled by their fixed k factors; the proof
at frequency one applies, and every selected physical derivative acquires
only a fixed factor. Neither k nor d is chosen after the geometry.

This completes the author proof of the stated local finite-window theorem.
It does not prove original-plane illumination, the whole W_a/Y feedback,
positive thickness, central connected ports, or a final pair of different
smooth obstacles with equal complete complex far field.

## 7. Reference and scope ledger

- Native fact 7408e92180c4a7e1 was read with its complete accepted proof.
  Its two-arm geometric hypotheses are not used as a premise for this model.
  Its repaired distinction between smoothing error and same-order full
  resolvent is retained. There are no fact-graph predecessors for the present
  author proof, whose multiplier and attachment estimates were proved here.
- Dean Baskin and Jared Wunsch, *Resolvent estimates and local decay of waves
  on conic manifolds*, arXiv:1209.4883v2, 2012, Definition 1/Remark 1,
  Assumptions 1-3, Lemma 5 and Sections 5-6. This paper's weak-Huygens result
  requires geometric escape, absence of three-cone geometric chains, and
  transverse cone flowouts. The actual M graph violates the second condition.
  No BW smoothing theorem is invoked to prove (9)-(13).
- G. Austin Ford and Jared Wunsch, *The diffractive wave trace on manifolds
  with conic singularities*, arXiv:1411.6913v3, 2016, Theorem 3.5 and Lemma
  6.1. Their point-kernel representation is for strict diffraction, with
  a smooth link scattering kernel away from the geometric relation. That
  exclusion is not imposed here; neither their trace order nor their strict
  coefficient is substituted for the transition.
- G. Austin Ford, Andrew Hassell and Luc Hillairet, *Wave propagation on
  Euclidean surfaces with conical singularities. I: Geometric diffraction*,
  arXiv:1505.01043v1, 2015, Theorems 0.3/0.4/0.7 and Section 4, Proposition
  4.1. The local one-cone kernel uses a nonnegative moving-cone variable;
  two geometric diffractions yield four intersecting Lagrangians with joint
  length phase |q2-p2(s2)|+|p2(s2)-p1(s1)|+|p1(s1)-q1|. Both nonnegative
  variables and all fronts are part of that representation. The theorem is
  local at fixed geometry. The present proof estimates the full propagator
  by energy and does not require a uniform long-leg symbol extension of it.

Exact arXiv versions were checked on 2026-10-22. They remain the latest
versions shown. Matlas returned the relevant FHH Theorem 3.1; unrelated
search hits were not imported. PDFs and text are saved in this worker's
downloads directory. No mathematical computation was used.
