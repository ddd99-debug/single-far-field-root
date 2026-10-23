# R45: actual complex-range normalization fails the full smooth-wall domain

execution_backend: PHAROS. Worker stage11r2b, continuation round45.
Status: **AUTHOR_UNVERIFIED / SCOPED_NORMALIZATION_SCREEN**.
No fact_submit is authorized or performed. The assertions below are one
self-contained author candidate, not a new fact or an accepted obstruction.
They answer alternative 2 of TASK.md for the precise normalization defined
below. They do not exclude other normalizations or estimates with loss.

## 1. Fixed actual geometry and physical fields

Fix the original k>0 and d in S² before choosing any obstacle, and keep
p(x)=exp(ik d·x), with coefficient one. A legal CB material is nonempty,
bounded and path connected, with compact connected embedded one-sided
C∞ complete boundary and connected own exterior. For each such A write
U_A=p+s_A for its actual sound-soft total field on
G_A=R³\closure(A). Its scattered part is outgoing, and FF4 means

    s_A(R omega)=exp(ikR) F_A(omega)/(4 pi R)+O(R^-2).

Use coordinates with e3=d. Fix the accepted outer torus and housing from
fact_id be009316fe50f7a8:

    B={ (sqrt(x1²+x2²)-32/k)²+x3²<(8/k)² },
    C={ (sqrt(x1²+x2²)-32/k)²+x3²<(8/k-delta)² }.

Here delta>0 and the complete complex collar O_eta of boundary B are
exactly the fixed objects in that fact. Its actual continuation W_B of
U_B is known on G_C, not on the deeper drilled fluid in general.

Choose ONE sufficiently accurate finite design and then ONE strictly
positive h from that same fact, as specified in P §1, and freeze its
entire drilled material D=D_h, including the cavity, every channel,
rounding, and the already selected six-control root. This choice ensures
both an actual transverse conormal zero on boundary D and a nonzero
normal of U_D on some outer-wall patch. It changes neither k,d nor p.
No later sequence changes h or the finite design.

Put

    Gamma=boundary D, Sigma=boundary B,
    Omega=B\closure(D), q=partial_nu U_D|Gamma,
    T=U_D|Sigma, r=partial_N U_D|Sigma,
    q_B=partial_N U_B|Sigma.

The normals nu,N point from the corresponding material into its own
exterior. The complete shell Omega is connected and the wall gap is
positive. The inner wall Gamma is only assumed smooth. Sigma is the
actual analytic connected torus specified above. The actual q has a
transverse zero y0; r is analytic on Sigma and is nonzero on a proper
open patch O with closure(O) not equal to Sigma. Neither q nor r is
assumed globally nonvanishing.

Let E_D^+g denote the complete outgoing exterior Dirichlet solution with
trace g on Gamma. Define the complete complex propagation

    A g=gamma_Sigma E_D^+g.

The trial zero-wall derivative, for real whole-wall velocities, is

    V f=-A(q f),        L(f,sigma)=V f+r sigma.             (1)

Here r is NOT q_B. The derivative of the ordinary physical residual
U_B-U_D is instead E_D^+(q f)-E_B^+(q_B sigma).

## 2. A propagation normalization specified before testing the real map

For each integer s>=4 use the ordinary complex Hilbert Sobolev spaces
H^s(Gamma;C) and H^s(Sigma;C), with the complete induced metrics and
areas. For example the norm on Gamma is the square root of
sum_(j=0)^s integral_Gamma |nabla_Gamma^j g|². All real subspaces use
the real part of the same Hilbert pairing.

Define

    Y_s=A H^s(Gamma;C),
    ||A g||Y_s=||g||H^s(Gamma).                            (2)

A is injective, so (2) is well-defined. Y_s is a Hilbert range space
continuously embedded in every finite Sobolev space on Sigma. It is
defined by the ACTUAL COMPLEX outgoing map, before restricting any
source to real normal motion. In this norm A is an exact isometry;
the separated propagation loss has been canceled completely.

This probe's Y_s does not redefine the activation's common physical
observer norm. A complete outgoing trace on Sigma determines the whole
outgoing field on G_B and its complete FF4; no angular data are removed.

For comparison, also define the complex shape-map normalization

    Ahat f=-A(q f),  f in H^s(Gamma;C),
    Yhat_s=Ahat H^s(Gamma;C),
    ||Ahat f||Yhat_s=||f||H^s(Gamma).                      (3)

Ahat is injective at this regularity. This normalization absorbs q as
well as propagation, and still uses a complex map, not the inverse of
the real two-wall equation. One has Yhat_s subset Y_s as sets.

The maximal Sobolev domain on which (1) has values in Y_s is

    S_s={sigma in H^s(Sigma;R): r sigma belongs to Y_s},
    X_s=H^s(Gamma;R) x S_s,

    ||(f,sigma)||X_s²
       =||f||H^s²+||sigma||H^s²+||r sigma||Y_s².           (4)

This is a real Hilbert graph domain, and L:X_s -> (Y_s)_R is bounded.
Taking this maximal domain does not assert that it contains every
smooth outer velocity; its failure to do so is part of the conclusion.

## 3. Integrated normalized-domain obstruction

**Outer domain failure, including finite compatibility corrections.**
Every member of Y_s is real analytic on the entire actual torus Sigma.
For the patch O above,

    r C_c^infinity(O;R) intersection Y_s={0}.             (5)

In particular M_r:sigma -> r sigma is not a map from the full ordinary
smooth outer-wall space into Y_s. Every nonzero smooth bump supported
in O is an explicit failure. The same failure holds for Yhat_s.

More strongly, impose ANY finite list of real linear compatibility
functionals on C_c^infinity(O;R), and take their common homogeneous
kernel. Its image under sigma -> r sigma has infinite real dimension
modulo Y_s. It is not contained in Y_s+F for ANY finite-dimensional
real subspace F of C∞(Sigma;C). This includes the exact off-root flux
moment displayed in §4. All these velocities already satisfy the exact
zero/divisibility condition r sigma in r C∞(Sigma;R), including every
zero of r. Finite compatibility coordinates cannot repair this domain
failure. It persists under any change of source regularity whose
outputs are traces of homogeneous fields in a neighborhood of Sigma.

**Infinite near-kernel after exact propagation normalization.**
For every s>=4 there are real smooth full-wall f_epsilon, supported in
shrinking annuli around the SAME accepted transverse zero y0, such that

    ||f_epsilon||H^s=1,
    f_epsilon weakly tends to 0 in H^s as epsilon ->0,
    ||L(f_epsilon,0)||Y_s
       =||q f_epsilon||H^s <= C_s epsilon ->0.           (6)

No propagation singular value is left in (6). In an exact q-coordinate
z=q(y)=z1+i z2 near y0, one can take a fixed nonzero real smooth bump
psi supported in 1<|z|<2 and set

    f_epsilon(y)
      = epsilon^(s-1) psi(q(y)/epsilon)/a_epsilon,
    a_epsilon
      =||epsilon^(s-1) psi(q(.)/epsilon)||H^s,
    a_epsilon -> a_0>0.                                 (7)

The function is extended by zero on the rest of the COMPLETE Gamma.
The parameter epsilon localizes a velocity at fixed h; it is not a
new channel radius or a changing construction parameter.

For every fixed finite-dimensional subspace E of X_s,

    dist_X_s((f_epsilon,0),E) ->1.                        (8)

Thus no same-order estimate
dist_X_s(x,E)<=C||Lx||Y_s can hold. The conclusion remains true after
any bounded finite-codimensional target projection, or addition of
finitely many bounded control columns. The analogous estimate with
a compact remainder also fails. Arbitrary finitely many continuous
linear constraints on the inner H^s velocities can be imposed by
corrections tending to zero in H^s.

The sequence (6) is an obstruction for (2),(4), not for (3): the norm
in (3) deliberately normalizes it back to one. Nevertheless (5) remains
an outer-domain obstruction for (3). Replacing the geometric source
norm by ||q f||H^s also removes (6) only by abandoning control of
||f||H^s. No estimate with a stronger target norm or derivative loss
is refuted here.

**Exact actual-target membership question.**
The particular target -T belongs to Y_s if and only if U_B has a
single-valued continuation W to ALL G_D, solving Helmholtz there,
equal to U_B on G_B, locally H^1 up to Gamma and having trace
W|Gamma in H^s(Gamma). In that event the continuation is unique and

    A^-1 T=-W|Gamma,       ||T||Y_s=||W|Gamma||H^s.         (9)

For -T to belong to Yhat_s requires, in addition, the genuine
divisibility W|Gamma in q H^s(Gamma;C). This has not been established.
The accepted shallow W_B on G_C does not supply the continuation
in (9) through the cavity and channels in G_D. No nonmembership of
the particular -T is asserted.

## 4. Full real equation, zeros, adjoint and off-root flux

For smooth f and b the full equation (1) equals b precisely when

    Im(conjugate(r) V f)=Im(conjugate(r) b),
    b-V f belongs to r C∞(Sigma;R).                       (10)

At zeros of r the second condition is essential; there is no division
there. No conclusion here replaces (10) by only its first row.

Let Lambda^+ be the entire outgoing DtN of B and
Lambda^-v=conjugate(Lambda^+ conjugate(v)). Put

    lambda_*=i(r-Lambda^-T),
    ell(v)=Re integral_Sigma v conjugate(lambda_*),
    delta_*=Im(conjugate(r) Lambda^-T),
    Pi(T)=k/(16 pi²) ||F_(E_B^+T)||L²(S²)².

Native fact_id 3079f11ab880c409, restricted to its ordinary inner
velocities, or the full Green calculation in P §6, gives

    ell(V f)=0,  ell(L(f,sigma))=integral_Sigma sigma delta_*,
    ell(T)=-Pi(T),   r=q_B+Lambda^+T.                    (11)

Consequently an exact solution of L(f,sigma)=-T must satisfy

    integral_Sigma sigma delta_*=Pi(T).                  (12)

The countertest in (5) may impose integral sigma delta_*=0 on its
homogeneous variations. The inner near-kernel (6) satisfies ell(Vf)=0
exactly. Neither radiation nor original-plane work is discarded.

For an ordinary target dual density lambda, let v_lambda be the
incoming solution with zero trace on Gamma and source
-lambda delta_Sigma, and a_lambda=partial_nu v_lambda|Gamma. The full
real transpose is

    [L(f,sigma),lambda]_R
      =-integral_Gamma f Re(q conjugate(a_lambda))
          +Re <r sigma,conjugate(lambda)>_Sigma.          (13)

This does not determine a finite ordinary-control cokernel. In
particular the extra balanced phase-profile controls used to obtain
the annihilator count in native3079 are not present in (1). Its
weak-range result does not count the dual of the stronger Y_s norm.

## 5. Cost and scope

The fixed positive h, finite design, actual conormal derivatives,
gap, reach, complex collar and outgoing inverse enter C_s. No bound
uniform in h, design, or moving geometry is claimed. In (7),

    ||f_epsilon||C^j <= C_(s,j) epsilon^(s-1-j).

For s>=4 the C² norm tends to zero, so these are legitimate arbitrarily
small ordinary shape directions at the frozen complete body. Higher
fixed-order costs are not uniformly controlled for all j at once.
No nonlinear step, repeated trajectory, or original residual decrease
is inferred from the linear sequence.

This screen uses the entire outgoing map on the entire drilled
exterior, both entire walls, every mode, and actual accepted zeros.
It is distinct from N36's unweighted high-frequency smoothing test.
It does not import R019's near-radial analytic geometry, nonvanishing
real normal combination, axisymmetric reduction, or two-control count.

The unresolved questions for any replacement normalization are its
actual multiplier/reflection/divisor domains, its estimate with the
needed geometric norms and losses, and membership and price of the
actual residual. In particular no invariance of Y_s under conjugation
or multiplication by r has been proved or disproved here; the proved
domain failure is the explicitly stated map from the full outer
Sobolev/smooth source space into Y_s.

No full H, SECTION, original CB counterpair, universal impossibility,
or new verified fact is claimed. The bounded R45 screen returns without
an automatic successor.
