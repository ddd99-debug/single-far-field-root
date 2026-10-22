# N2b: full characteristic boundary jumps from the original interior identity

RH_MODE=RETHLAS_ONLY. R002 author lane N2b, rotated N2 responsibility.
This is an exact scoped derivation for the original actual source. It does not
exclude all nested pairs. No whole-problem verifier is invoked.

## 1. Hypotheses and notation

Fix the original preselected k>0 and d=(cos alpha,sin alpha), with exactly
p(x)=exp(ik d.x). Let D=D_- be a legal smooth Jordan material, Gamma its
counterclockwise oriented boundary, G=C\cl(D), and q=partial_nu U the actual
source of its exterior Dirichlet field U=p+s. Only s is outgoing. The actual
identity W=p-Sq, with W zero inside D, gives

    p(x)=integral_Gamma Phi_k(x,a)q(a)ds_a, x in D.       (1)

All identities below use this SAME q. In the conditional N2 configuration the
hypothetical outer zero wall is the one used in M004, but no new wall or source
is introduced here. No real-analyticity of Gamma is assumed.

Let gamma:[0,T]->Gamma be a positive unit-speed parametrization, with
gamma(0)=gamma(T)=a_*, and write q(s)=q(gamma(s)). The cut a_* is an arbitrary
source-parameter cut, not a physical singularity. Set

    J(t)=sum_{j>=0}(-k^2 t/4)^j/(j!)^2,
    t_s(z,w)=(z-gamma(s))(w-conjugate(gamma(s))).

The entire E(t) is exactly the function in I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md:

    E(t)=[i/4-(log(k/2)+EulerGamma)/(2pi)]J(t)
       -(1/(2pi))sum_{j>=1}(-1)^(j+1)H_j(k^2t/4)^j/(j!)^2.

Thus Phi(t)=E(t)-J(t)log(t)/(4pi). Write E^c(t)=conjugate(E(conjugate(t)));
this changes the i/4 term to -i/4. J has real coefficients. For the reflected
phase use p^#=p^(-1), q^#=conjugate(q), and E^c. This is conjugation of the
original field, not a new outgoing experiment.

## 2. Four source-integral branches and the exact interior zero

For z in either D or G, choose a local branch of log(z-a_*) and set

    ell_z(s;z)=log(z-a_*)+integral_0^s gamma'(v)/(gamma(v)-z)dv.    (2)

For w in D* or G*, set

    ell_w(s;w)=log(w-conjugate(a_*))
       +integral_0^s conjugate(gamma'(v))/(conjugate(gamma(v))-w)dv. (3)

These are holomorphic in their displayed field variables. Their source
derivatives are the derivatives of log(z-gamma(s)) and
log(w-conjugate(gamma(s))). Continuation in s fixes the logarithms without
postulating a holomorphic gamma.

In the interior D, log(z-a_*) is single-valued because z-a_* is nowhere zero
on the simply connected D. Choose the w branch by conjugation. In G use the
logarithmic cover as in M004. The source increments in (2) are 2pi i for z in D
and zero for z in G; those in (3) are -2pi i for w in D* and zero for w in G*.
The total source logarithm is periodic in the ii and ee cases. A mixed case
has a source-cut endpoint jump, which must remain present.

For sigma,rho in {i,e}, define

    U^{sigma rho}(z,w)=p(z,w)-integral_0^T E(t_s)q(s)ds
       +(1/(4pi))integral_0^T J(t_s)
                      [ell_z^sigma(s;z)+ell_w^rho(s;w)]q(s)ds.   (4)

The corresponding U^{#;sigma rho} uses E^c,p^#,conjugate(q) with the SAME
logarithms. Formula (4) is holomorphic in every local branch of its product
domain. The mixed functions are specified source-cut integrals; they are not
asserted to be physical fields or exterior analytic continuations.

In the ii case, the branch choices make the logarithm equal to log|x-a|^2
on w=conjugate(z), z in D. Equation (1) says U^{ii}=0 there. It follows that

    U^{ii}=U^{#;ii}=0 on D x D*.                       (5)

For clarity, the uniqueness principle needed here is elementary. Near an
interior physical point put z=x+iy,w=x-iy. A holomorphic function of (z,w) is
a holomorphic function of complexified (x,y). If it vanishes for real x,y in
an open disk, its real Taylor coefficients, and hence its complex Taylor
coefficients, vanish. It vanishes on a complex neighborhood and then on the
connected product D x D*. Equation (5) preserves the complete fixed p; it
does not identify an exterior continuation with the original interior integral.

On ee, choosing the physical starting branch gives precisely the actual U
of I's product-source formula and M004. Other branch labels change it by
the already paid multiples of -(i/2)H.

## 3. Logarithm jumps and complete mixed-domain trace relations

Let b=gamma(t), 0<t<T. Match the interior and exterior initial logarithms
locally across b; this is possible because b is not the cut a_*. The traces
of (2) satisfy, for s not equal to t,

    ell_z^e(s;b)-ell_z^i(s;b)=-2pi i 1_{s>t}.           (6)

Let c=gamma(u), 0<u<T. With compatible w branches,

    ell_w^e(s;conjugate(c))-ell_w^i(s;conjugate(c))
                                      =+2pi i 1_{s>u}. (7)

To verify the signs, the source arc in (2) is positively oriented. Its
Cauchy integral has interior-minus-exterior jump 2pi i at a point on that
arc. The conjugated arc in (3) is negatively oriented, giving the opposite
sign. Equivalently, follow the source argument around a small semicircle at
the crossing. The initial logs at s=0 have no jump in the chosen local chart.

The values at s=t or s=u do not affect the integral. Local logarithmic
singularities are integrable; in a smooth source coordinate their absolute
integrals over a source interval of length epsilon are
O(epsilon(1+|log epsilon|)), uniformly as the field point tends to that
interval. Away from that interval the convergence is uniform. Thus (6)-(7)
can be integrated in (4), including simultaneous limits at a corner.

Define the entire arc potential

    A_t[q](z,w)=integral_t^T J(t_s(z,w))q(s)ds.          (8)

For either rho and compatible local sheet labels, (4),(6) give

    U^{e rho}(b,w)-U^{i rho}(b,w)=-(i/2)A_t[q](b,w).   (9)

For either sigma, (4),(7) give

    U^{sigma e}(z,conjugate(c))
       -U^{sigma i}(z,conjugate(c))
                         =+(i/2)A_u[q](z,conjugate(c)). (10)

The SAME equations hold for U^# after replacing q by conjugate(q).

In particular, for w in D*,

    U^{ei}(b,w)=-(i/2)A_t[q](b,w),                    (11)

and for z in D,

    U^{ie}(z,conjugate(c))=+(i/2)A_u[q](z,conjugate(c)). (12)

These right sides are entire in the other characteristic variable. Their
entire continuation is not automatically the ee source-integral branch.
Equation (10) or (9) is exactly the nonzero correction between them.

At a generic finite boundary endpoint (b,w0) with w0 in G*, the exact equation is

    U^{ee}(b,w0)=U^{ie}(b,w0)-(i/2)A_t[q](b,w0),       (13)
    U^{#;ee}(b,w0)=U^{#;ie}(b,w0)
                              -(i/2)A_t[conjugate(q)](b,w0). (14)

The mixed integrals on the right must not be deleted. For an actual common-zero
end, (13)-(14) require two full nonlocal equalities; they do not say q(b)=0.

## 4. The complete characteristic-corner formula

Combining (5),(9),(10), at b=gamma(t), c=gamma(u) obtain

    U^{ee}(b,conjugate(c))
       =(i/2) integral_u^t J((b-gamma(s))
                         (conjugate(c)-conjugate(gamma(s))))q(s)ds,       (15)

    U^{#;ee}(b,conjugate(c))
       =(i/2) integral_u^t J((b-gamma(s))
                         (conjugate(c)-conjugate(gamma(s))))
                         conjugate(q(s))ds.                            (16)

The integral is oriented in the fixed unwrapped parameter interval; it is
negative when t<u. This formula applies to a smooth original inner wall,
without a Schwarz function or a holomorphic density.

It is a branch-qualified formula. If the actual M004 lift arrives at this
base corner on a different logarithmic sheet, its values are (15)-(16) plus
a common integer multiple of the full-wall period

    Pi_q(P)=(i/2)integral_0^T J(t_s(P))q(s)ds=-(i/2)H(P). (17)

Equivalently use an oriented source path with the same endpoints and the
corresponding integer number of extra full turns. The integer is determined
by the arriving actual lift, not chosen to make a zero equation hold.

A corner zero on a controlled arriving sheet therefore requires

    integral_{c}^{b, sheet} J(t_a(P))q(a)ds_a=0,
    integral_{c}^{b, sheet} J(t_a(P))conjugate(q(a))ds_a=0. (18)

The off-physical point P=(b,conjugate(c)) has not been replaced by
(b,conjugate(b)). These are two different weighted arc correlations.

At t=u, the empty-arc branch gives the original zero trace. Varying t with
u fixed at t=u gives

    d/dt U^{ee}(gamma(t),conjugate(gamma(u)))|_{t=u}
                                                        =(i/2)q(u).    (19)

Because gamma is unit speed and nu=-i gamma', this agrees with the actual
wall value U_z gamma'=(i/2)q. Thus the signs and the factor of two match the
original source convention.

The real involution exchanges the two endpoints and conjugates the kernel.
Indeed, on matching sheets,

    U^{#;ee}(b,conjugate(c))
                     =conjugate(U^{ee}(c,conjugate(b))).                (20)

The reversal of the oriented arc supplies the minus sign which cancels
conjugation of i. The involution preserves the pair of equations (18);
it does not change them into a positive norm.

## 5. Derivatives: the local Cauchy term does not replace the arc term

Differentiate the smooth boundary relation (9) along b=gamma(t). For
non-tangential holomorphic derivative traces (or their smooth trace
extensions), write A_t with z=b after differentiating its field argument.
The chain rule and the moving lower endpoint give

    [U_z^{e rho}-U_z^{i rho}](b,w)
       = i q(t)/(2 gamma'(t))
          -(i/2)integral_t^T partial_z J(t_s(b,w))q(s)ds,                (21)

    [U_w^{e rho}-U_w^{i rho}](b,w)
          =-(i/2)integral_t^T partial_w J(t_s(b,w))q(s)ds.                (22)

Here J(t_t(b,w))=J(0)=1. Equation (21) contains the familiar local Cauchy
jump and an explicitly retained nonlocal integral. At the w-wall crossing,

    [U_w^{sigma e}-U_w^{sigma i}](z,conjugate(c))
       =-i q(u)/(2 conjugate(gamma'(u)))
          +(i/2)integral_u^T partial_w J(t_s(z,conjugate(c)))q(s)ds,     (23)

    [U_z^{sigma e}-U_z^{sigma i}](z,conjugate(c))
          =+(i/2)integral_u^T partial_z J(t_s(z,conjugate(c)))q(s)ds.     (24)

The reflected phase obeys these four equations with conjugate(q). At the
physical corner t=u, the integral terms in the sum of the two crossings
cancel, giving U_z=i q/(2 gamma') and
U_w=-i q/(2 conjugate(gamma')), precisely the actual Cauchy data.

Smooth density and smooth curve give the asserted derivative traces. One
direct verification splits the derivative integral into its Cauchy singular
part J(0)q/(z-a), a logarithmic part with smooth coefficients, and a smooth
remainder. Subtracting the source value of q/gamma' makes the Cauchy
numerator O(|a-b|); the residual local integral is continuous, and the
constant term supplies the half jumps. No analytic continuation through
the smooth source wall follows from these one-sided traces.

## 6. Exact determinant boundary correction

Set B_q(P)=integral_0^T J(t_s(P))q(s)ds=-H(P) and
B_c(P)=integral_0^T J(t_s(P))conjugate(q(s))ds=-H#(P).
For any of the compatible branches put

    K^{sigma rho}=U^{sigma rho}H#-U^{#;sigma rho}H.

On ee, K is exactly the single-valued determinant D=VH#-V#H from M004:
the logarithms cancel without losing the separate zero equations.
Across the z source boundary, equations (9) and their reflected companions give

    K^{e rho}-K^{i rho}
       =(i/2)[ A_t[q] B_c - A_t[conjugate(q)] B_q ].     (25)

Writing B=A_t+C_t, where C_t integrates from 0 to t, gives the more
informative cross-arc version

    K^{e rho}-K^{i rho}
       =(i/2)[ A_t[q] C_t[conjugate(q)]
                           -A_t[conjugate(q)] C_t[q] ]. (26)

Thus cancellation of the total log has not canceled source-boundary data.
It leaves a weighted alternating correlation between the two source arcs.
Equation (26) is not an absolute square at a mixed point. Replacing either
mixed kernel by its value at the physical diagonal would change the equation.

## 7. Attempted exclusion and exact remaining barrier

The complete actual source has the nonzero physical pairing

    integral_Gamma q conjugate(H)ds=-||F||_L2(S1)^2/(2pi)<0.             (27)

For a hypothetical second wall the same pairing holds with q_+ on Gamma_+.
Equation (27) is global and physical; (18),(25),(26) have off-physical
arguments and restricted arcs. The derivation gives no sign or nonvanishing
for these individual correlations.

The proposed closure was: use (27), the real involution, and the full
outer-wall loop to show every finite end violates (13)-(18), then use the
already paid punctured-end exclusion to finish. The first unsupported line
is the source-specific assertion that the actual M004 component cannot
satisfy (13)-(14) at all of its mixed boundary ends. Its mirrored end carries
the conjugate equality, rather than an extra independent positive term.
A corner end is more constrained by (18), but no theorem forces every
finite end to be a corner end.

This is a sharper boundary obligation than replacing U by its determinant:
the mixed original integral, the full arc correction, both phases, the
arriving sheet integer, and the exact original interior identity are now
all explicit. No source normalization, resonant kernel or signed Fourier
mode was removed. The original circle condition remains, for every m in Z,

    H_m^(1)(kR)b_m=-2i exp(ik d.o)i^m exp(-im alpha)/(pi R).

Nothing here proves complete N2 or the general CB2D theorem.

## 8. Sources, read scope and reproducibility

Bearing local source proofs read in full are I/INTERFACE_CHECK.md,
I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, I/ENDPOINT_ATTEMPT_003.md,
I/ZERO_WALL_RIEMANN_PERIODS_001.md, M004, M006 and L's two scoped files.
The ellipse theorem M005 was read only as a scoped endpoint example.

Native retrieval returned James Young, "On the Cauchy Integral and Jump
Decomposition", paper_id=arXiv:2301.12287, arXiv_id=2301.12287. The initially
returned Theorem A.0.1 requires a density analytic in a neighborhood of the
contour, so it cannot be used to continue the present smooth density.
The relevant smooth result is Theorem 1.4.3: on a smooth oriented contour,
a Holder continuous Cauchy density has one-sided limits
C^+f=PV(Cf)+f/2 and C^-f=PV(Cf)-f/2 at nonendpoint contour points.
The extracted local text lines 1155-1421 (the Basic Lemma, full statement and
proof) and 1985-2048 (the analytic comparison theorem and its proof) were
read. This is a one-sided jump theorem, not a two-sided continuation theorem.
The signs above are independently derived from source winding.

Raw native/web returns are in logs/. PDF and extracted text are under
downloads/N2b/. Reproduce (2)-(3), check their source windings, insert
(6)-(7) in the complete kernel (4), and only then differentiate. Replacing
an integral by a local density before this calculation loses (21)'s second
term. No numerical evidence is used.

Terminal verdict: CHECKPOINT

