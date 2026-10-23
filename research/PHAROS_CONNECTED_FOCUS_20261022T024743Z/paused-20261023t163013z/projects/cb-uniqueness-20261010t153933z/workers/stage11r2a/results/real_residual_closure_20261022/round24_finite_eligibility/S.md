# A source-defined finite corridor with complete physical first return

execution_backend: PHAROS. Worker stage11r2a, R24.
Status: AUTHOR_UNVERIFIED. This is one proposed whole consumer, not an
accepted fact. No native submission is authorized in this round.

## 1. Quantifiers, before the construction

The assertion below has precisely two parts. There are fixed physical data,
a source-defined marked geometric class G, a static predicate E, and a
specified physical controller T such that:

1. MODULE: for every x in G satisfying E(x), T supplies the stated finite
   complete physical path, a fixed-factor net decrease, all its costs, and
   T(x) in G. Every hypothesis of this module is listed below.
2. FIRST RETURN: the actual initial state x0 satisfies those hypotheses,
   and x1=T(x0) satisfies the SAME hypotheses, including E(x1). Thus the
   very same module can be invoked at x1, with its own original residual.

The assertion is NOT `for every x in G with E(x), E(T(x))`. No return reserve
is a hypothesis of MODULE. The conclusion about x1 is an additional proved
statement about the specified actual initial instance. In fact T(x1) fails
the scalar guard E. If “next H” is instead required to mean a theorem with
universal eligible-output conclusion, that stronger assertion is not proved
here and is excluded for this particular small corridor by its positive
floor. This distinction is part of the statement, not a later qualification.

## 2. Physical data and the two accepted inputs

Fix k>0 and d in S², and p(x)=exp(ik d·x) with coefficient exactly one.
A legal material is a nonempty bounded path-connected open set with compact,
connected, embedded, one-sided C∞ complete boundary and connected own
exterior. For each material E, U_E=p+s_E is its actual complete sound-soft
total field on G_E=R³\closure(E), solving (Δ+k²)U_E=0, with zero full wall
trace and outgoing s_E. For an outgoing v define its full complex FF4 by
v(rω)=exp(ikr)F_v(ω)/(4πr)+O(r^-2).

Use the fixed real Hilbert observation norm

    ||v||_X² = ||v||_H²(50/k<|x|<52/k)² + ||F_v||_H²(S²)².       (S1)

Y+ has the annulus 46/k<|x|<54/k and the identical FF4 term. H² is the
sum of the L² derivative norms through order two, using covariant angular
derivatives on S² and its ordinary area. All paths are supported inside
|x|<44/k; the full outgoing weak sphere is |x|=45/k. No continuation of
a changed outer field through its wall is used.

The predecessors are fact_id affc6ad13adab66d, at its full finite-family
scope, and fact_id 9c6765dbbdd8695f, at its actual C6-to-C1 conormal scope.
The latter's generic uniqueness conclusions are not used. All enlargements
and the target/controller estimate in this manuscript are proved inline.
No R21, R39, R40, N50, N51 or advice entry is a mathematical predecessor.

Fix ONE of affc's finite constructions, with its already chosen n, m=n²,
positive h*, original routes, rounding, six protected cavity controls, and
t*=h*³exp(-μ/h*), where μ² is the first Dirichlet eigenvalue of the unit
disk. None is changed in this theorem. In the frame e3=d put
R0=32/k, a0=8/k, B0={(sqrt(x1²+x2²)-R0)²+x3²<a0²}. Let δ>0 and
C={(sqrt(x1²+x2²)-R0)²+x3²<(a0-δ)²} be its accepted inner housing,
Γ=∂C. Let V=U_C, W be the accepted continuation of U_B0 to G_C,
g=W|Γ, P the complete outgoing Poisson operator, and
K_y(x)=∂ν_C,x P_y(x) off the diagonal. Thus W=V+Pg.
The continuation W is used only to define fixed source data.

Here is a precise summary of the source and physical data retained from
affc. The final finite endpoint list is (y_p)_(p=1)^m, with real nonzero
rows r_p in R³, one feedback row, two compensating rows p±, and one far
row w. All endpoints and directions are fixed. Write c0=(1,i,0)^T and

    H(σ)c=Σ_p P_y_p σ_p r_p^T c,
    F(σ)=H(σ)^∞,  G(σ)=F(σ)*F(σ),  b(σ)=4πF(σ)(-d),
    ρ(σ)=-Im(c0* b(σ))/(k||F(σ)c0||²).                         (S2)

The infinity superscript is ordinary far field, i.e. FF4 divided by 4π.
All three columns, the full Gram, and all angular data are retained.
For these real Poisson columns the accepted Green identity makes G real
symmetric; all positive real strength changes retain this property.
The source-defined center curve σ0(τ), 0≤τ≤1, has σ0,w=1+τ,
σ0,p±=1+x±(τ), and all other strengths one. The real x± are the unique
small solutions of

    q_C(y*)/ρ(σ0(τ))
     +Σ_(p≠feedback) σ0,p(τ)(r_p1+i r_p2)K_y_p(y*)
        =-ζ/(2π e_src³),     q_C=∂ν_C V, e_src=(2π/n)³/k.     (S3)

The nonzero feedback ζ, y*, and all rows were selected once in affc.
Let dτ=b(σ0(τ))/ρ(σ0(τ))+ikG(σ0(τ))c0. The associated real symmetric
matrix A0(τ) has columns A0e1=Re dτ and A0e2=Im dτ, entries
A0,13=Re dτ,3, A0,23=Im dτ,3, and A0,33=0. The optical identity in
affc gives Re dτ,2=Im dτ,1, so these prescriptions are consistent.
Consequently (A0-ikG)ρc0=b. These are source formulas, not a list of
physical states selected by successful residual reductions.

Let K be affc's independent compact positive-strength/symmetric-matrix
box. It contains the center curve with positive transverse margin κK>0;
G≥gK I>0 there. For ξ=(σ,A) in K set

    β_p(σ)=β_p(1)+μ^-1 log σ_p,
    c(ξ)=(A-ikG(σ))^-1 b(σ),
    q_src,ξ=q_C+Σ_p σ_p(r_p^T c(ξ))K_y_p.                      (S4)

Here β_p(1) is the original fixed logarithmic radius parameter, not a
new endpoint choice. Dξ is the literal rounded material with radii
ℓ_p h*[1+h*β_p(σ)] and the unique same six-control root u_h*(ξ)
satisfying Re Z(h*,β(σ),u_h*(ξ))=t*²A. The complete Schur matrix Z
and its three moment lifts retain the entire infinite complement, as in
affc. Every field here and below is solved for the same original p.
Put Dτ=D_(σ0(τ),A0(τ)).

For completeness the leading source field used to fix the scale of the
test has the following exact definition. Parameterize Γ by
Y(θ,φ)=((R0+(a0-δ)cosθ)cosφ,(R0+(a0-δ)cosθ)sinφ,(a0-δ)sinθ),
with area density J(θ)=(a0-δ)(R0+(a0-δ)cosθ), and put
f=(Re g,Im g,cosφ), H0=(Pf1,Pf2,Pf3), F0=H0^∞,
E0=||F0c0||². The accepted θ* used for y*=Y(θ*,0) satisfies
Im(conj(g(θ*))g'(θ*))≠0 and g(θ*+π)≠0. Let
ybar=Y(θ*+π,π), fbar=f(θ*+π,π),
Dlead=J(θ*+π)P_ybar fbar^T, Flead=Dlead^∞,
blead=4πFlead(-d), and

    rlead=[-Im(c0*blead)-2k Re〈F0c0,Flead c0〉]/(kE0),
    L=Dlead c0+rlead Pg,  Λ=(2π/n)²L,  M=||Λ||_X>0.

The inner product in this source formula is ordinary far-field L²(S²).
Affc proves its nonvanishing and the complete passively rescaled estimate

    sup_(0≤τ≤1)||U_B0-U_Dτ-(1-τ)Λ||_X≤M/32.                   (S5)

It supplies source-free positive-index charts Ψτ on |z|≤2r_s, common
positive λ*=min λτ and λ^*=max λτ, and r_s<1, with

    Qτ(z)=q_Dτ(Ψτ(z))=λτ(z1+i z2)+Eτ(z),
    ||Eτ||∞≤λτ r_s/16,  ||DEτ||∞≤λτ/16 on |z|≤r_s.          (S6)

The source q_src,ξ0 has the stronger 1/32 derivative/value bounds on
the corresponding disks. All these disks and their enlargements stay
separated from all mouths and six-control supports. It also supplies
complete finite-order family geometry/inverse bounds and a norm-one real
functional ℓ with

    ℓ(U_B0-U_Dξ)≥3d_n/4,  d_n>0, for every ξ in K.            (S7)

Here d_n is the distance of Pg from the real span of ALL final P_y_p and
iP_y_p in X. Thus (S7) is not a three-column truncation.

## 3. Independent enlarged input format

The proof constructs constants δp,δa>0 BEFORE applying T. They are explicit
minima of the source, operator, chart, geometry and residual inequalities
in P§6 and PARAMETER_LEDGER.json. They depend on the frozen instance, not
on an observed successful update.

A marked state x consists of τ∈[0,1], z=(v,E_A) with v in R^m,
v_w=0, E_A real symmetric, |v|+||E_A||<δp, and two real smooth ambient
displacements bD,bB compactly supported in |x|<44/k with

    ||bD||_C6+||bB||_C6<δa.                                  (S8)

Set σ=σ0(τ)+v, A=A0(τ)+E_A, ΦD=I+bD, ΦB=I+bB, and

    D(x)=ΦD(Dξ),    B(x)=ΦB(B0),    R(x)=U_B(x)-U_D(x).         (S9)

The complete nominal parameters and actual ambient description are retained
as input data; T does not refit τ or relabel A from a successful output.
G is exactly this class of marked states, with the actual fields uniquely
determined by (S9). In particular it contains genuine neighborhoods in
all complete-wall smooth directions, not just the nominal curve.

This is a FINITE-SEMINORM branch from the start. Each input records
N_j=2+||bD||_C^(j+6)+||bB||_C^(j+6), j≥0. Bounds for every fixed j
are functions of finitely many N_l and frozen data, with the exact recursions
in P. There is no prescribed factorial growth or global Gevrey assertion.
There is also no fixed sequence of high-order caps that could force an
arbitrary smooth wall direction to vanish. No phase carrier is used; this
class is not advertised as an R18/R21/R40 local-Gevrey input class.

Nominal u_h*(ξ) is recorded. After ΦD the actual physical Schur matrix,
moments, lifts, complementary field, load, far-field Gram, and whole
operator are recomputed. In general its real Schur part is NOT t*²A.
This is an off-root physical convention, not an uncharged retuning.

## 4. Entire candidate conclusion

The proof asserts the following for this ONE fixed instance.

(a) Every state of G has legal strictly separated complete materials, with
uniform positive channel, reach, support and observation bounds. The full
weak inverses of both actual bodies and every required higher finite-order
estimate are derived from the physical input inequalities. Their constants
may be very large as functions of the fixed h*.

The FULL coefficient c(ξ) in (S4), rather than ρc0 away from the center,
satisfies proved source-chart margins on the whole parameter tube. The
actual q_D and q_B come from the actual outgoing problems. On ΦD∘Ψτ,
actual q_D obeys (S6) with 1/12 replacing 1/16. It has one transverse
zero, smallest chart singular value ≥11λ*/12, and winding +1 with
∂angle arg q_D≥1/2 on r_s/2≤|z|≤r_s. Its new inverse chart exists on
|w|<ρq:=λ*r_s/4. Physical area, reciprocal area, all finite inverse
jets, and supported real mean transport on ρq/4<|w|<ρq/2 are paid.

(b) The physical input bounds imply the uniform target estimate

    ||R(x)-(1-τ)Λ||_X≤15M/448 < M/28,   x∈G.                 (S10)

This estimate is derived, not an additional feasibility assumption.
The ambient infinite-dimensional neighborhoods are controlled by operator
estimates, not by a compactness assertion about those neighborhoods.

Define the STATIC input predicate

    E(x): x∈G,  2/9≤a:=1-τ≤1,
          ||R(x)-aΛ||_X≤M/28.                                (S11)

The last condition is checkable on the current field and follows from
(S8) and the source/physical inequalities. It does not ask whether any
future update succeeds. C, the eligible input class, is {x∈G:E(x)}.

(c) For EVERY x∈C, let τ+=1-(1-τ)/4 and follow the monotone segment
τ(t)=τ+t(τ+-τ), 0≤t≤1, keeping z,bD,bB fixed. Use at every time the
literal rounded domain D_(σ0(τ(t))+v,A0(τ(t))+E_A), its same six roots,
and its actual ambient image. This defines T and its physical path.
Every source, mouth, rounding region and knob is included. Then

    ||R(Tx)||_X≤(23/47)||R(x)||_X < ||R(x)||_X/2,
    max_t ||R(x(t))||_X≤(65/47)||R(x)||_X.                     (S12)

Every comparison is with the original residual of x, before any operation.
All fixed C^j velocity, cumulative ambient displacement/inverse, full root,
moment, field, normal graph and regraph costs have the explicit finite
upper bounds in P§7. The output is in G with the same z,bD,bB and N_j,
new τ+, recomputed actual fields, q charts, areas and tuning data. No scale,
norm, source endpoint, channel count or cavity is reselected.

The permitted ordinary-control format additionally admits smooth time
dependent bD(t),bB(t) satisfying (S8) throughout, with their stated finite
supremum and integrated derivative seminorms. The same conclusions hold
when these inputs accompany the same monotone τ segment; all extra costs
are charged. In particular no housing, inner-wall or outer-wall open patch
is forbidden to move. The selected T uses the zero such extra input.
No exit to an exact-root neighborhood is inferred from this local allowance.

(d) Let x0=(τ=0,z=0,bD=bB=0). This is the original affc physical pair,
without preprocessing. Its actual first output is x1=(τ=3/4,0,0,0).
Both satisfy EVERY hypothesis of (a)–(c) in the same input format and with
the same fixed constants; the lower scalar-guard slack at x1 is 1/36.
Their actual conormal/support/tuning/operator data are those of their own
solutions. Therefore invocation of the whole MODULE at x1 is justified,
giving x2=(τ=15/16,0,0,0) with the same cost and contraction conclusions.
This is MODULE plus the particular FIRST RETURN of §1.

(e) The class retains the quantitative floor

    ℓ(R(x))≥5d_n/8>0 for all x∈G.                            (S13)

The x2 above is in G but not C, since a2=1/16<2/9. Under this controller,
E(Tx) would require a≥8/9. That stronger reserve is neither assumed in
MODULE nor claimed at x1. The theorem therefore asserts no universally
eligible successor, no paid later controller switch, no infinite invariant
iteration, no summable costs and no exact equal-FF4 pair. A universal
fixed-fraction selfmap in G would contradict (S13).

The new mathematical content submitted for later independent review is
the integrated physical-input-to-target implication on this enlarged class,
its complete finite-seminorm controller, and its actual first-return check.
The accepted two decreases themselves are not being resubmitted as new work.
