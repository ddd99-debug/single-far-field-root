# B supplement: exact monodromy defect paid by the original source

RH_MODE=RETHLAS_ONLY. Scoped author calculation. This supplements RADIAL_MONODROMY_BOUNDARY_001.md; it does not assume an additional physical illumination.

## Statement, hypotheses and dependencies

Use exactly the original planar normalization

    Φ_k(x,y)=(i/4)H₀^(1)(k|x-y|),
    U=p-Sq,  F(θ)=-∫Γ e^{-ikθ·y}q(y)ds_y,

where q=∂νU is the actual normal trace of a nonempty original sound-soft obstacle, not a freely chosen source. Define the mathematical entire Helmholtz test field

    H_F(x)=(1/(2π))∫_{S¹}F(θ)e^{ikθ·x}dθ.

Then the actual total-field germ, continued once counterclockwise around a sufficiently large complex radial circle about any real center, has additive monodromy

    M(x)=-iH_F(x).                                           (S1)

Moreover,

    ∫Γ q(y) overline(H_F(y))ds_y
        =-||F||²_{L²(S¹)}/(2π) < 0.                         (S2)

In particular M cannot vanish on the whole original wall Γ. This asserts no pointwise sign of a field or current. It uses a bilinear source identity followed by the displayed complex-conjugate pairing only.

Dependencies: the original source interface, whose trace pairing is legitimate in H^{-1/2}(Γ)–H^{1/2}(Γ) and smooth here; the integer-Hankel monodromy proved in RADIAL_MONODROMY_BOUNDARY_001.md; the elementary plane-wave average J₀(k|x-y|)=(1/(2π))∫_{S¹}e^{ikθ·(x-y)}dθ. For complex x, the Bessel expression means its even entire power series in (x-y)·(x-y), without a choice of square root.

## Proof of the actual monodromy formula

Fix a real center c and complex polar direction ω(ζ)=((ζ+ζ^{-1})/2,(ζ-ζ^{-1})/(2i)) with ζ in any fixed compact angular annulus. For every physical source point y∈Γ put v=y-c. At sufficiently large |r|, uniformly in ζ and y,

    ρ_y(r)=r h_y(r),
    h_y(r)=sqrt(1-2ω·v/r+|v|²/r²),     h_y(∞)=1.

The square root is fixed by its convergent power series near 1. Shrink the inverse-radius disk so that |h_y-1|<1/2. Then h_y is single-valued, nonzero and has zero winding along any sufficiently large r circle; ρ_y has winding one. For physical r>0 and real unit ω, ρ_y is the positive physical distance. This gives a legal continuation of the *far exterior* layer germ along the radial loop, on the logarithmic cover. All source points use the same loop; uniform separation and smoothness justify the source pairing throughout.

Hankel monodromy changes Φ=(i/4)H₀^(1)(kρ_y) by -iJ₀(kρ_y). Since U=p-Sq and p is entire, its change is

    M(x)=i∫Γ J₀(k|x-y|)q(y)ds_y.

The circular plane-wave average and the original far-field source identity give

    H_F(x)=-∫Γ J₀(k|x-y|)q(y)ds_y.

This proves (S1). It also shows that the monodromy defect, expressed as an entire function of the physical Cartesian argument, is independent of the chosen radial center. No continuation through the original material wall was used: the loop starts in the far exterior germ and stays in a region of uniformly nonsingular complex source distances.

## Proof of the nonzero pairing

On real y,

    overline(H_F(y))=(1/(2π))∫_{S¹}overline(F(θ))e^{-ikθ·y}dθ.

Fubini, or bounded trace duality, then gives

    ∫Γ q overline(H_F)
      =(1/(2π))∫_{S¹}overline(F(θ))
                     [∫Γ q(y)e^{-ikθ·y}ds_y]dθ
      =-(1/(2π))∫_{S¹}|F(θ)|²dθ.

The far field is nonzero: otherwise Rellich gives s=0 in the far region, connected-exterior continuation gives s=0 on G_D, and the original whole wall condition requires p=0 on Γ despite |p|=1. This proves strict negativity in (S2). Multiplying by the constant in (S1) gives ∫Γ q overline(M)=-i||F||²/(2π), also nonzero.

## Exact conditional consumer and first missing arrow

If a future argument establishes that the *entire original real wall's* zero germ analytically continues around the specified radial deck transformation and returns to zero at every original wall point, then U and its continued branch both vanish there, forcing M|Γ=0 and contradicting (S2). This conditional implication is exact.

The missing premise is that global wall/zero-germ continuation and return. The existence of local analytic exposed arcs, equality in the common unbounded exterior, and finite actual normal zeros do not supply it. A closed physical Jordan wall is not automatically a loop of the radial complexification, and a local common complex zero curve is not automatically invariant under the radial deck transformation. This is the first open arrow; the calculation is not a completed uniqueness proof.

## Reproduction and scope

Replay the uniform square-root branch, one Hankel winding, and the two source integrals. Every angular mode is retained through the full L²(S¹) norm. There is no computation, numerical approximation, changed input, independent proof verification or formalization in this supplement.
