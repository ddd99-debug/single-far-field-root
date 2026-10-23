# Complete proof of the R27 initial-gap consumer

AUTHOR_RESEARCH, not verifier accepted. This proof contains all new
claims used in the candidate. No author-only result is treated as an
independent predecessor, and no native gate is called.

## 0. Accepted inputs, notation and choice discipline

Use the objects and norms in S. The following are the exact native
inputs.

* be009316fe50f7a8 supplies the actual torus B, an analytic continuation
  W through its complete wall, its axisymmetry, and the initial
  inward-parallel housing construction. Its proof §§1–2 also fixes
  the physical-area Poisson sign and the complete source/load
  convention. A smaller initial continuation width remains valid:
  restricting an existing continuation changes neither B nor W.
* affc6ad13adab66d supplies its complete finite construction for a
  fixed admissible housing and phase point, the exact L in (S2),
  its O_Yplus(s³) source expansion with constants independent of
  sufficiently large even n, and its eventual, fixed-finite-design
  physical error moduli. Its complete geometry, roots, load,
  complementary field, actual third coefficient, charts and floor
  remain included. We use the freedom to strengthen the INITIAL
  choice of n and then h, not to change a qualified instance.
* 9c6765dbbdd8695f supplies the complete fixed outgoing weak inverse
  (Part I §0), its Green/Poisson and FF4 kernel representation
  (Part I §2), the off-diagonal conormal singularity (Part I §4),
  and the fixed-collar C6-to-H4 material regularity and physical
  scalar normal formula (Part II). We reproduce the needed
  parameterized-load extension and the observation Taylor estimate
  below; original-plane conormal continuity alone is not enough
  for the moving point-column assertion.
* edce6d1507222d53, part 1, supplies the full outgoing Green identities,
  FF4 normalization and complete own-exterior Dirichlet regularity.
  No incoming part, wall contribution or original-plane load is
  discarded.

The native manuscripts may retain historical AUTHOR headings; their
fact_get identities are the accepted inputs. Their full fresh copies
are in sources/. No current R25/R26/advice assertion is a premise.
No new external theorem is imported independently of those facts.

All constants in §§1–4 are attached to B and an auxiliary compact
interval of small gaps. In §5 ONE positive δ_* is fixed. Constants
in §§6–7 may depend on that gap, the fixed profile and cutoff, but
not on n,h. Only after those constants have been fixed do we choose
one n, its finite source/geometry, and finally one positive h_*.
The symbols C with subscripts denote finite bounds constructed in
the indicated estimates, not uniform constants over all designs.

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

## 4. A fixed real signed two-lobe control and its lower pairing

Choose a sufficiently small surface disk O about y, disjoint
from TO, on which |q_B|≥q_*>0. Reduce its radius below a fixed
geodesic-coordinate radius. The map

 H(z)=q_B(z)[κ0(z)-κ0(Tz)]

is C1 into Y_plus on the closure of this disk, by §2 at δ=0.
Let M_H≥1 bound its derivative, measured in those fixed surface
coordinates with their metric conversion. Choose a radius r>0
inside O so that

 (J0(θ_*+π)/2) M_H r≤z0/8.                              (4.1)

Take a nonnegative smooth bump in that radius-r coordinate disk,
for example exp[-1/(1-|u|²/r²)] for |u|<r, extended by zero.
Divide by its positive PHYSICAL integral on Σ to obtain β.
This fixes ∫βdS=1, its width, all seminorms and its support.
No δ,n,h occurs in the choice. Define f by (S5).

Then f is real and T-odd, and ∫Σ f dS=0. This last identity
records its initial signed normalization; no extra
volume-preserving requirement is used later. With
V=E0(q_Bf), change variables z→Tz in the second lobe to get

 V=-(J0(θ_*+π)/2)∫Σ β(z)q_B(z)
                                  [κ0(z)-κ0(Tz)]dS_z. (4.2)

The original q_B is used, with no complex scalar applied to f.
Equation (4.1) and ∫β=1 imply
||V-Z0||_Y_plus≤z0/8. In particular
7z0/8≤||V||_X≤9z0/8, and V is odd.

Reduce the auxiliary gap bound so that (3.1) is at most z0/8.
Even and odd vectors are orthogonal in the real inner product:
(u_even,v_odd)_R=(Tu_even,Tv_odd)_R=-(u_even,v_odd)_R.
It follows that

 δ^-1(Lδ,V)_R
  =(δ^-1Lδ^-,V)_R
  ≥(Z0,V)_R-(z0/8)||V||_X
  ≥(7/8)z0²-(9/64)z0²
  =(47/64)z0²≥z0²/2.                                  (4.3)

This is a positive real pairing of the COMPLETE leading field.
The exact even cancellation is the only cancellation used.
In particular we have not assumed a lower bound for the
old B/C covariance at a pre-existing positive gap.

## 5. The once-only initial freeze

Let δ_c be a positive bound satisfying all the auxiliary geometric,
inverse, phase and kernel-error conditions in §§1–4, and also
δ_c<1/(2k). Choose one

 0<ε_B<min(ε_available,4δ_c,2/k),
 δ_* = min(ε_B/4,1/(2k))=ε_B/4.                         (5.1)

This is the permitted single restriction of the available
initial collar. It is made before defining the affc source or
qualifying any physical h. Keep the prospective θ_* as the
affc phase point. All its required conditions now hold.

From this point onward fix C=Cδ_*, Γ, g, J, rδ_*, L, the
profile f and V. Define ell,Wv,gpair,η,pj as in (S7).
Equation (4.3) gives gpair≥δ_*z0²/2, and real Cauchy–Schwarz
gives 0<η≤1. All of these are actual finite numbers. The
possibly large even passive term can make η small; it is
included in ell and is not removed from any allowance.

There is no need for an estimate uniform in δ_*. In particular
no estimate for rδ as δ↓0 is invoked. The accepted Gram and
load are computed at this one new δ_*, using all three columns
and their full complex far fields.

## 6. Complete physical outer map and its fixed costs

This section is independent of n,h. It uses only the B of §5,
the fixed profile, and the fixed δ_*.

### 6.1. Complete geometry, physical area, inverses and regraphs

Choose

 0<ρ_out<min(δ_*/8,1/(4k),reach(Σ)/8).

Fix a smooth real cutoff χ(r)=χ_fixed(r/ρ_out), supported in
|r|<ρ_out and equal to one for |r|<ρ_out/3. For any real smooth
height w define its ambient extension

 b_w(y+rν(y))=χ(r)w(y)ν(y),  Φ_w=I+b_w,                 (6.1)

zero outside this collar. The support is inside |x|<41/k and
disjoint from a neighborhood of closure C. Fix the finite collar
atlas once. The product and coordinate rules give

 ||b_w||_Cj≤A_j||w||_Cj,
 A_j≤C_geom,j(1+ρ_out^-1)^j,                            (6.2)

after enlarging C_geom,j to include the fixed cutoff derivatives
through order j. No inverse power of the gap is suppressed:
ρ_out and these A_j belong in the ledger.

Choose a preliminary height reserve ε0>0 such that
||w||_C6≤ε0 implies all of the following: ||Db_w||≤1/2,
||w||∞≤min(ρ_out/4,δ_*/4), and the C2 geometric reserve below.
The fixed-point equation x=z-b_w(x) shows global invertibility;
all Φ_tw, 0≤t≤1, are orientation-preserving diffeomorphisms.
They fix C and D, and preserve the complete material, boundary
and exterior connectedness of B. The new wall is exactly the
real normal graph y+w(y)ν(y). For any D⊂C,

 dist(∂B_tw,closure D)≥δ_*-||w||∞≥3δ_*/4.              (6.3)

Here the distance to closure C of the original B wall is δ_*.
The support condition also keeps the channels and rounded
mouths inside D completely unchanged.

There is a uniform positive outer reach reserve. To specify it,
fix r_out<ρ_out/4 and finite reference Fermi charts on
Σ×[-2r_out,2r_out]. On smaller chart disks their derivative
lower singular values have a positive minimum. After choosing
small convex coordinate neighborhoods, the second-derivative
bound ensures a positive local injectivity margin. The
reference images of pairs outside those diagonal neighborhoods
have a positive minimum separation by compactness and
injectivity. The new normal and area are exactly

 ν_w(Φ_w y)=F_w(y)^(-T)ν(y)/a_w(y),
 a_w(y)=|F_w(y)^(-T)ν(y)|,
 dS_w(Φ_w y)=j_w(y)a_w(y)dS_y,                          (6.4)

where F_w=DΦ_w and j_w=det F_w. The new Fermi map
(y,r)→Φ_w(y)+rν_w(Φ_w y) differs in C1 from the old one by
at most C_geo||w||_C2. Shrink ε0 so this bound is less than
one quarter of both the local derivative/injectivity margin
and the separated-pair margin, with the fixed chart conversion
constants included. The local mean-value estimate and the
separated-pair estimate prove injectivity for |r|<r_out.
Thus reach(∂B_tw)≥r_out throughout the path.

All finite geometric costs have a concrete recursive bound.
For Ξ=Φ_w^-1, DΞ=(F_w∘Ξ)^-1 has norm ≤2. Differentiating
Φ_w∘Ξ=I j times, for j≥2, gives

 D^jΞ=-(F_w∘Ξ)^-1
   Σ_(π partition of {1,...,j}, |π|≥2)
     (D^|π|Φ_w∘Ξ)[D^|Q1|Ξ,...,D^|Q_|π||Ξ].             (6.5)

Every inverse derivative on the right has order <j. At order
one, DΞ-I=-(F_w∘Ξ)^-1(Db_w∘Ξ); order zero follows from
Ξ-I=-b_w∘Ξ. Equations (6.2),(6.5) give finite polynomials in
the A_i||w||_Ci, with zero constant term, for every displacement
and inverse displacement seminorm. The determinant, matrix
inverse and norm in (6.4), with their denominators bounded
away from zero, give the corresponding finite bounds for
normals, area density and its reciprocal.

For w=a gpair f/Wv² with 0≤a≤1, these polynomial expressions
are at most a times the same expressions at a=1, because
each monomial has degree at least one. In particular

 ||Φ_tw-I||_Cj≤a A_j pj,
 ||Φ_tw^-1-I||_Cj≤a I_j,
 ||ν_tw∘Φ_tw-ν||_Cj
   +||j_tw a_tw-1||_Cj≤a G_j,                          (6.6)

with finite I_j,G_j determined by (6.2),(6.4),(6.5) and
p_0,...,p_(j+1). These constants need not be small.
The path length of Φ_tw in Cj is at most a A_j pj.
Differentiating (6.5) in t bounds the inverse path length
by a further finite polynomial of the same data. The actual
Eulerian ambient velocity is b_w∘Φ_tw^-1 and is controlled
by the same composition formulas.

The wall already is a global normal graph over Σ, of height
tw and Cj cost ≤a pj. If graphs over intermediate walls are
desired, compose their nearest-normal projections with the
reference maps. Their differential lower bounds follow from
the reach and the same C2 reserve. Differentiate their inverse
identities as in (6.5); heights, inverse chart maps and
reparameterizations have finite costs a R_j. Thus no regraph
or coordinate-change price is being omitted. A finite atlas
at the initial wall covers the whole path.

The normal velocity on the current physical wall is the REAL
function w(y)ν(y)·ν_tw(Φ_tw y). Its initial value is w.
Physical areas along the path use j_tw a_tw, not the initial
coordinate area. No zero-mean condition on the later normal
velocity is assumed or required by ordinary outer control.

### 6.2. Full weak inverse, original load and quadratic remainder

Return to Ω,V0 and A0 from §2. At the new outer wall put

 M_w=j_w F_w^-1F_w^-T,
 A_w(u,v)=∫Ω(M_w∇u·∇bar v-k²j_wu bar v)
                         -〈Λ45 Tr u,Tr v〉,
 ℓ_p(v)=〈∂r p-Λ45p,Tr v〉,
 u_w=A_w^-1ℓ_p=U_Bw∘Φ_w.                               (6.7)

The physical plane and this load are EXACTLY unchanged, since
the maps are the identity near S45. All sphere modes remain.
Let M=||w||_C1. Finite matrix differentiation gives constants
c1,c2 depending on B,k and the fixed collar extension such that

 ||A_w-A0||≤c1 M,
 ||A_w-A0-A0'[w]||≤c2 M².                              (6.8)

For example j0'[w]=div b_w and
M0'[w]=(div b_w)I-Db_w-Db_w^T. The coefficient estimates in
W3,∞ through second parameter order are bounded, respectively,
by fixed constants times ||w||_C6 and ||w||_C6². These follow
by differentiating the same matrices through three spatial
orders; inverse denominators have lower bounds from ||Db_w||≤1/2.
This is the full C6 coefficient budget.

Further reduce ε0 so κ0 c1 ε0≤1/2. If ε_reg is the
ambient C6 radius of the fixed collar regularity ball of
9c Part II, impose A_6 ε0≤ε_reg as well. Thus the full
six-derivative cutoff cost, not just its C1 cost, is paid. Then
||A_w^-1||≤2κ0. With u0=A0^-1ℓ_p and
z_w=-A0^-1 A0'[w]u0, the resolvent identity gives

 ||u_w-u0||_H1≤2κ0 c1||u0||_H1 M,
 ||u_w-u0-z_w||_H1
   ≤κ0||u0||_H1(c2+2κ0c1²)M².                         (6.9)

Indeed apply A0 to the last difference. Its exact right side is
-(A_w-A0-A0'[w])u0-(A_w-A0)(u_w-u0).
The second term is included; it is the mixed coefficient/field
cost in the quadratic estimate.

These differences solve the homogeneous Helmholtz equation
outside |x|<41/k and are outgoing. Their traces on S45 are
bounded by the fixed H1 trace constant. Exterior extension from
that sphere is bounded into the master Y_plus. To see all the
norms, use the complete sphere Green representation. On
A_plus its kernels and their x derivatives through order two
are smooth, with separation 1/k, paired with the H1/2 trace
and its Λ45 image in H^-1/2. At infinity the kernels are
exp(-ikω·z) and their normal derivatives on the fixed sphere;
two covariant angular derivatives are still smooth kernels.
Duality and compactness give one finite constant C_obs such that

 ||Obs v||_Y_plus≤C_obs||v||_H1(Ω)                      (6.10)

for these outgoing differences. This proves the exact volume
H² and full complex FF4 H² bound, without finite observations
or an inward continuation assumption.

The Eulerian derivative is z_w-b_w·∇U_B. It has boundary trace
-wq_B, since the total field has zero tangential gradient.
It is homogeneous and outgoing on the physical exterior.
Uniqueness therefore identifies it with -E0(q_Bw). On the
observer b_w=0. Combining (6.9),(6.10) gives

 Obs(U_Bw-U_B)=-E0(q_Bw)+N(w),
 ||N(w)||_Y_plus≤C_B||w||_C6²,                          (6.11)

where we may take
C_B=max(1,C_obs κ0||u0||_H1(c2+2κ0c1²)).
The same bound for tw has the exact factor t².

No inverse associated with the small channels was silently
replaced. The two obstacles define two separate physical
scattering problems. With the identity coordinate map for
the unchanged D and Φ_w for B, their pair operator is the
direct sum A_D⊕A_w. Its perturbation is 0⊕(A_w-A0).
Thus the actual Neumann factor is

 ||(A_D^-1⊕A0^-1)(0⊕(A_w-A0))||
       =||A0^-1(A_w-A0)||≤1/2.                         (6.12)

The complete inner inverse remains bounded by the accepted
finite-design quantity

 M_full(h)=C_m[1+2/(k g_K t_h²)], t_h=h³exp(-μ/h),

from affc §8, including its full complement and Schur block.
The full pair inverse is at most max(M_full(h),2κ0). It may
be very large, but is finite and unchanged in its inner block.
Multiplying that large inner norm by a fictitious nonzero
inner perturbation would introduce an unnecessary constraint.
Equation (6.12) is the exact complete budget for this path.

### 6.3. Actual new field and conormal; every fixed smooth cost

The homogeneous wall trace of u_w and the strong fixed-collar
estimate (2.4) applied to (6.7) imply a uniform H4 bound on a
slightly smaller complete collar. The exact difference source
is -(L_w-L0)u0; by the W3,∞ coefficient bound and (6.9) it
gives

 ||u_w-u0||_H4(K1)≤C_reg||w||_C6.                       (6.13)

The correct physical scalar conormal is

 q_Bw(Φ_w y)=a_w(y)∂νu_w(y).                            (6.14)

It follows by the same zero-tangential-trace gradient
transformation as (2.9). In particular the normal factor is
a_w, while the physical-area factor is j_w a_w.
Trace and embedding yield

 ||q_Bw∘Φ_w-q_B||_C1≤C_q||w||_C6                       (6.15)

on the entire wall. The constants are taken on the preliminary
ε0 ball and do not depend on n,h. Define the final positive
outer height reserve

 ε_out=min(ε0, q_*/(2 max(1,C_q)),1).                    (6.16)

The nonzero actual conormal bound on both transported lobes is
then q_*/2. No condition on possible other zeros is needed.

Every higher fixed smooth seminorm has a paid finite bound.
Here is a recursive recipe for the constants, not an inference
from H1 convergence. Fix an integer j. Differentiate the
coefficient formulas in (6.7) through order j+6 in the fixed
collar atlas; (6.2) and (6.5) bound the results by finite
polynomials in the fixed A_i pi and the reference chart norms.
The same tangential-quotient/normal-equation induction as
(2.4) at H^(j+4) controls the whole material solution and its
difference. Its forcing at each stage is the finite Leibniz
sum of coefficient differences times derivatives of u0,
and lower already controlled derivatives. The base H1
difference is (6.9). Each forcing contains a factor a for
w=a gpair f/Wv²; the coefficient bounds themselves are
uniform for 0≤a≤1 in the small C6 ball. Induction gives
finite constants U_j,Q_j such that

 ||U_Btw∘Φ_tw-U_B||_H^(j+4)(K_j)≤a U_j,
 ||q_Btw∘Φ_tw-q_B||_Cj≤a Q_j.                           (6.17)

The first normal trace then lies in H^(j+5/2) on the
two-dimensional wall and embeds into Cj. Each K_j is a smaller fixed positive
collar, chosen before the corresponding estimate; it is
only a regularity chart, not a shrinking observation domain.
Reference high derivatives are finite since B and U_B are
smooth. Repeating the induction on t-derivatives, whose
equations contain the same coefficient derivatives, bounds
their path integrals by a times finite constants as well.

The estimates pay the actual field and conormal, not just a
prescribed trace. Derivatives of 1/q on the transported
lobes follow by differentiating q·q^-1=1 and using q_*/2.
All area reciprocal and regraph derivatives were paid in
(6.4)–(6.6). The inner body, its actual solution, conormal,
all channels and six roots remain fixed, so their NEW
displacement and response costs during this step are zero;
their existing full finite costs and inverse remain those
of the accepted initial member. No whole-wall Gevrey or
unused new q-zero hypothesis has been added.

## 7. One joint initial n,h qualification

### 7.1. The finite source choice and outer thresholds

At the frozen δ_*,θ_*, affc supplies N_affc and C_R<∞ such
that for all sufficiently large even n≥N_affc its complete
initial finite-source residual satisfies

 R_src=s²L+e_src, ||e_src||_Y_plus≤C_R s³,
 s=2π/n.                                                (7.1)

N_affc means its actual source predicates: the shifted n×n
positive rule, total real-row perturbation ≤s^8, fixed
feedback contraction ≤1/4 with nonzero horizontal row,
the full G≥λ_min(G0)I/2 and 3/4<ρ<5/4 neighborhood,
the real two-column determinant bound and balancing
contraction ≤1/4, positive strength multipliers, and the
source zero-chart margins. These are the eventual bounds
proved in affc §§1–5, using the same δ_*,θ_* and all three
columns. They are not numerical values inherited from R26.

Let C_R^+=max(1,C_R), p6^+=max(1,p6). Choose ONE even n,
at least max(8,N_affc), with

 s≤1,
 C_R^+ s≤ell/64,
 C_R^+ s≤ell η/8,
 s² p6^+≤ε_out,
 C_B s²(p6^+)²≤ell η²/32.                              (7.2)

This is a single finite feasibility test on n. The right sides
are strictly positive constants fixed before n; all left sides
tend to zero. One may choose the first even integer satisfying
the predicates. In particular this is not a qualitative
assertion that a previously frozen n happened to qualify.

Now freeze the exact affc grid, rows, feedback coefficient,
positive balancing corridor, target matrices and finite
routes for this n. The row perturbation construction and
route existence are the accepted ones. All n² actual
channels are retained, the removed reference endpoint has
no channel, and no source location changes during the later
outer step. The independent compact source boxes K_β,K_A,
their positive g_K, and all geometric margins are now fixed.

### 7.2. The complete physical error and one positive h_*

Use precisely the complete physical transfer moduli in affc
§§6–7 for this finite design. To make their scope explicit,
let μ_h,j be the normalized physical aperture trace measure
of each of the THREE lifts, with bounded total variation
M_TV and mass defect e_mass(h)→0, and let d_ap(h)→0 bound
the actual moving rounded aperture diameter. Write K0^+,K1^+
for the full Y_plus point-kernel and first source-derivative
bounds on this Γ. With c=(A-ikG)^-1 b on the complete box,
put C_c=sup|c| and H_K=sup||H||. The actual original load
and full radiation matrix errors are

 Δ_b(h)=sup||t_h^-1 b_h-b||,
 Δ_G(h)=sup||t_h^-2 G_h-G||,
 e_c(h)=2[Δ_b(h)+kΔ_G(h)C_c]/(k g_K),
 e_H^+(h)=sqrt(3)[K0^+e_mass(h)+K1^+d_ap(h)M_TV],
 E_plus(h)=C_bg K0^+h³+e_H^+(h)C_c
                              +(H_K+e_H^+(h))e_c(h).   (7.3)

All errors tend to zero for this fixed design. The original
identities are Z=Re Z-ikG_h, Zα_h=b_h,
b_h=4πF_h(-d), and U_D=w_h^phys α_h+v_h^phys.
Thus (7.3) retains the complementary field, original load,
both Gram cross terms, and the actual third coefficient,
even when the limiting coefficient has zero third entry.
The bound is a complete physical difference, not a model
projection or a differentiated C0 transfer.

The actual conormal error moduli on the exposed source charts
are E_q,j(h)=K_T,j,0 e_ν(h)+K_T,j,1 d_ap(h)M_ν(h)→0
as in affc (7.2), with the complete three-coefficient trace
and background included in e_ν,M_ν. Let λ_min>0, r_s>0,
C_Ψ,j_*,r0,C_X and B_τ be the already fixed source chart
margins and constants of affc §7. Let d_n>0 be its full
finite-endpoint Gram separation from §9. Retain that
optional-to-this-step floor reserve as part of the entire
accepted member, without using it to infer the outer decrease.

Choose ONE positive h_*=2^-N, with N an integer sufficiently
large that the following all hold together:

 h_*<h_geo; h_* max_Kβ|β|≤1/2; Δ_G(h_*)≤g_K/2;
 the complete accepted complementary-inverse and six-root
 contraction thresholds hold on K_β×K_A;
 all mouths and rounding stay in the fixed source caps,
 with the feedback mouth diameter less than e_feedback/8,
 where e_feedback=s³/k;
 E_plus(h_*)≤min(s²ell/64, s²ell η/8, d_n/4);
 C_Ψ E_q,1(h_*)≤λ_min r_s/64; E_q,2(h_*)≤1;
 C_X E_q,1(h_*)/[min_τ|B_τ| min(1,e_feedback)]
             <min(j_*r0/32,j_*/32).                    (7.4)

Here h_geo includes the actual finite route clearance,
positive radii, smoothed-min gradient and protected-patch
conditions from affc/be009. The six-root condition refers
to Re Z=t_h²A on the same branch |u_h|≤C_Ah³ with
contraction constant at most 1/2, including the full
complement, moment pullbacks and rounded junctions.
Every condition in (7.4) is an eventual condition at the
NOW FIXED finite design. Each right side is positive and
independent of h; every error modulus tends to zero.
Their finite intersection therefore contains (0,h0).
The first sufficiently small dyadic h_* is a definite
existential selection. No limit body is used.

The added angle-dependent condition E_plus≤s²ellη/8
is compatible with all the accepted conditions for this
same reason. The new outer Taylor/geometry constants do
not acquire h dependence when this final choice is made:
their support is disjoint from C and their complete inverse
is B's fixed one. The potentially large M_full(h_*) is
retained exactly as (6.12) requires.

Take D to be the accepted initial state at τ=0 at this
same h_*. Its actual residual, before any update, satisfies

 R=U_B-U_D=s²L+ε,
 ||ε||_Y_plus≤C_Rs³+E_plus(h_*)≤s²ellη/4.               (7.5)

There are exactly n² channels, all with physical radius
at least c_m h_*/k and complete inner reach at least
c_m h_*²/k. These quantities stay fixed and positive
during our outer path. The source charts and roots are
actual initial charts and roots, not limits at h=0.

### 7.3. The actual finite height and complete budget

Put a=s² and w=a gpair f/Wv². Then ||w||_Cj=a pj.
Equations (7.2) give

 ||w||_C6≤ε_out,
 C_B||w||_C6²≤a ell η²/32.                             (7.6)

These are precisely the full real graph/inverse/gap/reach/
conormal and quadratic Taylor allowances of §6, including
the collar factors A_j. The C6 reserve was defined AFTER
including them. The whole path is Φ_tw, B_t=Φ_tw(B),
with D and its original load fixed. Each fixed Cj total
geometric cost in (6.6) is a finite constant times s²;
the actual whole field and conormal have the finite costs
(6.17). Initial microscopic costs of D are the accepted
finite ones at h_*, and no microscopic wall is moved here.

The constants may grow rapidly when the selected δ_* is
small or the chosen lobe is narrow. They are charged before
n is selected. This is why taking n large pays (7.2).
No uniform small-gap price, uniform-in-design inverse,
or competing h-dependent outer allowance has been assumed.

## 8. Net decrease and path maximum against the original physical e

Everything in this section uses the actual R of (7.5).
Let K=E0(q_Bw)=a gpair V/Wv² and d_step=||K||_X=a ellη.
The real pairing and (7.5) give

 (R,K)_R
   =a² gpair²/Wv²+(ε,K)_R
   ≥d_step²-||ε||_X d_step≥(3/4)d_step².                (8.1)

Also

 (1-η/4)aell≤e=||R||_X≤(1+η/4)aell≤(5/4)aell.          (8.2)

For 0≤t≤1,

 ||R-tK||_X²
   ≤e²-(3t/2-t²)d_step²≤e²-(t/2)d_step².               (8.3)

In particular this linear segment has norm at most e. The
actual path differs by N_t from (6.11), with
||N_t||_X≤t²aellη²/32 by (7.6). Retaining both Taylor
cross and square terms gives

 ||R_t||_X²
 ≤e²-[t/2-(5/64)t²-(1/1024)t^4η²]d_step²
 ≤e²-(431/1024)t d_step²
 ≤e²-(t/4)d_step².                                    (8.4)

For the middle line, t²,t^4≤t and η²≤1. The cross term
uses 2e||N_t||≤(5/64)t²d_step², and the square term is
at most (1/1024)t^4η²d_step². Nothing about the sign of
the nonlinear remainder is assumed.

The path maximum is therefore e, attained at t=0.
This is a bound relative to its original endpoint, not a
claim that the function t→||R_t|| is monotone between
every pair of times. At t=1, (8.2),(8.4) give

 ||R_1||_X²≤(1-4η²/25)e².                              (8.5)

Thus q_step=sqrt(1-4η²/25)<1 is a fixed fraction determined
before n,h and before any later target precision. It may
be close to one. No artificially increased error, outer
pre-offset, new seed replacement during a physical step,
or reset is hidden in e. Choosing the present smaller
gap was an INITIAL existential choice, so (8.5) makes
no comparison with the former R26 physical seed.

## 9. What this candidate does and does not complete

The supplied proof closes both questions in this bounded
initial-family probe at AUTHOR scope: a nonzero real outer
pairing of the complete L and one actual fixed-fraction
physical step with a simultaneous n,h choice. There is
no remaining unpaid inequality inside this stated single
consumer. In particular (7.2),(7.4),(7.6) link every
source, physical, Taylor and geometric allowance to one
new member.

This does not repair R26 at its old frozen δ. It does
not establish a low cost uniformly as δ tends to zero.
It does not discard rδ, the linked load, any Gram entry,
the third coefficient, a root or a hidden physical wall.

The new outer solution is constructed on its OWN actual
exterior and estimated in the fixed external observer
and its actual wall collar. Nothing proves continuation
of that solution through the old G_C, nor a finite
migration out of the housing obstruction. There is no
independently specified full-wall input class for H
proved to contain this output with its next target and
all next-step costs. The step therefore supplies no
first H return, invariant iteration, infinite summable
geometry, or distinct exact equal-FF4 CB pair. Those
remain open. Native acceptance of this candidate is
also absent, as required by the no-gate assignment.
