# Uniform two-parameter neighborhood of the second radial pole

Root author candidate, 2026-09-09. Not yet independently verified. This text
combines complete mathematical inputs, not their status labels. The original
unrestricted obstacle uniqueness problem remains unresolved.

## 1. Exact proposed statement

Fix k>0, d in S^2 and the coefficient-one incident wave exp(ik d dot x).
Let alpha,beta be the first and second positive zeros of spherical j_1,
r_*=alpha/k and R_*=beta/k. Fix nonparallel omega_1,omega_2 in S^2 such that
the exterior normal load g_* of the physical closed sphere S_(R_*) obeys

    Im(conjugate(g_*(R_*omega_1)) g_*(R_*omega_2)) != 0.

For R near R_* and epsilon>0, remove the two open geodesic disks of physical
radius epsilon, centered at R omega_i, from S_R. Let U_(R,epsilon) be its
exact finite-energy Dirichlet-screen total field with that incident wave
and an outgoing scattered part.

There exist h>0, rho>0 and epsilon_0>0 such that

    0 < r_*-h < r_*+h < R_*-rho,

and, for every real R with |R-R_*|<rho and every 0<epsilon<epsilon_0, some
direction theta_(R,epsilon) satisfies

    U_(R,epsilon)(r theta_(R,epsilon)) != 0
    for every r in [r_*-h,r_*+h].                         (1.1)

Consequently there is no nonempty open Omega with

    B_(r_*-h) subset Omega,
    closure(Omega) subset B_(r_*+h),
    U_(R,epsilon)=0 on the whole boundary of Omega.       (1.2)

No regularity or radial graph property of Omega is assumed. R may equal
R_* exactly; there is no prescribed relation between R-R_* and epsilon,
nor any bound assumed on the effective resonant amplitude. For each fixed
(R,epsilon) in this neighborhood, sufficiently thin smooth physical
thickening preserves (1.1)-(1.2), with thickness chosen last. No uniform
thickness rate is claimed.

This theorem concerns this two-window family and concentric sandwich. It
does not quantify over arbitrary original obstacles or arbitrary closed
zero components. A screen itself is not an admissible smooth obstacle;
the last assertion uses the complete physical thickening proof.

## 2. Complete inputs needed by this synthesis

The full following proofs must accompany any native submission:

1. Exact pole-removed screen equation, uniform small-support coercivity,
   disk moment limit, noncritical finite epsilon^3 detuning exclusion,
   and fixed-screen smooth physical thickening (M16 and its full appendix).
2. Complete finite-point-jet phase-kernel classification for the reduced
   spherical transfer T, including the polar exceptions (M19).
3. Actual bounded dark moment bridge when detuning=o(epsilon^3) (M20).
4. Unbounded dark bridge under the same detuning with |t_n| tending to
   infinity (new unbounded-dark proof).
5. Complete critical bright bridge, including q=0 and phase-aligned limits
   (new critical-bright proof).

These inputs prove nonzero radial segments of fixed positive width along
every sequence in their stated regimes. In input 3, the nonzero segment
is the exact phase projection step in its full proof, even though its
main statement emphasizes the resulting exclusion of Omega. Each proof
uses estimates and compactness valid along arbitrary sequences; no
continuity of the detuning family in epsilon is required. Their complete
proofs are to be checked afresh with this statement.

The new argument below supplies the missing large-detuning case and the
two-parameter uniform quantifier; neither is inferred from a list of
nearby verdicts.

## 3. Large detuning relative to epsilon cubed

Take any sequence epsilon_j -> 0, R_j -> R_*, for which

    |R_j-R_*|/epsilon_j^3 -> infinity.                    (3.1)

Write delta=R-R_*, sigma=j_1(kR)/(k j_1'(kR))=delta+O(delta^2).
Let E_R t=sqrt(C_R) theta dot t, C_R=3/(4 pi R^2), and let V have columns
sqrt(C_*) omega_i. In the exact pole-removed notation,

    (sigma I+M)t=b,  h=S(g_R-E_Rt),
    M/epsilon^3 -> kappa V V^T,
    b/epsilon^3 -> kappa Vg,
    U(r theta)=j_1(kr) E_Rt/[k j_1'(kR)] + P_R^reg h.     (3.2)

Here g=(g_1,g_2)^T, g_i=g_*(R_*omega_i), and kappa>0 is the constant-load
disk moment. The uniformity in R follows from removing the l=1 pole
before applying the disk limit. Since M/sigma ->0, finite-dimensional
inversion gives

    t ->0,
    (sigma/epsilon^3)t -> kappa Vg.                      (3.3)

There is no omitted dark contribution: (3.3) is the full three-vector
equation and the inverse tends to the identity in operator norm.
The smooth load g_R-E_Rt tends to g_*. Coercivity and the constant-load
disk limit give a uniformly bounded family of measures

    nu_epsilon=h dS/epsilon^3
        -> mu=kappa(g_1 delta_(omega_1)+g_2 delta_(omega_2))

on the unit sphere. Its total variation is bounded by the same estimate
||S f||_1 <= C epsilon^3 ||f||_infinity. Mixed kernel convergence implies

    W_epsilon=P_R^reg h/epsilon^3 -> W_0

in every fixed inner C^m norm. On r=r_*, W_0=R_*^(-2)T mu, where
T_l=j_l(alpha)/j_l(beta) for l!=1 and T_1=0.

Define the real rescaling of the resonant angular coefficient

    Y_epsilon=(sigma/epsilon^3) E_Rt/[k j_1'(kR)].

It tends to Y_0=kappa E_* Vg/[k j_1'(beta)]. The real and imaginary
coefficient vectors of Y_0 are independent: the real 3-by-2 matrix V
is injective, and the real and imaginary parts of g are independent by
the prescribed imaginary cross product. Moreover, up to a common real
nonzero constant,

    Y_0(omega_1)=g_1+q g_2,
    Y_0(omega_2)=q g_1+g_2,   q=omega_1 dot omega_2 in (-1,1).

Both values are nonzero. If either vanished, the two nonzero g_i would
be real-proportional; for q=0 this is immediate as well. Thus mu is a
nonzero atomic distribution supported away from the zeros of Y_0. The
complete finite-jet classification entails

    Im(conjugate(Y_0) W_0(r_* dot)) is not identically zero. (3.4)

Choose a direction where (3.4) is nonzero. C^1 convergence gives one
fixed positive half-width h along this sequence on which the analogous
residual remains nonzero. The exact equation is

    U = j_1(kr)(epsilon^3/sigma)Y_epsilon + epsilon^3 W_epsilon.

Since epsilon^3/sigma is real, its first term cancels exactly on taking
Im(conjugate(Y_epsilon) U). Thus U has no zero on the whole chosen radial
segment. Both signs of delta are covered; sigma is nonzero eventually
by (3.1). This proves the needed sequential large-detuning assertion.

## 4. Exhaustion of all simultaneous sequences

Let epsilon_j ->0 and R_j ->R_* be arbitrary. After passing to a
subsequence, s_j=(R_j-R_*)/epsilon_j^3 converges in the extended real line.

If |s_j| ->infinity, section 3 gives a nonzero radial segment of a fixed
positive half-width for all sufficiently large j in this subsequence.

If s_j ->s finite and

    s not in {0,-kappa C_*(1+q),-kappa C_*(1-q)},

the full noncritical synchronous proof gives such a segment.

If s is either negative critical bright value, the full critical-bright
proof gives such a segment, including q=0 when these two values coincide.

If s=0, the exact reflection in P=span(omega_1,omega_2) makes M_Pn=0.
The positive definite limiting planar block and sigma/epsilon^3 ->0
give bounded t_P and convergence V^T t_P ->g. The scalar normal amplitude
tau therefore has, on a further subsequence, either a bounded modulus or
modulus tending to infinity. In the bounded case, the full bounded-dark
moment proof gives the segment. In the divergent case, the complete
unbounded-dark proof gives it. These alternatives exhaust arbitrary
oscillations as well; no claim that the entire original amplitude
sequence falls into one alternative is needed.

Hence every simultaneous sequence has a subsequence along which a
radial nonzero segment has a fixed positive half-width, independent of
the selected index. Its direction may vary with that index.

## 5. A single neighborhood and width

Fix initially a positive width h_bar smaller than both r_*/2 and
(R_*-r_*)/4, and a radius interval avoiding all other angular poles.
Suppose the claimed uniform triple (h,rho,epsilon_0) did not exist.
For each integer j choose bounds h_j<=min(h_bar,1/j),
rho_j<=min((R_*-r_*)/4,1/j) within that interval, and epsilon_j^max<=1/j.
The negation then supplies R_j,epsilon_j with

    |R_j-R_*|<rho_j,   0<epsilon_j<epsilon_j^max,

such that every radial segment of half-width h_j about r_* contains a
zero of U_(R_j,epsilon_j). Indeed the desired property is exactly the
existence of at least one direction whose entire closed segment is
nonzero. Thus epsilon_j ->0 and R_j ->R_*.

Section 4 supplies a subsequence and a fixed h'>0 on which a direction
with a nonzero segment of half-width h' exists for every sufficiently
large selected j. Since h_j<h' eventually, its subsegment of half-width
h_j is also nonzero, a contradiction. We obtain some uniform h,rho,
epsilon_0; shrinking these constants as necessary imposes the explicit
inequality in section 1 and disjointness of the windows.

Any Omega in (1.2) has a first exit along the nonzero radial segment:
its inner ball inclusion and outer compact containment force a boundary
point between the two radial bounds. This contradicts the whole-boundary
zero condition and proves the stated consequence without smoothness of
Omega. Finally, for each fixed pair (R,epsilon), continuity gives a
positive minimum of the physical |U| on its compact nonzero segment.
The complete fixed-screen thickening convergence theorem preserves this
minimum for sufficiently small thickness. This proves the last assertion
and completes the candidate's claimed uniform scope.

## 6. Original goal boundary

This candidate fills all relative detuning and amplitude scales of the
specified two-window family near this isolated radial pole. It does not
rule out a zero surface outside the concentric sandwich, a different
window geometry, an independently moving outer wall, a separated zero
component enclosing old obstacle material, or a general rational closed
crossing replacement. None is assumed impossible. No distinct physical
same-far-field pair has been realized, and the original Goal remains
active and unresolved.
