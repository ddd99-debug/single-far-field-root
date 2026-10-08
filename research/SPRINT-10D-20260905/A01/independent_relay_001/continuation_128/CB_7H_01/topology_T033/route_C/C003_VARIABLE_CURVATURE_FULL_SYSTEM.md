# C003 — finite curved collar: exact nonmultiplicative geometry feedback

AUTHOR_RESEARCH / CHECKPOINT. An exact whole-mode local geometry/field
relation, not an endpoint or presumed inverse. This is the next mechanism
after C002 rejects straight and circular two-cut cells.

## Complete local object and physical distinction

Let gamma:[0,L]->R^3 be a unit-speed smooth planar curve with smooth normal
n(s) and fixed binormal b, n'=-kappa gamma'. Let Omega be a bounded smooth
connected planar cross section. Set

    X(s,y)=gamma(s)+y_1 n(s)+y_2 b,
    h(s,y)=1-kappa(s)y_1.

Assume h>=h_min>0 and X embeds the closed finite tube. These are explicit
positive-thickness and no-self-intersection premises, not a thin limit.
The channel side is a real zero wall if this collar lies in a lawful material's
own fluid. Its two ends are artificial fluid cuts. Giving them zero traces
does not by itself make smoothly attached physical caps or define a second
material. Full end/bend/root/outer geometry remains to be supplied.

This is a geometrically motivated field generator: variable curvature gives
an exact real control in a Hamiltonian evolution of the complete Cauchy data,
mixing the transverse spectrum. The motivation is the specific failure in
C002, not the mere legality of an arbitrary handle shape.

## Exact equations

The Euclidean metric is diag(h^2,1,1), volume density h. Put
f(s,y)=U(X(s,y)), v=h^-1 partial_s f. Then, with Dirichlet side trace,

    partial_s f = h v,
    partial_s v = -div_y(h grad_y f)-k^2 h f.             (1)

Every term follows by multiplying the Euclidean Helmholtz equation by h.
The second variable is the flux density associated with coordinate measure
dy on an end cut; it is not an independently assignable source. The true
unit end conormal is +/-h^-1 partial_s f=+/-v, and the end surface area is dy.

Let phi_n be a complete real orthonormal Dirichlet cross-section basis,
-Delta_y phi_n=lambda_n phi_n, all multiplicities retained. Set

    Y_mn=int_Omega y_1 phi_m phi_n,
    K_mn=((lambda_m+lambda_n)/2-k^2)Y_mn.

Then (1) is exactly

    f' = (I-kappa Y)v,
    v' = (Lambda-k^2 I-kappa K)f.                        (2)

The identity for K follows by integration by parts:
int y_1 grad phi_m.grad phi_n=(lambda_m+lambda_n)Y_mn/2.
There are no discarded angular or evanescent modes. The unbounded operators
are interpreted in the energy/conormal trace spaces, or weakly against each
eigenfunction; (2) is not asserted to be a bounded l2 ODE with a freely
solvable Cauchy problem. Elliptic Cauchy propagation may be ill posed.

Because Y and K are real symmetric, for any two actual solutions a,b the
sesquilinear Wronskian

    W_ab(s)=<v_a,f_b>-<f_a,v_b>

is constant. It is the exact Green flux. In particular Im<v,f> is conserved.
This is a constraint on actual control, not controllability.

## First check of a genuinely infinite coupling

For the real principal transverse eigenfunction phi_1 choose its positive
sign. y_1 phi_1 does not have finite Dirichlet spectral support. Otherwise
it would be a finite eigenfunction sum, and its Laplacian would have zero
boundary trace. But

    -Delta(y_1 phi_1)=lambda_1 y_1 phi_1-2 partial_1 phi_1.

At a smooth boundary point with nonzero first normal component, the Hopf
normal derivative of phi_1 is nonzero, so partial_1 phi_1 is nonzero there.
Such a point exists on a bounded smooth domain, for example a support point
maximizing y_1. This contradicts zero boundary trace. Thus infinitely many
Y_m1 are nonzero. All eigenfunctions here are smooth up to the smooth boundary;
the principal-mode argument uses only a standard Hopf maximum principle for
-Delta phi_1=lambda_1 phi_1, phi_1>0.

Accordingly variable curvature actually introduces an infinite transverse
coupling in (2), even from a lowest-mode datum. It cannot be represented by
retuning finitely many straight-channel eigenvalues. This observation gives
a physical input absent from the failed straight mechanism. It is not an
estimate that the generated tails have the required size/sign/phase.

## First-order response, solely as a diagnostic of (2)

For a straight reference f_0=phi_n sin(beta_n s), beta_n^2=k^2-lambda_n>0,
and kappa=epsilon a(s), the pulled-back Helmholtz operator expands as

    L_0 f + epsilon[2a y_1 f_ss+a' y_1 f_s-a partial_1 f]
    +O(epsilon^2)

when the bracket is evaluated on a reference Helmholtz solution. Therefore
the first variation w obeys, in the interior with the indicated side trace,

    (partial_s^2+k^2-lambda_m)w_m
       =Y_mn[(2beta_n^2-(lambda_m-lambda_n)/2)a sin(beta_n s)
                         -beta_n a' cos(beta_n s)].       (3)

We used <phi_m,partial_1 phi_n>=-(lambda_m-lambda_n)Y_mn/2.
Equation (3) is a diagnostic calculation, not a paid nonlinear approximation
to a physical root; (1)-(2), not (3), define the proposed mechanism.

## First nonautomatic physical equation, including same-p realization

Denote the complete actual zero-side collar Cauchy relation by C_kappa;
this is a relation, not an inverse, and retains every Dirichlet kernel.
Let E be the rest of the same complete connected exterior, with every actual
wall imposed. Its two-port original-p relation is E_p. Any physical state
must meet

    (f_0,f_L;v_0,-v_L) in C_kappa,
    (f_0,f_L;-v_0,v_L) in E_p.                           (4)

End orientations are written in their outward directions. For a second
material one needs its OWN actual relation plus the equality on the unbounded
common fluid, and separate fields in every hidden common-fluid component.
No equality is inferred there. For both materials, independently,

    S_j q_j=p throughout D_j, U_j=p-S_j q_j throughout G_j,

and every new full physical wall is zero. Merely arranging a kernel of
C_kappa at zero end traces does not impose (4), the second layer identity,
or the smooth cap/root walls. No field is evaluated in opponent solid.

## Genuine obstruction left by the calculation

At zero end traces, the collar field lies in the finite-dimensional full
Dirichlet eigenspace at k^2 of this finite curved domain. A one-dimensional
real eigenspace would make U a constant complex multiple of a real field on
an open set; unique continuation and the incoming/outgoing asymptotics exclude
that for a physical U. Thus at least two real eigendirections are necessary.
No simplicity was assumed or asserted; accidental/higher degeneracies remain.
Tuning that degeneracy still leaves the ACTUAL two real Cauchy feeds in (4)
to be aligned with its conormal space, an infinite set of equations.

The presently unproved arrow is whether the genuine curvature coupling in
(2), together with finite whole-material design, can realize this same-p
two-source condition and smoothly close TWO different whole zero walls.
No right inverse, controlled near-root, tail estimate, cumulative budget or
finite endpoint has been obtained. The positive result here is the explicit
all-mode real geometry coupling; the CB target remains unresolved.
