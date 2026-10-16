# R003/B: one real source-action value for all finite arrivals of the same S

RH_MODE=RETHLAS_ONLY. Author derivation, not independently reviewed. The
original fixed unit plane, actual q, both phases, full source integrals,
all resonant modes and the exact M004 component S are unchanged.

## Statement

Use G, Omega=G x G*, P=(z-a0)(w-conjugate(a0)), and the actual logarithm
cover X={(z,w,ell): (z,w) in Omega, exp ell=P}. Let U,U# be the two actual
phase fields on X. There is a holomorphic function Psi on X such that

    dPsi=alpha(U,U#),
    alpha(f,g)=g(f_z dz-f_w dw)-f(g_z dz-g_w dw).       (C1)

Normalize Psi=0 on the physical outer-wall germ used to construct S. Then

    Psi|S=0,              Psi#=Psi.                   (C2)

Here the lift of S to X is its canonical M004 lift. On the physical inner
wall Psi has a constant real value c_-. Every finite arrival with finite
actual ell has a unique one-sided trace of Psi, and that trace is zero.

In particular, for every such source-corner arrival there is an exact
quadratic source-action equality (C8) below. Its value is the SAME real
constant -c_- for every arrival of this S, with each actual integer turn
retained. For a mixed arrival the full characteristic action is (C6).

This is a necessary component-selection condition. It is not a sign law,
does not assert c_- is nonzero, and does not exclude the actual S.

## 1. Covering topology and exactness

Each planar Jordan exterior G has fundamental group Z, measured by winding
about a0; the conjugate exterior has its own positively oriented generator.
Thus pi_1(Omega)=Z². The induced map P_* is (m,n)->m+n, since each factor
has its corresponding winding. The exponential covering is the universal
cover of C*, so its pullback X is connected: P_* is onto. The fundamental
group of X identifies with ker P_*={(m,-m):m in Z}. Equivalently, lift an
Omega loop by continuing ell; it closes exactly when m+n=0, and an Omega
homotopy lifts uniquely. This explicitly identifies every X loop with an
integer multiple of the physical generator. No coordinate projection of
S, finite degree, or boundary regularity of S is involved.

The physical map x -> (z,conjugate(z),log|z-a0|²) sends an exterior loop
around the inner material to (1,-1), hence represents that generator.

Direct differentiation gives d alpha(f,g)=
-2(g f_zw-f g_zw)dz wedge dw. The Helmholtz equation
f_zw=-(k²/4)f therefore proves alpha(U,U#) is closed on X. On the
physical inner-wall trace U=U#=0, so alpha=0. Approximate that wall by
smooth exterior parallel loops. The actual fields are C1 to the wall and
the integrals of alpha tend to zero. All these loops represent the same
generator, and closedness makes their period equal. Thus the generator
period is exactly zero, and every closed-path integral in X is zero.

Path integration from one point now defines a global holomorphic primitive.
This is a direct exactness proof, not an invocation of a simply connected
cover that X does not possess. It uses the complete actual inner zero wall.

## 2. Exact value on S, physical reality and reflection

At every point of the canonical lift S, both U and U# vanish. Therefore
alpha(U,U#) vanishes as an ambient covector there, and the pullback dPsi
is zero. Since S is connected, Psi is constant on S. Set that constant to
zero using its physical starting germ.

On physical x,y, write j=Im(conjugate(U) grad U). The characteristic
identity d_minus f=i(f_x dy-f_y dx) gives

    alpha(U,U#)=-2(j_x dy-j_y dx).                    (C3)

It is real. Consequently Psi is real along every physical exterior path
from the starting wall. Its source-wall trace is therefore a real constant
c_-, because alpha=0 tangentially there. There is no proof that c_-=0.

The involution on X is

    j_X(z,w,ell)=(conjugate(w),conjugate(z),conjugate(ell)).

It is well-defined because P#=P. Under this involution the two fields are
exchanged and the operation d_minus changes sign. These two signs cancel:

    conjugate(j_X^* alpha(U,U#))=alpha(U,U#).

Thus Psi#-Psi is constant. It vanishes on the real starting germ by the
chosen normalization, so Psi#=Psi everywhere. Reflected arrival actions
are conjugate; (C2) makes both equal zero. This does not produce a norm.

## 3. The regularity actually needed at finite arrivals

Fix any finite lifted closure point (z_b,w_b,ell_b), including a source
corner. Since a0 is strictly inside the material, P is nonzero there. A
local logarithm L0 of P is smooth across that point; ell_b selects one
integer sheet. In that chart U=V-H(L0+2pi i n)/(4pi), and similarly for
U#. The full source construction supplies C1 one-sided extensions of U,U#
in the product of exterior closures. M008 proves even C2; only C1 is needed
here. Thus all coefficients of alpha(U,U#) extend continuously and are
bounded in a sufficiently small chart.

A smooth boundary has local bi-Lipschitz flattening to a half-plane. The
product of two such charts, or a boundary chart and an interior disk, is
locally uniformly path-connected: two points of the open product can be
joined inside a slightly larger chart by a path of length at most a fixed
constant times their Euclidean distance. One can construct the path by
straight segments in flattened coordinates and move boundary segments an
arbitrarily small distance inward. A primitive difference is the integral
of alpha on that path. The bounded-coefficient estimate makes Psi locally
Lipschitz on the open product and hence gives a unique continuous extension
to its closure.

This proves the trace for arbitrary approaches, including tangential
sequences and corners; no rectifiable arrival path in S is required.
If ell tends to finite ell_b, its local integer sheet is eventually fixed.
Therefore any finite, finite-sheet arrival sequence from S satisfies

    Psi_e(z_b,w_b,ell_b)=0.                            (C4)

Applied to A's finite-sheet arrival support, this is a pointwise trace
conclusion at almost every arrival. It does NOT integrate dPsi against
an arrival probability measure, orient that measure, or transport a period
through a weak limit. No uniform integrability of source terms is inferred.
The zero trace itself is integrable because it is identically zero; separate
unbounded pieces of a source-action expression need their own estimates.

## 4. Full mixed characteristic action

Consider a finite arrival (b,w0,ell0), b=gamma(t), w0 in G*. Begin at the
physical source corner (b,conjugate(b)) and choose a path chi in the
w-exterior closure to w0 whose winding yields the ACTUAL ell0. One may
take its interior except at the initial point, with a short smooth departure
from the source wall. Along the path define the complete traces

    f_b(w)=U^{ee}_e(b,w),     g_b(w)=U^{#;ee}_e(b,w),

continued on that same path. Explicitly the N2b traces retain

    f_b=U^{ie}(b,w)-(i/2)A_t[q](b,w),
    g_b=U^{#;ie}(b,w)-(i/2)A_t[conjugate(q)](b,w),     (C5)

with the actual common deck contribution where applicable. Both mixed
source integrals, including their regular E terms and the original plane,
remain in (C5). Because dz=0, the primitive difference is exactly

    -c_- = Psi_e(b,w0,ell0)-Psi_e(b,conjugate(b),physical)
         = integral_chi [f_b dg_b-g_b df_b].          (C6)

At an actual arrival both endpoint values are zero, so (C6) also equals
2 integral_chi f_b dg_b. This is a signed bilinear action. It is not an
integral of |f_b|²: away from the physical diagonal g_b is not conjugate(f_b).
Changing the path by a physical-generator loop does not change (C6), since
the primitive is global. Changing its total deck changes the specified
arrival and is not permitted.

The reflected w-source-face formula follows by conjugating (C6) with
j_X and exchanging the characteristic coordinates. It gives the same real
number -c_- for the reflected actual arrival.

## 5. Source-corner action with all actual integer turns

Let an arrival have base (gamma(t),conjugate(gamma(u))). Extend gamma and
q periodically to the real line. Choose the unwrapped final t=t_lift so
that the oriented source path from u to t_lift represents its actual
logarithmic sheet. This integer is fixed by ell0, not by a subsequent
choice designed to solve the equations.

Along that path, for every intermediate v, define

    A(v)=integral_u^v J((gamma(v)-gamma(s))
                    (conjugate(gamma(u))-conjugate(gamma(s))))q(s)ds,
    B(v)=integral_u^v J((gamma(v)-gamma(s))
                    (conjugate(gamma(u))-conjugate(gamma(s))))
                    conjugate(q(s))ds.               (C7)

The exact corner trace is U=(i/2)A(v), U#=(i/2)B(v) on this path.
This identity starts at zero at v=u and remains correct through every
full source turn by the original Hankel deck rule. A full positive turn
adds -H to A and -H# to B at its endpoint. Intermediate terms also change;
one may not insert only a final integer correction into the action.

Since dw=0, substitution in alpha gives the concrete global relation

    A(t_lift)=B(t_lift)=0,
    -1/4 integral_u^{t_lift} [B(v) A'(v)-A(v) B'(v)]dv
                = -c_- in R.                        (C8)

The left side is the SAME number for every finite, finite-sheet corner
arrival of the same S. This last assertion uses connectedness of S and
global exactness, not independent arbitrary corner choices.

The moving endpoints are not hidden in notation: with tau(v)=gamma'(v),

    A'(v)=q(v)+tau(v) integral_u^v partial_z J_{gamma(s)}
                         (gamma(v),conjugate(gamma(u)))q(s)ds,
    B'(v)=conjugate(q(v))+tau(v) integral_u^v partial_z J_{gamma(s)}
                         (gamma(v),conjugate(gamma(u)))conjugate(q(s))ds.

These include both local densities and the complete nonlocal derivative
terms. The endpoint kernel equals J(0)=1. Thus (C8) is exactly the full
source-cut quadratic formula, not a fixed-endpoint approximation.

## 6. What is new and what remains unpaid

The local corner equations A(t_lift)=B(t_lift)=0 do not by themselves
encode a signed area of the preceding cumulative source potentials. The
same connected actual component imposes the common real action (C8), and
analogously (C6) at mixed arrivals. These formulas can be added pointwise
to the A/M finite-sheet arrival support without an arrival-length estimate.
They do not require a finite set of arrivals or a smooth limiting boundary.

The distinction between common zeros and a common primitive value is real.
For the positive-frequency toy field

    u(x,y)=sin(a x) exp(i b y),  a,b>0,  a²+b²=k²,
    u#(x,y)=sin(a x) exp(-i b y),

direct differentiation gives the entire primitive

    Psi_toy(x,y)=b x-(b/(2a))sin(2a x),
    dPsi_toy=alpha(u,u#).

All lines x=m pi/a consist of common zeros, but their primitive values
are b m pi/a and differ. This tests the implication that endpoint common
zeros automatically have one action value. It is not an actual scattering
field, has no compact Jordan source, and is NOT a counterexample to the
original target. It only establishes that the new action equality is
additional component information rather than a consequence of two scalar
endpoint values alone.

No sign is established for (C6) or (C8), and the original nonzero pairing
N=||F||²/(2pi)>0 does not supply one: its mixed symmetric Green form beta
has the already balanced period law in SOURCE_FLUX_DRAFT_001.md, whereas
alpha(U,U#) has zero physical period. Conjugation exchanges these signed
actions and leaves their reality condition; it does not produce positivity.

The first unpaid implication is that the original plane-wave source cannot
support the full actual finite-arrival set with one common real action
(C6)-(C8), together with its two phase-value equations and A's coupled
moment/marginal conditions. No proof or sign estimate establishes that
incompatibility yet. In particular a current primitive cannot be promoted
to a uniqueness theorem merely by naming it.

## 7. Dependencies and reproduction

Bearing proofs: assigned R002 N2b full source-cut construction, I complete
product source, M004 actual lift, M008 C1 trace regularity, and L's scoped
audit. A/BOUNDARY_MEASURE_001.md was read in full to state its conditional
pointwise consumer; this author argument does not independently certify
A's measure theorem or import its external sources.

Native query 002 returned no applicable result and no returned theorem is
imported. All proof steps above are direct topology, differentiation,
path integration and the full local source identities. Reproduce the
cover's kernel subgroup, evaluate its generator period, fix the outer-wall
normalization, and insert (C7) before differentiating. No whole-problem
verification or numerical calculation is performed.
