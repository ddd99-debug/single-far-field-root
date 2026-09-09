# Exact proof of the NONPHYSICAL operator countermodel

This proves only the abstract theorem in `STATEMENT.md`. It is not a proof
of either original physical alternative. No proof-verification service has
been invoked on this bounded helper packet.

## 1. Definitions

Let A = 4π, H = L²(S²,dσ), and m(f) = A⁻¹∫f dσ. Write

    Pf = m(f)1,     V = I + (i−1)P,     Jf(x) = overline(f(−x)).

The constant unit vector is v = A⁻¹/²1. P is an orthogonal rank-one
projection; V acts by i on constants and by 1 on their orthogonal
complement. Consequently

    V* = V⁻¹ = I + (−i−1)P,
    V² = V⁻² = I−2P.

P and V extend to distributions by P u = A⁻¹u(1)1. In particular

    u₊ := Vδ_d = δ_d + (i−1)A⁻¹1,
    u₋ := V*δ_−d = δ_−d + (−i−1)A⁻¹1.

The points d and −d are distinct. Thus their point singularities imply

    N := span_C{u₊,u₋} has dimension 2 and N ∩ L² = {0}.             (1)

For completeness, a nonzero multiple of δ at a point cannot be an L²
function: take smooth tests equal to 1 at that point, supported in balls
whose areas tend to zero, with uniformly bounded absolute value. Their
pairing with any fixed L² function tends to zero by Cauchy–Schwarz. Their
pairing with δ remains 1. Applying such tests separately near d and −d
proves (1), including the possible smooth constant terms.

## 2. A polynomial space with the required distributional annihilator

Define the closed subspace W of C∞(S²) by

    L₊f := f(d) − (1+i)m(f) = 0,
    L₋f := f(−d) − (1−i)m(f) = 0.                                (2)

The map J is an antilinear isometric involution. It preserves W because

    L₊(Jf) = overline(L₋f),  L₋(Jf) = overline(L₊f).

To check smooth density of constrained polynomials explicitly, put t=x·d
and define the real polynomial restrictions

    r₊(x) = (3/4)(t²−1/3) + t/2,
    r₋(x) = (3/4)(t²−1/3) − t/2.

Rotational symmetry gives m(t)=0 and m(t²)=1/3. Therefore m(r₊)=m(r₋)=0,
and r₊(d)=r₋(−d)=1, r₊(−d)=r₋(d)=0. The continuous linear map

    Qf = f − (L₊f)r₊ − (L₋f)r₋                              (3)

is a projection onto W, preserves polynomial restrictions, and commutes
with J.

The foundational smooth-approximation fact used here is:

> Every f in C∞(S²) is the limit, in each Cʳ norm for every nonnegative
> integer r, of its finite spherical-harmonic sums. Such sums are
> restrictions of polynomials on R³.

Here is the usual derivation, to specify the needed strength. For an
orthonormal degree-ℓ spherical harmonic Y, repeated integration by parts
against −Δ_S² gives, when ℓ≥1,

    |⟨f,Y⟩| ≤ [ℓ(ℓ+1)]⁻ᴺ ||(−Δ_S²)ᴺf||₂.

The addition formula bounds each normalized Y by ((2ℓ+1)/A)¹/².
Rotational derivatives preserve the degree-ℓ eigenspace and have operator
norm at most a constant times 1+ℓ there; finitely many rotation fields
span each tangent space. Thus every fixed derivative of order r has
supremum bounded by Cᵣ(1+ℓ)ʳ⁺¹/². There are 2ℓ+1 basis elements of that
degree. Taking N large proves absolute convergence in Cʳ. The L²
completeness of spherical harmonics then identifies the sum with f.
This establishes the displayed approximation fact from the standard
spherical-harmonic orthonormal decomposition.

Apply Q to these approximants. Equation (3) proves that the polynomial
restrictions in W are C∞-dense in W.

The exact antilinear-test annihilator of W is N:

    {u in D′ : u(overline(f))=0 for every f in W} = N.              (4)

Indeed, conjugating (2) gives

    overline(L₊f) = u₊(overline(f)),
    overline(L₋f) = u₋(overline(f)).

Since L₊r₊=L₋r₋=1 and the cross values vanish, the pair (L₊,L₋) is
surjective. Formula (3) expresses every smooth f as an element of W
plus the two displayed correction terms. Any continuous functional
annihilating W is consequently a linear combination of those two
functionals, proving (4).

W, and also its polynomial part, is L²-dense. Otherwise a nonzero g in
L² would be orthogonal to all its polynomial elements. Smooth density
and continuity would give g in the left side of (4), contradicting (1).

## 3. A J-real polynomial orthonormal basis

Enumerate the coordinate monomials x^α in increasing total degree, with
a fixed lexicographic order within each degree. Use the J-fixed generators
x^α for even degree and ix^α for odd degree. Their complex span is all
polynomial restrictions. Apply Q, then perform Gram–Schmidt in this
sequence, discarding zero remainders. Denote the resulting basis by eₙ,
n=1,2,… .

J-fixed vectors have real mutual inner products, because J is antiunitary.
Thus Gram–Schmidt uses real projection coefficients and positive real
normalizers and preserves J-fixedness. Each eₙ is a polynomial restriction,
lies in W, and satisfies

    eₙ(−x) = overline(eₙ(x)),
    mₙ := m(eₙ) is real,
    eₙ(d) = (1+i)mₙ,     eₙ(−d) = (1−i)mₙ.                       (5)

The complex algebraic span of the eₙ equals the polynomial part of W,
because (3) maps onto that part and Gram–Schmidt preserves finite spans.
It is dense in H by the preceding section. Therefore (eₙ) is an
orthonormal basis of H. Its C∞-closure is W, not all C∞.

This last distinction is the central mechanism: δ-evaluation is
continuous on C∞ but is not continuous on L².

## 4. A positive analytic smoothing operator with singular nullspace

Keep any polynomial extension pₙ(z)=∑α cₙ,α z^α to C³ supplied by the
finite polynomial operations above. Define the explicit numbers

    Bₙ = 1 + ∑α |cₙ,α| 2^|α|,
    λₙ = 2⁻ⁿ⁻⁴ Bₙ⁻².                                          (6)

Then Bₙ≥1 and 0<λₙ≤2⁻ⁿ⁻⁴. Define

    Tf = ∑ₙ λₙ⟨f,eₙ⟩eₙ,
    Eⱼ = exp(−ijT),  j=1,2,
    bⱼ,ₙ = exp(−ijλₙ)−1,
    Dⱼ = Eⱼ−I.                                                  (7)

T is positive self-adjoint and injective on H. Eⱼ is unitary. Every bⱼ,ₙ
is nonzero because 0<jλₙ<π. Also |bⱼ,ₙ|≤jλₙ. The coefficients

    cₙ := exp(−iλₙ) − exp(−2iλₙ)

are all nonzero and satisfy |cₙ|≤λₙ.

T, Dⱼ, and E₁−E₂ have kernels respectively of the form

    ∑ₙ aₙ eₙ(x)overline(eₙ(y)),                                (8)

with aₙ equal to λₙ, bⱼ,ₙ, or cₙ. These are jointly real-analytic.
In fact their holomorphic extensions are the series
∑aₙpₙ(z)pₙ#(w), where pₙ# conjugates the polynomial coefficients.
On the closed coordinate polydisc |zᵣ|,|wᵣ|≤2, both polynomial factors
are bounded by Bₙ. Equation (6) gives uniform absolute convergence.
On every smaller polydisc all derivatives converge by the Cauchy
estimates. The open polydisc contains S²×S², proving joint analyticity.

These estimates also justify distributional action on the second
variable: a distribution on the compact sphere has finite order,
and the derivative estimates permit termwise action and testing.
The resulting function is smooth (indeed analytic). In particular,
for Aₐ defined by (8),

    ⟨Aₐu,eₙ⟩ = aₙ u(overline(eₙ)).                              (9)

When every aₙ is nonzero, (9), the C∞ density in Section 3, and (4)
give exactly

    ker_D′ T = ker_D′ D₁ = ker_D′ D₂
             = ker_D′(E₁−E₂) = N.                              (10)

The reverse inclusion follows either from the series or from each
eₙ being annihilated. On L² all these kernels are zero by (1), or
directly by the nonzero diagonal coefficients. All operators in (10)
have infinite rank. Notice already that finite-dimensional distributional
nullspace does not force its members to be smooth.

## 5. Unitary reciprocal operators with identical nonzero columns

Define the two operators

    Sⱼ = V Eⱼ V,       Fⱼ = (Sⱼ−I)/(iκ),       κ=k/(2π)>0.        (11)

They are unitary as products of unitaries. Set wₙ=Veₙ=eₙ+(i−1)mₙ.
Equations (5) give

    wₙ(−d)=0,
    wₙ(−y)=overline(eₙ(y))+(i−1)mₙ.

Since Sⱼ−I = (V²−I)+VDⱼV, its kernel is explicitly

    Kⱼ(x,y) = −2/A + ∑ₙ bⱼ,ₙ wₙ(x)wₙ(−y).                    (12)

To see the right factor directly, the coefficient of eₙ in Vf is
∫[overline(eₙ(y))+(i−1)mₙ]f(y)dσ(y). Analytic convergence follows
from Section 4 and the finite-rank operations with constants; it also
follows from |mₙ|≤A⁻¹/² and (6).

Every summand of (12) is unchanged on replacing (x,y) by (−y,−x).
Thus Kⱼ, and hence fⱼ=Kⱼ/(iκ), has precisely the required reciprocity.
At y=d all series terms vanish, giving the exact identity

    K₁(x,d) = K₂(x,d) = −2/A.                                  (13)

Consequently F₁δ_d=F₂δ_d=(2i/(κA))1, which is nonzero. This is
equality of the entire analytic column, with coefficient-one δ_d;
no finite angular truncation or limiting equality has been substituted.

Because V is invertible and E₁−E₂ is injective on L²,

    ker_L²(S₁−S₂) = {0}.                                       (14)

In particular S₁≠S₂ and their difference has infinite rank. Equation
(10) and the distributional invertibility of V give the sharper identity

    ker_D′(S₁−S₂) = V⁻¹N
       = span_C {δ_d, V⁻²δ_−d}
       = span_C {δ_d, δ_−d−(2/A)1}.                            (15)

This space has dimension 2 and zero L² intersection by the argument
in Section 1. Multiplication by the nonzero scalar 1/(iκ) leaves
these nullspaces unchanged for F₁−F₂.

## 6. Individual nullspaces and the spectral sign

Suppose Sⱼf=f for f in H and put h=Vf. Equation (11) gives

    Eⱼh = V⁻²h = (I−2P)h.                                     (16)

The imaginary part of the inner product of the right side with h is
zero. On the left it is

    Im⟨Eⱼh,h⟩ = −∑ₙ sin(jλₙ)|⟨h,eₙ⟩|²,

strictly negative for h≠0 because 0<jλₙ<π. Therefore h=0 and f=0.
This proves ker_L² Fⱼ={0}; in particular Fⱼ has infinite rank. The
analytic kernels make it compact (already Hilbert–Schmidt).

For distributions, (16) becomes Dⱼh=−2Ph. The preimage under Dⱼ
of the one-dimensional space of constants has dimension at most
dim ker_D′Dⱼ+1=3. This is elementary linear algebra: quotient that
preimage by its kernel and map injectively into the one-dimensional
target. Hence ker_D′Fⱼ has dimension at most 3. No distributional
regularity conclusion is inferred from this finite-dimensionality.

Let Aⱼ=Re Fⱼ=(Fⱼ+Fⱼ*)/2. Algebra in (11) gives

    Aⱼ = (Sⱼ−Sⱼ*)/(2iκ).

If 0≠f is perpendicular to constants, Vf=V*f=f, and therefore

    ⟨Aⱼf,f⟩ = κ⁻¹ Im⟨Eⱼf,f⟩ < 0.                            (17)

Thus the positive spectral subspace of the compact self-adjoint Aⱼ
has dimension at most 1: any subspace of dimension at least 2
intersects the codimension-one space v⊥, contradicting (17).
For v itself, Vv=iv and V*v=−iv, so

    ⟨Sⱼv,v⟩ = −⟨Eⱼv,v⟩,
    ⟨Aⱼv,v⟩ = −κ⁻¹ Im⟨Eⱼv,v⟩ > 0.

The compact self-adjoint spectral theorem now supplies at least one
positive eigenvalue, hence exactly one, with multiplicity counted.
The infinitely many negative eigenvalues also follow from (17):
if the negative spectral subspace were finite-dimensional, its
orthogonal complement would meet v⊥ in a nonzero vector, on which
the quadratic form would be nonnegative, contrary to (17).

The precise spectral theorem used here is that a compact self-adjoint
operator on a Hilbert space has real nonzero eigenvalues of finite
multiplicity, with only possible accumulation at zero, and the
orthogonal sum of its nonzero eigenspaces and its nullspace equals
the Hilbert space. This is applied solely to the displayed compact
self-adjoint Aⱼ.

Finally, since Sⱼ is unitary, Sⱼ−I commutes with its adjoint, so Fⱼ
is normal. Expanding Sⱼ*Sⱼ=I in (11) yields

    iκ(Fⱼ−Fⱼ*) + κ²Fⱼ*Fⱼ = 0,
    Im Fⱼ = (κ/2)Fⱼ*Fⱼ ≥ 0.                                  (18)

Even the diagonal optical identity is consistent with (13): the
imaginary part of fⱼ(d,d) is 2/(κA), and
(κ/2)∫|fⱼ(x,d)|²dσ(x) equals that same exact number.

## 7. Countermodel theorem and limitation

For each fixed k>0 and d in S², definitions (2)–(12) construct
distinct unitary S₁,S₂=I+iκF₁,₂ with infinite-rank jointly analytic
reciprocal kernels. Equations (14), (16) show that all three relevant
L² nullspaces are zero. Equations (13), (15) prove identical nonzero
δ_d columns and the exact two-dimensional nonsmooth extended
difference kernel. Equations (17), (18) give the finite-positive-spectrum
condition, normality, and the optical identity. This proves every
assertion of `STATEMENT.md`.

There is no unsupported line in this abstract chain identified by
the author; it remains subject to independent checking. The first
unsupported implication toward the original physical target is the
claim that the listed abstract properties alone exclude equal-data
point masses for distinct physical obstacles. This construction shows
that such an inference needs a further physical theorem. It gives no
obstacles, no boundary conditions, and no obstacle realization result.
The original fixed-plane alternatives A and B remain unresolved here.

## Reproducibility and source boundary

The monomial order, Q, Gram–Schmidt, coefficient norm Bₙ, weights,
and final operators are all specified explicitly. Reordering the
enumeration also gives a valid model, but is not needed for reproduction.
No numerical computation is a premise and no executable computation
is claimed. No retrieved paper is cited as a theorem dependency.
The actual theorem-search and primary-web-search provenance is recorded
in `logs/relay001/continuation_012/operator_countertest/source_access.json`.
