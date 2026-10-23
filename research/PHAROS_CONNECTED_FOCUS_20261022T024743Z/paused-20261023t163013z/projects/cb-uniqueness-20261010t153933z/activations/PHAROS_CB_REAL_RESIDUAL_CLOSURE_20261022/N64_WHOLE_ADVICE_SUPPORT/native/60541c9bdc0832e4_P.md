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
