# Proof of the real boundary-control proposition

Author: max. Status: UNVERIFIED AUTHOR PROOF. This is the proof accompanying
STATEMENT.md in this directory. Every conclusion is at candidate status.
No step is used as a newly accepted fact elsewhere in this round.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument to avoid assuming a general
shape theorem or inverting a resonant interior problem. The construction
is the same fixed outgoing framework whose full version was actually
read in C054, P.md, Section 1 and Appendix F. That historical manuscript
is a method source, not a current fact ID or an unproved dependency here.
The accepted fact 2abf707933a28273 independently preserves these same
complete exterior solution maps and the real-frequency zero modes; none
of its coercivity exceptions is removed in this proof.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube. The usual trace bound supplies
the upper bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The compact-perturbation Fredholm alternative now makes a invertible.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate
wall, using tangential difference quotients in flattened charts and the
equation to recover the second normal derivative, followed by iteration.
The same estimates give all fixed higher norms away from the source.

Here is the shape derivative actually required. Extend a real smooth h
to a smooth compactly supported vector field V_0 with V_0=h nu on the
wall, and with V_0=0 near S_R. For small real t, T_t=Id+t V_0 is a
diffeomorphism. Its pullback of the total field on T_t(D) has zero inner
trace and the same exterior forcing on S_R. The pulled-back coefficients
are

    A_t=det(DT_t)(DT_t)^(-1)(DT_t)^(-T),   n_t=det(DT_t).

They depend differentiably in t in the bounded form norm. The same
outgoing operator T occurs on S_R. The inverse exists for small t by a
Neumann series about the fixed inverse, and differentiating that inverse
gives a derivative in H^1(X). The differentiated equation and the fixed
smooth boundary estimates improve this to each fixed local smooth norm.
If dot u is the material derivative, the Eulerian derivative is

    v=dot u-V_0 dot grad U.

On compact fluid sets it satisfies Lv=0, by differentiating the fixed
physical equation. Outside the support of V_0 it is outgoing because
the incident p is fixed and the exact outer radiation condition was
differentiated. Its boundary trace is -h q: dot u has zero trace and
the tangential gradient of U on its zero wall is zero. Outgoing
uniqueness therefore identifies it with v_h in the statement. This
establishes the derivative for each needed real smooth direction; it
does not assume or construct a same-data deformation.

The hypothetical far-field equality has its usual precise consequence:
U_--U_+ is outgoing with zero complete far field on the connected G_+.
The spherical expansion and continuation just used make it zero there.
Since Gamma_+ is a positive distance inside G_-, its zero trace and
normal derivative are therefore those of the same smooth U on both
sides of Gamma_+. This proves the initial identification of r with
the actual outer-obstacle derivative, rather than an unrelated trace.

## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact Sobolev embedding proves the asserted compactness.

Likewise, for the real pairing of B(h,g) with lambda,

    Re integral B(h,g) conjugate(lambda)
      =-integral_(Gamma_-) h Re(q partial_(nu_-)Z_lambda)
          +integral_(Gamma_+) g Re(r conjugate(lambda)),

which proves (3). In particular the complex conjugation belongs on the
density in Z_lambda; replacing G by an unrecorded incoming inverse would
change this displayed convention.

An element is orthogonal to a Hilbert-space range exactly when its
adjoint is zero. Taking orthogonal complements a second time gives the
closure of that range. For the smooth spaces, a real continuous linear
functional on complex-valued smooth functions is uniquely represented
as Re<conjugate(lambda),w> with a complex distribution lambda. Applying
the same calculation gives the distributional transpose. Hahn-Banach
separation of a point from a closed linear subspace gives the smooth
closure characterization. This says nothing about membership in a
nonclosed exact range.

On any patch r!=0, Re(r conjugate(lambda))=0 is equivalent locally to
lambda=i r f with f real, for functions or distributions. If this
representation holds globally with f in the stated scalar domain,
substitution gives Z_lambda=-i W_f and
-Re(-i q partial_nu W_f)=-Im(q partial_nu W_f). Thus B*(i r f)=(A*f,0).
This is not a reduction of the general B* kernel by local division:
f obtained from an L2 lambda may fail to be L2 near a zero of r, and
distributional pieces at such zeros remain in the full adjoint (3).
For example, a point distribution at r=0 automatically annihilates
multiplication by r in (3), but its first component still imposes the
point-control phase condition. In contrast A h at that point vanishes
for every h. The full operator has therefore kept a constraint that the
scalar projection alone loses.

## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. Elliptic
regularity and the analyticity argument above make the extension
analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
wordplay: for smooth scalar functions of one coordinate, r(t)=t^2 and
v(t)=t satisfy Im(conjugate(r)v)=0 and v=0 wherever r=0, while -v/r=-1/t
does not extend smoothly. This is solely a test of the division
inference, not a proposed Helmholtz trace or physical counterpair.

Continuity of B between the smooth Frechet spaces makes ker B a closed
graph in the product. A projection of a closed graph need not be closed;
we do not infer that it is. The full real domain includes every h,
regardless of the zeros of q, and only the displayed matching criterion
restricts which h admits an outer velocity.

There is a useful precise special case at critical zeros. If r has real
rank two at a zero, (x,y)=(Re r,Im r) are smooth coordinates on the wall.
Write v_h=a+ib. The phase constraint is xb-ya=0. Setting x=0 shows
a(0,y)=0, including at y=0 by continuity. The integral form of the
one-variable Hadamard lemma gives a=x A with real smooth
A(x,y)=integral_0^1 partial_x a(tx,y)dt. The constraint then gives
b=y A first for x!=0 and then everywhere by continuity. Hence
v_h=(x+iy)A=r A, proving smooth real division. If every zero is
transverse these local quotients and the quotient on r!=0 agree on
overlaps and yield the global g=-A. This proves the explicitly
conditional refinement; it does not bypass any degenerate zero.

## 4. Complete-wall Green identities and common translations

Let V equal conjugate(U) on Omega and zero outside closure(D_+), as a
function on G_-. Since U has zero outer trace, this extension is H^1
locally and its only interior source in G_- is

    L V=-conjugate(r) delta_(Gamma_+).

Its complete inner Dirichlet trace is zero, and it is outgoing because
it vanishes near infinity. The Green potential W_1 has exactly the same
source and boundary trace, so uniqueness gives W_1=V. Its inner normal
derivative is conjugate(q). This proves A*1=0, including at all zeros.

Equation (3) with lambda=i r also gives B*(i r)=0. This is a nonzero
annihilator because r cannot vanish identically.

Independently, Green's identity between v_h and conjugate(U) on the
whole shell, with shell normals nu_+ and -nu_-, gives

    0=integral_(Gamma_+) v_h conjugate(r)
                    -integral_(Gamma_-) v_h conjugate(q).

Using the complete inner trace gives (5). Inserting v_h=-g r on the
complete outer wall gives (6). No sign was assigned to h or g and no
resonant eigenfield was projected away.

There is an optical-theorem calibration of this forced mode. Write F
for the common physical far field and F_v for that of any smooth outgoing
v with outer trace f_0. Green's identity on the complete outer exterior,
first with the plane conjugate(p) and then with the incoming field
conjugate(s_+), gives

    integral_(Gamma_+) f_0 conjugate(r)
        =F_v(d)-i k/(8pi^2) integral_(S^2) F_v conjugate(F).  (17)

To check the constant, the outgoing/incoming spherical Wronskian is
-2ik times the product of their leading coefficients, each normalized
by 4pi. The plane term is F_v(d), by the exterior Green representation
v=D f_0-S partial_nu v. For a shape derivative the left side is real,
so (17) is precisely the first variation of
Im F(d)=k||F||^2/(16pi^2). Thus the physical annihilator is an expected
source/flux constraint, not a newly obtained positivity contradiction.

For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.
Therefore, as R tends to infinity,

    Im(v_(h_1)(-Rd) conjugate(v_(h_2)(-Rd)))
       =Im(F_(v_(h_1))(-d) conjugate(F_(v_(h_2))(-d)))
                                     /(16pi^2 R^2)+O(R^-3).

The leading constant is nonzero. Each v_h is analytic in G_-, and so
J is a nonzero real analytic function there. Its nonzero set is open
and dense, proving the rank-two assertion. This proof propagates in
the target fluid variable after fixing two real controls; it does not
assert rank two on every prescribed surface in that fluid.

There is also no rank-zero target point. Otherwise q(y)P(x,y)=0 for
all y in Sigma by testing against real smooth h. Since q!=0 on a
nonempty smaller patch, both the zero trace of G(x,.) and its normal
derivative vanish there. The Cauchy argument makes G(x,.) zero in
G_- minus {x}. This punctured domain is connected: paths avoiding one
point are obtained by a small-ball detour in three dimensions. Zero
throughout contradicts the nonzero fundamental singularity at x.
This proves rank at least one, even for controls in Sigma.

For the full control space, at a regular outer point translations
supply v_b(x)=-r(x)(b dot nu_+(x)), so its real span includes R r(x).
Consequently rank one there is exactly the phase-locking line stated.
At r=0, rank at least one still provides a control with v_h(x)!=0;
this prevents a matching g at that point, although the scalar A has
no pointwise information there. Neither diagnostic excludes the fixed
pair itself: it concerns a changed obstacle.

## 6. Radiation, unweighted cancellations, and the full shell sector

The potential W_f is continuous across Gamma_+, zero on Gamma_-, and
solves L W_f=-sigma delta_(Gamma_+) for sigma=f conjugate(r). Thus its
normal jump, exterior minus shell with nu_+, is -sigma. For smooth f,
integrate Green's energy identity on G_- truncated by S_R, retaining
the surface source. Since the inner trace is zero, its imaginary part is

    Im integral_(S_R) conjugate(W_f) partial_R W_f
                    =-Im integral_(Gamma_+) sigma conjugate(w_f)
                    = Im integral_(Gamma_+) f r w_f.

The outgoing expansion makes the limit of the left side
k ||mathcal F_f||^2/(16pi^2). This proves (9). Smooth approximation of
L2 f proves the same formula there: the outgoing variational inverse
gives H^1 convergence on the truncation, the trace bound gives L2
convergence on Gamma_+, and the far-field expansion on a separated
sphere is a bounded map. Products on the right therefore converge.

Applying (15) with source x in Gamma_+ gives

    mathcal F_f(-d)=integral_(Gamma_+) f(x) conjugate(r(x)) U(x) dS_x=0.

This proves (10). It does not give any angular derivatives or other
columns. In particular a smooth angular function with one zero need
not vanish identically.

Within the shell, W_f is homogeneous and has zero inner trace. Green's
identity against U and, separately, conjugate(U), both zero on both
walls, gives

    integral_(Gamma_+) r w_f=0,
    integral_(Gamma_+) conjugate(r) w_f=0.                    (16)

All inner terms are zero because both factors there have zero value.
These are complete-wall identities, not local approximations. They
do not cancel the factor f in (9). Since W_1 is the compact shell
field, its outer trace and far field vanish and A*1=0. Thus replacing
f by f+c, with c real, leaves A*f, w_f and mathcal F_f unchanged;
(16) also verifies directly that the pairing in (9) is unchanged.

Now suppose f is in K_0. Zero far field and outgoing uniqueness give
W_f=0 on the whole connected G_+. Its trace on Gamma_+ is zero, while
its trace on Gamma_- already is zero. Hence e=W_f|Omega belongs to
E_C. Homogeneous smooth-boundary Dirichlet regularity makes e smooth
up to each complete wall, including at a resonant k. The normal jump
with zero exterior field says

    r_e=f conjugate(r).

The inner adjoint equation is Im(q q_e)=0. Thus e lies in E_U.
If e=0 then W_f=0 everywhere, and the jump gives f conjugate(r)=0;
this is exactly Z_r. Conversely every f in Z_r has W_f=0 and is
in K_0.

Conversely let e in E_U with the stated real L2 f. Extend e by zero
from the shell into G_+. It is H^1, has zero inner trace, and has
source -r_e delta_(Gamma_+)=-f conjugate(r) delta_(Gamma_+). The
unique outgoing solution is W_f. It is zero outside D_+, so its
far field is zero; its inner phase condition says A*f=0. This proves
the isomorphism (11), including surjectivity and the exact critical-zero
kernel Z_r. The density f is not divided by r at any zero.

The eigenspace E_R is finite dimensional. If it contained infinitely
many orthonormal L2 eigenfunctions, their H^1 norms would be bounded
because their Dirichlet energies are k^2; compactness H_0^1->L2 on
the bounded smooth shell would contradict orthonormality. Let m be
its dimension. The real subspace E_U of E_C has no nonzero vector
whose multiple by i is also in E_U. Indeed if r_e=f conjugate(r)
and i r_e=g conjugate(r) for real f,g, then r_e=0 on the open dense
set r!=0, hence everywhere by smoothness. The zero extension of e
through the outer wall now has zero Cauchy interface data and is a
homogeneous solution in G_-, zero near infinity, hence zero. Thus
E_U intersect i E_U={0}. It follows that 2 dim_R E_U<=2m, proving
the preliminary dimension bound. A smooth f in Z_r vanishes on the dense set
r!=0 and is therefore zero. For smooth f the remaining divisibility
condition is exactly smooth multiplication, with no replacement by
a measurable or formal quotient.

This classification has not assumed that every annihilator radiates
zero. The unproved implication is precisely that (2) would force the
right side of (9) to vanish. Neither (10) nor (16) supplies it.

The same argument gives an undivided statement for the FULL B* domain.
For arbitrary complex lambda in L2, Z_lambda has density
sigma=conjugate(lambda). The preceding energy calculation gives

    k||mathcal Z_lambda||^2/(16pi^2)=Im integral lambda z_lambda,

and (15) gives mathcal Z_lambda(-d)=0 because U=0 on Gamma_+.
Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
makes Z_lambda zero outside D_+, and e=Z_lambda|Omega lies in E_C.
The jump gives r_e=conjugate(lambda). The two adjoint equations become
Re(q q_e)=0 and Re(r r_e)=0. Conversely an e in E_B with these two
conditions, extended by zero outward, is Z_lambda for
lambda=conjugate(r_e) and belongs to the nonradiating kernel of B*.
The map is injective because a zero e gives zero whole Z_lambda and
then zero source density. It is surjective by this construction.

If both e and i e belong to E_B, the two real outer conditions imply
r r_e=0. Since r!=0 on an open dense set and r_e is smooth, r_e=0
on the entire outer wall. Its zero Cauchy extension again gives e=0.
Thus E_B has zero intersection with i E_B and real dimension at most m.
Every nonradiating L2 multiplier lambda is consequently smooth, being
conjugate(r_e). This conclusion did not divide lambda by r, so it also
keeps multipliers for which the putative f=lambda/(i r) is not L2.
General distributional multipliers in the smooth transpose are not
being assigned an unproved finite-energy interpretation.

The actual unit-plane source makes both dimension bounds strict.
We give the finite-dimensional argument without a multiplicity
restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
Its zero intersection with iV implies that a real basis e_1,...,e_m
of V is a complex basis of the FULL E_C: separating real and imaginary
coefficients in a complex linear relation proves independence. Since
the shell equation and boundary conditions are real, there is a fixed
complex matrix C with

    conjugate(e_j)=sum_l C_(lj) e_l.

On an open patch r!=0, write r_(e_j)=a conjugate(r) f_j, where each
f_j is real smooth. Here a=1 for E_U and a=i for E_B. For E_U the
initial L2 quotient agrees on this patch with the smooth quotient of
the two normal derivatives, so this assertion loses no domain.
Let f be the column vector of the f_j. Taking outer normal derivatives
of the fixed conjugation matrix identity gives

    C^T f=(conjugate(a)/a)(r/conjugate(r)) f.                 (19)

This vector f is nonzero at every point of the patch. In E_U, the
field conjugate(U) belongs to V and has outer derivative conjugate(r),
so its real basis combination has f equal to the constant 1. In E_B,
-i conjugate(U) belongs to V and its coefficient is the constant -1
when a=i. Thus not all f_j can vanish where r!=0.

It follows from (19) that (conjugate(a)/a)(r/conjugate(r)) belongs to
the finite spectrum of the single fixed matrix C^T at every point of
the patch. Continuity makes it constant on any connected smaller
patch. Hence r has constant phase there: after choosing a continuous
local phase, a constant value of exp(2i phase) leaves only a discrete
choice for that phase. This contradicts the actual-plane argument
at the start of Section 5. Therefore dim_R E_U and dim_R E_B are
both at most m-1, as stated. If m=2, their respective nonzero physical
modes fill these spaces, proving the conditional one-dimensional
corollaries. This uses conjugation of the real COMPLETE shell
eigenspace, not any unproved conjugation closure of its incident image.

If one could prove the vanishing of this energy for every full B*
annihilator, the Hilbert range-closure theorem from Section 2 would
give codimension at most m-1 for closure range(B). The scalar A*
question is its restriction lambda=i r f. Neither implication is
proved by the unweighted identities or the single backward zero.

## 7. Collar reconstruction and its complete-wall limit

Let t be the material-normal distance into G_- and write the Laplacian
in Fermi coordinates as partial_t^2+b(y,t)partial_t+Delta_(Gamma_t).
Set b_0=b(y,0), b_1=partial_t b(y,0). For any smooth homogeneous
Dirichlet field Z with normal derivative s, the equation at t=0 and
its first t derivative give

    Z=t s-(b_0/2)t^2 s
       +(t^3/6)[(b_0^2-b_1-k^2)s-Delta_Gamma s]+O(t^4).

The identical formula holds for U with s replaced by q. There is no
term from partial_t Delta_(Gamma_t) applied to the zero trace: all
of its tangential derivatives are zero. Multiplying the two formulas,

    U Z=t^2 q s-b_0 t^3 q s
      +t^4[(7b_0^2/12-b_1/3-k^2/3)q s
                        -(q Delta s+s Delta q)/6]+O(t^5).

If Im(c q s)=0 on the patch, the t^2 and t^3 imaginary coefficients
vanish. Applying Delta_Gamma to that same real identity gives

    Im(c(q Delta s+s Delta q))
                  =-2 Im(c grad q dot grad s),

which proves (12). All expansions are finite Taylor formulas for
actual smooth fields, uniform on compact subpatches. No analytic wall
or convergent infinite jet series is used.

For A*f=0 and q!=0, s=partial_nu W_f satisfies q s real, so
mu=s/conjugate(q) is real smooth there. Then

    Im(grad q dot grad(mu conjugate(q)))
       =Im(conjugate(q) grad q) dot grad mu=j_q dot grad mu,

because mu grad q dot grad conjugate(q) is real. This proves (13).
If this real mu extends smoothly across the complete closed wall,
surface integration by parts proves (14). Multiplication by the
parallel-surface Jacobian does not change this leading imaginary
coefficient, since the lower imaginary coefficients already vanish.

The source does not supply div_Gamma j_q=0. In fact direct use of the
same expansion for U gives the normal phase current

    Im(conjugate(U)partial_t U)
           =-(t^3/3) div_Gamma j_q+O(t^4).

Its divergence cancels the leading tangential phase current
t^2 j_q in the ordinary conservation law div Im(conjugate(U)grad U)=0.
Thus that conservation law retains, rather than deletes, the weighted
divergence in (14). If division by q fails at a critical zero, even
the global rewrite (14) is unavailable; the undivided (12) remains valid.

A minimal exact local test makes the loss in the proposed C054 transfer
explicit. In flat coordinates (y_1,y_2,t), choose a,b>0 with a+b<k and
put kappa_0^2=k^2-a^2, kappa_1^2=k^2-(b-a)^2,
kappa_2^2=k^2-(a+b)^2. The local fields

    U_0=exp(i a y_1) sin(kappa_0 t)/kappa_0,
    Z_0=( exp(i(b-a)y_1) sin(kappa_1 t)/kappa_1
                 +exp(-i(b+a)y_1) sin(kappa_2 t)/kappa_2 )/2

solve Helmholtz and vanish on t=0. Their normal derivatives satisfy
q_0 s_0=cos(b y_1), which is real. Nevertheless

    Im(U_0 Z_0)=-(ab/3)t^4 sin(b y_1)+O(t^6),

which is nonzero on appropriate collar points. This is only a local
logical countertest to boundary-phase-locking implying collar-phase-
locking. These fields are not claimed to be the original outgoing
plane response, a complete closed-wall example, or a physical pair.
No global counterexample-construction direction is opened.

## 8. What transfers and what is still missing

C054's product U(z)G(x,z) has rank two when z varies in an open fluid
source set: a real analytic identity there continues to infinity and
the unit-plane outgoing phase contradicts a fixed real line. Boundary
control instead samples q(y)partial_(nu_y)G(x,y) with y constrained to
the wall. Equation (12) shows exactly why the leading normal trace
does not carry that fluid identity. The genuine conclusion proved in
Section 5 uses a different argument: the backwards outgoing expansion
produces q^2, whose phase is controlled by the original incident plane.

The full cross-wall map A imposes yet another question. Its physical
constant annihilator is present even before any rank calculation, and
its full matching domain contains the smooth divisibility and critical
zeros of Section 3. An open dense rank-two subset of the fluid does
not force a specified complete two-dimensional zero wall to meet that
subset; a proper analytic zero set can contain a hypersurface. We have
not proved that the exceptional set does, or does not, contain the
actual Gamma_+ in a hypothetical pair.

For a radiating adjoint candidate, the first unsolved complete physical
pairing is the weighted expression in (9). The available complete-wall
Green identities give (16), with no factor f, and the actual plane
gives the single radiation zero (10). The collar equation gives a
signed transport term, not a nonnegative quantity forcing (9) to zero.
These are precise failed transfers, not a proof that a different
source argument cannot control that pairing.

Even a proof that A has only the expected finite cokernel, or that
real controls break equality at every outer point, would still be
infinitesimal control information. It would not eliminate an isolated
equal-data original pair. No same-data path is supplied by finite
fibers, the shape derivative, or the common translations. General
N, X, CB and SC uniqueness remain open.
