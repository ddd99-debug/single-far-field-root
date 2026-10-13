# The full adjoint phase defect and its retained radiation source

Stage11 N, controlled round02. Execution backend: PHAROS.
AUTHOR DERIVATION / UNVERIFIED. No fact_submit or independent review.
Classification: NEW_IDENTITY and NECESSARY_CONSTRAINT; no scoped pair
exclusion and no general N/CB proof candidate.

The kernel sign calculation in Section 2 overlaps the main's exposed
18:05UTC advice. It is checked here, not claimed as an independent new
source theorem. The carrying increment is the complete regularized
quotient source in Sections 3--4, its full-shell limit, the undivided
fourth-order interface defect in Section 5, and the original-source
translation test in Section 7. All these are parts of one author
calculation, not separately established facts.

## 1. Original pair, signs, and the actual adjoint

Fix the same arbitrary k>0 and d in S^2 before choosing the original
strictly nested CB obstacles D_- and D_+. Their materials, complete
smooth embedded one-sided boundaries Gamma_- and Gamma_+, and own
exteriors are connected, and closure(D_-) is compactly contained in
D_+. Assume the complete complex FF4 far fields for the coefficient-one
plane p(x)=exp(ik d.x) agree. Use accepted fact ccec61f8b1a236b2:

    Omega=D_+ minus closure(D_-), L=Delta+k^2,
    U=U_-[p], q=partial_nu- U, r=partial_nu+ U,
    LU=0 in G_-, U=0 on both complete original walls.

Both nu normals point from their respective material into its fluid.
The shell normals are -nu_- and nu_+. No material PDE extension is
made. U is smooth on closure(Omega), and its actual continuation across
Gamma_+ lies in G_-. The outgoing inner Dirichlet Green function G has
L_z G(z,x)=-delta_x. Write P(x,y)=partial_nu_y G(x,y) for y on Gamma_-.

For a smooth complex outer multiplier lambda define

    Z(z)=integral_Gamma+ G(z,x) conjugate(lambda(x)) dS_x,
    W=i Z, tau=i conjugate(lambda),
    w=W|Gamma+, s=partial_nu- W,
    zeta_s=partial_nu+ W|shell, zeta_e=partial_nu+ W|exterior.

These are actual Green potentials; no density is chosen independently
of the multiplier. The complete equations are

    LW=-tau delta_Gamma+, W|Gamma-=0,
    zeta_e-zeta_s=-tau,
    K_lambda=Re(q partial_nu- Z)=Im(q s),
    C_lambda=Re(r conjugate(lambda))=Im(r tau).             (1.1)

Thus both real adjoint conditions mean Im(qs)=0 on the WHOLE inner
wall and Im(r tau)=0 on the WHOLE outer wall. In the requested smooth
phase family lambda=i r f with f real smooth on the whole Gamma_+,

    tau=f conjugate(r), W=W_f=integral G f conjugate(r),
    Z=-i W_f, K_lambda=Im(q partial_nu- W_f), C_lambda=0.  (1.2)

The scalar adjoint A*f of ccec is -K_lambda. This sign does not change
its kernel. Equations (1.1), rather than a division by r, remain the
definition at every zero. Every potential in this manuscript retains
the original outgoing inverse at the given real frequency.

Put c_k=k/(16 pi^2), and write F_W for the FF4 far field of W. The
accepted radiation identity, with these conjugations, is

    R(lambda)=c_k ||F_W||_2^2
             =-Im integral_Gamma+ tau conjugate(w)
             = Im integral_Gamma+ conjugate(tau) w.       (1.3)

For (1.2) this becomes R(f)=Im integral f r w. The shell flux
Im integral conjugate(w) zeta_s is zero because W is homogeneous
in Omega and has zero inner trace. The exterior flux is R(f), and
their difference is exactly the retained jump -f conjugate(r).
In particular zeta_s is not replaced by zeta_e in any formula below.

## 2. Complete radiation kernel and the failure of its local sign

Let H(x,y)=Im G(x,y). Accepted fact 9777c4cd61c4e2fd gives a smooth
real symmetric kernel on a compact fluid product, including the
diagonal, and its complete Green radiation factorization. For real f,
reciprocity G(x,y)=G(y,x) symmetrizes (1.3) to

    M(x,y)=Re(r(x) conjugate(r(y))) H(x,y),
    R(f)=double integral f(x)f(y)M(x,y).                   (2.1)

Indeed the symmetric part of r(x)conjugate(r(y)) is its real part,
so the real part of G cannot contribute to this imaginary quadratic.
The integrals use the complete original outer wall, without angular
or surface truncation.

For every real shell eigenfunction e, its zero extension to G_+ is
the potential integral G r_e, where r_e=partial_nu+ e. It is real,
so H r_e=0 throughout G_-. Apply this separately to Re U and Im U;
both belong to the full real shell eigenspace. It follows that

    H(Re r)=H(Im r)=0,
    integral M(x,y)dS_y=0,
    R(f)=-1/2 double integral M(x,y)(f(x)-f(y))^2.          (2.2)

This also keeps the forced mode f=1, W_1=conjugate(U) in Omega and
W_1=0 in G_+. It does not assert that this mode exhausts the kernel.

At every regular point r(x)!=0, M(x,x)=|r(x)|^2 H(x,x)>0.
To check strictness of H(x,x), use the factorization in 9777: zero
diagonal would make the far field of G(.,x) vanish. Rellich and
continuation on the connected punctured inner exterior would then
make that Green function zero off its pole, contradicting its
fundamental singularity. Thus M is positive on a product neighborhood
of such a diagonal point. The difference weight -M in (2.2) has a
strictly negative part. This is a definite failure of the proposed
nonnegative jump-weight proof, not a disproof of the adjoint theorem.

The actual inner equation is retained as

    T(y,x)=Im(q(y) P(x,y) conjugate(r(x))),
    K_lambda(y)=integral T(y,x)f(x)dS_x=0.                (2.3)

It too has zero row sum, since partial_nu- W_1=conjugate(q).
Neither zero-row-sum identity relates the quadratic M to the nullspace
of T. In particular (2.2) cannot discard its negative weight after
merely imposing (2.3). This overlaps the main's MAIN05 kernel advice.

## 3. Complete quotient equations and actual boundary limits

Write rho=|U|^2 and J=Im(conjugate(U)grad U). Then div J=0. Only on
the open set U!=0, put H_W=W/conjugate(U)=a+i b. Direct substitution
in LW=0 gives

    div(rho grad H_W)-2i J.grad H_W=0,
    div(rho grad a)+2 J.grad b=0,
    div(rho grad b)-2 J.grad a=0.                          (3.1)

Both coupling terms are present. On a patch with a local phase
theta=arg U, J=rho grad theta, but no global phase is used.

Let t be signed material-outward Fermi distance at either wall and
write the Euclidean Laplacian as

    Delta=partial_t^2+h(y,t)partial_t+Delta_{Gamma_t},
    h(y,t)=partial_t log(sqrt(det g_ab(y,t))).

Here g_ab is the complete metric on the parallel surfaces. If a
homogeneous field V has zero wall value and conormal v, its first
three coefficients are

    V=t v-t^2 h_0 v/2
       +t^3[(h_0^2-h_1-k^2)v-Delta_Gamma v]/6+O(t^4),     (3.2)

where h_0=h(y,0), h_1=partial_t h(y,0). This follows by evaluating
LV=0 and its first t derivative; the normal derivative of the
tangential operator acts on the identically zero wall value and
therefore contributes zero at this order, rather than being omitted.

At a regular inner patch q!=0, (1.1) gives s=mu conjugate(q) for a
real smooth local mu. Dividing the two expansions (3.2) ONLY there,

    H_W=mu-t^2[Delta_Gamma mu
                  +2 grad_Gamma(log conjugate(q)).grad_Gamma mu]/6
                +O(t^3),
    b=t^2 j_q.grad_Gamma mu/(3|q|^2)+O(t^3),
    j_q=Im(conjugate(q)grad_Gamma q).                      (3.3)

The logarithmic derivative means grad conjugate(q)/conjugate(q),
not a chosen global logarithm. Thus a|Gamma-=mu, b|Gamma-=0,
partial_t a=partial_t b=0 there, but the imaginary second normal
coefficient need not be zero. The undivided inner formula remains
valid at all q zeros in Section 5. No global smooth mu is assumed.

At a regular outer patch r!=0, define B=w/conjugate(r). Using the
same actual coordinate t on both sides,

    H_W^{s,e}=B/t+A_{s,e}+O(t),
    A_{s,e}=zeta_{s,e}/conjugate(r)+h_0 B/2.               (3.4)

In the scalar family, A_e-A_s=-f. More generally Im(r tau)=0 makes
tau/conjugate(r) real locally, and A_e-A_s=-tau/conjugate(r).
The pole is common to both sides. Its imaginary residue is

    Im B=Im(rw)/|r|^2.                                   (3.5)

The outer adjoint condition controls the jump in the finite real
part, not this residue. It is not a zero trace condition on W.
The difference of the two normal jets has no linear-in-t term; in
the scalar family its next imaginary coefficient is

    Im(H_W^e-H_W^s)
            =-t^2 j_r.grad_Gamma f/(3|r|^2)+O(t^3),
    j_r=Im(conjugate(r)grad_Gamma r).                      (3.6)

Formula (3.6) is a comparison of one-sided jets, not an assumed
analytic continuation of arbitrary smooth f across the wall.

## 4. A global regularization with every zero retained

For epsilon>0 define on the complete closed shell

    S_epsilon=rho+epsilon^2,
    H_epsilon=UW/S_epsilon=a_epsilon+i b_epsilon.

These are smooth, single-valued expressions, including at every
interior zero, both wall-critical sets, and all shell resonances.
The exact source equation is

    div(S_epsilon grad H_epsilon)-2i J.grad H_epsilon
          =R_epsilon,
    R_epsilon=2 epsilon^2 div(W grad U/S_epsilon)
       =2 epsilon^2 [(grad U.grad W-k^2 UW)/S_epsilon
                       -W grad U.grad rho/S_epsilon^2].  (4.1)

The proof can be checked without dividing by U. The complex current
is exactly

    C_epsilon=S_epsilon grad H_epsilon-2i J H_epsilon
       =U grad W-W grad U
                  +2 epsilon^2 W grad U/S_epsilon.       (4.2)

Use grad rho+2iJ=2 conjugate(U)grad U and div J=0 to verify (4.2).
The first two terms have divergence zero inside Omega. Across the
outer source wall their normal jump is U(-tau)=0, so no unrecorded
surface delta is being removed. Expanding the last divergence gives
(4.1) using LU=0. Its real and imaginary equations are

    div(S_epsilon grad a_epsilon)+2 J.grad b_epsilon=Re R_epsilon,
    div(S_epsilon grad b_epsilon)-2 J.grad a_epsilon=Im R_epsilon.
                                                               (4.3)

The boundary data in this regularization are not homogeneous Cauchy
data at the outer wall:

    H_epsilon=0 on both walls,
    partial_nu- H_epsilon=0,
    partial_nu+ H_epsilon=r w/epsilon^2 on Gamma_+.        (4.4)

For a real smooth Phi on closure(Omega) with Phi|Gamma+=f, integrate
the last divergence in (4.1). Since W=0 on Gamma_- and S_epsilon is
epsilon^2 on both walls, the WHOLE-shell identity is

    integral_Omega Phi Im R_epsilon
       =2 Im integral_Gamma+ f r w
         -2 Im integral_Omega grad Phi.
                          (epsilon^2 W grad U/S_epsilon). (4.5)

No inner wall, interior nodal sheet, or critical point has been excised.
The last integrand is dominated by |grad Phi||W||grad U|. Its factor
epsilon^2/S_epsilon tends to zero off {U=0}; that set has zero volume,
as supplied by the actual-field geometry and regularization in accepted
a47c11bc04d476f2. Dominated convergence therefore gives

    lim_(epsilon->0) integral_Omega Phi Im R_epsilon=2R(f).
                                                               (4.6)

This limit is for the complete shell and the actual Green field.
It does not assert an absolute-measure limit of R_epsilon or omit
possible cancelling internal layers. The convergence in (4.6) follows
from the bounded current in (4.5), so it needs no pointwise quotient
bound near any zero.

Equally, (4.2) converges in L1(Omega) to U grad W-W grad U. Combining
(4.3)--(4.5), or directly applying the bilinear Green current, gives

    R(f)=-Im integral_Omega grad Phi.(U grad W-W grad U).  (4.7)

On {U!=0}, the imaginary current here is rho grad b-2aJ. This local
expression is used only as an interpretation of the global undivided
formula (4.7). The two limits are a balance: the regularized source
contributes 2R(f), and the limiting current-gradient term contributes
-R(f). Setting the source to zero would erase the quantity one wants
to prove zero.

For every epsilon the complete energy identity, obtained by multiplying
(4.1) by conjugate(H_epsilon), is

    integral S_epsilon(|grad a_epsilon|^2+|grad b_epsilon|^2)
       -2 integral J.(a_epsilon grad b_epsilon
                                      -b_epsilon grad a_epsilon)
          =-Re integral conjugate(H_epsilon) R_epsilon.   (4.8)

There is no boundary energy term because H_epsilon has zero trace.
The left side is also

    integral S_epsilon |grad H_epsilon-i(J/S_epsilon)H_epsilon|^2
        -integral (|J|^2/S_epsilon)|H_epsilon|^2.          (4.9)

Thus completing the square retains a negative potential and the full
source on the right. Equations (4.6) and (4.9) give the concrete defects
in two tempting nonnegative regularization arguments. Neither argument
has yet used the whole inner condition to control these terms.

There is an actual-source test of any assertion that (4.6)'s source
vanishes before that inner condition is used. Choose a nonzero real f
supported in a small proper regular patch of the actual Gamma_+.
Then lambda=i r f is nonzero with proper support. Accepted 9777 makes
R(f)>0, and (4.6) is strictly positive. This is a mathematical multiplier
test at the same hypothetical pair. It is not asserted to satisfy K=0,
and it constructs no physical counterpair.

## 5. Undivided phase product and the first defect on BOTH walls

Set eta=Im(UW)=Re(UZ). This is defined without any quotient. Suppose
both conditions (1.1) hold. Extend eta by zero through D_-. Then eta
and all its normal derivatives through order three match across the
inner wall. They also match across Gamma_+ between the shell and the
exterior. Tangential differentiation of these equalities shows that
the resulting piecewise smooth scalar is C^3 across the two interfaces.
Here and below a fourth derivative jump means the difference of its
one-sided smooth limits.

For the inner wall, with signed t increasing along nu_- and s as in
(1.1), the first nonzero possible coefficient is

    eta(y+t nu_-)=t^4 Im(grad_Gamma q.grad_Gamma s)/3+O(t^5),
    [partial_t^4 eta]_(fluid-material)
                  =8 Im(grad_Gamma q.grad_Gamma s).       (5.1)

To see the curvature cancellation explicitly, the t^2 coefficient is
Im(qs)=0; the t^3 coefficient is -h_0 Im(qs)=0. The t^4 coefficient
from (3.2), before using its zero real-phase factor, is

    (7h_0^2/12-h_1/3-k^2/3)Im(qs)
                   -Im(q Delta_Gamma s+s Delta_Gamma q)/6.

Since Delta_Gamma Im(qs)=0, this is
Im(grad_Gamma q.grad_Gamma s)/3. All terms containing h_0, h_1 and
k^2 multiply Im(qs) and vanish for the stated reason. On q!=0 this
reduces to j_q.grad mu/3, recovering (3.3); (5.1) itself is undivided.

For the outer wall retain both zeta_s and zeta_e. The jumps of W's
first three normal derivatives follow from its homogeneous equations
on the two sides:

    [W]=0, [W_t]=-tau, [W_tt]=h_0 tau,
    [W_ttt]=(h_1-h_0^2)tau+(Delta_Gamma+k^2)tau.           (5.2)

The derivative of Delta_{Gamma_t} acting on the common wall value w
cancels in the jump, while its action on [W_t] is exactly the displayed
Delta_Gamma tau. No normal geometric term has been set to zero.
For U use U=0, U_t=r, U_tt=-h_0 r and its third coefficient (3.2).
Then

    [eta]=[eta_t]=0,
    [eta_tt]=-2 Im(r tau)=0,
    [eta_ttt]=6h_0 Im(r tau)=0,
    [eta_tttt]=-8 Im(grad_Gamma r.grad_Gamma tau).          (5.3)

For the last equality the unreduced expression is

    (8h_1-14h_0^2+8k^2)Im(r tau)
                  +4 Im[r Delta_Gamma tau+tau Delta_Gamma r].

Because the WHOLE
outer equation makes Im(r tau) identically zero on that wall,
Delta_Gamma Im(r tau)=0 converts it to (5.3). In the smooth scalar
family this is the explicit source/current defect

    [eta_tttt]=-8 j_r.grad_Gamma f.                       (5.4)

An argument from homogeneous scalar fourth-order Cauchy data does not
apply. Away from the walls the actual product
has the SOURCED identity

    (Delta+2k^2)^2 eta=4 Im(Hess U:Hess W).                (5.5)

This follows by applying Delta twice to UW. Its right side is not a
function already proved zero or a nonnegative multiple of eta. The
C^3 matching introduces no surface delta in (5.5) for the piecewise
extension (zero in D_-). Here the right side means its classical
one-sided expressions, extended by zero in D_-, rather than an
unasserted continuation of either physical field through the material.
The matching does not remove that full volume term.
This is the exact first omitted source in a fourth-order Cauchy
argument, and (5.1),(5.4) locate its wall manifestation.

## 6. What the phase calculation can and cannot force

For the smooth scalar family, if eta is zero on ANY nonempty open
subset of Omega, then it is zero throughout Omega: U and W are real
analytic inside this connected shell, so their real-analytic product
has that continuation property. At the outer wall this gives
Im(rw)=0, by differentiating eta from the shell. Equation (1.3) then
makes R(f)=0, and outgoing uniqueness makes W=0 on the whole G_+.

Consequently a radiating scalar annihilator would have a nonzero
relative-phase defect in every open part of Omega and a nonzero
imaginary pole residue (3.5) somewhere on a regular outer patch.
It cannot have bounded quotient across every regular outer point:
boundedness would force w=0 there and then everywhere by continuity.
Likewise its local inner multiplier mu cannot be constant on any
nonempty regular inner patch. Otherwise W-c conjugate(U) has zero
Cauchy data there, hence is zero in Omega, making w and radiation zero.
These are necessary restrictions, not a proof that no such mode exists.

The implication does NOT reverse: a nonradiating complete-shell mode
can have a nonzero interior phase defect. The full nonradiating family
is the one classified by ccec, not just the forced constant. Writing
E_C for the entire complex Dirichlet eigenspace in Omega, it is

    E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                        Re(r r_e)=0 on Gamma_+}

for Z, with lambda=conjugate(r_e). In the scalar family W belongs to
the corresponding E_U of ccec, with r_W=f conjugate(r) and
Im(q q_W)=0. All multiplicities and smooth divisibility restrictions
are retained. No quotient proof may remove these modes by asserting
that every zero-radiation quotient is real or constant.

For context, even the original unshifted shell energy cannot be made
nonnegative just by discarding its full zero eigenspace. The accepted
amplitude regularization in a47 gives |U| in H_0^1 and

    integral(|grad |U||^2-k^2|U|^2)
                 =-integral_(U!=0) |J|^2/|U|^2<0.        (6.1)

Subtracting its L2 projection onto the COMPLETE shell eigenspace
leaves this form unchanged: every such eigenfunction has zero form
pairing with every H_0^1 test. The strict current input is already
accepted in a47; (6.1) is its elementary energy consequence, not a new
amplitude theorem. This guards against an unjustified positive shell
form in (4.8). It does not prove the sign of (4.8) on adjoint solutions.

## 7. A different direct test of K=0 with the original source

The following calculation uses actual outgoing shape derivative fields
rather than a sign assumption on the quotient. For real smooth h,g
in the complete matching domain ker B of ccec, let v_h have inner
trace -h q and outer trace -g r, with FF4 far field F_vh. The bilinear
Green identity for W and v_h, with the outer single-layer source,
gives

    integral_Gamma- h q s
                  =integral_Gamma+ f g |r|^2.             (7.1)

Its outgoing-outgoing sphere Wronskian is zero. The mixed conjugate
Green identity instead gives, with every FF4 constant retained,

    integral_Gamma- h conjugate(q)s
          -integral_Gamma+ f g conjugate(r)^2
          =-2i c_k integral_S2 F_W conjugate(F_vh).        (7.2)

At the inner boundary the fluid-normal Wronskian is
-h conjugate(q)s. The large-sphere Wronskian in the convention
W grad(conjugate(v_h))-conjugate(v_h)grad W is
-2ik/(16 pi^2) times the displayed far-field pairing. These determine
the signs in (7.2). The source pairs with conjugate(v_h), hence with
-g conjugate(r), rather than with -g r.

For the forced common translation by a constant real vector b_vec,

    h=b_vec.nu_-, g=b_vec.nu_+,
    v_h=ik(d.b_vec)U-b_vec.grad U,
    F_vh(theta)=ik(d-theta).b_vec F(theta),

where F is the common original far field. Thus (7.1)--(7.2) become
the two COMPLETE vector constraints

    integral_Gamma- nu_- q s
                        =integral_Gamma+ f nu_+ |r|^2,    (7.3)
    2c_k k integral_S2(d-theta)F_W(theta)conjugate(F(theta))
       =integral_Gamma+ f nu_+ conjugate(r)^2
                   -integral_Gamma- nu_- conjugate(q)s.  (7.4)

Under the inner equation q s is real on the entire wall. Wherever
mu exists, q s=mu|q|^2 and conjugate(q)s=mu conjugate(q)^2.
Equations (7.3)--(7.4) themselves divide by no q, so they remain
the actual constraints at every zero. They show exactly why the
real weighted force equality does not cancel the radiation pairing:
the latter contains the full phase squares on both walls.

For an explicit algebraic comparison, subtract any complex constant
z times (7.3) from the right side of (7.4). The result is still (7.4)'s
left side, while the right becomes

    integral_Gamma+ f nu_+ [conjugate(r)^2-z|r|^2]
       -integral_Gamma- nu_- [conjugate(q)s-z q s].        (7.5)

This is a source-dependent phase defect, not an independently signed
quantity. At f=1, W=conjugate(U) in the shell and F_W=0, (7.3) is
the accepted force identity and (7.4) is the bilinear shell-stress
identity for conjugate(U). Thus the forced mode passes both checks.
The general complete shell modes also remain compatible with them.

The general mixed-identity obstruction was already displayed in
unverified global finding 2e0327aef25eee85. Equations (7.1)--(7.5)
are reconstructed here from the accepted Green convention, not used
as an imported unverified premise. This test sharpens the physical
terms but obtains no opposite sign and no vanishing of F_W.

## 8. Extension to the actual adjoint classes

For a general smooth lambda satisfying C=0, Sections 1, 3 and 5 hold
using tau without division. Section 4 holds for this W and any real
smooth outer weight psi in place of f, with right side
2 Im integral psi r w. It is not automatically the radiation norm
unless tau=f conjugate(r) with a globally admissible real f.
The exact general radiation remains (1.3).

For the full L2 adjoint in ccec, the inner Green potential is smooth
near Gamma_-, but its outer trace and normal traces have the Sobolev
regularity specified there. The pointwise fourth-order outer jets in
Section 5 are not asserted for arbitrary L2 multipliers.
For scalar f in real L2, the weak-current version of (4.5) still holds
against each FIXED smooth real outer test psi and a smooth extension
Phi_psi. Indeed W_f is H1 on the shell, W_f grad U is integrable with
its usual weak normal trace, and the bounded multiplier
epsilon^2/S_epsilon permits the same dominated-convergence argument.
It yields 2 Im integral psi r w_f. Taking psi_n smooth tending to f
in L2 only AFTER this epsilon limit gives 2R(f), since r w_f is L2.
This is an iterated-limit extension of the source identity, not an
estimate uniform in psi_n and not an exact-kernel approximation.
On a regular outer patch, C=0 still means lambda=i r f with real
local f, but f need not be globally L2 or smooth near zeros of r.
No global scalar parametrization is substituted for that class.

Even density of smooth phase multipliers in an ambient outer space
would not prove density inside the EXACT joint kernel: approximating
lambda gives K_lambda_n tending to zero, not K_lambda_n identically
zero. A uniform radiation estimate in terms of the complete inner
residual, or a separate exact-kernel approximation theorem, would
be required for such a transfer. Neither is established here.

For distributional multipliers, retain the definition by separated
Green pairings and the TWO distributional transpose equations.
General surface distributions need not have an outer finite-energy
trace, so (1.3)'s self-trace product and the quotient are not used.
The smooth-kernel radiation pairing and strict proper-support theorem
in 9777 remain valid; they do not make K vanish. The zero-stratum
point jets analyzed in accepted 0432438feecbf0d8 are an explicit
overlap guard against replacing this class by smooth i r f.

## 9. Original-pair chain and the exact unpaid arrow

The verified original-pair entrance gives the complete actual U,q,r,G
and the joint adjoint. The present AUTHOR derivation gives the full
regularized source (4.1), its whole-shell limit (4.6), both current
defects (5.1),(5.4), and the source constraints (7.3)--(7.5).

For smooth lambda=i r f the first unpaid implication is still

    Im(q partial_nu- W_f)=0 on all Gamma_-
       ==> Im integral_Gamma+ f r W_f=0.                 (9.1)

Its proposed quotient implementation now has an exact debt: it must
control the phase-current coupling and prove that the complete source
in (4.5) tends to zero USING (9.1)'s hypothesis. Its actual limit is
twice the desired radiation, and neither quotient boundary reality
nor completion of a square pays it. The undivided fourth-order
implementation retains the explicit volume source in (5.5).

If (9.1) were proved, ccec supplies only the scalar kernel/range
classification. The full L2/distributional adjoint still needs the
extension described above. Even a full affirmative adjoint theorem
would be a control-range statement at a hypothetical pair, not a
contradiction to an isolated original matching pair. That final
original-source consumer is separate and remains unpaid.

No physical counterpair, new illumination, finite angular truncation,
shell-mode deletion, hidden-fluid identification, or general uniqueness
claim is made. This manuscript records a concrete failure of two sign
implementations and the complete surviving source needed by a future
proof of the actual adjoint implication.
