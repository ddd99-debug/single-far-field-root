# Fixed-data fibres: an explicit local geometric theorem and its limits

Status: independent analytic working proof, not fresh-native verified. The
local-uniqueness endpoint is classical, not a novelty claim. The original
fixed-plane inverse-obstacle uniqueness problem remains unresolved here.

Fix k>0, d in S^2, and the coefficient-one incident field exp(ik d·x).
An admissible obstacle is a nonempty bounded open one-sided C-infinity set
D in R^3 whose exterior R^3\closure(D) is connected. Neither D nor its
boundary is assumed connected. F(D) denotes its full complex far field at
this single prescribed k,d, with the sound-soft boundary condition and
outgoing scattered field.

## T1. Quantitative local uniqueness, including nonnested competitors

Fix an admissible reference D0, let Gamma=boundary(D0), and take rho>0 so
Phi(q,t)=q+t nu(q) is a one-to-one smooth tubular coordinate map on
Gamma x (-rho,rho). Here nu points out of D0. Let K be the supremum of
the absolute principal curvatures of Gamma. For a smooth real function f
with |f|<rho, define D_f to agree with D0 outside the tube and, in the
tube, to occupy t<f(q).

Let D1=D_f1 and D2=D_f2. Put

    a=max(||f1||_infinity,||f2||_infinity),
    eta=||f1-f2||_infinity.

Assume a<rho, a K<1 and

    k eta (1+a K)/(1-a K) < pi.                    (L)

If F(D1)=F(D2), then f1=f2 and D1=D2. The functions may change sign
relative to each other, their zero-difference set can be singular, and
the difference domains need not be Lipschitz or have finitely many
components. There is no gradient-size, nesting or small-obstacle-diameter
assumption. Being a global graph in this fixed tube is essential.

For example, with the convention 1/(2K)=infinity if K=0, set

    a0=min(rho/2, 1/(2K), pi/(12k)).

F is injective on the entire normal-graph neighbourhood ||f||_infinity<a0.
This is an actual nonlinear local theorem, not an inverse-function-theorem
consequence of the linearized map. The neighbourhood contains a C2-open
neighbourhood of D0 in the usual topology of smooth embedded boundaries.

## T2. Consequences for a fixed far-field fibre

In the geometric C2 topology on the original C-infinity obstacle class,
every fibre {D:F(D)=F0} is discrete and has no accumulation at another
admissible point. Its intersection with every compact subset of that
geometric space is finite. A continuous map from a connected parameter
space into one fibre is constant; in particular no nonconstant continuous
same-data path exists within the admissible class. These conclusions
also hold for its finer C-infinity topology.

No global compactness of the unrestricted class or of one fibre is
asserted. An infinite same-data sequence, if one existed, would have to
escape every compact subset of the admissible geometry space. We neither
construct such a physical sequence nor rule it out.

## T3. Injective shape derivatives alone do not supply T1

There is a C-infinity map on the real Hilbert space l2 with values in
l2 x l2 whose derivative is injective at every point, yet the zero fibre
has a sequence of distinct points converging to zero. One explicit map is

    A(x)_n = e^(-n^2)/n * (sin(n x_n), 1-cos(n x_n)), n>=1.

Its zero fibre contains (2pi/n)e_n. This is a logical counterexample to
an abstract infinite-dimensional implication, not a scattering field or
an admissible obstacle counterpair.

## T4. Local discreteness does not imply global uniqueness

Even a proper smooth locally injective map on a connected parameter
space can have a two-point fibre: B(t)=(t^2-1,t(t^2-1)) on R has an
everywhere injective derivative and B(-1)=B(1). Accordingly T1/T2, even
supplemented by fibre compactness, establish at most finiteness unless
another argument rules out separated components of the fibre.

The first open physical arrow is exclusion of distinct geometrically
separated equal-data obstacles in the original class. A proof that every
same-data fibre is connected would suffice together with T2, but no such
proof is supplied or assumed. A geometric interpolation of two obstacles
does not automatically preserve the measured far field.

## Provenance boundary

Stefanov--Uhlmann already proved single-frequency, single-incidence local
uniqueness for general C2 sound-soft obstacles using a small enclosing
difference region. Their author preprint was read completely. The present
normal-fibre estimate gives an explicit geometry-based sufficient radius
and spells out the nonnested energy argument; no priority is claimed for
it. Sources and precise reading limits are recorded separately.
