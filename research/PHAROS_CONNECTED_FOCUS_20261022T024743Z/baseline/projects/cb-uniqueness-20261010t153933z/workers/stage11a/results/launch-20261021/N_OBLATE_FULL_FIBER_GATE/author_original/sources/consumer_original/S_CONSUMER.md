# Final integrated statement: the complete conditional consumer

Fix k>0 and d in the real unit sphere before all geometry, and retain
p(x)=exp(ik d·x) with coefficient exactly one. A legal CB obstacle is a
nonempty bounded path-connected open material in R3, with a complete
compact connected one-sided embedded smooth boundary and connected own
exterior. Smooth means C-infinity. For any such C, let U_C=p+s_C be its
actual sound-soft total field on all G_C=R3\closure(C), with outgoing
s_C. The complete complex FF4 convention is

    s_C(r theta)=exp(ikr) F_C(theta;d,k)/(4pi r)+O(r^-2).

Let u_C denote its material-zero extension, in H1_loc(R3).
All H1 norms below include the function and its three weak first
derivatives on the entire indicated ball.

Fix arbitrary c in R3, a>0 and s>0. Put eta=d·omega and
omega_perp=omega-eta d. Define

    X(xi,omega)=c+a[sqrt(1+xi²) omega_perp+xi eta d], xi>0,
    K={c+y: y·d=0, |y|<=a},
    A0=K union {X(xi,omega):0<xi<s, omega in S²}.

The square root is positive on the real axis. Off K, xi(x)>0 and
omega(x) are the unique real inverse coordinates. Extend xi by zero on
K. For b>0 set

    N_b=K union {0<xi<b},       K_b=closure(N_b).

Thus N_b is the open oblate ellipsoid with transverse semiaxis
a sqrt(1+b²) and axial semiaxis ab. The notation K_b always means the
whole closed ellipsoid, not only its wall or a neighborhood chosen later.

For S>0 define the complex quadric and its bounded angular neighborhood by

    Q={omega in C3:omega·omega=1},
    Q_S={omega in Q:|Im omega|<S},       ||g||_S=sup_Q_S |g|.

The dot is bilinear; the norm is Hermitian. Closure is in Q.
Let g be holomorphic on a neighborhood of closure(Q_S), real on S².
The complete known material is

    D_g=K union {x outside K:0<xi(x)<s+g(omega(x))}.       (C.1)

All constants in what follows are chosen before g and before a competitor.

First fix the radial upper level and two physical ball radii

    ell=s+2+1/a,
    r=|c|+a sqrt(1+ell²)+2,       L=r+3.

Use the complete internal module Z on the disk K and the balls B_r(0),
B_L(0). Choose its epsilon_0>0, M_res<infinity and fixed original-plane
load ell_p, and put

    C_B=M_res ||ell_p||_(H1(B_L)').

The uniform estimate concerns every individually smooth admissible B
with closure(B) contained in N_epsilon_0(K). It requires neither
containment of K nor any convergence, capacity or topology hypothesis.

Next use complete internal module O for A0. Choose its physical open
annulus P compactly contained in the relative interior of K, and j_*>0,
so the actual reference face jump has modulus at least j_* on closure(P).
Let H0 be the exact C142 actual continuation of U_A0 off K.
Choose one positive delta, and then one positive b_c, satisfying

    0<delta<min(1, |P|j_*²/[16(1+C_B²)]),
    sup_(y in closure(P)) |H0(y±delta d)-H0^±(y)| <= j_*/8,
    0<b_c<min(1,s/4,epsilon_0/(4a),delta/(4a)).          (C.2)

Both signs in the reference estimate are required. Such choices exist
by O's actual physical face charts. In particular
|P|j_*²/(8delta)>C_B². No later perturbation is used in choosing delta.

Now fix the compact real shell, observation sheets and exterior seed

    Acal=X([b_c/4,ell]×S²),
    Sigma_±={y±delta d:y in closure(P)},
    Q_ext=X((s+1,s+3/2)×S²).                            (C.3)

Write T_tau(Acal)={z in C3:dist(z,Acal)<tau}, with complex Euclidean
distance to this real compact set. The proof constructs tau_geom>0
from the fixed geometry, such that H0 has one holomorphic Helmholtz
realization on T_(2tau_geom)(Acal), with nonsingular reference inverse
coordinates there. Both sheets lie in the interior of Acal. The set

    Omega_c=X((b_c,ell)×S²)                             (C.4)

is a single connected real open region, disjoint from K_b_c, containing
neighborhoods of both sheets and Q_ext. Explicit paths are proved below.

Here is the entire independent ACTUAL forward/continuation interface.

**F1 — fixed parameters and all shapes.** After (C.2)–(C.3), supply finite
S>0, a fixed 0<tau<=tau_geom, a positive epsilon_F, and a finite
nondecreasing function m:[0,epsilon_F)->[0,infinity), with m(0)=0 and
m(e)->0 as e decreases to zero. These objects may depend on k,d,c,a,s,
the fixed delta/core/shell, S and tau as appropriate, but never on g or
any competitor. The remaining conditions hold for EVERY g in the stated
strong Q_S class with e=||g||_S<min(epsilon_F,s/4,1/4).

**F2 — one whole continuation.** Supply a single-valued holomorphic
function H_g on ALL T_tau(Acal), not a collection of unrelated germs.

**F3 — actual homogeneous equation.** On that whole complex domain,

    (partial_z1²+partial_z2²+partial_z3²+k²)H_g=0.

**F4 — physical identification on the fixed seed.** For every real
x in Q_ext, H_g(x)=U_(D_g)(x), for the complete body (C.1), the original
coefficient-one p, and its actual outgoing solution. The seed lies in
the true exterior by the size condition in F1.

**F5 — quantitative whole-tube control.**

    sup_(T_tau(Acal)) |H_g-H0| <= m(e).                 (C.5)

This is a field estimate at a fixed positive distance from K.
No value, trace, energy or uniform limit of H_g at xi=0 is requested.
A bound C_F e with a fixed finite C_F depending on the frozen
core/height/tube is a sufficient instance. All active angular orders of
the actual perturbed response are included. F1–F5 contain no unknown B,
matched-data assumption, competitor wall, norm or confinement premise.

**Conditional full-fiber theorem.** For every fixed k,d,c,a,s and every
interface F1–F5 with the preceding order of choices, there exists
epsilon>0, depending only on these fixed data and the supplied interface,
such that every allowed g with ||g||_S<epsilon defines a legal CB body
D_g and has

    {B: B is any original legal CB obstacle and
         F_B(theta;d,k)=F_(D_g)(theta;d,k) for every theta in S²}
                              ={D_g}.                 (C.6)

There is no extra assumption on B's topology, smooth-chart constants,
size, location, analyticity, closeness, response, capacity, spectrum,
focal containment or radial shape.

The only native fact invoked is f0504a2b98a31670, parts 2 and 4.
Its C142 C0–C4 inputs and the entire global ambient C1-map hypotheses
are paid in P.md before applying it. Its conclusion retains the
complete known-side filled region, including hidden common fluid.
The new argument then forces any distinct competitor into K_b_c and
contradicts its ACTUAL H1 budget by the fixed-height slice energy.

The two original modules remain unverified internal proofs in this
candidate. No new accepted fact or unconditional perturbed-oblate
theorem is claimed. Supplying F1–F5, a whole independent read, and an
authorized whole gate are separate future actions. No general CB
uniqueness, nonaxial known reference or all-C1-small analytic class is
asserted.
