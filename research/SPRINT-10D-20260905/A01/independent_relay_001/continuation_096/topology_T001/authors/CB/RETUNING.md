# Retuning the actual resonance: what the full angular test establishes

This supplements the finite-geometry obstruction. It is not a restatement of the lead's fixed-shell spectral lift. Two distinct conclusions are proved: the original-plane field needs at least a two-dimensional real comparison eigenspace, and the old explicit spherical seed has full first-order matrix control on its eight known resonant modes when both walls may be retuned. Neither conclusion solves the full finite-tube affine port equation.

## 1. A simple restored eigenvalue cannot carry the physical plane wave

Let `U=p+s` be the actual total field in a connected own exterior, with `p=exp(ik d·x)` of coefficient one and `s=O(1/|x|)` outgoing. Let `Ω` be a nonempty bounded open subdomain of this exterior such that the restriction belongs to `H¹_0(Ω)` and solves `(Δ+k²)U=0`. This includes any comparison component for which the requisite zero-trace membership is established; for an arbitrary cusped comparison region that membership must be checked rather than presumed.

The real and imaginary parts of `U|Ω` are linearly independent over `R`. Otherwise some real `A,B`, not both zero, would give `A Re U+B Im U=0` on `Ω`. The same real Helmholtz solution would vanish on the whole connected exterior by interior analyticity. Yet for points `x=rd` at large `r`, it equals

`A cos(kr)+B sin(kr)+O(r^-1)`.

The trigonometric term takes the nonzero value `sqrt(A²+B²)` along an unbounded sequence of radii. Contradiction. Therefore the real Dirichlet eigenspace at `k²` has dimension at least two. A single eigenvalue brought back by one scaling or radius adjustment is not sufficient, even if its equation is exact. This conclusion depends essentially on the prescribed plane and outgoing remainder, not on a freely chosen local eigenfunction.

## 2. The explicit eight-mode sector at the old seed

The complete local source `inputs/continuation_095/phase089/manuscript/appendices/infinite_inverse.tex` was read. Only its explicit seed formulas are used here; its certificate verdicts and inverse conclusion are not premises.

At normalized wavenumber one set

`T=(-15+sqrt(160π²-375))/4`,

`a=-π+sqrt(π²+T)`, `b=a+2π`,

`φ_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a)`.

The spherical-Bessel Wronskian gives `φ_l'(a)=-a^-2`. The `l=0` equation has `φ_0(b)=0` because `b-a=2π`. The elementary `l=3` recurrence reduces its endpoint determinant to

`(b-a)[15(a²+b²)-75ab-225-6a²b²]`,

which is zero because `ab=T`, `(b-a)²=4π²`, and `2T²+15T+75-20π²=0`. Thus the real functions

`u_0=N_0^-1 φ_0(r)Y_00(θ)`,

`u_m=N_3^-1 φ_3(r)Y_(3m)(θ)`, `m=1,...,7`,

form an orthonormal eight-dimensional subspace `E` of the eigenspace on `a<r<b`; take any real orthonormal harmonic basis of degree three and positive radial L² normalizers `N_l`. No non-axisymmetric member is removed. The computation below remains true on this subspace even without proving that there are no additional resonances.

Let `E_0=a/b` and `E_3=(a/b)^4(15-6b²)/(15-6a²)`. The endpoint Wronskian gives

`φ_l'(b)=-1/(b²E_l)` for `l=0,3`.

In particular the relative squared derivative factors of degrees zero and three differ between the two walls. To check this without a numerical certificate, `0<a<1` and `b>6` follow from the exact formula and `3<π<22/7` (`0<T<5`, whereas `a>=1` would give `T=a²+2πa>7`). Hence

`|E_3|/E_0 = (a/b)^3(6b²-15)/(15-6a²) < 2a³/(3b) <1`.

Both factors are nonzero.

## 3. The complete first-order matrix

Let `h_a,h_b` be real radial normal displacements of the two spheres. The outward normal of the annulus is negative radial at the inner sphere. The spectral perturbation form on `E` is therefore

`M_ij(h_a,h_b)=a²∫_(S²) h_a u_i'(a,θ)u_j'(a,θ)dθ - b²∫_(S²) h_b u_i'(b,θ)u_j'(b,θ)dθ`.

Here radial derivatives are meant; the signs already account for the domain's outward normals. This formula also follows directly without any assertion about differentiable eigenvalue labels: if an eigenfunction branch is differentiable, its derivative has boundary value `-V_n∂νu`; integrating its differentiated PDE against each eigenfunction yields this matrix as the projected first-order compatibility form. It is thus an exact linearized spectral test.

Source crosscheck: Haddad–Montenegro, *The C^r dependence problem of eigenvalues of the Laplace operator on domains in the plane*, `paper_id=arXiv:1505.02453`, `arxiv_id=1505.02453`, Theorem 1 and the proof of Theorem 3, downloaded and read. In its notation a bounded domain admits the divergence theorem, `ϕ(t)` is a C^(r+1) curve of C¹ diffeomorphic embeddings with `ϕ(0)=Id`, the eigenspace basis has C¹ boundary regularity, `A_ij=∫∂νu_i∂νu_j ϕ'(0)·ν`, and `B_ij=∫u_i u_j`. A simple real root `μ` of `det(A-μB)` gives a C^r eigenpair branch with derivative `-μ`. Its proof constructs a fixed-space weak operator and keeps kernel and cokernel. This theorem does not apply to the zero-radius topology change and does not prove a multiple eigenvalue stays multiple; we do not use it for that assertion. The displayed boundary form is independently derived above.

## 4. An exact rank-28 angular computation

Use these seven real harmonic cubics:

`P1=x³-3xy²`, `P2=3x²y-y³`, `P3=z(x²-y²)`, `P4=2xyz`,

`P5=x(4z²-x²-y²)`, `P6=y(4z²-x²-y²)`,

`P7=z(2z²-3x²-3y²)`.

Their Laplacians are zero by differentiation and their independent leading patterns give a basis of harmonic cubics. Form all 28 products `P_i P_j`, `i<=j`, in that order, in the 28 degree-six monomials ordered by increasing x exponent and then increasing y exponent. Exact integer elimination gives

`det = 45035996273704960000 != 0`.

The complete integer matrix, pivot data and raw exact result are retained in `evidence/harmonic_cubic_products_exact.json`; `evidence/harmonic_cubic_products.js` reproduces the computation with BigInt and checks that every Bareiss division is exact. This is not a floating-point rank claim.

Consequently the products of any real basis of degree-three spherical harmonics are independent and span the restrictions of all degree-six homogeneous polynomials. Restriction to `S²` is injective on those polynomials by homogeneity. In particular the map from `Sym(7,R)` to functions `Y(θ)^T Z Y(θ)` is injective and contains all even spherical degrees `0,2,4,6`. For an orthonormal basis, rotational invariance and integration give the addition identity `Σ_m Y_(3m)(θ)²=7/(4π)`.

## 5. Surjectivity onto all 36 matrix coordinates

Suppose a real symmetric `8×8` matrix `Z` annihilates `M(h_a,h_b)` for every smooth real pair of shapes. Independence of the two walls implies separately, for `R=a,b`,

`Σ_ij Z_ij u_i'(R,θ)u_j'(R,θ)=0` on `S²`.

Write `c_(0R)=φ_0'(R)/N_0`, `c_(3R)=φ_3'(R)/N_3`, and `Y=(Y_(3m))`. The odd part of this identity is

`2 c_(0R)c_(3R)Y_00 Σ_m Z_(0m)Y_(3m)=0`,

so every mixed coordinate `Z_(0m)=0`. The even part reads

`c_(3R)² Y^T Z_33 Y = -c_(0R)² Z_00/(4π)`.

By the product injectivity and addition identity, this forces

`Z_33 = -[c_(0R)²/c_(3R)²] (Z_00/7) I_7`.

The ratios for `a` and `b` differ because `E_0²!=E_3²`. Hence `Z_00=0`, then `Z_33=0`. Thus the annihilator is zero, and the shape-to-matrix map is onto `Sym(8,R)`, which has dimension 36.

The same statement holds with `h_a,h_b` supported in any chosen nonempty open patches away from the tube endpoints. In the dual argument the two analytic functions need only vanish on those patches; analyticity extends the identities to the whole sphere. One can select 36 actual C∞ compactly supported shape functions giving an invertible coordinate matrix, since a surjective linear map into a finite-dimensional space admits preimages of a basis. Equivalently a positive bump-weighted Gram matrix of the independent response functions constructs those preimages. Thus this is not restricted to globally supported harmonic normal graphs.

## 6. Actual outcome of the retuning test

There is no first-order spectral rank obstruction on the explicit eight-mode sector if independent shape controls on both walls are allowed. A fixed-radius spectral lift alone therefore cannot be promoted to a variable-geometry impossibility theorem. Conversely the old two real auxiliary controls do not provide this 36-coordinate shape inverse automatically. They are different variables, and the physical plane forcing is another equation.

For the actual positive-thickness family in `GEOMETRY.md`, even a hypothetical successful multidimensional spectral retuning that preserves the flat collar cannot solve the complete port system: the local theorem in `PROOF.md` excludes every possible physical field. It is an exact additional obstruction, not just failure to move an eigenvalue.

For collar geometries that escape that theorem, the first unproved arrow is: extend the full projected shape-response inverse, with every actual resonant and port mode, to one fixed positive connector radius and solve the affine original-plane matching equation. The exact rank-36 calculation does not supply the needed uniform nonlinear estimates or that affine solution. No claim of restored finite-radius multiplicity or physical matching is made here.
