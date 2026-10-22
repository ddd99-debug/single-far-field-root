# Complete author proof of A37

execution_backend: PHAROS. **AUTHOR_UNVERIFIED**. All new deductions
below belong to one proof. No intermediate author assertion is imported
as a fact, and the A36 classification is not a predecessor.

## 1. Accepted inputs and the complete radiation kernel

The direct accepted inputs are:

- **710f3a7e2925744b**, part B: the specified actual finite positive-h
  legal D for the same preassigned k,d and coefficient-one plane. The
  present argument neither modifies its source nor takes h to zero.
  Its part A residual-multiplier energy criterion is not used.
- **edce6d1507222d53**, part 1: full exterior outgoing solvability,
  Green/FF4 pairing and radiation uniqueness on a complete smooth wall.
  Its analytic-input proof also supplies smooth boundary regularity and
  continuation. Complex conjugation gives the incoming problem.
- **9c6765dbbdd8695f**, internal Part I, (S4) and Sections 2-3:
  the full DtN kernel is transpose symmetric; its entrywise imaginary
  part is smooth, with strictly positive diagonal. These assertions
  apply to each legal B as a complete exterior problem. They do not
  require its actual original-illumination conormal to be nonzero.

Here are the exact conventions and applicability of the third input.
Let G_B^+(x,y) solve (Delta_x+k²)G_B^+=-delta_y in G_B, vanish on Sigma,
and be outgoing in its unbounded variable. Let Pi_y^+(x)=partial_(N_y)
G_B^+(x,y), and let Pi_infty(theta,y) be its FF4 amplitude. The
distribution kernel K^+ of Lambda_B^+ is taken relative to physical
area on Sigma. For x!=y on Sigma,

    K^+(x,y)=partial_(N_x)partial_(N_y)G_B^+(x,y),
    K^+(x,y)=K^+(y,x).

Its entrywise imaginary part, including its distributional meaning on
the diagonal, equals the smooth real symmetric function

    J(x,y)=gamma integral_S² conjugate(Pi_infty(theta,x))
                                      Pi_infty(theta,y) dtheta,
    gamma=k/(16pi²),                J(x,x)>0.                 (9)

No interior layer operator is inverted in that result, and it retains
all modes and real-frequency interior resonances. The accepted proof
derives (9) by applying the full skew Green identity to smooth traces,
then using transpose reciprocity to identify the Hermitian imaginary
part with the entrywise imaginary part. In particular there is no
imaginary distribution supported only on the diagonal. It separately
proves nonvanishing of the outgoing boundary-point Poisson far field,
so the strict inequality in (9) is not inferred merely from positive
semidefiniteness. The full relevant proof was read at its native path.

For clarity, reciprocity comes from the bilinear exterior Green
identity: two outgoing (or two incoming) leading radial terms cancel
without conjugation. Hence integral f Lambda^+g=integral g Lambda^+f.
The skew identity is

    integral_Sigma [conjugate(f)Lambda^+g
                         -g conjugate(Lambda^+f)]
      =2i gamma integral_S² F_g conjugate(F_f).

It gives Im integral conjugate(f)Lambda^+f=gamma||F_f||², strictly
positive for every nonzero f by Rellich uniqueness and its boundary
trace. These formulas fix all signs used here.

The incoming operator has kernel K^-=conjugate(K^+). Thus

    K^-(x,y)=K^-(y,x),     Im K^-(x,y)=-J(x,y).              (10)

The auxiliary Dirichlet solver and its Poisson kernel are mathematical
test operators. Using them neither changes p nor adds physical
illumination data to the problem. In particular (9) does not designate
any freely adjustable physical source in D.

The sources within the already accepted proofs retain their original
attribution. No new external theorem or historical C127/R019 assertion
is being used as a black box in the new argument.

## 2. Regularity, full inverse, and legal moving walls

Fix a thin complete tubular collar of Sigma whose closure is disjoint
from closure(D). Extend eta N smoothly into that collar and cut it off
outside a slightly larger collar, still disjoint from D. For sufficiently
small |t|, Psi_t=Id+tV is an ambient diffeomorphism, agrees with Phi_t on
Sigma, and is the identity near D and near infinity. For example,
|t| ||DV||_infty<1 makes it injective and its differential invertible;
the identity outside a compact set gives properness and global
surjectivity. It maps the original B and its complement to the new
material and its complement. Since it fixes D, it maps the entire
Omega to B_t\closure(D). Thus all connectedness and shell conditions
persist, not just the outer visible collar. Compactness and a smaller
parameter interval retain a positive gap.

If Sigma is real analytic and eta is the restriction of a real ambient
polynomial, its normal N is analytic in each analytic wall chart, with
the globally fixed side. Phi_t in these charts is analytic and remains
an embedding. Hence the complete new wall is real analytic. The ambient
cutoff extension need only be smooth; it is used to certify geometry
and to pull back PDEs, not to define analytic wall charts.

The following continuity facts are needed with their actual source.
Choose one enclosing sphere beyond the support of V. Truncate G_B there
and retain the exact incoming DtN on that sphere. The conjugate of the
outgoing construction in 710, proof Section 1, yields the full fixed
Dirichlet inverse at every real k. Its uniqueness follows from the
incoming radiation flux and continuation; no shell or interior
eigenvalue is discarded. In the fixed annulus, pullback gives coefficients

    a_t=det(DPsi_t) DPsi_t^(-1) DPsi_t^(-T),
    j_t=det(DPsi_t),

with the outer transparent operator unchanged. A fixed lifting handles
the scalar pulled-back Dirichlet trace on the inner wall. The remaining
unknown is in one fixed H¹ space with zero inner trace. If M_0 is the
norm of its complete inverse at t=0, decrease the parameter interval so
that the operator difference times M_0 is <1/2. The Neumann series then
gives an inverse bounded by 2M_0. Its first two derivatives follow by
differentiating A_t^(-1) A_t=I. Coefficients and the actual boundary
trace U(Phi_t x) have the corresponding derivatives. The source p has
not been renormalized or varied.

To pass from these H¹ assertions to normal traces, subtract the smooth
boundary lifting and apply local boundary estimates on the fixed collar.
In flattened charts tangential difference quotients bound higher
tangential derivatives; the positive normal coefficient in the equation
recovers the next two normal derivatives. Iterate to any fixed finite
order. Applying the same estimates to the parameter-differentiated
equations proves twice continuous differentiability of the pulled-back
normal trace in C⁰ along each fixed smooth velocity. The argument also
gives continuity of the C⁰ traces and delta under sufficiently small
C^8 variations of a smooth wall. All coefficients, charts and inverse
bounds here concern a neighborhood of one fixed actual design. This is
the same fixed-inverse/local-regularity mechanism established in
9c6765dbbdd8695f, with the smooth variable Dirichlet lifting retained.

For a fixed wall, Lambda^- maps H^s to H^(s-1) for the finite positive
orders needed here, by this lifting and local regularity argument.
Consequently the linear expression for D_B delta derived next is a
continuous map C^8(Sigma;R) to C⁰(Sigma;R). In particular

    M=1+||D_B delta||_(C^8 -> C⁰)<infinity.                 (11)

Nothing asserts uniformity as the shape, positive channel width,
trace, support, or outgoing/incoming inverse changes.

## 3. Derivative of the actual incoming trace problem

Let v_t=E_(B_t)^-[U|_(Sigma_t)] and v=v_0. The physical U is fixed.
The Eulerian derivative v' solves the homogeneous Helmholtz equation,
is incoming, and differentiating its moving Dirichlet condition gives

    v'|Sigma+eta partial_N v=eta partial_N U,
    v'=E_B^-[eta(Q-R)]=E_B^-[eta A].                     (12)

This is the incoming solution for the full exterior. In particular its
trace is eta A, not eta Q and not zero. Omitting the -eta R term would
omit the changing DtN map.

For the normal graph, differentiation of orthogonality and unit length
gives dot N=-grad_Sigma eta. The area element has derivative
dot J_surf=H eta. The ambient Helmholtz equation, restricted using
straight normal coordinates at Sigma, is

    partial_N² U=-H Q-L_Sigma T,
    partial_N² v=-H R-L_Sigma T.                         (13)

The common tangential trace in (13) is exactly T. Combining transport
and normal variation now gives

    dot T=eta Q,
    dot Q=eta partial_N² U-grad eta·grad T,
    dot R=partial_N v'+eta partial_N² v-grad eta·grad T.

Substitution of (12)-(13) proves all four trace formulas in S.md.
Equivalently the derivative of the pulled-back incoming operator on
a fixed pulled-back scalar datum g is

    (dot Lambda^-)[g]
      =-Lambda^-(eta Lambda^-g)-H eta Lambda^-g
                                  -eta L_Sigma g-grad eta·grad g. (14)

Applying (14) to T and adding Lambda^-(dot T) gives the displayed
dot R. This also records explicitly which convention for differentiating
the DtN is in force. The geometry and physical measure of the actual
solver are retained by (12); no frozen-area kernel approximation is used.

Differentiate delta=Im(conjugate(Q)R). The curvature terms give
-2H eta delta. The remaining local second-derivative terms combine as

    -Im{eta[conjugate(L_Sigma T)R+conjugate(Q)L_Sigma T]}
       =Im{eta A conjugate(L_Sigma T)},

For the two tangential terms the identity is

    -Im{grad eta·[R grad conjugate(T)+conjugate(Q)grad T]}
       =Im{A grad eta·grad conjugate(T)}.

The remaining term is
Im{conjugate(Q)Lambda^-(eta A)}. This proves (1).
Differentiating the physical area gives precisely (2). If psi is not
transported, its own material derivative must additionally be included;
(2) specifies the transported convention completely.

## 4. A nonzero cross response forced by reciprocity

First A cannot vanish on a nonempty open patch. Indeed w=U-v has zero
Dirichlet trace on all Sigma and normal trace A. If A vanished on such
a patch, extension of w by zero through that patch has no value or
normal jump, hence solves the homogeneous Helmholtz equation locally
as a distribution. Interior regularity and continuation give w=0 in
the connected exterior G_B. But v is incoming and O(1/|x|), while
U=p+O(1/|x|). They cannot agree at infinity since |p|=1. This uses the
actual coefficient-one plane, not a freely chosen total field.

Suppose now delta is identically zero and Q is not identically zero.
There is a nonempty open set where Q!=0. The previous paragraph supplies
x_0 in that set with A(x_0)!=0. Near x_0,

    rho=A/Q is real and nonzero,                         (15)

because Im(conjugate(Q)A)=-delta=0. This division is made only on that
patch; all other zeros of Q and A remain in the complete problem.

Set q_0=|Q(x_0)|>0, r_0=|rho(x_0)|>0, j_0=J(x_0,x_0)>0.
By continuity choose a relatively compact open patch O containing x_0
so that, for every x,y in O,

    Re(conjugate(Q(x))Q(y))>=q_0²/2=:a,
    J(x,y)>=j_0/2=:c,
    |rho(x)|>=r_0/2=:r.                               (16)

The last condition can be strengthened to keep rho's sign fixed.
For distinct x,y in O define the full off-diagonal response kernel

    H_1(x,y)=Im{conjugate(Q(x))K^-(x,y)A(y)}.

It is smooth away from the diagonal. By (10) and (15),

    H_1(x,y)/rho(y)+H_1(y,x)/rho(x)
       =2 Re(conjugate(Q(x))Q(y)) Im K^-(x,y)
       =-2 Re(conjugate(Q(x))Q(y)) J(x,y)
       <=-2ac.                                          (17)

In particular at least one of |H_1(x,y)|,|H_1(y,x)| is >=acr.
If both were smaller, the absolute value of their scaled sum would
be smaller than 2ac, contradicting (17). This is a quantitative
nonvanishing proof at the actual operator; it does not assume an
unknown rank, derivative, second matched material or incident field.

Choose any distinct x,y in O, order them so that
|H_1(x_*,y_*)|>=h_*:=acr, and take a small neighborhood V of y_*
disjoint from x_*. By off-diagonal continuity, H_1(x_*,.) has constant
sign and absolute value >=h_*/2 on V. Choose a nonnegative smooth
phi compactly supported in V, normalized by integral_Sigma phi=1.
It vanishes in a neighborhood of x_*. Hence all local terms in (1)
vanish at x_* and the complete nonlocal term gives

    D_B delta[phi](x_*)
       =integral_V H_1(x_*,y)phi(y)dS_y,
    |D_B delta[phi](x_*)|>=h_*/2.                       (18)

No high-frequency asymptotic, truncated mode expansion or assumed
genericity enters (17)-(18). In particular the singular real diagonal
of K^- need not be estimated: the two points and their final supports
are separated. The radiation kernel J is used at its full exact scope.

## 5. Polynomial velocity and local margin

The compactly supported phi in (18) is only an intermediate witness.
It is not called a nonzero compactly supported analytic function.
Here is a direct approximation by ambient polynomials in the needed norm.
Extend phi to a compactly supported smooth real function in R³ using
the tubular collar. Gaussian convolution converges with all derivatives
through order eight on a compact neighborhood of Sigma: split its
integral into a small translation ball, where those derivatives are
uniformly continuous, and a Gaussian tail. The convolution of this
compactly supported function with a Gaussian is entire in the complex
ambient variables and real on R³. Its Taylor polynomials converge,
with the same finite set of derivatives, on that compact neighborhood.
Choose a sufficiently fine convolution and then a sufficiently long
finite Taylor polynomial eta so that

    ||eta|Sigma-phi||_C8 < h_*/(8M),                     (19)

where M is (11). This specifies a real polynomial selection procedure
from already proved positive constants. No nonzero derivative is a
hypothesis of the selection.

Equations (18)-(19) imply
|D_B delta[eta](x_*)|>=3h_*/8. Put b=h_*/4. By continuity take a
nonempty open W with compact closure in a small wall chart near x_*
on which |D_B delta[eta]|>=b, with one sign. Its physical area is positive.

The fixed-family regularity in Section 2 gives a finite C, enlarged to
be positive, and a small t_geo>0 such that

    ||delta_t o Phi_t-t D_B delta[eta]||_C0 <= C t²

for |t|<=t_geo. One concrete definition is any upper bound for
(1/2)sup_(|s|<=t_geo)||partial_s²(delta_s o Phi_s)||_C0.
Its finiteness is proved by the full fixed inverse and trace estimates,
not assumed from nonvanishing. Reduce t_geo to retain the geometric
conditions, T_t not identically zero, and J_surf,t>=1/2. Now take
t_0<=min(t_geo,b/(2C)). Then on W,

    |delta_t(Phi_t x)|>=|t|b-Ct²>=b|t|/2.

Integrating on Phi_t(W) proves (4), with its area factor. Every fixed
smooth seminorm of t eta N tends to zero. At one chosen nonzero t this
is a genuine fixed-data local lower margin. The C^8 continuity of delta
under further wall variation preserves at least half that margin on
the transported compact subpatch, after reducing the neighborhood.

If the initial delta was already nonzero, take a point of its nonzero
values, reduce to a patch where its absolute value is at least half
that value, and use the same continuity. There is no need to force a
preliminary zero or to discard the existing margin.

## 6. The identically zero normal trace case

Suppose Q is identically zero. The derivative in Section 3 becomes

    dot Q[eta]=-eta L_Sigma T-grad eta·grad T.            (20)

At least one of eta=1,x_1,x_2,x_3 gives a nonzero function in (20).
Otherwise eta=1 gives L_Sigma T=0. The other three give
grad_Sigma x_j·grad_Sigma T=0 for j=1,2,3. These three scalar products
are the ambient components of the tangential vector grad_Sigma T,
so that vector vanishes. The connected wall makes T constant, and
L_Sigma T=k²T=0 then forces T=0, contrary to the hypothesis.

Select the member of this finite list maximizing the C⁰ norm of (20).
Its maximum is proved positive by the preceding argument. At a point
where the derivative is nonzero, C¹ dependence gives |Q_s|>=s a_1/2
for sufficiently small positive s, where a_1 is its derivative's
absolute value there. Thus Q_s is not identically zero. Take s small
enough to preserve the requested neighborhood, positive gap and T_s!=0.
If delta_s!=0 the work is done; if delta_s=0 apply Sections 4-5 to B_s.
The second step can be as small as needed to stay in the original
neighborhood. Both steps are polynomial normal changes of analytic
walls, and the supporting ambient diffeomorphisms fix D.

This finite preliminary selection is a geometric alternative, not an
extra nonvanishing hypothesis. It establishes the asserted at-most-two
step conclusion. It does not claim that one of the first four motions
already has nonzero delta derivative when Q=0.

## 7. A complete analytic genus-one observer for the actual D

The full outgoing expansion and its derivatives give s_D=O(1/r) and
grad s_D=O(1/r) uniformly in direction. Choose one finite b_0 so large
that the bounds and containment in S.md part 4 hold, with strict
gradient bound if desired. This choice depends on the actual finite D
and its response; no effective point source or limiting cavity is used.

In the orthonormal frame (e_1,e_2,d), put a_0=2b_0 and c=a_0 e_1.
The circle C in (5) passes through the origin. Its open b_0 tube is the
standard embedded solid torus since b_0<a_0. In coordinates
X_j=x·e_j (j=1,2), Z=x·d, it is

    (sqrt((X_1-a_0)²+X_2²)-a_0)²+Z²<b_0².              (21)

Its boundary has radial coordinate about the axis at least a_0-b_0>0,
so (21) defines a complete analytic surface there with nonzero gradient.
The torus parameterization

    c+(a_0+b_0 cos beta)(cos theta e_1+sin theta e_2)
          +b_0 sin beta d

is a smooth analytic embedding of the two circles. Its material is
path connected. To verify the own exterior explicitly, use meridional
coordinates r_c=sqrt((X_1-a_0)²+X_2²)>=0 and Z. The removed material
cross section is the closed disk centered at (a_0,0) of radius b_0,
strictly away from the r_c=0 axis. The complement of that disk in the
half-plane is path connected and connects to arbitrarily large r_c or
|Z|; lifting these paths at fixed angular coordinate connects every
exterior point to infinity. Points on the axis are connected by a
short transverse segment. Thus the complete own exterior is connected.

Since 0 belongs to C, dist(x,C)<=|x|. The ball of radius b_0 about 0 is
therefore contained in B^tor. Every boundary point has |x|>=b_0.
Because closure(D) is contained in the ball of radius b_0/2, the
material and its whole boundary have the required positive separation.

Here is the entire-shell connectedness check. For any radius r with
closure(D) contained in the ball B_r(0), the set B_r(0)\closure(D)
is path connected. Indeed a point in it can be joined to infinity in
G_D; the segment up to its first crossing of a slightly smaller sphere
still enclosing D joins it to an annular neighborhood of that sphere.
Paths on the sphere and within that annulus connect these exits.
Points initially outside the smaller sphere are already in the same
annulus-connected exterior portion of B_r. Choose r between b_0/2 and
b_0. A point of B^tor outside B_r can be joined inside B^tor to 0.
Before the first encounter with the sphere of radius r this path avoids
D; after that encounter it is connected through B_r\closure(D) to a
fixed point there. Thus B^tor\closure(D) is path connected. All of the
cavity and channel fluid belonging to D remains part of this shell.

On the torus wall, |U|>=1-|s_D|>=1/2. At x=b_0 d, the closest circle
point is 0, the outward unit normal is d, and

    Q=ik exp(ik b_0)+d·grad s_D(b_0 d),     |Q|>=k/2.

This is the actual same-p trace and conormal. The full incoming DtN is
that of (21), and its scalar delta is exactly the one in the proposition.
If delta vanishes identically, Sections 4-5 select an actual polynomial
normal family, now without the preliminary Q=0 case. If it does not,
its existing local margin is stable. Reduce the deformation size below
b_0/4 in position; the walls remain in the far region and T stays
bounded away from zero. There is no small-residual assertion.

The known-body boundaries in the accepted sphere, prolate and oblate
graph classes cited in S.md are embedded images of S² (indeed the
oblate statement records an ambient diffeomorphism). They have genus
zero. The observer (21) and its normal perturbations have genus one,
so they are outside those exact classes. This topological check does
not exclude other uniqueness results and does not show that a torus
can be a matched second wall. It only prevents silently choosing an
observer already excluded by those three specified singleton classes.

## 8. Scalar work, exact cost, and its limitation

Define lambda_*=iA and ell_*(f)=Re integral f conjugate(lambda_*).
For a real smooth scalar velocity sigma,

    ell_*(Q sigma)
      =Re integral -i sigma Q(conjugate(Q)-conjugate(R))
      =integral sigma Im(conjugate(Q)R)
      =integral sigma delta.                              (22)

Green's identity for the actual U on the entire bounded shell, using
its zero complete inner trace, gives

    Im integral_Sigma conjugate(T)Q=0.                    (23)

Transpose reciprocity and conjugation give

    integral conjugate(T)Lambda^-T
       =conjugate(integral conjugate(T)Lambda^+T),
    Im integral conjugate(T)R=-P_B(T).                    (24)

The first equality can also be seen directly by transposing Lambda^+
in integral T Lambda^+conjugate(T). In particular the incoming energy
is evaluated on the same complex T; no unjustified replacement by a
different field occurs. Using (23)-(24) in the definition of ell_* gives

    ell_*(T)=-P_B(T),                  ell_*(-T)=P_B(T)>0. (25)

Positivity follows from the complete outgoing flux identity and T!=0.
Equations (22)-(25) establish the scalar requirement independently of
the A36 range classification. The source work is still present: since
U=p+s_D outside B,

    Q=(partial_N p-Lambda^+p|Sigma)+Lambda^+T.

In particular U has never been treated as an outgoing field.

For delta!=0, the real smooth sigma_0 in (6) has integral sigma_0 delta=P.
Cauchy-Schwarz gives ||sigma||_2>=P/||delta||_2 for any other real sigma
with that same scalar, and equality holds for sigma_0. This proves the
exact optimal cost, including physical measure. Multiplication by the
constant P/||delta||² gives the stated exact C^j cost as well.

To obtain an analytic scalar velocity without using analytic regularity
of the DtN trace, approximate the smooth delta by a real ambient
polynomial zeta with ||zeta-delta||_2<=||delta||_2/3. Section 5's
approximation argument supplies it. Then

    integral zeta delta >=(2/3)||delta||_2²,
    ||zeta||_2<=(4/3)||delta||_2.

The analytic velocity P zeta/(integral zeta delta) pays the exact same
scalar and has L² norm <=2P/||delta||_2. This does not bound its higher
derivatives by that L² cost.

On the part-2 path, pullback and the surface Jacobian give

    ||delta_t||_L2(Sigma_t)=|t| ||d_1||_L2(Sigma)+O(t²),
    P_(B_t)(T_t)=P_B(T)+O(t),            d_1=D_B delta[eta]!=0.

The first expansion follows by squaring delta_t=t d_1+O_C0(t²) and
using J_surf,t=1+O(t), then taking the positive square root. The second
follows from the fixed full outgoing inverse with transported actual
data and area, by the same argument as in Section 2. This proves the
asymptotic in (8); its explicit upper bound follows from (4) and
P_t<=2P_0. These constants belong to this selected finite design.

At a new fixed wall with local margin |delta|>=m on a patch of area A_W,
one also has the direct fixed-design bound

    ||sigma_0||_2 <= P_B(T)/(m sqrt(A_W)).                 (26)

Continuity preserves a weakened version of (26) in a small neighborhood
of that same wall. It gives no uniform estimate in a separate process
where T->0, the patch shrinks, q/trace factors degenerate, the positive
radiation kernel becomes small, or the full inverse changes.

Finally, ell_*(-T-Q sigma_0)=0 is just a scalar compatibility. No
functional range statement is needed for it. Using A36 to identify
that kernel with a range closure would be an additional author-level
dependency. Even that combination would not pay a bounded full inverse,
physical signed-response synthesis, the size of a safe finite geometric
step, or nonlinear closure. In particular the divergence in (8) is a
specific reason that infinitesimal scalar unlocking alone cannot be
advertised as an efficient correction of a fixed nonzero residual.
