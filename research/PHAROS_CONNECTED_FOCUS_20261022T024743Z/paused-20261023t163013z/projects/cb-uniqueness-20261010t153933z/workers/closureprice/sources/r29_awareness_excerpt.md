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



