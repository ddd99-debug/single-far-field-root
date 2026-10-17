# Complete new proof — C145 packet003
SUBMITTED_AUTHOR_CANDIDATE. Exact scope is STATEMENT_PACKET_003. No genuine nonphysical zero-wall return, nonlocal Q arrival or T_QN is claimed. All prior full dependencies are supplied separately, not replaced by verdicts.

---

Complete source: DERIVATION_014_POST_CROSSING_LOCAL_Q_LOOP_AND_CONTACT_PERIOD.md
# The new Q crossing: actual local loop and its nonzero contact correction

AUTHOR_RESEARCH; not part of frozen review002, and no review verdict is
inherited. This calculation uses the endpoint candidate011-013. It
constructs an actual local Q loop on that branch and computes the
contact correction to a pointwise fixed-source root allocation. It
does not pretend that this allocation by itself is an actual transport.

## 1. The actual loop and its full Green system

Use the same endpoint coordinates, Q graph a=phi(b,s), and original
physical fields U_sigma as009-012. Choose rho>0 sufficiently small
that the whole disk

    Y(b)=(phi(b,0),b,0),  |b|<=2rho,

and full neighborhoods lie in the proved endpoint germ. Begin at b=rho,
which is in T_A, and follow b=rho exp(i theta), 0<=theta<=2pi. Both
actual fields are zero on Q all along this loop and return to their
original full germs. This uses a whole holomorphic disk, not an assumed
vanishing monodromy of an unconstructed branch.

Choose one small real-radius sphere about each complex center Y(b),
with its entire closed ball inside the common full germ. Give it inward
orientation, the same continued U_sigma source label and positive
radial root. These moving COMPLETE spheres represent U_sigma on full
overlapping target balls. Keep a sufficiently large outward physical
sphere S_L fixed; every q_v(Y(b)), v in S_L, has positive real part.
Its period remains -p_sigma, including both layers. Thus S_L plus the
moving inward sphere represents s_sigma=U_sigma-p_sigma throughout.
At the end the whole source system, its orientations, source labels,
root signs and both traces return exactly. This is a NEW local Q loop
made possible by the source-crossing germ; it is not005's old large loop.

## 2. Exact original-source root allocation on this loop

On the real source patch v=A-f(eta,xi)nu+eta t+xi l, f>=0, the exact
quadratic is

    q_v(Y(b))=(phi(b,0)+f+i eta)(b+f-i eta)+xi^2.       (L1)

Its b derivative at (b,v)=(0,A) is a0>0. The complex implicit theorem
with smooth real source parameters supplies its unique nearby zero
b_v and a nonzero factor H_v(b), q_v(Y(b))=(b-b_v)H_v(b). All other
real sources have a uniform zero/cut gap after shrinking the target
disk and patch. The factor H_v is close to a0 and has winding zero.
The exact root equation is

    b_v=-f+i eta-xi^2/(phi(b_v,0)+f+i eta).            (L2)

Its denominator has positive real part. Consequently Re b_v<=0,
and b_v=i eta-f-xi^2/a0+terms of higher weighted order. In particular
b_v=0 only at A locally, and b_v tends to0 with v tending to A.

Choose rho a sufficiently small regular value of |b_v| away from A,
and let E_rho={v in this patch:|b_v|<rho}. It is a relatively compact
proper open source patch containing A, with smooth boundary. Such
arbitrarily small regular values exist; equivalently apply the real
regular-value theorem to |b_v|^2 off A. Nothing is selected numerically.
The domain can be chosen inside one disk chart; no material resonance
assumption is involved. The root winding on the b loop is exactly

    wind q_v = 1 on E_rho,  0 outside closure(E_rho).  (L3)

For v on boundary(E_rho) the loop has an ACTUAL kernel incidence.
Thus there is no legitimate complete fixed-Gamma_D lift with a uniform
kernel gap. The pointwise final root allocation away from that boundary
is nevertheless unambiguous: original principal roots are negated on
E_rho and unchanged elsewhere. The boundary has source measure zero,
so its final basepoint integral is well defined. This is a comparison
allocation, not a substitute for the actual moving-sphere continuation.

Write S_sigma,E for the original layer restricted to E_rho, with its
unchanged actual q_D^sigma, and C_E=S_+,E+S_-,E. Since
Phi_sigma(-r)=-Phi_-sigma(r), the allocation's final total germ at the
original b=rho basepoint is exactly

    U_alloc^sigma=U_phys^sigma+C_E q_D^sigma.          (L4)

The actual continued germ is U_phys^sigma. Hence the FULL contact
correction required by this comparison is

    R_contact^sigma=-C_E q_D^sigma.                  (L5)

This does not set an unknown remainder to zero. It determines the
nonzero correction by comparing an actual complete source transport
with a precisely defined, incomplete fixed-source root allocation.
In particular R_contact has not been assigned to an entire J class.

## 3. The correction is represented by the SAME real shell e

Take a small positive real tubular height h over closure(E_rho), inside
the actual shell Omega=K minus closure(D). Let W_E be this FULL collar,
with top T_E and lateral side L_E, oriented as its outer boundary:

    boundary W_E=T_E+L_E-E_rho.                      (L6)

Every source on T_E and L_E lies in actual real fluid, with BOTH traces
of the same shell e=U_sigma supplied. Choose h sufficiently small so
the entire compact collar and the base target neighborhood have a
uniform principal-root gap. This is possible because the base b=rho
lies in the strict support tube and the original compact wall has a
positive gap there. No unknown contact trace is used on the side.

For a kernel F define I_S^F[f]=int_S(f partial_nu F-F partial_nu f).
Apply the complete closed Green identity on W_E to each of Phi_+ and
Phi_-, then add. The actual zero D wall gives

    I_(T_E+L_E)^C[e]=I_E^C[e]=-C_E q_D^sigma
                     =R_contact^sigma.             (L7)

Here C=Phi_++Phi_-, with both roots normalized from the base gap.
Thus the correction is an ACTUAL full two-layer top-and-side period,
not merely a name for a residual. The source field on each face is e
from the SAME physical shell. Its top and lateral sides cannot be
dropped. No new source controllability premise has entered.

For the scattered source label s=e-p_sigma the exact equation is

    R_contact^sigma=I_(T_E+L_E)^C[s]+I_E^C[p_sigma].  (L8)

The second term is the original coefficient-one PLANE CHARGE, with
both of its traces. It follows by applying the same collar identity
to p_sigma, and is generally nonzero for this open cap. Thus neither
the open side nor the plane term is erased in the comparison.

## 4. Regular test: projected chain versus root-weighted chain

Fix ANY regular entire Helmholtz test jcal_lm with the normalization
of001-003, and set

    mu_E,lm^sigma=int_E jcal_lm q_D^sigma.

The same real collar, with beta[f]=f d_nu jcal-jcal d_nu f, gives

    B_(T_E+L_E)[e]=-mu_E,lm^sigma,                    (L9)
    B_(T_E+L_E)[s]=-mu_E,lm^sigma-B_E[p_sigma].

To write(L7) with the ONE sigma kernel on its two-sheet root cover,
take T_E+L_E on the positive root with its stated orientation and a
second copy on the negative root with the OPPOSITE orientation. This
is because Phi_sigma(-r)=-Phi_-sigma(r). The projected chain cancels;
its root-weighted regular-test pairing is

    (+1)B_(T_E+L_E)[e]+(-1)(-B_(T_E+L_E)[e])
          =-2 mu_E,lm^sigma.                         (L10)

Each sheet copy has its actual boundary over boundary(E_rho); it is
not individually a closed far component. Equation(L10) retains its
root multiplicity. Regularity of jcal does not delete this Green
representation multiplicity. The real collar and its E contact face
pay the seams in(L7), rather than assuming each open component closed.

The complete moving-sphere system of section1 has unchanged regular
period -mu_lm^sigma (outer S_L gives -mu_lm, local sphere gives0).
Equation(L10) is the explicit additional contact term when comparing
that system to the partial root allocation, not a new total period.

## 5. Actual full far comparison and non-entire status

The correction(L5), already identified as a germ in T_A, has the fixed
compact real-cap representation -C_E q_D. Continue through T_A to a
real point on its supporting side and then through the real complement
of the cap. This gives its complete real far collar, both differentiated
traces and every angular mode. It uses a fixed actual source formula;
no assertion about a new Q-contained far path is made.

With the original sigma convention the unwanted h_l^(-sigma) radial
coefficients on the complete collar are

    b_bad,lm(U_alloc)= -sigma i kappa mu_E,lm^sigma,
    b_bad,lm(R_contact)=+sigma i kappa mu_E,lm^sigma,
    b_bad,lm(U_actual)=0.                             (L11)

The corresponding DtN defects are -2 mu_E,lm/(R^2 h_l^sigma),
+2 mu_E,lm/(R^2 h_l^sigma), and0. These use the already calibrated
Wronskian, not a new calibration. The physical part has its original
outgoing coefficient, and the compensating parts cancel in ALL modes.
On the WHOLE real K wall, the same identified allocation has trace
C_E q_D and the correction has trace -C_E q_D; their normal traces
are the opposite derivatives. Their sum restores the physical zero
wall and its original q_K. This is a complete comparison, not an
assumed zero trace for U_alloc alone.

The sequence mu_E,lm is not identically zero. If it were, the outgoing
single layer with density 1_E q_D would have zero full far field, hence
would be zero on the connected complement of this compact source patch.
That complement is connected: the patch lies in one real disk chart
and cannot close a separating surface; paths can pass around its edge.
The distributional equation for the single layer then forces
1_E q_D=0. But the actual q_D cannot vanish on the open patch E along
with the zero Dirichlet trace: extension by zero across that smooth
wall gives a distributional Helmholtz solution, interior analyticity
and uniqueness force U_sigma=0 in the connected fluid, contradicting
its original unit incident plane plus the prescribed radiation. This
argument includes interior resonances and does not assume a simple
shell eigenvalue.

Likewise the real physical extension of C_E q_D is not entire: its
distributional Helmholtz source is -2(1_E q_D) delta_GammaD, nonzero.
If it agreed with an entire Helmholtz function, analytic uniqueness on
the connected real source complement and local integrability would
give a zero distributional source, a contradiction. Thus C143007
cannot be applied to R_contact as an entire bounded correction.

## 6. Exact two-wall comparison and the first open arrow

The SAME shell e still gives only

    mu_E,lm^sigma+mu_(GammaD minus E),lm^sigma
        =mu_K,lm^sigma.                              (L12)

Together with(L9), this includes the top, lateral side, complementary
D wall, complete K wall and original plane term(L8). It does not imply
mu_E,lm=0. In particular the nonzero defect of the partial allocation
is canceled by a nonzero, explicitly represented extra source period.
The local Q loop supplies a new actual contact-correction calculation,
but it yields NO nonautomatic incident-period obstruction on the pair.

This is therefore the concrete failure equation for attempting to turn
the newly paid source crossing directly into a zero-error root loop:

    formal partial-root defect + actual contact period =0,
    with R_contact=-C_E q_D !=0, not R_contact=0.       (L13)

The first open arrow remains a further actual Q continuation/return
whose complete extra source periods are constrained independently by
the two zero walls or another physical input. Repeating this local
identity cannot produce that input. The whole-Q connection is not
claimed. Correctness: author derivation. Novelty: this new local
source-patch comparison for011's actual Q loop, not a global novelty
claim. State increment: explicit nonzero contact compensation, all
root multiplicities, real-shell faces, plane charge and full far
comparison. T_QN contribution: a paid failure/transport diagnostic,
not an excluded original competitor.


---

Complete source: DERIVATION_015_ENLARGED_ENVELOPE_AND_COMPLETE_RETURN.md
# Actual return from the new Q crossing and its enlarged source envelope

AUTHOR_RESEARCH, outside review002. This pays the proposed imaginary
contraction with an actual overlap argument. Its limitation is explicit:
it produces the physical return and extends the old period law; it does
not produce a nonphysical Q-zero return or a new incoming obstruction.

## 1. Quantitative contraction inside paid domains

Let Y_*=R_*+i I_* be009's supported endpoint, |I_*|=B>0,
R_*=A+B nu, I_*=B t. By review002's now proved endpoint statement,
both actual fields have compatible full germs on a complex ball
B_C(Y_*,R_g). Shrink R_g so that R_g<B and Re z_n stays positive there.
Choose

    lambda0=1-R_g/(4B),  0<d<R_g/32,
    B_d=B_C(Y_*,d), H_lambda(Y)=Re Y+i lambda Im Y.

For Y in B_d and lambda0<=lambda<=1,

    |H_lambda Y-Y_*| <= d+(1-lambda)B < R_g/2.        (C1)

For 0<=lambda<=lambda0, the support-tube inequality is uniform:

    Re z_n(H_lambda Y)-|Im z_t(H_lambda Y)|
        >= B(1-lambda)-2d >= R_g/4-2d>0.             (C2)

Here z_t denotes both tangential coordinates, and the fixed origin is A.
Thus every contracted point is either in the known full endpoint ball
or in the original physical support tube T_A subset A0. This pays a
whole smaller BALL of targets and their full trace neighborhoods, not
only the central path. For sufficiently small epsilon the new actual
Q target Y_epsilon from012 lies in B_d.

## 2. Actual field-label matching on ALL needed overlaps

Set E=A0 union union_(0<lambda<=1) H_lambda(B_d). This is open, since
H_lambda is an invertible real linear map for lambda>0; the real end
is already in A0. It is invariant under every H_s, 0<=s<=1, and H_0(E)
lies in the real fluid G_D. Formula(C2) pays the physical label for the
low-lambda part; formula(C1) pays the full endpoint label for the rest.

Their overlap is not assigned a label by fiat. For any point
Z=H_lambda(Y) that also lies in A0 with lambda>=lambda0, contract Z
further to H_lambda0(Y). The entire segment remains in A0 because
shrinking an empty incidence disk keeps it empty; its real center is
unchanged and in fluid. By(C1) it remains inside the known full germ
ball. Its final portion is in T_A, where the two FULL fields already
agree. The identity theorem along this compact path of overlapping
open germs proves equality at Z, including all derivatives. This
argument works for every such overlap point, even without assuming
that the full ball's intersection with A0 is connected.

Thus E has a single holomorphic label for each actual U_sigma and the
unchanged plane. For the old A=A0 union A1, form A_new=A union E.
The same H_s preserves both A and E. If Z is in their intersection,
the complete contraction stays in that intersection and reaches real
fluid, where the labels agree. Propagating that identity back proves
that the two labels glue on EVERY overlap component. Hence A_new is
an actual single-valued source domain retracting onto G_D. The new Q
targets with real-source incidences belong to it, by012 and(C1).

## 3. Complete physical return and whole-wall comparison

For the compact target path H_lambda(Y_epsilon), choose one sufficiently
small sphere radius so that each full complex ball about that path is
in A_new. Use inward-oriented spheres with the positive radial root
and the SAME source fields. A finite cover identifies the complete
Green representations and both traces along this whole path. Keep a
large physical outer cap S_L; choose L with a uniform positive real
kernel gap for all these bounded targets. Its full period is -p_sigma.
Thus the total/scattered plane accounting is exactly as in004.

The real projection X_epsilon is in real fluid by(C2). Choose a small
real sphere there, and an outward parallel wall Gamma_Dh within K,
disjoint from that sphere. The FULL real filling is

    W=B_L minus (closure(D_h) union closure(B_a(X_epsilon))),
    boundary W=S_L-S_a(X_epsilon)-Gamma_Dh.

All hidden fluid, topological components of the material wall and both
traces of the SAME e are included. The full Green identity gives the
same physical exterior field p_sigma-S_sigma q_D^sigma. Its extension
to the whole exterior of K, a complete far spherical collar, both
traces and every angular mode is exactly the fixed physical source
formula. The unwanted radiation and DtN defects are zero. On the
complete K wall the two traces are (0,q_K^sigma). No part of this last
real filling is a new calibration or a new zero-wall theorem; it is
004 instantiated at the now genuinely reachable new Q target.

The path from Y_epsilon to its real projection is generally OFF Q.
Its zero value on the initial Q patch does not propagate as zero along
that path. The returned zero K wall follows from full identification
with the physical field, not preservation of zero on an arbitrary path.

## 4. Exact enlarged period law and its limitation

For every compact closed integer-oriented two-chain Z in A_new and
every regular entire Helmholtz test psi, closedness of beta[U_sigma]
and the explicit contraction give

    B_Z[U_sigma]=B_Z[s_sigma]
       =-n(Z) int_GammaD psi q_D^sigma,
    B_Z[p_sigma]=0.                                  (C3)

Here n(Z) is the ordinary real winding after retraction to G_D. This
uses the SAME real exterior topology and complete wall as003; its only
new premise is the proved actual extension and overlap in sections1-2.
It is not a classification of arbitrary source labels or of paths
departing A_new.014's contact correction has two open root pieces and
their complete collar seams; (C3) does not remove its weighted period.

Thus the new crossing now has a complete off-Q physical return and
an enlarged retracting source domain. Neither supplies a genuinely
different returned source field with the original full K zero wall.
The first open arrow is a useful NONLOCAL Q-contained continuation
outside this presently single-valued physical envelope, or another
nonautomatic paired-wall relation. One must not equate pointwise root
monodromy with source-field monodromy. No unknown R is zeroed.

Dependencies: review002 exact endpoint candidate and012 crossing;
review001's actual A/retraction and004 complete return; original C048/
C143002 physical foundation. Every new gluing and clearance estimate
is supplied above. Reproduction consists of(C1)-(C2), the overlap path,
the full real filling, and the closed-form Stokes identity(C3).


---

Complete source: APPENDIX_016_CAP_SOURCE_DISTRIBUTIONS.md
# Cap-source topology and distribution interpretation for014

AUTHOR_RESEARCH. This is a proof-detail appendix for014, not a separate
target advance. It is supplied in the proposed review003 packet.

The cap E_rho has compact closure in a single smooth graph chart
v=A-f(eta,xi)nu+eta t+xi l. Extend f smoothly with compact support in
the (eta,xi) plane, agreeing near that closure. The global real
diffeomorphism (x_n,eta,xi)->(x_n+f(eta,xi),eta,xi) maps the cap into a
bounded subset of a plane. The complement of ANY closed bounded subset
of that plane is path connected: points off the plane can move within
their half spaces and cross the plane outside a containing disk, and
points on the plane outside the set can first move normally. Pulling
back proves connectedness of R3 minus closure(E_rho), without assuming
the cap bounds a material component or invoking a spectral restriction.

Let g=1_E q_D^sigma, regarded as a bounded compactly supported density
on the original smooth wall and zero on its complement. Its layer
potential has the distributional meaning

    (Delta+kappa^2)S_sigma g=-g delta_GammaD,
    (Delta+kappa^2)(S_++S_-)g=-2g delta_GammaD.          (A1)

These identities follow by testing the fundamental solution equation
and interchanging absolutely locally integrable integrals. Near a
smooth compact surface chart, the integral of 1/|x-v| is uniformly
bounded, as seen by comparison with int_0^d r/sqrt(r^2+h^2) dr plus
the regular part. The bounded density therefore gives locally bounded
potentials and in particular L1_loc representatives; an edge of E
does not add a new distributional source to(A1).

The same potentials have the usual local H1 interpretation. One way
to verify the required starting class is that g delta_GammaD belongs
to H^-1 on every bounded real chart, by the H1 trace inequality and
g in L2(GammaD). Local constant-coefficient elliptic regularity applied
to(A1) and the already locally bounded potential yields H1_loc.
Equivalently the weak single-layer solution constructed by that trace
functional differs locally from the integral by a distributional
homogeneous Helmholtz solution, which is smooth. Only this fixed
local Sobolev assertion is used; no moving-domain uniform estimate
or analytic density assumption is present.

If all regular Helmholtz moments of g vanish, the complete outgoing
far expansion gives zero far field. Fixed exterior Rellich gives zero
outside a large sphere; real analytic uniqueness on the connected
cap complement gives zero everywhere off the cap. Since the integral
is L1_loc and the cap has three-dimensional measure zero, it is the
zero distribution everywhere. Equation(A1) then forces g=0. There
is no hidden eigenfunction supported in an enclosed material volume,
because a cap has no such complementary component.

Finally g is not zero: if q_D^sigma vanished on the open cap E, both
actual Cauchy data of U_sigma on that D wall patch would vanish. Extend
U_sigma by zero into the adjacent material locally. Green's formula
and the two zero traces show that this extension solves Helmholtz
distributionally without a boundary delta or its derivative. Interior
analyticity of constant-coefficient Helmholtz then forces it to vanish
in a full neighborhood, and uniqueness in the connected physical fluid
forces U_sigma=0 there. That contradicts the coefficient-one original
plane and its outgoing (or full-sharp incoming) scattering condition.
This closes the nonzero-moment and non-entire claims in014 exactly.

