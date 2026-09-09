Run_id: 20260909T021053Z_95e97d9364cf. Statement: # Statement: exact Cauchy range and parameter dichotomy for an analytic local annular family

This is a private author candidate, not a fresh-verifier result.
The original fixed coefficient-one-plane problem is unchanged.

Assume the explicit analytic pullback hypotheses in Section 1 of
CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md: an actual local Helmholtz family
on real moving annuli, holomorphic pullback data on one complex parameter
disk Delta, a nonsingular analytic radial identification, and a middle
surface staying in a compact nonzero complex radial annulus. Use real
orthonormal spherical harmonics, j_l,y_l,h_l=j_l+i y_l, and E_l=(2l+1)!!.

1. The uniquely determined radial coefficients have exact bilinear
   Cauchy representations

       alpha_lm = B(U,y_lY_lm), beta_lm=-B(U,j_lY_lm),
       d_lm=i B(U,j_lY_lm), z_lm=-i B(U,h_lY_lm)=alpha_lm-d_lm,

   where B(U,phi)=integral(U partial_nu phi-phi partial_nu U) and the
   normal points outward from the region containing the origin. These
   formulas are holomorphic in parameter using the actual pulled
   Cauchy data on the moving surface. No division by an irregular
   Bessel value, no angular-mode truncation, and no unproved complex
   spatial evaluation of the total field is used.

2. On every parameter compact K, |d_lm|<=C_K(1+l)^p M_K^l/E_l. Hence
   the outgoing series sum d_lm h_lY_lm converges with all derivatives
   and holomorphic parameter dependence on all sufficiently exterior
   real compact sets, and has a holomorphic C-infinity far field on
   the same parameter disk. Uniform Sommerfeld radiation is proved.
   Its regular completion sum d_lm j_lY_lm is jointly holomorphic on
   Delta times C3 and is a smooth-density Herglotz field for real
   parameter, with density holomorphic in every C^m norm.

3. For a fixed real parameter, the local field admits a global entire
   incident plus the determined outgoing continuation if and only if
   the vector (alpha_lm/E_l)_m is supergeometrically decreasing in l.
   Equivalently (z_lm/E_l)_m has that property. When the local family
   has both entire zero boundaries and the outgoing region overlaps
   the annulus, this representation glues to actual common exterior
   fields for the two radial obstacles, for this determined incident.
   It does not imply that this incident is the fixed plane.

4. If the supergeometric condition holds for a positive-Lebesgue-measure
   set of real parameters, then it holds uniformly on every compact
   subset of the whole connected complex parameter disk. The regular
   incident then exists jointly holomorphically on Delta times C3.
   Otherwise the good real parameter set has measure zero. This is
   proved even when that positive-measure set has empty interior.
   A single failed complex parameter is consequently sufficient for
   the measure-zero alternative, but none is asserted to be found
   for the particular canonical family.

5. For alpha_lm(t)=sum_n alpha_(n,lm)t^n, put

       C_n(T)=sup_l T^l ||(alpha_(n,lm)/E_l)_m||_2,
       R(T)=1/limsup_n C_n(T)^(1/n).

   Assume additionally C_n(T)<infinity for every n>=0 and every T>0.
   This gate is supplied by the canonical all-entire jets, but need
   not hold for a general analytic local family. With this gate,
   joint global-entire convergence on |t|<r is equivalent to
   R(T)>=r for every T>0. The outgoing coefficients instead already
   have uniform Cauchy bounds of the form
   C_(r') (r')^(-n)(1+l)^p M_(r')^l/E_l for every r'<delta.

6. Conditional on the proposed analytic gauge matching all fixed
   canonical jets AND on every individual jet satisfying the finite
   C_n(T) gate in item5, these are the actual canonical coefficients from
   the exact loads and Cramer formulas written in Section 7. The
   outgoing and far-field series then converge with a common local
   parameter radius. The remaining entire-incidence growth test is
   precisely C_n(T); no conclusion that it passes or fails is made.

   This conditional application does not assert existence of the
   all-jet gauge or import a pending verification as a proved premise.
   Geometric regular coefficients at each fixed order are a sufficient
   explicit input for its individual-jet gate; constants need not be
   uniform in the order.

The hypotheses do not follow from finite-order realizability alone.
The separate countertests illustrate sharpness of the parameter and
growth assumptions, not failure of the specific canonical data.
No original fixed-plane pair, unrestricted uniqueness theorem,
continuation to parameter one, or globally convergent canonical
incident series is claimed without the displayed remaining estimate.
. Proof:
# The actual annular Cauchy range: automatic outgoing convergence and an all-or-null parameter test

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Private bounded research manuscript; no native verification or publication.

Dependency tags: UNCONDITIONAL_FROM_EXPLICIT_LOCAL_ANALYTIC_FAMILY_HYPOTHESES
for Sections 1–6; CONDITIONAL_ON_THE_CANONICAL_ALL_JET_GAUGE for Section 7.
The exploratory gauge in c009/NEXT_RESEARCH_INPUT.md is not assumed proved
by a verdict or by the existence of its draft. No original fixed-plane
uniqueness or counterexample conclusion is claimed.

## 1. Precise input and what is new in this test

Use frequency one. Write j_l,y_l for the spherical Bessel functions,
h_l=j_l+i y_l, D_l=(2l-1)!! and E_l=(2l+1)!!, with D_0=E_0=1.
Choose a real orthonormal spherical-harmonic basis Y_lm, -l<=m<=l.
Its complex span is used for complex fields. All pairings below are
complex bilinear, with no conjugation of the field or test wave.

Let Delta={t in C:|t|<delta} be a fixed parameter disk. For real t near
zero let U_t be a Helmholtz field on a moving annulus whose boundaries
enclose the origin and stay near two distinct positive-radius spheres.
Assume a fixed reference annulus A and radial diffeomorphisms

    T_t(r,theta)=rho_t(r,theta)theta

identify these annuli for real t. On every compact reference subannulus,
rho_t and w_t=U_t composed with T_t extend holomorphically in t with
values in every fixed C^m norm. The radial Jacobian and rho_t are
nonzero on a sufficiently small complex parameter disk. These are
precisely the sort of pullback conclusions supplied by an analytic
Riesz-frame construction; joint holomorphic evaluation of U_t at an
arbitrary complex physical point is NOT a hypothesis.

Choose a reference middle sphere r=c. Shrink delta once, if needed, so
its image Sigma_t is a positive radial sphere for real t and, for all
t in Delta, rho_t(c,theta) lies in a compact complex annulus

    0<m<=|rho_t(c,theta)|<=M<r_+.

Here r_+ is a fixed real radius still inside the common upper portion
of the actual annuli for small real t. The coefficients of T_t, their
needed derivatives, and the pulled Cauchy data are bounded on compact
parameter subdisks. It is enough to have the displayed bounds on such
subdisks; a slightly smaller initial disk gives global bounds when
desired. There is also a fixed real spherical annulus around c contained
in all small real moving annuli.

The first conclusion is stronger than saying that every finite outgoing
jet converges separately. The outgoing field determined by these exact
Cauchy data, its far field, and its regular j_l completion all have a
common nonzero parameter disk. The only unresolved global extension
belongs to the other, irregular-test coefficient functional.

The second conclusion is a parameter dichotomy. For this particular
analytic local family, either the incident is jointly globally entire
throughout the connected complex parameter disk, or the real parameters
at which a globally entire incident exists form a set of Lebesgue
measure zero. This is not an assertion that the second alternative
actually occurs for the proposed canonical family.

## 2. Exact bilinear Cauchy functionals and their signs

For a solution phi smooth near a real closed surface Sigma define

    B_Sigma(U,phi)=int_Sigma [U partial_nu phi-phi partial_nu U] dS,  (2.1)

where nu points outward from the region containing the origin. If U
and phi solve Helmholtz between two homologous such surfaces, Green's
identity makes (2.1) the same on both. This is the outward-from-ball
orientation; on the inner boundary of the annulus it is the negative
of the annulus's outward normal.

For real t, on a fixed spherical subannulus write

    U_t(r,theta)=sum_lm [alpha_lm(t)j_l(r)+beta_lm(t)y_l(r)]Y_lm(theta). (2.2)

Angular projection gives the radial ODE and the usual unique two-wave
decomposition. Orthogonality and j_l y_l'-j_l' y_l=r^(-2) give exactly

    alpha_lm = B(U,y_lY_lm),
    beta_lm  =-B(U,j_lY_lm),
    d_lm     = i B(U,j_lY_lm)=-i beta_lm,
    z_lm     =-i B(U,h_lY_lm)=alpha_lm+i beta_lm=alpha_lm-d_lm.       (2.3)

Thus

    U=sum z_lm j_lY_lm + sum d_lm h_lY_lm.                         (2.4)

Each functional in (2.3) can be evaluated on the actual moving middle
surface Sigma_t. Its analytic extension uses only pullback data. In
radial coordinates the vector surface element is

    nu dS=[rho^2 theta-rho grad_S rho]dtheta.                       (2.5)

Also grad_x U(T_t x)=DT_t(x)^(-T) grad_x w_t(x). The test function
phi(rho theta) and its physical gradient are evaluated by their
explicit radial and spherical formulas. Equations (2.1),(2.5) therefore
define a holomorphic function of t on Delta. Inverses of the radial
Jacobian and square-free expression (2.5) are analytic there. This
does not compose a merely smooth field with a complex physical point.

For a real outer zero boundary Gamma_b(t), (2.3) simplifies to

    z_lm(t)= i int_Gamma_b(t) h_l(r)Y_lm(theta) partial_nu U_t dS,
    d_lm(t)=-i int_Gamma_b(t) j_l(r)Y_lm(theta) partial_nu U_t dS.     (2.6)

These are exact adjoint Cauchy tests of the particular normal density
q_t=partial_nu U_t. They are not arbitrary test loads selected to
demonstrate bad range. No finite resonance or zero of y_l appears in
these formulas: they use the Wronskian, not division by y_l(c).

## 3. The outgoing field, far field and regular completion are automatic

We give the full estimates. The entire regular series is

    j_l(r)=r^l/E_l sum_s>=0 (-r^2/4)^s/[s!(l+3/2)_s].              (3.1)

For |r|<=M and any fixed number of radial derivatives it bounds j_l
by C(1+l)^p M^l/E_l, after changing a fixed constant for derivatives
and using the positive lower bound m when convenient. The derivative
recurrence only shifts the index a fixed number of times. Real sphere
harmonics and any fixed derivatives have polynomial bounds in l,
uniformly in m. For example the addition formula gives the zeroth
bound and rotation words give all derivatives; their operator norms
in degree l are at most sqrt(l(l+1)).

Apply these estimates directly to (2.1),(2.5). On every compact
parameter K subset Delta there are C_K,p and a finite M_K such that

    |d_lm(t)| <= C_K(1+l)^p M_K^l/E_l, t in K.                    (3.2)

This controls all m, including the polynomial multiplicity 2l+1.
Consequently d_lm is rapidly decreasing, indeed factorially small,
uniformly on K. The degree-zero terms are harmless separate finite
terms. The same bound holds for any fixed t-derivative on a smaller
parameter compact by Cauchy's formula.

For completeness the exact finite Hankel formula and its reversal are

    h_l(r)=(-i)^(l+1)e^(ir)/r
       sum_q=0^l i^q(l+q)!/[q!(l-q)!(2r)^q],
    i r^(l+1)h_l(r)/D_l
       =e^(ir)sum_s=0^l (-ir)^s p_(l,s)/s!,
    p_(l,s)=product_q=0^(s-1) 2(l-q)/(2l-q), 0<p_(l,s)<=1.         (3.3)

The first follows inductively from h_0,h_1 and the three-term
recurrence. Thus on every compact positive radial interval,
|h_l(r)|<=C D_l r^(-l-1), with fixed radial/angular derivatives costing
polynomial factors. Equations (3.2),(3.3) and D_l/E_l=1/(2l+1)
show that

    s_t(r,theta)=sum_lm d_lm(t)h_l(r)Y_lm(theta)                   (3.4)

converges holomorphically in t, with all physical derivatives, on
K times each real compact set r>M_K. There is no extra parameter loss
for a fixed r beyond a bound M valid on the chosen whole disk.

Radiation and the far-field limit require a separate uniform argument,
not only compact-r convergence. Fix r_0>M_K. The finite polynomial in
(3.3), estimated at r_0 in the unreversed powers 1/r, gives for r>=r_0

    |h_l(r)|<= e^(r_0)D_l r_0^(-l)/r,
    r |(partial_r-i)h_l(r)|
                <=(l+1)e^(r_0)D_l r_0^(-l)/r.                   (3.5)

Indeed the absolute sum at r_0 is at most e^(r_0)D_l r_0^(-l);
differentiating each e^(ir)r^(-q-1) introduces q+1<=l+1.
Combined with (3.2), (3.5) is summable over all l,m and all fixed
angular derivatives. It proves uniform Sommerfeld radiation and the
normally convergent far field

    s_t^infinity(theta)=sum_lm (-i)^(l+1)d_lm(t)Y_lm(theta).       (3.6)

The far-field map is holomorphic on the original parameter disk with
values in every C^m(S2); it does not inherit an unknown global-entire
radius from the incidence.

There is a useful further separation. The regular completion

    J_t(x)=sum_lm d_lm(t) j_l(r)Y_lm(theta)                       (3.7)

is jointly holomorphic on Delta times all C3. To see the origin and
complex null cone, let H_lm(x)=r^lY_lm(theta) be the homogeneous
harmonic polynomial and use

    j_l(r)Y_lm(theta)=H_lm(x)
       sum_s>=0 (-1)^s(x dot x)^s/[2^s s!(2l+2s+1)!!].            (3.8)

On |x|<=L the solid-harmonic addition identity, or its finite polynomial
coefficients, bounds |H_lm(x)| by C(1+l)^p(C_0 L)^l. The remaining
sum is bounded by E_l^(-1)exp(C_L/(2(2l+3))). Thus (3.2) leaves an
E_l^(-2) majorant, summable normally on every complex compact.
All fixed derivatives follow by Cauchy estimates.

In fact J_t is a smooth-density Herglotz field for real t, and its
density depends holomorphically in every C^m norm. With the real
harmonic basis the exact plane-wave identity is

    int_S2 e^(ix dot omega)Y_lm(omega)domega
                     =4pi i^l j_l(r)Y_lm(theta).

The density sum d_lm(t)Y_lm(omega)/(4pi i^l) converges in every C^m by
(3.2). This automatic entire/Herglotz correction cannot remove a
failure of global entire extension of the other standing component.

## 4. Exact entire range for the remaining irregular-test coefficients

Put

    a_lm(t)=alpha_lm(t)/E_l,
    A_l(t)=(sum_m |a_lm(t)|^2)^(1/2).                            (4.1)

On a compact parameter set, the y_l test in (2.3), the finite Hankel
bound at complex radius with |rho|>=m_K, and (3.1) imply

    A_l(t)<=C_K(1+l)^p B_K^l.                                  (4.2)

For example |h_l(rho)|<=exp(2M_K)D_l m_K^(-l-1) follows from
(3.3); fixed derivatives only alter polynomial factors and constants.
Since D_l/E_l=1/(2l+1), this proves (4.2) for some finite B_K.
It is a local exponential bound uniform in parameter, not the
supergeometric bound needed globally.

For a fixed real t the following are equivalent:

1. The exact local annular U_t is the restriction of v_t+s_t, where
   v_t solves Helmholtz smoothly on all R3 and s_t is outgoing in an
   exterior overlapping the upper part of the annulus.
2. A_l(t) is supergeometric: for every T>0,
   sup_l T^l A_l(t)<infinity.
3. z_lm(t)/E_l is supergeometric, uniformly in its degree's m indices.

Necessity: an entire real-space Helmholtz field has only regular modes.
Its degree-l sphere norm at any real radius R bounds its coefficient
vector multiplied by j_l(R). Formula (3.1) gives
j_l(R)>=R^l/(2E_l) for all sufficiently large l. Since R is arbitrary,
the normalized incident coefficients are supergeometric. The outgoing
coefficients are uniquely d_lm by the two-wave decomposition. Relation
z=alpha-d and (3.2) show that 2 and 3 are equivalent.

Sufficiency: (3.8) and the supergeometric bound construct the regular
standing field A_t(x)=sum alpha_lm j_lY_lm holomorphically on all C3.
Set v_t=A_t-J_t. Then its coefficients are z=alpha-d. The outgoing
series (3.4) exists on r>M_K. For a sufficiently small initial parameter
disk, M_K<r_+ as in Section 1, so it overlaps the actual annulus. Angular
ODE uniqueness there identifies v_t+s_t with U_t. Unique continuation
identifies them throughout the connected annulus. One may glue
s_t=U_t-v_t across it to the exterior of the inner boundary; the pieces
agree on a genuine open overlap. This proves a common physical incident
and outgoing representation for the two zero boundaries if that is the
setting of U_t. The common incident is the uniquely determined v_t,
not the prescribed coefficient-one plane unless its coefficients also
equal the plane coefficients exactly.

It is not correct to say that subtracting the now-known outgoing s_t
automatically defines v_t on the whole exterior. Before condition 2 is
proved, U_t is known only locally, so the subtraction gives only a local
germ. Its regular series may have a finite radius or continuation
singularities. The outgoing extension is automatic; the total local
field has not thereby been extended outside its known domain.

For complex parameters define the good set by condition 2, independently
of physical moving-domain language. A jointly entire regular incident
family on a parameter domain means holomorphic dependence on that
domain with normal convergence on every compact subset of C3.

## 5. A complete parameter dichotomy, requiring no generic-data claim

We prove the following elementary analytic-family lemma.

Let f_l:D->C^(N_l) be holomorphic on a connected complex disk D,
where N_l is any finite dimension, and suppose

    sup_(t in K)||f_l(t)|| <= C_K B_K^l(1+l)^p_K                 (5.1)

for every compact K subset D. Let E be a positive-Lebesgue-measure
subset of a real interval inside D such that ||f_l(t)|| is
supergeometric for every t in E. Then on every compact K subset D,

    sup_l sup_(t in K) T^l||f_l(t)|| <infinity for every T>0.     (5.2)

Proof. We may take a bounded positive-measure subset of E lying in
the diameter of a closed upper half disk whose closure is contained
in D. Supergeometric decay is equivalent to
||f_l(t)||^(1/l)->0 for l>=1. There is a positive-measure compact
subset F of that diameter on which this convergence is uniform.
For an explicit measure argument, at level j choose an index n_j
so the exceptional set where some l>=n_j has root norm >e^(-j)
has measure at most |E|/2^(j+2). Remove their union and choose a
positive-measure compact subset of the remainder. Such n_j exist
by monotone convergence of these exceptional sets to the empty set.

The functions u_l=l^(-1)log||f_l|| are subharmonic, with -infinity
allowed at common zeros. From (5.1) they have a common finite upper
bound C on the closed half disk after increasing C for finitely many
l. On F, for any M>0, u_l<=-M for all sufficiently large l.
The subharmonic Poisson inequality in the half disk therefore gives

    u_l(t)<=C-(C+M)omega_F(t),                                  (5.3)

where omega_F is the harmonic measure of F on its diameter. This
inequality follows by integrating the actual boundary values, which
are bounded above by the indicated measurable piecewise bound; one
may first use (2l)^(-1)log(||f_l||^2+eta) and then let eta decrease
to zero.
The Poisson kernel is positive, so omega_F has a positive minimum
on every interior compact set. Since M is arbitrary, (5.3) proves
uniform supergeometric decay on a small closed disk in the upper
half disk.

Propagate it to all D without a genericity assumption. On a disk
centered at a point where such a smaller disk is already controlled,
the maximum of log||f_l|| on circles is convex in log radius. This
is the annular harmonic-majorant proof of the three-circle bound;
it applies to the subharmonic vector log norm. If the maximum on
the inner circle is <=-Ml and the larger circle maximum is <=Cl,
then on any strictly intermediate circle it is at most
[-lambda M+(1-lambda)C]l with lambda>0. Letting M be arbitrarily
large gives supergeometric decay on that larger interior disk.
A finite chain of overlapping disks reaches each compact subset
of the connected D. This proves (5.2). No infinite-dimensional
inverse function theorem, nonpolar-set theorem, or exchange of
pointwise limits with an unbounded alternating sum was used.

Apply the lemma to f_l=(alpha_lm/E_l)_m using (4.2). It yields:

    Either A_t and v_t are jointly entire on Delta x C3,
    or the good real-parameter set has Lebesgue measure zero.    (5.4)

The good set is measurable: the root-norm convergence condition is
a countable intersection/union of inequalities for continuous
functions of t. If positive measure occurs, (5.2),(3.8) give normal
convergence of the entire fields on every parameter/spatial compact.
Conversely a jointly entire family certainly makes every real
parameter good. The same result holds on any connected parameter
domain by the disk-chain proof.

Thus a SINGLE complex parameter in the analytic disk with failing
irregular-test range would prove that the good real set has measure
zero. This does not exclude isolated or other measure-zero real good
parameters, and no such bad parameter has been found here for the
specific canonical candidate. The result is a concrete alternative
test to attempts to bound every real parameter separately.

## 6. Exact mixed-jet criterion and why the outgoing jets already converge

Expand alpha_lm(t)=sum_n>=0 alpha_(n,lm)t^n and similarly d_lm.
For the standing regular jets define the actual weighted norms

    C_n(T)=sup_l T^l (sum_m |alpha_(n,lm)/E_l|^2)^(1/2),
    R(T)=[limsup_n C_n(T)^(1/n)]^(-1).                            (6.1)

For the mixed-jet radius assertions in this section, explicitly assume
C_n(T)<infinity for EVERY n>=0 and EVERY T>0. The canonical finite-order
construction supplies this assumption, but a general analytic local
annular family need not. Under this gate use the usual zero/infinity
conventions for the limsup. Low n do not affect the asymptotic root
radius, but their FINITENESS cannot be omitted: a constant local field
with a distant point-source singularity has C_0(T)=infinity for some T
and all positive-order jets zero. Section 5 does not require this gate.
The canonical construction supplies no bound uniform in n.

For any fixed r>0 the following are equivalent:

* R(T)>=r for every T>0;
* sum_n t^n sum_lm alpha_(n,lm)j_lY_lm converges holomorphically
  on |t|<r times all C3, in the weighted coefficient seminorms.

The forward implication is the Banach-valued power-series root
test in each seminorm: for |t|<=r'<r, the series of C_n(T)r'^n is
summable. Formula (3.8) then gives joint entire convergence. The
reverse implication can be proved directly from sphere projections:
on a compact parameter circle |t|=r'<r, the entire field's norms on
every real sphere are bounded. The positive large-l j_l lower bound
gives every coefficient seminorm uniformly there. Cauchy's parameter
formula yields C_n(T)<=C_(T,r')r'^(-n); let r' increase to r.

For the particular local analytic family these convergent jets must
be its actual alpha_lm(t), by scalar analytic uniqueness. Therefore
(6.1) is an exact test of its own Cauchy range, not of an arbitrary
replacement forcing. A common positive global radius exists exactly
when inf_T R(T)>0. If the local family is known on Delta and any
R(T)<delta, then it cannot be good on a positive-measure real set
inside Delta, by (5.4) and Cauchy's formula on compact subdisks.

Under the stated all-finite-jets gate there is consequently no
intermediate positive common global radius
strictly below delta: if inf_T R(T)>0, the small real interval furnished
by the power-series test has positive measure, so (5.4) upgrades the
joint entire family to all Delta and forces R(T)>=delta for every T.
Equivalently, for this analytically fixed local family,
inf_T R(T) is either zero or at least delta. This is a property of the
actual local analytic continuation, not of arbitrary formal jets.

The outgoing jets have no analogous unresolved parameter radius.
For any parameter circle |t|=r'<delta, (3.2) and Cauchy's formula give

    |d_(n,lm)|<=C_(r')(r')^(-n)(1+l)^p M_(r')^l/E_l.              (6.2)

For each r_0>M_(r'), this proves convergence of sum_n t^n s_n on
|t|<r', all compact real exterior sets r>r_0, and the full far field
in every C^m. Since r' can approach delta, the far-field family is
analytic on the whole local parameter disk. The corresponding
sum_n t^n J_n is jointly entire on Delta x C3 by its extra E_l factor.

In particular alpha_n and z_n=alpha_n-d_n have exactly the same
common-entire-radius issue: the d_n regular correction already has
radius at least delta in every global spatial seminorm. A possible
loss beyond delta is irrelevant to the stated local problem. One
must not describe both incident and outgoing convergence as open
once the analytic local family and its actual Cauchy data are known.

## 7. Direct specialization to the proposed canonical all-jet gauge

The conditional application here has explicit input hypotheses:
(i) the gauge supplies the analytic local family of Section 1;
(ii) its actual Eulerian jets are the specified canonical U_n;
(iii) every regular standing jet has geometric coefficients
|alpha_(n,lm)|<=C_n A_n^l (or, more generally, each C_n(T) is finite).
Constants in (iii) may depend on n. This packet does not establish
the proposed gauge or take a pending verification as proof of it.
The all-jet family and the individual entire-jet property are explicit
assumptions of this application, not extra conclusions of Sections1–6.
The canonical recursion formulas themselves were read in the complete
FINITE_ORDER_REALIZATION.md, not inferred from a previous verdict.
For n>=4 it sets the outer new displacement to zero, selects the
inner new displacement in the fixed five-dimensional real quadratic
span, and sets alpha_(n,1m)=0. The first three total fields are the
fixed U1=Wp-U0, U2=Z and U3=T. In particular v3 alone is not U3.

For real parameter, Green homology also permits extraction on a fixed
intermediate sphere. Differentiating that continuous Cauchy functional
uses the actual Eulerian jets U_n. Hence the Taylor coefficients of
the holomorphic moving-surface functionals in Section 2 are exactly
the canonical coefficients below. Only smooth real-parameter
differentiation is needed for this identification; analytic composition
of a general merely smooth physical field is still not assumed.

Let L_(R,n) be the exact finite coefficient-extraction load in that
source's (5.2), let rho_(R,n) be its exact (5.5), and put

    F_(R,n)=-L_(R,n)-kappa_R Psi rho_(R,n).

For l!=1, with Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a), the ACTUAL
coefficient inputs to (6.1) and (6.2) are

    alpha_(n,lm)=[F_(a,n,lm)y_l(b)-F_(b,n,lm)y_l(a)]/Delta_l,
    d_(n,lm)=-i[j_l(a)F_(b,n,lm)-j_l(b)F_(a,n,lm)]/Delta_l,
    z_(n,lm)=i[h_l(a)F_(b,n,lm)-h_l(b)F_(a,n,lm)]/Delta_l.        (7.1)

At l=1 they are alpha=0, d=-i F_a/y_1(a), z=i F_a/y_1(a).
The entire degree-one compatibility gives the other trace. The
finite l=0 mode uses its actual nonzero Delta_0. Formula (7.1) is
not a high-degree asymptotic and does not discard cancellation.
For n=2,3 use the frozen prescribed loads and their same radial
decomposition rather than reselecting their shapes.

For the intended canonical data, the complete finite recursion is the
source of hypothesis (iii). In this conditional application it is
assumed explicitly; geometric alpha coefficients imply C_n(T)<infinity
because E_l grows faster than every geometric sequence.
An analytic all-jet gauge would now ADD the uniform estimate (6.2)
for the same d_(n,lm), even though the finite-N theorem had not
controlled its constants over n. It would not automatically provide
the C_n(T) bounds for alpha.

Here is the sharply specified executable next input. Derive from the
actual loads (7.1), or from exact adjoint pairings (2.6), either:

* for some r>0 and every T, C_n(T)<=C_(T,r')r'^(-n) for all n
  and every r'<r; this proves actual entire incidence on |t|<r;
* a single T with limsup_n C_n(T)^(1/n)>delta^(-1); this disproves
  an entire family on the whole known local disk and triggers (5.4);
* a specific complex t in that disk and degrees l_j with
  limsup_j A_(l_j)(t)^(1/l_j)>0, using complete Taylor/Cauchy
  remainders; this also triggers (5.4).

None has been established here for the specific canonical alpha.
A large finite coefficient, an arbitrary bad Cauchy load, or the
known non-Herglotz quadratic coefficient proves none of these three
tests. The quadratic coefficient is still globally entire, hence
cannot by itself give a positive root limsup in degree. Likewise,
a complex-radius zero in an open-product trial map does not show a
singularity of this correlated exact solution's adjoint functional.

The positive result established here is the complete outgoing and
far-field convergence statement, the exact range extraction of the
actual density, and the proved all-or-null parameter reduction.
These close a genuine part of the global bridge while isolating one
specific remaining coefficient-growth test. They do not turn a
local annular field into an original fixed-plane obstacle pair.


# Complete accompanying file: HOSTILE_TESTS_AND_RESUME.md

```text
# Hostile tests and exact continuation state

The complete current proof is CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md.
Its exact statement is STATEMENT.md. Both were written before this
continuation note. No native request, Git operation, certificate run,
installation, B action or publication was performed.

## Test 1: all finite jets can be entire while every nonzero parameter is bad

Choose normalized zonal harmonics Y_l0 and let

    alpha_l0(t)=E_l t^l, beta_l0(t)=0.

For |t|<delta and r<1/delta, the regular Helmholtz series

    U_t(r,theta)=sum_l E_l t^l j_l(r)Y_l0(theta)

converges normally with all derivatives on strictly smaller real
annuli. It is holomorphic in t there. Each coefficient of t^n is the
single globally entire wave E_n j_nY_n0. Nevertheless alpha_l0/E_l=t^l
is not supergeometric at any t!=0. The entire-extension good set is
exactly {0}. Its C_n(T)=T^n, so R(T)=1/T and inf_T R(T)=0.
The outgoing part is identically zero and has no convergence problem.

This is an exact Helmholtz model checking the mixed-jet and outgoing
separation claims. It has no imposed pair of zero boundaries and is
NOT the actual canonical q. It cannot prove that the canonical test
fails. Its role is to rule out inferring a common entire parameter
radius from the separate entire nature of every Taylor coefficient.

## Test 2: a superficially hostile positive-measure example violates the local hypothesis

Take scalar f_l(t)=exp(-l^2 t^2). For each nonzero real t the sequence
is supergeometric, but at t=0 it equals one. If these were admissible
normalized Cauchy coefficients, they would contradict the parameter
dichotomy. They are not: at t=i eta, eta!=0,
|f_l(i eta)|=exp(l^2 eta^2), which violates every C_K B_K^l bound on
a complex neighborhood of zero. Thus they cannot arise from the
holomorphic fixed-local-annulus Cauchy hypotheses, by the proven
irregular-test estimate (4.2). The complex-parameter bound is an
essential, checked part of the theorem.

In particular, proving only smooth dependence for real parameters
would not permit the positive-measure conclusion. It is the genuine
local analytic family, not merely a smooth Borel realization, that
supplies the needed complex disk bound.

## Test 3: measure zero does not mean isolated, or no possible good parameter

Let q_j be any sequence of distinct real rationals dense in
(-1/2,1/2), and set f_l(t)=product_(j=1)^l(t-q_j) on the unit disk.
Then |f_l(t)|<= (3/2)^l there. Every q_j is eventually a common zero
of the sequence, hence is good. At t=3i/4, all factors have modulus
at least 3/4, so liminf |f_l(t)|^(1/l)>=3/4: it is bad. The positive
measure lemma therefore implies the real good set has measure zero,
although it contains a dense countable set. This example can be
embedded as normalized regular coefficients in a sufficiently small
common spatial ball, exactly as in Test 1.

Thus even finding one bad complex parameter in the canonical family
would not exclude every good real parameter. In particular it would
not itself prove the original fixed-plane goal.

## Actual candidate and first unclosed input

Before freezing, independent reviewer final_scope_audit found a real
scope error in the first mixed-jet-radius formulation: it lacked the
gate C_n(T)<infinity for every n,T. The original proof and statement
are retained as the V1_MISSING_FINITE_JET_GATE files. The correction
adds the gate in Section 6 and Statement5; the all-or-null theorem in
Section5 is unchanged. This is an author-candidate repair, not a
native-verifier verdict or an unreported change to frozen material.

The exact counterexample is a constant parameter family
U_t(x)=exp(i|x-a|)/(4pi|x-a|), where the real center a lies outside
the closed reference annulus and farther from the origin. The identity
radial map satisfies the local analytic hypotheses. Every positive
parameter jet is zero, so the unguarded limsup would give R(T)=infinity.
But the constant field has a genuine source pole at a. Its regular
expansion near the origin cannot extend entire, since such an extension
would agree by unique continuation on R3 minus {a}, contradicting that
pole. Hence C_0(T)=infinity for some T. Omitting a finite number of
infinite seminorms from a root limsup cannot cure their obstruction.
The actual canonical jets are all entire individually, so this repair
does not change the intended canonical application.

The proposed gauge's existence/all-jet matching is being checked by
other work. This manuscript assumes those facts only in Section 7.
No local spectral argument has been used to assert a global field.
The actual finite-N formulas, including alpha_(n,1m)=0, were fully
read in the frozen FINITE_ORDER_REALIZATION.md. The degree-l normal
loads must enter exactly through its Cramer formulas; they cannot be
replaced by Test 1 or another hostile load.

Once that gauge exists, a new conclusion is automatic: its actual
outgoing jets converge in all sufficiently exterior physical norms
and in far-field C^m, with the common local analytic parameter disk.
The outgoing regular completion is jointly entire/Herglotz as well.

The unresolved quantity is the actual C_n(T) in (6.1), or the actual
adjoint functional (2.6) at a specified complex parameter. A rigorous
upper bound uniform in n at every T proves a common global incidence.
A rigorous rate above the local-disk Cauchy threshold, or a bad
complex-parameter degree subsequence with full remainder control,
establishes the measure-zero alternative. Neither has been found in
this bounded task. The known non-Herglotz v2 remains globally entire
and is therefore insufficient to settle this stronger range question.

No numerical coefficient probe was run: finite numerical values could
not establish the required double asymptotic or whole-series remainder.
The next meaningful calculation must address actual canonical loads
uniformly in n or a certified complex-parameter Cauchy density.

```


# Fresh complete verification boundary

Independently verify the FULL six-item statement and complete Sections1-6, exact conditional Section7 and attached hostile countertests. Reconstruct all signs, complex moving-surface pullback, angular/radial tails, uniform radiation, entire coefficient iff, positive-measure propagation even for sets of empty interior, and mixed-jet radius criterion including the necessary finite-C_n(T) gate for EVERY n including zero. Check outgoing analytic family and its smooth-density regular completion on one parameter disk. The Section7 canonical application is explicitly CONDITIONAL on existence of an actual analytic all-jet family and every jet satisfying the finite norm gate; those conditions are NOT proved or imported from M58 pending verdict. The conditions and Cramer formulas are written completely here; this request does not claim the actual canonical global entire condition is satisfied or violated. This is a general analytic-Cauchy-family theorem, not a complete original uniqueness theorem or exact fixed-plane counterexample. Prior verdicts are not mathematical premises. Return actual complete native result and all errors/gaps. All model-backed roles gpt-6-astra / ultra.


Use AGENTS.md to verify the above proof for the statement.