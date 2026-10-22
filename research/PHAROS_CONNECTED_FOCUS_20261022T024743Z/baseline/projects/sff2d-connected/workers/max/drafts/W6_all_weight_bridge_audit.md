# S_W: exact remaining bridge and failure of two uniform-transfer plans

Status: author analysis and source audit, not a native fact. No native
submission is authorized by the current TASK. S_W is neither proved nor
refuted here. The complete source terms of fact f6548348a72fbee7 remain in
force, and no equality of full far fields is imposed or sought.

## 1. Scope recovered at the start of the round

The fixed original k,d and coefficient-one plane wave are unchanged.
Fact 20f9e688b3a33c06 disproves the old C_W implication by an actual nested
pair with a negative finite-weight matrix. Fact 0535d8ff0f63926f constructs,
for each fixed S>0, actual nested zero-row families positive at every phase
and direction for 0<sigma=L tau<=S. Its constants and bodies may depend on
S. It does not settle S_W, which asks for a nonpositive phase pressure at
some weight for every distinct actual nested zero-row pair.

No new fixed-S construction or first-moment theorem is attempted below.

## 2. The quantity the estimate must control

For either actual obstacle j let q_j be its physical normal derivative and
write, for tau>=0 and unit a,

T_j(tau,a)=integral_boundary j exp(2tau a.x)(a.nu_j)|q_j|^2 ds,
C_j(tau,a)=integral_boundary j exp(2tau a.x)(a.nu_j)q_j^2 ds.

These are exactly tr P_j and chi(P_j), by entrywise algebra. Consequently

lambda_min(Delta P)=(Delta T-|Delta C|)/2.                              (A)

This is bookkeeping inside the reduction, not a proposed new fact. It makes
clear why a scalar weighted source norm or a trace-pressure sign is
insufficient. At zero weight fact f6548348a72fbee7 supplies the complete
physical far-field encodings. Away from zero, its outer trace and cross
terms cannot be omitted to estimate (A).

## 3. Quantitative form of the support-cap tail argument

This calculation refines the existing qualitative endpoint note; the
endpoint positivity itself is historical and is not counted as new.

Rescale an actual nested pair by L: B_(j,L)=L^(-1)j_L, K=kL, and define
w_(j,L)(y)=q_(j,L)(Ly)/k and W_(j,L)=(Re w,Im w)^T. The normalized pressure
Pi_(j,L)=P_(j,L)/(k^2 L) is the boundary integral of
exp(2sigma a.y)(a.nu)W W^T, with sigma=L tau and rescaled arclength.

Suppose the rescaled geometries have uniform strict containment and support
regularity. Choose r>0 so that, for every pair under consideration and every
a in S^1,

h_(Omega,L)(a)-h_(D,L)(a)>=4r,
h_(Omega,L)(a)-a.y>=4r whenever a.nu_Omega(y)<=1/2.                     (B)

Here h_(j,L)(a)=max_closure(B_(j,L)) a.y. Such an r exists for a compact
smooth strictly convex family with a positive nesting gap, including a
sufficiently small geometric neighborhood of two fixed separated reference
bodies. For a general fixed smooth pair the same statement follows by
compactness: a support point has outward normal a, so it cannot satisfy
a.nu<=1/2. No source estimate is used to obtain r.

Choose a continuous function chi:[0,infinity)->[0,1], equal to one near
zero, positive on [0,1/2), and zero on [1,infinity). Define

G_L(a)=integral_boundary(B_(Omega,L))
 chi((h_(Omega,L)(a)-a.y)/r) W_(Omega,L)(y)W_(Omega,L)(y)^T ds_y,

m_L=inf_(a in S^1) lambda_min G_L(a),
B_L=sum_(j=D,Omega) integral_boundary(B_(j,L)) |w_(j,L)|^2 ds.

Every cutoff cap has a.nu>1/2 and height a.y>h_(Omega,L)-r. Drop all
remaining nonnegative outer contributions. Bound the negative outer
contribution by its full source norm, using its height at most h_(Omega,L)-4r.
Bound the subtracted inner contribution in absolute value, using the first
inequality in (B). For every unit real phase b this gives

b^T Delta Pi_L(sigma,a)b
 >= (m_L/2) exp(2sigma(h_(Omega,L)(a)-r))
       -B_L exp(2sigma(h_(Omega,L)(a)-4r)).                             (C)

Thus the explicit sufficient tail threshold is

sigma > (1/(6r)) log(2B_L/m_L).                                       (D)

The maximum with zero can be used when the logarithm is negative.

For each fixed actual pair m_L>0. Indeed, a zero quadratic form of G_L
would make one real phase of q_Omega vanish on an open boundary arc.
The same real phase of U_Omega has zero Dirichlet data there. Extending it
by zero across the arc gives a distributional Helmholtz solution; the two
zero Cauchy traces remove the interface distributions. Interior analytic
regularity and unique continuation make that phase zero in the connected
complete exterior. This is incompatible with its nonzero real phase of
the incident plane wave plus an outgoing field tending to zero at infinity:
on a line y=z d+R e, e perpendicular to d, choose z so that
b_1 cos(kz)+b_2 sin(kz) is nonzero and send R to infinity. The cap matrices
are continuous in a, and compactness gives the positive minimum. This
argument supplies no rate for m_L as L grows.

For the fixed-shape high-frequency families B_L is bounded above, using the
global physical source bound, and is bounded below away from zero, using an
illuminated compact on which V tends to 2i d.nu. A bound of the form

m_L >= c K^(-N) exp(-A K^(1/3))                                       (E)

would therefore yield a tail starting at

sigma >= (A/(6r)) K^(1/3) + (N/(6r)) log K + O(1).                     (F)

This is a sufficient independent single-obstacle estimate, not an equivalent
renaming of the desired sign of Delta P. It must still be joined to sign
control for one exactly balanced physical pair throughout the remaining
growing interval. Fact 0535 does not provide that interval.

## 4. What the two-phase cap bound actually asks for

For a fixed cap let dmu=chi((h-a.y)/r) ds_y, w=w_(Omega,L), and G=G_L(a).
Its trace and complex anisotropy are

tr G=integral |w|^2 dmu,       chi(G)=integral w^2 dmu.

Expanding a 2 by 2 determinant gives the exact identity

det G=(1/2) double_integral
             |Im(w(y) conjugate(w(z)))|^2 dmu(y)dmu(z).                (G)

For example, expand the square of
Re(w(y)) Im(w(z))-Im(w(y)) Re(w(z)); its two diagonal terms are equal
after integration and its cross term is minus twice G_12^2. Thus the right
side equals G_11 G_22-G_12^2. Since lambda_max(G)<=tr G,

lambda_min(G)>=det G/(tr G)                                          (H)

whenever tr G>0. Equations (G)-(H) specify the missing phase separation:
even a sharp lower bound for the source norm on the cap does not suffice.

This distinction has a direct local countertest. On any cap with positive
measure choose smooth real functions f,g orthonormal in L2(dmu), with
g/f nonconstant on every open subarc where f is nonzero. One can take a
positive f there and an affine arclength function minus its weighted mean,
then normalize. Put

w_K=exp(-A K^(1/3)) (f+i epsilon_K g),       0<epsilon_K<=1.

Its two-phase cap matrix is exactly

G_K=exp(-2A K^(1/3)) diag(1,epsilon_K^2).

It has positive smallest eigenvalue and independent real phases on each
such subarc; its norm remains comparable to exp(-A K^(1/3)). Choosing
epsilon_K=exp(-K) makes lambda_min vastly smaller than that norm predicts.
After demodulating by exp(-iK d.y), every fixed derivative is still
O(K^(-N)) for every N; choosing A larger than the required shadow upper
decay constant also respects an exponential upper bound on this fixed cap.

These functions are NOT asserted to be actual scattering sources, and are
not a counterexample to S_W. They refute only the attempted inference from
source upper bounds, even with a trace-norm lower bound and qualitative
two-phase independence, to (E). The actual exterior response must supply
the missing quantitative information in (G).

## 5. Source audit: an exponential shadow upper bound is already available

It would be incorrect to report that the cited literature gives only
algebraic shadow bounds. The newly read part of [DGS07] is Theorem 6.5 and
Remark 6.6, pp.503-504. In their notation v is the actual outward normal
derivative, v=K V exp(iK d.gamma(s)), and t_1,t_2 are the two tangencies.
For the shadow arclength distance

ell(s)=min(t_1-s, s-t_2+2pi),

their displayed bound (6.11) is

|v(s,K)| <= C_1 (1+K)^(2/3) exp(-C_2 K^(1/3) ell(s)),                 (I)

with constants independent of K and s. It implies the L2 bound in their
Theorem 6.5 for a shadow zone starting a distance c_2 K^(-1/3+delta) behind
tangency. Their Remark 6.6 explicitly explains that (I) does not follow by
discarding the remainder of the global algebraic expansion. It cites the
two-dimensional Dirichlet theorem of Zayaev-Filippov, with a uniform
point-source limit to plane incidence. It also states that the planar
result needs sufficient smoothness, not analytic curvature.

This exact distinction is visible in the proof of Corollary 5.3,
pp.496-498. In the deep shadow all coefficients of the ordinary inverse-K
expansion are zero. ANY smooth continuation of the Airy coefficient
functions into that region is permitted in constructing a global
algebraic expansion. The global continuation therefore does not determine
the physical creeping amplitudes or a relative shadow remainder.

An upper bound (I) does not imply (E). On a fixed downstream cap lying a
positive distance ell_0 behind tangency it instead gives

tr G_K(d) <= C K^(-2/3) exp(-2c ell_0 K^(1/3)).                        (J)

Thus m_K<=tr G_K(d)/2 is exponentially small. With B_K bounded below,
the sufficient cutoff (D), when calculated from these fixed caps, cannot
stay in a bounded sigma interval: its logarithm is at least a positive
constant times K^(1/3), up to logarithmic terms. This statement concerns
the sufficient bound (D), not the actual earliest positive weight.

The weight competes with (I) through the exponent
2sigma a.y-2c K^(1/3)ell(y). Thus sigma of order K^(1/3), or physical
tau of order k^(1/3)L^(-2/3), is a concrete scale to investigate. The
calculation does not prove dominance or a sign at that scale. A uniform
two-phase creeping expansion, including interference of the two paths and
weight-dependent directions, would be a possible way to pay (G)-(E).

The source trail has been checked as follows. [DGS07] is the complete saved
published text, and its Definitions (1.1), Theorem 5.1, Corollary 5.3 with
proof, Theorem 5.4, and now Theorem 6.5/Remark 6.6 have been read. The
underlying source is A. B. Zayaev and V. B. Filippov, "Rigorous justification
of the Friedlander-Keller formulas", J. Soviet Math. 32 (1986), 134-143,
doi:10.1007/BF01084150; original Russian version V. B. Philippov and
A. B. Zayaev, Zap. Nauchn. Sem. LOMI 140 (1984), 49-60, MathNet znsl4071.
Its metadata and abstract were retrieved from the primary publisher and
MathNet. Its full text was not obtained: MathNet retrieval failed and the
publisher offered a subscription preview. No unseen relative-error formula
or lower bound is attributed to that paper. The independently visible
DGS upper bound is distinguished from that uninspected stronger source.

## 6. A separate actual-source failure of uniform scalar phase averaging

The complete candidate proof in W6_joint_weight_phase.md treats one fixed
positive-curvature body B, its physical scalings L B, K=kL, fixed physical
weight tau=tk, and directions

a_L=(-d+zeta K^(-1/2)d_perp)/sqrt(1+zeta^2/K).

If rho_f is the radius at normal -d, its actual pressure satisfies

|chi(P_L)|/(tr P_L)
 -> (t^2/(t^2+1))^(1/4) exp(-rho_f zeta^2 t/(t^2+1)).                 (K)

This is a physical-source computation from the illuminated expansion and
a complex Gaussian integral, not a free-density example. The ratio is
nonzero at zeta=0 for every fixed t>0, and approaches one as t then grows.
Thus the scalar phase averaging used on compact sigma intervals cannot
hold as a uniform relative approximation for all weights and directions.
The directions occupying a cone of width K^(-1/2) are retained in (K).

The limiting smaller eigenvalue remains positive for each finite t,zeta.
Consequently (K) does not prove S_W: in a nested comparison the exponential
outer support advantage can dominate this anisotropy. It defeats a proposed
proof step, not the possibility of an all-positive actual pair.

## 7. Outcomes of the two attempted plans

Plan max-SW-A (GM 788710404bedc004): the exact tail reduction (C)-(D) is
available, but joining the tail to compact-sigma positivity fails without
a quantitative lower estimate for (G) and control through a growing
interval. Direct attempt one used the global algebraic current expansion;
the arbitrary shadow continuation in Corollary 5.3 prevents a relative
shadow estimate. Direct attempt two used the stronger exponential upper
bound (I); it still does not supply (G), as the local phase countertest
shows. The lower cap bound is an independent bridge, not a result already
contained in the zero rows or in the positive model tensor.

Plan max-SW-B (GM 12fff8b564397814): direct calculation supplies the actual
joint phase defect (K). It rules out uniform scalarization, but the defect
does not force a nonpositive pressure difference. A second attempt to use
an arbitrarily nearly rank-one outer cap fails because its physical
support advantage is exponential and a phase deficit alone has no
comparison sign. There is no universal separator proof from this route.

The explicit cap functions in Section 4 are a diagnostic for assumptions,
not an admissible pair. The exact actual-source single-body calculation
in Section 6 is a transfer obstruction, not another C_W negative example.

## 8. Historical compensation and complete connected geometry

The complete C093-C095 positive-interface report was read. It establishes
the high-confidence historical mechanisms: a local analytic input section,
actual finite illumination from common remote material, and simultaneous
compact degree closure in one full response map. This round neither
re-proves that corpus nor treats its three-dimensional disconnected-support
example as a planar nested pair. Its relevant lesson is that prescribing
the original incident wave does not freeze the local effective source.

The native zero rows still impose the four real physical observables of
f6548348a72fbee7, not T=N=0 on the outer wall. Historical L11-L12 already
retain pressure, translation, scaling and outgoing compensation; no
restatement of those identities is counted as progress here. The needed
new estimate is a quantitative property of the actual complete source.

Complete exterior connectivity is used explicitly in the qualitative
cap argument to propagate a vanishing real phase to the far-field region.
The plane-wave coefficient one is then used to contradict its vanishing.
Strict full nesting is used for the uniform support gap in (B). The
connected complete Jordan wall fixes the actual forward problem and rules
out replacing it by independently chosen arcs or deleting common remote
material. Nothing above converts that topology into the missing
quantitative two-phase inequality. That is precisely why the local cap
countertest has not been called an actual-source counterexample.

## 9. Recommended next step and decision

S_W remains unresolved. The naive all-weight transfer plan is not viable
from the already used estimates. Continuing the W route is UNCERTAIN.
A further allocation should target a precise new source theorem: a
quantitative cap bound such as (E), with (G) and both creeping paths
retained, and a matching finite-weight sign analysis through
sigma=O(K^(1/3)) for one exactly balanced family. Another fixed-S theorem,
another first-moment calculation, or another application of the historical
tail is not useful. The illuminated formula (K) can be submitted as a
standalone transfer-limitation candidate if main allocates a native turn;
it should not be mistaken for progress proving the original uniqueness
theorem.
