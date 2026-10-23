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
