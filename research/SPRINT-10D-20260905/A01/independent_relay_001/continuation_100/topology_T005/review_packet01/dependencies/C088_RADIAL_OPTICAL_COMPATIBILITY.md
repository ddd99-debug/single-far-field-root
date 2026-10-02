# The radial cokernel is locally redundant on the actual residual manifold

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH, independently unverified. This analytic proof is separate from the finite interval rank certificate. It repairs the interpretation of the vanishing radial row: that row does not provide a static obstruction to a local construction.

## 1. Exact actual optical identity including the unit plane

Fix k>0, d∈S², A=√(4π), and a real parameter ε. The common entire incident field is

    Iε(X)=(1−ε)A j0(k|X|)+ε exp(ikX·d).

For any admissible complete smooth sound-soft obstacle, let F be its actual scattered far field in the normalization

    s(rθ)=e^(ikr)F(θ)/(4πr)+O(r^−2).

Then

    Im[(1−ε)/A ∫S² F + εF(d)]
       = k/(16π²) ||F||²_L²(S²).                     (1)

No L² norm or inner product of δ_d with itself occurs.

### Proof from physical flux

For a smooth Herglotz density g, write Hg(X)=∫e^(ikX·ω)g(ω)dω. Let F_g be the physical scattered far field. Integrating the imaginary Green identity on the complete truncated true exterior gives zero total flux, since the total field vanishes on every original wall. For smooth g its large-sphere expansion has outgoing coefficient

    (−2πi/k)[g+i kF_g/(8π²)]

and incoming coefficient (2πi/k)g(−θ). Stationary phase, or integration by parts in ω·θ, gives this expansion and its differentiated form. The mixed incoming/outgoing terms have zero imaginary flux. Consequently, with c=k/(8π²),

    ||g+icF_g||²−||g||²=0,
    Im∫ F_g conjugate(g)=(c/2)||F_g||².               (2)

This derives the canceled identity directly; it is not a statement about an angular Dirac norm.

Now take smooth nonnegative unit-mass caps a_n tending to δ_d and

    g_n=(1−ε)/A+εa_n.

Their incident fields converge to Iε with every derivative on compact sets. Exterior solution continuity and smooth angular far-field kernels imply F_(g_n)→F in every angular C^m norm. The already canceled left side of (2) is

    (1−ε)/A ∫F_(g_n)+ε∫F_(g_n)a_n,

which tends to (1−ε)∫F/A+εF(d). The right side converges in L². This proves (1), retaining the coefficient-one plane contribution exactly. The complete exterior regularity/flux foundations are proved in the read C087 REQ3 AppendixA. QED.

## 2. Difference identity and its exact seed normal

Take any two actual obstacles under the same Iε, without requiring equality, nesting or spherical shape. Set

    Δ=F_b−F_a,   Favg=(F_b+F_a)/2,   Z=∫S²Δ,
    c=k/(8π²).

Subtracting (1) for the two complete physical responses gives

    Im[(1−ε)Z/A+εΔ(d)]−c Re〈Favg,Δ〉=0,              (3)

where 〈f,g〉=∫f conjugate(g) is linear in the first entry. The norm difference equals 2Re〈Favg,Δ〉.

At the common radial seed with inner dimensionless radius x and outer radius x+2π, the common far field is the constant

    F0=−(4πA/k)e^(−ix)sin x.

Define the real-linear functional

    Q0(Δ)=A^−1 Im(e^(2ix)Z).                         (4)

Direct calculation gives

    Im(Z/A)−c Re〈F0,Δ〉=Q0(Δ).

Indeed c conjugate(F0)=−(2/A)e^(ix)sin x and
Im Z+2sin x Re(e^(ix)Z)=Im(e^(2ix)Z). Thus the exact identity (3) becomes

    Q0(Δ)=−ε Im[Δ(d)−Z/A]
                  +c Re〈Favg−F0,Δ〉.                (5)

The radial cokernel normal used in the spherical derivative calculation is exactly Q0 up to a fixed nonzero real scalar: a degree-zero outgoing Hankel coefficient t has far field −4πit/k, so Im(e^(2ix)F) is proportional to Im(e^(ix)H0(x)t), the earlier wall-derived normal. This confirms both its phase and its constants independently.

## 3. Quantitative local redundancy of the omitted real row

Cauchy–Schwarz in (5) gives

    |Q0(Δ)| ≤ |ε|(|Δ(d)|+|Z|/A)
                 +c||Favg−F0||₂||Δ||₂.

In particular,

    |Q0(Δ)| ≤ η||Δ||∞,
    η=|ε|(1+A)+[k/(2π)]||Favg−F0||∞.                 (6)

All norms are norms of actual smooth far fields. The point evaluation is controlled in C⁰, rather than by an invalid L² bound for δ_d.

Put

    n0(θ)=i e^(−2ix)/A,   Q0(n0)=1,
    Πf=f−n0Q0(f).

This is a real-linear projection onto the codimension-one space ker Q0. If the **complete** projected residual vanishes, ΠΔ=0, then Δ=t n0 for the real number t=Q0(Δ). Since ||n0||∞=1/A, (6) implies

    |t|≤(η/A)|t|.

Therefore, whenever η<A,

    ΠΔ=0  if and only if  Δ=0                         (7)

for the actual pair under the same incidence Iε. This proves local redundancy of exactly one real residual equation. It does not remove a physical eigenfunction or assert arbitrary boundary controllability. The projected equation ΠΔ=0 is still an infinite-dimensional equality, not a finite set of measured moments.

## 4. Why the mixed radial row vanishes after the finite correction

For the actual two-parameter family used in `RESONANT_SCHUR_ADDENDUM.md`, let ε move along the finite correction and the incident interpolation, and t vary a kernel control κ. At the base,

    Δ=0,   ∂tΔ=0,
    R^L:=∂εΔ has harmonic support in degrees greater than L,
    Fκ:=∂tFavg has support in degrees0 and3.

The first two assertions follow from the seed equality and the kernel definition. The last two follow from R1's actual matching through L and from the exact reference kernel, respectively. The full unmatched tail R^L is retained.

Take ∂ε∂t of the exact identity (3). At the base all terms containing Δ or ∂tΔ vanish, leaving

    Q0(∂ε∂tΔ)=c Re〈Fκ,R^L〉.                        (8)

For L≥6 the right side is exactly zero by spherical-harmonic orthogonality. Hence the entire mixed radial row is zero. This is an independent physical-flux derivation of the complete-wall cancellation already obtained in equation(10) of the separate Schur addendum. It explains the cancellation as optical compatibility rather than a failure of shape controllability.

## 5. What is repaired and what remains open

The separate exact certificate finds rank seven in the eight-dimensional leading resonant block, with only the radial row/column absent. Equations(3)–(8) show that treating this missing row as an independent obstruction was too strong. Near the seed, solving the complete residual after projecting out that optical normal already solves the original complete residual. Thus one may formulate a reduced residual problem without inventing an eighth order-ε resonant inverse. A radial kernel parameter may remain as a free construction parameter; this argument does not fix it or guarantee a convergent Newton scheme.

The repair does **not** provide a bounded inverse for the complete nonresonant angular block, a bound uniform in L, a nonlinear contraction estimate, or a passage from finite corrections to the original unit-plane endpoint. R1's factorial growth of the forced real wall controls remains. The seven nonradial resonant coefficients may have order-ε invertibility in their isolated finite block, but coupling them to the full residual still needs a valid function-space construction and admissible geometric estimates.

# theorem: exact optical elimination of the radial residual row

## statement

For the actual physical responses of any two admissible smooth sound-soft obstacles under the common incident field Iε above, equations(3) and(5) hold. If η in(6) is less than A, then the complete projected equation Π(F_b−F_a)=0 is equivalent to equality of the complete far fields. At the radial seed, for R1's finite first-order correction with L≥6 and any of the full degree0/3 kernel controls, the mixed radial cokernel row vanishes exactly for the optical reason(8).

## proof

The actual flux proof gives(1); subtraction gives(3). The seed constant computes its radial normal as(4), yielding(5). Norm bounds give(6) and the scalar absorption proves(7). Differentiating the actual identity and using the exact mode supports proves(8). Every step concerns actual complete fields; no auxiliary norm is assigned to a plane Dirac density and no high residual mode is deleted. QED.

First open arrow: solve the remaining complete projected nonlinear residual with real admissible wall controls despite the infinite-mode cost, with estimates sufficient for an actual continuation rather than finite-mode fits.

Terminal verdict: CHECKPOINT. Original target UNRESOLVED.
