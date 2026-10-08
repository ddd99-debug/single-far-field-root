# A2 — complete joint Hessian and the actual mixed source derivative

Mathematical AUTHOR A2, J033-N only. This is an author calculation at a
HYPOTHETICAL actual stationary pair, not a constructed stationary state,
review, accepted theorem, or CB/SC endpoint. Requested model gpt-6-astra,
reasoning ultra; backend UNKNOWN. No descendants.

## 1. Hypotheses, complete operators, and real controls

Fix the original k>0, d, and p=exp(ik d.x), with coefficient one. The smooth
legal materials satisfy closure(A) strictly inside B, positive gap, and
connected shell. Every own material, whole boundary, and whole exterior is
connected. The actual total fields are U_j=p+s_j on their OWN exteriors;
the entire actual walls are zero. Normals point from material into fluid,
q_j=partial_nu U_j, H_j=div_Gamma nu_j. No condition on normal zeros is added.

E_j is the full outgoing Dirichlet solution operator, Lambda_j its full
DtN, and T_j its complete far-field map in the exp(ikr)/(4pi r) convention.
Put F=F_A-F_B, J=||F||_L2(S2)^2/2, c=k/(16pi^2), and

    P z = (E_A z)|Gamma_B,
    Q eta = partial_nuA [S_B eta-E_A((S_B eta)|Gamma_A)].

P is a smooth cross-wall map. Bilinear reciprocity of the A Dirichlet Green
kernel gives Q=P^t (transpose with true area measures, not Hermitian adjoint).
In particular T_A=T_B P, since E_A z restricted to G_B is E_B(Pz).
No shell inverse or nonresonance is used. All these fields exist on their
legal exterior observation sets; S_B is a mathematical layer with its jump.

Let a_j be the true normal response to the ONE residual-generated incident
H_F(x)=integral bar(F(theta)) exp(-ik theta.x) dtheta. Whole reciprocity is

    integral bar(F) T_j z = integral_Gammaj a_j z.                 (1)

The actual-source identities, reconstructed in T032 B005/M006, are

    Q q_B=q_A,    Q a_B=a_A,
    a_A=i[bar(q_A)-Q bar(q_B)]/(2c),
    a_B=K_B bar(f)/c,   f=U_A|Gamma_B,
    K_j=Im Lambda_j,   <z,K_j z>=c||T_j z||^2.                    (2)

K_j is the complete outgoing imaginary DtN, not a coercive trace norm.
Stationarity here means dJ=0 for ALL independent smooth REAL normal controls
on both walls. Thus Re(q_j a_j)=0 everywhere. Only on a nonzero-q patch write
a_j=i beta_j bar(q_j), beta_j real. No global beta representation is assumed.

The fixed forward differentiability used below is exactly the local smooth
normal-graph construction in T032 candidate002 PROOF sections 1–3, with a
FULL enclosing-sphere DtN and fixed nonzero load
(partial_r-Lambda_out)p. Disjoint collars retain strict nesting. All Taylor
statements below are at this fixed pair, never uniform over an unknown family.

## 2. Full Hessian before and after actual-source substitution

For straight graph controls h_A,h_B, set z_j=q_j h_j and X_j=T_j z_j.
The first field derivative is W_j=-E_j z_j. Direct differentiation of the
whole moved zero-wall trace, using partial_nu^2 U_j=-H_j q_j, gives

    Z_j|Gamma_j=2h_j Lambda_j(z_j)+H_j h_j^2 q_j.                 (3)

The residual has NO mixed A/B forward derivative: its two complete far fields
depend on different geometries. Its objective does have the mixed term. At a
stationary pair the curvature terms in (3) vanish only AFTER pairing, by
Re(a_j q_j)=0. The exact real Hessian quadratic form is

    H(h_A,h_B)=||X_A-X_B||^2
       +2 Re integral_A a_A h_A Lambda_A z_A
       -2 Re integral_B a_B h_B Lambda_B z_B.                    (4)

Real second graph accelerations contribute a real first variation and hence
zero at stationarity. Formula (3) includes the geometry terms that justify
this cancellation; they have not been omitted from the forward derivative.

Substituting BOTH actual source returns (2), without dividing by a normal,
turns (4) into

    H=||T_B(Pz_A-z_B)||^2
      -(1/c) Im integral_A [bar(q_A)-Q bar(q_B)] h_A Lambda_A z_A
      -(2/c) Re integral_B [K_B bar(f)] h_B Lambda_B z_B.          (5)

This is the source-specific Hessian being tested. Q is not assumed positive;
K_B is not moved through a variable multiplier. All densities in (5) are the
actual same-p or actual residual sources of the fixed pair.

## 3. Nonautomatic mixed substitution: moving the actual B source

Keep A fixed and move B by its real normal h=h_B. The pulled actual normal
and true area have derivatives

    dot(q_B)=-Lambda_B(q_B h)-H_B h q_B,
    dot(dS_B)=H_B h dS_B.                                      (6)

The normal-rotation term is zero here because the entire U_B trace is zero,
so its tangential gradient vanishes; (6) also holds at normal zeros.
The curvature term in (6) cancels the area term when differentiating the
source integral Qq_B. For each A observation row, the y-kernel of Q is an
outgoing homogeneous field on G_B. Its B normal is its FULL Lambda_B trace.
Bilinear exterior reciprocity therefore yields, for the actual unconjugated
and conjugated sources respectively,

    dot(Q q_B)=Q[Lambda_B(q_B h)-Lambda_B(q_B h)]=0,
    dot(Q bar(q_B))
       =Q[(Lambda_B-bar(Lambda_B))(bar(q_B)h)]
       =2i Q K_B(bar(q_B)h).                                  (7)

This derivation retains kernel motion, source motion, real normals, and area.
It does not differentiate a falsely fixed source density. Conjugation changes
outgoing to incoming; dropping that change would incorrectly set (7) to zero.

Using a_A=i[bar(q_A)-Qbar(q_B)]/(2c) gives

    dot_B a_A=(1/c)Q K_B(bar(q_B)h_B).

Consequently the mixed Hessian bilinear entry, computed from the actual
A-gradient -Re integral_A q_A h_A a_A, is exactly

    H_AB(h_A,h_B)
      =-(1/c)Re integral_A z_A Q K_B(bar(z_B))
      =-(1/c)Re integral_B bar(Pz_A) K_B z_B
      =-Re <X_A,X_B>.                                         (8)

Thus the complete source-return derivative reproduces precisely the mixed
radiation covariance. There is no additional mixed residual-curvature term
or free complex cross-load hidden behind (8).

## 4. Substitute the actual T032 divergence source

On a supported nonzero-q_j patch put

    A_q h=Im(bar(q) Lambda(qh)),
    J_q=Im(bar(q) grad_Gamma q),
    h_N=a cos(N phi),
    r=div_Gamma[a^2 |grad phi|^(-1) P_(grad phi)^perp J_q].       (9)

These are the same actual-source coefficients and induced surface area as
candidate002; a is REAL and a^2 is nonnegative. Both frequency signs remain.
With a_j=i beta_j bar(q_j), the two diagonal residual terms in (4) are

    d_A(h)=-2 integral_A beta_A h A_qA h,
    d_B(h)=+2 integral_B beta_B h A_qB h.                        (10)

The complete calculation in candidate002 section 4 supplies

    N integral beta_j h_N A_qj h_N -> (1/4) integral beta_j r_j.

The full radiation terms and (8) are smoothing on both walls. For localized
noncritical real oscillations on each wall with polynomially bounded
amplitudes, integration by parts in their complete smooth kernels makes them
smaller than every inverse power of N. Thus

    N H(h_AN,h_BN)
       -> -(1/2) integral_A beta_A r_A
          +(1/2) integral_B beta_B r_B.                        (11)

Integration by parts in r_j gives exactly the prior separate polars

    grad beta_A . P_e^perp J_qA >=0,
    grad beta_B . P_e^perp J_qB <=0.                            (12)

Correlating the phases on DISTINCT walls does not create a diagonal
singularity in (8); both first output maps are smoothing. Therefore this
specific high-frequency substitution adds no new principal polar. It does
NOT prove that the full block condition is equivalent to (12). Singularly
amplified or near-null controls are not covered by the polynomially bounded
test, and would require their own estimates and lawful graph budgets.

For the ACTUAL compensated finite graphs of candidate002, let
G_j=(i/4)T_j[r_j/bar(q_j)]. Their objective pairing is exactly

    Re <F,G_A-G_B>
       =-(1/4) integral_A beta_A r_A
         +(1/4) integral_B beta_B r_B.                         (13)

Adding any exact real first-jet correction on either wall has zero pairing
with F at stationarity. Under (12), (13) is nonnegative. Hence the known
second-order escape cannot be converted into a leading-order joint descent
merely by adding a same-scale exact real first-jet correction. This assertion
is confined to this generated direction and this scale, not all joint paths.

If (13) vanishes, candidate002 gives an o(epsilon) response remainder, not
the o(epsilon^2) objective remainder needed to decide a new quadratic test
at the response scale. Its finite-N r approximation also has O(1/N) error;
epsilon/N is not controlled by epsilon^2 for its chosen superalgebraic
epsilon. Later edits or a stronger estimate would be new work.

## 5. What the full block nonnegativity still requires

Write D_A(h)=H(h,0), D_B(g)=H(0,g), and

    C_h(g)=(1/c)Re integral_A q_A h Q K_B(bar(q_B)g).

Then H(h,g)=D_A(h)+D_B(g)-2C_h(g). A local minimum needs D_A,D_B>=0,
C_h=0 on its nullspace, and

    Pi_A(h):=sup_(g real smooth, D_B(g)>0) C_h(g)^2/D_B(g)
       <=D_A(h) for EVERY real smooth h.                       (14)

Set the supremum to zero if its indexing set is empty. It may otherwise be
infinite; no inverse, minimizer, closed range, or dense range is asserted.
If D_B=0 and C_h!=0 on a vector, scale that vector to get
a negative joint Hessian directly. Otherwise (14) is simply exact minimization
along each real ray g. Strict failure for one finite g supplies a finite
negative joint Hessian direction and the ordinary fixed-pair Taylor theorem
then pays a sufficiently small lawful descent. This is a conditional test,
not a claim that failure occurs.

In (14), the actual quantities are fully specified:

    D_B(g)=||T_B(q_B g)||^2
       -(2/c)Re integral_B (K_B bar(f)) g Lambda_B(q_B g),
    D_A(h)=||T_A(q_A h)||^2
       -(1/c)Im integral_A [bar(q_A)-Qbar(q_B)] h Lambda_A(q_A h).

The first unpaid comparison is whether these SAME-source forms force a
strict failure of (14) at a hypothetical nonzero stationary pair. Equations
(2) and (7) determine C_h, but do not compare it to these residual-curvature
denominators. In particular smoothing of C_h on bounded sets says nothing
about sequences for which D_B approaches zero after rescaling. No positive
lower bound or physical near-null sequence has been proved. Generic Schur
algebra alone is not a solution; the substantive substitution is (6)–(8).

## 6. Alternative coupled source test: exact absorption of the same r

This tests the actual generated source in the two-wall REAL image, rather
than replacing Q by a positive operator. For a fixed allowed r on A set

    z_r=i r/(4bar(q_A)),   G_A=T_A z_r,
    R_joint={-T_A(q_A h)+T_B(q_B g):h,g smooth REAL}.

By T_A=T_B P and injectivity of the full exterior Dirichlet far-field map
T_B, EXACT membership G_A in R_joint is equivalent to

    q_B g=P(q_A h+z_r) on the ENTIRE Gamma_B                  (15)

for smooth real h,g. The right side is an actual outgoing continuation
from A to B; it never evaluates a B physical field in B's solid.

Thus a necessary scalar equation is

    M h := Im[bar(q_B)P(q_A h)]
         =-(1/4)Re[bar(q_B)P(r/bar(q_A))].                      (16)

Equation (16) alone is NOT sufficient. At every zero of q_B, (15) requires
the entire complex P(q_Ah+z_r) to vanish, and off that zero set its quotient
by q_B must extend to a smooth REAL whole-wall g. There is no uniform inverse
of q_B and no assertion that the zero set has zero area. Equations (15) and
(16) concern exact smooth image; closure is treated separately below.

At stationarity, conjugate actual-source return gives the unweighted identity

    integral_B M h
       =Im integral_A q_A h Qbar(q_B)=0.                        (17)

To check (17) even at normal zeros, substitute
Qbar(q_B)=bar(q_A)+2ic a_A and Re(q_A a_A)=0. No division is needed.
For the right side of (16), use the same identity on the supported r patch:

    integral_B RHS
       =-(1/4)integral_A (1-2c beta_A)r
       =(c/2)integral_A beta_A r.                              (18)

The final equality uses the complete divergence integral integral_A r=0.
Hence integral_A beta_A r!=0 rules out exact absorption by BOTH real walls,
not only by A. This is an actual-source obstruction; it follows from Q's
conjugation defect, not a guessed sign of its kernel. A globally meaningful
beta_B would provide another annihilator, but is unnecessary for (17)–(18).
If the integral is zero, (15) remains an unresolved whole-wall real equation;
no claim of absorption or nonabsorption follows from the zero moment.

## 7. A conditional strict closure separation, with uphill orientation

Here is a precise consequence at the same hypothetical nonzero stationary
pair. The statement is limited to this extra stationarity hypothesis.

**Conditional statement.** If F!=0 and this actual J033-N pair is a smooth
local minimum under both real wall controls, there is a legitimate T032
profile on a compact nonzero-q_A patch for which

    alpha:=Re <F,G_A>=-(1/4)integral_A beta_A r>0,
    dist_L2(G_A,closure(R_joint)) >= alpha/||F|| >0.             (19)

All closures and inner products in this statement are in the REAL Hilbert
space underlying the complete complex L2(S2). Neither closedness nor density
of R_joint is assumed. The bound depends on the actual pair and selected
profile. It is not a uniform small-residual stability estimate.

**Proof.** First, beta_A cannot be constant on any nonempty nonzero-q_A
open patch. If it equaled a real b there, V_A and i b bar(U_A) would have
the same zero Dirichlet and same normal data on that patch. Boundary
Cauchy uniqueness, by a local distributional zero extension followed by
continuation in connected G_A, gives V_A=i b bar(U_A) throughout G_A.
V_A=H_F+outgoing is O(1/r), whereas bar(U_A)=exp(-ik d.x)+O(1/r).
Thus b=0, and V_A=0. Its entire incident H_F would be outgoing. Equivalently,
its incoming stationary-phase coefficient, a nonzero constant times bar(F),
would vanish. This forces F=0, contrary to hypothesis. No physical field
has been extended into the opponent's solid in this argument.

Likewise q_A cannot have constant phase on a nonzero-q_A open patch:
the appropriate real component of a constant phase rotation of U_A would
have zero value and normal Cauchy data, contradicting its unit plane at
infinity. This is the actual original-plane argument of candidate002 section 6.
Therefore on any nonzero-q_A patch the sets where grad beta_A!=0 and where
J_qA!=0 are both open dense. They have nonempty intersection. At a point
in their intersection the local-minimum polar (12) says

    grad beta_A=mu grad arg(q_A), mu>0.

Choose a local smooth phase phi whose nonzero differential is not parallel
to J_qA there, shrink the patch, and choose a nonzero real supported bump a.
Then grad beta_A . P_(grad phi)^perp J_qA is strictly positive on its support.
Using the EXACT r from (9) and true-area integration by parts,

    alpha=(1/4)integral_A a^2 |grad phi|^(-1)
                   grad beta_A . P_(grad phi)^perp J_qA >0.

This in particular proves r!=0, so candidate002's nonzero actual compensated
response applies, with its own full forward amplitude and tail estimates.

Stationarity and (1) give Re<F,R>=0 for every R in R_joint, hence for its
L2 closure by continuity. For any such R, real Cauchy-Schwarz gives

    alpha=Re<F,G_A-R> <= ||F|| ||G_A-R||.

Taking the infimum proves (19). This last step is a dual certificate from
the ACTUAL nonzero residual, not an assumption about an abstract range.
The proof also gives the corresponding statement for an outer-wall generated
increment -G_B, with its opposite polar. Only one is needed here.

**What (19) does not do.** The separated ray points UPHILL for J. Negating a
real corrugation leaves a^2 and r unchanged; -G_A is not thereby made a
physical second-order ray. Its nonabsorbability therefore does not contradict
a local minimum, prove a descent, or provide an equal-data state. Some other
selected r may have alpha=0; that case still requires solving (15) with its
normal-zero extension conditions and stronger nonlinear remainders.

At F=0 the dual certificate disappears, a_j=0, and beta_j=0 on nonzero-q_j
patches. Equations (4)–(8) reduce to the nonnegative first-response radiation
norm. None of the strict statements in (19) is asserted at F=0.

## 8. Research boundary and reproduction

Reproduce (4) from the exact zero-wall jets and full far-field reciprocity;
derive (6)–(8) by moving the true source integral and retaining normal/area
terms; insert the complete candidate002 operator limit to obtain (11)–(13).
Independently use Q=P^t and full outgoing uniqueness for (15)–(18), then use
the actual source-type nonconstancy argument and real Hilbert duality for (19).
No numerical or finite-mode computation, arbitrary signed kernel, sphere
radius, resonance inverse, freely selected adjoint, or new incidence is used.

ONE FIRST OPEN ARROW: prove that the complete actual source identities force
a negative joint Hessian direction at every nonzero actual stationary J033-N
pair; concretely, establish a strict failure of the source-substituted block
condition (14), including its nullspace cases. No such estimate is proved.

Even closing that arrow would only exclude nonzero-residual local minima.
It would establish neither CB/SC uniqueness nor an exact distinct equal-data
pair: equal-data pairs have F=0 and remain entirely outside that exclusion.
No compactness, existence of a minimizing non-diagonal pair, or endpoint
continuation is supplied. The useful boundary of this bounded author task
is the exact mixed-source cancellation and the scoped joint nonabsorption
test, with its strictly uphill closure-separated instance.

Verdict: CHECKPOINT. Independent review and proof service: NOT_SUBMITTED.
