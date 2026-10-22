# Proof, §§7–9: complete target approximation, passive repair and final scope

This finishes the one AUTHOR_UNVERIFIED candidate. No intermediate
assertion in this proof is promoted to a fact or used in a later,
separate theorem. The whole candidate remains subject to verification.

## 7. Whole-field topology and an actual two-phase target

The complete Poisson series in S.md follows by expanding an arbitrary
sphere trace in spherical harmonics, solving each outgoing radial ODE,
and using the nonzero Hankel denominators from §2. Evaluation at a
Dirac trace uses the sphere's addition formula and physical area L²dω.
The far-field formula follows from
h_j^(1)(kr)=(-i)^(j+1)exp(ikr)/(kr)+O(r^-2) at each fixed j; the
factorial decay of 1/h_j^(1)(kL) permits passage through the full sum.

Here are full convergence estimates, including the complex observation
domain. For ω=u+iv∈Q_σ one has u·v=0 and |u|²-|v|²=1.
The addition formula, continued polynomially in its two arguments,
gives

    Σ_n |Y_(j,n)(ω)|²
       =(2j+1)P_j(ω·bar ω)/(4π)
       <=(2j+1)exp(2σj)/(4π).

The last inequality follows from
P_j(cosh t)=π^-1∫_0^π(cosh t+sinh t cos θ)^j dθ<=exp(jt),
with t<2σ. For real ξ the corresponding norm is
sqrt((2j+1)/(4π)), and its tangential derivative has squared summed
norm j(j+1)(2j+1)/(4π). Applying Cauchy–Schwarz to each finite
degree yields precisely K_0 and K_1 in S.md.

The factored finite Hankel formula in §2 implies, uniformly on the
compact closure of D_(I,Δ),

    M_j<=C (L/a_*)^(j+1).

One can slightly enlarge the disk before applying this bound; the
strict inequality exp(σ)L<a_* remains available. Thus both complete
series converge. The far-field series has reciprocal factorial
decay, which pays every fixed angular derivative and y derivative.
These facts prove the asserted measure-to-X and measure-to-C^0
operator bounds. They prove bounded holomorphic extensions, not merely
real-axis smooth convergence. Real radial derivatives or analytic
wall charts strictly inside the same larger domain are controlled
by Cauchy's estimates with their explicit distance to its boundary.

For the fixed target B=B_(A_*), accepted fact c9b870abbc056ca4 supplies
the complete actual sphere continuation

    W(rω)=Σ_(j=0)^∞(2j+1)i^j
       [j_j(kr)-j_j(kA_*)h_j^(1)(kr)/h_j^(1)(kA_*)]
                                                       P_j(d·ω).

It is the actual same-p total field outside B and is homogeneous
Helmholtz on every punctured inner collar. The accepted statement
supplies its holomorphic realization and complete finite-derivative
convergence there. Thus g=W|S_L is a known complete target trace; it
is not defined by an unknown equal-data inner obstacle.
The difference W-V is outgoing outside C, and exterior Dirichlet
uniqueness gives W=V+Pg there. This also holds in the specified
complex observation domain by analytic continuation. That domain
has positive fixed radial and angular margins and contains the
entire S_(A_*), independent of m and h.

The collar Ω={L<|x|<A_*} is nonresonant at k². Indeed, putting
v(r,ω)=r u(r,ω) for u∈H¹_0(Ω) and integrating by parts in r gives

    ∫_L^(A_*) r²|∂r u|² dr =∫_L^(A_*) |∂r v|² dr
                       >=(π/δ)²∫_L^(A_*) |v|² dr.

Angular energy is nonnegative. Since δ=π/(2k), the full first
Dirichlet eigenvalue is at least 4k².

Suppose Re g and Im g were real-linearly dependent. Then g=e^(iθ)f
for a real trace f, including the zero-trace case. The real, unique
Dirichlet solution in Ω with data f on S_L and zero on S_(A_*)
makes e^(-iθ)W real throughout Ω. Its imaginary part is a real
Helmholtz solution on R³\{0}, so unique continuation makes it zero
in the exterior as well. But W=p+O(1/r) there. Along x=t d with
t_n=(θ+π/2+2πn)/k→∞ its imaginary part after that rotation tends to
one. This contradiction proves two-phase independence without a
genericity or phase assumption.

Both f_1=Re g and f_2=Im g are axisymmetric about d. The third
profile f_3(y)=e·y/L, with e⊥d, is a nonzero transverse degree-one
harmonic. It is orthogonal to all axisymmetric data under the
complete spherical Poisson far-field map. For any real profiles
f_a, their Gram has the complete expression

    G_ab=Σ_(j,n) f_(a;j,n) f_(b;j,n)
                           /[k²|h_j^(1)(kL)|²],           (7.1)

where f_(a;j,n)=∫_(S²)f_a(Lω)Y_(j,n)(ω)dω. This proves that it is
real symmetric. The far-field map is injective, since every
multiplier in (7.1) is positive; equivalently all its vanishing
coefficients force all trace coefficients to vanish.
Independence of f_1,f_2 therefore gives a positive two-by-two Gram.
The third row is orthogonal to it, with

    G^0_33=4π/[3k²|h_1^(1)(kL)|²].

For a positive two-by-two matrix its smaller eigenvalue is at least
determinant divided by trace. This proves the explicit positive
margin g_* in S.md, as well as E_0>0. These constants are fixed
before discretization. They can be small; no favorable uniform bound
over frequency or different targets is claimed.

The exact linked load for any real density f is

    4π(Pf)^∞(-d)=∫_(S_L) f ∂r V dS.                       (7.2)

One can check the normalization directly: the plane's degree-j
coefficient is 4πi^jY_(j,n)(d), and
j_j' h_j^(1)-j_j(h_j^(1))'=-i/(kL)². The derivative at S_L of
p-P(p|S_L) therefore has coefficients
4π(-i)i^jY_(j,n)(d)/(kL²h_j^(1)(kL)), exactly 4πP_y^∞(-d).
This proves (7.2) with physical area and the original unit plane.

Green's identity in the real collar Ω, where W is zero on the
outer sphere, gives

    Im∫_(S_L) bar g ∂r W dS=0.

Since ∂r W=∂r V+Λ_out g and the exterior flux identity is
Im∫bar g Λ_out g=k||(Pg)^∞||², this is

    Im((c^0)*b^0)+k(c^0)*G^0c^0=0.                        (7.3)

Every term comes from the SAME W, V and outgoing Poisson map.
No free illumination, arbitrary Neumann trace, or independent load
has been substituted. Nonresonance was used to prove the phase
independence; (7.3) itself follows from the actual full collar field.

## 8. Finite rows, independent endpoints, and the passive correction

Use the Banach kernel K(y)=(P_y,P_y^∞) with values in
Y=X⊕C^0(S²). Its physical Lipschitz constant is at most
K_1^Y=max(K_1,K_(∞,1)), and its supremum bound is
K_0^Y=max(K_0,K_(∞,0)).

Partition S_L into finitely many measurable cells of geodesic
diameter at most τ, with boundaries of area zero, and choose distinct
representatives y_p. Such partitions follow from a finite coordinate
atlas and small coordinate rectangles, assigning overlaps to the first
chart; further subdividing and retaining the positive-area cells gives
the desired finite partition. Define vector masses, not sampled values,

    v_p=∫_(cell p)(f_1,f_2,f_3)(y)dS_y.

For any c∈C³ of norm one, the kernel Lipschitz bound gives

    ||Σ_p K(y_p)(v_p·c)-∫K(y)(f(y)·c)dS||
                               <=K_1^Y τ∫|f(y)|_2 dS.    (8.1)

This is a complete-field and complete-far-field norm estimate.
No comparison of the source densities and Dirac measures in L²
or in total variation is asserted.

Perturb v_p to r_p with arbitrarily small Σ_p|r_p-v_p|_2 so that
every r_p is nonzero and their directions r_p/|r_p| are distinct.
For each successive p the forbidden set is the origin and finitely
many rays in R³; it has empty interior. Choosing a point in an
arbitrarily small ball outside it constructs the perturbation.
The added Y operator error is at most
K_0^Y Σ_p|r_p-v_p|_2. Therefore H^m_a=Σ_p r_(p,a)P_(y_p)
approximates H^0 in Y operator norm to any requested accuracy.

Route ξ_p=r_p/|r_p| to the already chosen y_p by §1. After their
finite lengths a_p=ℓ_p are fixed, choose

    β_p=μ^-1 log(|r_p|/[γ sqrt(3/(4π))a_p³]).

All quantities inside this formula have already been defined and
proved positive where required. The logarithms are finite. Choosing
any fixed compact box about these β_p, then taking h small, gives
positive radii. By (6.3) the normalized physical row is exactly r_p.
The a_p³ factor is retained, and γ is the proved common cell factor.
Thus the weights are set by an explicit geometric formula after the
paths are known. They are not fitted to unspecified transmission
coefficients, and the inner and outer directions are independent.
For this finite system all point separations are positive, even
when they are very small as the requested accuracy changes.

Let δ_b=||b^m-b^0||_2, δ_G=||G^m-G^0||_op and
δ_H=||H^m-H^0||_(C³→X). They tend to zero by (8.1) and the
perturbation bound: point evaluation at -d is continuous on C^0,
and C^0(S²) embeds in L²(S²) with norm sqrt(4π), so

    ||b^m-b^0||_2<=4π ||F^m-F^0||_(C³→C^0),
    ||G^m-G^0||_op
       <=(2||F^0||_(C³→L²)+||F^m-F^0||_(C³→L²))
                                ||F^m-F^0||_(C³→L²).      (8.2)

There are no discarded cross terms in (8.2).

For E_m=(c^0)*G^m c^0 we have |E_m-E_0|<=2δ_G.
Take quadrature fine enough that δ_G<min(g_*/2,E_0/4) and

    sqrt(2)δ_b+2kδ_G<kE_0/4.

Then G^m>=g_*I/2, E_m>=E_0/2, and the scalar

    ρ_m=-Im((c^0)*b^m)/(kE_m)

obeys, by (7.3),

    |ρ_m-1|<=2[sqrt(2)δ_b+2kδ_G]/(kE_0)<1/2.             (8.3)

The vector c^m=ρ_m(1,i,0)^T is still real-rank two. It satisfies
the optical identity with the SAME finite b^m,G^m exactly.
The radial optical function

    Φ_m(ρc^0)=ρ Im((c^0)*b^m)+kρ²E_m

has derivative kρ_m E_m>=kE_0/4 at its new root. This is an
independent nonzero passive-correction margin; in particular the
quadrature optical residual is not silently ignored.

Here is the full symmetric interpolation, included internally.
For any real-rank-two c=x+iy and b=u+iv with real symmetric G,
the equation (A-ikG)c=b for real symmetric A is equivalent to

    A X=Y,       X=[x,y],       Y=[u-kGy,v+kGx].

Necessity gives X^TY symmetric. Its off-diagonal equality is exactly
Im(c*b)+kc*Gc=0. Conversely, let
Q=X(X^TX)^-1/2, R=Y(X^TX)^-1/2. Then Q^TQ=I and Q^TR is
symmetric. The matrix

    A=RQ^T+QR^T-Q(Q^TR)Q^T

is real symmetric and satisfies AQ=R, hence AX=Y. Its operator
norm is at most 3||Y||_op/σ_min(X). This proves sufficiency in
rank two. For our X_m, σ_min(X_m)=ρ_m>=1/2. No dependence-phase
case or rank-one sufficiency has been used. The third coordinate
remains in A_m, G^m, b^m and the whole complement.

This yields the finite actual target matrix A_m. It is bounded for
all sufficiently accurate quadratures in its Euclidean operator norm,
and therefore also in Frobenius norm, since the dimension is fixed
at three. The six physical control functions may have small
geometric margins as m grows; no uniform bound on their inverse
or aperture threshold is inferred from this matrix bound.

Finally,

    ||H^m c^m-Pg||_X
        <=ρ_m sqrt(2)δ_H+|ρ_m-1| ||Pg||_X →0.              (8.4)

All terms in (8.4) use the complete target, not sampled wall values.
This overcomes the fixed-image rank objection by changing the
three-dimensional image with the chosen target. It does not make
one fixed three-column image dense in a full function space.

## 9. Order of choices, complete consumer and exact-root countertests

Given ε>0, first choose the finite partition and row perturbations
so that (8.4) is below ε/2 and all the displayed Gram and passive
margins hold. This fixes m, ξ_p, y_p and H^m,b^m,G^m,c^m,A_m.
Route the finite endpoint lists and fix their lengths, β values,
protected controls and compact parameter box. They define an actual
finite smooth geometric family in the SAME fixed housing and around
the SAME fixed degree-one reference cavity.

Only now take h>0 sufficiently small to pay all fixed geometry
thresholds, the full complementary inverse, real Schur contraction,
cell and curvature estimates, same-root analytic estimate, and
(6.7)<ε/2 with c=c^m. Combining (6.7) and (8.4) proves

    ||U_(D_(h,u_h(A_m)))-W||_X<ε.

The bound holds for all sufficiently small positive h for this
finite design. No interchange of limits in h and m has been made.
All legal material, boundary and own-fluid conditions are checked
before the scattering calculation. Full volume forcing, wall
sources, high cavity modes, high tube modes, original-plane
reciprocity and the entire real radiation Gram have been retained.

The abstract extension in S.md has exact requirements: on the fixed
spherical housing one must supply the complete actual same-p W on
all of G_C; its trace and three real profiles must give the stated
positive Gram and rank-two optical margins in the fixed observation
space. The concrete concentric spherical target above pays every
one of those conditions internally. For an arbitrary nonspherical
or toroidal housing, its full Poisson mapping spaces, target
continuation and compatible embedded cavity are separate obligations;
this proof does not relabel them as already solved.

For the actual original CB-pair consumer one still needs a fixed
finite m, a strictly positive h and a distinct legal enclosing B'
with positive separation for which the ACTUAL field

    U_(D_(h,u_h(A_m)))|_(∂B')=0

on the ENTIRE wall. Only that premise gives exact equal full complex
FF4 by exterior uniqueness. This packet supplies no real wall
phase inverse or residual-specific nonlinear correction establishing
that premise. An arbitrarily small X residual does not establish it.

In fact, for the chosen spherical B it cannot occur: every
D_(h,u_h) is contained in C compactly inside B and is distinct
from B, while accepted c9b870abbc056ca4 gives a singleton full CB
fiber for the sphere. An exact zero would contradict that accepted
fact. The same diagnostic applies at the exact hypotheses of
accepted 536348d713ad1b11 and c20a00c4648e849b for their respective
strong-analytic prolate and oblate neighborhoods. These tests do
not impose a uniform positive lower bound on all approximate
residuals over degenerating aperture families.

The sequence is not a legal-limit construction: openings shrink,
the reference closed cavity disconnects from the exterior, and
the limiting material has two wall components. Its resonant
response need not be continuous under that singular limiting
operation. No compactness or exact-root inference is made from it.

This ends the candidate proof. Its independent mathematical
correctness remains unverified; no native gate was called.
