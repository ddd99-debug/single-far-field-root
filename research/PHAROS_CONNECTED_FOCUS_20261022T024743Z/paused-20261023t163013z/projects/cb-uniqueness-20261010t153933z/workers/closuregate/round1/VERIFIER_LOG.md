started_at_utc: 2026-10-23T13:33:57.548533+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a168f7-e47b-7e13-9382-845b55575c6e
--------
user
Run_id: 20261023T133357Z_0a51cd953257. Statement: # Entire actual analytic inverse, Eulerian trace growth and common deep family

execution_backend: PHAROS. Worker closuregate, bounded R1 whole consumer of closuredeep R5. Prepared for the single authorized whole verification; no acceptance is asserted in this text. The complete source proposition follows. Its historical AUTHOR headers identify the preserved source and do not limit the scope of this submission. All numbered conclusions and quantifiers are submitted together.

Definitions: A legal CB material is a nonempty bounded path-connected open subset of R^3 with compact connected embedded one-sided smooth complete boundary and connected own exterior. G_b=R^3\closure(C_b), and G_(B_a)=R^3\closure(B_a). Helmholtz means (Delta+k^2)U=0 in physical variables. Outgoing scattered fields satisfy partial_R s-ik s=o(R^-1) uniformly at infinity. For h on the two-dimensional angle torus, hhat_(l,m)=(2pi)^-2 integral h(theta,phi)exp(-i(l theta+m phi))dtheta dphi. The positive inverse parameter disk and every closed smaller disk are fixed before any derivative orders. No comparison with the frozen first-H amplitude a_H is asserted.

<!-- BEGIN COMPLETE ORIGINAL R5 STATEMENT -->
# Actual retained-strip trace growth and a common deep continuation

execution_backend: PHAROS. Worker closuredeep, bounded continuation R5.
Status: AUTHOR_UNVERIFIED. No fact_submit or new accepted fact.
All new lemmas are internal to the single proof P.md. R4 is not a predecessor.

## Fixed physical problem and notation

Fix the original k>0 and d in S², take an orthonormal frame with e3=d,
and retain p(x)=exp(ik x3) with coefficient one. For physical b>0 put

 C_b={x:(sqrt(x1²+x2²)-32/k)²+x3²<b²},
 B=C_(8/k), b_*=237/(50k), b_h=19/(4k), r_h=1/(400k).

Fix exactly the real finite Fourier polynomial f selected in accepted
ac6edaca56e3ddfa, proof §4. It is not reselected. The actual boundary of
B_a is the complete normal graph of height a f over ∂B. U_a=p+s_a is
its complete sound-soft outgoing total field. The material normal points
into fluid, q_a=∂_(nu_a)U_a is the scalar physical normal derivative, and
s_a(Rω)=exp(ikR)F_a(ω)/(4πR)+O(R^-2) defines the full FF4.

Use dimensionless toroidal coordinates

 Y(r,θ,φ)=((32+r cosθ)cosφ,(32+r cosθ)sinφ,r sinθ),
 x=Y/k, ρ=32+r cosθ, t=log(r/8), fbar=k f.

Both angles have period 2π. Thus the actual wall is r=8+a fbar(θ,φ).
Let M be the largest |m| with a nonzero azimuthal Fourier coefficient
in f. It is finite. Define

 L=log(7/4), T=log(400/237), σ=(T+L)/2,
 ε=(L-σ)/8, σ0=σ+ε, σI=σ+6ε,
 T1=(T+σ)/2, To=log(5/4), Bphi=128 T1+4.                 (D1)

All are fixed before a or a Taylor order is chosen; T< T1<σ<σI<L
and To<T1. For a periodic h holomorphic on the angular product strip,
define the independent spaces

 |h|_(s,b,q)=sup_(|y|≤s,|v|≤b)
          ||h(θ+iy,φ+iv)||_(H^q(T²)), integer q≥2,      (D2)

and the Fourier algebra norm

 |h|^W_(s,b)=Σ_(l,m) |hhat_(l,m)| exp(s|l|+b|m|).       (D3)

The spaces in (D2)-(D3) are defined on all periodic data, independently
of any physical response or shape sequence. Norms at a closed strip
are used only with an available open enlargement.

## Author proposition

There are finite positive constants C,A,a_* determined by the fixed
physical data and f, and independent of every Taylor order, with the
following properties. P and the domain/cost ledger give the choices.

1. **Actual analytic outgoing inverse and DtN.** A cutoff poloidal flow
   Ψ_z:(t,θ,φ)↦(t,θ+zχ(t),φ), equal to the identity outside r<24,
   can be chosen with χ=1 near r=8 and |χ'|≤4/3. The complete outgoing
   operator for B, algebraically conjugated by this flow, is invertible
   for |Im z|≤L. This assertion includes the full spherical outgoing
   DtN and every spatial mode. Its inverse is uniformly bounded on
   compact z sets, and is holomorphic on an open neighborhood of
   |Re z|≤1/2, |Im z|≤σI.

   For the actual graph family, the algebraically pulled operators
   remain invertible and jointly holomorphic for one complex a disk,
   |Im z|≤σI, and an independent azimuthal shift |Im ζ|≤Bphi+6.
   Here Λ_a g is the physical normal derivative of the complete
   outgoing Dirichlet solution on G_(B_a), pulled back to (θ,φ),
   when its actual wall trace pulls back to g. The scalar Λ_a maps
   (D2) with q+1 derivatives
   to (D2) with q derivatives, with a uniform bound on smaller closed
   parameter sets. In particular, for 0<δ≤1 and s+δ≤σI,

 |Λ_0[g(θ)e^(imφ)]|_(s,0,q)
       ≤C_q(δ^-1+1+|m|)|g(θ)e^(imφ)|_(s+δ,0,q).       (S1)

   C_q is independent of m. More generally, for s,b≥0,
   s+δ≤σI and b+δ≤Bphi+6, a simultaneous angular
   width loss 0<δ≤1 gives |Λ_a h|_(s,b,q)≤C_q δ^-1
   |h|_(s+δ,b+δ,q). These are estimates for the actual complete
   outgoing Dirichlet solver. A complex parameter is an algebraic
   coefficient extension, not an additional physical obstacle or load.

2. **The missing actual trace estimate.** Define normalized Eulerian
   coefficients on the original exterior by

 u_n=(1/n!)∂_a^n U_a|_(a=0), g_n=u_n|_(∂B), n≥0.

   They exist, g_0=0, u_0=U_B, and for n≥1

 g_n=-Σ_(j=1)^n f^j/j! [∂_(r_phys)^j u_(n-j)]_(r_phys=8/k).
                                                               (S2)

   The traces are the actual coefficients of one holomorphic
   function G(a,θ,φ), constructed in P from the full original-plane
   solution and evaluated on the old wall. In particular g_1=-f q_B;
   no arbitrary analytic trace sequence is substituted. Rotation
   invariance gives g_n=Σ_(|m|≤nM)g_(n,m)(θ)e^(imφ), and

 H_n(σ):=Σ_(|m|≤nM) sup_(|Im θ|≤σ)|g_(n,m)(θ)|≤C A^n.             (S3)

   This is an unconditional claim for the specified actual f. It is
   not a restatement of a limsup assumption. The inverse proof and
   the single short normal-coordinate evaluation retain the exact
   nonlinear cancellations instead of majorizing (S2) term by term.

3. **One common actual deep family.** For every real |a|≤a_* there is
   a unique single-valued Helmholtz field W_a on all
   G_(b_*)=R³\closure(C_(b_*)) that equals U_a on its entire actual
   exterior. At a=0 it equals the accepted continuation in
   b0d83d237e1e7fff. Every actual wall condition, the coefficient-one
   incident plane, outgoing condition and full FF4 are preserved.

   On a fixed open neighborhood of

 K_h={x:1899/400≤sqrt((k sqrt(x1²+x2²)-32)²+(kx3)²)≤3201/400}

   the family is holomorphic in a on one larger complex disk. For
   every fixed j,l≥0, the whole housing neighborhood satisfies

 sup_(|a|≤a_*) ||∂_a^l W_a||_(C^j(K_h))<∞.             (S4)

   One positive Cartesian complex neighborhood of K_h works for the
   whole family. Neither its width nor a_* is chosen again when j,l
   are specified. K_h contains the full physical r_h-neighborhood
   of ∂C_(b_h).

   The proof does not invoke R4's unverified reflection proposition.
   It instead propagates the exact scalar-gauged modal Cauchy system
   once, with cost exp(128(1+|m|)|t|), for -T1≤t≤To. The initial
   azimuthal strip Bphi absorbs this cost once. It is never paid at
   each Taylor composition, and no exp(C n²) majorant is used.

## Scope and correctness status

This is one complete AUTHOR candidate for the R5 analytic trace-growth
question and its common deep-field consequence. The full proof must
receive independent whole review and any main-controlled gate before
these new assertions may be used as facts. No acceptance is claimed.

The finite constant A and positive a_* can be very unfavorable for a
high-degree f; no uniformity over changing f, designs, or iterations
is asserted. There is no physical thin-channel, new-source/Gram,
restricted-real-control price, invariant class, renewal, or exact
distinct equal-FF4 pair conclusion. The project's original target
remains open.

Accepted inputs at their exact scopes are ac6edaca56e3ddfa (actual f,
graph and original physical family), 9c6765dbbdd8695f (complete real
outgoing inverse, physical calculus and regularity), and
b0d83d237e1e7fff (identification of the already accepted a=0 deep field).

<!-- END COMPLETE ORIGINAL R5 STATEMENT -->
. Proof:
# Whole proof consumer

The complete new argument is reproduced below from the frozen R5 source, independently preflighted by closuregate. The only direct accepted predecessors are ac6edaca56e3ddfa, 9c6765dbbdd8695f and b0d83d237e1e7fff at their stated scopes. Historical source headers are retained. R4 and independent advice are not predecessors. The consumer clarifications and full cost/domain ledger following the proof are part of this same proof. No external theorem is imported as a premise.

<!-- BEGIN COMPLETE ORIGINAL R5 PROOF -->
# Proof: elliptic angular distortion, the actual trace, and one continuation

execution_backend: PHAROS. closuredeep R5. AUTHOR_UNVERIFIED.
This is a new complete proof candidate. Every new argument below belongs
to this one object; no R4 assertion is used as an accepted predecessor.

## 1. Complete real outgoing problem and the fixed reference domain

Use the dimensionless coordinates and constants of S.md. Scaling x by k
turns Helmholtz into Δ+1. Physical normal derivatives are recovered by
multiplication by k, and physical surface area by k^-2. Nothing in this
scaling changes the incident plane, whose expression becomes exp(i x3).

Choose a fixed sphere of dimensionless radius R>56 and let Ω be its
interior minus the closed reference torus r≤8. The fixed Hilbert space
is V={v∈H¹(Ω):v|_(r=8)=0}. Near the outer sphere every coordinate map
below is the identity, apart from a rigid azimuthal rotation, under
which the sphere operator and exp(i x3) are invariant.

Accepted 9c6765dbbdd8695f, reproduced proof §§0–1, supplies the complete
real outgoing weak inverse on V. In dimensionless notation its sphere
operator has ALL eigenvalues

 T_R(l)=(h_l^(1))'(R)/h_l^(1)(R),
 Im T_R(l)=1/(R²|h_l^(1)(R)|²)>0,
 T_R(l)=-(l+1)/R+O((l+1)^-1).                         (1.1)

The sphere load of the total field is the fixed
ℓ_p(v)=<∂_R p-T_R p,γ_R v>. The inverse retains this load. With a
Dirichlet lift it also solves arbitrary complex complete-wall data
and compact volume sources. Its kernel is zero: the imaginary part
of the outgoing identity kills every sphere harmonic, and exterior
unique continuation then kills the whole field. No interior
nonresonance of the material is imposed. We use this accepted real
inverse and its fixed-chart finite elliptic regularity, not an assumed
analytic-strip inverse.

Before the logarithmic radial change, the dimensionless toroidal expression is

 L=∂r²+(1/r+cosθ/ρ)∂r+r^-2∂θ²
                -sinθ/(rρ)∂θ+ρ^-2∂φ²+1, ρ=32+r cosθ.
                                                               (1.2)

After t=log(r/8), its principal part is
r^-2(∂t²+∂θ²)+ρ^-2∂φ². Its remaining coefficients are smooth and
analytic in θ; the entire expression, not only this principal part,
is used below.

## 2. A distortion whose whole requested strip remains elliptic

Take a nonnegative smooth function ψ supported in (0,1), bounded by
one and equal to one on [1/8,7/8]. Let

 χ(t)=(∫_t^∞ ψ(v)dv)/(∫_0^1 ψ(v)dv).

Then χ=1 near t=0, χ=0 for t≥1, 0≤χ≤1, and |χ'|≤4/3.
The flow Ψ_z(t,θ,φ)=(t,θ+zχ(t),φ) is a real diffeomorphism when
z is real. Its support lies in r<8e<24, a region separated from the
rotation axis by ρ_real>8. It preserves r and both angular periods.
Outside that region it is the identity. Write T_z u=u∘Ψ_z for real z.

For complex z define L_z algebraically from T_z L T_-z. In (1.2)
expressed in t, replace θ by θ+zχ and replace ∂t by
D_t=∂t-zχ'∂θ. In particular D_t² includes -zχ''∂θ. This defines a
smooth operator on the SAME real Ω, holomorphic in z. There is no
conjugation of z in its coefficients. Let ρ_z=32+r cos(θ+zχ).

If z=x+iy, its principal quadratic form on real covectors has real part

 r^-2[(ξt-xχ'ξθ)²+(1-y²χ'²)ξθ²]+Re(ρ_z^-2)ξφ².       (2.1)

For |y|≤L, (4L/3)<1. Also

 Re ρ_z-|Im ρ_z|
 ≥32-r sqrt(cosh(2yχ))
 ≥32-24 sqrt(cosh(2L))=:dρ>0.                         (2.2)

Indeed cosh(2L)=2657/1568 and 9·2657<16·1568, so the last
strict inequality is exact. The estimate minimizes
cos u cosh(yχ)-|sin u|sinh(yχ) over u. It is uniform in θ,φ,t
and Re z on bounded intervals. It implies Re(ρ_z^-2)>0 with a
uniform positive lower bound on this compact support. Outside the
support L_z=L. Consequently -L_z is uniformly strongly elliptic
on every rectangle |Re z|≤Z, |Im z|≤L. Both inequalities are strict,
so a slightly larger imaginary strip is available for coefficient
Cauchy estimates. In particular no coordinate or principal-symbol
singularity lies at the requested σ.

The use of a slow cutoff is essential: a cutoff with |yχ'|≥1 would
lose this positivity. Merely avoiding zeros of ρ_z would not suffice.

## 3. Fredholmness and finite regularity on the deformed real domain

Retain the complete boundary condition ∂_R u-T_Ru on the outer sphere
and zero Dirichlet data on r=8. Rewriting the strong operator -L_z in
divergence form relative to the FIXED real Euclidean volume measure
defines a bounded weak operator A_z:V→V*. Its extra first-order
coefficients are included. Near the sphere it is exactly the operator
in §1, with the same T_R and ℓ_p. This rewriting is not a claim that a
complex geometric Jacobian is a physical measure.

The real part of the principal form is coercive up to an L² term by
(2.1). Replace T_R by -(l+1)/R in every spherical harmonic. Its
boundary term is positive. Adding a sufficiently large positive
volume L² term gives a coercive form on V: the gradient and sphere
trace control constants, and the compact domain gives the remaining
Poincare estimate. The difference consists of the volume zero- and
first-order terms and the compact sphere difference in (1.1).
For example, first-order terms factor through the compact inclusion
H¹→L² on one side of the form after integration by parts; the wall
Dirichlet condition removes its inner boundary term. The trace
embedding and (1.1) give the analogous compact sphere term. Thus A_z
is Fredholm of index zero. This argument is uniform on compact z sets.

We spell out the finite regularity needed next. The strong ellipticity
constant in (2.1), finitely many C^j coefficient bounds, and fixed
smooth wall charts give

 ||w||H² ≤C_E (||L_z w||L²+||w||L²)                    (3.1)

for smooth w supported in r<24 and zero on r=8. Here and below norms
can be taken on Ω, with zero outside the support. To obtain (3.1),
flatten the inner wall, use tangential difference quotients in the
coercive localized equation to control one tangential derivative of
the gradient, absorb the cutoff commutators by the L² term and an
interpolation inequality, then solve for the second normal derivative
using the nonzero normal principal coefficient. Interior charts use
the same quotient argument in all directions. A finite partition of
unity gives (3.1). Complex coefficients cause no change in this
argument because all absorptions use their positive real part.
Repeating the quotient argument gives every finite Sobolev estimate.

For a general element of ker A_z, the same inner and interior estimates
apply. At the outer sphere the operator is real and unchanged. Extend
by the complete outgoing series (1.1); the weak boundary condition
makes the extension an H¹ solution across the sphere. Interior
regularity on a slightly larger ball then treats that artificial
boundary. Hence kernel elements are C∞ up to the inner wall. This
also gives the usual estimates with nonzero lifted inner data:

 ||u||_(H^(j+2) near wall)
 ≤C_j(||inner data||H^(j+3/2)+||volume source||H^j+||u||H¹).
                                                               (3.2)

Interpolation between the adjacent integer estimates gives the
half-integer levels. This may equivalently be obtained by applying
the same localized quotient proof to Fourier fractional tangential
norms; the flat trace map H^(s+1/2)→H^s is bounded by Cauchy–Schwarz
in the normal Fourier variable. In particular the radial trace of
a homogeneous solution maps H^(q+1) boundary data to H^q. These
estimates use only finite regularity and strong ellipticity. They
do not yet assert invertibility or any analytic regularity.

## 4. Kernel transport proves the analytic inverse, rather than assumes it

Let X=χ(t)∂θ, extended by zero outside the toroidal support. It is
tangent to the entire inner wall and zero near the outer sphere.
Fix a compact parameter rectangle slightly larger than
|Re z|≤1/2, |Im z|≤L, still satisfying the strict ellipticity tests.
For the vertical transport argument it is enough to use a small fixed
neighborhood of the imaginary segment [-iL,iL]. By coefficient
holomorphy there are finite C_B,R_B>0 such that

 ||∂_z^p L_z||_(H²→L²)≤C_B p! R_B^-p, p≥1,           (4.1)

uniformly on that segment and a small surrounding rectangle. These
derivatives are supported in r<24. Smooth radial cutoffs are allowed:
only z derivatives occur in (4.1), and the explicit coefficients
contain only finitely many radial derivatives of χ.

Suppose u∈ker A_z. Put u_n=X^n u and q_n=||u_n||H². The field u
is smooth by §3. For real h the exact operator identity is

 L_(z+h) T_h=T_h L_z.                                 (4.2)

It holds also for complex z by the explicit coefficient formulas.
Differentiate (4.2) n times at h=0 and use L_z u=0:

 L_z u_n=-Σ_(p=1)^n binom(n,p)(∂_z^p L_z)u_(n-p).     (4.3)

For n≥1, u_n is supported in r<24 and has zero inner Dirichlet data.
Apply (3.1). Also ||X u_(n-1)||L²≤C_X q_(n-1). With K=C_E C_B
and K_X=C_E C_X this gives

 q_n/n!≤K Σ_(p=1)^n R_B^-p q_(n-p)/(n-p)!
                          +(K_X/n)q_(n-1)/(n-1)!.     (4.4)

Choose A_X>0 so R_B A_X>1,
K/(R_B A_X-1)≤1/2 and K_X/A_X≤1/2. Induction proves
q_n≤q_0 n! A_X^n. Therefore

 U(h)=Σ_(n≥0) h^n X^n u/n!                            (4.5)

converges in H² for |h|<A_X^-1. For real h it equals T_h u:
Taylor's formula for the smooth real flow has a remainder bounded
by the factorial estimate and the bounded H² norm of T_h on a
fixed small real interval. Equation (4.2) and the identity theorem
now give L_(z+h)U(h)=0 for complex h in this disk. The inner trace
is zero term by term, and all terms except u vanish near the sphere,
so the complete outgoing condition is preserved there as well.
For |h|≤1/(4A_X), ||U(h)-u||H²≤q_0/3; in particular a nonzero
kernel vector remains nonzero.

All constants just used are uniform along the entire imaginary
segment. Starting from a hypothetical nonzero kernel at z=iy,
take finitely many imaginary steps of length at most 1/(4A_X)
toward z=0, reapplying (4.5) to the new vector at each step. Each
vector is nonzero and belongs to the next complete kernel. The
last would lie in ker A_0, contradicting §1. Thus ker A_iy=0.
For real x, conjugacy by the genuine diffeomorphism T_x gives the
same conclusion at x+iy. Fredholm index zero now proves invertibility.

The inverse is holomorphic locally by a bounded-operator Neumann
series, and these local inverses agree by uniqueness. Compactness
therefore gives a finite uniform inverse bound K_I on a neighborhood
of |Re z|≤1/2, |Im z|≤σI. No estimate of a complex inverse has been
inferred from its real counterpart without the kernel argument.
This is the main new carrying step of the proof.

## 5. The actual graph and two independent angular analyticity widths

Choose once a smooth radial cutoff η which equals one when |r-8|<1/8,
vanishes for r≥9, and has a smooth interior extension supported away
from r=0. Define the real ambient graph map in this toroidal tube by

 Φ_a(r,θ,φ)=(r+a η(r)fbar(θ,φ),θ,φ).                 (5.1)

It is the identity elsewhere. Its boundary is EXACTLY the accepted
ac6 graph. A fixed small real a interval makes it an ambient
diffeomorphism, for example by bounding its Cartesian C¹ displacement
by 1/2. This preserves all original CB connectivity and embedding
properties. Require also |a| ||fbar||∞<1/16. Then C_(b_*) remains
strictly inside B_a, and B_a lies strictly inside C_(9/k).
Intersect this interval with the actual ac6 allowed graph interval;
any fixed inner-pair separation carried by that interval is retained.

Let L_a be the STRONG scalar operator pulled back by Φ_a, using its
inverse Jacobian and coefficient derivatives without conjugating a.
Define L_(a,z,ζ)=R_ζ T_z L_a T_-z R_-ζ, first for real shifts and then
algebraically. Rewrite -L_(a,z,ζ) as a weak operator in the SAME fixed
real volume measure as P3, and denote it A_(a,z,ζ). Equivalently one
divides the usual Jacobian-weighted strong equation by its nonzero
algebraic Jacobian before this rewrite. This normalization matters:
it makes A_(0,z,ζ)=A_z exactly, rather than a differently weighted
pullback form. The Jacobian equals one near the sphere.
Its formulas are smooth on the same real Ω and jointly holomorphic
in (a,z,ζ). For real parameters this is the exact physical pullback.
Near the sphere its operator is unchanged; the incident load is also
unchanged, since the sole incident exp(i x3) is invariant under R_ζ.

At a=0 the coefficients are independent of φ, so
A_(0,z,ζ)=A_z for every ζ. The actual fbar is a finite trigonometric
polynomial; its norms on EVERY fixed product strip are finite. In
particular, on |Im z|≤σI and |Im ζ|≤Bphi+6, and bounded real parts,
one has, after choosing a preliminary algebraic nondegeneracy radius,

 ||A_(a,z,ζ)-A_z||_(V→V*)≤C_f |a|.                   (5.2)

Cauchy bounds on the same coefficient formulas give a finite C_pr
for the principal-matrix perturbation. Choose the preliminary radius
also so |a|C_pr is less than half the uniform strong-ellipticity
constant on the compact shift set. This preserves the regularity
estimates in P3 for the complex graph operators; mere Jacobian
nonvanishing would not establish that point.

C_f is the finite supremum of the first a derivative of the explicit
coefficient operator on that preliminary disk. It depends on finitely
many norms of the ACTUAL fbar, η,χ and the fixed atlas. No degree or
amplitude is omitted. Choose a_I>0 within that disk so
2a_I K_I C_f≤1/2. Neumann inversion proves the complete inverse
and joint holomorphy on |a|<2a_I, uniformly on the specified angular
shift sets. This retains the original nonzero ℓ_p.

Let v_(a,z,ζ)=A_(a,z,ζ)^-1ℓ_p, with zero inner Dirichlet trace.
Finite regularity (3.2) gives uniform H^j bounds near the wall for
each fixed j, on smaller closed parameter disks, using the SAME
a_I. It also gives H^j-valued holomorphy: apply the Banach-valued
Cauchy formula first in H¹ and use the uniform higher norm bounds
and dense smooth duals to obtain the same formula in H^j.

Near the wall χ=η=1. For real shifts and real a,

 v_(a,z,ζ)(r,θ,φ)=v_(a,0,0)(r,θ+z,φ+ζ).

The same identity for the Fourier coefficients of the wall radial
derivative extends to complex z,ζ by successive identity theorems.
Thus h_a(θ,φ)=∂r v_(a,0,0)|_(r=8) has a bounded jointly holomorphic
extension on |Im θ|≤σI, |Im φ|≤Bphi+6, and |a|≤a_I.
The extension is for the actual nonzero radial Cauchy datum, not
for a selected free density.

For independent Dirichlet input g, repeat this construction with a
fixed boundary lifting and zero sphere load. Formula (3.2), with its
half-integer levels, gives the scalar DtN bound from H^(q+1) to H^q
uniformly for all the shifted operators. The Fourier identity just
used proves the bound in the independent spaces (D2). Cauchy's
formula for a holomorphic H^q-valued angular shift gives a factor
δ^-1 for each first angular derivative. Since H^(q+1) is controlled
by H^q and its two first angular derivatives, the simultaneous
strip-loss bound in S follows. At a=0 a single azimuthal mode stays
a single mode; its φ derivative costs |m|, and only its θ derivative
uses δ^-1. This proves (S1), with no exponential m factor.

## 6. Physical scalar normal and area are retained

Write R_a=8+a fbar, ρ_a=32+R_a cosθ, and use the real orthonormal
frame e_r,e_θ,e_φ of toroidal coordinates. The complete actual normal
and area are

 N_a²=1+(∂θR_a/R_a)²+(∂φR_a/ρ_a)²,
 nu_a=N_a^-1[e_r-(∂θR_a/R_a)e_θ-(∂φR_a/ρ_a)e_φ],
 dS_a=k^-2 R_a ρ_a N_a dθ dφ.                         (6.1)

For zero Dirichlet total field, tangential differentiation along the
graph gives U_θ=-R_(a,θ)U_r and U_φ=-R_(a,φ)U_r. Therefore its scalar
physical conormal is exactly

 q_a=k N_a h_a.                                      (6.2)

For general pulled Dirichlet data g, it is

 Λ_a g=k N_a ∂r v_a
       -k N_a^-1[R_(a,θ)R_a^-2∂θg+R_(a,φ)ρ_a^-2∂φg]. (6.3)

These formulas prove the preceding claim for the physical scalar
DtN rather than for a coordinate derivative alone. In complex a,
choose the square root N_a holomorphic near N_0=1, after a further
fixed radius shrink. No Hermitian square or absolute value is used
in that algebraic extension. Equations (6.1)-(6.3) reduce exactly to
the real physical normal and area on the real parameter line. For
example q_a dS_a=k^-1 R_aρ_a N_a² h_a dθdφ in the homogeneous case;
this density is not confused with the scalar q_a.

## 7. One short normal Cauchy solve identifies the Eulerian trace

We need a holomorphic evaluation of the actual field at the OLD wall.
The pullback trace itself is identically zero and cannot be used for
that purpose. This section makes the conversion with a fixed, paid
normal margin.

Let s=r-8 in reference coordinates where η=1, and put
R=8+s+a fbar, ρ=32+R cosθ. The exact pulled differential equation is
obtained from (1.2) by replacing the angular derivatives at fixed
physical r with Dθ=∂θ-a fbar_θ∂s and Dφ=∂φ-a fbar_φ∂s.
Writing V for the pullback field, it is

 A Vss+Bθ Vsθ+Bφ Vsφ+R^-2 Vθθ+ρ^-2 Vφφ
                              +c_s Vs+cθ Vθ+V=0,     (7.1)

 A=1+a² fbar_θ²/R²+a² fbar_φ²/ρ²,
 Bθ=-2a fbar_θ/R², Bφ=-2a fbar_φ/ρ²,
 c_s=1/R+cosθ/ρ-a fbar_θθ/R²-a fbar_φφ/ρ²
                                  +a fbar_θ sinθ/(Rρ),
 cθ=-sinθ/(Rρ).

Choose r0≤1/16 and reduce a_I, if necessary, so the displayed
denominators and A stay nonzero for |s|≤r0 on the larger angular
strip in §5. These are explicit smallness conditions on the finite
strip norms of fbar and its first two derivatives. All coefficients
and A^-1 then have finite Fourier algebra norms on slightly smaller
strips, uniformly in complex a,s.

Set Y=(V,Vs,Vθ,Vφ). Its first-order normal system is

 ∂s V=Vs,
 ∂s Vs=-A^-1[Bθ∂θVs+Bφ∂φVs+R^-2∂θVθ+ρ^-2∂φVφ
                                      +c_s Vs+cθVθ+V],
 ∂s Vθ=∂θ Vs,  ∂s Vφ=∂φ Vs.                          (7.2)

The initial vector is (0,h_a,0,0). Take Fourier algebra widths

 (sθ,sφ)=(σ+2ε+v, Bphi+2+v), 0≤v≤2ε.

Section 5 and the positive margins to σI,Bphi+6 bound this initial
vector at v=2ε by a finite Q, uniformly for |a|≤a_I. For example,
a bounded periodic holomorphic function on a larger strip has
Fourier coefficients bounded by its supremum times the exponential
of minus the larger widths; summing with the smaller weights gives
a product of two convergent geometric series. The same observation
bounds all coefficients in (7.2).

The convolution inequality |uv|^W≤|u|^W|v|^W and
sup_(n≥0) n exp(-δ n)≤δ^-1 imply, for 0≤v'<v≤2ε,

 ||L_a(s)||_(X_v→X_v')≤C_N/(v-v'),                   (7.3)

where L_a(s) is the full matrix operator in (7.2), X_v is the fourfold
Fourier algebra just defined, and C_N is finite and independent of
Taylor order. The zero-order terms are included by increasing C_N,
since 2ε<1. This explicitly verifies the one-derivative analytic-scale
hypothesis; no abstract Cauchy theorem is substituted for it.

Use the time-ordered integral series for Y'=L_a(s)Y. In its n-th term,
divide the total width 2ε into n equal losses and parameterize all
integrals along the segment from 0 to s. The ordered simplex volume
is |s|^n/n!. Its X_0 norm is at most

 Q (C_N n/(2ε))^n |s|^n/n!
                     ≤Q(e C_N |s|/(2ε))^n.           (7.4)

Thus on a fixed disk
r_C=min(r0/2,2ε/(4e C_N))>0 the series is bounded by 4Q/3. It is
holomorphic in s and a by locally uniform convergence. On a slightly
smaller angular strip it can be differentiated term by term, solves
(7.2), and has the given initial data. The differences Vθ-∂θV and
Vφ-∂φV have zero s derivative and zero initial data, so (7.1) is
the actual second-order equation. Analytic uniqueness follows by
successively comparing the s Taylor coefficients in (7.2).

For real a it matches the actual exterior pullback near the wall.
Indeed, convert the constructed V back to physical coordinates.
Its difference from U_a is smooth on the exterior side, solves the
constant-coefficient Helmholtz equation, and has zero Dirichlet and
normal data on the actual analytic wall. Extending that difference
by zero to the interior gives a distributional Helmholtz solution
near the wall: both possible interface terms vanish. Interior
analyticity of constant-coefficient Helmholtz, followed by its
identity theorem, makes that difference zero. This proves matching
without assuming preexisting analytic continuation of U_a.

Let F_*=max(1,sup|fbar|) on |Im θ|≤σ+2ε, |Im φ|≤Bphi+2.
Choose a_C>0 with

 2a_C<a_I,  2a_C F_*<r_C/4,                         (7.5)

and all real graph conditions from §5. At |a|≤2a_C the actual
Eulerian field on the old wall and its dimensionless radial derivative
are represented by the holomorphic functions

 G(a,θ,φ)=V(a,-a fbar(θ,φ),θ,φ),
 D(a,θ,φ)=Vs(a,-a fbar(θ,φ),θ,φ).                    (7.6)

Both are bounded on the indicated angular strips; the Vs bound uses
Cauchy's formula on the strictly larger s disk. The composition is
an evaluation of a solution of the actual pulled PDE, with actual
h_a, and is exactly the inverse normal-coordinate change. It is not
a transported W_0 or an assigned auxiliary boundary source.

## 8. The geometric bound for the normalized ACTUAL coefficients

For each fixed exterior compact set, finite parameter differentiation
of the complete pulled equation, followed by the finite estimates
(3.2), gives smooth material derivatives. Applying the finite chain
rule for Φ_a^-1 gives the actual Eulerian derivatives. On the local
old-wall collar (7.6) identifies their traces with the Taylor
coefficients of G. This identification holds first on a common real
exterior open set near the wall and then through the analytic local
extension. There is no substitution of the identically zero material
trace for the Eulerian trace.

Differentiating the actual wall identity
U_a(Y(8+a fbar,θ,φ)/k)=0 and dividing by n! gives

 g_n=-Σ_(j=1)^n fbar^j/j! ∂r^j u_(n-j)|_(r=8).

Since fbar=k f and ∂_(r_phys)=k∂r, this is exactly (S2).
The first term is g_1=-f q_B. All higher mixed contributions occur
in this same normalized identity. Base rotational symmetry and
uniqueness make u_0 axisymmetric; induction in this identity and
commutation of the complete reference Poisson solver with azimuthal
rotations give |m|≤nM. No poloidal finite-band claim is made.

Let C_G be a uniform bound of G in (7.6). Cauchy's formula at
|a|=2a_C gives |g_n|≤C_G(2a_C)^-n on a slightly smaller closed
angular strip. In particular take |Im θ|≤σ and |Im φ|≤1. Contour
shifting in φ gives

 ||g_(n,m)||σ≤C_G(2a_C)^-n exp(-|m|).

Consequently

 H_n(σ)≤C_G(1+2/(e-1))(2a_C)^-n.                    (8.1)

One may take A=(2a_C)^-1 and C=C_G(1+2/(e-1)). This establishes
the requested finite geometric bound from a proved inverse and an
explicit width budget. It does not use a geometric-growth hypothesis.
The cancellations in (S2) are retained by the exact solution and
coordinate composition (7.6), rather than estimated term by term.

## 9. The exact scalar gauge and a one-time modal continuation

We give a complete deep consumer instead of invoking the R4 author
reflection argument. For a Fourier component e^(imφ), set
F_m=√ρ U_m in dimensionless cylindrical meridian coordinates. Direct
differentiation of Δ+1 gives

 v_XX+v_YY+[1+(1/4-m²)/(32+X)²]v=0.

For X+iY=8exp(t+iθ) this becomes

 F_m,tt+F_m,θθ+Q_m(t,θ)F_m=0,
 Q_m=r²[1+(1/4-m²)/(32+r cosθ)²], r=8e^t.            (9.1)

Both the scalar gauge contribution 1/4 and the -m² term are retained.
The branch of √ρ is positive on real points and holomorphic on all
strips used: Re ρ>0 there. The initial data at t=0 are exactly

 F(0)=√ρ G,
 F_t(0)=8√ρ D+(8 cosθ/(2√ρ))G.                      (9.2)

Use also F_θ(0)=∂θ(√ρ G). From §7's angular margins, their Fourier
norms obey, uniformly for |a|≤2a_C,

 Σ_m exp(Bphi|m|) N_m(0,σ0)≤Q_0<∞,
 N_m(t,s)=μ||F_m(t)||^W_s+||F_m,t(t)||^W_s
                                +||F_m,θ(t)||^W_s,
 μ=1+|m|.                                             (9.3)

Here ||h||^W_s=Σ_l |hhat_l|exp(s|l|). The gap from σ+2ε to
σ0 pays the θ derivative; the φ margin of two pays μ and the
Fourier summation. Q_0 is a finite actual-data constant.

For -T1≤t≤To one has r≤10. Since ||cosθ||^W_L=e^L=7/4,
the Fourier algebra Neumann series gives

 ||ρ^-2||^W_L≤(32-10·7/4)^-2=4/841.

Thus ||Q_m||^W_s≤100[1+(m²+1/4)4/841]≤128 μ² for s≤L.
In fact the coefficient multiplying μ² is less than 101; the
constant 128 also covers the other zero-order block below.

Write (9.1) as the system for (μF_m,F_m,t,F_m,θ). Along either
outward time t≥0 or inward time τ=-t≥0, the two derivative blocks
are ±∂θF_m,θ and ±∂θF_m,t. The remaining blocks are ±μF_m,t
and ±(Q_m/μ)(μF_m). The coefficient bounds, with the preceding
slack, give the finite-Fourier generator inequality

 D_τ N_m≤∂_s N_m+128 μ N_m.                           (9.4)

More explicitly the zero-order coefficients on the F_t and μF
components have respective bounds μ and less than 101μ, so their
sum is bounded by 128μ times the component-summed N_m. It follows
along s=σ0-τ that

 N_m(t,σ0-|t|)≤exp(128μ|t|)N_m(0,σ0).                (9.5)

This is not just a formal differential inequality. Project θ to
|l|≤N and solve the resulting finite linear ODE, with the projected
initial vector and projected coefficient products. Projection is
contractive in every Fourier algebra norm, so (9.4)-(9.5) hold
uniformly in N. On any strictly smaller cone
s≤σ0-|t|-δ, the discarded Fourier tails are bounded by exp(-δN)
times the larger-cone norm, including coefficient products. Apply
the same inequality to the difference of two truncations, with
this tail as forcing. For each fixed m it proves Cauchy convergence
uniformly on the time interval and smaller cone. Angular derivatives
converge after another arbitrary strict margin, and the equation
gives the time derivatives. The limit solves (9.1), retains its
initial data and (9.5), and is unique by the difference estimate.
The compatibility F_m,θ=∂θF_m follows from its zero initial defect.
The same construction is locally uniform in the complex parameter a;
each finite ODE is holomorphic in a, so the limit is holomorphic too.

Summing over ALL m is legitimate. From (9.3)-(9.5),

 Σ_m exp((Bphi-128|t|)|m|)N_m(t,σ0-|t|)
                                      ≤exp(128|t|)Q_0. (9.6)

Since |t|≤T1, the azimuthal width remaining is at least four, and
the poloidal width remaining is at least σ0-T1>0. On a further
fixed interior margin, the tails in m are uniformly exponentially
small, proving convergence and holomorphy in a of the full sum.
It solves the full three-dimensional Helmholtz equation after
reversing the gauge. This sum includes every mode, both periods,
and all actual nonzero Cauchy data. The exponential mode cost is
paid ONCE, after the actual nonlinear data have been bounded.

## 10. Entire deep domain, physical identification, and fixed-order bounds

The field just constructed is a single periodic solution on
8exp(-T1)<r<10. Its initial data (9.2) match §7's actual local
Eulerian extension. Analytic Cauchy uniqueness, or the same zero
Cauchy-data interface argument from §7, identifies the two near
r=8 for real a. The modal field therefore agrees with U_a on a
nonempty exterior open portion of this layer.
The physical exterior portion of the layer is exactly
{(r,θ,φ):8+a fbar(θ,φ)<r<10}. It is connected: each radial fiber
joins the complete common torus r=9. Thus the next continuation
uses a checked common fluid component, not merely connectedness of
an unrelated exterior.

Because B_a⊂C_(9/k), the whole connected G_(9/k) is unchanged as
a real physical domain. On it Φ_a is the identity, so the solution
from the complete inverse is holomorphic in a there and is the
actual U_a for real a. The outgoing continuation beyond the sphere
is its full spherical solution with the fixed incident load. On
9<r<10, unique continuation from the just identified exterior
portion shows equality with the modal field for real a. The a
identity theorem then gives equality for complex a as well.

The union of G_(9/k) with 8exp(-T1)<r<10 contains all G_(b_*),
since T1>T and 8exp(-T)=237/50. The fields glue to one W_a there.
The full actual exterior G_(B_a) is connected and contained in
G_(b_*); equality on G_(9/k) propagates throughout it. Thus the
entire actual wall, the original load, scattered outgoing field and
full FF4 are preserved. At a=0 exterior equality identifies W_0
with accepted b0d83d237e1e7fff. No new value is assigned on a
different physical fluid branch.
The rotation axis is contained in G_(9/k), where the original
three-dimensional solution is used; no toroidal chart is extended
through its coordinate singularity.

The real shell K_h in S is a compact subset of the modal layer,
with fixed positive margins from r=8exp(-T1) and r=10. Equation
(9.6) bounds W_a there and on a fixed open enlargement, uniformly
for a in a closed disk strictly inside |a|<2a_C. Constant-coefficient
interior elliptic estimates give every fixed spatial C^j bound on
K_h with this SAME disk. Cauchy's formula in a on one larger disk
then gives every fixed parameter derivative. For instance choose
a_*<a_C/2 also within the graph radii; then

 sup_(|a|≤a_*)||∂_a^l W_a||C^j(K_h)
                    ≤C_j l! (a_C-a_*)^-l.             (10.1)

No a_* or domain is chosen again with j or l. To see the common
Cartesian complex neighborhood, use e^s W_a(x) as a harmonic lift
in four real variables. Interior harmonic derivative estimates on
fixed balls in the open shell give factorial spatial bounds from
the uniform C⁰ bound. Their convergent Taylor series provide fixed
complex polydiscs. A finite cover of K_h has a positive minimum
radius; agreement on real overlaps and successive one-variable
identity theorems glue these series. This gives the same domain
for all a and all fixed derivative orders.

## 11. Source and strategy scope

The accepted real inverse and actual f are the only nontrivial native
inputs used to construct this new family. The a=0 identification uses
accepted b0. R4's whole author result and the helper advice are leads,
not mathematical predecessors. Their missing trace estimate is now
claimed through §§2–8, not silently assumed.

Method credit: Grenier–Nguyen, arXiv:1912.00896v1, §§1–2 motivates the
Fourier generator norms and shrinking-radius argument. The product
inequality, exact hypotheses, linear existence passage and width
budget needed here are all proved in §§7–9. Nicholls–Reitich (JOSA A
21 (2004), §4) motivates retaining cancellations by a transformed
field; its periodic rough-surface theorem is not applied to this torus.
Autin, arXiv:0905.1277v1, §§5.2–5.3, Lemma 6, supplies complex-contour
method context, but its quoted boundaryless deformation result is
NOT used on this exterior Dirichlet problem. The boundary and full
outgoing kernel transport are proved directly in §§2–4. No theorem
from those sources is an unverified black-box premise here.

The one-time constant 128 is deliberately larger than R4's sharp
reflection constant. It buys a direct complete modal Cauchy consumer
with both actual Cauchy traces. A very large φ strip is affordable
because the original f is a FIXED finite Fourier polynomial; its
price is a potentially very small but positive graph parameter disk.
That disk, and its dependence on f, are recorded rather than hidden.

This proof does not control any inner material, thin routes, cavity,
Gram matrix, target price or iteration. It neither supplies nor rules
out the original exact CB counterpair. All claims in this packet
remain AUTHOR_UNVERIFIED pending a whole independent review.

<!-- END COMPLETE ORIGINAL R5 PROOF -->

# Consumer clarifications retaining the entire original proposition

The appended original proof is reproduced in full and its mathematical scope is unchanged. The following definitions and details make its notation and existing arguments explicit; they add no growth, inverse, domain, or amplitude hypothesis.

* Throughout, G_b means R^3 minus the closure of the solid torus C_b defined in the statement; G_(B_a) is the full own exterior of the actual graph material. All Sobolev spaces are complex, and the fixed weak dual is the space of bounded conjugate-linear functionals. R_zeta denotes pullback by the azimuthal rotation (r,theta,phi) -> (r,theta,phi+zeta) for real zeta; its complex use is algebraic continuation of coefficients. The frame is the fixed frame with e3=d. The Fourier coefficient convention is hhat_(l,m)=(2pi)^-2 integral_T2 h(theta,phi) exp(-i(l theta+m phi)) dtheta dphi.

* The independent analytic DtN assertion uses the boundary datum g_(z,zeta)(theta,phi)=g(theta+z,phi+zeta) in the corresponding shifted operator, with zero sphere load for that outgoing Dirichlet solution. Choose a fixed bounded right inverse of the inner trace supported away from the sphere. Its application to g_(z,zeta) is holomorphic in shifts in each smaller strip. Solve for the zero-inner-trace remainder with the proved full inverse. The real-shift covariance, then the identity theorem, identifies its normal trace with the shifted physical DtN. The finite estimates yield H^(q+1)->H^q uniformly. Since ||g||H^(q+1) is bounded by a fixed multiple of ||g||Hq+||partial_theta g||Hq+||partial_phi g||Hq, the strip loss is additive as stated. No free-data inverse or periodic-mode truncation replaces the actual inverse.

* Higher fixed regularity uses the same parameter disk: the complex coefficient denominators and positive principal form have strict margins on the fixed compact parameter set. Each finite number of spatial derivatives of these coefficients is bounded on that same set, although the bound depends on the order. Elliptic iteration therefore changes constants rather than the disk. The coefficient Cauchy bounds in P4 differentiate only the complex flow parameter; the smooth cutoff is never assumed radially analytic.

* For the normal Cauchy solve, further positive angular margins may be used solely to justify differentiation of the uniformly convergent series; the bounded holomorphic functions G,D in the stated widths are obtained before this differentiation. For the modal Galerkin convergence, if N'<N are replaced by a common larger projection, the leading angular derivative commutes with both projections. The remaining discrepancy is a coefficient-product tail. At a fixed strict width loss delta it is bounded by exp(-delta min(N,N')) times the uniform larger-cone norm. The same forced generator estimate makes the approximants Cauchy for every fixed m. A second strict margin gives angular derivatives; the equation gives time derivatives. Thus the full-mode limit and its parameter holomorphy are genuine solution limits.

* In P10's final harmonic-lift sentence, x and s are dimensionless after P1. In physical coordinates use H_a(x,s)=exp(k s) W_a(x); then (Delta_x+partial_s^2)H_a=0. Uniform bounds on fixed real balls in the open housing shell, on one closed a disk strictly inside the larger disk, give factorial spatial estimates. The resulting complex polydiscs may be centered at real points. Intersecting such polydiscs have a nonempty real overlap and are connected, so their extensions agree by the identity theorem. A finite cover and fixed shrink produce one positive complex neighborhood of K_h, independent of every fixed pair of derivative orders j,l.

* The actual first-H amplitude is not included by assumption or conclusion. The interval is the positive local interval proved from the fixed finite profile. Neither the original problem nor any frozen first-H geometry or amplitude is changed.

# Source, cost, quantifier and domain ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED. All new estimates belong
to the whole proposition S/P; no gate or accepted result is reported.

## Selection order and exact costs

| Quantity | Definition and dependence | Established role in the candidate |
|---|---|---|
| k,d,p | Original prescribed data; p=exp(ik d·x), coefficient one | Fixed before the geometry; never differentiated as an extra incident datum |
| B,f | Reference 32/k–8/k torus and EXACT finite Fourier f from accepted ac6 | f is neither reselected nor replaced by a generic sequence |
| fbar | k f | Dimensionless actual graph height; r=8+a fbar |
| L,T,σ | log(7/4), log(400/237), (T+L)/2 | Requested σ is fixed, positive and strictly deeper than T |
| ε,σ0,σI | (L-σ)/8, σ+ε, σ+6ε | Positive retained angular margins; σI<L |
| T1,To | (T+σ)/2, log(5/4) | Inward depth exceeds T; outward endpoint reaches r=10; To<T1 |
| χ | P2 normalized smooth integral, χ=1 near 0, χ=0 after 1, abs(χ')≤4/3 | Entire poloidal distortion supported in r<8e<24 |
| dρ | 32-24 sqrt(cosh(2L))>0 | Actual toroidal coefficient separation and principal-sector margin |
| ellipticity | 1-(4L/3)²>0 and Re ρ_z^-2>0 | Uniform through abs(Im z)≤L, BEFORE any graph perturbation |
| C_E,C_B,R_B,C_X | Fixed-chart H² estimate, coefficient Cauchy bound and flow norm in P3–4 | Finite geometry/operator constants, independent of mode and Taylor order |
| A_X | K/(R_B A_X-1)≤1/2, K_X/A_X≤1/2, with K=C_EC_B, K_X=C_EC_X | Analytic kernel-vector radius; finite steps transport any kernel to the real inverse |
| K_I | Supremum of actual inverse norm on compact shifted-operator set around abs(Im z)≤σI | Its FINITENESS is proved in P4, not a missing hypothesis |
| Bphi | 128 T1+4 | Fixed azimuthal width chosen before the small graph radius; not a truncation |
| η | Fixed radial graph cutoff, one near abs(r-8)<1/8, zero for r≥9 | Actual boundary unchanged by cutoff choice; physical exterior G_(9/k) fixed |
| preliminary graph radius | Denominators/Jacobians nonzero and abs(a) C_pr less than half the base ellipticity constant on the full shift product | Depends on the actual finite strip norms of fbar and cutoff derivatives; retains complex elliptic regularity |
| C_f | Sup of the a derivative of the algebraic weak operator on that preliminary disk and full shift product | operator distance ≤ C_f abs(a), including all mixed coefficients |
| a_I | 2a_I K_I C_f≤1/2, within the preliminary radius | Full outgoing inverse analytic for abs(a)<2a_I; no derivative-order choice |
| r0 | ≤1/16 with all P7 denominators and A nonzero on abs(s)≤r0 | Local normal PDE is genuinely analytic; η is exactly one here |
| C_N | Actual matrix Fourier algebra operator bound in P7, at most C_N/(v-v') | Includes all normal/tangential mixed terms and zero-order coefficients |
| r_C | min(r0/2,2ε/(4e C_N)) | Positive normal Cauchy radius, obtained from a convergent ordered series |
| F_* | max(1,sup abs(fbar)) on θ width σ+2ε and φ width Bphi+2 | Pays the exact Eulerian evaluation s=-a fbar |
| a_C | 2a_C<a_I, 2a_C F_*<r_C/4 and all native real graph conditions | G,D bounded and holomorphic for abs(a)≤2a_C |
| C_G | Actual uniform bound of G=V(a,-a fbar,θ,φ) | Gives H_n≤C_G(1+2/(e-1))(2a_C)^-n |
| A | (2a_C)^-1 | A finite Taylor-growth constant, independent of n |
| Q_0 | Actual modal Cauchy norm of G,D after the recorded angular margins | Includes μF, F_t, F_θ and ALL azimuthal modes |
| modal price | exp(128(1+abs(m))abs(t)) | Paid once in P9; never in a recursive Taylor estimate |
| a_* | Any fixed positive number <a_C/2 within the native ac6 graph interval | Common real parameter interval; all fixed j,l follow afterwards |

The constants can be very large, and a_* correspondingly small. In
particular Bphi is sizable, so the finite Fourier polynomial f can
have a large norm there. This dependence is retained in C_f,F_*,C_N,
a_I and a_C. No uniform bound over a sequence of different profiles,
designs or Taylor-dependent domains is asserted.

## Width accounting

1. The base distorted inverse exists through the closed θ strip L.
   The graph perturbation uses θ width σI=σ+6ε and φ width Bphi+6.
2. Cauchy coefficient estimates give the actual radial Cauchy datum
   in the Fourier algebra at θ width σ+4ε and φ width Bphi+4.
3. The normal Cauchy solve spends a total width 2ε in both variables,
   from (σ+4ε,Bphi+2+2ε) to (σ+2ε,Bphi+2). The larger available
   φ width pays this input. This is a SINGLE short coordinate solve.
4. Evaluating at s=-a fbar leaves these angular strips intact because
   the normal disk condition in (7.5) is uniform on them.
5. One further θ margin ε and φ margin at least one give the exact
   gauged initial norm at (σ0,Bphi), including F_θ and μF.
6. Deep/outward modal propagation to |t|≤T1 retains θ width
   σ0-T1>0 and φ width Bphi-128T1=4. A smaller fixed margin pays
   convergence and derivatives. No second recursive continuation cost.

The requested H_n is estimated on θ width σ, BEFORE the deep
propagation, from the actual bounded holomorphic G. Its estimate
does not depend on an assumed finiteness of limsup H_n^(1/n).

## Complete domains and physical measures

The modal layer is 8e^-T1<r<10. The actual fixed exterior piece is
G_(9/k), with the unchanged full sphere inverse and original load.
Their overlap is 9<r<10. For real a the common physical layer outside
the graph is connected by radial paths to r=9. The union contains
all G_(237/(50k)), including the rotation axis through the exterior
piece. Both angular periods are enforced in the Fourier construction.

K_h has dimensionless minor radii [1899/400,3201/400]. It is strictly
inside the modal layer and contains the COMPLETE 1/(400k) neighborhood
of the minor-radius 19/(4k) housing. Its open enlargement is fixed
before j,l. Uniform bounds and a positive Cartesian complex margin
come from the original constant-coefficient PDE there.

Normals and areas are precisely (6.1). Scalar q_a=kN_a h_a and
q_a dS_a=k^-1R_aρ_aN_a²h_a dθdφ are distinguished. The full outgoing
Dirichlet-to-Neumann map is (6.3), not just a radial coordinate trace.

## Dependency/status boundary

Native ac6, 9c and b0 are the only accepted predecessors. The new
distorted inverse, actual geometric trace estimate and deep family
are INTERNAL AUTHOR conclusions of this whole packet. R4 and both
sub65 reports are method/context only. GN, NR and Autin are primary
method readings, with no imported theorem needed in P.

No actual target membership in an inner-source range, physical
route/Gram/passive cost, invariant renewal or original exact CB pair
is asserted. This analytic outer-field result alone does not supply
any of those conclusions.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json.
codex
I’ll use the three required verification skills in order, check the cited facts, and write the verdict to the specified JSON file. All mathematical checks will use text-only reasoning.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents ../expert_guidance' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/9c6765dbbdd8695f.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 9c6765dbbdd8695f
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [2c98210dc59fde04, edce6d1507222d53, e069ec44db95bf21]
glossary_introduces: {}
external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
---

## statement
# Generic original-wall conormal transversality excludes every exposed X competitor

execution_backend: PHAROS. Author: stage11b, continuation round14.
Status: AUTHOR_UNVERIFIED. This is one complete theorem candidate, with
the entire original-wall rank proof included internally in P.md. No
fact_submit is authorized or made in this round.

## Physical objects and shape topology

Fix any real wavenumber \(k>0\) and direction \(d\in\mathbb S^2\), before
choosing obstacles. The sole physical incident field is
\[
 p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. A legal CB obstacle is a nonempty bounded
open set \(D\subset\mathbb R^3\) whose material is path connected,
whose complete boundary \(\Gamma_D=\partial D\) is connected, compact,
smoothly embedded, one-sided, and \(C^\infty\), and whose complete own
exterior \(G_D=\mathbb R^3\setminus\overline D\) is connected.
One-sided means that locally the material and exterior occupy the two
sides of one embedded graph. No restriction on handles, convexity,
analyticity, or real-frequency interior eigenvalues is imposed.

Let \(U_D=p+s_D\) be the actual sound-soft total field on all of \(G_D\):
\[
 (\Delta+k^2)U_D=0,\qquad U_D|_{\Gamma_D}=0,
 \qquad s_D\text{ is outgoing}.
\]
The outgoing condition is
\(\partial_r s_D-ik s_D=o(r^{-1})\), uniformly in direction.
Use the complete complex FF4 normalization
\[
 s_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}),
 \qquad\omega\in\mathbb S^2.
\]
Let \(\nu_D\) point from material into exterior, and define the actual
fluid-side conormal
\[
 q_D=\partial_{\nu_D}U_D:\Gamma_D\longrightarrow\mathbb C
          \simeq\mathbb R^2.
\]
Smoothness here is up to the complete wall.

Fix any ambient-isotopy class \(\mathscr C\) of legal smooth CB
obstacles. Equip it with the actual \(C^\infty\) shape topology:
the topology of smooth embeddings of the compact complete wall, modulo
smooth reparameterization and with the material side retained. A local
chart at \(D\) consists of real smooth normal graphs
\(y\mapsto y+f(y)\nu_D(y)\), realized by compactly supported ambient
diffeomorphisms. Its topology is generated by all finite \(C^j\)
seminorms of \(f\). The relative \(C^m\) shape topology below uses the
same charts and the \(C^m\) norm, but still only smooth obstacles.

Transversality \(q_D\pitchfork0\) means that, at every point
\(y\in\Gamma_D\) with \(q_D(y)=0\), the real linear map
\[
 D_{\Gamma_D}q_D(y):T_y\Gamma_D\longrightarrow\mathbb R^2
\]
is onto. A function without zeros is transverse by this definition.

## Theorem

The set
\[
 \mathscr T=\{D\in\mathscr C:q_D\pitchfork0\}
\]
is open and dense in the \(C^\infty\) shape topology. In fact, it is
open and dense in the relative \(C^m\) shape topology on smooth
obstacles for every integer \(m\ge6\).

Every \(D\in\mathscr T\) has a finite, possibly empty, conormal zero
set \(q_D^{-1}(0)\). For any legal CB obstacle \(B\), with no
restriction on its ambient-isotopy class, size, response, or distance
from a reference, the equality
\[
 F_B(\omega;d,k)=F_D(\omega;d,k)
       \quad\text{for every }\omega\in\mathbb S^2
\]
implies that one of the following holds:
\[
 B=D,\qquad \overline B\Subset D,\qquad
                 \overline D\Subset B.
\]
Here \(\Subset\) means compact containment in the indicated open
set. In particular every different equal-data competitor in the exposed
X branch of native fact e069ec44db95bf21 is excluded.

The whole original-wall rank input and the requisite shape regularity
are proved internally. More specifically, for a fixed \(D\), a fixed
compact ambient support inside a sufficiently large outer sphere, and
smooth real maps \(\Phi=I+V\) sufficiently small in \(C^6\), the
scalar pullback
\[
 \mathcal Q_D(V)(y)=q_{\Phi(D)}(\Phi(y))
\]
depends continuously on \(V\) in \(C^1(\Gamma_D)\). On the corresponding
open \(C^6\) displacement ball it has a continuously Fréchet
differentiable extension obtained from the fixed-domain weak problem.
For every finite smooth ambient family this gives joint \(C^1\)
regularity in parameters and wall position. The proof first establishes
this extension in a fixed complete wall collar in \(H^4\), and then
takes the correct physical normal trace. It does not infer strong wall
continuity from physical zero-extension \(H^1\) convergence.

## Scope and attribution

This theorem does not exclude either strict nesting orientation. It
asserts neither generic full uniqueness nor universal X exclusion, and
constructs no deformation that preserves a measured far field. The
physical incident plane remains fixed along the approximating shapes;
their far fields are allowed to change.

The only direct native predecessors are 2c98210dc59fde04 part 1 (actual
finite wall jet), edce6d1507222d53 part 1 (complete outgoing Green/FF4
pairing), and e069ec44db95bf21 (the exhaustive original-pair entrance
and its actual zero circles). The unverified stage11n round22 rank
packet, GM 592ef5583cc08207, is incorporated with its entire proof,
not cited as an accepted predecessor. Its strategy credit to sub57,
C054's point-Poisson and complete inverse mechanisms, and the standard
finite-dimensional transversality method are retained. No worldwide
novelty claim is made. General N, X, CB, and SC uniqueness remain open.

## proof
# Complete proof candidate: generic original-wall X exclusion

execution_backend: PHAROS. stage11b, continuation round14.
AUTHOR_UNVERIFIED. No native verification is authorized in this round.
The final statement is S.md. Every auxiliary step below belongs to this
single proof; no unverified auxiliary result is used as a predecessor.

The three direct native inputs, freshly retrieved, are:

1. **2c98210dc59fde04, part 1.** For the actual coefficient-one plane
   response on a smooth complete wall with connected exterior, the
   complex tangential Taylor jet of its conormal is nonzero to finite
   order at every wall point. In fact the accepted statement is stronger,
   but only this consequence is used here.
2. **edce6d1507222d53, part 1.** Complete smooth outgoing Dirichlet
   fields satisfy the FF4 skew Green pairing with coefficient
   \(ik/(8\pi^2)\), with the normal pointing from material into fluid.
   The actual solutions are smooth up to the wall. This input is used
   in the radiation identity, at its one-obstacle scope.
3. **e069ec44db95bf21, parts 1–3.** For two different original legal
   CB obstacles with equal complete FF4 data for this same plane,
   exactly strict nesting or a nonempty finite union of exposed smooth
   intersection circles occurs. Every such circle lies in both actual
   conormal zero sets. The final part of this proof checks the full
   original-pair hypotheses without restricting the competitor.

## I. Entire original-wall rank argument, internally incorporated

The next statement and proof are the complete stage11n round22 source,
copied byte for byte. They are mathematically internal to this proof;
GM 592ef5583cc08207 is an attribution and source locator, not a fact.
The source's own candidate-status and limited-scope paragraphs are
preserved verbatim as part of that historical module. They describe the
rank proposition alone. The generic theorem is proved in Parts II–IV
after the explicit end marker.

The source statement SHA256 is
e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1.
The source proof SHA256 is
7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e.
The complete source and its cited primary passages have been read in
this round. Part II strengthens the source's fixed-smooth-family
regularity to the finite-norm continuity needed for actual shape
openness; it also writes all difference and derivative remainders.

BEGIN VERBATIM N22 RANK STATEMENT

# Original-wall conormal shape evaluation has real rank two

execution_backend: PHAROS. Author: stage11n, continuation round22.
Status: AUTHOR_UNVERIFIED; no fact_submit is authorized in this round.
This is a complete candidate proposition, not an accepted fact.

Fix \(k>0\) and \(d\in\mathbb S^2\), and set
\(p(x)=\exp(ikd\cdot x)\), with coefficient exactly one. Let
\(D\subset\mathbb R^3\) be a nonempty bounded open set whose material is
path connected, whose complete boundary \(\Gamma=\partial D\) is compact,
connected, smoothly embedded, one-sided and \(C^\infty\), and whose complete
exterior \(G=\mathbb R^3\setminus\overline D\) is connected. These are the
original legal CB hypotheses. Let \(\nu\) point from the material into \(G\).
Let \(U=p+s\) be the actual sound-soft solution on all of \(G\), with zero
trace on all of \(\Gamma\), and with \(s\) outgoing. Put
\(q=\partial_\nu U\), taking its actual fluid-side trace.

For any outgoing field \(v\), its far field \(F_v\) uses FF4:
\[
v(r\omega)=\frac{e^{ikr}}{4\pi r}F_v(\omega)+O(r^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Sphere and wall integrals use their ordinary induced area measures.

For smooth complex boundary data \(f\), let \(\mathcal P_Df\) be the full
outgoing Dirichlet solution on \(G\), and define the scalar operator
\(\Lambda_Df=\partial_\nu\mathcal P_Df\). Fix a point \(y_0\in\Gamma\)
with \(q(y_0)=0\).

For real \(h\in C^\infty(\Gamma)\), let \(\Phi_t\) be any smooth compactly
supported ambient deformation with \(\Phi_0=\mathrm{Id}\) and wall velocity
\(\partial_t\Phi_t|_{t=0}=h\nu\). For small real \(t\), put
\(D_t=\Phi_t(D)\). Let \(U_t=p+s_t\) be its actual solution for the SAME
physical-coordinate function \(p\). Denote the material-outward normal on
\(\partial D_t\) by \(\nu_t\). The pullback under consideration is the
scalar material-point pullback
\[
\widetilde q_t(y)=\nu_t(\Phi_t(y))\cdot\nabla U_t(\Phi_t(y)).
\]

**Proposed conclusion.** This pullback is differentiable in every fixed
smooth seminorm. With \(H=\operatorname{div}_\Gamma\nu\),
\[
\dot{\widetilde q}_0=-\Lambda_D(hq)-Hhq.
\tag{S1}
\]
In particular its evaluation at \(y_0\) is the real linear map
\[
\mathcal T_{D,y_0}h
=\left.\frac{d}{dt}\widetilde q_t(y_0)\right|_{t=0}
=-[\Lambda_D(hq)](y_0).
\tag{S2}
\]
For EVERY relatively open wall neighborhood \(\Sigma\) of \(y_0\),
\[
\mathcal T_{D,y_0}:
C_c^\infty(\Sigma\setminus\{y_0\};\mathbb R)\longrightarrow\mathbb C
\quad\hbox{is onto over }\mathbb R.
\tag{S3}
\]
Thus two real directions \(h_1,h_2\) may be chosen, each with support
compactly contained in \(\Sigma\setminus\{y_0\}\), such that
\[
\operatorname{Im}\bigl(\overline{\mathcal T_{D,y_0}h_1}
                              \mathcal T_{D,y_0}h_2\bigr)\ne0.
\]
Their ambient extensions can be chosen identically zero near \(y_0\).
Small deformations preserve every CB condition and the embedded topology.
No quantitative bound uniform over \(D,y_0\) or shrinking \(\Sigma\) is claimed.

The proof establishes the following carrying kernel statements internally.
Let \(G_D(x,z)\) be the outgoing Dirichlet Green kernel normalized by
\((\Delta_x+k^2)G_D(x,z)=-\delta_z\). Set
\(P_y(x)=\partial_{\nu_y}G_D(x,y)\), for \(x\in G,y\in\Gamma\), and let
\(Q(\omega,y)\) be its FF4 far field. The distribution kernel \(K\) of
\(\Lambda_D\) is symmetric under transpose, with physical area convention;
away from the diagonal it equals
\(\partial_{\nu_y}\partial_{\nu_z}G_D(y,z)\).
Its entrywise imaginary part is the smooth real symmetric kernel
\[
\operatorname{Im}_{\rm entry}K(y,z)
=\frac{k}{16\pi^2}\int_{\mathbb S^2}
      \overline{Q(\omega,y)}Q(\omega,z)\,d\omega,
\qquad
\operatorname{Im}_{\rm entry}K(y,y)>0.
\tag{S4}
\]
For an orthonormal tangent graph chart \(\kappa\) with \(\kappa(0)=y_0\),
\[
\operatorname{Re}K(y_0,\kappa(z))
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}),\qquad z\to0,
\tag{S5}
\]
uniformly in direction. All operators here retain the complete original
exterior and all real-frequency resonances.

The only carrying native predecessors are `2c98210dc59fde04`, part1
(finite nonzero tangential jet of the actual \(q\)), and
`edce6d1507222d53`, part1 (smooth outgoing Dirichlet fields and their complete
FF4 skew Green pairing). The original C054 Poisson nonvanishing argument
is reproduced, with its exact historical source and review identity retained.
The local layer-parametrix argument is expanded in the proof, with the
precise Taylor primary-source scope recorded in SOURCE_SCOPE.md.

This conclusion is a pointwise rank result for real velocities on the
original wall. It asserts no spatial transversality of the present \(q\),
no parametric genericity, no same-data deformation, no full-wall inverse,
and no exclusion of an original matching pair. General N/X/CB/SC uniqueness
remains open. The odd order three in (S5) is used explicitly; no
two-dimensional analogue is asserted.

END VERBATIM N22 RANK STATEMENT

BEGIN VERBATIM N22 RANK PROOF

# Complete author proof: original-wall conormal evaluation

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No native gate in this round.
The statement is STATEMENT.md. All local claims below are internal steps of
this one proposition, not separately asserted facts.

## 0. Fixed outgoing inverse, regularity, and the exact inputs

Use the definitions and normal in the statement. Native
`edce6d1507222d53`, part1, provides smooth complete outgoing Dirichlet
fields and, for any two such fields with traces \(f,g\), the identity
\[
\int_\Gamma\{\overline f\Lambda_Dg-g\overline{\Lambda_Df}\}\,dS
=\frac{ik}{8\pi^2}\int_{\mathbb S^2}
                   F_g\overline{F_f}\,d\omega.
\tag{0.1}
\]
Its normal is the same material-outward normal as ours; its normalization
is FF4. Native `2c98210dc59fde04`, part1, gives a finite nonzero
tangential Taylor jet of the actual \(q\) at every point of \(\Gamma\).
Only this finite-order consequence, not its stronger phase-current
conclusions, is needed in Section6.

Here are the fixed-inverse details needed when differentiating or using
interior sources. They also identify why real interior eigenfrequencies
cause no restriction. Choose \(R\) so large that the deformation is
identically the identity near and outside \(S_R\), and put
\(X=B_R\setminus\overline D\). Let
\(\mathcal V=\{u\in H^1(X):u|_\Gamma=0\}\). The full exterior-sphere
outgoing DtN, denoted \(T_R\), is diagonal in all spherical harmonics:
\[
(T_R)_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)},
\quad
\operatorname{Im}(T_R)_\ell
=\frac1{kR^2|h_\ell^{(1)}(kR)|^2}>0,
\quad \ell=0,1,\ldots .
\tag{0.2}
\]
The Wronskian of the real and imaginary radial solutions is \(1/z^2\),
so none of these denominators vanishes on \(z>0\). At fixed \(kR\),
\((T_R)_\ell=-(\ell+1)/R+O((\ell+1)^{-1})\). For clarity, the latter
estimate follows by factoring the exact finite outgoing expression as
\[
h_\ell^{(1)}(z)=-i(2\ell-1)!!z^{-\ell-1}e^{iz}B_\ell(z),\quad
B_\ell(z)=\sum_{m=0}^{\ell}\frac{(-iz)^m}{m!}
 \prod_{j=0}^{m-1}\frac{2(\ell-j)}{2\ell-j}.
\]
For \(\ell\ge1\), the product differs from one by at most
\(m(m-1)/(2\ell)\). The missing exponential tail is bounded using
\(m^2/\ell\ge1\) for \(m>\ell\). Thus on any fixed complex disk
\(B_\ell=e^{-iz}+O(\ell^{-1})\), with differentiated estimates from
Cauchy's formula. This gives the displayed asymptotic. The \(\ell=0\)
mode is retained separately, not discarded.

The form
\[
\mathfrak a(u,v)=\int_X(\nabla u\cdot\nabla\overline v-k^2u\overline v)
 -\langle T_R\gamma_Ru,\gamma_Rv\rangle
\tag{0.3}
\]
is Fredholm of index zero on \(\mathcal V\). Indeed, replacing \(T_R\)
by the real diagonal \(-(\ell+1)/R\) and deleting \(-k^2\) gives a
coercive form. Its gradient and positive outer trace terms control the
\(H^1\) norm: otherwise Rellich compactness gives a nonzero constant
limit with zero outer trace. The set \(X\) is connected, since exterior
paths may have excursions outside \(B_R\) replaced in the obstacle-free
spherical collar. The volume inclusion \(H^1\to L^2\) is compact, and
the difference of sphere operators is compact
\(H^{1/2}(S_R)\to H^{-1/2}(S_R)\) by its diagonal estimate.

If \(\mathfrak a(u,v)=0\) for all \(v\), taking the imaginary part at
\(v=u\) and using (0.2) kills every outer trace coefficient. Extend by
the full outgoing series; the extension vanishes outside the sphere,
and unique continuation makes \(u=0\). Hence (0.3) is invertible.
Unique continuation here is for the constant-coefficient Helmholtz
equation in its actual connected fluid; interior analyticity also follows
by making \(e^{kt}u(x)\) harmonic in four real variables. No material
region is filled with a solution.

A boundary lift and (0.3) solve any smooth boundary trace or compactly
supported volume source. The inverse bounds the \(H^1\) norm by the
appropriate data norms. Fixed-chart Dirichlet elliptic estimates give,
on a smaller collar, \(H^{N+2}\) control by \(H^N\) source and the
\(H^1\) norm. To obtain these estimates one flattens the smooth wall,
uses tangential difference quotients of a cutoff equation, and uses the
equation's nonzero second normal coefficient to recover normal
derivatives; iteration gives each finite \(N\). The same estimates apply
uniformly to a sufficiently small smooth coefficient perturbation on
these fixed charts. In particular \(\Lambda_D:C^\infty\to C^\infty\)
is continuous. These are fixed-geometry statements.

This fixed-inverse argument and the exact formulas in (0.2) are the
carrying construction of historical C054, Appendix F, reproduced at the
scope needed here. Its original proof and review identities are in
SOURCE_SCOPE.md and the preserved source text. They are not new outputs
of this round. The full proposition here remains author-only.

## 1. Actual shape derivative and the scalar material pullback

Extend \(h\nu\) smoothly in a compact tubular neighborhood of the
complete wall, using the nearest-wall projection and a normal cutoff.
For instance, for \(x=y+r\nu(y)\), use
\(V(x)=\chi(r)h(y)\nu(y)\), and extend by zero beyond the collar.
Choose \(\Phi_t=\mathrm{Id}+tV\) for small \(t\); any other smooth
deformation with the same velocity gives the same first derivative.
These are ambient diffeomorphisms, so material connectedness, wall
connectedness, exterior connectedness, and embedded topology persist.

Write \(w_t=U_t\circ\Phi_t\), \(F_t=D\Phi_t\), \(J_t=\det F_t\).
On the fixed \(X\), its variational form has coefficients
\[
A_t=J_tF_t^{-1}F_t^{-T},\qquad n_t=J_t,
\]
and the same whole outer-sphere operator \(T_R\). Its fixed load is
\[
\ell_p(v)=\langle\partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle.
\tag{1.1}
\]
It is fixed because \(p\) is fixed in physical coordinates and
\(\Phi_t\) is the identity near the sphere. The coefficients and the
form are differentiable in operator norm \(\mathcal V\to\mathcal V^*\).
The fixed inverse from Section0 and a Neumann series imply
\(w_t\) is differentiable in \(H^1\). In each fixed collar chart,
the difference-quotient equations have smooth coefficients converging
in every finite coefficient norm. Applying the estimates of Section0
to their remainders gives convergence in every fixed \(H^N\) on a
smaller collar. Finite covering and Sobolev embedding give differentiability
in every smooth seminorm up to the wall. This argument asks for no
uniform estimates over unrelated geometries.

Let \(\dot w=\partial_tw_t|_0\) and
\(v_h=\dot w-V\cdot\nabla U\). Differentiating the physical equation on
compact subsets of \(G\) gives \((\Delta+k^2)v_h=0\). Its trace is
\(-h q\), since \(w_t|_\Gamma=0\) and \(\nabla_\Gamma U=0\). Outside
\(S_R\), the original incident field has derivative zero, and the
derivative satisfies the same outgoing sphere relation. Consequently
\[
v_h=-\mathcal P_D(hq).
\tag{1.2}
\]
This is an actual derivative of the original incident problem. It is
not a choice of independent complex Dirichlet data.

The unit-normal transport is
\[
\nu_t(\Phi_ty)=\frac{F_t(y)^{-T}\nu(y)}{|F_t(y)^{-T}\nu(y)|},
\qquad \dot\nu=-\nabla_\Gamma h
\]
for the purely normal wall velocity. Differentiating the gradient
pullback gives
\[
\left.\partial_t[\nabla U_t(\Phi_ty)]\right|_0
=\nabla\dot w-(DV)^T\nabla U
=\nabla v_h+D^2U\,V.
\]
Thus
\[
\dot{\widetilde q}_0
=\partial_\nu v_h+h\partial_{\nu\nu}U
                  -\nabla_\Gamma h\cdot\nabla_\Gamma U.
\tag{1.3}
\]
In fluid Fermi coordinates the Laplacian at the wall is
\(\partial_{\nu\nu}+H\partial_\nu+\Delta_\Gamma\), with
\(H=\operatorname{div}_\Gamma\nu\). The zero trace and Helmholtz
equation therefore give \(\partial_{\nu\nu}U=-Hq\).
Combining this with (1.2) proves (S1) and (S2).

If one instead pulls back the density \(q_t\,dS_t\), its area derivative
adds \(Hhq\); that is a different convention. A tangential wall velocity
would add tangential material transport. Neither change is made here.
The scalar identities agree with the smooth normal-velocity case of
Escapil-Inchauspé–Jerez-Hanckes, arXiv:2011.10344v1, Theorem13,
(20) and (26); the derivation above specifies all transport terms
independently of the paper's material-derivative notational issues.

## 2. Full Green kernel, transpose reciprocity, and the far-field kernel

Write \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\). For \(z\in G\), define
\[
G_D(x,z)=\Phi_k(x-z)-\mathcal P_D[\Phi_k(\cdot-z)|_\Gamma](x).
\tag{2.1}
\]
The fixed inverse and local boundary estimates show joint smoothness
away from pole collisions, including up to a smooth boundary in a
variable separated from the other variable. Bilinear Green's identity
on a truncated exterior with small pole balls removed gives
\[
G_D(x,z)=G_D(z,x).
\tag{2.2}
\]
The inner-wall values are zero. At the outer sphere the leading
\(ik\)-products of two outgoing fields cancel WITHOUT conjugation and
the remaining integral tends to zero. The pole terms have the same
coefficient because \((\Delta+k^2)\Phi_k=-\delta\).

The same calculation for two smooth outgoing Dirichlet fields gives
\[
\int_\Gamma f\Lambda_Dg\,dS
=\int_\Gamma g\Lambda_Df\,dS.
\tag{2.3}
\]
This is transpose symmetry, not self-adjointness. In particular the
distribution kernel \(K\), with respect to physical area, is symmetric.

Green representation with (2.1) yields
\[
\mathcal P_D f(x)=\int_\Gamma P_y(x)f(y)\,dS_y,
\qquad P_y(x)=\partial_{\nu_y}G_D(x,y).
\tag{2.4}
\]
The sign is positive: the outward fluid normal on the inner wall is
\(-\nu\), while the Green equation has right-hand side \(-\delta\).
If \(f\) is supported away from \(y\), the integration in (2.4) is
separated when taking the normal trace at \(y\). It follows that
\[
K(y,z)=\partial_{\nu_y}\partial_{\nu_z}G_D(y,z),\qquad y\ne z.
\tag{2.5}
\]
This formula does not specify the diagonal finite-part distribution.

For fixed \(x\) in a compact subset of the closed exterior, including
any fixed number of boundary derivatives, (2.1) gives
\[
G_D(x,R\omega)=\frac{e^{ikR}}{4\pi R}
 \{U_D(x;-\omega)+O(R^{-1})\}.
\tag{2.6}
\]
Indeed the free fundamental solution and its whole-wall trace have
the leading plane \(e^{-ik\omega\cdot x}\); the bounded correction
map takes its trace to the corresponding scattered correction. The
remainder is bounded in any chosen smooth data norm before applying
the inverse. Differentiating at \(x=y\in\Gamma\), and using (2.2),
gives the FF4 amplitude
\[
Q(\omega,y)=\partial_\nu U_D(y;-\omega),\qquad
P_y(R\omega)=\frac{e^{ikR}}{4\pi R}Q(\omega,y)+O(R^{-2}).
\tag{2.7}
\]
All mixed derivatives in \(\omega,y\) exist and are continuous, by
the fixed inverse applied to the smooth family of plane traces. Thus
\(Q\in C^\infty(\mathbb S^2\times\Gamma)\). Taking far fields in
(2.4), or taking the limit uniformly in its boundary variable, gives
\[
(\mathcal A_Df)(\omega):=F_{\mathcal P_Df}(\omega)
=\int_\Gamma Q(\omega,y)f(y)\,dS_y.
\tag{2.8}
\]
The other plane directions in (2.6)–(2.7) are only definitions used to
calculate the mathematical kernel. No observation or control beyond
the original \(p\) is introduced.

## 3. Smooth imaginary kernel and strict positivity at every wall point

Use inner products linear in the second entry. Applying (0.1) to
arbitrary smooth \(f,g\) and using (2.8) gives the weak operator identity
\[
\frac{\Lambda_D-\Lambda_D^*}{2i}
=\frac{k}{16\pi^2}\mathcal A_D^*\mathcal A_D.
\tag{3.1}
\]
The adjoint has distribution kernel \(\overline{K(z,y)}\).
By transpose symmetry (2.3), this is \(\overline{K(y,z)}\).
Consequently (3.1), tested against all smooth tensor products, is the
distribution-kernel identity
\[
\operatorname{Im}_{\rm entry}K(y,z)
=B(y,z):=\frac{k}{16\pi^2}\int_{\mathbb S^2}
                 \overline{Q(\omega,y)}Q(\omega,z)\,d\omega.
\tag{3.2}
\]
The right side is smooth on the entire product \(\Gamma\times\Gamma\).
Equality of the distribution kernels follows because smooth finite
sums of tensor products are dense in the smooth test-function topology
on this compact product. In particular the entrywise imaginary part
has no surviving diagonal singular distribution. The left side is
real and symmetric, so the right side is real and symmetric as well;
this reality is a consequence of reciprocity, not of the Gram notation
alone. Formula (3.2) is obtained first with smooth data, without
applying an energy formula directly to boundary delta functions.

We next prove that \(Q(\cdot,y)\ne0\) for EVERY fixed \(y\in\Gamma\).
This is the original C054 §2 source argument, retained explicitly
because positive semidefiniteness of (3.1) would not imply it.

In exterior Fermi coordinates \((s,t)\), \(t\ge0\), near \(y\), the
Helmholtz operator has the form
\[
L=\partial_t^2+b(s,t)\partial_t+L_{\rm tan}(s,t,\partial_s)+k^2,
\]
with smooth real coefficients. Choose real \(a_1(s)\) compactly
supported in the chart and equal to one near \(y\), and \(a_0=0\).
For an integer \(N\ge4\), choose \(a_2,\ldots,a_{N+2}\) recursively so
that the coefficients of \(t^0,\ldots,t^N\) in
\(L\sum_{j=0}^{N+2}a_j(s)t^j\) vanish. At order \(t^j\), the new
coefficient is \((j+2)(j+1)a_{j+2}\) plus already known terms. The
recursion preserves compact support in \(s\).

Multiply this polynomial by a smooth normal cutoff equal to one
near zero and extend by zero elsewhere in the exterior. The resulting
smooth compactly supported \(w\) has whole-wall trace zero and
\(\partial_\nu w(y)=1\). Its source \(f=Lw\) satisfies
\(f=O(t^{N+1})\) near the wall, with all differentiated Taylor bounds.
Let \(f_\delta\) vanish for \(t<\delta\), agree with \(f\) for
\(t>2\delta\), and use a smooth transition with derivatives bounded
by constants times \(\delta^{-j}\). Then \(f_\delta\) is supported
strictly inside \(G\), and
\[
f_\delta\longrightarrow f\quad\hbox{in }H^N.
\tag{3.3}
\]
For a derivative of order \(j\le N\), each transition term is
\(O(\delta^{N+1-j})\) on a layer of volume \(O(\delta)\); the
omitted derivatives in the inner layer obey the same estimate.

Let \(w_\delta\) be the outgoing zero-Dirichlet solution of
\(Lw_\delta=f_\delta\). The source estimate in Section0 implies
\(w_\delta\to w\) in \(H^{N+2}\) on a wall collar, hence in
\(C^1\) there. Its separated-source representation is
\[
w_\delta(x)=-\int_G G_D(x,z)f_\delta(z)\,dz.
\]
If \(P_y\) vanished identically on \(G\), differentiation at \(y\)
would give \(\partial_\nu w_\delta(y)=0\) for every \(\delta\),
contrary to the limit \(\partial_\nu w(y)=1\). Thus \(P_y\ne0\).
It is outgoing and homogeneous in its open exterior variable. If its
far field vanished, its outgoing spherical expansion outside an
enclosing ball would have every coefficient zero; unique continuation
in the connected \(G\) would make it zero everywhere. Therefore
\(Q(\cdot,y)\ne0\). From (3.2) we obtain
\[
B(y,y)=\frac{k}{16\pi^2}\|Q(\cdot,y)\|_{L^2(\mathbb S^2)}^2>0.
\tag{3.4}
\]
This proof permits \(q(y)=0\) for the original illumination and uses
no injectivity of an interior single layer.

## 4. The actual off-diagonal singularity, with its error estimate

We prove, rather than assume from a symbol alone, the directional
estimate (S5). The elementary local layer construction used here is
the one in Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal
Variants*, §2.2, equations (2.2.1)–(2.2.9), in the current author PDF
specified in SOURCE_SCOPE.md. Its local statement is: on a smooth
compact boundary the single and double layers of a Laplace fundamental
solution are pseudodifferential operators of order \(-1\), the single
layer is elliptic with symbol of magnitude \(1/(2|\xi|_g)\), and the
Green boundary identity gives the DtN symbol by a parametrix. Taylor
uses a fundamental solution of \(\Delta\) and the outward normal of a
bounded interior; ours uses \((\Delta+k^2)\Phi_k=-\delta\) and the
material-outward normal for an exterior solution. All signs and the
Helmholtz passage are derived below. Taylor's positivity/self-adjointness
of the interior Laplace DtN is not applied to our outgoing operator.

Define the boundary layers
\[
(Sf)(y)=\int_\Gamma\Phi_k(y-z)f(z)\,dS_z,\qquad
(Cf)(y)=\int_\Gamma\partial_{\nu_z}\Phi_k(y-z)f(z)\,dS_z.
\tag{4.1}
\]
The letter \(C\) here denotes only the double-layer boundary operator.
Both kernels in (4.1) are locally integrable on a smooth surface.
They satisfy
\[
S,C\in\Psi^{-1}(\Gamma),\qquad
\sigma_{-1}(S)(y,\xi)=\frac1{2|\xi|_{g(y)}}.
\tag{4.2}
\]
Here \(\Psi^j\) means that in each scalar-function chart, after
cutoffs, the operator has a symbol \(a(x,\xi)\) with
\(|\partial_x^\alpha\partial_\xi^\beta a|
 \le C_{\alpha\beta}\langle\xi\rangle^{j-|\beta|}\),
and a smooth kernel remainder. The principal symbols in use have
remainders one order lower.

The local calculation giving (4.2) is as follows. In a smooth chart
\(\kappa\), put \(w=x-z\), \(g=(D\kappa)^TD\kappa\), and
\(J_\Gamma=\sqrt{\det g}\). The leading kernel of \(S\), expressed
relative to coordinate Lebesgue measure, is
\[
\frac{J_\Gamma(x)}{4\pi\sqrt{w^Tg(x)w}}.
\tag{4.3}
\]
The tangent-plane Fourier transform of \((4\pi|w|)^{-1}\) in two
variables is \((2|\xi|)^{-1}\), with convention
\(\widehat f(\xi)=\int e^{-iw\cdot\xi}f(w)\,dw\).
Changing variables by \(g(x)^{1/2}\) cancels the Jacobian factor in
(4.3) and gives its symbol in (4.2).

For completeness, the lower-order classification is local and does
not use an inverse problem. Taylor-expand \(\kappa(x-w)\), its area
density and its normal about \(x\), writing \(w=r\theta\).
The distance is \(r\) times a positive smooth function of
\((x,r,\theta)\). The free kernel has expansion
\[
\Phi_k(r)=\frac1{4\pi r}+\frac{ik}{4\pi}+O(r).
\tag{4.4}
\]
Expansion to any finite order in \(r\), with differentiated
remainders, yields homogeneous weak-singularity terms starting at
degree \(-1\). Their Fourier transforms give symbols of orders
\(-1,-2,\ldots\); smooth polynomial terms are absorbed into the
smooth localized kernel. The remainder estimates follow by splitting
into dyadic annuli in \(w\) and integrating by parts in its Fourier
transform. For the double layer, the normal factor satisfies
\[
\nu(\kappa(x-w))\cdot(\kappa(x)-\kappa(x-w))=O(r^2).
\]
It multiplies a radial derivative divided by \(r\), whose leading
order is \(r^{-3}\); hence its expansion also starts at degree
\(-1\). This proves the claimed orders, including uniform symbol
estimates after any finite chart differentiation. The term
\(ik/(4\pi)\) in (4.4) is smooth; the other Helmholtz corrections
have lower order. In particular the Laplace layer construction read
in the primary source applies with exactly the symbol in (4.2).

There is an elliptic LEFT PARAMETRIX \(E\in\Psi^1(\Gamma)\) such that
\[
ES=I+R_\infty,\qquad R_\infty\hbox{ has a smooth kernel},\qquad
\sigma_1(E)=2|\xi|_g.
\tag{4.5}
\]
To recall the mechanism, start with the cutoff reciprocal of the
nonzero principal symbol in (4.2). In composing symbols use the
expansion
\[
a\#b\sim\sum_\alpha
 \frac{1}{i^{|\alpha|}\alpha!}
       (\partial_\xi^\alpha a)(\partial_x^\alpha b).
\tag{4.6}
\]
Taylor's formula in the intermediate spatial variable and integration
by parts give (4.6), with remainder of order
\(\operatorname{ord}a+\operatorname{ord}b-N\) after \(N\) terms.
Cancel successively the terms of orders \(-1,-2,\ldots\) in the
initial product minus identity; each cancellation divides only by
the principal symbol. A smooth high-frequency cutoff summation of
these symbols gives (4.5), with a remainder of arbitrarily negative
order and therefore smooth kernel. A partition of unity gives the
global construction. This is a parametrix modulo a smooth operator,
not an assertion that \(S\) is invertible. Any finite-dimensional
kernel of a resonant real-frequency single layer is allowed.

For an outgoing Dirichlet field \(u=\mathcal P_Df\), the free-space
Green representation is
\[
u=\mathcal D_k f-\mathcal S_k\Lambda_Df\quad\hbox{in }G.
\]
With our normal the exterior double-layer trace is
\(\tfrac12I+C\), and the single layer is continuous. The jump sign
can also be checked by flattening: for fluid \(t>0\) and normal
\(+\partial_t\), the flat kernel \(\partial_{\nu_z}\Phi_0\) has
integral tending to \(+1/2\). The remaining weakly singular curved
part gives \(C\). Taking the trace yields
\[
S\Lambda_D=-\tfrac12I+C.
\tag{4.7}
\]
Multiplying by the parametrix gives
\[
\Lambda_D=-\tfrac12E+EC-R_\infty\Lambda_D.
\tag{4.8}
\]
The last term has a smooth kernel. In fact, transpose symmetry (2.3)
allows \(\Lambda_D\) to be applied in the second variable of the
smooth kernel of \(R_\infty\). Continuity
\(C^\infty(\Gamma)\to C^\infty(\Gamma)\) then gives joint
smoothness, including all derivatives of the first variable.
Equivalently, this follows by extending \(\Lambda_D\) to
distributions using its transpose. Thus (4.8) proves
\[
\Lambda_D\in\Psi^1(\Gamma),\qquad
\sigma_1(\Lambda_D)=-|\xi|_g,
\tag{4.9}
\]
with an order-zero remainder. The complete exterior correction is
included in (4.8); it has not been replaced by a local boundary problem.

Now fix the target point. Choose the tangent graph chart
\[
\kappa(z)=y_0+z_1e_1+z_2e_2+\psi(z)\nu(y_0),\qquad
\psi(0)=0,\quad D\psi(0)=0,
\]
where \(e_1,e_2\) are an orthonormal tangent basis. Use cutoffs equal
to one near zero. In Kohn–Nirenberg coordinates, the symbol row at
the output point zero is
\[
a(0,\xi)=-|\xi|+r_0(\xi),\qquad r_0\in S^0,
\tag{4.10}
\]
where the principal part can be smoothly cut off for \(|\xi|<1\);
that change has a bounded smooth off-diagonal kernel.

The inverse Fourier transform of \(e^{-t|\xi|}\) is the half-space
Poisson kernel
\[
\frac{t}{2\pi(t^2+|z|^2)^{3/2}},\qquad t>0.
\]
Its normal derivative at \(t=0\), for \(z\ne0\), is
\((2\pi)^{-1}|z|^{-3}\). Differentiating the multiplier gives
\(-|\xi|\), so the off-diagonal kernel of the principal term in
(4.10) has exactly this POSITIVE coefficient.

We need an actual bound for the remainder. Split \(r_0\) into
frequency annuli \(|\xi|\asymp2^j\), \(j\ge0\), and a low-frequency
piece. The symbol estimates and integration by parts give, for any
fixed \(N\), the bound
\[
|k_j(0,z)|\le C_N2^{2j}(1+2^j|z|)^{-N}.
\tag{4.11}
\]
For \(2^j|z|\le1\), summing the geometric series of \(2^{2j}\)
is \(O(|z|^{-2})\). For \(2^j|z|>1\), choose \(N>2\); the
remaining geometric series has the same bound. The low-frequency
and smoothing terms are bounded. Consequently the coordinate kernel
satisfies
\[
K(y_0,\kappa(z))J_\Gamma(z)
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}),\qquad z\ne0.
\tag{4.12}
\]
All constants in (4.11) are uniform in the direction of \(z\), so
the remainder in (4.12) is uniform. Since this graph chart has
\(J_\Gamma(z)=1+O(|z|^2)\), division by its positive area density
gives
\[
A(z):=\operatorname{Re}K(y_0,\kappa(z))
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}).
\tag{4.13}
\]
In particular \(A(z)>0\) for every sufficiently small nonzero \(z\),
with a direction-independent lower bound \(A(z)\ge c|z|^{-3}\).
By Section3,
\[
B(z):=\operatorname{Im}K(y_0,\kappa(z))
=B(y_0,y_0)+O(|z|),\qquad B(y_0,y_0)>0.
\tag{4.14}
\]
The symbol calculation alone would not give (4.14). It comes from
the complete outgoing radiation identity and per-point nonvanishing.

## 5. Real annihilators and the punctured support space

For the full velocity space, define the complex distribution
\(K_{y_0}=\Lambda_D^{\mathrm t}\delta_{y_0}\), where the transpose
uses the complex bilinear pairing. Then
\(\langle K_{y_0},f\rangle=(\Lambda_Df)(y_0)\).
The finite-dimensional real annihilator criterion says
\[
\operatorname{rank}_{\mathbb R}\mathcal T_{D,y_0}<2
\quad\Longleftrightarrow\quad
\exists\beta\in\mathbb R:\quad
\operatorname{Im}(e^{-i\beta}qK_{y_0})=0
\quad\hbox{as a real distribution}.
\tag{5.1}
\]
Every nonzero real linear functional on \(\mathbb C\) is a nonzero
real multiple of \(z\mapsto\operatorname{Im}(e^{-i\beta}z)\).
This proves the criterion even if the image is zero-dimensional.

We prove the stronger punctured statement directly. Let \(\Sigma\)
be a neighborhood of \(y_0\) in \(\Gamma\). For
\(h\in C_c^\infty(\Sigma\setminus\{y_0\};\mathbb R)\), the
support is separated from \(y_0\), and (2.5) gives the ordinary,
absolutely convergent integral
\[
\mathcal T_{D,y_0}h
=-\int_\Sigma K(y_0,z)q(z)h(z)\,dS_z.
\tag{5.2}
\]
Suppose this real map is not onto. Then one SINGLE \(\beta\)
annihilates (5.2) for every such \(h\). The off-diagonal product is
smooth. The fundamental lemma for real test functions gives
\[
\operatorname{Im}\{e^{-i\beta}q(z)K(y_0,z)\}=0,
\qquad z\in\Sigma\setminus\{y_0\}.
\tag{5.3}
\]
We use (5.3) only as a consequence of a defect on this subspace.
It is not claimed equivalent to the full distribution identity (5.1).
In particular \(q(y_0)=0\) is not used to cancel derivatives of delta
distributions, and no hypersingular integral across the target is
asserted to be an ordinary integral.

## 6. Finite Taylor order and the antipodal contradiction

Shrink the graph chart so its image is contained in \(\Sigma\).
Write in this chart
\[
e^{-i\beta}q(\kappa(z))=a(z)+ib(z),
\]
with \(a,b\) real smooth. Let \(m\) be the least total degree of a
nonzero Taylor coefficient of the complex function on the left.
By native `2c98210dc59fde04`, part1, \(m\) is finite; here \(m\ge1\)
because the prescribed target is a zero. Thus
\(a,b=O(|z|^m)\), with direction-uniform bounds.

Equations (5.3), (4.13), and (4.14) give on the punctured chart
\[
A(z)b(z)+B(z)a(z)=0,
\qquad
b(z)=-\frac{B(z)}{A(z)}a(z).
\tag{6.1}
\]
Since \(A(z)\ge c|z|^{-3}\), and \(B\) is bounded,
\[
b(z)=O(|z|^{m+3}).
\tag{6.2}
\]
No division by \(a\), \(b\), or \(q\) has occurred. Thus zeros of
their leading polynomials in some directions are harmless.

A smooth function satisfying (6.2) has all Taylor polynomials of
degrees below \(m+3\) equal to zero. To check this, if its first
nonzero such homogeneous polynomial had degree \(j<m+3\), choose
a unit direction where that polynomial is nonzero. The limit of
\(r^{-j}b(r\theta)\) would be nonzero, contradicting (6.2).
Consequently the first degree-\(m\) term of \(a\), denoted \(a_m\),
is nonzero, and Taylor's theorem gives
\[
a(r\theta)=r^m a_m(\theta)+O(r^{m+1}),\qquad
b(r\theta)=r^{m+3}b_{m+3}(\theta)+O(r^{m+4}),
\tag{6.3}
\]
uniformly for \(\theta\in\mathbb S^1\). The polynomial
\(b_{m+3}\) is allowed to be zero; no prior assertion about its
nonvanishing is needed.

Multiply (6.1) by \(r^{-m}\), substitute (6.3), and let
\(r\downarrow0\). The \(O(r^{-2})\) kernel term times
\(O(r^{m+3})\), after this scaling, is \(O(r)\). The variation of
\(B\) and the Taylor remainders also give \(O(r)\). We therefore obtain
for EVERY unit direction
\[
\frac1{2\pi}b_{m+3}(\theta)+B(y_0,y_0)a_m(\theta)=0.
\tag{6.4}
\]
The homogeneous polynomials obey
\[
a_m(-\theta)=(-1)^m a_m(\theta),\qquad
b_{m+3}(-\theta)=(-1)^{m+3}b_{m+3}(\theta).
\]
Apply (6.4) at \(-\theta\), multiply by \((-1)^m\), and add the
result to (6.4) at \(\theta\). Since the degrees differ by three,
the \(b_{m+3}\) terms cancel and give
\[
2B(y_0,y_0)a_m(\theta)=0\quad\hbox{for every }\theta\in\mathbb S^1.
\]
Strict positivity from (3.4) forces \(a_m\) to vanish on the unit
circle and hence identically by homogeneity. This contradicts its
definition. Thus the map in (S3) is onto.

Only finitely many Taylor derivatives were used. The argument does
not require convergence of a Taylor series, analyticity of the wall,
a nonvanishing amplitude on the punctured chart, or a smooth choice
of the phase of \(q\).

## 7. Two genuine supported directions and the exact conclusion

The contradiction proves that the set of complex numbers
\(\{K(y_0,z)q(z):z\in\Sigma\setminus\{y_0\}\}\) spans
\(\mathbb C\) over \(\mathbb R\). Hence two points \(z_1,z_2\)
in that set have nonzero real determinant. Choose small disjoint
coordinate neighborhoods around them, compactly contained in the
punctured neighborhood, and nonnegative smooth real bumps \(h_j\)
of integral one supported there. As the neighborhoods shrink,
(5.2) approaches \(-K(y_0,z_j)q(z_j)\). By continuity of the
determinant, fixed sufficiently small choices give two independent
values. This constructs actual real velocities; their directions
are not complex boundary controls.

The compact union of their supports has positive distance from
\(y_0\). The extension used in Section1 can therefore be supported
away from a spatial neighborhood of \(y_0\), while remaining near
the original complete wall. Each resulting small ambient
deformation is legal and retains the same physical \(p\).
The associated derivative fields are full outgoing fields and
need not have compact support or preserve any far-field datum.

This proves the entire stated candidate proposition. It does not
provide the separate compactness and parameter-regularity hypotheses
for a genericity theorem, and it does not turn a matching pair into
another matching pair. In particular it does not prove an exclusion
of exposed X or strict N. No assumption of connected material or
connected boundary was used to gain a source-impossibility claim;
the argument concerns point evaluation and remains compatible with
the historical multiple-component matching constructions. Complete
original material and radiation are present in \(\Lambda_D\),
\(Q\), and (3.2).

The parity step is specific to the odd exponent three of the
three-dimensional boundary DtN kernel. The exponent two for a
one-dimensional wall would give equal antipodal parities and no
such contradiction. No result in dimension two is inferred.

Author status: all four proposed interfaces have been supplied in
this proof. Correctness still awaits the project's independent
reading and an authorized whole-result native gate.

END VERBATIM N22 RANK PROOF

## II. Uniform finite-norm material regularity and the physical conormal

We now prove the additional regularity needed in the actual shape
topology. The rank statement is no longer a hypothesis: Part I contains
its entire argument. The estimates in this part also give a precise
finite-order implementation of the smooth-family differentiation used
in Part I §1.

### II.1. One fixed ambient neighborhood and the unchanged physical load

Fix one legal smooth obstacle \(D\), put \(\Gamma=\partial D\), and
write \(\nu\) for its material-outward normal. Choose an outer ball
\(B_R\) containing \(\overline D\) and a compact set \(K\Subset B_R\)
containing a neighborhood of \(\overline D\) and a tubular neighborhood
of the complete wall. Enlarge \(R\)
if a specified finite family has a larger compact support. Throughout
this part all displacements vanish outside \(K\), so an entire
neighborhood of the outer sphere \(S_R\) is fixed.

This fixed-support formulation also covers arbitrary smooth ambient
maps close to identity on a fixed neighborhood of \(\overline D\).
Multiply their displacement by a fixed smooth cutoff equal to one
on that neighborhood and supported in \(K\). The resulting small
map agrees on \(D\) and \(\Gamma\), has the same image obstacle and
the same scalar wall pullback, and its \(C^6\) norm is bounded by
a fixed multiple of the original local \(C^6\) norm. Thus behavior
of an arbitrary ambient map far from the obstacle is irrelevant.

Let \(E^6_K\) be the real Banach space of \(C^6\) vector fields on
\(\mathbb R^3\) supported in \(K\), with the supremum norms of their
derivatives through order six. For \(b\) in a sufficiently small open
ball \(\mathcal B\subset E^6_K\), set
\[
 \Phi_b(x)=x+b(x),\quad F_b=I+Db,\quad
 J_b=\det F_b,\quad A_b=J_bF_b^{-1}F_b^{-T}.
 \tag{R1}
\]
Shrink the ball so \(\|Db\|_\infty<1/2\). For each prescribed \(x'\),
the equation \(x=x'-b(x)\) has a unique solution by the contraction
principle. Thus \(\Phi_b\) is globally bijective; its derivative is
invertible, its inverse is \(C^6\), and \(J_b>0\). The paths
\(I+s b\), \(0\le s\le1\), have the same properties. For smooth \(b\)
they are smooth ambient isotopies. They map the entire material,
boundary, and exterior to their entire images, preserving every legal
CB condition and the ambient-isotopy class.

Put \(X=B_R\setminus\overline D\) and
\(\mathcal V=\{u\in H^1(X;\mathbb C):u|_\Gamma=0\}\). The full
outer-sphere outgoing operator \(T_R\), all of its modes, and the
invertibility of the reference form are proved in Part I §0. On this
same fixed space define
\[
 \begin{split}
 \mathfrak b_b(u,v)
 &=\int_X\big(A_b\nabla u\cdot\nabla\overline v
                    -k^2J_bu\overline v\big)
       -\langle T_R\gamma_Ru,\gamma_Rv\rangle,\\
 \ell_p(v)
 &=\langle \partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle .
 \end{split}
 \tag{R2}
\]
Here the duality on the outer sphere is linear in its first displayed
argument and conjugate linear in the test trace; the volume form uses
the same convention. Let \(\mathcal B_b:\mathcal V\to\mathcal V^*\)
be the operator of this form.

The load \(\ell_p\) is exactly fixed. In particular no incident
derivative is introduced when \(b\) changes. The pulled-back total
field has zero inner trace, whereas its difference from the physical
plane satisfies the outgoing outer relation. It is therefore the
solution
\[
 u_b=\mathcal B_b^{-1}\ell_p .
 \tag{R3}
\]
For smooth \(b\), change of variables in the full physical problem,
followed by its outgoing uniqueness, identifies this function with
\(U_{\Phi_b(D)}[p]\circ\Phi_b\). For general \(b\in\mathcal B\), (R3)
defines the Banach-space extension used to establish differentiability.
No theorem about merely \(C^6\) competitors is needed.

Because the coefficients in (R1) are obtained by finite matrix
products, determinants, and inverses away from zero determinant,
they depend smoothly on \(b\) in the appropriate finite \(C^j\)
norms. In particular, after a further shrink, with one constant \(C\),
\[
 \begin{gathered}
 A_b\xi\cdot\xi\ge\lambda|\xi|^2,\qquad
 \|A_b\|_{W^{3,\infty}(X)}+\|J_b\|_{W^{3,\infty}(X)}\le M,
                                                        \tag{R4}\\
 \|A_b-A_c\|_{W^{3,\infty}}+\|J_b-J_c\|_{W^{3,\infty}}
                  \le C\|b-c\|_{C^6},                  \tag{R5}\\
 \|A'_b[\eta]\|_{W^{3,\infty}}+\|J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6},                 \tag{R6}\\
 \|A_{b+\eta}-A_b-A'_b[\eta]\|_{W^{3,\infty}}
  +\|J_{b+\eta}-J_b-J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6}^2.               \tag{R7}
 \end{gathered}
\]
The derivative maps in (R6) are locally Lipschitz in \(b\), in
operator norm \(E^6_K\to W^{3,\infty}\). All these estimates follow
by differentiating the matrix expressions through three spatial
orders and twice in the displacement. Only finitely many products
occur; the inverses of \(F_b\) are uniformly bounded. No derivative
of a displacement above order six is involved. The integer six is a
conservative choice and is not asserted optimal.

The same calculation at order zero gives
\[
 \|\mathcal B_b-\mathcal B_c\|_{\mathcal L(\mathcal V,\mathcal V^*)}
                 \le C\|b-c\|_{C^1}.
 \tag{R8}
\]
Since \(\mathcal B_0^{-1}\) exists, a Neumann series proves uniform
invertibility on \(\mathcal B\). It follows directly from the inverse
identity and (R3) that \(b\mapsto u_b\) is continuously Fréchet
differentiable in \(H^1(X)\), and, writing
\(z_b[\eta]=du_b[\eta]\),
\[
 \mathcal B_b z_b[\eta]=-\mathcal B'_b[\eta]u_b .
 \tag{R9}
\]
On the chosen ball its \(H^1\) norms satisfy
\[
 \begin{aligned}
 \|u_b\|_{H^1(X)}&\le C,\\
 \|u_b-u_c\|_{H^1(X)}&\le C\|b-c\|_{C^6},\\
 \|z_b[\eta]\|_{H^1(X)}&\le C\|\eta\|_{C^6},\\
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^1(X)}
                  &\le C\|\eta\|_{C^6}^2,\\
 \|z_b[\eta]-z_c[\eta]\|_{H^1(X)}
                  &\le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \end{aligned}
 \tag{R10}
\]
For example the fourth line is obtained by substituting the inverse
resolvent identity twice and using the quadratic coefficient remainder.
The last line follows by subtracting (R9) at \(b,c\) and applying the
uniform inverse. These are estimates for arbitrary elements of the
displacement ball, not just for one smooth curve.

### II.2. Uniform collar estimate with the coefficient norms specified

Take fixed complete wall collars
\[
 W_0\Subset_\Gamma W_1\Subset_\Gamma W_2
                      \Subset_\Gamma W_3\Subset_\Gamma X\cup\Gamma .
 \tag{R11}
\]
The notation means nested collars on the fluid side, all containing
the complete \(\Gamma\) in their boundary, with positive separation
between their artificial outer boundaries. Their closures are compact
in \(X\cup\Gamma\), away from \(S_R\). They admit one finite collection
of fixed smooth flattened boundary charts. Define the interior
differential operator
\[
 L_b w=\operatorname{div}(A_b\nabla w)+k^2J_bw .
 \tag{R12}
\]
A uniform local Dirichlet estimate, at each of the nested pairs, is
\[
 \|w\|_{H^4(W_i)}
 \le C\big(\|L_bw\|_{H^2(W_{i+1})}
                         +\|w\|_{H^1(X)}\big),
 \quad 0\le i\le2,
 \quad w|_\Gamma=0 .
 \tag{R13}
\]
It applies initially to \(H^1\) weak solutions with the displayed
local forcing; it asserts the stated higher regularity as well as
the bound. The constant depends on the fixed charts and collar
separations, \(k\), the lower ellipticity bound \(\lambda\), and the
finite bounds in (R4). It is uniform for every \(b\in\mathcal B\).

Here are the regularity details behind (R13). Flatten a boundary
chart to a half ball. The transformed leading coefficient is real
symmetric, uniformly positive, and bounded in \(W^{3,\infty}\);
the change of coordinates is fixed and smooth. With a smaller
cutoff, tangential difference quotients of the weak equation may
be tested against their negative opposite difference quotients.
These tests have zero trace on the flat face. The leading form
controls their full first gradients by ellipticity. A coefficient
commutator has the form
\[
  (\delta_\tau a^{ij})\,\partial_j w
\]
or its iterated product-rule version. Each is bounded by the
specified \(L^\infty\) coefficient derivatives times already
controlled Sobolev derivatives of \(w\). Cutoff terms are supported
in the larger chart and contribute its \(H^1\) or lower-order norm.
The Cauchy inequality absorbs the fraction of the leading gradient
norm that comes from the commutators and forcing.

At the first step this gives all second derivatives with a
tangential index. The strong equation then reads
\[
 a^{33}\partial_{33}w
 =f-\sum_{(i,j)\ne(3,3)}a^{ij}\partial_{ij}w
       -\sum_{i,j}(\partial_i a^{ij})\partial_jw-cw ,
 \tag{R14}
\]
where \(f\) is the flattened forcing and \(c\) the bounded
zeroth-order coefficient. Since \(a^{33}\ge\lambda'>0\), it gives
the missing second normal derivative in \(L^2\). For the next
step, differentiate once tangentially, keeping the differentiated
zero Dirichlet trace. The commutator forcing is in \(L^2\):
its divergence expansion contains derivatives of \(a\) through
order two and of \(w\) through order two. Apply the preceding
second-derivative estimate. Differentiate (R14) in the normal
direction to recover the remaining third normal derivative.
The terms with two normal indices and at least one tangential
index have already been controlled.

At the final step, differentiate once tangentially again and use
the third-derivative estimate. Equivalently apply the induction to
each first tangential derivative with forcing in \(H^1\).
Expanding all commutators requires at most three derivatives of
\(a\), two of \(c\), and the already obtained three derivatives of
\(w\). This controls fourth derivatives with a tangential index.
Differentiating (R14) twice normally recovers the pure fourth
normal derivative; its other fourth derivatives have a tangential
index. The forcing now needs two derivatives. Repeated slightly
smaller cutoffs eliminate the lower-order local norms in favor
of the original \(H^1\) norm and the \(H^2\) forcing norm.
Interior charts use the same quotient estimates without a
boundary face. A finite covering yields (R13).

These estimates for complex \(w\) hold for its real and imaginary
parts; the coefficients are real. The zeroth-order term does not
need a favorable sign, since it enters the induction at lower
order and the initial \(H^1\) norm is retained. Difference
quotients justify the derivatives first for weak solutions;
passing to their limits gives the claimed weak derivatives and
the same bound. Thus no smoothness or geometry-independent
resolvent has been assumed in (R13).

For a coefficient pair \(a,n\), the ordinary Leibniz rule also gives
\[
 \|\operatorname{div}(a\nabla w)+k^2 n w\|_{H^2(W)}
 \le C\big(\|a\|_{W^{3,\infty}(W)}
             +\|n\|_{W^{2,\infty}(W)}\big)\|w\|_{H^4(W)} .
 \tag{R15}
\]
Indeed an \(H^2\) derivative of the divergence differentiates the
product at most three times, using at most four derivatives of \(w\).
This is the estimate for each of the difference sources below.

This local argument is the fixed-chart shift mechanism used in
Part I §0 and historical C054 Appendix F. It is also consistent
with the primary nonlimiting material-field result of P.
Escapil-Inchauspé and C. Jerez-Hanckes, *Shape differentiability of
Helmholtz scattering problems via explicit shape calculus*,
arXiv:2011.10344v1 (2020), Theorem 3, first line of (7),
with §5.1 and §6.1. Its precise specialization is: for the
sound-soft branch \(\beta=0\), a \(C^{3,1}\) wall, incident traces
of regularity index \(q_{\rm src}=3\), and displacements in a small
\(W^{4,\infty}\) neighborhood, the pulled-back material solution
depends continuously Fréchet differentiably into local \(H^4\);
its derivative is bounded by the displacement norm. The indices
are \(r_{\rm src}=q_{\rm src}=k_{\rm src}=3\), where the last
symbol is a regularity index and is not the physical wavenumber.
The paper's \(D^c\) is our complete exterior; its \(U\) is the
total field and only \(U-U_{\rm inc}\) is outgoing. Its \(H^s\)
notation includes exterior local or weighted spaces. We use only
the fixed bounded collar interpretation. Our wall and fixed
entire plane satisfy the indicated assumptions. We have proved
the required finite-norm statement by (R2)–(R15) and the
remainders below, rather than depending on that paper's separate
Cauchy-data notation or an unproved passage from directional to
Fréchet differentiability.

### II.3. H4 differences, Fréchet remainder, and derivative continuity

The equation \(L_bu_b=0\), (R10), and (R13) on \(W_2\subset W_3\)
give
\[
 \sup_{b\in\mathcal B}\|u_b\|_{H^4(W_2)}<\infty .
 \tag{R16}
\]
For \(w=u_b-u_c\), the exact local equation is
\[
 L_bw=-(L_b-L_c)u_c,\qquad w|_\Gamma=0 .
 \tag{R17}
\]
Combining (R5), (R10), (R13), (R15), and (R16), now on
\(W_1\subset W_2\), gives
\[
 \|u_b-u_c\|_{H^4(W_1)}\le C\|b-c\|_{C^6}.
 \tag{R18}
\]
There is no unknown high-order norm on the right: (R16) supplies
the norm of \(u_c\) in the larger collar uniformly.

The \(H^1\) derivative in (R9) has homogeneous inner trace and obeys
\[
 L_bz_b[\eta]=-L'_b[\eta]u_b,\qquad
 L'_b[\eta]w
  =\operatorname{div}(A'_b[\eta]\nabla w)+k^2J'_b[\eta]w .
 \tag{R19}
\]
The same estimate proves
\[
 \|z_b[\eta]\|_{H^4(W_1)}\le C\|\eta\|_{C^6}.
 \tag{R20}
\]
To verify a genuine Fréchet expansion in the strong space, put
\[
 r=u_{b+\eta}-u_b-z_b[\eta],\quad
 \Delta L=L_{b+\eta}-L_b,\quad
 R_L=\Delta L-L'_b[\eta].
\]
The exact remainder equation, including both coefficient and
solution remainders, is
\[
 L_br=-\Delta L\,(u_{b+\eta}-u_b)-R_Lu_b,\qquad
 r|_\Gamma=0 .
 \tag{R21}
\]
The first source is \(O(\|\eta\|_{C^6}^2)\) in \(H^2(W_1)\)
by (R5), (R15), and (R18). The second has this same bound by
(R7), (R15), and (R16). Its global \(H^1\) norm is already
quadratic by (R10). Applying (R13) on \(W_0\subset W_1\) yields
\[
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^4(W_0)}
                         \le C\|\eta\|_{C^6}^2 .
 \tag{R22}
\]

For completeness, the derivative is continuous in the required
operator norm as well. Subtracting (R19) at \(b,c\), with the
same direction \(\eta\), gives
\[
 \begin{split}
 L_b\big(z_b[\eta]-z_c[\eta]\big)
 ={}&-(L_b-L_c)z_c[\eta]\\
    &-(L'_b[\eta]-L'_c[\eta])u_c
      -L'_b[\eta](u_b-u_c).
 \end{split}
 \tag{R23}
\]
Use (R20) for the first source, the Lipschitz derivative bound
following (R7) for the second, and (R18) for the third. Each is
bounded in \(H^2(W_1)\) by
\(C\|b-c\|_{C^6}\|\eta\|_{C^6}\). Together with the last line of
(R10), (R13) gives
\[
 \|z_b[\eta]-z_c[\eta]\|_{H^4(W_0)}
              \le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \tag{R24}
\]
Equations (R18), (R20), (R22), and (R24) prove that
\[
 \mathcal B\longrightarrow H^4(W_0),\qquad b\longmapsto u_b,
 \quad\text{is continuously Fréchet differentiable}.
 \tag{R25}
\]
The \(H^4\) assertion here is not obtained by differentiating a
norm whose finiteness was assumed: (R16) and (R20) establish that
finiteness from the weak inverse first. Only one fixed complete
wall is covered; there is no compactness assumption on a class of
obstacles.

If higher smooth seminorms along a specified smooth family are
needed for Part I §1, the identical argument uses the Dirichlet
\(H^s\) estimate with forcing in \(H^{s-2}\), coefficient bounds
through \(s-1\), and a sufficiently high finite displacement norm.
For each fixed integer \(s\), a smooth finite family has those
uniform bounds locally. Repeating (R17)–(R24) at that fixed \(s\)
gives the corresponding differentiability. No single estimate
uniform in \(s\) is required or asserted.

### II.4. Correct physical normal factor and joint parameter regularity

The material-outward unit normal of \(\Phi_b(D)\) satisfies
\[
 \nu_{\Phi_b(D)}(\Phi_b(y))
       =\frac{F_b(y)^{-T}\nu(y)}{a_b(y)},\qquad
 a_b(y)=|F_b(y)^{-T}\nu(y)|>0 .
 \tag{R26}
\]
Since \(u_b|_\Gamma=0\), its tangential gradient on the reference
wall is zero, so \(\nabla u_b=(\partial_\nu u_b)\nu\) there.
The gradient transform and (R26) therefore give the exact identity
\[
 \begin{split}
 q_{\Phi_b(D)}(\Phi_b(y))
 &=\frac{F_b^{-T}\nu\cdot F_b^{-T}\nabla u_b}{a_b}\\
 &=a_b\,\partial_\nu u_b .
 \end{split}
 \tag{R27}
\]
This is a scalar material pullback. There is no surface-area
Jacobian or normalization by a phase.

On the fixed smooth wall, the trace theorem and the
two-dimensional Sobolev embedding give
\[
 H^4(W_0)\ \xrightarrow{\ \partial_\nu|_\Gamma\ }\ 
 H^{5/2}(\Gamma)
 \ \hookrightarrow\ C^{1,\alpha}(\Gamma),
               \qquad 0<\alpha<\tfrac12 .
 \tag{R28}
\]
One may obtain the first map by flattening to a half space:
the \(H^3\) trace of a first derivative is \(H^{5/2}\); a
partition of unity gives the global trace. In two tangential
dimensions the Fourier Sobolev inequality gives
\(H^{5/2}\hookrightarrow C^{1,\alpha}\) for every
\(\alpha<5/2-1-2/2=1/2\). The smooth fixed normal is a
bounded multiplier.

The map \(b\mapsto a_b\) is continuously Fréchet differentiable
into \(C^5(\Gamma)\), by (R26), the \(C^6\) matrix bounds, and
the lower bound on \(a_b\). Multiplication by \(C^5\) functions
is bounded on \(H^{5/2}(\Gamma)\): in local charts the integer
derivatives through order two use Leibniz, and the remaining
half derivative is controlled by the difference-quotient
seminorm and the bounded third derivatives of the multiplier.
This also gives continuous dependence of that multiplier
operator on its \(C^5\) argument.

Consequently (R25)–(R28) prove
\[
 \mathcal Q_D:\mathcal B\longrightarrow C^1(\Gamma;\mathbb R^2),
 \qquad
 \mathcal Q_D(b)=q_{\Phi_b(D)}\circ\Phi_b,
 \quad\text{is }C^1 .
 \tag{R29}
\]
For nonsmooth elements of \(\mathcal B\), the right side means
the extension \(a_b\partial_\nu u_b\); it agrees with the actual
physical quantity on every smooth displacement. This proves
continuity for arbitrary smooth ambient maps small in \(C^6\),
which is the needed topology assertion.

In particular, for any finite smooth fields \(V_1,\ldots,V_N\)
supported in \(K\), take \(b_t=\sum_jt_jV_j\) with \(t\) in a
small open ball in \(\mathbb R^N\). Then
\[
 Q(t,y)=\mathcal Q_D(b_t)(y)
 \tag{R30}
\]
is jointly \(C^1\) in \(t,y\). In local wall coordinates its
parameter derivatives are evaluation of the \(C^1\)-valued
derivatives in (R29); its spatial derivatives are the
continuous first derivatives of \(\mathcal Q_D(b_t)\).
Their joint continuity follows from the \(C^1\) norm, on the
compact reference wall. This is stronger than the existence
of separate directional derivatives.

### II.5. The usual smooth shape charts are covered

For a smooth real normal graph \(f\) on \(\Gamma\), use one fixed
two-sided tubular neighborhood and set
\[
 b_f(y+r\nu(y))=\chi(r)f(y)\nu(y),
 \tag{R31}
\]
where \(\chi\) is smooth, equals one near zero, and vanishes
strictly before the collar edges. Extend it by zero. This is a
bounded linear map \(C^6(\Gamma)\to E^6_K\), with bound depending
only on the reference collar. For sufficiently small \(C^6\)
norm it realizes the prescribed boundary graph by an ambient
isotopy. Thus (R29) applies to a full shape neighborhood in the
normal-graph chart, not just to finitely many directions.

These charts describe the topology specified in S.md. To see
the role of reparameterization, compose a sufficiently close
embedding with the nearest-point projection onto \(\Gamma\).
This is a \(C^6\)-close diffeomorphism of \(\Gamma\); after its
inverse reparameterization the embedding is exactly a normal
graph. The projection, composition, and inverse are continuous
in \(C^6\) near the fixed identity (the inverse derivative
formulas and compactness control every derivative through six).
The analogous assertion holds at any finite order and hence in
the smooth topology. Tangential reparameterization changes
the differential of a scalar map by composition with an
invertible tangent map, so it does not change transversality.
This proves that the continuity above descends to the actual
shape space.

## III. A finite original-wall family and transversality on the whole wall

### III.1. Compactness selects a single finite family

Fix \(D\in\mathscr C\). Its zero set \(Z=q_D^{-1}(0)\) is compact
because \(q_D\) is continuous on the compact complete wall.
If \(Z\) is empty, \(D\in\mathscr T\) already, and
\(\min_\Gamma|q_D|>0\). Part II also gives a neighborhood of
zero-free shapes. For density at this \(D\) no perturbation is
needed. Suppose from now on that \(Z\ne\varnothing\).

For each \(y\in Z\), the internal rank proposition, Part I
(S1)–(S3) and §§5–7, gives two real smooth normal velocities
\(h_{y,1},h_{y,2}\), supported away from \(y\) on the original
wall, whose actual scalar derivatives at \(y\) are independent.
Their ambient extensions can all be made using the same collar
and the same cutoff as in (R31). The extensions are real,
smooth, compactly supported in one fixed \(K\), and their traces
are \(h_{y,j}\nu\).

For each chosen pair, Part II gives continuity in the wall
position of its two derivative columns at parameter zero.
At its center \(y\) the determinant is nonzero. Choose a
relatively open smaller wall neighborhood \(O_y\) with compact
closure on which the absolute value of this determinant is
bounded below by some \(\delta_y>0\). The neighborhood can be
chosen inside a coordinate chart and inside the open region
where that determinant is nonzero.

Compactness of \(Z\) gives finitely many such neighborhoods
\(O_1,\ldots,O_J\) covering \(Z\). Retain their finitely many
pairs of fields and list them as \(V_1,\ldots,V_N\), with
\(N=2J\). Repeated or linearly dependent fields between
different pairs cause no problem; each specified pair still
has its stated determinant. Define
\[
 b_t=\sum_{j=1}^N t_jV_j,\quad \Phi_t=I+b_t,\quad
 D_t=\Phi_t(D),\quad
 Q(t,y)=q_{D_t}(\Phi_t(y)).
 \tag{T1}
\]
For all \(t\) in a sufficiently small open parameter ball
\(P\subset\mathbb R^N\), these are legal obstacles in the same
ambient-isotopy class, with the same physical incident field.
The family is jointly \(C^1\) by (R30).

At \(t=0\), the column of \(D_tQ(0,y)\) belonging to \(V_j\)
is the actual first variation in that direction. For a
normal wall velocity \(h_j\nu\), Part I §1 identifies it as
\[
 -\Lambda_D(h_jq_D)(y)-H(y)h_j(y)q_D(y).
 \tag{T2}
\]
In particular it is \(-\Lambda_D(h_jq_D)(y)\) at a zero.
The two columns selected for \(O_i\) are independent at all
points of \(\overline{O_i}\) by their construction. This is
parameter rank; it is not asserted to be the spatial rank
of the original \(q_D\).

There are only finitely many compact sets \(\overline{O_i}\).
Continuity of the parameter derivatives in (T1) permits one
shrink of the parameter ball such that, for all \(t\in P\),
the determinant of the pair belonging to \(O_i\) has absolute
value at least \(\delta_i/2\) everywhere on
\(\overline{O_i}\), for every \(i\). Put \(O=\bigcup_iO_i\).
If \(\Gamma\setminus O\) is nonempty, it is compact and disjoint
from \(Z\), so
\[
 \mu=\min_{\Gamma\setminus O}|Q(0,y)|>0.
\]
Joint continuity on the compact wall, or (R29), allows one
further common shrink so
\(\sup_\Gamma|Q(t,\cdot)-Q(0,\cdot)|<\mu/2\) for every
\(t\in P\). If the complement is empty there is no such
condition to check. It follows that throughout this one
parameter ball
\[
 Q(t,y)=0\quad\Longrightarrow\quad
 y\in O,\qquad
 D_tQ(t,y):\mathbb R^N\to\mathbb R^2\text{ is onto}.
 \tag{T3}
\]
Thus every zero at every sufficiently small parameter is
covered. Pointwise rank only at \(t=0\) would not have
established (T3).

### III.2. Equal-dimensional projection and the exact Sard step

The map \(Q:P\times\Gamma\to\mathbb R^2\) is \(C^1\) and
transverse to zero by (T3). Its zero set
\[
 \mathcal W=\{(t,y)\in P\times\Gamma:Q(t,y)=0\}
 \tag{T4}
\]
is a \(C^1\) submanifold without boundary, by the local
implicit-function theorem. Its dimension is
\[
 \dim\mathcal W=N+\dim\Gamma-2=N.
 \tag{T5}
\]
The parameter ball is open and the wall has no boundary,
so no boundary variant of that theorem is being used.
Let \(\pi:\mathcal W\to P\) be projection onto \(t\).
At a point of \(\mathcal W\),
\[
 T_{(t,y)}\mathcal W
  =\{(a,v):D_tQ(t,y)a+D_yQ(t,y)v=0\}.
 \tag{T6}
\]
The derivative of \(\pi\) is onto if and only if for every
\(a\) there is a \(v\) solving (T6). Since \(D_tQ(t,y)\) is
onto \(\mathbb R^2\), this is equivalent to \(D_yQ(t,y)\)
being onto \(\mathbb R^2\). It follows, including empty
fibers, that
\[
 t\text{ is a regular value of }\pi
 \quad\Longleftrightarrow\quad Q(t,\cdot)\pitchfork0.
 \tag{T7}
\]

The precise finite-dimensional source is Morris W. Hirsch,
*Differential Topology*, GTM 33, Springer, 1976, Chapter 3,
§1 Theorem 1.3, p.69, and the projection proof of §2
Theorem 2.7, pp.79–80. The Morse–Sard assertion used is:
if a \(C^r\) map is between second-countable manifolds of
dimensions \(a,b\) and \(r>\max(0,a-b)\), the image of its
critical points has measure zero in target charts, so its
regular values are dense. Here \(a=b=N\), hence \(r=1\)
suffices, irrespective of the number of selected fields.

For clarity the needed equal-dimensional \(C^1\) case can
also be verified directly. Let \(f\) be \(C^1\) on an open
subset of \(\mathbb R^N\), and work on a compact cube with
a slightly larger compact cube still in that open set.
Let \(M\) bound \(\|Df\|\) there, and let \(\omega(\rho)\)
be a modulus of continuity of \(Df\), tending to zero
as \(\rho\downarrow0\). Partition the smaller cube into
cubes of side \(\delta\). In each cube meeting the critical
set select a critical point \(x\). For \(z\) in that cube,
the fundamental theorem along the segment from \(x\) to
\(z\) gives
\[
 f(z)=f(x)+Df(x)(z-x)+e(z),\qquad
 |e(z)|\le\sqrt N\,\delta\,\omega(\sqrt N\,\delta).
 \tag{T8}
\]
The linear image lies in a subspace of dimension at most
\(N-1\), within a ball of radius \(\sqrt N M\delta\).
Its error neighborhood is contained in a rotated rectangular
box whose \(N-1\) long sides are at most \(C_N(M+1)\delta\)
and whose remaining side is at most
\(C_N\omega(\sqrt N\delta)\delta\), once the modulus is at
most one. This remains true if the rank is even smaller.
The box volume is bounded by
\[
 C_N(M+1)^{N-1}\omega(\sqrt N\delta)\delta^N .
 \tag{T9}
\]
There are at most \(C\delta^{-N}\) cubes in the compact
region. Summing these outer-volume bounds and letting
\(\delta\downarrow0\) proves that the image of its critical
set has measure zero. Countably many cubes exhaust the
open set. This proof also works for \(N=1\).

The manifold \(\mathcal W\) is second countable because it
is a submanifold of \(P\times\Gamma\). Cover it by
countably many \(C^1\) charts and apply the preceding
equal-dimensional argument to \(\pi\) in each chart,
exhausting the chart domains by compact cubes.
Thus the critical values of \(\pi\) have Lebesgue measure
zero in \(P\). Every nonempty open parameter ball has
positive measure, so the regular values are dense. This
supplies the exact low-regularity argument even without
invoking a general infinite-dimensional transversality
theorem.

There is a printed dimension-sign ambiguity in Hirsch's
p.79 hypothesis (c), recorded with the actual source
excerpt in SOURCE_SCOPE.md. No general formula from that
line is silently corrected here. The explicit dimension
calculation (T5), the criterion (T7), and the
equal-dimensional proof (T8)–(T9) are the argument used.

Good parameters are also open in \(P\). If \(t_n\to t\)
are bad, choose \(y_n\in\Gamma\) with
\(Q(t_n,y_n)=0\) and \(D_yQ(t_n,y_n)\) not onto.
Compactness gives a subsequence with \(y_n\to y\).
Use a fixed wall chart around \(y\). Joint \(C^1\)
continuity implies \(Q(t,y)=0\), and the corresponding
real \(2\)-by-\(2\) determinant is the limit of zeros.
Thus \(t\) is bad. The bad set is relatively closed,
and the good set is open and dense. Only the density
is needed in the next step.

### III.3. Density in every actual smooth shape neighborhood

For every fixed nonnegative integer \(j\),
\[
 \|\Phi_t-I\|_{C^j}
 \le\sum_{\ell=1}^N|t_\ell|\|V_\ell\|_{C^j}
                       \longrightarrow0\quad(t\to0).
 \tag{T10}
\]
The wall is compact, so a basic \(C^\infty\)
neighborhood in a normal-graph chart is specified by
finitely many finite-order seminorm constraints.
The ambient family (T1) tends to \(D\) in every one
of these seminorms. Hence any prescribed smooth
shape neighborhood contains \(D_t\) for all sufficiently
small \(t\). By the density just proved, such a parameter
ball contains good \(t\), and for those
\(Q(t,\cdot)\pitchfork0\).

The map \(\Phi_t:\Gamma\to\Gamma_{D_t}\) is a diffeomorphism,
and \(Q(t,\cdot)=q_{D_t}\circ\Phi_t\); its tangent derivative
is composition with the invertible \(D\Phi_t\). Therefore
\(Q(t,\cdot)\pitchfork0\) is exactly
\(q_{D_t}\pitchfork0\). This proves density of
\(\mathscr T\) in the actual \(C^\infty\) shape topology.
The same argument using a single prescribed \(C^m\) norm
proves density in the relative \(C^m\) topology for each
finite \(m\). We only state its conjunction with openness
for \(m\ge6\).

No compactness of \(\mathscr C\), countable atlas of that
infinite-dimensional space, probability on shapes, or
Sard–Smale theorem is needed. The number \(N\), the
parameter radius, and every estimate may depend on the
one fixed obstacle \(D\).

### III.4. Openness in the full shape topology

Let \(D\in\mathscr T\). At each zero the ordinary inverse
function theorem in a wall chart makes that zero isolated,
because its \(2\)-by-\(2\) spatial differential is
invertible. The closed zero set is compact; if it were
infinite it would have an accumulation point on the wall,
which would also be a zero and contradict isolation.
Thus it is finite.

If it is empty, its positive minimum modulus persists
under a sufficiently small \(C^0\) perturbation of the
pulled-back conormal. If it is nonempty, take finitely many
coordinate neighborhoods of these zeros with smaller
closures on which the spatial determinants are bounded
away from zero. On the compact complement of their union,
\(|q_D|\) has a positive minimum. A sufficiently small
\(C^1(\Gamma;\mathbb R^2)\) perturbation preserves the
determinant lower bounds on the smaller neighborhoods and
the nonzero modulus on the complement. Every zero of the
perturbed function is therefore regular.

Part II gives precisely this \(C^1\) smallness for every
smooth ambient displacement sufficiently small in \(C^6\).
The normal-graph realization (R31) and the shape-chart
discussion show that this is a whole relative \(C^6\)
shape neighborhood of \(D\). The determinant condition is
unchanged by reparameterization. Hence \(\mathscr T\) is
open in the relative \(C^6\) topology, and consequently
also in every finer relative \(C^m\) topology, \(m\ge6\),
and in the \(C^\infty\) topology. This openness is proved
separately from the behavior of one selected finite
family.

## IV. Full original-pair consumer and the exact remaining alternatives

Let \(D\in\mathscr T\), and let \(B\) be any different legal
CB obstacle with the same complete FF4 far field at the
fixed \(k,d\). There is no shape, size, response, or
topology comparison assumed between \(B\) and \(D\).
Both have the original coefficient-one incident plane;
both retain their complete own exteriors, materials,
and walls. They therefore satisfy every original-pair
hypothesis of native fact e069ec44db95bf21.

To apply that fact, use its labels \(D_1=D,D_2=B\) and
its unbounded common-fluid component
\(E\) of \(G_D\cap G_B\). Its parts 1 and 3 say that a
distinct original pair belongs to exactly one of the
strict-N and exposed-X alternatives. In the latter,
the set called \(T\) there is a nonempty finite union
of smooth embedded circles on the actual intersection
\(\Gamma_D\cap\Gamma_B\cap\partial E\). Part 2 of that
same fact proves along every one of these circles
\[
 \nabla U_D=\nabla U_B=0,\qquad q_D=q_B=0.
 \tag{X1}
\]
These are the actual one-sided derivatives on the
original complete walls; no equality on a hidden
bounded common-fluid component is invoked.

The circle in (X1) would be contained in
\(q_D^{-1}(0)\). Part III.4 shows that this latter
set is finite. A smooth embedded circle has infinitely
many points, so this is impossible. Thus exposed X
is excluded for every such \(B\).

The exhaustive alternative remaining in the same
native fact is exactly
\[
 \overline B\Subset D\quad\hbox{or}\quad
 \overline D\Subset B.
 \tag{X2}
\]
The labels are those of the original obstacles, not
of an intersection, union, filling, or replacement.
For \(B=D\) the first alternative in S.md is immediate.
This proves the theorem as stated.

There is no implication from (X2) to equality in this
proof. Finiteness of the known wall's conormal zero
set does not exclude an additional disjoint zero wall.
If a separate theorem makes the outer wall of a
nested equal-data pair analytic, nonanalyticity of
the known \(D\) could only remove the orientation
\(\overline B\Subset D\); it would not remove
\(\overline D\Subset B\). No such extra argument is
needed or used here.

All perturbations above are actual shape changes
under the same fixed incident plane. Their complete
far fields generally change. No equal-data path was
assumed or constructed. The full original-radiation
correction remains in the rank kernel, and the
whole outer DtN remains in the regularity proof.
The conclusion is therefore compatible with the
retained historical full-source counterpressure and
does not erase any remote material or resonance.
The three-dimensional odd-exponent rank argument
has not been transferred to two dimensions.

This ends one integrated author proof. Correctness
of the new theorem has not been promoted to the
fact graph; that requires a separately authorized
whole-result verifier decision.


# Gate source-access appendix — original mathematical object unchanged

This appendix records access and preserves original source text. It adds no
mathematical premise or conclusion to S/P. The entire original P precedes it
byte for byte, including the full internal n22 statement/proof and every
historical author-status heading. Those status headings describe the frozen
author round; current TASK and the main-owned release authorize this one gate.
Independent reading is advice only; only the native verdict and actual graph
write determine acceptance. The only direct predecessors are
2c98210dc59fde04, edce6d1507222d53 and e069ec44db95bf21, at the scopes in P.

Source finding: a3ab31681c0db594, complete native evidence 107642 characters.
Original S SHA256: 43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b.
Original P SHA256: 8adae9727e98cb08cdb5b822cfc9f0d6d4c1949f797716603a761adfb9f506b6.

## Complete source access

The following are complete actual files, not replacements by summaries.
All PDF/text copies were checked against the author manifest. Full historical
C054 proof and real original review are also reproduced verbatim below.
Only the C054 mechanisms explicitly reproduced inside Part I are used; its
other historical conclusions are not additional premises of this theorem.
C137 retains methodological credit and supplies no direct predecessor here.

| Full source | SHA256 |
|---|---|
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf` | `925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt` | `59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf` | `963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt` | `fbf62f6525dae79d9dde3c397fd76af53688fb5d276196cdcc79f80a573bd7a8` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf` | `3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt` | `0f9277116f2ce9348fdb4d5c574ad8fd8a99236e8562d58919acb9903696abe9` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/C054_P_fixed.md` | `42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/C054_review_fixed.md` | `1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/N22_STATEMENT.md` | `e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/N22_PROOF.md` | `7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e` |

The complete original SOURCE_SCOPE follows verbatim, including its historical
reading and operating-status descriptions. It is retained for precise source
versions, definitions, cited scopes, and original provenance; it is not a new
claim of personal reading or a current prohibition on the released gate.
The gate author's current personal reading record is in SELF_AUDIT.md.
Fresh access: Taylor author PDF succeeded; the E–J canonical landing page
lists v1 only, while the exact-v1 landing URL returned cache miss; the large
Hirsch web fetch exceeded its size limit. All complete fixed local originals
were available and the cited passages were read. No source was inferred from
the failed public fetches. Existing exact theorem-search records are preserved
in author/RETRIEVAL_LOG.json; unrelated hits were not adopted.


BEGIN VERBATIM AUTHOR SOURCE_SCOPE

# Exact source scope and access

execution_backend: PHAROS. stage11b, continuation round14.
AUTHOR_UNVERIFIED. The deliverable is the single candidate S.md/P.md,
not an accepted theorem or a claimed solution of the main problem.

## Steering, retrieval, and the three native predecessors

TASK.md, the fixed PROBLEM.md, and the current
expert_guidance/GUIDANCE.md were read. Current copies are in SOURCES.
The assignment is explicitly author-only, includes the full n22 rank
argument internally, forbids a fragment gate and an automatic next
round, and asks for the complete generic original-wall consumer.
The current guidance's N priority, X allocation, fixed model/account,
and closed physical-construction routes are retained.

Native gm_search recalled the original-wall rank packet and searched
verification/obstacle history. Native fact_search was performed before
the new proof; the returned old control and strong-analytic facts do
not already state this generic original-wall theorem. Native gm_get
retrieved the complete 55,795-character evidence of
592ef5583cc08207, with status unverified and fact_id null. Its source
text is preserved in SOURCES/RANK_GM_EVIDENCE.md. The full public n22
S/P and the source files specifically named in TASK were then copied
from that result packet, without reading private sibling memory.

| Native fact | Actual fresh reading and use |
|---|---|
| 2c98210dc59fde04 | Complete statement retrieved and preserved. Physical hypotheses and entire part 1 read. Only finite nonzero complex tangential Taylor order of the actual \(q\) is used. No phase conclusion is transferred to \(qK\). |
| edce6d1507222d53 | Complete statement retrieved and preserved. Physical hypotheses and entire part 1 read; its original proof file L300–400 read for outgoing solvability, boundary regularity, source/Green normalization and Rellich. The skew pairing becomes \(k/(16\pi^2)\) after division by \(2i\). |
| e069ec44db95bf21 | Entire statement read freshly. The exhaustive original N/X alternatives, exposed-circle actual jets, and both original nesting orientations are consumed in Part IV. No hidden-fluid equality is asserted. |

The complete returned statements are stored under
SOURCES/NATIVE_<fact_id>_STATEMENT.md. The direct predecessor list is
exactly these three IDs. f0504 part 0 is not a high-order trace input
and is omitted. No fact from the exhausted round13 gate is needed.

## Full rank module and advice status

stage11n round22's complete statement has SHA256
e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1;
its complete proof has SHA256
7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e.
Both were read in full, and both occur byte for byte between
explicit markers in P.md. Their source copies are
SOURCES/N22_STATEMENT.md and SOURCES/N22_PROOF.md.
The complete n22 RESULT, SOURCE_SCOPE, and SELF_AUDIT were also read.
Their old status paragraphs remain source history; they do not
restrict the new theorem after the end marker.

The original mechanism is credited to sub57's singular-real-kernel,
positive-radiation-imaginary-kernel, finite-jet parity advice, with the
complete proof authored by n22. The later sub57 review is advice
only and discloses prior mechanism authorship. It supplies no
acceptance to this consumer.

The full sub56 consumer card was read, in two consecutive ranges
covering all 203 lines. Its conditional R-family/R-open/rank structure,
finite-cover guidance, and source locations are retained as advice.
Part II of P.md pays the actual finite-norm regularity independently;
Part I contains the rank proof itself. The new theorem has no
unproved rank or wall-trace hypothesis.

## C054 primary historical proof and real review

The source provenance is the fixed project mirror commit
5afeef3da02a27edf671e3b35f90083fd504ec03, historical root
research/SPRINT-10D-20260905/A01/independent_relay_001/
continuation_054/phase044/.
This round reads the frozen original bytes preserved in n22's
named public SOURCES and copied here. The Git provenance was
already bound by n22 and its review; this round does not pretend
to have rerun their Git-object extraction.

| Original object | Original blob and current SHA256 | Actual reading this round |
|---|---|---|
| native_phase_044/P.md | blob 841748361248108ca52c443463c74d85fed5f050; SHA256 42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc | L1–38, full §§1–3; L105–116, full §7; L152–193, full Appendix F. |
| verification_001/RESULT.md | blob aed535766fe81c907f0774c57ac3b67d22ddbe5e; SHA256 1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d | L1–58; L78–89; L126–139. |

The preserved review is run 20260917T234708Z_4fd6c40cb31f,
terminal PROVED. That is its historical identity, not a new Pharos
verdict. Its point-Poisson nonvanishing argument and complete
fixed inverse are reproduced within the n22 module. Its §7
already establishes actual high-order stability of an existing
strong divided-field transverse reference, with \(r\ge8\) as a
sufficient ambient index. Those positive methods retain credit.
Neither the old added-ball control nor a source-center rank is
substituted for the original-wall \(hq\) controls.

C137's complete fixed weak inverse and same-plane load remain
positive methodological history, as directed by TASK and the
consumer card. C137 was not reopened or used as an additional
direct predecessor in this round. No arbitrary-shape high-order
trace theorem or unknown-body response estimate is attributed
to it.

## Taylor: exact local smooth-layer input

Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*,
the current 112-page [author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf).
The public URL was opened successfully, downloaded into this
worker's downloads/round14_Taylor_DtN_current.pdf, and extracted
once to the adjacent .txt. The bytes match n22's fixed source:

- PDF SHA256: 925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144.
- Text SHA256: 59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72.
- Actual text reading: L291–585, Chapter 2 setup, §2.1, and
  complete §2.2, including (2.2.1)–(2.2.14), printed pp.8–13.

The local input, with its definitions, is that the boundary
single and double layers of a Laplace fundamental solution on
a smooth compact wall are order \(-1\) pseudodifferential
operators; the single layer is elliptic, with principal-symbol
magnitude \(1/(2|\xi|_g)\). A parametrix and the Green boundary
identity identify the DtN principal symbol. The exact symbol
excerpts are (2.2.4), \(S,A\in OPS^{-1}\), and (2.2.7),
\(\sigma_S=-\tfrac12|\xi|_x^{-1}\).

Taylor's kernel is for \((\Delta-V)^{-1}\), and its DtN
is an interior harmonic one. Its symbol sign, positivity,
and self-adjointness are not imported into the outgoing
Helmholtz problem. N22 §4 derives the current signs,
Helmholtz lower-order terms, left parametrix, smoothing
composition, and physical-area \(r^{-3}+O(r^{-2})\)
row estimate explicitly. No real-frequency single-layer
inverse is used. No year or arXiv ID is inferred from
the PDF upload path.

## EIJH: exact nonlimiting material-field scope

Paul Escapil-Inchauspé and Carlos Jerez-Hanckes,
*Shape differentiability of Helmholtz scattering problems
via explicit shape calculus*,
[arXiv:2011.10344v1](https://arxiv.org/abs/2011.10344v1),
submitted 20 November 2020. The current arXiv landing page
was checked this round and lists only v1. The local PDF
title page also prints an editorial submission date of
August 5, 2021; the source is identified by its actual
version and bytes, not relabeled as a later edition.

The project-local PDF and already-extracted text were used:

- PDF SHA256: 963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9.
- Text SHA256: fbf62f6525dae79d9dde3c397fd76af53688fb5d276196cdcc79f80a573bd7a8.
- Read L180–365: exterior domains, traces, local/weighted
  spaces, Problem 1, and Theorems 3–4.
- Read L365–610: actual ambient transformations, material
  versus shape derivatives, and the complete Theorem 13
  calculation including (20) and (26).
- Read L620–765: §5.1, Lemmas 15–16, Theorem 17 and its
  proof, Corollary 18 and its proof.
- Read L984–1135: §6 Banach setup, Table 2, and complete
  §6.1 continuity argument. The preceding limiting-index
  theorems are not invoked.
- The saved image of printed p.6 was directly viewed
  this round to check Theorem 3.

The exact relevant display is the material-solution row
of (7), \(\theta\mapsto U_\theta\circ T_\theta\) into
\(H^{\dot s+1}\), together with (ii)'s \(C^1\) dependence
in \(W^{k_{\rm src}+1,\infty}\). For sound-soft \(\beta=0\),
take \(r_{\rm src}=q_{\rm src}=k_{\rm src}=3\) and
\(\dot s=3\). The resulting sufficient nonlimiting index
is \(W^{4,\infty}\to H^4\).

Its \(U\) is the total field, \(D^c\) the exterior, and only
the scattered difference is outgoing. Those definitions
match the actual fixed-plane setting after localization
to a bounded wall collar. The integer \(k_{\rm src}\)
is a regularity index, not the physical wavenumber.
We use this material row as primary methodological
support and corroboration; P.md Part II proves its
needed conservative \(C^6\) implementation directly,
including the coefficient norms and remainders.
The source's separate Cauchy-data row and its potentially
ambiguous transport formulas are not used to bypass
the physical normal factor (R27).

Native search_arxiv_theorems was queried narrowly for
this specific material regularity theorem. It returned
three neighboring but unrelated results, none adopted.
This is a retrieval mismatch, not evidence that the
specified paper is absent. Direct primary access to
the exact arXiv source and existing full local text
supplied the actual reading. No broad survey followed.

## Hirsch: projection, dimensions, and the printed formula

Morris W. Hirsch, *Differential Topology*, Graduate
Texts in Mathematics 33, Springer, 1976, the
[Stanford-hosted scan](https://math.stanford.edu/~ralph/math215b/Hirsch.pdf)
already held in literature/papers.

- PDF SHA256: 3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e.
- Text SHA256: 0f9277116f2ce9348fdb4d5c574ad8fd8a99236e8562d58919acb9903696abe9.
- Actual reading: title/copyright metadata L118–173;
  Theorem 1.3 at L3238–3262, printed p.69;
  parameter setup, Theorem 2.7 and its complete proof
  at L3710–3756, printed pp.79–80.
- The saved printed-p.79 image was directly viewed in
  this round. The formula discussed next is present
  in the scan, not just an OCR artifact.

Theorem 1.3's precise smoothness threshold is
\(r>\max\{0,m-n\}\) for a map from an \(m\)-manifold
to an \(n\)-manifold. Theorem 2.7 assumes a jointly
\(C^r\) evaluation map transverse to the target
submanifold and proves the parameter conclusion
by projecting its inverse-image submanifold.
Its printed (c) has
\(r>\max\{0,\dim N+\dim A-\dim M\}\).
The proof's own dimension calculation instead gives
the usual difference \(\dim M+\dim A-\dim N\).

In the present application \(\dim M=\dim N=2\) and
\(\dim A=0\), so either printed expression is zero.
More decisively, P.md (T5) calculates
\(\dim\mathcal W=\dim P=N\), proves the projection
criterion, and includes a complete cube-cover
proof of the equal-dimensional \(C^1\) Sard case.
No ambiguous general formula or infinite-dimensional
theorem is needed. The theorem's standard provenance
is retained without claiming originality for this step.

## Preservation, publication, and operational identity

SOURCE_HASHES.sha256 binds the exact current steering,
source copies, native fact files, and primary PDFs/texts.
The old N22_SOURCE_HASHES.sha256 is preserved as an old
source record; its older steering hashes are not
represented as hashes of the current task or guidance.
Hashes identify full files, while the ranges above
identify what was actually read.

The publication consists of one native gm_add
proof_attempt with full S/P and all four explanatory
documents, followed by native gm_get and exact
evidence/claim equality checks. PUBLICATION.json
records the returned ID and actual readback.
No native fact_submit or verifier call is made.

The execution backend is PHAROS, evidenced by the
actual native fact_search/fact_get/gm_search/gm_get,
theorem-search, and publication calls. The installed
CLI's actual help was inspected; it exposes no version
option or version subcommand. An installed semantic
version was therefore not established and is not
invented from a source commit or another reader's
deployment statement.

All writing is confined to this worker's result,
downloads, and local-memory files, the authorized
native GM publication, and the required project
worker_report path. No source, fact graph, root
strategy/control file, model/account, actor, Goal,
other worker's private memory, or outward channel
was changed. No mathematical computation or
physical construction was performed.

END VERBATIM AUTHOR SOURCE_SCOPE

BEGIN VERBATIM C054 COMPLETE ORIGINAL PROOF

# Complete proof

## 1. Fixed-domain foundation, Green kernel and source maps

The complete fixed-domain outgoing proof F is appended. We use its invertible truncated variational form, all-harmonic exterior radiation operator, smooth boundary estimates, Rellich implication and interior analyticity. These statements apply at each fixed smooth domain, not uniformly over arbitrary moving geometries. A boundary lift gives the outgoing solution for any smooth Dirichlet trace: flatten a collar, extend a smooth trace, and subtract that extension in the invertible form. At Sobolev order H^(1/2), the local Fourier extension exp(-t sqrt(1+|xi|^2)) supplies the bounded H1 lift. Likewise a compactly supported source f in L2 gives an H1 solution with norm bounded by its L2 norm. For sources bounded in H^s and fixed support, the iterated flattened-chart difference quotient estimates in F give an H^(s+2) bound on a fixed smaller region up to the inner wall. These statements also hold for differences of sources. Their constants refer to one fixed domain.

Set Phi(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi=-delta_0. Define G_D(x,z)=Phi(x-z)+H_D(x,z), where H_D is the outgoing homogeneous correction with whole-boundary trace -Phi(.-z). It is smooth jointly away from boundary-source collisions and analytic in each interior variable. Smoothness in x up to an old boundary and smooth dependence on an interior z follow from the same fixed inverse and boundary estimates. Analyticity in z follows by applying that bounded inverse to the convergent analytic source-boundary series. For x,z interior the regular part is jointly analytic locally. No analytic extension through D is asserted.

Green's second identity, with small spheres around distinct poles and a large sphere at infinity, gives G_D(x,z)=G_D(z,x), without complex conjugation. Both inner-wall traces vanish. On the outer sphere the leading ik products of the two outgoing fields cancel and the remaining integrated difference tends to zero. The small-sphere fundamental coefficients give the asserted symmetry. This also proves the source representation v(x)=-integral G_D(x,z)f(z)dz for an outgoing Dirichlet solution of (Delta+k^2)v=f with interior compact smooth f: differentiate to get f and use exterior uniqueness.

Uniformly on fixed x compact sets, including every fixed boundary derivative, source expansion and the bounded correction map give

 G_D(x,R omega)=exp(ikR)/(4pi R)[U_D(x;-omega)+O(R^-1)].       (1)

Here U_D(.;alpha) is the actual solution for the unit plane of direction alpha, used only to prove a kernel identity, not supplied as extra measured data. Symmetry gives G_D^infinity(omega,x)=U_D(x;-omega)/(4pi). The same formula with partial_(nu_x) holds at a fixed boundary point. Dependence on omega is smooth and real analytic. Also U_D(R omega;d)=exp(ikR d dot omega)+O(R^-1). F supplies the complete expansions, including derivatives.

We will use the elementary zero-Cauchy-data implication at a smooth boundary patch. If a homogeneous Helmholtz field on one side has zero value and zero normal derivative on an open patch, extension by zero through that patch is a distributional homogeneous solution: both interface terms in Green's formula vanish. Interior elliptic regularity and analyticity make it an analytic solution, zero on an open side. It is identically zero locally, then on its connected original domain. Thus a nonzero total plane field cannot have both Cauchy data identically zero on any open wall patch. This argument does not require the wall to be analytic.

## 2. Nonzero Poisson kernel at every wall point

For every y in partial D, P_y(z)=partial_(nu_x)G_D(y,z) is not identically zero on G_D. We give a source proof to include possible critical zeros of the original plane's normal derivative.

Take smooth exterior Fermi coordinates (s,t), t>=0, near y. The Helmholtz operator has the form partial_t^2+b(s,t)partial_t+L_tang(s,t,partial_s)+k^2, with smooth coefficients and leading normal coefficient1. Pick a compactly supported smooth a_1(s) equal to1 near y, and a_0=0. For a fixed integer q>=4 choose a_2,...,a_(q+2) successively in the finite polynomial sum a_j(s)t^j so that the coefficients of t^0,...,t^q in its Helmholtz image vanish. The coefficient at order j contains (j+2)(j+1)a_(j+2) plus known lower terms, so this recursion is possible. All coefficients remain supported in the patch. Multiply by a cutoff in t equal to1 near0 and extend by zero elsewhere on the exterior to obtain a compact smooth w with zero whole-boundary trace and partial_nu w(y)=1. Its source f=(Delta+k^2)w is O(t^(q+1)) with the corresponding differentiated Taylor bounds near the wall.

Let f_delta cut off f for t<delta and agree with f for t>2delta, using a smooth cutoff with derivatives O(delta^-j). Then f_delta is compactly supported strictly in G_D and f_delta->f in H^q: for derivatives of order j<=q the cutoff-layer terms are O(delta^(q+1-j)) on a region of volume O(delta), and the remaining omitted derivatives also tend to zero. Let w_delta solve the outgoing zero-Dirichlet source problem for f_delta. The fixed source estimate of Section1 gives w_delta->w in H^(q+2) on a collar, hence in C1 up to its wall. If P_y were identically zero, the source representation, whose integrand is separated from the wall for each delta, would give partial_nu w_delta(y)=0. Its limit contradicts partial_nu w(y)=1. This proves the assertion.

P_y is outgoing and homogeneous in z throughout G_D. If its far field were identically zero, Rellich and unique continuation would make it identically zero, a contradiction. Thus partial_nu U_D(y;-omega) is nonzero for some omega by(1). Similarly, for every interior x, U_D(x;-omega) is nonzero for some omega: otherwise G_D(x,.) would have zero far field and vanish off its pole by Rellich and unique continuation, contradicting its nonzero fundamental singularity. Removing one point from a connected open subset of R3 leaves it connected, by small-ball detours of paths. The nonzero direction in either case can be chosen different from -d, by continuity of the coefficient in omega.

## 3. Actual real rank-two control from centers in any exterior open set

Fix any nonempty open V in G_D on which U_D(.;d) is nonzero. For an interior x outside closure V define K_x(z)=U_D(z;d)G_D(x,z). For a boundary y define K_y(z)=U_D(z;d)P_y(z). In each case the complex values K(z), z in V, span C as a REAL vector space.

If the span had dimension at most one, there would be c!=0 such that Im(cK(z))=0 on V. This is a real analytic identity in z. It extends throughout G_D minus{x} in the interior case, or G_D in the boundary case. Choose omega!=-d for which the coefficient A(omega) in Section2 is nonzero. Then(1) gives

 K(R omega)=exp(ikR(1+d dot omega)) A(omega)/(4pi R)+O(R^-2).  (2)

The positive number k(1+d dot omega) allows sequences of real R tending infinity with any two chosen limiting phases, for example ones making c A exp(ikR(1+d dot omega)) purely real nonzero and purely imaginary nonzero. Multiplying Im(cK)=0 by R on the latter sequence contradicts(2). Thus the span is two-dimensional. Dividing K_x by any positive fixed smooth defining function at x does not change the assertion. The proof uses continuation of a kernel identity in its SOURCE variable, not extra data for the original inverse problem. The actual centers remain in V; they are not sent to infinity physically.

## 4. Exact many-ball family and its full derivative

Fix any finite list of distinct centers z_1,...,z_N in a relatively compact subset of V. Balls with sufficiently small positive radii a_j have disjoint closures in G_D. The augmented exterior is connected: each path entering a ball can be replaced by a path in a small surrounding annulus, and the finitely many disjoint annuli can be chosen separated. The obstacle D_a is therefore admissible.

Use the exact background layers

 U_a(x)=U_D(x)+sum_j a_j integral_(S2) G_D(x,z_j+a_j t) mu_j(t)dS_t.           (3)

The jth new-wall equation, evaluated at z_i+a_i s, is

 S_ii(a_i)mu_i + sum_(j!=i) a_j integral G_D(z_i+a_i s,z_j+a_j t)mu_j(t)dS_t
       =-U_D(z_i+a_i s),                                                   (4)

where S_ii has kernel a_i G_D(z_i+a_i s,z_i+a_i t). Work with the entire spaces (L2(S2))^N -> (H1(S2))^N. At a=0 the diagonal kernel is 1/(4pi|s-t|). Its eigenvalue on every degree-l spherical harmonic is1/(2l+1), from the Newton expansion and addition formula, so it is an isomorphism L2->H1. The diagonal difference is O(a_i) in that operator norm; the cross terms are O(a_j). To check the norm including all modes, subtract 1/(4pi r) from exp(ik a_i r)/(4pi r), r=|s-t|. The first remainder is constant O(a_i); the rest and its first tangential s derivative are O(a_i^2). Background and off-diagonal kernels and those derivatives are smooth bounded. Cauchy-Schwarz in t bounds both the L2 output and its first tangential derivatives. This also proves smooth parameter dependence of every order: the exponential series and the smooth interior kernels may be differentiated in a on a small parameter neighborhood, with their first tangential derivatives uniformly controlled. At negative radii this is just a mathematical kernel extension via exp(ik a_i|s-t|)/(4pi|s-t|); all scattering claims use positive radii only.

Thus the block inverse exists by a norm-convergent Neumann series near0, and the solved full densities depend C-infinity on a. At0, mu_j=-U_D(z_j), since the constant harmonic eigenvalue is1. Differentiating(3) on any fixed compact set separated from the centers, up to the old wall, gives

 partial_(a_j) U_a(x)|_(a=0)=-4pi U_D(z_j)G_D(x,z_j).                     (5)

This is a complete field derivative, not a finite-mode approximation. Smooth old-boundary derivatives follow by differentiating the smooth background kernel there; every layer has exactly zero old trace. Division by old normal distance is also smooth: a function f zero at t=0 obeys f(s,t)/t=integral_0^1 partial_t f(s,lambda t)dlambda. Formula(5) therefore holds for the quotient, with G/t replaced at the boundary by P_y. The same exact layers give convergence U_a->U_D in each fixed local C^m norm away from the centers, in the divided norm up to the old wall, and in weighted outgoing norms at infinity, and F_(D_a)->F_D in every C^m angular norm. Norm constants may depend on the fixed centers and their separations. The actual old-wall normal reaction is the corresponding derivative of G_D in(3), and is not omitted.

The solved layer is outgoing, has zero total trace on EVERY old and new boundary, and is homogeneous in the actual exterior. Fixed-domain uniqueness identifies it with the original-plane physical U_(D_a). No arbitrary source strength is chosen: all mu_j solve(4).

## 5. No new complex zeros in the complete collars of the added balls

This step is needed because convergence away from the centers alone would not control new zero walls close to the balls. Fix small disjoint closed neighborhoods B_(2delta_j)(z_j) in V; decrease their radii so k delta_j<pi/4. In B_(2delta_j) write the actual field as v_j plus the free outgoing single layer of sphere j, where

 v_j(x)=U_D(x)+sum_(i!=j) a_i integral G_D(x,z_i+a_i t)mu_i(t)dS_t
                    +a_j integral H_D(x,z_j+a_j t)mu_j(t)dS_t.

It is homogeneous and analytic in the WHOLE neighborhood, has uniform C^2 bounds, and converges there to U_D as all radii tend0. In particular v_0:=v_j(z_j) stays bounded away from zero. Decompose it exactly as

 v_j(z_j+x)=v_0 j_0(k|x|)+g(x),   j_0(s)=sin(s)/s,

where g is a homogeneous Helmholtz solution, g(0)=0 and |g(x)|<=C|x| with a uniform C^2 bound. The actual sphere response separates linearly into these two incident fields, because the free small-sphere Dirichlet layer is invertible by the same L2->H1 proof. For the radial part its exact total solution is

 v_0 [j_0(kr)-j_0(ka)h_0(kr)/h_0(ka)]
       =v_0 exp(-ika) sin(k(r-a))/(kr),     a=a_j, r=|x|.                   (6)

For g, its trace g(a s) has H1(S2) norm O(a). The scaled solved free density consequently has L2 norm O(a), and on r=delta_j its outgoing layer is O(a^2/delta_j). Its total field e therefore has boundary values zero at r=a and |e|<=C delta_j at r=delta_j, for 0<a<delta_j/2. All constants are independent of sufficiently small a and of the other small radii.

An explicit real radial Helmholtz function on this annulus is

 b(r)=(delta_j/r) sin(k(r-a))/sin(k(delta_j-a)),

with values0 and1 at the inner and outer boundaries and positive values between. The Dirichlet maximum principle for Delta+k^2 holds on this annulus since k^2<lambda_1(B_(delta_j))=pi^2/delta_j^2<=lambda_1(annulus). One elementary proof of the ball inequality is to set w=r f(r,omega), use integral_0^delta |partial_r f|^2 r^2 dr=integral_0^delta |partial_r(rf)|^2 dr for functions with zero outer trace (the endpoint terms vanish), apply the interval Dirichlet Poincare inequality, and retain the nonnegative angular energy. A negative-part test then proves comparison for the Helmholtz operator. Apply it to C delta_j b plus or minus Re e and Im e. It gives |e|<=sqrt(2) C delta_j b. Since sine(s)/s is positive and uniformly bounded above and below on[0,pi/4], and a<delta_j/2,

 b(r)<=C'(1-a/r),
 |e|/(1-a/r)<=C'' delta_j,        a<r<=delta_j.                            (7)

Meanwhile the factor in(6) divided by1-a/r is exp(-ika) sin(k(r-a))/(k(r-a)), which tends uniformly to1 as delta_j tends0. Choose the fixed delta_j small enough relative to the nonzero U_D(z_j), then all radii small enough that v_0 stays close to that value. Equations(6)-(7) show the complete quotient U_a/(1-a/r) is nowhere zero on a<r<=delta_j, with a uniform positive lower bound in modulus. The quotient extends continuously and smoothly to r=a by its zero trace and elliptic smoothness. The same positive lower bound holds at that limit, so the actual boundary normal derivative is nonzero there. The constants may depend on the centers; no uniform estimate as centers collide or approach D is required.

## 6. Finite-dimensional transversality, including the old boundary

Choose R so large that |U_D|>=3/4 outside B_R; this follows from the unit plane and the outgoing O(1/r) remainder. Choose a smooth positive rho_D equal to normal distance near partial D and to1 away from a compact collar. The quotient W_D=U_D/rho_D extends smoothly to the old boundary. Its zero set in closure(G_D) intersect closure(B_R) is compact. It misses any fixed relatively compact subset of V on which U_D is nonzero. If this zero set is empty, no ball controls are necessary and the following conclusion already holds.

Otherwise fix a smaller nonempty relatively compact open V_0 in V where U_D is bounded away from zero. For each point of that compact zero set, Section3 supplies two centers in V_0 for which the two derivatives in(5), divided by rho_D and interpreted at the old wall as in Section4, are real linearly independent. Continuity preserves this property in a neighborhood of that point. A finite cover supplies a finite list of centers; they may all be taken distinct, since independence is open and deleting finitely many points from V_0 does not destroy its span. Use exactly these centers in(3)-(4).

On the complement of sufficiently small fixed neighborhoods of the centers, a joint map (x,a)->W_a(x):=U_a(x)/rho_D(x) is C-infinity up to the old boundary and for a in a neighborhood of0. Its parameter derivative has real rank two on a neighborhood of the compact old zero set when |a| is sufficiently small. Away from that neighborhood, W_a remains nonzero by compactness and uniform convergence. The artificial sphere boundaries around the centers lie in the nonzero regions controlled by Section5. Outside B_R, increasing R first if needed, the uniform weighted estimate from(3) makes U_a nonzero. Therefore every possible zero not already excluded lies where the joint parameter derivative has rank two. This applies both to the interior map and its restriction x in partial D.

We recall and prove the smooth finite-dimensional fact used here. If a C-infinity map f:X times I->R^s is a submersion along f=0, where X is a finite-dimensional smooth manifold and I an open subset of R^N, then for almost every a in I, f(.,a) is transverse to0. The implicit function theorem makes Z=f^-1(0) a smooth manifold. The projection Z->I has surjective derivative at (x,a) exactly when D_x f is onto: the tangent equation is D_x f v+D_a f b=0, and, since the combined derivative is onto, solvability for all b is equivalent to surjectivity of D_x f. Thus the assertion is Sard's theorem for that projection, applied in countably many charts.

For completeness the C-infinity Sard statement needed here has the following elementary proof. For f:R^n->R^m work locally on compact cubes and induct on n. If n<m the image has m-measure zero by a Lipschitz cube cover, with O(delta^-n) images of diameter O(delta). At a critical point where some first derivative is nonzero, change coordinates to make the first component a coordinate; slice at that coordinate. The remaining map has dimensions n-1,m-1 and is critical on the relevant slice. Induction and Fubini, using compact subpieces for measurability, give a null critical-value set there (this case is empty for m=1). It remains to treat C_1={Df=0}. Let C_j consist of points where all derivatives of orders1 through j vanish. On C_j minus C_(j+1), some derivative of order j has nonzero gradient, so its zero set is a smooth hypersurface containing C_j locally. The restriction of f to it is critical because Df=0; induction on n handles its values. These pieces are covered by countably many charts. On C_q, Taylor's theorem at a point in each cube that meets C_q bounds the image of C_q in that cube by a ball of diameter O(delta^(q+1)). Its total m-measure is bounded by O(delta^(m(q+1)-n)), tending to0 for q sufficiently large. This proves Sard, with the dimension-zero case immediate. Coordinate changes are locally Lipschitz on compact subcharts and preserve null sets. Only C-infinity maps are used, never a C1 unequal-dimension Sard assertion.

Apply the fact separately to the interior x-manifold and to the OLD boundary x-manifold, using the finite zero neighborhood just described; countable charts cover them. Intersect their two full-measure sets of parameters. This intersection meets every sufficiently small positive cube (0,epsilon)^N. Choose radii there. Then W_a is transverse to zero in the interior and on partial D. Near new balls Section5 gives no zeros of the quotient by their boundary distance. A new positive defining function rho_a can be chosen equal to rho_D near the old wall, to r-a near each new wall, and positive elsewhere, equal to1 at infinity. Multiplication by a nonvanishing smooth real factor preserves transversality at zeros. Hence U_a/rho_a has precisely the property in(B). This proves the existence assertion for arbitrarily small positive radius vectors, and not for every such vector.

## 7. Stability under actual smooth ambient changes

At the now fixed selected D_a, choose a containing sphere on whose outside the field is uniformly nonzero. All zeros of its divided field are in a compact manifold with boundary. Real rank two at those zeros, and rank two for the boundary restriction at its boundary zeros, have positive lower singular-value bounds on small compact zero neighborhoods. The field is bounded away from zero on their compact complement. These properties persist under sufficiently small C1 changes of the divided field and its boundary restriction.

We justify such changes for actual obstacles. Let T be a smooth ambient diffeomorphism close to identity in C^r, supported strictly inside that containing sphere, with r for example at least8. Pull the Helmholtz variational problem for T(D_a) back to the fixed truncated exterior X. Its coefficients are

 A_T=det(DT) (DT)^-1 (DT)^-T,       n_T=det(DT),

in the form integral_X(A_T grad v dot grad conjugate w-k^2 n_T v conjugate w) minus the SAME exterior DtN term on the containing sphere. The inner trace space is unchanged and the outer forcing partial_r p-T_k p is unchanged because T is identity there. For T sufficiently C1 close to identity, this operator differs by a small bounded map H1->(H1)' from the fixed invertible one in F. A Neumann series gives a uniformly bounded inverse and H1 convergence of the pulled-back total solution to U_a. Real uniform ellipticity is retained because DT stays close to identity. This is a fixed local real perturbation argument, not a complex global-width estimate.

The local difference equation has forcing made from (A_T-I)grad U_a and (n_T-1)U_a. Tangential difference quotients in fixed flattened inner charts, the elliptic equation for the second normal derivative, and interior cutoff estimates give convergence in H^s for any fixed s allowed by the C^r coefficient convergence. Taking r>=8 gives C2 convergence on the whole compact truncated exterior (use H^s embedding with s>7/2). This estimate can also be obtained by applying the same estimates to the difference after its H1 bound; all coefficients and finitely many derivatives are uniformly bounded. Both pulled-back total fields have zero inner trace. Their quotients by a fixed defining function consequently converge in C1 by the integral formula in Section4. On the physical new domain, rho_a composed with T^-1 is a positive defining function; replacing it by actual distance near the boundary multiplies the quotient by a nonzero smooth factor. Interior and boundary transversality are unchanged. The exterior outgoing map applied on the fixed outer sphere gives convergence of the far fields in every fixed C^m and uniform weighted convergence beyond that sphere. There the total field remains nonzero. This proves the stability assertion of(B) for all sufficiently small smooth C^r diffeomorphisms, with constants depending on the selected actual obstacle.

## 8. Dense nowhere-analytic boundaries inside that physical neighborhood

A compact smooth embedded surface admits arbitrarily small C-infinity perturbations with no open analytic patch. Here small C-infinity means arbitrarily close in any prescribed open neighborhood for the usual Frechet topology, so one may in particular impose the small C^r bound in Section7. We provide the argument to specify its scope.

Use normal graphs of sufficiently C1-small smooth scalar functions over the compact surface, a Frechet open set. Such graphs are embedded and realized by ambient diffeomorphisms supported in disjoint tubular collars, via a cutoff in normal distance. A finite collection of fixed Euclidean graph projections covers all sufficiently small graphs; take countably many closed rational disks with nonempty interior compactly inside their graph domains. An analytic surface patch has, in one such Euclidean chart and on one smaller disk, graph derivatives bounded by M L^|alpha| |alpha|! for some positive integers M,L and every multiindex alpha. This follows from its convergent local real power series on a slightly larger disk, or its local complex power series and Cauchy estimates.

For each chart,disk,M,L, the set satisfying these bounds is closed relative to that Frechet open set, by continuity of every graph derivative. It has empty interior. To see this at a member, a smooth graph perturbation supported inside the chart can be made arbitrarily small in the finitely many derivative norms defining any given open neighborhood, yet have a derivative of some larger order q exceed twice the specified M L^q q! bound at a point inside the disk. For instance take a cutoff equal to1 near that point times N^(-s-1) sin(N x_1+theta), where s bounds the finitely many controlled derivative orders and q>s+1; choose the phase so the qth derivative has maximal absolute value at the point, then N large. The old qth derivative is bounded by the prescribed bound and cannot cancel a perturbation larger than twice it. Local graph changes are realized by the normal-graph parametrization, which is a smooth continuous chart with continuous inverse for small embeddings; equivalently use a vertical ambient diffeomorphism supported within the Euclidean chart. The finite low-order smallness and embedding constraints are retained.

The Frechet space of smooth normal displacements on a compact surface is complete in the metric sum_(j>=0) 2^-j min(1,||f-g||_(C^j)), and every open subset is a Baire space. The standard nested-closed-ball proof gives Baire here: recursively choose a closed metric ball of radius<2^-j inside the preceding open ball avoiding the jth closed nowhere-dense set; completeness supplies a point in their intersection. Consequently the complement of the countable union of the preceding closed sets is dense. Every surface there has no analytic open patch, since any such patch would meet one of the disks and satisfy one of the factorial bounds. Apply this to all finitely many whole boundary components at once. The chosen perturbation lies in the physical stability neighborhood of Section7. Thus it preserves regular complex exterior zeros while making every boundary patch nowhere analytic. No analytic continuation through the old solid, nor a topology change during this final deformation, is used.

## 9. Actual two-obstacle uniqueness criterion

We prove(A), independently of genericity. Let E be an arbitrary admissible competitor with F_E=F_D. The scattered difference is outgoing with zero full far field. F gives U_E=U_D on the UNBOUNDED common exterior Omega, and nowhere else is equality assumed.

Suppose D is not contained in closure E. Pick q in D outside closure E, join q to infinity in the connected G_E, and take the last point y of this path in closure D before it leaves a large containing ball. The set of path times in closure D is nonempty compact, so this last point exists and lies on partial D, strictly exterior to E. After it the path is in Omega. In a small smooth boundary chart at y disjoint from closure E, the connected exterior half-chart meets that final path and hence lies wholly in Omega. It follows that the analytic field U_E, defined on BOTH sides of this patch, vanishes on the patch. Its normal derivative is not identically zero on any such open patch by the zero-Cauchy-data argument in Section1. At some point choose a constant phase so that the real part of U_E has nonzero gradient. The analytic implicit function theorem represents its zero set there by an analytic surface. Since the smooth wall patch is a two-dimensional submanifold contained in that regular surface, it coincides locally (or use the same graph projection and uniqueness of the implicit graph). This contradicts D having no analytic open patch. Thus D is contained in closure E.

For one-sided smooth open E, int(closure E)=E: a boundary graph has exterior points in every neighborhood of a boundary point. Since D is open, D subset closure E implies D subset E. If E differs from D, regular openness also implies E has a point outside closure D; otherwise E subset D by the same reasoning. Repeat the last-exit path argument with the roles reversed, producing an exposed patch of partial E strictly in G_D with its outside half-chart in Omega. There U_D=U_E=0 on the whole patch by boundary continuity. But the real map (Re U_D,Im U_D) has rank two at each of these zeros. Its implicit zero set is locally one-dimensional and cannot contain a smooth two-dimensional patch (its tangent space would have to lie in a one-dimensional kernel). Contradiction. Hence E=D. If E is empty the first patch argument still works; if D is empty, its far field is zero and Rellich would make a nonempty competitor's total field equal to the nowhere-zero plane in its connected exterior, contradicting its boundary trace. The empty case is therefore unique as well, although density in(C) is stated only for nonempty D.

## 10. Approximation near an arbitrary original obstacle and exact scope

Let D be any nonempty admissible obstacle and fix eta>0 and m. Some point on its boundary has nonzero normal derivative: otherwise both Cauchy data would vanish on every boundary patch, contradicting Section1 and the unit incident plane. Near such a point there is a nonempty exterior open V with compact closure in G_D, all of whose points have distance less than eta/4 from closure D and on which U_D never vanishes. Choose the centers furnished by(B) in a smaller such V. Their finite number and separations are now fixed. Take the positive radius vector supplied by Section6 small enough that every new ball is within eta/2 of closure D and that ||F_(D_a)-F_D||_(C^m)<eta/2. The latter follows from the exact layers and all-mode inverse in Section4; the radii can be chosen arbitrarily small within the full-measure parameter set. Since D is included in D_a, the Hausdorff distance of their closures is then <eta/2.

Next choose a nowhere-analytic perturbation from Section8 sufficiently small to retain Section7's regular-zero property, to move every point by less than eta/2 (with strict margins if necessary), and to change the far field in C^m by less than eta/2. Its image E is smooth, bounded, one-sided and has connected exterior because it is an ambient diffeomorphic image of D_a. It has precisely the SAME fixed coefficient-one incident plane and an outgoing scattered field by Section7's actual variational construction. All boundary traces are exactly zero. The two triangle inequalities give(C), and Section9 gives uniqueness of this E among ALL original admissible competitors.

This is a construction of nearby REFERENCES with singleton fibers, not a construction of a second member of any fiber. In particular, the balls and the final wall changes need not preserve F_D exactly. The theorem neither shows that D itself has regular zeros or a nowhere-analytic boundary, nor that an isolated hypothetical ambiguity can be deformed along with these operations. The original full target therefore remains unresolved. The full-class missing transfer is elimination or realization of the exceptional original pairs, not any omitted premise inside(A)-(C).

## 11. Dependencies, antecedents and reproduction

All carrying arguments are Sections1-10 and complete Appendix F. The elementary implicit function theorem, convergent Neumann inverse, finite-dimensional Taylor theorem, Fourier/Sobolev estimates, Green identity and Baire construction are used in their explicitly described settings. Sard's required smooth finite-dimensional version is proved in Section6. No numerical cutoff, measured extra incident direction or unprovided inverse-scattering theorem is a premise.

Contextual primary reference only: N. Honda, G. Nakamura, M. Sini, *Analytic extention and reconstruction of obstacles from few measurements for elliptic second order operators*, RICAM report2008-05, February18,2008, https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf, Sections2.1-2.2, Theorem2.2 and Corollaries2.3-2.4. The report's nonanalytic-boundary local nonextension mechanism is an antecedent. Its proof was read. Its analytic critical-set stratification and reconstruction theorem are NOT invoked: for the smooth patch in Section9 the zero-Cauchy-data extension and implicit function theorem suffice. The later paper is Math. Ann.355(2013),401-427, DOI10.1007/s00208-012-0786-0; no claim of byte identity of versions is made. There is no worldwide priority assertion.

The phase043 full-background small-ball mechanism is also an antecedent; Sections1,3-6 supply every part actually used here, including the new simultaneous controls and complete new-ball collars. F is copied byte-exact from its previously read complete text. The deterministic build materializes statement, complete proof and request. No certificate needs numerical replay because this is an analytic existence proof. Acceptance requires a fresh independent check of this entire submitted scope; no old verdict is a proof premise.


# Appendix F: complete fixed-domain carrying proof

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.



END VERBATIM C054 COMPLETE ORIGINAL PROOF

BEGIN VERBATIM C054 ACTUAL ORIGINAL REVIEW

# Independent verification result

Terminal verdict: PROVED
Run_id: 20260917T234708Z_4fd6c40cb31f
RH_MODE: AUDIT_RH
History visibility: submitted statement and complete proof, supplied agent contract, and the required verification skills. No earlier author verdict is a premise.
Mathematical helpers: gpt-6-astra with ultra reasoning, explicitly selected.

## Theorem and hypotheses

The audited theorem is exactly the submitted (A)–(C): unrestricted-competitor uniqueness of nowhere-analytic regular-zero references; actual small-ball construction of stable divided-field transversality from centers in any nonzero exterior open set; and density of such unique references in Hausdorff obstacle distance and each prescribed far-field C^m norm.

- k>0; d a real unit vector; incident plane exp(ik d·x) has coefficient exactly one.
- Admissible obstacles are bounded, open, smooth, one-sided, with connected exterior, allowing any permitted finite component count; competitors also include the empty obstacle.
- (A) The reference boundary has no nonempty relatively open real-analytic patch and the real differential of its actual total field has rank two at every exterior complex zero; competitors have no additional restrictions.
- (B) D nonempty; V any nonempty exterior open set with U_D nonzero. The centers must be fixed before a sequence of positive radii tends to zero; all fields must be actual outgoing fields satisfying every boundary condition.
- (B) Requires divided-field transversality separately on interior and boundary and openness under a finite C^r ambient topology.
- (C) Only density of unique references in Hausdorff obstacle and specified C^m far-field norms is asserted; no fixed-topology density or full-class uniqueness is asserted.

## Verdict and evidence

The complete submitted proof passes this mathematical audit. There are zero critical errors and zero gaps. The record contains 13 sequential records, including the hypothesis extraction, with 76 explicitly recorded local deductions, plus the external reference check.
The evidence is the analytic proof and the reconstructed implications below. No numerical residual, model consensus, hidden formal axiom, or old verifier verdict is used to establish the mathematical claims.
First unproved or false line within (A)–(C): none identified.

## Sequential audit

### 1. Fixed-domain foundation, Green kernel and source maps

- The fixed invertible Dirichlet variational problem plus trace lifting produces the claimed boundary/source solution maps; higher-order local estimates are deferred to the supplied Appendix F and use a fixed smooth domain.
- The Green correction solves exactly the whole-boundary trace problem. Analytic source dependence holds on neighborhoods separated from the boundary.
- Green reciprocity has no conjugation; outgoing leading flux terms cancel, and (Δ+k²)G=-δ yields the minus sign in the source representation.
- Expanding the source at Rω and applying the bounded correction gives coefficient U_D(x;−ω)/(4π), including fixed old-wall normal derivatives.
- Zero value and zero normal derivative remove both distributional interface terms; local analytic continuation then forces a nonzero plane total field to vanish, a contradiction.

### 2. Nonzero Poisson kernel at every wall point

- The normal Taylor recursion cancels source coefficients through order q while preserving zero trace and prescribed nonzero first normal jet.
- A collar cutoff of a source vanishing to order q+1 converges in H^q: its order-j layer terms scale as δ^(q+1−j), with vanishing layer volume.
- The fixed-domain source estimate implies convergence in H^(q+2), hence C^1, and contradicts identically zero Poisson kernel through the exact source representation.
- Rellich and connectedness give nonzero far-field coefficients for the Poisson kernel. For an interior Green pole, removing one point leaves the three-dimensional exterior connected, so identically zero far field contradicts the pole.
- Continuity permits choosing a nonzero coefficient at a direction ω≠−d.

### 3. Actual real rank-two control from centers in any exterior open set

- A real span of dimension at most one implies Im(cK)=0 with c≠0.
- This real-analytic identity continues through the connected source domain (punctured at the observation point when needed).
- The product expansion has leading phase exp(ikR(1+d·ω)) and O(R^−2) error, since the scattered part of U_D is O(R^−1).
- k>0 and ω≠−d make the radial phase rate positive. Choosing a sequence with a nonzero imaginary leading coefficient contradicts Im(cK)=0.
- The argument changes only a kernel's source variable and supplies real radius-control directions for the original fixed plane.

### 4. Exact many-ball family and its full derivative

- Disjoint exterior balls preserve exterior path connectedness by detours in disjoint annuli.
- The scaled trace equation is correct on every sphere, and background Green layers have exactly zero old-wall trace.
- The Newton single-layer eigenvalues 1/(2l+1) give an isomorphism L²(S²)→H¹(S²) on all degrees.
- Subtracting the singular Newton kernel leaves an O(a) constant plus a remainder with O(a²) first tangential derivative; this controls the full operator norm. Off-diagonal and regular kernels are smooth.
- The operator-valued smooth extension across zero parameters and Neumann inverse give μ_j(0)=−U_D(z_j). Differentiating the full field yields −4πU_D(z_j)G_D(x,z_j).
- Division by old distance uses the exact normal integral formula. Far-field convergence follows from smooth source-parameter kernels and their outgoing expansions.
- For positive radii, uniqueness identifies the layer solution with the exact physical field; no independent source strengths or auxiliary illumination are substituted.

### 5. No new complex zeros in the complete collars of the added balls

- The local incident field v_j includes all other Green layers and the self regular correction, is homogeneous throughout a fixed center neighborhood, and is uniformly smooth.
- Splitting v_j into v_0 j_0(kr)+g gives g(0)=0 with O(r) size; its scaled trace and solved free density are O(a).
- Direct substitution verifies the exact radial identity v_0 exp(−ika) sin(k(r−a))/(kr).
- On r=δ, the residual g response is O(δ)+O(a²/δ)=O(δ); it vanishes exactly at r=a.
- The radial barrier is positive and solves Helmholtz. kδ<π/4 implies k²<λ_1(B_δ)≤λ_1(annulus), validating real/imaginary comparison despite the positive zeroth-order coefficient.
- The comparison yields |e|/(1−a/r)≤Cδ. Choose δ using uniform bounds on an initial fixed larger neighborhood and then choose all radii small; the main quotient stays away from zero.
- Boundary smoothness extends this positive modulus bound to r=a, proving nonzero normal derivative on every new wall.

### 6. Finite-dimensional transversality, including the old boundary

- The divided-field zero set is compact because the actual total field is uniformly nonzero at infinity. A compactly contained control set V_0 can be chosen disjoint from that zero set.
- At every old zero, Section 3 and the exact derivative furnish two independent real parameter directions; openness and compactness supply finitely many distinct fixed centers.
- Uniform convergence excludes new zeros away from the old zero neighborhood, except center collars, which Section 5 separately excludes. Parameter rank two persists near every remaining possible zero.
- For f(x,a)=0, the tangent equation shows the parameter projection on the zero manifold is surjective exactly when D_x f is onto, assuming the joint derivative is onto.
- The supplied smooth Sard proof covers n<m, nonzero first derivative via slicing, derivative-vanishing strata via hypersurfaces, and the final flat stratum by Taylor cube covers.
- Applying Sard separately to the interior and old boundary gives a full-measure intersection meeting every sufficiently small positive parameter cube.
- A new boundary defining function changes the quotient only by a smooth nonvanishing factor at relevant zeros; new walls have no quotient zeros. The conclusion is a sequence of radius vectors, not all small vectors.

### 7. Stability under actual smooth ambient changes

- On a compact manifold with boundary, surjectivity at interior zeros together with tangential surjectivity at boundary zeros gives finite neighborhoods with positive singular-value bounds. Nonvanishing on the remaining compact set is open.
- For T close to identity and equal to identity near the outer sphere, change of variables gives exactly A_T=det(DT)DT^−1DT^−T and n_T=det(DT); the fixed DtN and the coefficient-one plane forcing do not change.
- The coefficient perturbation is small H¹→(H¹)' and preserves uniform ellipticity; the fixed inverse thus persists and gives H¹ convergence.
- Fixed-chart boundary estimates applied to the difference equation, and the unchanged outgoing extension across the artificial outer sphere, give C² convergence for a sufficiently large finite r; r≥8 is sufficient.
- Zero trace and the normal integral identity turn C² convergence of total fields into C¹ convergence of divided fields, including their boundary restrictions.
- Replacing a pulled-back defining function by physical distance multiplies by a positive smooth factor. Fixed outer-sphere outgoing maps control far fields and exclude zeros at infinity.

### 8. Dense nowhere-analytic boundaries inside that physical neighborhood

- A compact smooth embedded boundary admits a common small normal-graph neighborhood and finitely many fixed Euclidean projection charts covering all its sufficiently small perturbations.
- Every analytic patch contains a rational closed disk on which all Euclidean graph derivatives satisfy one integer-indexed factorial bound M L^|α| |α|!.
- For each fixed chart, disk, M, L, the derivative-bound set is relatively closed in the smooth normal-graph topology.
- At a member, a localized high-frequency vertical graph perturbation tends to zero in each of the finitely many controlled low-order norms, while an unbounded higher derivative breaks its factorial bound. Passing back to the normal-graph chart preserves the required finite-order smallness.
- Thus each bound set is nowhere dense. Completeness of the smooth-function Frechet metric and the supplied nested-ball argument give a dense complement of their countable union.
- Such perturbations can be ambiently realized in tubular collars, simultaneously on all components and inside the stability neighborhood from Section 7; no topology change is used at this stage.

### 9. Actual two-obstacle uniqueness criterion

- Rellich gives equality only on the unbounded component of the common exterior; the proof retains this precise restriction.
- If D is not contained in closure(E), a point in D∩G_E admits a path to infinity in connected G_E. Its last intersection with closure(D) exposes a smooth D patch disjoint from E with exterior half-chart in the unbounded common exterior.
- U_E is analytic on both sides of that patch and vanishes there. Its normal derivative cannot vanish on the entire patch, by the earlier zero-Cauchy-data implication and nonzero plane behavior at infinity.
- At a point with nonzero derivative, one real phase component has nonzero gradient. Its analytic implicit zero surface must locally coincide with the smooth wall graph, contradicting absence of any analytic boundary patch.
- Regular openness of smooth one-sided obstacles turns D⊂closure(E) into D⊂E. If E≠D, regular openness also gives a point of E outside closure(D).
- Reversing the last-exit construction exposes an E patch in G_D. The actual U_D vanishes there, contradicting a rank-two real differential whose zero kernel has dimension one.
- The empty competitor and the empty-reference case satisfy the same argument or directly contradict the nowhere-zero plane trace. No nesting, spectral, size or component-connectivity restriction was added to E.

### 10. Approximation near an arbitrary original obstacle and exact scope

- A nonzero normal derivative occurs somewhere on the original boundary, because identically zero normal data together with Dirichlet data would force the nonzero plane total field to vanish.
- A small exterior neighborhood of such a point contains a relatively compact nonempty V where the field is nonzero and whose points are within eta/4 of the original closure.
- Apply the fixed-center sequence from B, then choose its radii small enough simultaneously for the eta/2 Hausdorff and C^m far-field margins.
- Choose the nowhere-analytic deformation inside the physical stability neighborhood and with displacement and far-field change below the remaining strict margins.
- The deformed obstacle remains nonempty, smooth, one-sided, bounded and with connected exterior; triangle inequalities give the stated approximation and A gives its unrestricted-competitor uniqueness.
- The construction does not preserve the original far field exactly and does not prove arbitrary-obstacle or full-class uniqueness. This scope is explicitly respected.

### 11. Dependencies, antecedents and reproduction

- The proof relies on the supplied Sections 1–10 and the actual appended fixed-domain proof; no prior verdict is used as a mathematical premise.
- Honda–Nakamura–Sini is explicitly contextual: its critical-set stratification and reconstruction theorem are not imported. Its citation and local nonextension antecedent are to be checked separately through the required reference workflow.
- The phase043 and byte-identity statements are provenance assertions, not carrying mathematical dependencies, and no inaccessible earlier argument is needed for the submitted reasoning.
- No numerical computation or unreported certificate supports a theorem step; this is an analytic existence proof.

### Appendix F: complete fixed-domain carrying proof

- Smooth-chart H¹ extension and Fourier truncation establish compactness; gradient plus the positive outer harmonic trace norm controls constants and is equivalent to H¹ on the connected truncated exterior.
- The explicit outgoing Hankel sum solves the radial equation. Factoring its coefficient at j=l−m gives exactly the displayed B_l product.
- For l≥1, the product error is bounded by m(m−1)/(2l), and missing tail coefficients by m²/l. Summing against M^m/m! yields B_l=e^(−iz)+O_M(1/l), with all fixed derivatives by Cauchy estimates.
- The real-axis Wronskian prevents simultaneous zeros of j_l,y_l. Finitely many low modes and uniform high-mode B_l bounds give one complex parameter neighborhood with nonzero denominators.
- T_lambda,l=−(l+1)/R+lambda[i+B_l'/B_l] has O(1/l) correction to the Laplace diagonal. Weighted trace norms make its correction compact H^(1/2)→H^(−1/2), with tail O(l^−2).
- The form is an analytic compact perturbation of the coercive reference form. Fredholm index zero follows from finite-rank approximation.
- The exact Wronskian flux is Im T_k,l=1/(kR²|h_l(kR)|²)>0. The imaginary Green identity forces every outer trace coefficient to vanish. The outgoing extension and analytic unique continuation then give trivial kernel and invertibility.
- The right-hand side enforces the original plane's exact outgoing difference condition. A local Neumann inverse provides parameter analyticity without any global resolvent assumption.
- Fixed-domain elliptic boundary estimates give the Sobolev source and derivative controls used earlier. Multiplication by exp(kt) proves interior Helmholtz analyticity via harmonicity in one more dimension.
- Factorial decay of 1/h_l(lambda R), or fixed-sphere Green representation, gives smooth far fields with all angular derivatives. Zero far field forces all outgoing harmonic coefficients to vanish, establishing Rellich.
- The optional reference to an amplitude identity in an unappended section 5 is not used: the supplied Wronskian alternative proves the required nonvanishing.

## External reference check

The prescribed arXiv theorem search did not return the cited result. The named primary report was then found and inspected; a retrieval non-match was not treated as a false-reference finding.
Definition 2.1 allows an analytic-set defining function without regular-gradient assumptions. The submitted smooth-patch argument is proved directly and does not silently equate that definition with a regular analytic graph.
The contextual critical-set and nonextension results occur at the stated locations in the [RICAM report](https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf). Bibliographic metadata agrees with the [publisher record](https://link.springer.com/article/10.1007/s00208-012-0786-0). These sources are contextual; the report's stronger reconstruction theorem is not imported.

## Scope limitations

Acceptance establishes only the submitted (A)–(C). It does not establish uniqueness for an arbitrary given original obstacle, preserve a hypothetical equal-data pair through perturbations, or resolve full-class uniqueness. The unchanged broader open arrow is elimination or realization of exceptional equal-data pairs of original admissible obstacles.
This is an independent mathematical audit, not a Lean/formal certificate or a numerical certificate. No formalization was run and no computational mathematical claim was made.
Historical provenance assertions about phase043 and prior byte identity were not used as proof premises. Only the actual appended text was checked.
No canonical control file, branch, other workspace, device-B state, or goal status was changed.

## Reproduction

Use the statement and full proof in the runtime-provided `prompt.md` for this Run_id, keeping its written order (Sections 1–11 followed by Appendix F). Read AUDIT_RECORDS.json or the run's memory channels for the checked deductions. Reconstruct Appendix F's Hankel/DtN calculations, Sections 4–5's exact layer and collar formulas, Section 6's Sard argument, and Section 9's two exposed-patch contradictions.
Repeat the reference search with the query recorded in the tool trace, then inspect the primary report at Definition 2.1, Theorem 2.2, and Corollaries 2.3–2.4. No runtime installation, numerical replay, paid API, or auxiliary illumination is required.
`verification.json` is the schema-validated machine verdict. `STATE_DELTA.json` describes only this isolated audit. `DEPENDENCY_GRAPH.mmd` records the mathematical dependencies. `CHECKSUMS.sha256` contains SHA-256 values for immutable output files, the input `prompt.md`, and the final run-memory snapshot; its paths are relative to the verification workspace. The runtime-owned `log.md` is still being written and is deliberately excluded from the checksum snapshot.

END VERBATIM C054 ACTUAL ORIGINAL REVIEW

## intuition
The complete original-wall real-rank argument is internal. Uniform fixed-plane material regularity and compact finite-parameter selection yield conormal transversality in every original isotopy class; finite zeros then rule out every exposed circle supplied by the accepted original-pair entrance. Both strict nesting orientations remain.

exec
/bin/bash -lc 'cat ../fact_graph/facts/ac6edaca56e3ddfa.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/b0d83d237e1e7fff.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: b0d83d237e1e7fff
problem_id: cb-uniqueness-20261010t153933z
author: closuredeep
predecessors: [be009316fe50f7a8, edce6d1507222d53]
glossary_introduces: {}
external_refs: [{"key": "SAV10", "authors": ["Tatiana Savina"], "title": "On non-local reflection for elliptic equations of the second order in R^2 (the Dirichlet condition)", "arxiv": "1009.1262v1", "year": 2010, "cited_for": "Only the local reflection identity specialized in P section5 to a zero-first-order planar operator and the line t=0. Definitions2.6-2.8 and full section4 read; all global domain and convergence estimates are proved internally.", "grounding": "Matlas query for Savina non-local reflection returned irrelevant results. Exact primary arXiv record, primary PDF/text and theorem were read as fallback; submission history lists only v1. No abstract-only theorem is used.", "paper_id": "1009.1262v1", "primary_url": "https://arxiv.org/abs/1009.1262v1", "theorem_id": "Theorem 3.1"}]
---

## statement
# Actual original torus continuation by lifted reflection

execution_backend: PHAROS. Worker closuredeep, round 2 preflight, 2026-10-23.
Status: **AUTHOR_UNVERIFIED**. This is the complete round-one proposition,
retained at its entire scope for a possible main-released whole submission.
The frozen round-one bytes are preserved separately. No verifier submission
is currently authorized; final independent advice and an exact release are
required. No acceptance, original equal-data pair, or first-reuse H is claimed.

Fix k>0 and d in the unit sphere before constructing obstacles, and fix an
orthonormal frame (e1,e2,e3) with e3=d. Write x_j=x dot e_j and retain the sole
incident field p(x)=exp(ik x_3), with coefficient exactly one. For b>0 set

    C_b = {x : (sqrt(x_1^2+x_2^2)-32/k)^2+x_3^2 < b^2},
    B=C_(8/k),                 G_b=R^3\closure(C_b),
    b_*=237/(50k).

Let U_B=p+s_B be the actual sound-soft total field in G_(8/k), with s_B
outgoing and complete complex far-field normalization
s_B(r omega)=exp(ikr)F_B(omega)/(4pi r)+O(r^-2). Write
q_B=partial_nu U_B on the whole boundary of B, with nu pointing into fluid.
The original qualitative inward analytic continuation supplied by native
be009316fe50f7a8 is denoted W_old. Let b_initial=8/k-delta, with delta and
W_old exactly as in that fact; in particular 0<delta<=1/(2k).

**Proposition candidate.** There is a unique single-valued real-analytic
function W on all of G_(b_*) satisfying

    (Delta+k^2)W=0,             W=U_B on G_(8/k).

It equals W_old on its complete domain, has the same incident plane and
outgoing scattered field at infinity, and retains the actual complete
Cauchy data W=0 and partial_nu W=q_B on boundary B. No boundary density
is chosen in this construction.

Put r_*=1/(400k) and

    K_h={x : 19/4-1/400 <=
               sqrt((k sqrt(x_1^2+x_2^2)-32)^2+(k x_3)^2)
                                      <=8+1/400}.

This is a compact subset of G_(b_*). For every integer j>=0 there is a
finite constant M_j, depending only on k and this fixed original field,
such that, simultaneously for every b in [19/(4k),b_initial],

    max_(|gamma|<=j) sup_(dist(x,boundary C_b)<=r_*)
                                      |partial_x^gamma W(x)| <= M_j.    (S1)

Here gamma is a Cartesian multiindex, and no angular modes are deleted.
There is also a single positive complex neighborhood of K_h on which W
has a bounded single-valued holomorphic extension. This last statement
is qualitative in its width; it is not a priced physical correction.

The proof constructs the ordinary and both reflected kernels, rather
than inferring W from coefficient pole avoidance. Its fixed coordinates
and bounds are as follows. In dimensionless meridian coordinates

    rho=k sqrt(x_1^2+x_2^2),  Y=k x_3,  X=rho-32,
    X+iY=8 exp(alpha),       X-iY=8 exp(beta),
    alpha=t+i theta,         beta=t-i theta,
    u(rho,Y)=U_B((rho/k)e1+(Y/k)e3),
    v(rho,Y)=sqrt(rho)u(rho,Y),
    F(t,theta)=v(32+8e^t cos(theta),8e^t sin(theta)),

the available exterior germ has t>=0 and the boundary is t=0. Set

    L=log(7/4),       T=log(400/237)<L,
    c_hat(a,b)=64e^(a+b)[1/4+1/{4(64+8e^a+8e^b)^2}].

The same letter F denotes the local complexified germ in (alpha,beta).
Its transformed complex equation is F_(alpha beta)+c_hat F=0. For each
real angular center theta_c use

    D_c={a in C : |Re a|<L, |Im a-theta_c|<1/4},
    E_c=D_c x (-D_c),
    d_0=2 sqrt(L^2+1/16), M=49(1+1/1296), A=M d_0^2.

For every source P=(a_P,b_P) in E_c the ordinary Riemann kernel R_P(a,b)
and reflected kernels V_(1,P),V_(2,P) are jointly holomorphic in P and
(a,b) in E_c x E_c and satisfy

    (partial_a partial_b+c_hat)R_P=0,
    R_P(a_P,b)=R_P(a,b_P)=1;

    (partial_a partial_b+c_hat)V_(j,P)=0,
    V_(j,P)(a,-a)=R_P(a,-a),
    V_(1,P)(a,-a_P)=1,      V_(2,P)(-b_P,b)=1.             (S2)

They are unique holomorphic solutions with these data. They obey

    |R_P|<=exp(A),          |V_(j,P)|<=exp(2A),            (S3)

and, on any smaller product chart whose four variables have distance
at least eta>0 from the respective chart boundaries,

    |partial^gamma R_P|<=gamma! eta^(-|gamma|) exp(A),
    |partial^gamma V_(j,P)|<=gamma! eta^(-|gamma|) exp(2A). (S4)

In (S4), gamma is a multiindex in the four complex source and field
variables and gamma! is the product of its component factorials.
All estimates include source derivatives. Restrictions agree on overlapping
angular charts. Simultaneous translation of source and field variables by
(a,b)->(a+2pi i,b-2pi i) preserves the kernels with the chart translated.
These assertions are internal parts of this one continuation proof.

The ordinary iteration is bounded by A^n/(n!)^2. The reflected iterations
are bounded by A^n/n!, because one fixed-endpoint characteristic variable
remains ordered even though the other lower endpoint moves. No smallness
of M, potential, original field, or Cauchy data is assumed.

Only the LOCAL reflection formula of Savina, arXiv:1009.1262v1, Theorem 3.1,
is used externally. P.md restates its complete zero-first-order local
specialization and verifies its hypotheses on the line t=0. Every estimate
needed to reach t=-T is proved here; the paper's global continuation sentence
and the inaccessible Yu theorem are not premises. Auxiliary logarithmic
fundamental solutions are not asserted globally single-valued.

Scope: this pays the stated actual deep analytic-domain input only if the
whole proposition is independently accepted. It supplies no common physical
fluid corridor for another material, no deep trace phase independence or
source Gram margin, no original passive-load/real-row realization, no routes
or positive-scale physical path, no whole-wall operational class, no H,
and no exact distinct equal-FF4 pair.

Direct native predecessors at the exact scopes used: be009316fe50f7a8
(original B, actual U_B and its matched analytic collar) and
edce6d1507222d53, one-obstacle part (actual exterior uniqueness, regularity,
source identity and conormal convention). AUTHOR findings are method leads
only. The substantial new proof is wholly internal to P.md.

## proof
# Proof of the actual deep-domain candidate

execution_backend: PHAROS. Worker closuredeep, round 2 preflight.
AUTHOR_UNVERIFIED. The entire original proposition is retained. The current
assignment authorizes preflight only; this proof is not a native acceptance.
All notation and the quantified conclusion are in S.md. Internal lemmas
below form one proof; none is a separately accepted predecessor.

## 1. The original field and the exact reduced equation

Native edce6d1507222d53, one-obstacle part and its proof section 0, gives
the unique smooth actual exterior solution and interior real analyticity.
Rotating about the d-axis preserves the original B, incident plane, zero
complete Dirichlet trace, and radiation condition. The rotated solution
therefore equals U_B. This is a symmetry of the actual complete problem,
not a projection or a replacement of the field by an angular average.

In the dimensionless meridian variables rho>0, Y the axisymmetric field
u satisfies

    u_(rho rho)+rho^(-1)u_rho+u_(YY)+u=0.

With v=sqrt(rho)u, direct differentiation gives

    u_rho=rho^(-1/2)v_rho-(1/2)rho^(-3/2)v,
    u_(rho rho)+rho^(-1)u_rho
              =rho^(-1/2)v_(rho rho)+(1/4)rho^(-5/2)v.

Thus, after X=rho-32,

    v_(XX)+v_(YY)+[1+1/(4(32+X)^2)]v=0.                 (1.1)

For zeta=X+iY and eta=X-iY, rho=(64+zeta+eta)/2, so (1.1) becomes

    v_(zeta eta)+[1/4+1/{4(64+zeta+eta)^2}]v=0.

Substitute zeta=8e^alpha and eta=8e^beta only in a presently available
local complex germ. Multiplying by zeta eta gives the coefficient c_hat
in S.md. This computation asserts no continuation of the germ yet.
On the real slice the equation is

    F_(tt)+F_(theta theta)+c(t,theta)F=0,
    c(t,theta)=4c_hat(t+i theta,t-i theta).               (1.2)

There are no first-order terms. The coefficient c is real analytic and
real valued for real t,theta. Its exact value is

    c(t,theta)=64e^(2t)
                   [1+1/{4(32+8e^t cos(theta))^2}].       (1.3)

The circle of minor radius 8 is t=0. The known exterior field defines
F for 0<=t<L, and native be009316fe50f7a8, proof section 1, gives the
matching analytic germ for a small negative t uniformly around the circle.
In particular this germ vanishes at t=0. That native fact supplies no
numerical depth, and none is inferred from it.

For later complex estimates, the known real field on each compact exterior
strip 0<=t<=T_1<L has a common positive holomorphic neighborhood and finite
sup norm. One may see this without an interior continuation assumption:
away from t=0 use the actual source identity of edce6d1507222d53,

    U_B(x)=p(x)-integral_(boundary B) Phi_k(x-y)q_B(y)dS_y,

only for exterior x. On a compact set separated from the wall, choose the
square root in Phi_k(z)=exp(ik sqrt(z dot z))/(4pi sqrt(z dot z)) near its
positive real value. Its power series and every fixed derivative converge
uniformly in the boundary integration variable. This gives the exterior
holomorphic extensions. Near t=0 use the paid be009 collar. Local extensions
agree on real open overlaps and hence on smaller complex overlaps.
A finite cover of one compact angular period supplies a common width.
Translating by angular periods gives a periodic extension in a sufficiently
small neighborhood of that real strip. The same construction applies to
its first and higher fixed derivatives.

## 2. Product charts and ordinary kernel

On |Re a|,|Re b|<L one has |8e^a|,|8e^b|<14 and

    |64+8e^a+8e^b|>36,
    |c_hat(a,b)|<=64e^(2L)(1/4+1/(4*36^2))=M.           (2.1)

Every D_c is a convex rectangle; -D_c is its reflected rectangle. Its
diameter is d_0, independent of c. The diagonal b=-a lies in E_c.
Both source P and evaluation Z below range over E_c, independently.

For fixed P define on holomorphic f

    (T_P f)(a,b)=integral_(a_P)^a ds
                         integral_(b_P)^b d tau c_hat(s,tau) f(s,tau).

All integrals here and below are over straight complex segments. They
remain in the declared rectangles. Set

    R_P=sum_(n=0)^infinity (-T_P)^n 1.                   (2.2)

For any bounded f, integration along the two segments gives by induction

    |T_P^n f(a,b)| <= ||f||_infinity
         M^n |a-a_P|^n |b-b_P|^n/(n!)^2.               (2.3)

To check the induction, parameterize the outer integrals by s=a_P+
sigma(a-a_P) and tau=b_P+lambda(b-b_P), with sigma,lambda in [0,1].
The inductive powers of |s-a_P| and |tau-b_P| contribute sigma^n and
lambda^n, each with integral 1/(n+1). This proves (2.3).
In particular the series converges absolutely and uniformly on E_c x E_c,
and its norm is at most sum A^n/(n!)^2<=exp(A).

Each term is jointly holomorphic in the two source and two field variables:
parameterize every segment on [0,1] as just done; its endpoints are
holomorphic functions of those variables and its integration path remains
in the coefficient domain on every compact parameter set. Differentiation
under these bounded integrals proves holomorphy. Locally uniform convergence
then proves holomorphy of R_P and convergence of derivatives on smaller
products by the Cauchy integral formula.

Equation R_P=1-T_P R_P gives its two characteristic data and, by one
derivative in each field variable, its differential equation. Conversely,
integrating that equation twice with the two data gives this integral
equation. For uniqueness on an open chart no boundedness assumption at
its boundary is needed: choose a smaller open rectangle D' with closure
inside D_c that contains a_P, -b_P, a and -b. Use D' x (-D') for the field
variables, and its compact closure for the sup norm of the difference.
Convexity retains every ordinary and reflected segment, including every
later moving endpoint; source and evaluation points remain in the interior.
Their difference E obeys E=(-T_P)^n E; (2.3) tends to zero. Every point
admits such a rectangle, so the solutions agree everywhere.

This is precisely the zero-first-order Riemann kernel: both complex
adjoint and original operators equal partial_a partial_b+c_hat.

## 3. Reflected kernels and the moving endpoint estimate

Put a_c=-b_P and b_c=-a_P; these belong to D_c and -D_c, respectively.
Define boundary data

    h_2(P;a)=R_P(a,-a),       h_1(P;b)=R_P(-b,b).

They are jointly holomorphic and bounded by exp(A). The compatibility
values are h_2(P;a_c)=1 and h_1(P;b_c)=1, by the ordinary kernel's
characteristic data.

For the second reflected kernel use

    (T_2,P f)(a,b)=integral_(-a)^b d tau
                           integral_(a_c)^a ds c_hat(s,tau) f(s,tau),
    V_(2,P)=sum_(n=0)^infinity (-T_2,P)^n h_2(P;.).        (3.1)

The first lower endpoint moves with a; the second remains a_c. All
endpoints stay in their rectangles: -a,b are in -D_c, and a_c,a are
in D_c. No assertion of nested intervals in the tau variable is made.
The estimate that is sufficient is instead

    |T_2,P^n f(a,b)| <= ||f||_infinity
                       (M d_0)^n |a-a_c|^n/n!.          (3.2)

For n=0 this is the definition of the sup norm. Suppose the estimate is
known for n. In the next application, the tau integration has length
|a+b|<=d_0. Along s=a_c+sigma(a-a_c), the inner value T_2,P^n f(s,tau)
is bounded by ||f|| (M d_0)^n sigma^n |a-a_c|^n/n!, uniformly in tau.
Integrating ds yields |a-a_c|/(n+1). Multiplication by M d_0 gives (3.2)
with n replaced by n+1. This proves the complete bound despite the
moving endpoint -s that occurs inside the next iterate.

Consequently (3.1) converges locally uniformly jointly in all four
variables, with |V_(2,P)|<=exp(A)exp(A)=exp(2A). Holomorphy follows
from segment parameterization and uniform convergence exactly as in
section 2, with no fixed-source restriction in the parameterization.

The resulting equation is

    V_(2,P)(a,b)=h_2(P;a)-T_2,P V_(2,P)(a,b).             (3.3)

At b=-a it gives the diagonal trace. At a=a_c the integral vanishes and
h_2(P;a_c)=1, giving the whole reflected characteristic datum. Differentiating
first with respect to b gives

    partial_b V_(2,P)(a,b)
             =-integral_(a_c)^a c_hat(s,b)V_(2,P)(s,b)ds.

Differentiating this identity with respect to a gives the PDE, with no
unaccounted derivative of a moving endpoint. Conversely, the PDE and
constant datum V_(2,P)(a_c,b)=1 give this last derivative identity by
integration in a. Integrating in b from -a to b then gives (3.3).
The same compact-rectangle uniqueness argument, now with (3.2), proves
uniqueness among all holomorphic solutions of these data. Explicitly, on
D' x (-D') the difference E has zero diagonal and characteristic data,
so E=-T_2,P E. Iterating n times and applying (3.2) to the finite sup norm
on the compact closure gives E(a,b)=0 as n tends to infinity. The fixed
endpoint remains -b_P at every iteration. The argument for V_1 uses
the fixed endpoint -a_P and (3.5).

For completeness the first kernel is constructed, not inferred from
symmetry of the coefficient. Define

    (T_1,P f)(a,b)=integral_(-b)^a ds
                           integral_(b_c)^b d tau c_hat(s,tau)f(s,tau),
    V_(1,P)=sum_(n=0)^infinity (-T_1,P)^n h_1(P;.).        (3.4)

The s integration has length |a+b|<=d_0. Parameterizing the tau segment
from the fixed endpoint b_c gives, by the same one-variable integration,

    |T_1,P^n f(a,b)|<=||f|| (M d_0)^n |b-b_c|^n/n!.      (3.5)

Thus this series is jointly holomorphic with norm at most exp(2A).
It has diagonal trace h_1(P;-a)=R_P(a,-a) and characteristic value 1 on
b=b_c. Differentiating its integral equation first in a gives
partial_a V_(1,P)=-integral_(b_c)^b c_hat(a,tau)V_(1,P)(a,tau)d tau;
differentiating in b gives the PDE. Conversely these integrations recover
the integral equation, and (3.5) proves uniqueness.

On a smaller product chart with four-variable boundary distance eta,
the Cauchy formula on a polydisc of radius any eta'<eta gives the derivative
bounds in (S4) with eta' in place of eta. Letting eta' increase to eta
gives the displayed bounds. The products contain both source variables;
in particular this pays the requested holomorphic source dependence.

No density from Savina's auxiliary substitution has been left unsolved:
in the present zero-first-order case the displayed integral equation for
V itself is equivalent to her density equation, with density -c_hat V.
The integrals are the lifted version of (4.38), with the same diagonal
and characteristic data. Estimates (3.2) and (3.5) prove their convergence
on each entire bounded chart, regardless of the size of A.

## 4. Compatibility of charts and of angular periods

If two angular rectangles overlap, their intersection D is again convex
and -D is the intersection of their negatives. For P,Z in D x (-D), all
the defining segments, diagonal evaluation points and their iterates remain
in this common product. The ordinary series is therefore literally the
same on both charts. Its two diagonal traces are the same; both reflected
series are then literally the same there. This proves joint compatibility
without appealing to a loop of analytic continuation.

Let delta_deck=2pi i. The coefficient is unchanged by a->a+delta_deck,
b->b-delta_deck. Shift P and Z in this way and shift the chart center by
2pi. Every ordinary segment translates into the corresponding ordinary
segment. For V_2 the fixed endpoint transforms as
-b_P -> -b_P+delta_deck, and the moving endpoint -a transforms as
-a -> -a-delta_deck; both are exactly the required shifted endpoints.
For V_1, -a_P -> -a_P-delta_deck and -b -> -b+delta_deck give the same
statement. The diagonal and the Riemann data also translate. Term by term,
all three kernels satisfy the simultaneous deck covariance stated in S.md.

These claims concern the jointly holomorphic R,V_1,V_2 on compatible lifted
charts. They impose no independent winding identification on a logarithmic
fundamental solution. In particular no unjustified global branch of such
a fundamental solution is needed.

## 5. The local formula being used, with exact hypotheses

External reference SAV10 is Tatiana Savina, *On non-local reflection for
elliptic equations of the second order in R^2 (the Dirichlet condition)*,
arXiv:1009.1262v1 (2010), Theorem 3.1, equations (3.2)-(3.3), together
with its definitions (2.6)-(2.8) and proof section 4. The primary text
read is the project's 25-page arXiv version. Its submission history lists
only v1. The later title-page typesetting date does not define a new version.

The complete specialization used here is this LOCAL assertion. Let
f(x,y) solve f_xx+f_yy+c(x,y)f=0 in a neighborhood of a segment of x=0,
where c is real analytic, and suppose f=0 on that segment. Put z=x+iy,
w=x-iy and C(z,w)=c((z+w)/2,(z-w)/(2i))/4. Let R_P solve the complex
adjoint Goursat problem with characteristic values 1 through P=(z_P,w_P).
Let V_1,V_2 solve that same adjoint equation with diagonal trace R_P on
w=-z, and characteristic values V_1(z,-z_P)=1,
V_2(-w_P,w)=1. Then for P near the segment, with Q=(-x_P,y_P),

    f(P)=-f(Q)+(1/(2i)) integral_E^Q
          [(f V_x-V f_x)dy-(f V_y-V f_y)dx],
    V(P;z,w)=V_1(P;z,w)-V_2(P;z,w),                     (5.1)

where E is on the segment and the path is contained in a sufficiently
small valid neighborhood. Derivatives in the integral are in the FIELD
variables; P is held fixed. For complex f apply the real theorem to its
real and imaginary parts and add. The coefficient c_0 of (3.3) is exactly
1 because both first-order coefficients vanish.

In the present application x=t, y=theta. The line t=0 is nonsingular,
algebraic, and noncharacteristic; its Schwarz functions are w=-z and
z=-w, both with nonzero derivative -1. Equations (1.2)-(1.3) give exactly
the required analytic real coefficient, including the rho potential.
The native matched germ supplies a genuine solution on both sides of
the line, and its Dirichlet datum is zero. Section 2 is precisely (2.8)
with A=B=0. Section 3 constructs the exact reflected data of Theorem 3.1.
Uniqueness proved there identifies these kernels with the local kernels
in that theorem. Thus every local hypothesis of (5.1) is met.

Only (5.1) near t=0 is imported. Lemma 4.1 of the paper proves local
convergence; its section 4.3 retains logarithmic branching. The assertion
after (4.38) is not used as a global theorem or as our convergence estimate.
Yu's abstract and Melenk's ordinary representation theorem are not used
as reflection premises.

## 6. An exterior-only expression throughout the required depth

Fix an angular chart and -L<t<0, with theta in its real angular interval.
Let f denote the actual exterior F, and put

    P(t,theta)=(t+i theta,t-i theta),
    Z_r(theta)=(r+i theta,r-i theta),
    D_theta^Z=i(partial_a-partial_b),
    V=V_1-V_2.

Define a new function exclusively from the known exterior field by

    f^-(t,theta)=-f(-t,theta)
       -(1/(2i)) integral_0^(-t)
          [f(r,theta) D_theta^Z V(P(t,theta);Z_r(theta))
                -V(P(t,theta);Z_r(theta)) f_theta(r,theta)]dr.          (6.1)

This is the full formula (5.1) along the radial path (r,theta) from
E=(0,theta) to Q=(-t,theta); dy=0 and dx=dr. No integral term is dropped.
All physical input points obey 0<=r<=-t<L, so are in the known exterior
or on its paid analytic boundary germ. All source and field coordinates
are in E_c, with positive margins on every smaller strip.

To verify real analyticity of (6.1) at any point, write r=-lambda t,
0<=lambda<=1. Then the second term is

    (t/(2i)) integral_0^1
      [f(-lambda t,theta) D_theta^Z V(P;Z_(-lambda t))
                     -V(P;Z_(-lambda t))f_theta(-lambda t,theta)]
                                                               d lambda. (6.2)

The compact real path of exterior arguments has a common small holomorphic
neighborhood by section 1. A small complex polydisc in (t,theta) keeps
every path argument inside it, and keeps the four kernel arguments inside
their product chart. The integrand is holomorphic there, uniformly bounded
for lambda in [0,1]. Differentiation under this fixed real integral proves
holomorphy on that polydisc. In particular f^- is real analytic on the
entire connected real rectangle (-L,0) x I_c.

For negative t sufficiently near zero, (5.1) says f^- equals the original
matched germ. Hence the real-analytic residual

    f^-_(tt)+f^-_(theta theta)+c(t,theta)f^-

vanishes on a nonempty open subset of that connected rectangle. It vanishes
on the whole rectangle: for a real-analytic function the set of points
with zero full Taylor jet is closed by continuity and open by its convergent
power series; starting from the open zero set propagates zero through a
connected rectangle. This applies to the real and imaginary parts.
Thus (6.1) solves the required PDE at every depth -L<t<0.

This identity argument does not assume a continuation at the desired
depth. Formula (6.1) has already constructed an everywhere analytic
function there from the paid exterior data and the convergent kernels.
Only its local identification used the shallow germ.

## 7. Fixed-order bounds, an explicit common analytic margin

Set T=log(400/237), T_1=(T+L)/2 and

    nu=(1/8) min(L-T,1/8)>0.

Use the 32 centers theta_m=m pi/16, 0<=m<32, and all their translates
by 2pi. The smaller intervals |theta-theta_m|<1/8 cover the real circle:
the distance to the closest center is at most pi/32<1/8. The wider
intervals of radius 1/4 define the kernel charts. For every real pair
-T<=t<=0 and theta in one of these smaller intervals, the source and
every radial evaluation point have coordinate distances at least 8nu
from their respective chart boundaries.

By section 1 choose epsilon_e>0 and B_e<infinity such that f is
holomorphic and bounded by B_e on the complex epsilon_e neighborhood
of [0,T_1] x the angular circle, and also of the wall at t=0.
Distances in (t,theta) are coordinatewise; angles are taken in local
lifts and matched by periodicity. Shrink epsilon_e if necessary so that
this is one matched extension. On its epsilon_e/2 neighborhood,
|f_theta|<=2B_e/epsilon_e by a Cauchy circle.

Choose

    epsilon=min(nu,epsilon_e/4,(T_1-T)/4)>0,
    K_0=2exp(2A),        K_1=2K_0/nu,
    H=B_e[1+(T_1/2)(K_1+2K_0/epsilon_e)].                (7.1)

Perturb t,theta in a complex polydisc of radius epsilon around any of
the stated real points. Each of the four kernel coordinates changes by
at most 2epsilon, leaving at least 6nu of margin. For every lambda the
exterior argument (-lambda t,theta) lies in the epsilon_e/2 neighborhood
of the original compact exterior strip. Also |t|<=T+epsilon<T_1.
Thus |V|<=K_0 and |D_theta^Z V|<=K_1 by source/field Cauchy estimates,
and (6.2) gives |f^-|<=H on this polydisc. Cauchy's formula therefore gives

    |partial_t^a partial_theta^b f^-(t,theta)|
                         <=a! b! H epsilon^(-a-b)        (7.2)

for every pair of nonnegative integers a,b at every point with
-T<=t<=0. The derivative here includes the moving endpoint and all
source dependence, because it differentiates the full holomorphic
expression (6.2). The same estimates hold for both complex components.

This proves fixed-order control using only finite constants of the actual
exterior field. The constants need not be small or economically useful.
They are independent of the chosen housing radius b.

## 8. Whole-circle gluing, original Cauchy data, and the physical domain

On overlaps of real angular intervals, section 4 identifies both kernels;
the exterior data and the path in (6.1) are also identical. The values
f^- therefore agree there. Under theta->theta+2pi, the simultaneous deck
covariance of the kernels and the actual exterior periodicity leave (6.1)
unchanged. Consequently the negative strip carries one single-valued
2pi-periodic real-analytic solution. Near t=0 it agrees with the paid
germ, so it joins analytically to the original field for t>=0.

For rho>0 and s=sqrt((rho-32)^2+Y^2) in (8e^(-L),8), set

    u_new(rho,Y)=rho^(-1/2) f^-(log(s/8),arg((rho-32)+iY)).             (8.1)

The angle is taken modulo 2pi; the preceding periodicity makes (8.1)
single-valued. Here rho>=32-s>24, so its square root is unambiguous and
positive on the real meridian. Equations (1.1)-(1.2) reversed show that
u_new solves the axisymmetric Helmholtz equation. It agrees with the
original u on the common analytic collar of s=8. Set it equal to u
everywhere outside s=8, including all points near the rotation axis.
Only the new region is defined through (8.1); no singular meridian
coordinate is introduced near that axis.

Rotating this matched field around d and scaling back by k defines W
on the union of the complete known exterior, the original analytic collar
(including s=8), and the whole layer 8e^(-L)<s<8. Since
8e^(-L)=32/7<237/50, restriction gives all of G_(b_*).
The agreement in the analytic collar guarantees (Delta+k^2)W=0 across
the original wall, W=0 there, and its full normal derivative is the
original q_B. In particular, by native edce6d1507222d53, this density is
the actual partial_nu p-Lambda_B(p|boundary B). It was never a selectable
datum. The outgoing condition and complete FF4 at infinity are unchanged
because W=U_B on the entire original exterior.

The new field and W_old agree in that same collar and in G_(8/k).
Their overlap contains the connected complete old exterior G_(b_initial),
so analytic uniqueness makes them equal on it. The complement of a solid
torus with minor radius <32/k is connected; the elementary meridian-path
argument in be009's proof section 1 applies to b_* as well. Any two
continuations on G_(b_*) agreeing in G_(8/k) therefore agree everywhere,
by the analytic uniqueness argument recalled in section 6.

## 9. All housing walls and the exact limit of this result

The function

    x -> sqrt((k sqrt(x_1^2+x_2^2)-32)^2+(k x_3)^2)

equals k times the Euclidean distance to the core circle of radius 32/k
in the plane x_3=0. Distance to any fixed set is 1-Lipschitz: apply the
triangle inequality before taking the infimum. Therefore, if b is in
[19/(4k),b_initial] and dist(x,boundary C_b)<=1/(400k), then x belongs
to K_h in S.md. Its lower radial bound is 1899/400, strictly larger
than 237/50=1896/400; its upper bound is 3201/400<14. This proves compact
containment in the domain just constructed, with a positive uniform
margin from its inner edge.

The field is real analytic on a neighborhood of that entire compact set.
It consequently has bounded Cartesian derivatives of every fixed order
there. More constructively, (7.2) controls its negative-t portion, the
known exterior field controls its small positive-t portion, and the maps
rho, s, log(s/8), local angle and rho^(-1/2) have bounded derivatives of
every fixed order on a finite atlas of K_h. Their denominators are bounded
away from zero since s>=1899/400 and rho>=32-3201/400>0. The finite chain
and product rules give constants M_j as in (S1), including the physical
k factors. These constants are chosen once, before b varies.

For the claimed common holomorphic neighborhood, use polydiscs in the
same complex Cartesian coordinates associated to (e1,e2,e3), centered at
real points of K_h, on which W extends holomorphically. Take each real
box inside the real analytic domain, where its extension equals W.
Choose a finite subcover of K_h. If two polydiscs intersect, each pair of
their coordinate discs intersects. Their centers are real, so the
corresponding real open intervals intersect. Their product gives a real
open box inside the complex intersection. Both extensions equal W there;
successive one-variable identity theorems give equality on a complex open
box, and then throughout the connected intersection of the polydiscs.
Thus they define one holomorphic function on their finite open union O.
Compactness gives dist(K_h,C^3\O)>0. Choose tau>0 smaller than half this
distance. The closed complex tau-neighborhood of K_h is compact in O;
the extension is bounded there. This supplies the additional assertion
of S.md in the physical Cartesian variables, with no monodromy assumption.

The constructed part of the shell lies inside the material of B. It is an
analytic continuation of the original field, not automatically physical
fluid for a second body. This proof makes no claim that its trace on a
deeper C_b has independent real phases or a useful source Gram. It gives
no real-row/passive-load or route construction, no controlled motion of
either original wall, no target price, no input class for first reuse,
and no original distinct equal-FF4 pair. Those are subsequent mathematical
obligations, not consequences of the present domain proposition.

## intuition
The reflected Volterra operators retain one ordered characteristic variable, which supplies a factorial bound despite the other moving endpoint. Full local reflection then defines a real analytic expression using only the actual exterior field; its PDE residual vanishes by analytic identity, and the physical gluing gives the entire stated W.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ac6edaca56e3ddfa
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2a
predecessors: [affc6ad13adab66d, be009316fe50f7a8, 9c6765dbbdd8695f, edce6d1507222d53, 9777c4cd61c4e2fd, f0504a2b98a31670, 5b96de983e82c56b, c9b870abbc056ca4, 536348d713ad1b11]
glossary_introduces: {}
external_refs: []
---

## statement
# Global real outer response and actual first reuse

execution_backend: PHAROS. Worker stage11r2a, continuation R30.
One complete proposition prepared for the sole authorized native review.
The full R29 scope is retained; the frozen author source remains unchanged.
All new arguments are internal to the accompanying proof. R27, R28 and
independent scope/review advice are not accepted predecessors. The native
verifier determines correctness; main retains the H-scope decision.
No exact equal-far-field pair or invariant iteration is asserted.

## Fixed physics and complete initial source

Fix k>0 and d in S² before geometry, and p(x)=exp(ik d·x) with coefficient
one. A legal CB material E is nonempty, bounded and path-connected, with
compact connected embedded one-sided C∞ complete boundary and connected
own exterior G_E=R³\closure(E). Its total field U_E=p+s_E solves Helmholtz
on its entire exterior, has zero entire wall trace, and s_E is outgoing.
The material normal points into G_E. Use the complete complex convention
s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2), called FF4.

Use the fixed Cartesian frame e3=d, R0=32/k, a0=8/k, the solid torus
B0={(sqrt(x1²+x2²)-R0)²+x3²<a0²}, Σ=∂B0, and

 Y0(θ,φ)=((R0+a0 cosθ)cosφ,(R0+a0 cosθ)sinφ,a0 sinθ),
 J0(θ)=a0(R0+a0 cosθ), T=diag(-1,-1,1).

T acts by pullback. Let ν0 be the material normal and q0=∂ν0 U_B0.
Native be009316fe50f7a8 supplies the actual analytic continuation W0
through the complete wall on a collar of width ε_available>0. For δ>0 within this
collar, Cδ is the torus of minor radius a0-δ, Γδ=∂Cδ,
Yδ=Y0-δν0, Jδ=(a0-δ)(R0+(a0-δ)cosθ), and gδ=W0∘Yδ.
Eδ is the entire outgoing Dirichlet solver for Cδ; Pδ,y is its Poisson
column per unit PHYSICAL area, so Eδu=∫Γδ Pδ,y u(y)dS_y. At δ=0 use B0.

The unchanged observers are

 A={50/k<|x|<52/k}, Aplus={46/k<|x|<54/k},
 X=H²(A;C)⊕H²(S²;C), Yplus=H²(Aplus;C)⊕H²(S²;C).

The second component is full FF4. Each Cartesian multiindex of order at
most two occurs once in the volume norm. The sphere norm uses the usual
function, covariant gradient and covariant Hessian norms. Inner products
are conjugate-linear in the first entry; (u,v)_R=Re〈u,v〉. Obs denotes
these observations of an outgoing field. There is no changed weight,
angular truncation, rotation average or inward observation domain.

Choose a prospective θ* from q0 before δ so that, for every sufficiently
small positive δ,

 Im(conj(gδ(θ*))gδ'(θ*))≠0, gδ(θ*+π)≠0.                 (S1)

Put yδ=Yδ(θ*+π,π), y=Y0(θ*+π,π),
fδ=(Re gδ,Im gδ,cosφ), Hδ0=Eδfδ (three columns), c0=(1,i,0)^T.
Superscript ∞ is the ordinary far field FF4/(4π). For any three-column
map H define b(H)=4πH∞(-d), G(H)=(H∞)*H∞, and
ρ(H)=-Im(c0*b(H))/(k||H∞c0||²). Let Fδ0=(Hδ0)∞ and
Eδ0=||Fδ0c0||²>0. The complete leading source is

 Dδ=Jδ(θ*+π)Pδ,yδ fδ(θ*+π,π)^T,
 rδ={-Im(c0*b(Dδ))-2k Re〈Fδ0c0,Dδ∞c0〉}/(kEδ0),
 Lδ=Dδc0+rδ Eδgδ.                                      (S2)

Dδ here is a source map, not a material. The load, all Gram entries,
third column and real passive derivative rδ are retained.

## A profile chosen from actual physical fields before n and h

P proves, internally, the following actual small-gap mechanism:

 gδ/δ→-q0 in C¹,
 ||Obs Pδ,Yδ(·)-Obs P0,Y0(·)||C¹(T²;Yplus)≤Cδ,           (S3)
 δ^-1 Obs Lδ^-→Z0=-J0(θ*+π)q0(y)Obs(P0,y-P0,Ty)/2≠0,  (S4)

where Lδ^-=(Lδ-TLδ)/2. Put z0=||Z0||X. First choose a real smooth
T-odd two-lobe function f_lob with
||Obs E0(q0 f_lob)-Z0||Yplus≤z0/16. Then choose ONCE a finite real
trigonometric polynomial f=f_N in (θ,φ), T-odd, such that

 ||V0-Z0||Yplus≤z0/8, V0=Obs E0(q0 f).                 (S5)

Its Fourier order N and every F_j=||f||C^j(Σ) are fixed at this stage.
The polynomial is nonzero and real analytic, so its zero set contains
no open surface patch. A real polynomial approximation is selected from
the actual q0 and Poisson response; no abstract positive pairing is an
input. Choose one smaller initial continuation width and one positive
gap δ, before n,h, so that (S1) holds and

 gpair=(Obs Lδ,V0)_R≥δ z0²/2>0.
 L=Obs Lδ, ell=||L||X, v0=||V0||X,
 η=gpair/(ell v0)>0, μ=η/8, t0=1/4.                   (S6)

η≤1. No lower bound uniform as δ→0 is asserted. The choice is a new
initial member, not an alteration of any previously qualified instance.

## Independent geometry, actual class, and the rule

The geometrically permitted envelope G consists of pairs of independent
smooth ambient diffeomorphisms (ΨD,ΨB), identity outside |x|<44/k, with
displacement <1/k, finite derivatives and inverse derivatives of every
fixed order, applied to a fixed positive-scale reference D* and B0.
Their images must be strictly nested legal CB bodies with the stated
positive reach/channel and observation clearances. No requirement
identifies the two maps. In particular an outer map need not fix D* as
an ambient map: it is simply not applied to D*. Every smooth complete
inner or outer ordinary velocity is permitted when its actual costs,
geometry and the eligibility tests below are met.

Here is the first-use chart inside G, not a declaration that every future
permitted state has this chart. Fix a two-sided collar of Σ of width
ρ0>0 independent of δ and small enough to lie in |x|<41/k. For a real
smooth height b set

 Ψ_b(y+rν0(y))=y+rν0(y)+χ(r)b(y)ν0(y), B_b=Ψ_b(B0),    (S7)

with a fixed smooth cutoff χ=1 near zero and zero at the collar edges.
The displacement has support on the COMPLETE wall, and ρ0 is not
decreased to avoid D*. A fixed radius rB>0, chosen from B0 and f before
n,h, gives global invertibility, positive outer reach r_out, uniform
complete weak inverse K_B and strong conormal bounds on ||b||C6≤rB.
It also gives v0/2<||V_b||X<2v0 there after a shrink. Define

 ν_b(Ψ_b y)=DΨ_b(y)^(-T)ν0/|DΨ_b(y)^(-T)ν0|,
 f_b(Ψ_b y)=f(y) ν0(y)·ν_b(Ψ_b y),
 V_b=Obs E_Bb(q_b f_b), q_b=∂ν_b U_Bb.                 (S8)

This is a reference-vector transport rule fixed before the update. It
does not recompute a favorable profile from a desired output. The dot
product is positive on the chart, so f_b has no open zero patch.
All physical surface areas use det(DΨ_b)|DΨ_b^-Tν0| dS0.

P derives, throughout ||b||C6≤rB and admissible straight segments,

 ||R(D,B_b+af)-R(D,B_b)+aV_b||Yplus≤M a²,
 ||V_b+af-V_b||Yplus≤Lresp |a|.                       (S9)

Here R(D,B)=Obs(U_B-U_D), and D is fixed during this segment. M and
Lresp are explicit finite expressions in the complete inverse, fixed
load, coefficient derivatives and sphere observation norm. They are
not assumed physical response prices. All of these constants precede
the final n,h choices. The complete inner inverse remains in the pair
operator even though its perturbation is zero.

Set v_-=v0/2, v_+=2v0, F_j^+=max(1,F_j), C_*=max(1,M,Lresp), and
choose before n,h

 e_* = min{1, v_-²/(64 t0 C_*),
              rB v_-/(64 F_6^+), δ v_-/(64 F_0^+)}.    (S10)

The actual eligible-input class C consists of marked pairs (D,B_b) in
G satisfying ALL the following, with the SAME fixed constants at the
initial and first output states:

1. ||b||C6<rB/4; the complete outer inverse is ≤K_B; the complete
   pulled material field has the fixed local H⁴ bounds of proof §5.4,
   and its actual scalar conormal pullback has the resulting fixed C¹
   bounds. Smooth derivatives of every fixed higher order are finite and
   recorded. No unneeded analytic or Gevrey bound is imposed on b.
2. D is an independent ambient image of D*. Its inner reach and every
   marked channel radius are at least one half of the reference lower
   bounds. Its complete pulled outgoing inverse is ≤2K_D*, and its
   marked actual q_D zero charts pass the fixed C¹ stability tests in P.
   All physical walls, mouths and hidden fluid belong to that inverse.
3. dist(∂B_b,closure D)>3δ/4. Full geometry is inside |x|<44/k and
   each physical exterior is connected. The two bodies are distinct.
4. With the ACTUAL R and V_b: 0<e=||R||X<e_*,
   v_-<||V_b||X<v_+, and (R,V_b)_R/(e||V_b||X)>μ.
5. The next-use geometry reserves are
   ||b||C6+2e F_6^+/v_-<rB/2 and
   dist(∂B_b,closure D)-2e F_0^+/v_->δ/2.
   The next-use response reserves are
   M t0 e/v_-²<1/16 and Lresp t0 e/v_-²<1/16.

The inner constants and reference charts in item 2 are obtained from
the complete positive-scale seed after n,h are fixed, then declared
before the update. They do not determine or tighten the previously
chosen outer response price. The predicate is a test on an actual
field and geometry, not on a successful future output. The same class
does not require every input to return under every subsequent update.

The deterministic first-use outer rule on C is

 A_R=(R,V_b)_R, a=t0 A_R/||V_b||X²>0,
 D_t=D, b_t=b+t a f, B_t=B_b_t, 0≤t≤1.                (S11)

The current physical normal velocity is a f_b_t. No old field or
conormal is substituted at t>0. The next call uses the new R and V.

## One simultaneous actual qualification and its costs

There exists one finite even n, s=2π/n, and one strictly positive h*,
with the full native affc construction at this NEW δ,θ*, whose actual
initial material is D*. All channels, source rows, full physical load,
Gram matrix, complementary field, actual third coefficient, and all six
root equations are retained. The complete initial error is

 R0=Obs(U_B0-U_D*)=s²L+ε,
 ||ε||Yplus≤s² ell η/16, s²ell≤e_*/8.                 (S12)

All additional n and h restrictions are intersected once in P §8.
No arbitrary old h, seed equality or missing derivative transfer is
used. The seed roots and entire inner geometry stay exactly unchanged
during (S11), so there is zero retuning or complementary-field drift.
After arbitrary independent inner motion the source representation is
not invoked: the class uses the actual complete forward problem.

Both (D*,B0) and its actual first output (D*,B_af) belong to C under
the identical five tests, with strict slack. In particular the initial
angle is ≥15η/17 and the new angle is ≥η/2>μ. For any input in C the
used path obeys the full-cost estimate

 ||R_t||X²≤e²-t t0 θ² e²,
 max_[0,1]||R_t||X=e,
 ||R_1||X≤q e, q=sqrt(1-t0 μ²)<1,                    (S13)

where θ=(R,V_b)_R/(e||V_b||X). q is fixed before n,h and independent
of target precision; e is the residual BEFORE the update. A general
all-C invariant-return assertion is not made.

For every fixed j, actual ambient and inverse displacement, path length,
normal, physical-area and finite regraph costs along the qualified
path are ≤C_j |a|, with finite constants given recursively in P.
The full material-field and conormal differences in their own pulled
collars are ≤C_j'|a|. These constants include the fixed collar cutoff,
all derivatives of the once-selected polynomial, and all chart costs.
The inverse bound is max(K_D*,K_B). The inner channel radius is at
least c_m h*/k, inner reach at least c_m h*²/k, and the outer reach is
at least r_out; none is sent to zero during the update. The gap is
>15δ/16 for this qualified path. Strict nesting preserves distinction.

## Effective-class screen and exact scope

The first output retains NO open piece of the old outer torus: its
height is a f with a>0 and f a nonzero analytic function. Thus the
actual eligible class C is NOT contained in R28's exclusion E, whose
outer old-open-patch premise is essential. This is an actual qualified
accessible state, not an unrelated coordinate outside E.

The complete inner freedom is also real. P §9 constructs, from either
qualified state, a positive but possibly very small outward normal
motion of the ENTIRE inner wall. Its full inverse/field/chart/geometry
costs are paid using K_D*, and its entire path remains in the SAME C.
It crosses the old housing Γδ at an exposed patch, so C is not confined
to D⊂C_t for t∈[δ,2δ]. It uses no receiver or new W_B continuation.
This motion is an available paid control, not part of the executed
outer step or an asserted macroscopic escape corridor.

No whole-class inclusion in an additional known exclusion is proved.
No assertion of an exact root in this finite guard follows. The
conditional continued-housing exclusion is not applied without its
actual continuation and retained-housing hypotheses. A finite guard
being root-free would not by itself disprove this first-return result.
The fixed-B escape requirement is retained for any future fixed-B
architecture; the present executed rule moves B. Sphere/prolate or
capacity/reference exclusions are used only at their actual scopes.

This candidate supplies a global physical first-use rule, fixed-factor
net decrease, full finite costs and first identical-class reuse at one
positive-scale member, plus priced independent inner freedoms. Its
truth status is determined only by native whole verification. A uniform
invariant controller,
macroscopic receiver if one is later invoked, and an exact distinct
equal-FF4 endpoint remain separate unproved problems.

## proof
# Complete proof of global outer response and actual first reuse

execution_backend: PHAROS. Worker stage11r2a, continuation R30.
Definitions are in the accompanying statement. This is the complete R29
consumer prepared at its same declared scope for one native verification.
The arguments below are one consumer, not a chain of author predecessors.
The small-gap argument in §§1–3 is reproduced internally, including its
actual Green loads and physical-area transport. Its reproduction from our
own R27 text is documentary reuse, not promotion of R27 into the fact graph.
All new assertions require whole verification before downstream use.

## 0. Native inputs and choice order

The native inputs are be009316fe50f7a8 (actual analytic torus collar,
complete physical source construction), affc6ad13adab66d (complete finite
source expansion and positive-scale transfer), 9c6765dbbdd8695f (complete
outgoing inverse, physical kernel and finite-norm material regularity),
and edce6d1507222d53 part 1 (complete Dirichlet field and Green/FF4
conventions). Their historical AUTHOR headings do not override their
native graph membership. Native 9777c4cd61c4e2fd is used only in the
scope screen at its original exact nested-endpoint analyticity scope.

We use no new external theorem as a black box and no advice as truth.
Choose the actual phase point, smooth approximation and Fourier profile
first. Choose the complete outer coordinate/coefficient neighborhood from
B0 and this profile. Choose a sufficiently small initial δ, then the full
L, η and the residual cap. Choose n once, its finite routes/source data,
then h once. Only then record the complete inner inverse and actual chart
constants. Their possibly extreme h dependence is never absorbed into an
outer price. All qualifications precede the executed update. Detailed
source restrictions and the single intersection appear in §8.

In §§1–3, B=B0, W=W0, q=q0, Ω is the complete truncated exterior, and κ0 is
the norm of its entire outgoing inverse. These notations are local. The
symbols (S1)–(S4) are the corresponding definitions in this statement.

## 1. The actual conormal supplies one common phase point

The boundary and W are real analytic by be009. The restrictions
q(θ)=q_B(Y0(θ,φ)) and all its meridional derivatives are analytic
periodic functions. Rotations about d preserve B and p; uniqueness
of the full physical scattering problem, and then uniqueness of
the analytic continuation, show independence of φ.

First, q cannot have one constant complex phase. Suppose
Im(exp(-iχ)q)=0 everywhere. The real Helmholtz solution
v=Im(exp(-iχ)U_B) has both zero value and zero normal derivative
on the complete wall. Extend it by zero across one wall patch.
Integration by parts against a compact smooth test has no surface
term: the value kills the derivative-of-test term and the normal
derivative kills the test term. Thus the extension solves the
constant-coefficient Helmholtz equation distributionally. Local
elliptic regularity and analyticity, followed by uniqueness on the
connected G_B, make v zero there. Along x=td at infinity, however,
v(td)=sin(kt-χ)+O(t^-1). A sequence with the sine equal to one
contradicts that equality. This also rules out q identically zero.

If Im(conj(q)q') vanished identically, take an interval where q≠0.
The derivative of its argument there is Im(q'/q)=0. Hence q has a
constant phase on that interval. The real analytic function
Im(exp(-iχ)q) then vanishes on the entire meridian, a contradiction.
Consequently the open set

 O_phase={θ: Im(conj(q(θ))q'(θ))≠0}

is nonempty. A nonzero real analytic complex function of one real
variable has isolated zeros unless it is identically zero: at a
zero, a first nonzero Taylor coefficient isolates it; if no such
coefficient exists, the analytic function vanishes near the zero.
Compactness of the circle makes the zero set of q finite.
Choose a prospective θ_* in O_phase avoiding the finitely many
points for which q(θ_*+π)=0. This choice uses only B and p.

The actual parallel trace has the exact Taylor integral

 gδ(θ)=-δq(θ)
   +δ²∫_0^1(1-t)∂_ν²W(Y0(θ,φ)-tδν(Y0(θ,φ)))dt.         (1.1)

Here ∂_ν² denotes the second derivative along that fixed normal
line, not a changing coordinate vector field. Differentiating
the integral with respect to θ includes derivatives of the point
and of ν. They are bounded on the compact analytic collar.
It follows that

 ||gδ/δ+q||_C1≤C_gδ.                                    (1.2)

In particular δ^-2 Im(conj(gδ)gδ') converges uniformly to
Im(conj(q)q'), and gδ(θ_*+π)/δ tends to -q(θ_*+π)≠0.
There is a positive δ_phase for which both affc phase conditions
hold at this SAME θ_* for every 0<δ<δ_phase.

This argument uses original Cauchy data and the coefficient-one
plane. It does not prescribe a boundary density or choose a new
physical illumination.

## 2. Moving physical-area Poisson columns in full Y_plus

### 2.1. A fixed complete inverse for all sufficiently small gaps

Choose a two-sided tubular collar of Σ of width ρ0>0, with
ρ0<min(ε_available/2,1/(4k)), and a smooth real cutoff χ0(r)
equal to one near r=0 and supported in |r|<ρ0. On this collar set

 Ψδ(y+rν(y))=y+rν(y)-δχ0(r)ν(y),                         (2.1)

and extend by the identity. For δ in a sufficiently small closed
interval, ||DΨδ-I||<1/2. The fixed-point equation for its inverse
proves a global orientation-preserving smooth diffeomorphism.
It maps Σ exactly to Γδ and its material side to Cδ. It is the
identity near |x|=45/k and outside |x|<41/k. All fixed derivatives
of Ψδ-I are O(δ).

Let Ω=B_(45/k)\closure B and
V0={u∈H¹(Ω;C):u|Σ=0}. Put Fδ=DΨδ, jδ=det Fδ and
Mδ=jδFδ^-1Fδ^-T. The complete pulled-back weak operator is

 Aδ(u,v)=∫Ω(Mδ∇u·∇bar v-k²jδu bar v)
                    -〈Λ45 Tr u,Tr v〉.                 (2.2)

The sphere operator has EVERY spherical harmonic eigenvalue
k(h_l^(1))'(45)/h_l^(1)(45), after writing kR=45.
Equivalently at R=45/k it is k(h_l^(1))'(kR)/h_l^(1)(kR).
Its imaginary part is 1/(kR²|h_l^(1)(kR)|²)>0.
The accepted full inverse construction uses this positivity and
the coercive comparison -(l+1)/R, not an interior nonresonance
assumption or a finite-mode truncation. Let κ0=||A0^-1||<∞.

Matrix differentiation in (2.2) gives
||Aδ-A0||_(V0→V0*)≤Cδ, and coefficient differences in W3,∞
are O(δ). Reduce the auxiliary gap interval so that
κ0||Aδ-A0||≤1/2. Then ||Aδ^-1||≤2κ0 and

 ||Aδ^-1ℓ-A0^-1ℓ||_H1≤2κ0² Cδ||ℓ||_V0*.              (2.3)

This holds for every load ℓ in the displayed dual space.

For completeness, choose fixed nested fluid-side collars
K0⊂K1⊂K2⊂K3 adjoining the COMPLETE Σ and separated from the
outer sphere. The local Dirichlet estimate from 9c Part II is

 ||u||_H4(Ki)≤C(||Lδu||_H2(Ki+1)+||u||_H1(Ω)),
 Lδ=div(Mδ∇·)+k²jδ, u|Σ=0.                             (2.4)

The constants are uniform on this small coefficient ball.
They use ellipticity and coefficients through W3,∞: tangential
difference quotients control the derivatives with a tangential
index; the strong equation divided by its positive normal
coefficient recovers the highest normal derivative. Applying
that procedure through order four gives (2.4), separately for
real and imaginary parts, retaining the global H¹ norm.

If uδ=Aδ^-1ℓ is homogeneous in the collar, (2.3) and (2.4)
give a uniform H4 bound on K2. The difference has zero trace and

 Lδ(uδ-u0)=-(Lδ-L0)u0.                                  (2.5)

The right side is O(δ)||u0||_H4 in H², by Leibniz and the
W3,∞ coefficient bound. Another application of (2.4) gives

 ||uδ-u0||_H4(K1)≤Cδ||ℓ||_V0*.                          (2.6)

The same conclusion holds for a bounded smooth indexed family of
loads and all the stated index derivatives. Indeed the inverse
does not depend on the index, so differentiate the load first
and apply (2.3)–(2.6) to each derivative. This is the needed
extension beyond continuity for the original physical plane.

### 2.2. Separated observer Green loads and the correct normal

For x in closure(A_plus), the function
v_x(z)=Φ_k(x-z)=exp(ik|x-z|)/(4π|x-z|)
is smooth in a neighborhood of closure(Ω). The observer lies
outside S45, with separation at least 1/k. Define the fixed load

 ℓ_x(v)=〈∂r v_x-Λ45(v_x|S45),Tr v〉.                    (2.7)

Its derivatives in x through any specified finite order are
uniformly bounded in V0*. In physical coordinates the solution
with zero inner trace and load (2.7) is

 G_Cδ(x,z)=Φ_k(x-z)-Eδ[Φ_k(x-·)|Γδ](z).                  (2.8)

In fact (2.8) has zero boundary trace, and its difference from
v_x is outgoing. The exact outer boundary condition is therefore
(2.7). Complete uniqueness identifies its pullback by Ψδ with
Aδ^-1ℓ_x. No singularity lies in the truncated domain. Reciprocity
of the complete Green function is the bilinear outgoing Green
identity in 9c Part I §2; its normal derivative is the
physical-area Poisson column.

Apply (2.6) to ℓ_x and ∂_x^αℓ_x for |α|≤2. The exact scalar
normal identity at the moving wall is

 Pδ,Ψδ(y)(x)
  =aδ(y)∂ν[G_Cδ(x,Ψδ(·))](y),
 aδ(y)=|DΨδ(y)^(-T)ν(y)|.                              (2.9)

To verify it, the pulled-back Green function has zero tangential
gradient on Σ. Transforming its gradient and then dotting with
the physical unit normal Fδ^-Tν/|Fδ^-Tν| gives (2.9).
For the parallel map (2.1), χ0'=0 at the wall; it fixes the
normal direction and scales only tangent directions. Hence
Fδ^-Tν=ν and aδ=1 there. Keeping the general scalar formula
also checks which factor would occur for a general graph.

The trace H4→H5/2(Σ) for a first normal derivative, followed by
the two-dimensional embedding into C1,α for α<1/2, gives

 sup_x∈A_plus, |α|≤2
 ||∂_x^α(Pδ,Ψδ(·)(x)-P0,·(x))||_C1(Σ)≤Cδ.              (2.10)

There is NO area determinant in (2.9) or (2.10). The change of
integration measure is a separate identity,

 dS_Γδ(Ψδ y)=jδ(y)aδ(y)dS_Σ(y)
            =[Jδ(θ)/J0(θ)]dS_Σ(y).                    (2.11)

Thus a column at the moving point means a Dirac mass of total
one with respect to the MOVING physical area. In the affc
coordinate quadrature the sole area density multiplying that
column is Jδ. Counting (2.11) again in (2.9) would be wrong.

### 2.3. Full FF4 H² convergence, with indexed mathematical tests

For ω∈S², let p_ω(z)=exp(-ikω·z) only as an indexed mathematical
test. The Green reciprocity/far-field formula in 9c Part I §2
gives exactly the FF4 amplitude of Pδ,y:

 Qδ(ω,y)=∂ν_Cδ[ p_ω-Eδ(p_ω|Γδ)](y).                    (2.12)

There is no factor 4π in Qδ because it is FF4, not the ordinary
far field. One can derive (2.12) by expanding the free Green
function at a distant observation point; its coefficient is
p_ω/(4π), and the same bounded Dirichlet correction acts on
that coefficient. Reciprocity moves the source derivative to
the wall. This is a kernel representation, not additional
physical incidence or control.

The pulled-back total test in (2.12) is Aδ^-1ℓ_ω, where
ℓ_ω(v)=〈∂r p_ω-Λ45p_ω,Tr v〉 is again independent of δ.
All angular derivatives through order two are uniformly bounded
smooth loads, in a finite smooth atlas of S². Equations
(2.6),(2.9), applied to these loads, give

 ||Qδ(·,Ψδ(·))-Q0||_C2(S²;C1(Σ))≤Cδ.                   (2.13)

The bounded compact volume in A_plus converts (2.10) to the
specified volume H² norm. The finite smooth sphere atlas, or
equivalently its covariant derivatives, converts (2.13) to the
specified FF4 H² norm. Both measures and coordinate constants
are fixed. Consequently, with κδ(y)=Obs(Pδ,Ψδ(y)),

 ||κδ-κ0||_C1(Σ;Y_plus)≤C_Pδ.                          (2.14)

This proves the asserted moving-point physical-area statement.
It uses the complete weak inverse, smooth Green loads outside
S45, strong collar regularity and full angular derivatives.
Neither a C0 field limit nor the original-plane-only conormal
statement has been substituted for (2.14).

## 3. Exact half-turn reduction in the frozen master norm

For a multiindex α,
D^α(u∘T)=(-1)^(α1+α2)(D^αu)∘T. The annuli are invariant,
and T preserves volume. Every individual Cartesian derivative
term of the stated H² inner product is consequently invariant.
On the sphere T is an isometry of the metric; covariant gradients
and Hessians transform tensorially with unchanged contraction
and area. Thus T is a unitary involution on the exact X, and on
Y_plus. We use no claim of general rotation invariance of the
Cartesian multiindex norm.

Both Cδ and its original plane are T-invariant. The complete
Dirichlet solver commutes with T by uniqueness. Therefore gδ,
Eδgδ, q_B and Jδ are even, while Tκδ(y)=κδ(Ty).
In (S2), Dδc0=Jδ(θ_*+π)gδ(θ_*+π)Pδ,yδ.
Taking the odd part gives the exact formula (S4); rδEδgδ
is even, regardless of the size of rδ. It remains in Lδ.

Combining (1.2), the elementary Jδ→J0, and (2.14) proves

 ||δ^-1Lδ^- -Z0||_Y_plus≤C_Zδ,                         (3.1)

where Z0 is (S4). Every term here is the actual B or Cδ kernel.
No proxy free Green covariance is used.

The difference P0,y-P0,Ty is nonzero. If its X observation were
zero, its field would vanish on the open annulus A and hence
on connected G_B by analyticity. At a source-free wall point z
its normal trace would give K_B(z,y)-K_B(z,Ty)=0.
The second term is smooth near y. The accepted off-diagonal
kernel calculation, 9c Part I §4, gives in orthonormal surface
coordinates at y

 Re K_B(z,y)=(2π)^-1|z-y|^-3+O(|z-y|^-2),               (3.2)

with its physical-area convention. This cannot cancel a smooth
term. The points y and Ty are distinct because their cylindrical
radius is at least 24/k. Since J0>0 and q_B(y)≠0, Z0≠0.
Put z0=||Z0||_X>0.

## 4. Fixing a global analytic profile from the actual response

Choose a small coordinate disk O about y, disjoint from TO. Since
q0(y)≠0, choose it so |q0| has a positive lower bound there. By §2,
z↦q0(z)[Obs P0,z-Obs P0,Tz] is C¹ into Yplus. A nonnegative smooth
bump β supported in O and normalized by ∫Σβ dS0=1 gives

 f_lob=-J0(θ*+π)(β-β∘T)/2,
 Obs E0(q0 f_lob)
   =-J0(θ*+π)/2 ∫Σ β(z)q0(z)[Obs P0,z-Obs P0,Tz]dS0.   (4.1)

Uniform continuity makes its difference from Z0 at most z0/16 by
choosing the disk sufficiently small. All quantities are actual fixed
B0 data. The real function f_lob is smooth and odd under T.

Pull f_lob back to the entire parameter torus. Write its Fourier
coefficients as c_m, m in Z². Repeated periodic integration by parts
gives |c_m|≤C_J(1+|m|)^(-J) for every fixed J. Thus symmetric partial
sums converge with their derivatives through order six: the tail is
bounded by C_J∑_|m|>N (1+|m|)^(6-J), which tends to zero for J>8.
Use a symmetric rectangular cutoff and project onto the T-odd part;
conjugate symmetry preserves reality. Only odd φ frequencies survive.
The resulting f_N is a real trigonometric polynomial on the whole Σ.

Let K0=sup_z ||Obs P0,z||Yplus and Q0=supΣ|q0|. The PHYSICAL-area
representation gives the concrete response error bound

 ||Obs E0(q0(f_N-f_lob))||Yplus
 ≤ |Σ| K0 Q0 ||f_N-f_lob||∞.                           (4.2)

Choose once a finite N making this at most z0/16. Fix f=f_N from now
on, including its entire sequence F_j. Then ||V0-Z0||≤z0/8, so
7z0/8≤v0≤9z0/8. In particular f is not zero. A trigonometric
polynomial that vanishes on an open real patch vanishes identically:
its Taylor series at an interior point vanishes, and overlapping
analytic charts propagate this on the connected torus. Therefore the
support of f is the entire Σ, although a sign-changing odd f has zeros.

For δ small enough that ||δ^-1Lδ^--Z0||Yplus≤z0/8, half-turn
orthogonality in the EXACT master norm gives

 δ^-1(Lδ,V0)_R
 ≥ (Z0,V0)_R-(z0/8)v0
 ≥ (7/8)z0²-(9/64)z0²=47z0²/64≥z0²/2.               (4.3)

The even passive term was canceled only in this pairing, not in Lδ
or any residual or norm. There is no bound on rδ uniform near zero.
Take one δ satisfying this, the phase conditions and all initial
geometric requirements, with 4δ<ε_available and δ<1/(2k). Declare
the initial be009 collar width ε_B=4δ, so its prescribed
min(ε_B/4,1/(2k)) equals this δ. No qualified old member is changed.
Now freeze L, ell, gpair, η, μ and t0 from S. All are finite, ell>0,
η>0, and the Fourier order was selected before this gap freeze and
before n,h. The preliminary outer constants in §5 can be computed
before δ; if §5 is read after this paragraph, they still depend only
on B0,f and its fixed collar, not on δ or a microscopic design.

## 5. A common complete forward neighborhood and actual transport

### 5.1. Geometry independent of the inner material

Choose ρ0<min(reach(Σ)/8,1/(4k)) and a complete Fermi atlas.
Choose χ=1 for |r|≤ρ0/3 and supported in |r|<ρ0. For a height b
let H_b=χ(r)b(y)ν0(y) and Ψ_b=I+H_b. There are fixed finite A_j
with ||H_b||Cj≤A_j||b||Cj. Each A_j is obtained by the finite
product and chain rules on the fixed atlas and includes
ρ0^(-i)||χ_fixed^(i)||∞ for all i≤j and every coordinate derivative.
The collar lies in |x|<41/k. It is NOT required to avoid Cδ or D*.
The independent inner map is I during our executed path.

On a preliminary C6 ball of radius r_pre, choose A_1 r_pre<1/4
and A_0 r_pre<min(ρ0/4,1/(2k)). The contraction equation
x=z-H_b(x) gives a global inverse. Its determinant is positive.
The entire material and exterior are images under this diffeomorphism;
this proves all three connectedness conditions and one-sided embedding.

Let F_b=DΨ_b, j_b=det F_b and a_b=|F_b^-Tν0| on Σ. Direct
transformation of tangent planes and surface measure gives

 ν_b∘Ψ_b=F_b^-Tν0/a_b,   dS_b∘Ψ_b=j_b a_b dS0.         (5.1)

Fix r_out>0 less than one quarter of the reference reach and collar
width. The perturbed normal-coordinate map
(y,r)↦Ψ_b(y)+rν_b(Ψ_by) is C¹-close to its injective reference on
Σ×[-2r_out,2r_out] when ||b||C2 is small. To specify the margin,
take finitely many smaller coordinate disks on which the reference
derivative has smallest singular value σ_geo>0 and its derivative
variation is ≤σ_geo/4. Pairs outside these diagonal neighborhoods
have a positive separation d_geo by compactness and injectivity.
Require the C¹ perturbation to be <σ_geo/8 on each disk and its
C0 perturbation <d_geo/4. The mean-value inequality on each smaller
convex disk, and the separated-pair bound elsewhere, prove global
injectivity. Shrink r_pre accordingly. This gives a complete outer
reach ≥r_out; it is independent of n,h and of D.

### 5.2. Full weak inverse, all sphere modes and two derivatives

Use Ω=B_(45/k)\closure(B0) and V={u∈H¹(Ω):u|Σ=0}. The fixed
sphere outgoing operator Λ45 and the fixed original load ℓ_p are
those of §2. Put

 M_b=j_b F_b^-1F_b^-T,
 A_b(u,v)=∫Ω[M_b∇u·∇bar v-k²j_bu bar v]
                         -〈Λ45 Tr u,Tr v〉,
 u_b=A_b^-1ℓ_p=U_Bb∘Ψ_b.                              (5.2)

Here A_b denotes the entire weak operator, distinct from the annulus A.
No inner eigenfrequency is excluded. Every Hankel multiplier in §2
remains in Λ45. Ψ_b is I near S45, hence ℓ_p is exactly unchanged.

For clarity the coefficient constants used below are actual matrix
bounds. On matrices ||F-I||≤1/4, take the maxima of the first and
second derivatives of the finite rational maps
F↦det F and F↦det(F)F^-1F^-T. This is a compact set of invertible
real matrices with ||F^-1||≤4/3, so these maxima are finite. Multiply
by the fixed weak-form norm factors, 1+k² and the extension bounds.
This yields c_A, c_A1, c_A2 such that on the preliminary ball

 ||A_b-A_c||≤c_A||b-c||C1,
 ||DA_b[h]||≤c_A1||h||C1,
 ||D²A_b[h,g]||≤c_A2||h||C1||g||C1.                   (5.3)

The same derivatives through three spatial orders are bounded in
W3,∞ by finite product sums using b,h,g through C6. These are
algebraic coefficient bounds, not assumed bounds for the desired
response. Choose r_pre smaller so κ0 c_A r_pre≤1/2. Then

 ||A_b^-1||≤K_B:=2κ0.                                 (5.4)

Set U_* =K_B||ℓ_p||, B1=c_A1 F_1, B2=c_A2 F_1². Differentiating
A_bu_b=ℓ_p along f gives actual H¹ identities

 u'_b=-A_b^-1 A'_b[f]u_b,
 u''_b=2A_b^-1 A'_b[f]A_b^-1 A'_b[f]u_b
                         -A_b^-1 A''_b[f,f]u_b.        (5.5)

These are Fréchet derivatives: expanding the inverse by its uniformly
convergent Neumann series and the finite coefficient Taylor formula
justifies differentiation in operator norm. In particular

 ||u''_b||H1≤(2K_B³ B1²+K_B²B2)||ℓ_p||=:H_*.          (5.6)

Mixed directions satisfy the same formula with the two ordered first
derivative products and the mixed coefficient derivative. The bound
is a finite constant times ||h||C1||g||C1. This pays variation in a
whole open height neighborhood, not just along a chosen curve.

### 5.3. Fixed strong observation and the correct shape derivative

All derivatives and differences in (5.5) are outgoing outside S45.
Trace V→H1/2(S45), followed by full outgoing sphere extension, is a
bounded map into Yplus, with norm C_obs. Here is a direct description:
use the sphere Green representation with trace and Λ45 trace. The
volume kernels and their x derivatives through order two have positive
separation ≥1/k on Aplus; the FF4 kernels are exp(-ikω·z) and their
normal derivatives, with their first two covariant ω derivatives.
Their dual Sobolev norms are bounded on the two compact observer sets.
Integration and the trace bound give C_obs. No unknown inner domain,
inward continuation, or finite selection of angular modes enters it.

Let F(b)=Obs(s_Bb). Since Ψ_b is I on these exterior observations,
its derivatives are those of u_b followed by the preceding fixed map.
The derivative of Ψ_(b+tf) at t=0 on Σ is fν0. Its Eulerian
velocity W_b=H_f∘Ψ_b^-1 has physical normal component
f_b=f ν0·ν_b. The material derivative z=u'_b pulls back to a
field whose Eulerian version z∘Ψ_b^-1-W_b·∇U_Bb solves the
homogeneous Helmholtz equation and is outgoing. Differentiating the
zero complete wall trace makes its boundary value exactly -q_b f_b.
Uniqueness on the complete own exterior proves

 DF(b)[f]=-Obs E_Bb(q_b f_b)=-V_b.                     (5.7)

This uses the actual q_b, not a continuation of U_D or an old q0.
Since χ'=0 at Σ, F_bν0=ν0. Consequently
ν0·F_b^-Tν0=1, a_b(ν0·ν_b)=1, and

 q_b∘Ψ_b=a_b ∂ν0u_b,
 (q_b f_b)∘Ψ_b=f ∂ν0u_b.                              (5.8)

The first equality follows because u_b has zero tangential wall
derivatives. There is no surface Jacobian in that scalar normal
identity. The physical-area factor j_b a_b in (5.1) remains in any
boundary integral for E_Bb. Thus the apparent simplification in the
second equality does not suppress an area or a normal variation.

Take H=C_obs H_*, M=max(1,H/2), Lresp=max(1,H). Integrating the
second derivative in (5.5) gives, for every admissible b+tf segment,

 ||F(b+af)-F(b)+aV_b||Yplus≤M a²,
 ||V_b+af-V_b||Yplus≤Lresp |a|.                        (5.9)

These are (S9). In addition, the mixed version of (5.5) gives
||V_b-V_c||Yplus≤C_mix||b-c||C6 for a fixed C_mix, with f included
in this constant. Choose one rB≤r_pre such that
C_mix rB≤v0/4. Thus every b in this entire ball has
3v0/4≤||V_b||X≤5v0/4, stronger than the input norm tests. All the
constants just fixed precede n,h and do not depend on their geometry.

### 5.4. Actual conormals and all fixed derivative costs

On nested complete fluid-side collars, the native 9c Part II estimate
is ||u||H4(W_i)≤C(||L_bu||H2(W_i+1)+||u||H1(Ω)), where
L_b=div(M_b∇·)+k²j_b. The constants depend on the fixed charts,
uniform ellipticity, W3,∞ coefficient bounds and positive collar
separations. The difference equation is

 L_b(u_b-u_c)=-(L_b-L_c)u_c, with zero complete wall trace. (5.10)

The Leibniz expansion of its right side is bounded in H² by the
W3,∞ coefficient difference times ||u_c||H4. Combining the complete
H¹ inverse estimate with these collar estimates gives uniform H⁴
bounds and H⁴ Lipschitz differences in ||b-c||C6. Trace H4→H5/2
for the first normal derivative and H5/2(Σ)→C1,α, α<1/2,
together with (5.8), gives the declared actual q_b C¹ bounds.
All these constants are fixed on the preliminary ball; shrinking to
rB does not change them. They are the outer field tests in C.

For every fixed higher j, differentiate the coefficient expressions
through j+6 spatial orders. Their bounds are finite polynomials in
the A_i, current ||b||Ci and the fixed atlas constants. Tangential
difference quotients give all derivatives with a tangential index;
the uniformly positive normal coefficient in L_b solves for the
highest pure normal derivative. Repeating this gives H^(j+4) bounds
and, in differences, a factor |a| along b=α f with bounded α.
The forcing is the finite Leibniz sum from (5.10), so this induction
does not infer strong convergence just from H¹ convergence.

Explicit inverse geometry constants follow from differentiating
Ψ_b∘Ξ_b=I. For j≥2,

 D^jΞ_b=-(F_b∘Ξ_b)^-1
   ∑_{π partition of {1,...,j}, |π|≥2}
     (D^|π|Ψ_b∘Ξ_b)[D^|Q1|Ξ_b,...,D^|Q_|π||Ξ_b].       (5.11)

All inverse derivatives on the right have lower order. For j=1 use
DΞ_b-I=-(F_b∘Ξ_b)^-1(DH_b∘Ξ_b), and for j=0 use
Ξ_b-I=-H_b∘Ξ_b. Differentiate these identities in the path parameter
to bound inverse path length. On the qualified path b=t a f,
every displacement difference and every path integral has a factor
|a| times a finite polynomial in A_i,F_i and the reference atlas.
Apply the same product differentiation to (5.1) and its reciprocal
area to obtain normal and area costs. The wall is already a full
normal graph over Σ. To regraph over an intermediate wall, compose
its nearest-normal projection with the reference map; the reach and
the C² margins above bound its inverse differential, and (5.11)
applied to this coordinate inverse bounds every higher derivative.
The resulting regraph heights and all coordinate costs are ≤C_j|a|.
No regraph is needed to identify the fixed exterior observer.

The corresponding complete pulled material-field and q costs are
≤C'_j|a| by the just described collar induction. All C_j,C'_j for
this executed path can be fixed using |a|≤rB/(2F_6^+) BEFORE n,h.
These are one statement for every fixed j; they impose no infinitely
many new smallness requirements on n. Other inputs in C carry their
own finite high-order derivative bounds. Only their common C6 bound
is needed for the controller and its reuse tests.

## 6. What the input class includes and why its definition is independent

Define G and C exactly as in S, after declaring their reference family
and constants but before asserting a successful output. The outer
chart b is allowed to be any real smooth height in its norm bounds;
it is not restricted to the line α f, nor to an old cutoff patch.
The separate inner map may act on the entire marked boundary. It is
not required to be the restriction of Ψ_b, to preserve Γδ, to keep
D in Cδ, or to satisfy a new source receiver representation.

Here are explicit inner predicates for item 2 of C. For the positive
scale reference D*, let r_D*>0 be its accepted complete reach lower
bound and c_D*>0 the minimum lower radius of its finitely many marked
channels. Let K_D* be a full weak-inverse bound on
V_D*={u∈H¹(B45\closure D*):u|∂D*=0}, containing every cavity,
mouth and hidden fluid region. An independent ΨD gives the pulled
complete operator on V_D*. Its inverse test is ≤2K_D*.

Use the finitely many actual transverse q_D* charts supplied by the
seed. In a selected chart let Q*=(Re q_D*,Im q_D*) in fixed real
coordinates. Let λ*>0 be the smallest singular value of DQ*(0).
Shrink its disk around its actual zero so
||DQ*(x)-DQ*(0)||≤λ*/4 there. If the disk
radius is r*, require the pulled Q to differ by less than λ*/8 in
C¹ derivative and λ*r*/16 in value on the disk (enlarge fixed
coordinate constants as necessary). The map
x↦x-[DQ*(0)]^-1 Q(x) is a contraction on an appropriate smaller
closed disk: its derivative norm is ≤3/8 after rescaling the
reference derivative variation, and its center displacement is
≤r*/16. This gives an actual zero and a smaller common q-image
disk; the derivative lower bound gives its actual inverse and chart
Jacobian bounds. A finite minimum supplies one ε_q>0 for all marked
charts. Thus the inner test can be stated as
||q_D∘ΨD-q_D*||C1(marked disks)<ε_q, with these stronger finite
value/derivative thresholds understood individually. It is an actual
field test, not a prescribed conormal or an image of successful states.
The reference satisfies it with zero difference.

The reach test is ≥r_D*/2; the channel test is ≥c_D*/2. Smooth
ambient diffeomorphisms preserve complete topology, and these metric
tests are imposed separately. Reference channels are marked actual
physical tubes; their radii may vary within the admitted lower bounds.
All fixed Cj derivatives of the full map and its inverse must be finite.
No Gevrey phase generator or unneeded mean-zero constraint is invoked.

The physical source knobs, six root values and all original charts
are frozen when D* is built. For the executed outer rule their values
and equations remain literally unchanged, because the entire physical
inner body and its own scattering problem are unchanged. For a general
independent inner deformation, C uses the actual full PDE and its
inverse, without asserting that the old source expansion or tuning
equations still represent that deformed body. Thus there is no unpaid
retuning receiver. That branch may only use source formulas again if
their new hypotheses are supplied. The present controller never does.

The complete pair operator along the executed path is
A_D*⊕A_b. Its perturbation is 0⊕(A_b-A_0). Hence

 ||(A_D*^-1⊕A_0^-1)(0⊕(A_b-A_0))||
       =||A_0^-1(A_b-A_0)||≤1/2.                       (6.1)

Its inverse norm is at most max(K_D*,K_B), not K_B alone. One may
take from affc §8 the full bound
K_D*=C_m[1+2/(k g_K t_h²)], t_h=h³ exp(-μ_ch/h),
with μ_ch the fixed channel attenuation constant (unrelated to the
angle μ). This may be enormous. There is exactly zero inner
perturbation along (S11), so it does not enter M or Lresp. In §9,
where an inner map is actually considered, its full cost reappears.

## 7. Exact damped algebra, common-neighborhood reserve and first reuse

### 7.1. Every qualified input has a paid finite outer decrease

Take a state in C and set v=||V_b||X, e=||R||X,
θ=(R,V_b)_R/(ev)>μ, a=t0 θe/v. Since θ≤1,
0<a≤t0e/v_-. The two geometry reserve tests imply that every
b+t a f stays inside ||b||C6<rB and its distance from the unchanged
inner body exceeds δ/2. Indeed the change in Hausdorff position is
≤aF_0. The ambient support, diffeomorphism and outer reach estimates
hold on the whole common neighborhood. The complete inner geometry
and inverse are unchanged.

Write R_t=R-t aV_b+N_t. Equation (5.9) yields
||N_t||≤M t²a². Put Dθ=t0 θ²e². The exact linear norm identity is

 ||R-t aV_b||²=e²-t t0(2-t t0)θ²e²≤e².               (7.1)

The response reserve M t0e/v_-²<1/16 gives
||N_t||≤t² t0 θ² e/16. Retaining both cross and square terms,

 ||R_t||²≤e²-t Dθ[2-t t0-t/8-t³t0θ²/256]
          ≤e²-t Dθ,                                  (7.2)

because t≤1, t0=1/4 and θ≤1. Therefore the entire-path maximum
is its original e, and the final decrease is ≤q e with
q=sqrt(1-t0 μ²)<1. This is relative to the actual unpadded residual
before preparation; the update has no field reset or outer pre-offset.

The new residual is nonzero:
||R-aV_b+N_1||≥e-av-||N_1||≥(3/4-1/64)e=47e/64.      (7.3)

### 7.2. The stronger initial slack is proved, not an extra input test

Suppose the actual seed satisfies (S12), whose simultaneous production
is proved in §8. Then

 (15/16)s²ell≤e0≤(17/16)s²ell,
 θ0≥15η/17, e0≤17 e_*/128<e_*/4.                     (7.4)

At the seed b=0. At the output b+=a f with
a≤t0e0/v_-. By (S10), ||b+||C6<rB/256 and
aF_0<δ/256 (the displayed constants have slack). Thus the initial
and output b-norm, gap and next-use geometry reserve tests hold;
for example

 ||b+||C6+2e+F_6^+/v_-≤(t0+2)e0F_6^+/v_-<rB/2,
 gap+ -2e+F_0^+/v_-≥δ-(t0+2)e0F_0^+/v_->δ/2.          (7.5)

The complete gap on the executed path is >15δ/16, stronger than
the C threshold 3δ/4. The uniform outer inverse/conormal and response
norm tests follow from §5. Inner predicates hold identically at both
states. The output error cap follows from e+≤e0; nonzero follows
from (7.3). The two response reserves follow from e+≤e0<e_*.

It remains to check the ACTUAL updated angle. Let A0=(R0,V0)_R,
ΔV=V_+-V0, N=R_+-R0+aV0. Then

 (R_+,V_+)_R=(1-t0)A0
       +(R0-aV0,ΔV)_R+(N,V0+ΔV)_R.                   (7.6)

Here ||ΔV||≤Lresp a, ||N||≤M a², and ||R0-aV0||≤e0.
The first error divided by A0 is at most Lresp t0e0/v0²<1/16.
Also ||V_+||/v0≤1+Lresp t0e0/v0²≤17/16, so the second error
divided by A0 is at most
(M t0e0/v0²)t0θ0(17/16)<17/1024<1/16.
Consequently

 (R_+,V_+)_R≥(5/8)A0,
 θ+≥(10/17)θ0≥150η/289>η/2>μ.                         (7.7)

This uses the new exterior solver, new q, new normal profile and new
area through (5.7)–(5.9). Neither V0 nor the initial angle is silently
reused at the output. All five defining tests of C have now been
checked against the same constants. The extra initial angle slack
in (7.4) is a consequence of the seed construction. It is NOT a
stronger input hypothesis that the output must somehow inherit.
A next call from the output has exactly the same definitions,
norms, price, damping, reserve and ordinary control rule. The proof
does not assert that every subsequent call must return to C.

## 8. The single initial parameter intersection, with the full source

### 8.1. All macroscopic choices precede the finite design

The fixed physical data, θ*, profile f, Fourier order, collar extension,
complete outer neighborhood, M,Lresp and every fixed derivative-cost
recipe have been specified. Choose the single δ as in §4, then freeze
L, ell, η, μ, t0 and e_* in (S10). Constants may be large when the
chosen bump is narrow or δ is small; none of these constants is
declared uniform as either tends to zero. No later choice changes them.

For this fixed housing, native affc6ad13adab66d §§1–5 supplies an
eventual finite threshold N_affc and C_R<∞ such that at τ=0

 R_src=s²L+ε_src, ||ε_src||Yplus≤C_R s³, s=2π/n.        (8.1)

The required source conditions include its shifted n by n real
quadrature, real row perturbation ≤s^8, nonzero fixed feedback row
with feedback contraction ≤1/4, complete Gram lower bound
G≥λ_min(G0)I/2, 3/4<ρ<5/4, positive source-strength multipliers,
the two-column balancing determinant and contraction ≤1/4, and
all actual source-zero chart margins. The third column participates
throughout. The leading derivative is exactly (S2), as confirmed by
the native equations (S5) and proof (4.2)–(4.3).

Choose ONE finite even n≥max(8,N_affc) such that

 s≤1, max(1,C_R)s≤ell η/32,
 max(1,C_R)s≤ell/64, s²ell≤e_*/8.                     (8.2)

Every right side is a previously fixed strictly positive number;
the finite intersection contains all sufficiently large even n.
For definiteness choose the first even integer meeting the original
source predicates and (8.2). This is not an equality with any old
R27 or R28 n. The first inequality in (8.2) pays the source error
in the stronger initial-angle allowance, while the last pays ALL
outer response and next-use geometric reserves at once.

Now fix the actual source rows, feedback row, endpoints, directions,
finite disjoint routes, protected supports, route clearances, compact
strength box K_β and real symmetric target box K_A of affc §6.
Let g_K>0 be the complete Gram lower bound on that box, and let
d_n>0 be its full finite-endpoint separating distance from affc §9.
The latter is kept as an initial construction reserve; it is never
transferred to the changed B. The routes have positive mutual and
unintended-wall clearances and all n² channel radii remain positive.

### 8.2. Exact physical approximation and one positive h*

For this fixed finite design, retain the literal radius family and
rounded material from native affc §6. At τ=0 its radii are
r_p(h)=ell_p h[1+hβ_p(0)] in dimensionless coordinates, with the
same fixed entrance/exit cell coefficient, row directions and route
lengths. Physical radii are divided by k. The smoothing width is
h²/100 in the prescribed smoothed-min formula. The same six roots
satisfy Re Z(h,β,u_h)=t_h²A, |u_h|≤C_Ah³,
t_h=h³exp(-μ_ch/h), on their unique contraction branch. All mouths
and rounded junctions are included, not a fixed-lip approximation.

For completeness write the entire error formula used to select h.
On K_β×K_A let μ_h,j be the normalized actual aperture trace measure
of EACH of the three complete lifts. Use the native bounds
max_j||μ_h,j||TV≤M_TV, mass error e_mass(h)→0 and actual aperture
diameter d_ap(h)→0. Let K_0^+,K_1^+ bound the full Yplus kernel and
its first source derivative on Γδ. With
c=(A-ikG)^-1b_load, C_c=sup|c| and H_K=sup||H||Yplus, put

 Δ_b=sup||t_h^-1 b_h-b_load||,
 Δ_G=sup||t_h^-2 G_h-G||,
 e_c=2(Δ_b+kΔ_G C_c)/(k g_K),
 e_H^+=sqrt(3)[K_0^+e_mass+K_1^+d_ap M_TV],
 Eplus(h)=C_bg K_0^+h³+e_H^+ C_c+(H_K+e_H^+)e_c.      (8.3)

All these are the complete moduli at this fixed design and tend to
zero. Their physical identities are

 Z=Re Z-ikG_h, G_h=F_h*F_h, b_h=4πF_h(-d),
 Zα_h=b_h, U_D=w_h^phys α_h+v_h^phys.                  (8.4)

The last term of (8.3) includes the actual third coefficient; the
background v_h^phys and full forcing cancellation are retained.
The matrix error includes both Gram cross terms and the original
linked load. We use (8.3) only as a C0 transfer for the initial field;
it is never differentiated to manufacture a shape estimate.

Let E_q,j(h) be the native exposed-conormal transfer moduli from
affc §7, including its actual three coefficients and complementary
trace. Let λ_min,r_s,C_Ψ,j*,r0,C_X,B_τ be its positive source-chart
constants, and e_feedback=s³/k. Preserve the full original finite
geometry, complement inverse and root thresholds, denoted collectively
h<h_geo and the native same-root contraction conditions. Choose ONE
positive dyadic h*=2^-N_h satisfying simultaneously

 h*<h_geo, h* max_Kβ|β|≤1/2, Δ_G(h*)≤g_K/2;
 all six-root and complementary-inverse thresholds on K_β×K_A;
 mouth diameters fit the fixed caps, feedback diameter<e_feedback/8;
 Eplus(h*)≤min{s²ell η/32, s²ell/64, d_n/4};
 C_Ψ E_q,1(h*)≤λ_min r_s/64, E_q,2(h*)≤1;
 C_X E_q,1(h*)/[min_τ|B_τ| min(1,e_feedback)]
                     <min(j*r0/32,j*/32).              (8.5)

Each threshold here is at this same fixed n, source box and route
set. Every right side is strictly positive and independent of h;
every required error modulus tends to zero. Native affc supplies the
eventual uniform complement and root bounds, so their intersection
with (8.5) contains a positive interval. Choosing the first sufficiently
small dyadic is a finite existential choice, not a body at h=0.

Set D*=D_(h*,τ=0). Combining (8.1)–(8.5) proves (S12) in full
Yplus. This includes the initial passive term, full physical load,
all Gram terms, all roots, all hidden walls and the actual third
coefficient. Initial ordinary-plane conormal charts are actual, with
the positive margins in §6. The reference inner radius, reach and
inverse constants are now finite: c_D*=c_m h*/k,
r_D*=c_m h*²/k, and the full K_D* of (6.1).

Declare those constants, the original root values and marked actual
charts as the remaining fixed class data BEFORE applying (S11).
They do not impose another bound on n, another change of h, or a
target error chosen after success. The full input class was defined
for such reference data in §6, rather than as a list of its outputs.
The initial and first-output qualifications follow from §7.2 with
exactly the same class, including its error, angle, norm, inverse,
geometry and remaining-reserve predicates.

## 9. A priced full-inner variation and the complete-class screen

### 9.1. Independent inner maps are actually admissible

Fix either of the two qualified states (D*,B_b), b=0 or af. Its
strict class margins have all been proved, and e_b>0. Choose a
two-sided collar of the ENTIRE ∂D* of width
ρ_D<min(r_D*/8,δ/64,1/(4k)). It is contained in |x|<44/k.
In this collar define H_D(y+rν_D*(y))=χ_D(r)ν_D*(y), with
χ_D=1 near zero and zero at its edges, and Ξ_τ=I+τH_D.
Let T_j=||H_D||Cj; each is a finite recorded number, potentially
large in h*. For every τ with τT_1<1/4, Ξ_τ is a global smooth
diffeomorphism by the same contraction proof as §5. It moves the
ENTIRE inner surface outward by normal distance τ and leaves the
outer body unchanged as a separate object. It is not applied to B_b.

On the full V_D* space, let A_D,τ be its pulled weak operator. The
same finite determinant/inverse calculation yields constants c_D,
c_Dq and an observation constant C_Dobs such that

 ||A_D,τ-A_D,0||≤c_D τ T_1,
 ||Obs(U_ΞτD*-U_D*)||Yplus≤C_Dfor τ,
 ||q_ΞτD*∘Ξ_τ-q_D*||C1≤C_Dq τ T_6,                   (9.1)

provided K_D*c_DτT_1≤1/4 and τT_6 lies in the fixed D* collar
regularity ball. One explicit forward constant is
C_Dfor=(4/3) C_Dobs K_D*² c_D T_1||ℓ_p,D*||.
The inverse is ≤(4/3)K_D*. The conormal constant is obtained by
the H⁴ difference equation (5.10) now on the complete inner
collars, the actual H¹ inverse K_D*, and the scalar normal formula.
No channel-local or exterior-only inverse substitutes for K_D*.

Use the Fermi-map/separated-pair argument of §5 for this fixed
compact smooth ∂D*. It supplies ε_Dgeo>0 such that
τT_2<ε_Dgeo retains reach ≥r_D*/2. Make the map bi-Lipschitz with
singular values in (3/4,5/4); each marked tube contains a physical
image of its reference core and keeps a radius lower bound ≥c_D*/2
after reducing the parameter using the finite tube charts. All
normal, physical-area, inverse and regraph costs follow from (5.1)
and (5.11) with the actual T_j and are ≤C_D,j τ for each fixed j.
The actual derivative of the residual is the correct inner term
+Obs E_D(q_D f_D), with f_D the current normal component of H_D.

Select a positive τ_bar by the finite intersection of

 τ_bar T_1<1/4, K_D*c_D τ_bar T_1<1/4,
 τ_bar T_6<ε_Dreg, τ_bar T_2<ε_Dgeo,
 C_Dq τ_bar T_6<ε_q/2, τ_bar<δ/128,
 C_Dfor τ_bar<μ e_b/16,                               (9.2)

and the finitely many strict geometric/reserve slack margins of
this state, divided by their finite Lipschitz constants. These
margins are positive by §7.2; in particular e_b<e_*/4, the gap is
>15δ/16, both coordinate reserves have fixed positive slack, and
the angle is ≥η/2. No threshold requires reducing h* or changing
the profile. All costs of this actual inner motion are retained;
τ_bar can be extremely small but is strictly positive.

For 0≤τ≤τ_bar, V_b is unchanged and the residual changes by
≤μ e_b/16. Consequently
e_τ≤(1+μ/16)e_b<e_*, e_τ≥(1-μ/16)e_b>0, and its angle is at
least (η/2-μ/16)/(1+μ/16)>μ. The explicit slack and (9.2) preserve
every other SAME C predicate. Its path residual maximum is
≤(1+μ/16)e_b, and its finite geometric/field costs are those
above. Thus these are actual eligible full-inner controls with a
paid original-e_b budget, not unused coordinate directions.

The accepted seed has an exposed open subset of Γδ away from its
finite mouths, where its boundary and material normal coincide with
those of Cδ. For any τ>0 the outward normal graph contains material
at positive outward distance less than τ from this patch. Such points
lie outside closure Cδ. Since C_t⊂Cδ for every t∈[δ,2δ],

 Ξ_τ(D*) is not contained in C_t for any t∈[δ,2δ].       (9.3)

This releases the precise old-housing containment predicate along
a paid eligible path. It is not a macroscopic escape theorem for
every nonzero-field region. The fixed-B escape obligation would
remain for a proposed fixed-B iteration; this is an availability
check for a moving-B architecture, not that alternative architecture.
Here Γδ and [δ,2δ] refer to this round's NEW initial gap. No equality
with the frozen R27/R28 gap or h is asserted. The outer old-patch
test below uses the same B0 for every such gap, so its noninclusion
does not depend on identifying those initial instances.

### 9.2. Which whole-class inclusions are proved and which are not

R28's excluded operational family E had, in particular, a nonempty
open old-outer patch O⊂Σ retained in ∂B', together with its stated
retained-housing or small-inner-tube predicates. Native 9777 supplies
outer analyticity at an exact strictly nested equal-data endpoint;
R28's additional torus-polynomial/housing arguments are author work.
We do not build the present proof on those unverified arguments.
The screen here is against their PRECISE declared predicates.

For our first output the new outer surface has unique normal height
a f over Σ, a>0. An old open patch would force f=0 on an open
subset, contradicting §4. Therefore this actual qualified accessible
output is outside E. In particular C is not a subset of E, and the
admitted controls from the qualified initial state are not all
confined to E. The proof is not just that the coordinate envelope
has an unrelated point outside E. The extra admissible inner motion
in §9.1 also disproves confinement of C to the stated retained
housing predicate, including every depth t∈[δ,2δ].

The old permanently supported outer rule plus retained-housing
operations still lies in R28's declared E at its author scope; this
round replaces that actual rule before qualification. A fixed-C6
neighborhood here is a finite estimation guard, not a declaration
that all later permitted geometry must remain inside a root-free
set. The broader G is not itself claimed eligible by definition:
the actual initial, output and the small full-inner branch were
tested against C with costs. No additional receiving controller is
used or promised to establish this first return.

The separate continued-housing exclusion requires the new actual
W_B' on its whole specified continuation domain and a retained
analytic housing/thin-layer configuration. No such representation
is used here. It cannot be inferred from merely writing analytic
b=a f. The eligible inner states in (9.3) also violate that old
retained-housing containment. If a later source controller needs
such a continuation, its entire branch and price must be paid then.

No assertion C⊂E_other is proved for another exclusion. Native
sphere/prolate facts c9b870abbc056ca4 and 536348d713ad1b11 do not cover this
genus-one outer reference by their stated geometry. The general
reference-transfer fact f0504a2b98a31670 requires its separate
complete nonzero-component condition (W) and response neighborhood;
these are not certified for this toroidal family. The capacity
transfer fact 5b96de983e82c56b requires a nonempty excluded reference
pair and its quantitative closed-symmetric-difference capacity bound;
neither is supplied here. Absence of those certificates is not a
proof that an exact endpoint exists. The native finite-endpoint
source floor remains valid for its original fixed-B source box,
but is not a floor for the moving-B physical residual used here.

The claimed result is finite first reuse with all the preceding costs
and class tests. Correctness is determined only by the native whole
verification; the main agent retains the task's H-scope classification.
No general invariant all-C update, infinite positive-scale limiting path,
or exact distinct equal-FF4 pair is concluded.

## intuition
One once-selected real global outer profile is positively coupled to the actual original residual. A complete fixed outer inverse gives uniform second-order response and new-response drift prices before the finite source design and positive scale. A finite damped outer step preserves identical actual input tests at its first output; separate full-inner freedom is priced with the complete inner inverse. No invariant iteration or exact pair is claimed.

 succeeded in 0ms:
# 当前明确补位命令 — replenish24-20261023T124005Z

用户原文：让 main 尽快安排后继任务，尽量维持约24个实际运行的研究角色，助手和工人比例自行安排。充分利用已有成果，避免重复研究。

同一当前Goal/线程恢复，旧替换确认已取消，禁止新建或替换Goal。当前本地登录账号和原模型、健康工人、单verifier、旧Goal与二维保护保持。main自主选择不等比例，接收完整返回后原生补派不同后继；实际研究工具活动与PID分别核对。MAIN_ACK写本材料包；不把计划、已返回、失败或核验服务计作运行研究。此次故障为main认证刷新停滞，不是数学失败。

# 当前账号与认证恢复命令 — 2026-10-23 11:46 UTC

用户已切换本地登录账号；当前本地账号替代旧“原账号”字样，不回退。模型/同一Goal/二维/旧Goal保护不变。六助手sub65/70/72/77/78/80的11:41启动因401缺认证失败，sub74另在11:47因缓存账号认证失败中断，均非自然研究完成。七者已在原home同任务恢复并确认成功工具调用。main核对无重复进程，在相同home用字节不变原任务原生重试，保留全部失败日志，不读取输出token，不重启健康main/工人。以新日志实际研究工具活动确认恢复，不凭启动PID。详细任务自有AUTH_RECOVERY_20261023T1146.json；目标仍约24实际研究角色。

# 当前资源命令 — DOUBLE_AGAIN_FLEXIBLE_CAPACITY_20261023T103738Z

用户原话：我建议再双倍投入，工人助手数量不一定要相等，自己分配。

同一当前三维Goal立即把旧约12研究角色提高到约24实际角色；main初始选择8证明工人+16原生助手，动态调整而不要求相等。保留R32唯一gate、deepR4和健康在途助手；四份完整自然报告已接收后补派。MAIN_ACK及实际PID写parallel24材料目录。旧约6/12建议被取代；二维、旧Goal、原模型账户、单verifier和原精确目标不变。无新Goal/deadline/tokenbudget/发布。

# 当前资源命令 — DOUBLE_RESEARCH_CAPACITY_20261023T084318Z

用户原话：我希望加大投入。比如双倍的助手和工人。

立即在同一当前三维 Goal 01a164e4-53c6-7d53-bb49-b5b5923e9447 内，将旧约3工人+3助手提高到约6工人+6原生 pharos sub 助手，约12名实际研究角色，动态补位。main自主分配不同有效问题、保留健康在途工作，完成返回先接收再复用home；不重复启动。该条取代本任务下方所有约六研究角色的旧建议。唯一verifier、原模型账户、二维暂停、旧Goal及冻结工作保护均保持，无新deadline/tokenbudget，无对外发布。材料parallel12-20261023T084318Z的HANDOFF/USER_REQUEST/POLICY已完整读，实际名单与启动/待启动证据写该目录MAIN_ACK.json。数学任务和正确性门槛未改。

# 2026-10-23 同一任务恢复与进展问答

最新逐字指令已追加INSTRUCTIONS。按指定HANDOFF接收完整返回、写本任务PROGRESS_20261023.md并继续同一长期Goal；不是新目标、会话、模型或预算。旧Goal及二维保持原状。容量停滞不当数学否定。下方2026-10-22任务继续控制研究。

2026-10-23 04:42UTC 状态更新（数学记录，不是新增人类命令）：R22的完整R23消费者已获原生接受affc6ad13adab66d，correct/0critical/0gaps；同一正h两次原始完整残差固定比例净改善9/31、3/7以及完整有限路径费用和真实q图已核验。外壁在该路径固定，不能扩成任意双壁统一预算。H独立完整输入资格及首次真实再入、精确端点仍未完成。N50/R39/R21保持AUTHOR；N51完整返回也为AUTHOR：实际目标的局部h一致价格/相对范数有新候选，两种明确上证书仍不可付，不是最优价格下界。现N52攻实际孔口/背景参数导数，R24攻有限控制器首次资格，R40攻实际全壁族与同阶几何；不强迫未用相位价格，也不把第一次H偷换为永久不变迭代。

05:08UTC 数学范围校正（非新命令）：R24新局部完整输入/首次模块再入候选已全读并获whole独立无实质gap意见，仍AUTHOR5290a127cb976f86；不是完整H。任务3.2/4.1有限几何逃逸要求一直有效，先前line104-only清单不完整，现明确纠正。独立scope意见GM7c658be79465b3e5与whole意见GMd2509cd536ae2a63均保此边界。R25已接实际outer普通目标耦合首probe，N52/R40继续；新事件checkpoint0505，控制05:34:10、宏审06:34:10锚不变。

# 当前最高指令：PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022（2026-10-22T18:33:48Z）

本次人类明确启动仅属本任务的全新三维 Goal，接续当前项目历史；旧 Goals、二维与其他任务保持暂停。完整命令已逐字追加 INSTRUCTIONS.md。固定任务在 materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md，SHA-256 d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5。

第一承重 H 必须在同一有限设计、正尺度、原平面波实际 pair 和同一参数表上，完成未经增误差预处理的完整残差固定比例净改善、完整实际双壁几何/物理响应费用与第一次真实再入。优先先筛几何可达性，再攻 actual-target price；普通控制允许必须活动的完整内外壁。N48 任意微小下降、弱稠密、R18 增阶输出都不等于 H。最终仅原题精确合法不同 CB 反例与完整独立接受依赖可完成本 Goal；中间均 CHECKPOINT。当前任务无固定研究截止或新 token budget，动态约六研究角色、一个原生 gate；主线程自主分配，不全表重启，不碰受保护 control/main/R008/PR91/冻结件。

Papers the expert named (new): Rüland–Salo, Quantitative Runge Approximation and Inverse Problems, Theorems 2–3, https://users.jyu.fi/~salomi/pub/Classical_Runge_L12.pdf ; 检验较大已付域上的真实目标相对控制能否改善真实 outgoing/restricted-real-control 价格。已由 sub66 获取到 literature/papers/Classical_Runge_L12.pdf/.txt，读 pp1–8 与证明；main 读完整适用报告及原文定理2–3/核心证明片段。准确范围见本任务 RUNGE_PRICE_ADVICE.md，不直接移植原 bounded nonresonant 定理。

Do not cite / superseded (new): 本任务 diagnostics、A42、N48、R36/R37 均保持 AUTHOR_RESEARCH，未 native 接受不可当事实；旧暂停命令只对本新激活三维任务被替代，其余保护保持。

本任务主观察定义已在 activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md 第2条冻结（18:56UTC，尚未资格化任何H实例）：50/k到52/k完整外环带的H²加全FF4的H²(S²)，大域46/k到54/k，初始probe路径支持在44/k内。数学费用/再入必须回到同一定义，不把不同草稿范数直接粘接。此为已派同一任务的接口明确，不是新route或数学接受；若几何类不适合，须先报告精确缺口再共同修改。

以下为历史方向记录；与本段冲突的暂停/配额/阶段截止不控制本激活。

# 历史最高指令：归档后暂停；现处于 DRAIN

用户原话：“目前所有结果在仓库里更新，并告诉我位置。”“完成后暂停所有任务。”完整转达追加INSTRUCTIONS，材料materials/archive-pause-20261022t105343z/POLICY.json已全文读。

从现在起不补派、不新gate、不自动续轮、不为收尾修复。此条覆盖下面所有动态约六/持续补接/高强度指令。ops负责上传验证；main只保存当前数学与可恢复检查点，核对公开状态。收到ops“上传已验证完成”后，原生Goal必须PAUSED而非complete/blocked，写PAUSE_READY，由ops停确认归属的角色/服务。未收到前Goal保持active但只做收尾，不研究扩张。二维停止，原题未解，模型账号/事实图不改。恢复须人类明确授权。

A49整包N47预检在此指令前刚开始，未提交nativegate；为落实禁新gate已经原生force停止并保留全部公共稿。N48与R2A20请求本轮结束后自然停止；三个在途helper按各自原任务一次返回，不续派。所有中断/未验准确保留。


# DRAIN自然返回：N48完整作者稿

main完整读worker_report/stage11n/20261022T105705Z.md、actual_step_n48/S.md及RESULT.md。新完整AUTHOR aa3fb4b0dd8e6d90声称一次真实双体强残差下降；||R_new-(1-theta)R||out<=theta||R||out/2，沿N37实际theta_N=m_N>0序列。原unitp/全CB/完整FF4保留，实际outer q_o-Q误差先由O(t²)对R>=c_Lt支付，移动外壁Eulerian延拓与新正工作域内部另证，fixedpositiveh实际受限adjoint选择和全mixedTaylor不借N47极限结果。零limit也由独立R下界处理。

这不是native接受，尚无整包独立意见，main不冒称读过整P。无successive再入域/新target费用/不滞留/可求和/宽度/精确pair结论。按人类暂停指令不安排整读、gate、修复或后继。N48已自然停止，源及完整稿全部保留；未验不能当已确立，也不能因暂停说数学不成立。

恢复后只有人类授权才能审查这个WHOLE对象；重点为实际移动outerdomain与强残差组装，不只挑某个误差引理审。原题依旧开放。

---

# 18:38状态询问：不改变当前研究指令

人类逐字“看看最新进展，我们在正轨上吗？”已追加INSTRUCTIONS。按17:31基线报告R35/R18新接受及实际失败；0344不重复计功。N47/R36/R19整包独立无所见实质缺口意见于当前自然边界全部main读，仍是AUTHOR，不是fact。本问答不另派证明/审核/上传；既有动态约六自主补接、单gate、原模型账号、二维停止和复盘锚不变。报告human_report/ON_TRACK_PROGRESS_20261022_1838.md。

---

# 新接受R18：独立移动输入球的完整物理单步

R18 entireaa9b6ba2ea9d515f，actualrun20261022T101630Z_b318ea0a53a6 correct0critical0gaps；main whole nativeS/terminal/独立意见读，完整freshS/P与原作者仅末LF差异绑定，GM6c7f50be7575887c。ONE固定positiveh实际体/完整inverse，独立Gevrey-s base和profile球、实际面积mean0、全小指定epsilon/双符号/wholecomplexcollar+complexFF4，固定positive s_plus输出宽、实际regraph/topology/qzero均已验。finiteR40Lambda/fullmixed和旧norm错误在新完整证明内部支付；旧R16wrong/R17gap不被改写。

正则性物理单步子路线substantial progress；常数依赖fixedbody/h/design，s_plus>s非同阶selfmap。没有actualtargetprice、跨design可行预算、下一真实残差律或收敛。N48仍保护其fixedh N37在途proof，不为新fact打断；后续使用须精确输入ball/realarea/支持与观察域核对。A48正自然绑定报告，gate已终止，无第二gate授权。其他N47/R36/R19候选仍author/whole读，R37新fixedknobs消费者未完成。整体方向有据但原题strictpair开放。
下一10:45:31control/14:15:31macro不重置；完整报告和承重变化在事件snapshot纳入，旧checkpoint不改。

---

# R19自然返回：实际源余量有完整定量作者候选，物理共同预算仍未付

main完整读102524自然报告，GM08bb220a40296c9c。AUTHOR11ee2863e7b94db7声称在原positive n×n三profile族、s=2π/n，frozengrid观察导数下beta~s^-1、phasegradient固定正极限，完整curvedkernel/realrow扰动均计价。最终Q_new<=CYs²（删除一farrow后不保指数精度），反馈e=s³/k，lambda~s²、r~s³、annulus~s5，physicalchart尺寸O(s6/k)含cs9/k盘。所有只是作者级；sub62 whole独立读，不gate。

真正未付为物理e_nu,n(h)<=c s17、d_ap,n(h)M_nu,n(h)<=c s20等共同h(n)模量及routing/6geometriccontrol/receiver/actualtarget/Gevrey费用。固定n最终可取h不等jointprice。此源子路线有潜在modest/substantial作者进展，但尚无接受成本/终点。当前R19自然收束由whole读承接，其他A48/N48/R37/sub61/sub63保留，准确六份看STATE。main另存39397726ed3be6ea“高频正权重再分配是否降低farrow删除偏差”的未派发假设；没有启动新任务，也不把它或现有proof当结论。旧jointdesign止损不重置。

---

# 宏审自然返回后：N48实际强残差步与R37固定原参数预算

main完整读N47自然101459报告和全S、R36自然101720报告、sub63整个架构意见及sub62整个固定旋钮适用卡。N47作者91e5已付声称的实际正工作域，sub61 whole；R36作者aaf41已算额外-VL^-1H(K)/4与共同drift，sub63 whole，H(K)=0实际positive tensor可行性未知。直接把N37贴retunedbudget的拼接停止，不宣布moment无解。N48新实际UNRETUNED固定positiveh双体强残差步，保真实outer q_B/Q_h差和下一域；区别已接受710 L2K下降，不重复旧例子、不需免费跨m预算，亦不推迭代。

sub62精确wholeacceptedR35P适用卡支持新的fixedknobs问题：prebranch(f,s)product实际receiver/load/Gram/Schur导数和positiveGram已付，s=0可作为新物理family候选。R2B37完整TASK在R36自然报告读后nativeassign/cmp/start；证明全fixedu map/C3/全Taylor及varyingrealM，不能只把旧S5改名。当前untested，不替R36或N47做正确性结论。R19继续source，A48solewholeR18 actualrun101630在途未accepted。

宏审1022已发布不改；本次自然交接记录当前方向，下一10:45:31control/14:15:31macro不重置。准确当前六份以STATE现查为准，旧childPID筛选不能代表新round/helper。

---

# 10:15既定宏审：继续有界同设计连接，整壁收敛尚无证书

本次是原四小时锚点宏审，不由人类状态问答另设。主方向仍人类授权的严格原题CB反例；原模型账号、动态约六、单gate、二维停止不变。所有36关键条目/历史正面范围继承，原PROBLEM未改。

**整体C路线评为modest but real progress；精确整壁消费者仍lack of progress。** 这两个判断不矛盾。近两小时0344付同一合法有限体上的强seed与EXPOSED相位入口，edd0edcc980e8fcc付一固定设计局部完整同步调谐C3预算，分别在源入口和forward子路线构成substantial progress。它们都解决真实非平凡接口，不是条件重述；但尚无actualfulltarget可支付修正或残差下降律，不能按模块数提高原题成功预期。

**与上个宏审比较。** 06:15时N37固定body/profile机制、初始同体seed正面正在落实，费用受埋藏cap与通用全逆束缚。现N37/be009/0344/R35均保完整原源/核/同根范围，R35从两个局部传输因子取得新前向预算；N41旧成本稿被原生拒绝，修订仍作者，不能用作不可能性。旧cap-only/弱传播/高CS直接selfmap/fixedouter bounded支持逆止损已执行。变化是找到可用暴露输入及实际局部预算，尚没有终点闭合。

**实际控制与范围。** N46完整endpointadjoint和实际scalarcorrectedtarget TRACE兼容/固定m h-independent profile选择为作者modest but real；原Y升级因真实continuation域不够而bounded failure。全对象无gap意见只是advice。N47完整101459报告和S已main全读：作者91e5f30f1a55af92内部支付实际target延拓、内观察面伴随与全annulus守恒pairing、positivecomplexwork及fullFF4选择；非零target用同profiles/价格只一致h，零分支absoluteo1。原Y失败不改；现sub61 whole读，尚非fact。N48新有界实际双体强残差阻尼步，保实际outer q_B与Q_h差、所有物理mixed项/真实下一域，不借retuned预算，未试成。R36完整101720自然报告main全读：AUTHOR aaf41e13aec2cb9c已算真实retuned算子为原imaginary项减V L^-1 H(K)/4；选λK0±Lr带共同drift。其完整uniformkernel/物理sequence/成本与Vinjectivity待whole读，不是fact。puresigned方向还须实际positive tensor同时满足div(KJ)=±r和H(K)=0；未声称H非零或不可行。直接贴N37到R35的旧拼接停止，剩余是明确新moment接口。main新fixedknobs筛查cd6429c012193d40检验R35 prebranch product估计能否支持原u_h不变的forwardmap；当前untested，不能免费把它当推论。两条用于比较真实映射选择，不重复派证。

**正则性与费用。** R18 movingbase/profile完整指定epsilon响应、R16整范数修订均获whole no-gap ADVICE，仍未accepted；A48只负责完整R18首次gate预检。R18输出s_plus>s，fullinverse/design/h依赖在；即使接受也不付inputreset/actualprice。跨设计源卡证明了“尚无证书”的精确位置，R19只测实际原子法导/相位/chart量化，不推全联合成本。seedforall epsilon先选design，不能换成某个design自己的residual小于r_m/C_m；这个存在性仍是独立全局缺口。

**历史与全局替代。** C049/C050原实际共振、全部三模与六实调谐经准确前件使用；C127完整固定body响应保持原审信用；C093–095一般局部解析双壁逆、同plane远照射和jointdegree/二次残差律是正面基线，当前CB消费者尚不能使用其完整几何出口。一般N/X、C043/C137源预算、knownside/强解析等保持停放记录与原量词；没有新独立原源限制，不因当前C活动量抹掉也不擅自改回U。不存在已证全局不可能性。

**分配和止损决定。** N47自然完整返回后单assign/cmp/start N48实际双体强残差步；R36自然返回后由sub63整个新算子独立读承接，旧工人不恢复旧数学；R19有价值在途保留；A48一次完整R18门禁；sub62只核固定旋钮新适用性；sub63整个宏审意见main已读，现新整读R36；sub61新整读N47。意见明确缺跨m统一率不单独否定fixedh小阻尼一步；实际完整map/domain和目标费用仍须先付。全部角色问题不同，途中完整返回即吸收。若目标域/响应map/cost只被换成新假设，就结束对应具体组合，不无限补条件模块；不再自动第三次缩norm、加腔口模态或重复gate。两种物理map消费者都失败后，须先综合共因再给新路线。R35/0344接受不重置旧止损。

下一control10:45:31UTC；下一macro14:15:31UTC，均继承原锚。自然关键返回提前判断，未返回不强制终止，宏审不是给每项任务新的四小时预算。当前最小终点仍需同一actualfulltarget/实际realcontrols/真实费用/强域更新与可求和C∞几何，或者独立全局存在机制；两者都未有。准确liveness单gatephase见STATE。

---

# 新有界适用性筛查：固定原六旋钮能否直接使用已验前向输入

mainGMcd6429c012193d40。R35已验S7在选retunedbranch之前给独立(f,s)product估计；提出新HYPOTHESIS：在s=0固定原u_h，允许归一实Schur随f变化，完整Gram耗散能否仍给同Y C3，从而与N37/N46的UNRETUNEDmap对齐？目前非推论、非新fact。sub62只读新接受证明的完整承重部分，找精确可迁移接口或首未付估计，不构造证明、不代R36的carrier/common-drift计算。R36有价值在途保护，N47目标域及R19源余量不重复。此依据新已验product输入的独立screen使实际六份恢复；不是为问答/凑数重复任务。当前进展等级untested；若无真实新接口即结束。原10:15:31macro/control与止损保持。

---

# 当前：R35完整同步调谐预算已接受；实际目标的域／映射接口仍未闭合

09:45原控制在自然工具边界收束。人类原题反例、高强度动态约六、单gate、原模型账号、二维停止均不变；状态问答不改变策略。新完整事实edd0edcc980e8fcc（R35，run094059，correct0critical0gaps）与0344暴露seed均保留准确范围。main完整自然095309报告、native S、terminal及whole意见已读，fresh整个S/P只单末LF差异绑定；不继承作者/助手全部P阅读。

**前向预算子路线：substantial progress。** R35在一冻结be009设计、远离全部嘴/管/腔/调谐支撑的暴露片上，给h-independent C2形变球，真实六调谐增量和前三导数O(t_h²)，完整原O_eta/FF4的C3和cubic余项，gapδ/2。精确两侧Schur配对两个局部O(t_h)因子，完整complement/原p/Gram/receiver都保留。它真正去掉该局部通道的通用指数前向损失；不付targetinverse、retuned signedphase、跨design费用、zero persistence或第二整壁。

**实际目标子路线：modest but real作者认识，原fullY任务bounded failure。** N46完整093304报告main全读。294985fb2b6600fd以完整三列与原load建立UNRETUNED singularlimit的endpointadjoint、H1/2迹annihilator，并内部证明实际canonical scalarcorrectedtarget满足该迹相容；非零极限目标有fixeddesign/h-independent平滑控制选择。零目标分支只有absolute o(1)。但R2B33真实延拓只到小collar，原seedY向内δ/4，不能免费升级；auxiliary pointsource只否定genericupgrade，非实际pair。旧fullY消费者在这个接口停止，未宣布actualcontinuationfalse。

明确选择N47的辅助范数：在ACTUALtarget有延拓的区域内先固定一个正complex工作collar和更内观察面，保完整FF4，要求内部支付目标延拓/相容/控制/强域传递。这是新有界consumer，不是N46原Y成功或改变PROBLEM；若仍只条件性延拓便结束，不自动第三次缩norm。retuned与unretunedmap尚不能混用，R36独立承担完整actualretuned phase响应。跨设计的实际atomic source/phase/chart余量由R19承担，不能用正Gram或连续q_W替代。

R18整篇独立意见main全读：完整movingbase/profile球上全小指定epsilon物理响应，内部finitecalculus/R40Lambda及norm修正未见实质gap，仍AUTHOR1d0f5a6336c952f0。R16整修0bb5939a0c9f7a2b也获whole无gap ADVICE，main全卡读；旧R16wrong与R17gap不变。A48承担完整R18首次门禁，区别R16孤立修补、无重复gate；不另审R16以堆模块。Gevrey子路线目前modest but real作者推进，outputorder/width/reset价格和actualnexttarget没有闭合。

当前分配：N47实际目标workingcollar；R36同步调谐signedphase；R19atomic source跨设计余量；A48整个movingGevrey首次门禁；sub62整个N46正面及failure独立读；sub63为原18:15宏审独立比较四个映射的同设计相容和具体止损（非新证明）。sub61完整R16阅读已结束。任务先完整报告/卡读后单独native启动，不恢复旧数学，不把dispatch计进展。

原题终点仍lack of progress：尚无同一actualfulltarget的可支付实内外修正或精确收敛pair；新前向预算值得使用但不使缺口成为例行估计。原N/X与known-side、C043/C137及全部Rethlas信用保持，人类focus停放而非数学死亡。C093–095的真实双壁逆、原plane有限远照射和jointdegree/实际二次残差律为正面基线；当前尚未付CB里的对应闭合。

旧球目标、弱插值/三球费用拼接、高阶直接selfmap、fixedouter bounded-supportinverse及N46旧Y升级均保留明确止损。下一原control及macro同为10:15:31UTC（香港18:15:31），不重置。决定证据是同一实际映射与target/domain/cost相接，或证明当前具体组合失败；候选/新派工/待门禁都不是收敛证书。准确活进程仅见STATE。

10:05自然返回补充：sub62整个N46阅读main全文吸收，whole无实质gap仅ADVICE；TRACE正面与原Y失败均保留，未新gate。当前实际五份，sub62不计live。约六为动态建议；在N47/R36完整交付前不派重复证明或第二份同对象阅读来补整数。sub63独立宏审意见与四个workers继续。

---

# 09:28人类状态与路线评估：不改策略

用户逐字：“看看最新进展，我们在正轨上吗？”已append-only登记INSTRUCTIONS。按实际接受、作者候选、拒绝和完整返回回答human_report/ON_TRACK_PROGRESS_20261022_1728.md；方向合理与已有收敛证书严格分开。本次不是新战略／预算／截止／proof派工／上传或重复审核授权。既有自主高强度三维反例、动态约六、单gate、模型账号／原题、二维停止以及09:45:31control/10:15:31macro原锚保持。原C093–095信用和具体失败止损继续。

---

# 当前：暴露同体种子已接受，真实目标与同步调谐消费者接续

09:15控制／事件综合。人类原题反例、高强度动态约六、单gate、原模型账号及二维停止均不变；本次状态问答不新增方向。完整暴露seed0344a2af43a272ae已原生correct0critical0gaps，实际run084200，main完整S/terminal/N45自然085411报告读，完整S/P与提交仅单末LF差异绑定。原34关键条目全部继承，新第35项；A36closure、N37fixedbody/profile、be009buriedseed及全部Rethlas正面信用保持。不存在第二整壁或原题pair。

新事实解决的是同一实际合法有限体上强小残差与EXPOSED横截qzero/相位annulus同时存在；先选有限设计再取同一小positiveh，λ/r/路线常数依赖design。源beta条件与曲壁全核、真实同根trace传递已付，不是选自由入射；没有jointdesign残差/成本率。fixeddesign源输入为substantial progress，原题终点仍lack of progress，不能按新增节点判断近乎完成。

R35完整AUTHOR3b40def940d3f9b1及085715自然报告已main全读：一冻结设计/分离普通暴露支撑的h-independent C2球，真实六调谐差和3导数O(t_h²)、完整sameY C3及cubic余项，gapδ/2；全Schur/完整complement/源/receiver自洽保留。其作者级新机制是两次传输相抵消完整resonant放大，modest but real候选推进，不是targetinverse。sub61整篇独立读，未gate。
R18完整AUTHOR1d0f5a6336c952f0及085843自然报告已main全读：独立movingGevrey-s base/profile球上所有小指定epsilon的完整双向响应、common s_plus正宽与geometry；实际有限参数calculus/R40Lambda及全部范数修正内部支付的声称。modest but real作者候选，sub62 whole读；无accepteduniform、更无output回原inputorder。R16实际wrong1critical/0gaps和R17wholegap保持，不能摘未批评部分为真。

sub63强target卡全文吸收：整个内域对接和M<=CB e在AUTHOR范围有用，不再借旧弱迹插值否定；incoming/Gevrey价格支路依赖已拒绝R16，GM99b80d0cead15814明确纠正，B_G<=C_(m,h,kappa)e仍是条件证书。sub61升阶卡全文吸收：同域范数reset有真实factorial-sup价格，须分付physicalordergap与resetgap；实际epsilon=theta*B、完整混合/新目标/正域/累计几何未付，不是Newton或globalimpossibility。

实际新分工的数学理由：N46在新accepted exposed输入上核fixeddesign h-limit ACTUAL scalarcorrectedtarget的全反馈相容和uniformselectionprice，不再普通dense；R2B36直接核ACTUAL retuned map的完整signedphase/finitecolumns，不能把R35便宜budget装在N37unretuned方向上。sub61读R35全包、sub62读R18全包；sub63新筛查跨精度design的beta/phasegradient/chartreserve，区别N46 fixedm。A44修复任务的round45遇真实modelcapacity中断、无新自然报告；原生SAME TASK继续round46，非新派工/报告门禁绕过，不更换modelaccount。r2a18自然完成后由whole阅读承接，不重跑旧数学。新派工untested，不计进展；无新gate。

首独立缺口仍为同一actualtarget的有费用真实inner+outer控制，含相位/零点可除性/源反馈。其后是同design残差与controlwidth/geometry/fullTaylor共同可行，再是下一ACTUAL强目标和收敛全壁。旧球目标、弱插值传播拼接、高CS selfmap、fixedouter bounded supportinverse具体止损保持；一般N/X独立源限制按人类focus停放而非数学死亡，返回需新独立source，不重演旧模块。

下一原control09:45:31UTC，macro10:15:31UTC；完整返回/承重失败提前比较。原12:00和14:15止损已执行，不因作者候选重置。准确liveness见STATE，不以路线分工代活进程。以下旧pending/分工均历史，被本节覆盖。

---

# 08:45控制完成

全路线及实际六研究复核完成，任务保留且明确边界；唯一wholeexposedseed run084200在途，未接受。R16wrong/R17wholegap保持。下一原control09:15:31UTC、macro10:15:31UTC；关键完整返回提前处理。控制记录control/launch-20261021/CONTROL_BEAT_0845.md。

---

# 08:43完整阅读返回：R17的定量证书仍有具体缺口

sub61整个R17意见main全文读：WHOLE_OBJECT_SUBSTANTIVE_GAP_ADVICE_ONLY，原P1.4同样漏输出分量因子；扩大常数一句没有明示修好所印pair规则。没有native R17 verdict，也不反驳定性存在，不能把其余片段当通过。旧07019/意见冻结；不另派重复fixedbody修补，A45完整R16修复与R2A18自身完整movingbase证明各须付真实范数。GMd7ff4e0892cdab39记录准确结论。

sub61自然释放后新有界架构任务只核Gevrey增阶能否支付固定正宽重置及其真实代价，区别旧乘性宽度塌缩；不得免费令epsilon小于实际目标/控制成本，不证明抽象迭代。r2a18物理PDE、r2b35特定retunedforward、sub63实际target供应不重复。n45唯一wholeexposedseed gate保护，模型账号/二维停止/原08:45控制和10:15宏审不变。这个新计划未测试，不能算数学进展。

---

# 08:34自然交接：两个完整正面候选与定量修复

N44完整082446自然报告已main全文读，R16 wrong/1critical/0gaps终态全部绑定；无接受片段。R2B34完整S及sub62整个独立意见已main读，无实质缺口仅advice。唯一下一gate由n45承担整个原4dff1543e6c01f2d exposedseed，不重复be009，不缩小结论。a44任务完整修复R16范数和全部运输预算；其首执行round44因模型capacity在数学工作前退出，原生同模型自动恢复为实际round45，TASK未改，无旧数学重演或私有修改。只在新round确认后请求自然报告边界停止。原N41修订f8f418c363835203暂存待后续完整判断，不挤占当前正面物理输入的唯一gate。

当前有用六份为stage11a round45(R16整稿修复)、stage11n round45(整个exposedseed唯一gate)、r2a18(movingbase全响应)、r2b35(局部同步调谐全非线性预算)、sub61(整个R17独立读)、sub63(实际强target供应接口)。sub62已完成不计live。全部报告先读、新TASK单assign/cmp/start；没有为状态问答额外gate，门禁依据是完整新承重候选及全独立阅读。

R17固定base全小epsilon是作者级modest but real单步进展，未native；R16的critical转换错误在后继内证中须单独排查。A42整篇无gap意见仍非fact，其普通暴露q只有统一上界/有限极限，不是处处非零。R2B34同体exposedzero虽有全阅读支持仍非fact，没有廉价控制或第二整壁。首独立缺口仍是同一actualtarget的有费用实内外控制，再是共同误差/几何/余项预算和收敛终点。原题lack of progress不因模块/角色数量改变，原历史信用不减。

08:15控制已完成，下一08:45:31UTC、macro10:15:31UTC及所有原止损保持；2D停止。精确进程和gate阶段只看STATE。

---

# 当前08:15控制与R16实际拒绝（08:24更新）

R16 whole run20261022T080054Z_4f01f5c85aea已WRONG/1critical/0gaps，main完整terminal已读，N44正在自然绑定/报告。P(14)从induced ell1 tensor pair到分量范数求和漏输出维数，反例v=((1+x)/2,(1-x)/2)有pair(1,1)而norm2+r；后续C_Z/transport预算未获支持。原no-gap意见不能覆盖原生拒绝，不否定定性Gevrey，不影响A36/N37/be009。准确公开note R2A16_ACTUAL_NATIVE_REJECTION_0821.md和GMd2220f57a869c98a；所有后继仍须在自身完整证明中支付实际范数，修复建议非接受。旧packet/意见不改写，无重复gate。

R17完整作者07019ccdd80a48a8及081122报告main全读：固定实际body/解析保护片、独立Gevrey-s profile球、s<s_plus，对EVERY sufficientlysmall epsilon以N约log(1/epsilon)^s、t=sqrt(epsilon N)实现全X指定双向响应，完整形变Gevrey-s_plus正宽范数<=C lambda epsilon^alpha(alpha<1/2)。新完整补偿及ordergap预算为AUTHOR modest but real单步推进，未native；不是movingbase/可迭代/费用已付。sub61 whole独立读，须核上述范数转换是否在其独立内证中出现，不能预判全稿错或对。新r2a18独立movingGevrey输入球的统一指定幅度完整物理步骤，必须付全radiative/calculus remainder，不把固定N37或R16候选直接当uniform。

A42 whole独立意见main全文已读，无实质gap仅advice。order-one q是有限极限/上界，不是逐点非零下界；所有原fixedsupport/fixedouter/paidretuning限定保留。R2B34暴露seed完整候选仍sub62 whole读；r2b35全局部同步调谐非线性budget新probe继续，sub63 actualstrongtarget供应接口继续。原N/X/强解析/原源预算及R019双壁inverse/同plane照射/jointdegree信用保留，人类反例focus不变。

全局：原题整壁仍lack of progress；R17单步与R2B34源输入最多作者modest but real，不能用更多模块替代actualtarget可达/成本和收敛。旧失败组合及固定外目标支撑方案止损保持，R16定量错误须完整修补而非假装局部regularity已accepted。当前n44/r2a18/r2b35/sub61/sub62/sub63；实际父模型进程见STATE。下一原control08:45:31UTC，macro10:15:31UTC，关键返回提前消费；模型账号/Goal/2D停止不变。

---

# 08:13自然返回状态覆盖

方向不变。A43完整N41依赖修补和R2B34同体暴露零点seed均AUTHOR自然完成；旧N41wrong保持，未新gate。当前n44唯一whole R16 gate、r2a17两阶物理步骤、r2b35新局部同步调谐非线性费用、sub61 wholeA42、sub62 wholeR2B34、sub63强target/Gevrey供应接口。torus延拓来源没有实际不可去性证书，已结束而非证明成功。原题/模型账号/单gate/二维停止保持。下一08:15:31控制、macro10:15:31；准确范围ROUTES顶，运行只看STATE。

---

# 当前状态问答与07:45控制（方向不变）

用户逐字：“看看最新进展，暴露材料壁的真实响应和误差与控制成本的比较有没有突破？整张零边界的精确闭合现在主要卡在哪里？”已追加INSTRUCTIONS，是状态问答，不改配置或数学目标。回答在human_report/EXPOSED_WALL_COST_PROGRESS_20261022_1539.md。原高强度、严格三维原题反例、动态约六、模型账号/单gate/止损继续；二维停止。

当前覆盖旧pending：N41完整gate已wrong/0critical/3gaps，无成本fact，seed be009保持；A42全作者返回只排固定外目标的局部有界支撑消费者，realouter+inner联合条件未解。R2A16全作者/whole独立无gap已完成但未native，n44整个必要gate与r2a17新物理步骤分开；a43完整N41依赖修补无gate，r2b34同体exposedzero、sub61整读A42、sub63实际torus延拓源核查。逐壁卡消除多余共同h²限制但不消除真实逆费用；jointdesign源筛查无可用共同率已结束。以上全是既有自主研究的自然接续，不因状态报告添证明/审核。

原12:00、14:15及后续具体组合止损已执行。下一原control08:15:31UTC、macro10:15:31UTC，关键返回先判。旧分工和pending文字仅历史；当前准确ROUTES顶与STATE。

---

# 当前状态与07:08人类问答（不改方向）

用户逐字：“看看高强度攻坚后的最新进展，同体环面种子的审核结果出来了吗？整张零边界闭合有没有实质突破？”已append-only登记，是状态问答；不为问答另开proof/gate/upload。当前已授权高强度原题反例、动态约六、原模型账号/单gate/2D停止继续。

07:15控制以新seed accepted be009316fe50f7a8为准，旧AUTHOR状态只作冻结历史。N41完整独立读后n43唯一gate，N42实际phase未判已结束；r2b33相对scalar作者whole no-gap不当接受/收缩。a42普通暴露壁响应、r2b34一已有行同体暴露zero、r2a16 movingGevrey与sub62逐壁安全预算/sub63联合design源筛查实际接续，完整任务边界见ROUTES顶及STATE。已有6角色中的自然返回及时替换，不凑同义任务。

原组合止损已触发并执行，不等于放弃原题：小残差+方向响应+closure不能自动得到exactpair。下一原control07:45:31UTC、macro10:15:31UTC；有实质返回提前比较。状态报告human_report/HIGH_INTENSITY_PROGRESS_20261022_1508.md。
---

# 最新明确执行：高强度终点攻坚，保留六个实际在途份额

2026-10-22 06:36UTC记录，用户逐字：“我建议现在进入高强度攻坚。”完整materials/high-intensity-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已读，原话和执行转达append-only登记INSTRUCTIONS。立即在已授权三维原题反例campaign中执行；动态约六actual workers/helpers、main自主机制/派工、及时消费返回并补有用不同后继。不是改原题、增角色预算或放宽终点，不新增模型账号/费用预算，不恢复二维。

当下已运行a41全samebodyseed必要gate前置、n42同设计加入完整实外壁后实际相位余项（n41已自然交完整成本障碍并停止受限消费者）、r2b33近零scalar费用、sub61 L2adjointselection、sub62局部Gevrey PDE支持、sub63孔口cell量化来源。保留全部有价值在途与唯一冻结gate，不为此回执另开角色/审核/上传。现有tasks含精确来源、已付部分、真正缺口、兄弟边界及失败停止条件。main综合优先级为同一设计seed→实际response→同尺度费用→完整实零壁，不能靠更多条件模块宣称前进。

A36accepted3079与N37修订accepted91c17995419db195已main原生确认；后者仅固定body/profile的完整双向物理归一响应，原拒绝和成本发散保留，不自动给endpoint。samebodyseed仍AUTHOR、独立整读无gap并非接受。Rethlas原审正面/失败/实际阅读范围准确继承，禁止重复研究或整库重证。

下一既有控制06:45:31UTC（香港14:45:31），下一宏审10:15:31UTC（18:15:31）；完整返回/关键失败先到先判。高强度不顺延失败设计：若实际残差/safe尺度、全余项或独立PDE/选择输入仍无新证，停该具体拼接，不堆腔/口/模态或换名延长。原Goalactive，二维停止。实际回执human_report/HIGH_INTENSITY_ACK_20261022.md，旧并发/方向被后续命令覆盖的历史仅沿革。

06:50实际后继覆盖：n41自然交actualtail指数必要费用候选，n42已新TASK生效。三个helper自然返回全main读后，使用新Murthyprimary启r2a16完整movinglocalGevreyinput；sub61实际exposedphase入口迁移、sub63 N41wholecost独立读，sub62结束不重启。a41/r2b33在途保护，四工人＋两helper。下一control07:15:31、macro10:15:31UTC，均原锚。

---

# 当前执行：三维原题反例，动态约六实际研究角色

用户2026-10-22 12:08香港逐字：“让三维 main 尽快安排后继任务，尽量维持约6个实际运行的研究角色，允许动态调整；重点探索能突破整张零边界闭合缺口的新机制，充分利用 Rethlas 历史，避免重复研究。”完整原话/转达已入INSTRUCTIONS，materials/replenish6-closure-mechanisms-20261022三文件全文已读。这继续覆盖旧main＋2/3C3U/UNIQUENESS_ONLY配置；六是动态建议，角色自然完成后及时启动有用不同后继，不能凑数或只写计划。

保持预先固定k,d、系数恰一原p、完整CB材料/壁/自身外域连通、全复FF4；严格反例主攻不变，二维完全停止。保持原Goal、模型账户、最多一在途native gate、历史信用和准确阅读边界。原审完整Rethlas结果作为高可信基线，不因缺native fact_id否定；新增承重箭头按实际需要gate，不整库重证。C093—095双壁inverse/actual同plane远照射/jointdegree和C127响应/C043-C137原源预算全部保留正面机制及精确范围。

05:37自然返回当前：A36整包accepted3079f11ab880c409保持。N37实际run051406终态wrong/1critical/0gaps：P5精确伪微分输入及一致余项支持，整个候选未接受；不反驳结论、不撤销原审C127。A37 whole独立无gap意见已完成但未native。R2A14作者5590f2fef1ebc3df交一致单步/连续实频/实际chart运输，并交实际高阶C^S非自映射下界；N39作者208a2ff907c5b985交实际target固定正宽延拓及源预算，但同几何common-radius费用指数失败。二者均未接受。实际a39完整N37定向支持修补、n40自适应传播费用有界挑战、r2b32same-body非球seed、sub61非线性架构、sub62全局存在替代、sub63 R2A14完整独立读。05:37:18UTC六实际模型子进程，gate0；运行数只按STATE。旧a35保存、n36/r2a12停放，不恢复未知inverse。没有原题pair。

12:00复盘已完成。05:45控制已完成；下一控制与宏审暨整体止损同06:15:31UTC，保持原锚，不因问答/新gate顺延。自然交付/关键失败提前比较；若只得到单项功能范围/定性dense/固定几何成本而不能支付实际seed及同几何闭合，则停具体组合，不自动加腔/端口/模态。精确回执REPLENISH_SIX_ACK与STATE，最新中文状态NEW_MECHANISM_PROGRESS_20261022_1251.md。

用户12:51“看看这轮三维反例构造的最新进展，新机制有没有实质突破？”是状态问答，已记录并回答，不是改方向或追加gate授权。现有两个依次整包gate由main依据实际新承重候选、完整独立读取安排，非为运维回执或问答新开。二维不恢复，上传已由ops完成不重复。以下旧资源与分工均沿革，不能覆盖本节。

香港13:29用户逐字：“看看最新进展，A36 的审核结果出来了吗？整张零边界闭合的三个缺口有没有进一步突破？”是状态询问，已入INSTRUCTIONS；最新答复human_report/A36_AND_THREE_GAPS_20261022_1329.md。旧13:14快照已更正N37终态。后继来自既有自主动态分配，不因问答增gate。N39等半径证书组合现停放，n40仅检验改变该具体损失的一次新机制，失败不自动续配；R2A14不能作为高阶球上的迭代自映射。

05:54自然接续覆盖上述角色沿革：a39修订N37完整author cb022965b16d67ac已交、S不变、精确fixedbodycalculus/linearphase余项新P，sub63整个独立读，未新gate。R2A14整读为WHOLE_OBJECT_CONCRETE_GAP，P3统一余项未付，不当已得uniform；实际highCS配方失败仍候选。现n40 adaptivecost、r2b32samebodyseed、r2a15 Gevrey局部物理响应新probe、sub61 Gevrey实际控制供应、sub62强残差nestedcollar尺度、sub63 N37修订整读。六actual，gate0，具体STATE。main完整三卡/新报告均读。Gevrey是改变固定代数频率失败的一次新机制，未试不能计进展，也不重置06:15止损。globalminimization无不塌缩/同目标证书不作可用出口。

06:15:31UTC宏审当前决定：A36已验；N37原gate wrong/P5，完整同S修订cb022965b16d67ac经whole独立读后由a40作唯一在途gate，未当接受。r2b32同体torus小残差＋actual q零点作者候选a57548fcb044f7fd在sub63 whole读；n41直接核同体环带共振响应与真实残差。N40 adaptive/retained three-ball product费用仍不够，旧弱误差插值＋传播组合停放；R2A14直接高CS selfmap停放。R2A15已自然返回，fixed球片正面保留但moving-base Gevrey M1缺。后继r2b33只探actual nearseed相对scalar价格；sub61核L2 adjoint-range选择，sub62定向primary Gevrey boundary输入。未试成不能计进展，具体native启动以STATE为准。原题pair未得。下一control06:45:31UTC、macro10:15:31UTC，原12:00与06:15止损已执行，不重置；自然返回先判。用户13:29仅状态询问，报告更新不另增gate/上传。

06:32终态覆盖：N37修订已整包接受91c17995419db195，a40自然完成；固定body/profile/序列范围及实际归一几何cost发散保留，不当uniform。a41同体seed整包必要gate准备，sub63完成seedwhole no-gap advice后转精确cell误差率来源；sixactual任务见STATE。旧N37拒绝不改写，C127历史信用不减。

---
 当前生效：三维约六研究角色的动态建议，保留原题反例焦点

2026-10-22香港11:36用户逐字：“加大马力，三维实际运行的研究角色提升到6个（仅建议），允许助手，允许动态变化；把我的watch命令行告诉我”。本项目materials/parallel6-advisory-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已全文读，完整指令已追加INSTRUCTIONS。

**旧main＋2研究上限被明确取代。** 目标约六名实际运行研究角色，workers和native pharos sub合计，main/verifier不计其中；六是动态建议，不强制凑数，也不重新实行3C3U。原题反例主攻、Rethlas高可信原审信用与实际阅读边界、原题全部条件、当前模型账号、单在途gate均保持。二维继续暂停停止，禁止恢复。不得为这条运维变更新开审核／上传。

保留a35两端共振完整相对C¹与n36环面原题整壁闭合在途任务；新增角色须各自处理未重复的承重问题和历史反检验，以真实运行计数，不只写计划。具体动态实际分配与未用容量原因在human_report/PARALLEL_SUGGESTION_6_ACK_20261022.md及control/parallel-suggestion-6-20261022/STATE.json。旧当前TASK中的“两份额”元数据由本条覆盖，已有数学问题不打断。

**香港2026-10-22 12:00／04:00UTC复盘、自然交付／失败提前触发、原锚下一04:15:31控制与06:15:31宏审保持，不因扩容顺延。** 只得固定秩代数／绝对误差、未同时支付原载荷／完整辐射／相对误差，或两结构模块结束仍无第二整壁独立闭合输入，仍须停具体设计、综合失败，不自动堆腔／端口／模态。新增可用容量不是解除止损，也不承诺短期部分定理。原Goal持续active。

以下资源集中历史中的“两份额”只保留执行沿革；其原题反例焦点、保存成果、止损和二维停止条款继续有效。

---

# 历史资源集中：RESOURCE_FOCUS_20261022（两份额上限已取代，反例焦点保持）

用户已明确执行：“那就按你的建议执行：当前所有pharos上传github仓库，然后集中三维反例构造，保留 main＋2份研究容量；二维在途审核自然收尾后暂停，保存全部成果。让三维 main 充分利用 Rethlas 历史，避免重复研究，当然也要有自主意识探索新机制，并明确下一次复盘的止损条件。” 本项目START_HERE.md及ARCHIVE_BASELINE.json已全文读，逐字命令入INSTRUCTIONS。

**此命令取代下文旧3C3U及N2/X1配置，也使上一轮“建议未执行”成为历史。** 研究工人／原生助手合计最多2，main之外按需最多1原生verifier；保持模型、reasoning、当前账号与原题。只由main决定本三维数学派工，不操作二维。原Goal保持active，旧Goal文字UNIQUENESS_ONLY不再是有效方向。不能把源零点、一次下降、有限秩代数、小残差或部分定理代替两个不同合法CB体的精确同单位平面波全复FF4反例。

保留原C2真实目标场的源控制在途工作；另一份额主攻两端同时共振的真实连接传输，先核完整相对C0候选，再支付实际归一化、同根调谐、全外反应的相对C1，而非另开多模实例。N/X证明成果和其完整待审包保存并作为反检验，不继续占研究份额；这不是宣告证明路线死亡。详细实际角色、复盘和止损见control/focus-20261022/STATE.json、human_report/RESOURCE_FOCUS_ACK_20261022.md、human_report/NEXT_REVIEW_20261022.md。

准确复用C093—C095双壁实逆、同一原plane有限远照射、联合degree／自洽及其真实拓扑缺口；C043/C137源预算、已证唯一性类及既有反例继续约束新普适断言。原审完整历史高可信，未native登记不是无效；只针对新增承重箭头读取原件／必要gate，不整库重证，不宣称151轮全懂。

下一次复盘须判断两结构模块能否用于合法完整零壁、第一条未付独立箭头和继续／改线理由。只有固定秩代数或绝对误差、未同时支付原载荷／完整辐射／所需相对误差，或两模块结束仍无独立整壁闭合输入，即停放具体设计并综合失败，不自动增腔／端口／模态。允许在两份容量内主动转向经反检验的新机制；不因此自行暂停、complete或blocked原Goal。

**11:23香港执行续记：** n35完整目标近似已自然返回，仍未接受且具体球目标精确根已被c9排除；该具体设计已按止损停放。第二份额原生改派stage11n36，直接探固定实心环面目标的完整实壁联合闭合；仅推广近似到环面不算交付。a35两端共振主线保持，总研究2、无新gate。回执和早复盘已更新，04:00UTC集中review不取消。

全量初始公开研究快照已上传，03:24:24UTC固定ARCHIVE_BASELINE_VERIFIED.json由ops确认全部远端路径/blob/大小和完整manifest相符；本次消息另报告23862逻辑文件恢复哈希检查完成。固定commit5104d4928ce2fa094ce8e9cc91b8fa2e84b1634e。main仅读回执，不重复上传／核验，不为状态消息新增角色或gate。最终交接增量由ops补传。此调整本身不新增数学审核或重跑历史。香港11:34最终回执ARCHIVE_FINAL_VERIFIED.json已读：总索引commit c10ee66e12264f8359048dba765c4e8342eb3464，全部归档及最终交接远端核对通过；ops另报告24396逻辑文件恢复哈希通过。二维已完全停止，禁止恢复；本次消息不增模型、gate、研究任务或重复上传，a35/n36及香港12:00复盘继续。以下均为旧阶段沿革，不能覆盖当前授权。

---

# 历史方向与分工：原题反例3C＋唯一性3U（已被上述授权取代）

**香港2026-10-22 10:35资源咨询，非方向变更：** 用户明确以“原题的完整证明或严格反例，接受阶段性没有新定理”为本次决策评估标准。human_report/RESOURCE_DECISION_20261022_1028.md仅作三维建议；不能凭部分定理或模块数量排序原题成功可能性。用户尚未决定缩减或重排，现行3C3U、Goal、模型及单gate不变；此次咨询不触发额外研究、计算或审核。逐字请求与判据已追加INSTRUCTIONS。

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 截至2026-10-22 02:45UTC／香港10:45，六份额仍3C＋3U、U=N2/X1；实际四研究工人在线，U1/U2已自然完成并吸收，未重分配。main＋至多一审核，总模型不超过8。资源咨询不是低配执行命令，本拍不追加新探索。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被明确覆盖。固定k/d、系数一p、全部CB条件、全复FF4、模型账户不变。

**02:45自然终态／运行核对：** C1复核拒绝的具体原因是明确双线性约定下复能量漏共轭，不是源定理结论的反例；整包仍未接受。a33/n34均因模型capacity错误退出，02:42只用原生start恢复原任务到a34/n35，无assign、改模型或重复gate。U1几何接口卡已main全文读；U2完整独立重建556d79b8cf99fcd9及023345Z报告已main读，仍AUTHOR_UNVERIFIED。U3和C3继续原任务。当前四live与六份额分配分别记录，不把自然完成计作live；本次资源咨询建议未执行。


**02:51返回更新（分配未改）：** U3/b20完整独立重建98077ee02c8cb415及024443Z报告已main全读，未见本范围承重缺口、未gate；C3/r2b30完整024657Z报告已main全读，只交d24a21d997b0ac61相对C⁰候选，所求相对C¹未得，精确缺同根调谐／真实泄漏归一化／外反应的参数导数，不用移动正则点代替统一逆。C1/a34完整024801Z恢复报告及全部binding已main读，原审核终态wrong、进程消失，原工具response／自动verification_id缺失明确保留，未重送。C1/C3及全部U任务均已自然完成；当前仅C2/n35原任务在途。六份额原侧别保留，此次咨询未执行缩编或改派、未新开后继探索／gate。RESOURCE_DECISION已据这些真实返回修订，建议仍待人类自己决定。


| 份额 | 当前实际角色 | 具体问题及历史去重 | 实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11a round34，恢复报告已完成／未运行 | 完整有限multiplet修订的唯一wholegate：全部norm/port/complexwall接口及整个承重证明；一次调用 | 02:23:47UTC／香港10:23:47；a32完整021926Z报告/RESULT/NORM/SOURCE已读，assign/cmp/start；C2实际终态释放后接slot |
| C2 | stage11n round35，PID1519081（原任务恢复） | 固定三模腔、按一个实际原p目标设计外场列：多条真实管道独立内外口、完整被动约束/整墙误差；无gate | 02:24:58UTC／香港10:24:58；n33完整022044Z报告及接受全文已读，原生新TASK已cmp；非重复finite下降 |
| C3 | stage11r2b round30，部分范围自然完成／未运行 | 两端同时共振的真实内连接，在同一两条外泄漏乘积尺度上的相对C¹传输；完整补空间/外反馈/实调谐 | 01:57:10UTC／香港09:57:10；r2b29完整报告已读，sub57来源卡全文已读，原生assign/cmp/start，新C任务生效 |
| U1/N | sub55，已自然完成／未运行 | 凸性到一般CB的真实几何闭合接口：星形/细丝/容量极限，区分响应界与完整弱壁识别；不重复U2整证明 | 02:13:27UTC／香港10:13:27；空间延拓来源卡完整已读，原生同份额续启 |
| U2/N | stage11r2n round13，已自然完成／未运行 | 整个凸实际域闭合＋普通C⁰球壳夹逼消费者独立重建，保全部退化极限/weaktrace/实际原源，无gate | 02:13:27UTC；b19完整020132Z报告/S/RESULT/SCOPE已读，r2n最新完成151818Z报告全读，native报告门禁通过、assign/cmp/start，新round确认，非旧N11恢复 |
| U3/X | stage11b round20，独立检查完成／未运行 | C045实际正宽CB临界圈＋单侧局部零壁刚性的完整独立重建；全参数一致原响应/容量/壁导数/degree | 02:26:59UTC／香港10:26:59；b19及r2a11完整报告/S/RESULT/SOURCE已main读，r2a自然完成后逐个assign/cmp/start |

**最新接受710f3a7e2925744b，共62项。** 实际正h、原单位p、完整合法CB体的横截法导零点及在明确能量条件下的一次全墙残差严格下降已整包接受；没有第二完整零墙或原题pair。run20261022T020411Z_ab44dfab2505，02:17:45UTC correct/0critical/0gap，verificationffc1267b8a610493；完整022044Z自然报告释放slot。此前5548完整实际域/原源/背景/反力约化及两个channel反检验继续保留，不给一般响应界。**C1唯一调用已用于run20261022T023052Z_6641978313f5，终态wrong/1critical/0gaps；a34仅恢复绑定和报告，暂无新gate授权。**

C1 n32修订8ff0b1033bc06564及a32完整独立重建b219a03c618ee327仍未接受，原n31wrong/1critical/2gaps不改写。C2有限下降现有真实接受，但若观察体留在c9已覆盖stronganalyticfamily，distinctstrictnested精确根仍不可能。新C2是main提出的target-adapted receiving columns首probe：维数仍三，允许针对一个实际目标改变几何列像，必须支付独立内外口/曲管/全补/同根/Gram及整体被动修正；当前没有新定理，不用秩三偷换全空间逆。C3两端共振相对传输保持独立，不提前称任意Sym₃或secondwall已得。

X/r2a11新增完整作者ed94f40646303ef3：真实轴对称正宽CB连接、完整原响应参数一致H1/法导C²、旧degree与ratio余量、实际流体侧局部无第二零壁。尚未接受，b20整包独立重建；不把这一单体物理countertest记作C原题反例。

N独立源预算仍以C043/C137正面机制为重点；强解析球/prolate/oblate原接受范围保留，一般CB及普通光滑推广不冒称闭合。X新任务只反检验“CB禁止临界圈”的捷径，并保留C045严格局部零集刚性，不替代真正双壁源选择，也不计入C成果。所有旧parked路线和返回条件留存。

历史信用：C093—C095局部双实壁section、同一plane有限远照射、联合degree；C069完整Cauchy输运；C081 B4完整原plane刚性；C127/C128实际非线性响应/有限下降均保留原范围。完整有原审历史高可信，未登记不等于不成立，只定向核新增承重输入。

阅读账本当前 **98／52／55／53**：指定模块/摘要、助手工人指定原P、实际原审指定范围、仍未知编号。main原承重P仅1指定模块，整C全部理解确认0。新增sub58对C045 phase034指定S17/P626及真实原审/绑定阅读；未重放证书、不转授main。C033别名归C030的纠正和C121作者原件范围继续保留。

02:45:31控制已完成，完整记录control/launch-20261021/CONTROL_BEAT_0245.md；下一control03:15:31UTC、macro06:15:31UTC，原10:15:31锚不重置。Goal持续active，不新建Goal，不操作二维/C158。以下旧时点记录为沿革，不能覆盖当前执行。


02:15宏审最新：b19完整候选a49597edbc8a3010已自然交付，拟对每个固定球、原k/d，普通C⁰ filled-core夹逼内的任意合法known D排除所有不同凸竞争体，无曲率/内球/间隙/复宽附加界。完整证明声称支付convex Mosco全退化、真实全逆及弱墙消费者；这是AUTHOR_UNVERIFIED结构子类，非一般CB。U2现在独立重建整个对象。U1原文来源卡只有条件调和→Helmholtz延拓和带辅助迹前件的平面定量Cauchy机制，没有一般core证书，已转不同几何闭合接口调查。



---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。

exec
/bin/bash -lc "rg --files -g AGENTS.md -g SKILL.md -g '*verifier*' . ../ | head -n 70" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../materials/history-preservation-20261021/archive/AGENTS.md
../materials/pharos_reference/AGENTS.md
../materials/pharos_reference/agents/contracts/verifier.md
../materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../materials/research_archive/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md
../delivery/inputs/materials/pharos_reference/AGENTS.md
../delivery/inputs/materials/pharos_reference/agents/contracts/verifier.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../delivery/inputs/materials/research_archive/AGENTS.md
../results/max2/unmatched_third_angle_verifier_log_v2.md
../results/max2/unmatched_third_angle_verifier_verdict_v2.json
../delivery/inputs/AGENTS.md
../delivery/integrity/results/max2/unmatched_third_angle_verifier_log_v2.md
../delivery/integrity/results/max2/unmatched_third_angle_verifier_verdict_v2.json
../stages/20261010T193451Z/inputs/baseline/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/contracts/verifier.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/math/route-plans/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/checkpoint/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/allocate-workers/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/human-interaction/SKILL.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md

exec
/bin/bash -lc "rg -n '"'^## (statement|proof)|''^## |''^### |''^predecessors:'"' ../fact_graph/facts/9c6765dbbdd8695f.md ../fact_graph/facts/b0d83d237e1e7fff.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/b0d83d237e1e7fff.md:5:predecessors: [be009316fe50f7a8, edce6d1507222d53]
../fact_graph/facts/b0d83d237e1e7fff.md:10:## statement
../fact_graph/facts/b0d83d237e1e7fff.md:141:## proof
../fact_graph/facts/b0d83d237e1e7fff.md:150:## 1. The original field and the exact reduced equation
../fact_graph/facts/b0d83d237e1e7fff.md:216:## 2. Product charts and ordinary kernel
../fact_graph/facts/b0d83d237e1e7fff.md:272:## 3. Reflected kernels and the moving endpoint estimate
../fact_graph/facts/b0d83d237e1e7fff.md:365:## 4. Compatibility of charts and of angular periods
../fact_graph/facts/b0d83d237e1e7fff.md:390:## 5. The local formula being used, with exact hypotheses
../fact_graph/facts/b0d83d237e1e7fff.md:434:## 6. An exterior-only expression throughout the required depth
../fact_graph/facts/b0d83d237e1e7fff.md:490:## 7. Fixed-order bounds, an explicit common analytic margin
../fact_graph/facts/b0d83d237e1e7fff.md:538:## 8. Whole-circle gluing, original Cauchy data, and the physical domain
../fact_graph/facts/b0d83d237e1e7fff.md:580:## 9. All housing walls and the exact limit of this result
../fact_graph/facts/b0d83d237e1e7fff.md:630:## intuition
../fact_graph/facts/9c6765dbbdd8695f.md:5:predecessors: [2c98210dc59fde04, edce6d1507222d53, e069ec44db95bf21]
../fact_graph/facts/9c6765dbbdd8695f.md:10:## statement
../fact_graph/facts/9c6765dbbdd8695f.md:18:## Physical objects and shape topology
../fact_graph/facts/9c6765dbbdd8695f.md:71:## Theorem
../fact_graph/facts/9c6765dbbdd8695f.md:115:## Scope and attribution
../fact_graph/facts/9c6765dbbdd8695f.md:133:## proof
../fact_graph/facts/9c6765dbbdd8695f.md:160:## I. Entire original-wall rank argument, internally incorporated
../fact_graph/facts/9c6765dbbdd8695f.md:302:## 0. Fixed outgoing inverse, regularity, and the exact inputs
../fact_graph/facts/9c6765dbbdd8695f.md:393:## 1. Actual shape derivative and the scalar material pullback
../fact_graph/facts/9c6765dbbdd8695f.md:472:## 2. Full Green kernel, transpose reciprocity, and the far-field kernel
../fact_graph/facts/9c6765dbbdd8695f.md:548:## 3. Smooth imaginary kernel and strict positivity at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:633:## 4. The actual off-diagonal singularity, with its error estimate
../fact_graph/facts/9c6765dbbdd8695f.md:837:## 5. Real annihilators and the punctured support space
../fact_graph/facts/9c6765dbbdd8695f.md:880:## 6. Finite Taylor order and the antipodal contradiction
../fact_graph/facts/9c6765dbbdd8695f.md:953:## 7. Two genuine supported directions and the exact conclusion
../fact_graph/facts/9c6765dbbdd8695f.md:997:## II. Uniform finite-norm material regularity and the physical conormal
../fact_graph/facts/9c6765dbbdd8695f.md:1005:### II.1. One fixed ambient neighborhood and the unchanged physical load
../fact_graph/facts/9c6765dbbdd8695f.md:1139:### II.2. Uniform collar estimate with the coefficient norms specified
../fact_graph/facts/9c6765dbbdd8695f.md:1269:### II.3. H4 differences, Fréchet remainder, and derivative continuity
../fact_graph/facts/9c6765dbbdd8695f.md:1369:### II.4. Correct physical normal factor and joint parameter regularity
../fact_graph/facts/9c6765dbbdd8695f.md:1448:### II.5. The usual smooth shape charts are covered
../fact_graph/facts/9c6765dbbdd8695f.md:1479:## III. A finite original-wall family and transversality on the whole wall
../fact_graph/facts/9c6765dbbdd8695f.md:1481:### III.1. Compactness selects a single finite family
../fact_graph/facts/9c6765dbbdd8695f.md:1565:### III.2. Equal-dimensional projection and the exact Sard step
../fact_graph/facts/9c6765dbbdd8695f.md:1673:### III.3. Density in every actual smooth shape neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:1709:### III.4. Openness in the full shape topology
../fact_graph/facts/9c6765dbbdd8695f.md:1743:## IV. Full original-pair consumer and the exact remaining alternatives
../fact_graph/facts/9c6765dbbdd8695f.md:1832:## Complete source access
../fact_graph/facts/9c6765dbbdd8695f.md:1875:## Steering, retrieval, and the three native predecessors
../fact_graph/facts/9c6765dbbdd8695f.md:1906:## Full rank module and advice status
../fact_graph/facts/9c6765dbbdd8695f.md:1932:## C054 primary historical proof and real review
../fact_graph/facts/9c6765dbbdd8695f.md:1965:## Taylor: exact local smooth-layer input
../fact_graph/facts/9c6765dbbdd8695f.md:1997:## EIJH: exact nonlimiting material-field scope
../fact_graph/facts/9c6765dbbdd8695f.md:2055:## Hirsch: projection, dimensions, and the printed formula
../fact_graph/facts/9c6765dbbdd8695f.md:2093:## Preservation, publication, and operational identity
../fact_graph/facts/9c6765dbbdd8695f.md:2134:## 1. Fixed-domain foundation, Green kernel and source maps
../fact_graph/facts/9c6765dbbdd8695f.md:2150:## 2. Nonzero Poisson kernel at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:2160:## 3. Actual real rank-two control from centers in any exterior open set
../fact_graph/facts/9c6765dbbdd8695f.md:2170:## 4. Exact many-ball family and its full derivative
../fact_graph/facts/9c6765dbbdd8695f.md:2193:## 5. No new complex zeros in the complete collars of the added balls
../fact_graph/facts/9c6765dbbdd8695f.md:2222:## 6. Finite-dimensional transversality, including the old boundary
../fact_graph/facts/9c6765dbbdd8695f.md:2236:## 7. Stability under actual smooth ambient changes
../fact_graph/facts/9c6765dbbdd8695f.md:2248:## 8. Dense nowhere-analytic boundaries inside that physical neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:2258:## 9. Actual two-obstacle uniqueness criterion
../fact_graph/facts/9c6765dbbdd8695f.md:2266:## 10. Approximation near an arbitrary original obstacle and exact scope
../fact_graph/facts/9c6765dbbdd8695f.md:2274:## 11. Dependencies, antecedents and reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2285:## 2. Actual analytic dependence for a fixed smooth obstacle
../fact_graph/facts/9c6765dbbdd8695f.md:2338:## Theorem and hypotheses
../fact_graph/facts/9c6765dbbdd8695f.md:2349:## Verdict and evidence
../fact_graph/facts/9c6765dbbdd8695f.md:2355:## Sequential audit
../fact_graph/facts/9c6765dbbdd8695f.md:2357:### 1. Fixed-domain foundation, Green kernel and source maps
../fact_graph/facts/9c6765dbbdd8695f.md:2365:### 2. Nonzero Poisson kernel at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:2373:### 3. Actual real rank-two control from centers in any exterior open set
../fact_graph/facts/9c6765dbbdd8695f.md:2381:### 4. Exact many-ball family and its full derivative
../fact_graph/facts/9c6765dbbdd8695f.md:2391:### 5. No new complex zeros in the complete collars of the added balls
../fact_graph/facts/9c6765dbbdd8695f.md:2401:### 6. Finite-dimensional transversality, including the old boundary
../fact_graph/facts/9c6765dbbdd8695f.md:2411:### 7. Stability under actual smooth ambient changes
../fact_graph/facts/9c6765dbbdd8695f.md:2420:### 8. Dense nowhere-analytic boundaries inside that physical neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:2429:### 9. Actual two-obstacle uniqueness criterion
../fact_graph/facts/9c6765dbbdd8695f.md:2439:### 10. Approximation near an arbitrary original obstacle and exact scope
../fact_graph/facts/9c6765dbbdd8695f.md:2448:### 11. Dependencies, antecedents and reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2455:### Appendix F: complete fixed-domain carrying proof
../fact_graph/facts/9c6765dbbdd8695f.md:2469:## External reference check
../fact_graph/facts/9c6765dbbdd8695f.md:2475:## Scope limitations
../fact_graph/facts/9c6765dbbdd8695f.md:2482:## Reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2490:## intuition

exec
/bin/bash -lc "rg -n -A 30 -B 3 'Do not cite|Grenier|Nicholls|Autin|1912.00896|0905.1277' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
36-
37-Papers the expert named (new): Rüland–Salo, Quantitative Runge Approximation and Inverse Problems, Theorems 2–3, https://users.jyu.fi/~salomi/pub/Classical_Runge_L12.pdf ; 检验较大已付域上的真实目标相对控制能否改善真实 outgoing/restricted-real-control 价格。已由 sub66 获取到 literature/papers/Classical_Runge_L12.pdf/.txt，读 pp1–8 与证明；main 读完整适用报告及原文定理2–3/核心证明片段。准确范围见本任务 RUNGE_PRICE_ADVICE.md，不直接移植原 bounded nonresonant 定理。
38-
39:Do not cite / superseded (new): 本任务 diagnostics、A42、N48、R36/R37 均保持 AUTHOR_RESEARCH，未 native 接受不可当事实；旧暂停命令只对本新激活三维任务被替代，其余保护保持。
40-
41-本任务主观察定义已在 activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md 第2条冻结（18:56UTC，尚未资格化任何H实例）：50/k到52/k完整外环带的H²加全FF4的H²(S²)，大域46/k到54/k，初始probe路径支持在44/k内。数学费用/再入必须回到同一定义，不把不同草稿范数直接粘接。此为已派同一任务的接口明确，不是新route或数学接受；若几何类不适合，须先报告精确缺口再共同修改。
42-
43-以下为历史方向记录；与本段冲突的暂停/配额/阶段截止不控制本激活。
44-
45-# 历史最高指令：归档后暂停；现处于 DRAIN
46-
47-用户原话：“目前所有结果在仓库里更新，并告诉我位置。”“完成后暂停所有任务。”完整转达追加INSTRUCTIONS，材料materials/archive-pause-20261022t105343z/POLICY.json已全文读。
48-
49-从现在起不补派、不新gate、不自动续轮、不为收尾修复。此条覆盖下面所有动态约六/持续补接/高强度指令。ops负责上传验证；main只保存当前数学与可恢复检查点，核对公开状态。收到ops“上传已验证完成”后，原生Goal必须PAUSED而非complete/blocked，写PAUSE_READY，由ops停确认归属的角色/服务。未收到前Goal保持active但只做收尾，不研究扩张。二维停止，原题未解，模型账号/事实图不改。恢复须人类明确授权。
50-
51-A49整包N47预检在此指令前刚开始，未提交nativegate；为落实禁新gate已经原生force停止并保留全部公共稿。N48与R2A20请求本轮结束后自然停止；三个在途helper按各自原任务一次返回，不续派。所有中断/未验准确保留。
52-
53-
54-# DRAIN自然返回：N48完整作者稿
55-
56-main完整读worker_report/stage11n/20261022T105705Z.md、actual_step_n48/S.md及RESULT.md。新完整AUTHOR aa3fb4b0dd8e6d90声称一次真实双体强残差下降；||R_new-(1-theta)R||out<=theta||R||out/2，沿N37实际theta_N=m_N>0序列。原unitp/全CB/完整FF4保留，实际outer q_o-Q误差先由O(t²)对R>=c_Lt支付，移动外壁Eulerian延拓与新正工作域内部另证，fixedpositiveh实际受限adjoint选择和全mixedTaylor不借N47极限结果。零limit也由独立R下界处理。
57-
58-这不是native接受，尚无整包独立意见，main不冒称读过整P。无successive再入域/新target费用/不滞留/可求和/宽度/精确pair结论。按人类暂停指令不安排整读、gate、修复或后继。N48已自然停止，源及完整稿全部保留；未验不能当已确立，也不能因暂停说数学不成立。
59-
60-恢复后只有人类授权才能审查这个WHOLE对象；重点为实际移动outerdomain与强残差组装，不只挑某个误差引理审。原题依旧开放。
61-
62----
63-
64-# 18:38状态询问：不改变当前研究指令
65-
66-人类逐字“看看最新进展，我们在正轨上吗？”已追加INSTRUCTIONS。按17:31基线报告R35/R18新接受及实际失败；0344不重复计功。N47/R36/R19整包独立无所见实质缺口意见于当前自然边界全部main读，仍是AUTHOR，不是fact。本问答不另派证明/审核/上传；既有动态约六自主补接、单gate、原模型账号、二维停止和复盘锚不变。报告human_report/ON_TRACK_PROGRESS_20261022_1838.md。
67-
68----
69-
--
389-- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
390-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
391-
392:## Do not cite / superseded
393-
394-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
395-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
396-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
397-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
398-
399-## 当前 main 已接收启动指令
400-
401-2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。
402-
403-## 扩容执行门禁核对（2026-10-21 12:15 UTC）
404-
405-新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。
406-
407-## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）
408-
409-这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。
410-
411-### 14:54覆盖回执（读取状态，不是新指令）
412-
413-C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。
414-
415-### 15:34—15:36状态记录（非新数学指令）
416-
417-阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。
418-
419-用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。
420-
421-### N/X瓶颈比较问答（15:41，状态说明）
422-

exec
/bin/bash -lc "sed -n '1,240p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 9c6765dbbdd8695f
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [2c98210dc59fde04, edce6d1507222d53, e069ec44db95bf21]
glossary_introduces: {}
external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
---

## statement
# Generic original-wall conormal transversality excludes every exposed X competitor

execution_backend: PHAROS. Author: stage11b, continuation round14.
Status: AUTHOR_UNVERIFIED. This is one complete theorem candidate, with
the entire original-wall rank proof included internally in P.md. No
fact_submit is authorized or made in this round.

## Physical objects and shape topology

Fix any real wavenumber \(k>0\) and direction \(d\in\mathbb S^2\), before
choosing obstacles. The sole physical incident field is
\[
 p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. A legal CB obstacle is a nonempty bounded
open set \(D\subset\mathbb R^3\) whose material is path connected,
whose complete boundary \(\Gamma_D=\partial D\) is connected, compact,
smoothly embedded, one-sided, and \(C^\infty\), and whose complete own
exterior \(G_D=\mathbb R^3\setminus\overline D\) is connected.
One-sided means that locally the material and exterior occupy the two
sides of one embedded graph. No restriction on handles, convexity,
analyticity, or real-frequency interior eigenvalues is imposed.

Let \(U_D=p+s_D\) be the actual sound-soft total field on all of \(G_D\):
\[
 (\Delta+k^2)U_D=0,\qquad U_D|_{\Gamma_D}=0,
 \qquad s_D\text{ is outgoing}.
\]
The outgoing condition is
\(\partial_r s_D-ik s_D=o(r^{-1})\), uniformly in direction.
Use the complete complex FF4 normalization
\[
 s_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}),
 \qquad\omega\in\mathbb S^2.
\]
Let \(\nu_D\) point from material into exterior, and define the actual
fluid-side conormal
\[
 q_D=\partial_{\nu_D}U_D:\Gamma_D\longrightarrow\mathbb C
          \simeq\mathbb R^2.
\]
Smoothness here is up to the complete wall.

Fix any ambient-isotopy class \(\mathscr C\) of legal smooth CB
obstacles. Equip it with the actual \(C^\infty\) shape topology:
the topology of smooth embeddings of the compact complete wall, modulo
smooth reparameterization and with the material side retained. A local
chart at \(D\) consists of real smooth normal graphs
\(y\mapsto y+f(y)\nu_D(y)\), realized by compactly supported ambient
diffeomorphisms. Its topology is generated by all finite \(C^j\)
seminorms of \(f\). The relative \(C^m\) shape topology below uses the
same charts and the \(C^m\) norm, but still only smooth obstacles.

Transversality \(q_D\pitchfork0\) means that, at every point
\(y\in\Gamma_D\) with \(q_D(y)=0\), the real linear map
\[
 D_{\Gamma_D}q_D(y):T_y\Gamma_D\longrightarrow\mathbb R^2
\]
is onto. A function without zeros is transverse by this definition.

## Theorem

The set
\[
 \mathscr T=\{D\in\mathscr C:q_D\pitchfork0\}
\]
is open and dense in the \(C^\infty\) shape topology. In fact, it is
open and dense in the relative \(C^m\) shape topology on smooth
obstacles for every integer \(m\ge6\).

Every \(D\in\mathscr T\) has a finite, possibly empty, conormal zero
set \(q_D^{-1}(0)\). For any legal CB obstacle \(B\), with no
restriction on its ambient-isotopy class, size, response, or distance
from a reference, the equality
\[
 F_B(\omega;d,k)=F_D(\omega;d,k)
       \quad\text{for every }\omega\in\mathbb S^2
\]
implies that one of the following holds:
\[
 B=D,\qquad \overline B\Subset D,\qquad
                 \overline D\Subset B.
\]
Here \(\Subset\) means compact containment in the indicated open
set. In particular every different equal-data competitor in the exposed
X branch of native fact e069ec44db95bf21 is excluded.

The whole original-wall rank input and the requisite shape regularity
are proved internally. More specifically, for a fixed \(D\), a fixed
compact ambient support inside a sufficiently large outer sphere, and
smooth real maps \(\Phi=I+V\) sufficiently small in \(C^6\), the
scalar pullback
\[
 \mathcal Q_D(V)(y)=q_{\Phi(D)}(\Phi(y))
\]
depends continuously on \(V\) in \(C^1(\Gamma_D)\). On the corresponding
open \(C^6\) displacement ball it has a continuously Fréchet
differentiable extension obtained from the fixed-domain weak problem.
For every finite smooth ambient family this gives joint \(C^1\)
regularity in parameters and wall position. The proof first establishes
this extension in a fixed complete wall collar in \(H^4\), and then
takes the correct physical normal trace. It does not infer strong wall
continuity from physical zero-extension \(H^1\) convergence.

## Scope and attribution

This theorem does not exclude either strict nesting orientation. It
asserts neither generic full uniqueness nor universal X exclusion, and
constructs no deformation that preserves a measured far field. The
physical incident plane remains fixed along the approximating shapes;
their far fields are allowed to change.

The only direct native predecessors are 2c98210dc59fde04 part 1 (actual
finite wall jet), edce6d1507222d53 part 1 (complete outgoing Green/FF4
pairing), and e069ec44db95bf21 (the exhaustive original-pair entrance
and its actual zero circles). The unverified stage11n round22 rank
packet, GM 592ef5583cc08207, is incorporated with its entire proof,
not cited as an accepted predecessor. Its strategy credit to sub57,
C054's point-Poisson and complete inverse mechanisms, and the standard
finite-dimensional transversality method are retained. No worldwide
novelty claim is made. General N, X, CB, and SC uniqueness remain open.

## proof
# Complete proof candidate: generic original-wall X exclusion

execution_backend: PHAROS. stage11b, continuation round14.
AUTHOR_UNVERIFIED. No native verification is authorized in this round.
The final statement is S.md. Every auxiliary step below belongs to this
single proof; no unverified auxiliary result is used as a predecessor.

The three direct native inputs, freshly retrieved, are:

1. **2c98210dc59fde04, part 1.** For the actual coefficient-one plane
   response on a smooth complete wall with connected exterior, the
   complex tangential Taylor jet of its conormal is nonzero to finite
   order at every wall point. In fact the accepted statement is stronger,
   but only this consequence is used here.
2. **edce6d1507222d53, part 1.** Complete smooth outgoing Dirichlet
   fields satisfy the FF4 skew Green pairing with coefficient
   \(ik/(8\pi^2)\), with the normal pointing from material into fluid.
   The actual solutions are smooth up to the wall. This input is used
   in the radiation identity, at its one-obstacle scope.
3. **e069ec44db95bf21, parts 1–3.** For two different original legal
   CB obstacles with equal complete FF4 data for this same plane,
   exactly strict nesting or a nonempty finite union of exposed smooth
   intersection circles occurs. Every such circle lies in both actual
   conormal zero sets. The final part of this proof checks the full
   original-pair hypotheses without restricting the competitor.

## I. Entire original-wall rank argument, internally incorporated

The next statement and proof are the complete stage11n round22 source,
copied byte for byte. They are mathematically internal to this proof;
GM 592ef5583cc08207 is an attribution and source locator, not a fact.
The source's own candidate-status and limited-scope paragraphs are
preserved verbatim as part of that historical module. They describe the
rank proposition alone. The generic theorem is proved in Parts II–IV
after the explicit end marker.

The source statement SHA256 is
e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1.
The source proof SHA256 is
7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e.
The complete source and its cited primary passages have been read in
this round. Part II strengthens the source's fixed-smooth-family
regularity to the finite-norm continuity needed for actual shape
openness; it also writes all difference and derivative remainders.

BEGIN VERBATIM N22 RANK STATEMENT

# Original-wall conormal shape evaluation has real rank two

execution_backend: PHAROS. Author: stage11n, continuation round22.
Status: AUTHOR_UNVERIFIED; no fact_submit is authorized in this round.
This is a complete candidate proposition, not an accepted fact.

Fix \(k>0\) and \(d\in\mathbb S^2\), and set
\(p(x)=\exp(ikd\cdot x)\), with coefficient exactly one. Let
\(D\subset\mathbb R^3\) be a nonempty bounded open set whose material is
path connected, whose complete boundary \(\Gamma=\partial D\) is compact,
connected, smoothly embedded, one-sided and \(C^\infty\), and whose complete
exterior \(G=\mathbb R^3\setminus\overline D\) is connected. These are the
original legal CB hypotheses. Let \(\nu\) point from the material into \(G\).
Let \(U=p+s\) be the actual sound-soft solution on all of \(G\), with zero
trace on all of \(\Gamma\), and with \(s\) outgoing. Put
\(q=\partial_\nu U\), taking its actual fluid-side trace.

For any outgoing field \(v\), its far field \(F_v\) uses FF4:
\[
v(r\omega)=\frac{e^{ikr}}{4\pi r}F_v(\omega)+O(r^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Sphere and wall integrals use their ordinary induced area measures.

For smooth complex boundary data \(f\), let \(\mathcal P_Df\) be the full
outgoing Dirichlet solution on \(G\), and define the scalar operator
\(\Lambda_Df=\partial_\nu\mathcal P_Df\). Fix a point \(y_0\in\Gamma\)
with \(q(y_0)=0\).

For real \(h\in C^\infty(\Gamma)\), let \(\Phi_t\) be any smooth compactly
supported ambient deformation with \(\Phi_0=\mathrm{Id}\) and wall velocity
\(\partial_t\Phi_t|_{t=0}=h\nu\). For small real \(t\), put
\(D_t=\Phi_t(D)\). Let \(U_t=p+s_t\) be its actual solution for the SAME
physical-coordinate function \(p\). Denote the material-outward normal on
\(\partial D_t\) by \(\nu_t\). The pullback under consideration is the
scalar material-point pullback
\[
\widetilde q_t(y)=\nu_t(\Phi_t(y))\cdot\nabla U_t(\Phi_t(y)).
\]

**Proposed conclusion.** This pullback is differentiable in every fixed
smooth seminorm. With \(H=\operatorname{div}_\Gamma\nu\),
\[
\dot{\widetilde q}_0=-\Lambda_D(hq)-Hhq.
\tag{S1}
\]
In particular its evaluation at \(y_0\) is the real linear map
\[
\mathcal T_{D,y_0}h
=\left.\frac{d}{dt}\widetilde q_t(y_0)\right|_{t=0}
=-[\Lambda_D(hq)](y_0).
\tag{S2}
\]
For EVERY relatively open wall neighborhood \(\Sigma\) of \(y_0\),
\[
\mathcal T_{D,y_0}:
C_c^\infty(\Sigma\setminus\{y_0\};\mathbb R)\longrightarrow\mathbb C
\quad\hbox{is onto over }\mathbb R.
\tag{S3}
\]

exec
/bin/bash -lc "sed -n '1,215p' ../fact_graph/facts/b0d83d237e1e7fff.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: b0d83d237e1e7fff
problem_id: cb-uniqueness-20261010t153933z
author: closuredeep
predecessors: [be009316fe50f7a8, edce6d1507222d53]
glossary_introduces: {}
external_refs: [{"key": "SAV10", "authors": ["Tatiana Savina"], "title": "On non-local reflection for elliptic equations of the second order in R^2 (the Dirichlet condition)", "arxiv": "1009.1262v1", "year": 2010, "cited_for": "Only the local reflection identity specialized in P section5 to a zero-first-order planar operator and the line t=0. Definitions2.6-2.8 and full section4 read; all global domain and convergence estimates are proved internally.", "grounding": "Matlas query for Savina non-local reflection returned irrelevant results. Exact primary arXiv record, primary PDF/text and theorem were read as fallback; submission history lists only v1. No abstract-only theorem is used.", "paper_id": "1009.1262v1", "primary_url": "https://arxiv.org/abs/1009.1262v1", "theorem_id": "Theorem 3.1"}]
---

## statement
# Actual original torus continuation by lifted reflection

execution_backend: PHAROS. Worker closuredeep, round 2 preflight, 2026-10-23.
Status: **AUTHOR_UNVERIFIED**. This is the complete round-one proposition,
retained at its entire scope for a possible main-released whole submission.
The frozen round-one bytes are preserved separately. No verifier submission
is currently authorized; final independent advice and an exact release are
required. No acceptance, original equal-data pair, or first-reuse H is claimed.

Fix k>0 and d in the unit sphere before constructing obstacles, and fix an
orthonormal frame (e1,e2,e3) with e3=d. Write x_j=x dot e_j and retain the sole
incident field p(x)=exp(ik x_3), with coefficient exactly one. For b>0 set

    C_b = {x : (sqrt(x_1^2+x_2^2)-32/k)^2+x_3^2 < b^2},
    B=C_(8/k),                 G_b=R^3\closure(C_b),
    b_*=237/(50k).

Let U_B=p+s_B be the actual sound-soft total field in G_(8/k), with s_B
outgoing and complete complex far-field normalization
s_B(r omega)=exp(ikr)F_B(omega)/(4pi r)+O(r^-2). Write
q_B=partial_nu U_B on the whole boundary of B, with nu pointing into fluid.
The original qualitative inward analytic continuation supplied by native
be009316fe50f7a8 is denoted W_old. Let b_initial=8/k-delta, with delta and
W_old exactly as in that fact; in particular 0<delta<=1/(2k).

**Proposition candidate.** There is a unique single-valued real-analytic
function W on all of G_(b_*) satisfying

    (Delta+k^2)W=0,             W=U_B on G_(8/k).

It equals W_old on its complete domain, has the same incident plane and
outgoing scattered field at infinity, and retains the actual complete
Cauchy data W=0 and partial_nu W=q_B on boundary B. No boundary density
is chosen in this construction.

Put r_*=1/(400k) and

    K_h={x : 19/4-1/400 <=
               sqrt((k sqrt(x_1^2+x_2^2)-32)^2+(k x_3)^2)
                                      <=8+1/400}.

This is a compact subset of G_(b_*). For every integer j>=0 there is a
finite constant M_j, depending only on k and this fixed original field,
such that, simultaneously for every b in [19/(4k),b_initial],

    max_(|gamma|<=j) sup_(dist(x,boundary C_b)<=r_*)
                                      |partial_x^gamma W(x)| <= M_j.    (S1)

Here gamma is a Cartesian multiindex, and no angular modes are deleted.
There is also a single positive complex neighborhood of K_h on which W
has a bounded single-valued holomorphic extension. This last statement
is qualitative in its width; it is not a priced physical correction.

The proof constructs the ordinary and both reflected kernels, rather
than inferring W from coefficient pole avoidance. Its fixed coordinates
and bounds are as follows. In dimensionless meridian coordinates

    rho=k sqrt(x_1^2+x_2^2),  Y=k x_3,  X=rho-32,
    X+iY=8 exp(alpha),       X-iY=8 exp(beta),
    alpha=t+i theta,         beta=t-i theta,
    u(rho,Y)=U_B((rho/k)e1+(Y/k)e3),
    v(rho,Y)=sqrt(rho)u(rho,Y),
    F(t,theta)=v(32+8e^t cos(theta),8e^t sin(theta)),

the available exterior germ has t>=0 and the boundary is t=0. Set

    L=log(7/4),       T=log(400/237)<L,
    c_hat(a,b)=64e^(a+b)[1/4+1/{4(64+8e^a+8e^b)^2}].

The same letter F denotes the local complexified germ in (alpha,beta).
Its transformed complex equation is F_(alpha beta)+c_hat F=0. For each
real angular center theta_c use

    D_c={a in C : |Re a|<L, |Im a-theta_c|<1/4},
    E_c=D_c x (-D_c),
    d_0=2 sqrt(L^2+1/16), M=49(1+1/1296), A=M d_0^2.

For every source P=(a_P,b_P) in E_c the ordinary Riemann kernel R_P(a,b)
and reflected kernels V_(1,P),V_(2,P) are jointly holomorphic in P and
(a,b) in E_c x E_c and satisfy

    (partial_a partial_b+c_hat)R_P=0,
    R_P(a_P,b)=R_P(a,b_P)=1;

    (partial_a partial_b+c_hat)V_(j,P)=0,
    V_(j,P)(a,-a)=R_P(a,-a),
    V_(1,P)(a,-a_P)=1,      V_(2,P)(-b_P,b)=1.             (S2)

They are unique holomorphic solutions with these data. They obey

    |R_P|<=exp(A),          |V_(j,P)|<=exp(2A),            (S3)

and, on any smaller product chart whose four variables have distance
at least eta>0 from the respective chart boundaries,

    |partial^gamma R_P|<=gamma! eta^(-|gamma|) exp(A),
    |partial^gamma V_(j,P)|<=gamma! eta^(-|gamma|) exp(2A). (S4)

In (S4), gamma is a multiindex in the four complex source and field
variables and gamma! is the product of its component factorials.
All estimates include source derivatives. Restrictions agree on overlapping
angular charts. Simultaneous translation of source and field variables by
(a,b)->(a+2pi i,b-2pi i) preserves the kernels with the chart translated.
These assertions are internal parts of this one continuation proof.

The ordinary iteration is bounded by A^n/(n!)^2. The reflected iterations
are bounded by A^n/n!, because one fixed-endpoint characteristic variable
remains ordered even though the other lower endpoint moves. No smallness
of M, potential, original field, or Cauchy data is assumed.

Only the LOCAL reflection formula of Savina, arXiv:1009.1262v1, Theorem 3.1,
is used externally. P.md restates its complete zero-first-order local
specialization and verifies its hypotheses on the line t=0. Every estimate
needed to reach t=-T is proved here; the paper's global continuation sentence
and the inaccessible Yu theorem are not premises. Auxiliary logarithmic
fundamental solutions are not asserted globally single-valued.

Scope: this pays the stated actual deep analytic-domain input only if the
whole proposition is independently accepted. It supplies no common physical
fluid corridor for another material, no deep trace phase independence or
source Gram margin, no original passive-load/real-row realization, no routes
or positive-scale physical path, no whole-wall operational class, no H,
and no exact distinct equal-FF4 pair.

Direct native predecessors at the exact scopes used: be009316fe50f7a8
(original B, actual U_B and its matched analytic collar) and
edce6d1507222d53, one-obstacle part (actual exterior uniqueness, regularity,
source identity and conormal convention). AUTHOR findings are method leads
only. The substantial new proof is wholly internal to P.md.

## proof
# Proof of the actual deep-domain candidate

execution_backend: PHAROS. Worker closuredeep, round 2 preflight.
AUTHOR_UNVERIFIED. The entire original proposition is retained. The current
assignment authorizes preflight only; this proof is not a native acceptance.
All notation and the quantified conclusion are in S.md. Internal lemmas
below form one proof; none is a separately accepted predecessor.

## 1. The original field and the exact reduced equation

Native edce6d1507222d53, one-obstacle part and its proof section 0, gives
the unique smooth actual exterior solution and interior real analyticity.
Rotating about the d-axis preserves the original B, incident plane, zero
complete Dirichlet trace, and radiation condition. The rotated solution
therefore equals U_B. This is a symmetry of the actual complete problem,
not a projection or a replacement of the field by an angular average.

In the dimensionless meridian variables rho>0, Y the axisymmetric field
u satisfies

    u_(rho rho)+rho^(-1)u_rho+u_(YY)+u=0.

With v=sqrt(rho)u, direct differentiation gives

    u_rho=rho^(-1/2)v_rho-(1/2)rho^(-3/2)v,
    u_(rho rho)+rho^(-1)u_rho
              =rho^(-1/2)v_(rho rho)+(1/4)rho^(-5/2)v.

Thus, after X=rho-32,

    v_(XX)+v_(YY)+[1+1/(4(32+X)^2)]v=0.                 (1.1)

For zeta=X+iY and eta=X-iY, rho=(64+zeta+eta)/2, so (1.1) becomes

    v_(zeta eta)+[1/4+1/{4(64+zeta+eta)^2}]v=0.

Substitute zeta=8e^alpha and eta=8e^beta only in a presently available
local complex germ. Multiplying by zeta eta gives the coefficient c_hat
in S.md. This computation asserts no continuation of the germ yet.
On the real slice the equation is

    F_(tt)+F_(theta theta)+c(t,theta)F=0,
    c(t,theta)=4c_hat(t+i theta,t-i theta).               (1.2)

There are no first-order terms. The coefficient c is real analytic and
real valued for real t,theta. Its exact value is

    c(t,theta)=64e^(2t)
                   [1+1/{4(32+8e^t cos(theta))^2}].       (1.3)

The circle of minor radius 8 is t=0. The known exterior field defines
F for 0<=t<L, and native be009316fe50f7a8, proof section 1, gives the
matching analytic germ for a small negative t uniformly around the circle.
In particular this germ vanishes at t=0. That native fact supplies no
numerical depth, and none is inferred from it.

For later complex estimates, the known real field on each compact exterior
strip 0<=t<=T_1<L has a common positive holomorphic neighborhood and finite
sup norm. One may see this without an interior continuation assumption:
away from t=0 use the actual source identity of edce6d1507222d53,

    U_B(x)=p(x)-integral_(boundary B) Phi_k(x-y)q_B(y)dS_y,

only for exterior x. On a compact set separated from the wall, choose the
square root in Phi_k(z)=exp(ik sqrt(z dot z))/(4pi sqrt(z dot z)) near its
positive real value. Its power series and every fixed derivative converge
uniformly in the boundary integration variable. This gives the exterior
holomorphic extensions. Near t=0 use the paid be009 collar. Local extensions
agree on real open overlaps and hence on smaller complex overlaps.
A finite cover of one compact angular period supplies a common width.
Translating by angular periods gives a periodic extension in a sufficiently
small neighborhood of that real strip. The same construction applies to
its first and higher fixed derivatives.


exec
/bin/bash -lc "sed -n '302,471p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 0. Fixed outgoing inverse, regularity, and the exact inputs

Use the definitions and normal in the statement. Native
`edce6d1507222d53`, part1, provides smooth complete outgoing Dirichlet
fields and, for any two such fields with traces \(f,g\), the identity
\[
\int_\Gamma\{\overline f\Lambda_Dg-g\overline{\Lambda_Df}\}\,dS
=\frac{ik}{8\pi^2}\int_{\mathbb S^2}
                   F_g\overline{F_f}\,d\omega.
\tag{0.1}
\]
Its normal is the same material-outward normal as ours; its normalization
is FF4. Native `2c98210dc59fde04`, part1, gives a finite nonzero
tangential Taylor jet of the actual \(q\) at every point of \(\Gamma\).
Only this finite-order consequence, not its stronger phase-current
conclusions, is needed in Section6.

Here are the fixed-inverse details needed when differentiating or using
interior sources. They also identify why real interior eigenfrequencies
cause no restriction. Choose \(R\) so large that the deformation is
identically the identity near and outside \(S_R\), and put
\(X=B_R\setminus\overline D\). Let
\(\mathcal V=\{u\in H^1(X):u|_\Gamma=0\}\). The full exterior-sphere
outgoing DtN, denoted \(T_R\), is diagonal in all spherical harmonics:
\[
(T_R)_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)},
\quad
\operatorname{Im}(T_R)_\ell
=\frac1{kR^2|h_\ell^{(1)}(kR)|^2}>0,
\quad \ell=0,1,\ldots .
\tag{0.2}
\]
The Wronskian of the real and imaginary radial solutions is \(1/z^2\),
so none of these denominators vanishes on \(z>0\). At fixed \(kR\),
\((T_R)_\ell=-(\ell+1)/R+O((\ell+1)^{-1})\). For clarity, the latter
estimate follows by factoring the exact finite outgoing expression as
\[
h_\ell^{(1)}(z)=-i(2\ell-1)!!z^{-\ell-1}e^{iz}B_\ell(z),\quad
B_\ell(z)=\sum_{m=0}^{\ell}\frac{(-iz)^m}{m!}
 \prod_{j=0}^{m-1}\frac{2(\ell-j)}{2\ell-j}.
\]
For \(\ell\ge1\), the product differs from one by at most
\(m(m-1)/(2\ell)\). The missing exponential tail is bounded using
\(m^2/\ell\ge1\) for \(m>\ell\). Thus on any fixed complex disk
\(B_\ell=e^{-iz}+O(\ell^{-1})\), with differentiated estimates from
Cauchy's formula. This gives the displayed asymptotic. The \(\ell=0\)
mode is retained separately, not discarded.

The form
\[
\mathfrak a(u,v)=\int_X(\nabla u\cdot\nabla\overline v-k^2u\overline v)
 -\langle T_R\gamma_Ru,\gamma_Rv\rangle
\tag{0.3}
\]
is Fredholm of index zero on \(\mathcal V\). Indeed, replacing \(T_R\)
by the real diagonal \(-(\ell+1)/R\) and deleting \(-k^2\) gives a
coercive form. Its gradient and positive outer trace terms control the
\(H^1\) norm: otherwise Rellich compactness gives a nonzero constant
limit with zero outer trace. The set \(X\) is connected, since exterior
paths may have excursions outside \(B_R\) replaced in the obstacle-free
spherical collar. The volume inclusion \(H^1\to L^2\) is compact, and
the difference of sphere operators is compact
\(H^{1/2}(S_R)\to H^{-1/2}(S_R)\) by its diagonal estimate.

If \(\mathfrak a(u,v)=0\) for all \(v\), taking the imaginary part at
\(v=u\) and using (0.2) kills every outer trace coefficient. Extend by
the full outgoing series; the extension vanishes outside the sphere,
and unique continuation makes \(u=0\). Hence (0.3) is invertible.
Unique continuation here is for the constant-coefficient Helmholtz
equation in its actual connected fluid; interior analyticity also follows
by making \(e^{kt}u(x)\) harmonic in four real variables. No material
region is filled with a solution.

A boundary lift and (0.3) solve any smooth boundary trace or compactly
supported volume source. The inverse bounds the \(H^1\) norm by the
appropriate data norms. Fixed-chart Dirichlet elliptic estimates give,
on a smaller collar, \(H^{N+2}\) control by \(H^N\) source and the
\(H^1\) norm. To obtain these estimates one flattens the smooth wall,
uses tangential difference quotients of a cutoff equation, and uses the
equation's nonzero second normal coefficient to recover normal
derivatives; iteration gives each finite \(N\). The same estimates apply
uniformly to a sufficiently small smooth coefficient perturbation on
these fixed charts. In particular \(\Lambda_D:C^\infty\to C^\infty\)
is continuous. These are fixed-geometry statements.

This fixed-inverse argument and the exact formulas in (0.2) are the
carrying construction of historical C054, Appendix F, reproduced at the
scope needed here. Its original proof and review identities are in
SOURCE_SCOPE.md and the preserved source text. They are not new outputs
of this round. The full proposition here remains author-only.

## 1. Actual shape derivative and the scalar material pullback

Extend \(h\nu\) smoothly in a compact tubular neighborhood of the
complete wall, using the nearest-wall projection and a normal cutoff.
For instance, for \(x=y+r\nu(y)\), use
\(V(x)=\chi(r)h(y)\nu(y)\), and extend by zero beyond the collar.
Choose \(\Phi_t=\mathrm{Id}+tV\) for small \(t\); any other smooth
deformation with the same velocity gives the same first derivative.
These are ambient diffeomorphisms, so material connectedness, wall
connectedness, exterior connectedness, and embedded topology persist.

Write \(w_t=U_t\circ\Phi_t\), \(F_t=D\Phi_t\), \(J_t=\det F_t\).
On the fixed \(X\), its variational form has coefficients
\[
A_t=J_tF_t^{-1}F_t^{-T},\qquad n_t=J_t,
\]
and the same whole outer-sphere operator \(T_R\). Its fixed load is
\[
\ell_p(v)=\langle\partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle.
\tag{1.1}
\]
It is fixed because \(p\) is fixed in physical coordinates and
\(\Phi_t\) is the identity near the sphere. The coefficients and the
form are differentiable in operator norm \(\mathcal V\to\mathcal V^*\).
The fixed inverse from Section0 and a Neumann series imply
\(w_t\) is differentiable in \(H^1\). In each fixed collar chart,
the difference-quotient equations have smooth coefficients converging
in every finite coefficient norm. Applying the estimates of Section0
to their remainders gives convergence in every fixed \(H^N\) on a
smaller collar. Finite covering and Sobolev embedding give differentiability
in every smooth seminorm up to the wall. This argument asks for no
uniform estimates over unrelated geometries.

Let \(\dot w=\partial_tw_t|_0\) and
\(v_h=\dot w-V\cdot\nabla U\). Differentiating the physical equation on
compact subsets of \(G\) gives \((\Delta+k^2)v_h=0\). Its trace is
\(-h q\), since \(w_t|_\Gamma=0\) and \(\nabla_\Gamma U=0\). Outside
\(S_R\), the original incident field has derivative zero, and the
derivative satisfies the same outgoing sphere relation. Consequently
\[
v_h=-\mathcal P_D(hq).
\tag{1.2}
\]
This is an actual derivative of the original incident problem. It is
not a choice of independent complex Dirichlet data.

The unit-normal transport is
\[
\nu_t(\Phi_ty)=\frac{F_t(y)^{-T}\nu(y)}{|F_t(y)^{-T}\nu(y)|},
\qquad \dot\nu=-\nabla_\Gamma h
\]
for the purely normal wall velocity. Differentiating the gradient
pullback gives
\[
\left.\partial_t[\nabla U_t(\Phi_ty)]\right|_0
=\nabla\dot w-(DV)^T\nabla U
=\nabla v_h+D^2U\,V.
\]
Thus
\[
\dot{\widetilde q}_0
=\partial_\nu v_h+h\partial_{\nu\nu}U
                  -\nabla_\Gamma h\cdot\nabla_\Gamma U.
\tag{1.3}
\]
In fluid Fermi coordinates the Laplacian at the wall is
\(\partial_{\nu\nu}+H\partial_\nu+\Delta_\Gamma\), with
\(H=\operatorname{div}_\Gamma\nu\). The zero trace and Helmholtz
equation therefore give \(\partial_{\nu\nu}U=-Hq\).
Combining this with (1.2) proves (S1) and (S2).

If one instead pulls back the density \(q_t\,dS_t\), its area derivative
adds \(Hhq\); that is a different convention. A tangential wall velocity
would add tangential material transport. Neither change is made here.
The scalar identities agree with the smooth normal-velocity case of
Escapil-Inchauspé–Jerez-Hanckes, arXiv:2011.10344v1, Theorem13,
(20) and (26); the derivation above specifies all transport terms
independently of the paper's material-derivative notational issues.


exec
/bin/bash -lc "rg -n -A 70 -B 8 '"'^## 4'"\\.|finite real|Fourier profile|Choose ONCE' ../fact_graph/facts/ac6edaca56e3ddfa.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
78-P proves, internally, the following actual small-gap mechanism:
79-
80- gδ/δ→-q0 in C¹,
81- ||Obs Pδ,Yδ(·)-Obs P0,Y0(·)||C¹(T²;Yplus)≤Cδ,           (S3)
82- δ^-1 Obs Lδ^-→Z0=-J0(θ*+π)q0(y)Obs(P0,y-P0,Ty)/2≠0,  (S4)
83-
84-where Lδ^-=(Lδ-TLδ)/2. Put z0=||Z0||X. First choose a real smooth
85-T-odd two-lobe function f_lob with
86:||Obs E0(q0 f_lob)-Z0||Yplus≤z0/16. Then choose ONCE a finite real
87-trigonometric polynomial f=f_N in (θ,φ), T-odd, such that
88-
89- ||V0-Z0||Yplus≤z0/8, V0=Obs E0(q0 f).                 (S5)
90-
91-Its Fourier order N and every F_j=||f||C^j(Σ) are fixed at this stage.
92-The polynomial is nonzero and real analytic, so its zero set contains
93-no open surface patch. A real polynomial approximation is selected from
94-the actual q0 and Poisson response; no abstract positive pairing is an
95-input. Choose one smaller initial continuation width and one positive
96-gap δ, before n,h, so that (S1) holds and
97-
98- gpair=(Obs Lδ,V0)_R≥δ z0²/2>0.
99- L=Obs Lδ, ell=||L||X, v0=||V0||X,
100- η=gpair/(ell v0)>0, μ=η/8, t0=1/4.                   (S6)
101-
102-η≤1. No lower bound uniform as δ→0 is asserted. The choice is a new
103-initial member, not an alteration of any previously qualified instance.
104-
105-## Independent geometry, actual class, and the rule
106-
107-The geometrically permitted envelope G consists of pairs of independent
108-smooth ambient diffeomorphisms (ΨD,ΨB), identity outside |x|<44/k, with
109-displacement <1/k, finite derivatives and inverse derivatives of every
110-fixed order, applied to a fixed positive-scale reference D* and B0.
111-Their images must be strictly nested legal CB bodies with the stated
112-positive reach/channel and observation clearances. No requirement
113-identifies the two maps. In particular an outer map need not fix D* as
114-an ambient map: it is simply not applied to D*. Every smooth complete
115-inner or outer ordinary velocity is permitted when its actual costs,
116-geometry and the eligibility tests below are met.
117-
118-Here is the first-use chart inside G, not a declaration that every future
119-permitted state has this chart. Fix a two-sided collar of Σ of width
120-ρ0>0 independent of δ and small enough to lie in |x|<41/k. For a real
121-smooth height b set
122-
123- Ψ_b(y+rν0(y))=y+rν0(y)+χ(r)b(y)ν0(y), B_b=Ψ_b(B0),    (S7)
124-
125-with a fixed smooth cutoff χ=1 near zero and zero at the collar edges.
126-The displacement has support on the COMPLETE wall, and ρ0 is not
127-decreased to avoid D*. A fixed radius rB>0, chosen from B0 and f before
128-n,h, gives global invertibility, positive outer reach r_out, uniform
129-complete weak inverse K_B and strong conormal bounds on ||b||C6≤rB.
130-It also gives v0/2<||V_b||X<2v0 there after a shrink. Define
131-
132- ν_b(Ψ_b y)=DΨ_b(y)^(-T)ν0/|DΨ_b(y)^(-T)ν0|,
133- f_b(Ψ_b y)=f(y) ν0(y)·ν_b(Ψ_b y),
134- V_b=Obs E_Bb(q_b f_b), q_b=∂ν_b U_Bb.                 (S8)
135-
136-This is a reference-vector transport rule fixed before the update. It
137-does not recompute a favorable profile from a desired output. The dot
138-product is positive on the chart, so f_b has no open zero patch.
139-All physical surface areas use det(DΨ_b)|DΨ_b^-Tν0| dS0.
140-
141-P derives, throughout ||b||C6≤rB and admissible straight segments,
142-
143- ||R(D,B_b+af)-R(D,B_b)+aV_b||Yplus≤M a²,
144- ||V_b+af-V_b||Yplus≤Lresp |a|.                       (S9)
145-
146-Here R(D,B)=Obs(U_B-U_D), and D is fixed during this segment. M and
147-Lresp are explicit finite expressions in the complete inverse, fixed
148-load, coefficient derivatives and sphere observation norm. They are
149-not assumed physical response prices. All of these constants precede
150-the final n,h choices. The complete inner inverse remains in the pair
151-operator even though its perturbation is zero.
152-
153-Set v_-=v0/2, v_+=2v0, F_j^+=max(1,F_j), C_*=max(1,M,Lresp), and
154-choose before n,h
155-
156- e_* = min{1, v_-²/(64 t0 C_*),
--
290-source expansion and positive-scale transfer), 9c6765dbbdd8695f (complete
291-outgoing inverse, physical kernel and finite-norm material regularity),
292-and edce6d1507222d53 part 1 (complete Dirichlet field and Green/FF4
293-conventions). Their historical AUTHOR headings do not override their
294-native graph membership. Native 9777c4cd61c4e2fd is used only in the
295-scope screen at its original exact nested-endpoint analyticity scope.
296-
297-We use no new external theorem as a black box and no advice as truth.
298:Choose the actual phase point, smooth approximation and Fourier profile
299-first. Choose the complete outer coordinate/coefficient neighborhood from
300-B0 and this profile. Choose a sufficiently small initial δ, then the full
301-L, η and the residual cap. Choose n once, its finite routes/source data,
302-then h once. Only then record the complete inner inverse and actual chart
303-constants. Their possibly extreme h dependence is never absorbed into an
304-outer price. All qualifications precede the executed update. Detailed
305-source restrictions and the single intersection appear in §8.
306-
307-In §§1–3, B=B0, W=W0, q=q0, Ω is the complete truncated exterior, and κ0 is
308-the norm of its entire outgoing inverse. These notations are local. The
309-symbols (S1)–(S4) are the corresponding definitions in this statement.
310-
311-## 1. The actual conormal supplies one common phase point
312-
313-The boundary and W are real analytic by be009. The restrictions
314-q(θ)=q_B(Y0(θ,φ)) and all its meridional derivatives are analytic
315-periodic functions. Rotations about d preserve B and p; uniqueness
316-of the full physical scattering problem, and then uniqueness of
317-the analytic continuation, show independence of φ.
318-
319-First, q cannot have one constant complex phase. Suppose
320-Im(exp(-iχ)q)=0 everywhere. The real Helmholtz solution
321-v=Im(exp(-iχ)U_B) has both zero value and zero normal derivative
322-on the complete wall. Extend it by zero across one wall patch.
323-Integration by parts against a compact smooth test has no surface
324-term: the value kills the derivative-of-test term and the normal
325-derivative kills the test term. Thus the extension solves the
326-constant-coefficient Helmholtz equation distributionally. Local
327-elliptic regularity and analyticity, followed by uniqueness on the
328-connected G_B, make v zero there. Along x=td at infinity, however,
329-v(td)=sin(kt-χ)+O(t^-1). A sequence with the sine equal to one
330-contradicts that equality. This also rules out q identically zero.
331-
332-If Im(conj(q)q') vanished identically, take an interval where q≠0.
333-The derivative of its argument there is Im(q'/q)=0. Hence q has a
334-constant phase on that interval. The real analytic function
335-Im(exp(-iχ)q) then vanishes on the entire meridian, a contradiction.
336-Consequently the open set
337-
338- O_phase={θ: Im(conj(q(θ))q'(θ))≠0}
339-
340-is nonempty. A nonzero real analytic complex function of one real
341-variable has isolated zeros unless it is identically zero: at a
342-zero, a first nonzero Taylor coefficient isolates it; if no such
343-coefficient exists, the analytic function vanishes near the zero.
344-Compactness of the circle makes the zero set of q finite.
345-Choose a prospective θ_* in O_phase avoiding the finitely many
346-points for which q(θ_*+π)=0. This choice uses only B and p.
347-
348-The actual parallel trace has the exact Taylor integral
349-
350- gδ(θ)=-δq(θ)
351-   +δ²∫_0^1(1-t)∂_ν²W(Y0(θ,φ)-tδν(Y0(θ,φ)))dt.         (1.1)
352-
353-Here ∂_ν² denotes the second derivative along that fixed normal
354-line, not a changing coordinate vector field. Differentiating
355-the integral with respect to θ includes derivatives of the point
356-and of ν. They are bounded on the compact analytic collar.
357-It follows that
358-
359- ||gδ/δ+q||_C1≤C_gδ.                                    (1.2)
360-
361-In particular δ^-2 Im(conj(gδ)gδ') converges uniformly to
362-Im(conj(q)q'), and gδ(θ_*+π)/δ tends to -q(θ_*+π)≠0.
363-There is a positive δ_phase for which both affc phase conditions
364-hold at this SAME θ_* for every 0<δ<δ_phase.
365-
366-This argument uses original Cauchy data and the coefficient-one
367-plane. It does not prescribe a boundary density or choose a new
368-physical illumination.
--
568-
569- Re K_B(z,y)=(2π)^-1|z-y|^-3+O(|z-y|^-2),               (3.2)
570-
571-with its physical-area convention. This cannot cancel a smooth
572-term. The points y and Ty are distinct because their cylindrical
573-radius is at least 24/k. Since J0>0 and q_B(y)≠0, Z0≠0.
574-Put z0=||Z0||_X>0.
575-
576:## 4. Fixing a global analytic profile from the actual response
577-
578-Choose a small coordinate disk O about y, disjoint from TO. Since
579-q0(y)≠0, choose it so |q0| has a positive lower bound there. By §2,
580-z↦q0(z)[Obs P0,z-Obs P0,Tz] is C¹ into Yplus. A nonnegative smooth
581-bump β supported in O and normalized by ∫Σβ dS0=1 gives
582-
583- f_lob=-J0(θ*+π)(β-β∘T)/2,
584- Obs E0(q0 f_lob)
585-   =-J0(θ*+π)/2 ∫Σ β(z)q0(z)[Obs P0,z-Obs P0,Tz]dS0.   (4.1)
586-
587-Uniform continuity makes its difference from Z0 at most z0/16 by
588-choosing the disk sufficiently small. All quantities are actual fixed
589-B0 data. The real function f_lob is smooth and odd under T.
590-
591-Pull f_lob back to the entire parameter torus. Write its Fourier
592-coefficients as c_m, m in Z². Repeated periodic integration by parts
593-gives |c_m|≤C_J(1+|m|)^(-J) for every fixed J. Thus symmetric partial
594-sums converge with their derivatives through order six: the tail is
595-bounded by C_J∑_|m|>N (1+|m|)^(6-J), which tends to zero for J>8.
596-Use a symmetric rectangular cutoff and project onto the T-odd part;
597-conjugate symmetry preserves reality. Only odd φ frequencies survive.
598-The resulting f_N is a real trigonometric polynomial on the whole Σ.
599-
600-Let K0=sup_z ||Obs P0,z||Yplus and Q0=supΣ|q0|. The PHYSICAL-area
601-representation gives the concrete response error bound
602-
603- ||Obs E0(q0(f_N-f_lob))||Yplus
604- ≤ |Σ| K0 Q0 ||f_N-f_lob||∞.                           (4.2)
605-
606-Choose once a finite N making this at most z0/16. Fix f=f_N from now
607-on, including its entire sequence F_j. Then ||V0-Z0||≤z0/8, so
608-7z0/8≤v0≤9z0/8. In particular f is not zero. A trigonometric
609-polynomial that vanishes on an open real patch vanishes identically:
610-its Taylor series at an interior point vanishes, and overlapping
611-analytic charts propagate this on the connected torus. Therefore the
612-support of f is the entire Σ, although a sign-changing odd f has zeros.
613-
614-For δ small enough that ||δ^-1Lδ^--Z0||Yplus≤z0/8, half-turn
615-orthogonality in the EXACT master norm gives
616-
617- δ^-1(Lδ,V0)_R
618- ≥ (Z0,V0)_R-(z0/8)v0
619- ≥ (7/8)z0²-(9/64)z0²=47z0²/64≥z0²/2.               (4.3)
620-
621-The even passive term was canceled only in this pairing, not in Lδ
622-or any residual or norm. There is no bound on rδ uniform near zero.
623-Take one δ satisfying this, the phase conditions and all initial
624-geometric requirements, with 4δ<ε_available and δ<1/(2k). Declare
625-the initial be009 collar width ε_B=4δ, so its prescribed
626-min(ε_B/4,1/(2k)) equals this δ. No qualified old member is changed.
627-Now freeze L, ell, gpair, η, μ and t0 from S. All are finite, ell>0,
628-η>0, and the Fourier order was selected before this gap freeze and
629-before n,h. The preliminary outer constants in §5 can be computed
630-before δ; if §5 is read after this paragraph, they still depend only
631-on B0,f and its fixed collar, not on δ or a microscopic design.
632-
633-## 5. A common complete forward neighborhood and actual transport
634-
635-### 5.1. Geometry independent of the inner material
636-
637-Choose ρ0<min(reach(Σ)/8,1/(4k)) and a complete Fermi atlas.
638-Choose χ=1 for |r|≤ρ0/3 and supported in |r|<ρ0. For a height b
639-let H_b=χ(r)b(y)ν0(y) and Ψ_b=I+H_b. There are fixed finite A_j
640-with ||H_b||Cj≤A_j||b||Cj. Each A_j is obtained by the finite
641-product and chain rules on the fixed atlas and includes
642-ρ0^(-i)||χ_fixed^(i)||∞ for all i≤j and every coordinate derivative.
643-The collar lies in |x|<41/k. It is NOT required to avoid Cδ or D*.
644-The independent inner map is I during our executed path.
645-
646-On a preliminary C6 ball of radius r_pre, choose A_1 r_pre<1/4

codex
The three cited facts support the scopes used here: the fixed Fourier profile, the real outgoing solver, and the continuation at \(a=0\). I’m now checking the new complex inverse argument, especially whether kernel transport preserves both boundary conditions.
codex
The kernel-transport recurrence and the physical normal-derivative formula check out so far. I’m now checking the short Cauchy solve and the later mode sum, where the angular-width estimates must support one common parameter disk and continuation domain.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

codex
The trace estimate and mode-continuation argument check out so far, including the gluing that covers the rotation axis through the unchanged exterior. I’m applying the reference-checking skill now to verify the three papers cited for method context.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Grenier Nguyen 1912.00896v1 generator functions Fourier product derivative shrinking radius ...
web search: 
web search: https://arxiv.org/pdf/1912.00896v1
web search: 
web search: "0905.1277" Autin ...
web search: 
web search: https://arxiv.org/pdf/0905.1277
web search: 
web search: 'Lemma 6'
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The primary sources match the method attributions; none is used to justify a theorem application outside its setting. I’m applying the report-synthesis skill now and checking that the verdict covers all three numbered conclusions and the fixed-domain claims.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4ccbda763c5ef51b0583f24760b11ce94ff49332
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete statement, proof sections 1–11, consumer clarifications, and domain/cost ledger in textual order by text-only reasoning. All three numbered conclusions follow at the stated local parameter scope. The statements of ac6edaca56e3ddfa, 9c6765dbbdd8695f, and b0d83d237e1e7fff were checked, together with the cited profile construction and real-inverse proof passages. They supply the fixed actual Fourier profile, complete real outgoing inverse and regularity, and identification of the original deep field, respectively. No inherited unproven narrowing or violation of P1, P3, P5, or P6 was found. The stronger response-selection properties of the fixed profile are not needed for these analytic conclusions.\n\nIn sections 1–4, the cutoff derivative bound and the sector bound for rho_z give the claimed strong ellipticity throughout the requested closed strip. The fixed-measure weak formulation is Fredholm of index zero. The recurrence for X^n u yields a uniform factorial bound, and its convergent transport series preserves both zero inner trace and the complete outgoing sphere condition. Finite imaginary steps therefore transport any hypothetical nonzero kernel vector to the trivial real kernel. This establishes the complex inverse and its compact-set bounds without assuming complex uniqueness.\n\nIn sections 5–8, the fixed finite Fourier profile permits a single sufficiently small graph-parameter disk over both prescribed angular shift ranges. The Neumann argument and finite elliptic estimates give joint holomorphy and the claimed DtN bounds. Equations (6.2)–(6.3) correctly retain the physical scalar normal derivative. The ordered normal Cauchy series converges with the stated width loss, and matching its Cauchy data identifies it with the actual exterior solution. Evaluation at s=-a fbar consequently gives the actual Eulerian traces. Parameter Cauchy estimates and azimuthal contour shifts prove (S3); differentiation of the actual wall identity gives (S2), and rotational covariance gives the stated finite azimuthal support.\n\nIn sections 9–10, the scalar gauge, potential bound, and generator inequality retain all modal terms. The projected equations converge on strictly smaller cones by the supplied coefficient-tail estimate. Summation over all azimuthal modes leaves positive poloidal width and at least four units of azimuthal width. The modal layer and unchanged exterior overlap and cover the whole claimed deep exterior, including the axis through the unchanged exterior piece. Matching and unique continuation give the unique physical continuation and its identification at a=0. The housing shell has fixed positive domain margins; elliptic estimates, parameter Cauchy estimates, and the harmonic lift establish (S4) and a common Cartesian complex neighborhood without choosing a new disk for derivative orders.\n\nThe arXiv theorem searches returned no exact matches for the method references, so the primary texts were checked through web retrieval: [Grenier–Nguyen, sections 1–2](https://arxiv.org/pdf/1912.00896v1), [Nicholls–Reitich, section 4](https://homepages.math.uic.edu/~nicholls/papers/Final/shapedefccc.josa.pdf), and [Autin, sections 5.2–5.3 and Lemma 6, version 1](https://arxiv.org/pdf/0905.1277). These support the stated method attributions. Their different ambient settings are not imported as premises; the necessary boundary, convergence, and continuation arguments are supplied internally. No first-H amplitude or exact equal-far-field pair conclusion is inferred.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4ccbda763c5ef51b0583f24760b11ce94ff49332
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete statement, proof sections 1–11, consumer clarifications, and domain/cost ledger in textual order by text-only reasoning. All three numbered conclusions follow at the stated local parameter scope. The statements of ac6edaca56e3ddfa, 9c6765dbbdd8695f, and b0d83d237e1e7fff were checked, together with the cited profile construction and real-inverse proof passages. They supply the fixed actual Fourier profile, complete real outgoing inverse and regularity, and identification of the original deep field, respectively. No inherited unproven narrowing or violation of P1, P3, P5, or P6 was found. The stronger response-selection properties of the fixed profile are not needed for these analytic conclusions.\n\nIn sections 1–4, the cutoff derivative bound and the sector bound for rho_z give the claimed strong ellipticity throughout the requested closed strip. The fixed-measure weak formulation is Fredholm of index zero. The recurrence for X^n u yields a uniform factorial bound, and its convergent transport series preserves both zero inner trace and the complete outgoing sphere condition. Finite imaginary steps therefore transport any hypothetical nonzero kernel vector to the trivial real kernel. This establishes the complex inverse and its compact-set bounds without assuming complex uniqueness.\n\nIn sections 5–8, the fixed finite Fourier profile permits a single sufficiently small graph-parameter disk over both prescribed angular shift ranges. The Neumann argument and finite elliptic estimates give joint holomorphy and the claimed DtN bounds. Equations (6.2)–(6.3) correctly retain the physical scalar normal derivative. The ordered normal Cauchy series converges with the stated width loss, and matching its Cauchy data identifies it with the actual exterior solution. Evaluation at s=-a fbar consequently gives the actual Eulerian traces. Parameter Cauchy estimates and azimuthal contour shifts prove (S3); differentiation of the actual wall identity gives (S2), and rotational covariance gives the stated finite azimuthal support.\n\nIn sections 9–10, the scalar gauge, potential bound, and generator inequality retain all modal terms. The projected equations converge on strictly smaller cones by the supplied coefficient-tail estimate. Summation over all azimuthal modes leaves positive poloidal width and at least four units of azimuthal width. The modal layer and unchanged exterior overlap and cover the whole claimed deep exterior, including the axis through the unchanged exterior piece. Matching and unique continuation give the unique physical continuation and its identification at a=0. The housing shell has fixed positive domain margins; elliptic estimates, parameter Cauchy estimates, and the harmonic lift establish (S4) and a common Cartesian complex neighborhood without choosing a new disk for derivative orders.\n\nThe arXiv theorem searches returned no exact matches for the method references, so the primary texts were checked through web retrieval: [Grenier–Nguyen, sections 1–2](https://arxiv.org/pdf/1912.00896v1), [Nicholls–Reitich, section 4](https://homepages.math.uic.edu/~nicholls/papers/Final/shapedefccc.josa.pdf), and [Autin, sections 5.2–5.3 and Lemma 6, version 1](https://arxiv.org/pdf/0905.1277). These support the stated method attributions. Their different ambient settings are not imported as premises; the necessary boundary, convergence, and continuation arguments are supplied internally. No first-H amplitude or exact equal-far-field pair conclusion is inferred.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the complete statement, proof sections 1–11, consumer clarifications, and domain/cost ledger in textual order by text-only reasoning. All three numbered conclusions follow at the stated local parameter scope. The statements of ac6edaca56e3ddfa, 9c6765dbbdd8695f, and b0d83d237e1e7fff were checked, together with the cited profile construction and real-inverse proof passages. They supply the fixed actual Fourier profile, complete real outgoing inverse and regularity, and identification of the original deep field, respectively. No inherited unproven narrowing or violation of P1, P3, P5, or P6 was found. The stronger response-selection properties of the fixed profile are not needed for these analytic conclusions.\n\nIn sections 1–4, the cutoff derivative bound and the sector bound for rho_z give the claimed strong ellipticity throughout the requested closed strip. The fixed-measure weak formulation is Fredholm of index zero. The recurrence for X^n u yields a uniform factorial bound, and its convergent transport series preserves both zero inner trace and the complete outgoing sphere condition. Finite imaginary steps therefore transport any hypothetical nonzero kernel vector to the trivial real kernel. This establishes the complex inverse and its compact-set bounds without assuming complex uniqueness.\n\nIn sections 5–8, the fixed finite Fourier profile permits a single sufficiently small graph-parameter disk over both prescribed angular shift ranges. The Neumann argument and finite elliptic estimates give joint holomorphy and the claimed DtN bounds. Equations (6.2)–(6.3) correctly retain the physical scalar normal derivative. The ordered normal Cauchy series converges with the stated width loss, and matching its Cauchy data identifies it with the actual exterior solution. Evaluation at s=-a fbar consequently gives the actual Eulerian traces. Parameter Cauchy estimates and azimuthal contour shifts prove (S3); differentiation of the actual wall identity gives (S2), and rotational covariance gives the stated finite azimuthal support.\n\nIn sections 9–10, the scalar gauge, potential bound, and generator inequality retain all modal terms. The projected equations converge on strictly smaller cones by the supplied coefficient-tail estimate. Summation over all azimuthal modes leaves positive poloidal width and at least four units of azimuthal width. The modal layer and unchanged exterior overlap and cover the whole claimed deep exterior, including the axis through the unchanged exterior piece. Matching and unique continuation give the unique physical continuation and its identification at a=0. The housing shell has fixed positive domain margins; elliptic estimates, parameter Cauchy estimates, and the harmonic lift establish (S4) and a common Cartesian complex neighborhood without choosing a new disk for derivative orders.\n\nThe arXiv theorem searches returned no exact matches for the method references, so the primary texts were checked through web retrieval: [Grenier–Nguyen, sections 1–2](https://arxiv.org/pdf/1912.00896v1), [Nicholls–Reitich, section 4](https://homepages.math.uic.edu/~nicholls/papers/Final/shapedefccc.josa.pdf), and [Autin, sections 5.2–5.3 and Lemma 6, version 1](https://arxiv.org/pdf/0905.1277). These support the stated method attributions. Their different ambient settings are not imported as premises; the necessary boundary, convergence, and continuation arguments are supplied internally. No first-H amplitude or exact equal-far-field pair conclusion is inferred.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4ccbda763c5ef51b0583f24760b11ce94ff49332
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete statement, proof sections 1–11, consumer clarifications, and domain/cost ledger in textual order by text-only reasoning. All three numbered conclusions follow at the stated local parameter scope. The statements of ac6edaca56e3ddfa, 9c6765dbbdd8695f, and b0d83d237e1e7fff were checked, together with the cited profile construction and real-inverse proof passages. They supply the fixed actual Fourier profile, complete real outgoing inverse and regularity, and identification of the original deep field, respectively. No inherited unproven narrowing or violation of P1, P3, P5, or P6 was found. The stronger response-selection properties of the fixed profile are not needed for these analytic conclusions.\n\nIn sections 1–4, the cutoff derivative bound and the sector bound for rho_z give the claimed strong ellipticity throughout the requested closed strip. The fixed-measure weak formulation is Fredholm of index zero. The recurrence for X^n u yields a uniform factorial bound, and its convergent transport series preserves both zero inner trace and the complete outgoing sphere condition. Finite imaginary steps therefore transport any hypothetical nonzero kernel vector to the trivial real kernel. This establishes the complex inverse and its compact-set bounds without assuming complex uniqueness.\n\nIn sections 5–8, the fixed finite Fourier profile permits a single sufficiently small graph-parameter disk over both prescribed angular shift ranges. The Neumann argument and finite elliptic estimates give joint holomorphy and the claimed DtN bounds. Equations (6.2)–(6.3) correctly retain the physical scalar normal derivative. The ordered normal Cauchy series converges with the stated width loss, and matching its Cauchy data identifies it with the actual exterior solution. Evaluation at s=-a fbar consequently gives the actual Eulerian traces. Parameter Cauchy estimates and azimuthal contour shifts prove (S3); differentiation of the actual wall identity gives (S2), and rotational covariance gives the stated finite azimuthal support.\n\nIn sections 9–10, the scalar gauge, potential bound, and generator inequality retain all modal terms. The projected equations converge on strictly smaller cones by the supplied coefficient-tail estimate. Summation over all azimuthal modes leaves positive poloidal width and at least four units of azimuthal width. The modal layer and unchanged exterior overlap and cover the whole claimed deep exterior, including the axis through the unchanged exterior piece. Matching and unique continuation give the unique physical continuation and its identification at a=0. The housing shell has fixed positive domain margins; elliptic estimates, parameter Cauchy estimates, and the harmonic lift establish (S4) and a common Cartesian complex neighborhood without choosing a new disk for derivative orders.\n\nThe arXiv theorem searches returned no exact matches for the method references, so the primary texts were checked through web retrieval: [Grenier–Nguyen, sections 1–2](https://arxiv.org/pdf/1912.00896v1), [Nicholls–Reitich, section 4](https://homepages.math.uic.edu/~nicholls/papers/Final/shapedefccc.josa.pdf), and [Autin, sections 5.2–5.3 and Lemma 6, version 1](https://arxiv.org/pdf/0905.1277). These support the stated method attributions. Their different ambient settings are not imported as premises; the necessary boundary, convergence, and continuation arguments are supplied internally. No first-H amplitude or exact equal-far-field pair conclusion is inferred.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the complete statement, proof sections 1–11, consumer clarifications, and domain/cost ledger in textual order by text-only reasoning. All three numbered conclusions follow at the stated local parameter scope. The statements of ac6edaca56e3ddfa, 9c6765dbbdd8695f, and b0d83d237e1e7fff were checked, together with the cited profile construction and real-inverse proof passages. They supply the fixed actual Fourier profile, complete real outgoing inverse and regularity, and identification of the original deep field, respectively. No inherited unproven narrowing or violation of P1, P3, P5, or P6 was found. The stronger response-selection properties of the fixed profile are not needed for these analytic conclusions.\n\nIn sections 1–4, the cutoff derivative bound and the sector bound for rho_z give the claimed strong ellipticity throughout the requested closed strip. The fixed-measure weak formulation is Fredholm of index zero. The recurrence for X^n u yields a uniform factorial bound, and its convergent transport series preserves both zero inner trace and the complete outgoing sphere condition. Finite imaginary steps therefore transport any hypothetical nonzero kernel vector to the trivial real kernel. This establishes the complex inverse and its compact-set bounds without assuming complex uniqueness.\n\nIn sections 5–8, the fixed finite Fourier profile permits a single sufficiently small graph-parameter disk over both prescribed angular shift ranges. The Neumann argument and finite elliptic estimates give joint holomorphy and the claimed DtN bounds. Equations (6.2)–(6.3) correctly retain the physical scalar normal derivative. The ordered normal Cauchy series converges with the stated width loss, and matching its Cauchy data identifies it with the actual exterior solution. Evaluation at s=-a fbar consequently gives the actual Eulerian traces. Parameter Cauchy estimates and azimuthal contour shifts prove (S3); differentiation of the actual wall identity gives (S2), and rotational covariance gives the stated finite azimuthal support.\n\nIn sections 9–10, the scalar gauge, potential bound, and generator inequality retain all modal terms. The projected equations converge on strictly smaller cones by the supplied coefficient-tail estimate. Summation over all azimuthal modes leaves positive poloidal width and at least four units of azimuthal width. The modal layer and unchanged exterior overlap and cover the whole claimed deep exterior, including the axis through the unchanged exterior piece. Matching and unique continuation give the unique physical continuation and its identification at a=0. The housing shell has fixed positive domain margins; elliptic estimates, parameter Cauchy estimates, and the harmonic lift establish (S4) and a common Cartesian complex neighborhood without choosing a new disk for derivative orders.\n\nThe arXiv theorem searches returned no exact matches for the method references, so the primary texts were checked through web retrieval: [Grenier–Nguyen, sections 1–2](https://arxiv.org/pdf/1912.00896v1), [Nicholls–Reitich, section 4](https://homepages.math.uic.edu/~nicholls/papers/Final/shapedefccc.josa.pdf), and [Autin, sections 5.2–5.3 and Lemma 6, version 1](https://arxiv.org/pdf/0905.1277). These support the stated method attributions. Their different ambient settings are not imported as premises; the necessary boundary, convergence, and continuation arguments are supplied internally. No first-H amplitude or exact equal-far-field pair conclusion is inferred.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4ccbda763c5ef51b0583f24760b11ce94ff49332
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T133357Z_0a51cd953257/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete statement, proof sections 1–11, consumer clarifications, and domain/cost ledger in textual order by text-only reasoning. All three numbered conclusions follow at the stated local parameter scope. The statements of ac6edaca56e3ddfa, 9c6765dbbdd8695f, and b0d83d237e1e7fff were checked, together with the cited profile construction and real-inverse proof passages. They supply the fixed actual Fourier profile, complete real outgoing inverse and regularity, and identification of the original deep field, respectively. No inherited unproven narrowing or violation of P1, P3, P5, or P6 was found. The stronger response-selection properties of the fixed profile are not needed for these analytic conclusions.\n\nIn sections 1–4, the cutoff derivative bound and the sector bound for rho_z give the claimed strong ellipticity throughout the requested closed strip. The fixed-measure weak formulation is Fredholm of index zero. The recurrence for X^n u yields a uniform factorial bound, and its convergent transport series preserves both zero inner trace and the complete outgoing sphere condition. Finite imaginary steps therefore transport any hypothetical nonzero kernel vector to the trivial real kernel. This establishes the complex inverse and its compact-set bounds without assuming complex uniqueness.\n\nIn sections 5–8, the fixed finite Fourier profile permits a single sufficiently small graph-parameter disk over both prescribed angular shift ranges. The Neumann argument and finite elliptic estimates give joint holomorphy and the claimed DtN bounds. Equations (6.2)–(6.3) correctly retain the physical scalar normal derivative. The ordered normal Cauchy series converges with the stated width loss, and matching its Cauchy data identifies it with the actual exterior solution. Evaluation at s=-a fbar consequently gives the actual Eulerian traces. Parameter Cauchy estimates and azimuthal contour shifts prove (S3); differentiation of the actual wall identity gives (S2), and rotational covariance gives the stated finite azimuthal support.\n\nIn sections 9–10, the scalar gauge, potential bound, and generator inequality retain all modal terms. The projected equations converge on strictly smaller cones by the supplied coefficient-tail estimate. Summation over all azimuthal modes leaves positive poloidal width and at least four units of azimuthal width. The modal layer and unchanged exterior overlap and cover the whole claimed deep exterior, including the axis through the unchanged exterior piece. Matching and unique continuation give the unique physical continuation and its identification at a=0. The housing shell has fixed positive domain margins; elliptic estimates, parameter Cauchy estimates, and the harmonic lift establish (S4) and a common Cartesian complex neighborhood without choosing a new disk for derivative orders.\n\nThe arXiv theorem searches returned no exact matches for the method references, so the primary texts were checked through web retrieval: [Grenier–Nguyen, sections 1–2](https://arxiv.org/pdf/1912.00896v1), [Nicholls–Reitich, section 4](https://homepages.math.uic.edu/~nicholls/papers/Final/shapedefccc.josa.pdf), and [Autin, sections 5.2–5.3 and Lemma 6, version 1](https://arxiv.org/pdf/0905.1277). These support the stated method attributions. Their different ambient settings are not imported as premises; the necessary boundary, convergence, and continuation arguments are supplied internally. No first-H amplitude or exact equal-far-field pair conclusion is inferred.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
141,802
{
  "verification_report": {
    "summary": "Verified the complete statement, proof sections 1–11, consumer clarifications, and domain/cost ledger in textual order by text-only reasoning. All three numbered conclusions follow at the stated local parameter scope. The statements of ac6edaca56e3ddfa, 9c6765dbbdd8695f, and b0d83d237e1e7fff were checked, together with the cited profile construction and real-inverse proof passages. They supply the fixed actual Fourier profile, complete real outgoing inverse and regularity, and identification of the original deep field, respectively. No inherited unproven narrowing or violation of P1, P3, P5, or P6 was found. The stronger response-selection properties of the fixed profile are not needed for these analytic conclusions.\n\nIn sections 1–4, the cutoff derivative bound and the sector bound for rho_z give the claimed strong ellipticity throughout the requested closed strip. The fixed-measure weak formulation is Fredholm of index zero. The recurrence for X^n u yields a uniform factorial bound, and its convergent transport series preserves both zero inner trace and the complete outgoing sphere condition. Finite imaginary steps therefore transport any hypothetical nonzero kernel vector to the trivial real kernel. This establishes the complex inverse and its compact-set bounds without assuming complex uniqueness.\n\nIn sections 5–8, the fixed finite Fourier profile permits a single sufficiently small graph-parameter disk over both prescribed angular shift ranges. The Neumann argument and finite elliptic estimates give joint holomorphy and the claimed DtN bounds. Equations (6.2)–(6.3) correctly retain the physical scalar normal derivative. The ordered normal Cauchy series converges with the stated width loss, and matching its Cauchy data identifies it with the actual exterior solution. Evaluation at s=-a fbar consequently gives the actual Eulerian traces. Parameter Cauchy estimates and azimuthal contour shifts prove (S3); differentiation of the actual wall identity gives (S2), and rotational covariance gives the stated finite azimuthal support.\n\nIn sections 9–10, the scalar gauge, potential bound, and generator inequality retain all modal terms. The projected equations converge on strictly smaller cones by the supplied coefficient-tail estimate. Summation over all azimuthal modes leaves positive poloidal width and at least four units of azimuthal width. The modal layer and unchanged exterior overlap and cover the whole claimed deep exterior, including the axis through the unchanged exterior piece. Matching and unique continuation give the unique physical continuation and its identification at a=0. The housing shell has fixed positive domain margins; elliptic estimates, parameter Cauchy estimates, and the harmonic lift establish (S4) and a common Cartesian complex neighborhood without choosing a new disk for derivative orders.\n\nThe arXiv theorem searches returned no exact matches for the method references, so the primary texts were checked through web retrieval: [Grenier–Nguyen, sections 1–2](https://arxiv.org/pdf/1912.00896v1), [Nicholls–Reitich, section 4](https://homepages.math.uic.edu/~nicholls/papers/Final/shapedefccc.josa.pdf), and [Autin, sections 5.2–5.3 and Lemma 6, version 1](https://arxiv.org/pdf/0905.1277). These support the stated method attributions. Their different ambient settings are not imported as premises; the necessary boundary, convergence, and continuation arguments are supplied internally. No first-H amplitude or exact equal-far-field pair conclusion is inferred.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
