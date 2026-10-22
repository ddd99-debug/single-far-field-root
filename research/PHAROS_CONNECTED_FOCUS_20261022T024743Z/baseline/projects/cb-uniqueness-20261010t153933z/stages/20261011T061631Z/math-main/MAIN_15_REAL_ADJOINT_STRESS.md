# MAIN15 — both real transpose equations give a stress balance, not positive energy

2026-10-11T10:19UTC. Main derivation, UNVERIFIED advice. Same stage,
original14:21:05.888300UTC stop. No new measurement, submission or fact.

## Object and overlap check

Use exactly the original strictly nested matching pair and notation of
accepted ccec61f8b1a236b2. In particular U is its actual unit-plane total
field, q and r the complete inner/outer normal derivatives, G the actual
inner-exterior outgoing Dirichlet Green kernel, and

 Z=Z_lambda=int_(Gamma+)G(.,x) conjugate(lambda(x))dS_x.

For this note lambda is complex L2 on the outer wall. Suppose BOTH

 Re(q partial_nu- Z)=0 on Gamma-,
 Re(r conjugate(lambda))=0 on Gamma+.

These are precisely B*lambda=0. No division by r is used. The stronger
arbitrary-distribution extension needs its own product/trace check and is
not silently asserted here. Fact_search before derivation returned ccec,
2abf,4438 and f240 scopes, no established stress/torque statement.

## A global distributional balance from the two original walls

In G_- define the symmetric COMPLEX bilinear tensor

 T_ij=(partial_i U)(partial_j Z)+(partial_j U)(partial_i Z)
       -delta_ij(grad U dot grad Z-k^2 U Z).

There is no complex conjugate in this definition. Product differentiation
gives, distributionally across the outer source wall,

 sum_j partial_j T_ij
   =(partial_i U)(Delta+k^2)Z+(partial_i Z)(Delta+k^2)U
   =-(partial_i U) conjugate(lambda) delta_Gamma+
   =-nu+_i r conjugate(lambda) delta_Gamma+.

U is smooth in a full neighborhood of Gamma+; the single-layer field for
L2 lambda is locally H1 and smooth near Gamma-. These products are locally
integrable and the source pairing has the indicated smooth multiplier.
The outer transpose condition therefore says div Re T=0 in G_-.

On Gamma- both U and Z vanish. Their tangential gradients vanish, and with
s=partial_nu- Z one gets T nu-=q s nu-. The inner transpose condition
makes its real part zero. Hence extending Re T by zero into D_- gives a
globally divergence-free, locally integrable real tensor. This retains
the actual outer source; it is its REAL force density that vanishes,
not lambda or the complex force density itself.

For every compactly supported smooth real ambient vector field b,

             int_(G_-) Re T : D b=0.

Rigid translations and rotations give the corresponding enclosing-surface
force and torque balances. They introduce no positive quantity. In three
dimensions tr T=-grad U dot grad Z+3k^2 UZ. Also
div(U grad Z)=grad U dot grad Z-k^2 UZ, since the source multiplier
U|Gamma+ is zero. Thus even the dilation identity has a complex bilinear
volume term 2k^2 UZ; taking its real part gives no sign. This is why an
ordinary positive-energy conclusion cannot be read from these balances.

## A precise extra far-field jet consequence of general rotations

Let K be ANY real skew matrix, b(x)=Kx and L_K=b dot grad. It need not
fix d. Let U_D[f] mean the mathematical total response in the SAME inner
exterior to an entire Helmholtz incident f, retaining its zero complete
wall trace and outgoing scattered part. Such test responses are not extra
observed data. The actual real shape derivative for h=b dot nu- is

               v_h=-L_K U+U_D[L_K p].

Indeed rotations commute with Helmholtz, the two incident terms cancel,
and its full inner trace is -h q. Uniqueness of the outgoing Dirichlet
problem identifies it with the accepted v_h. On Gamma+,

               v_h=-g r+U_D[L_K p],   g=b dot nu+.

Since lambda annihilates B(h,g), it follows that

               Re int_Gamma+ conjugate(lambda) U_D[L_K p]=0.

The exact Green far-field reciprocity is

 F_Z(omega)=int_Gamma+ conjugate(lambda(x)) U_D[exp(-ik omega dot x)](x)dS_x.

For v perpendicular to d choose K with Kd=v. At omega=-d the incident
directional derivative is -ik(v dot x)p=L_K p. Differentiation on the
compact boundary and the fixed outgoing solution map yields

        F_Z(-d)=0,    Re D_v F_Z(-d)=0 for every v perpendicular to d.

The first equality is already in ccec for EVERY lambda; the real first
angular derivatives use the FULL adjoint equations. The imaginary first
derivatives are not set to zero. No angular derivative of measured data
has been supplied: this is a necessary identity for the mathematical
probe constructed from lambda and the known hypothetical geometry.

## What this does not do

An analytic far field may have one zero and vanishing real first derivatives
there while having positive L2 norm. These finite jet conditions therefore
do not contradict the candidate proper-support strict radiation theorem.
Higher commuting derivatives would have new complete-wall traces involving
tangential derivatives of q and of the response; the two original adjoint
equations do not erase those new terms. This is the same unpaid response
transfer issue in another form, not a license to force every far-field jet
to vanish. A matching tangent-space statement still does not exclude an
isolated original pair. N, X, CB and SC remain OPEN.

The useful endpoint is a checkable GLOBAL identity using BOTH original
transpose conditions, including non-axial rotations. It should be compared
with max9's own derivation after its natural report. It is not added to the
already frozen N8 submission and is not a separate routine fact request.
