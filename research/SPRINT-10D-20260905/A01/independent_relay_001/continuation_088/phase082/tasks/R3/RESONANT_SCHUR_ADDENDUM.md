# C088 R3 follow-through: the full leading resonant block has rank seven, not eight

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH and exact rational interval computation; independently unverified. This separate addendum preserves the earlier normal-test packet. Original target UNRESOLVED. It tests the actual local Newton block proposed after R1's finite-cutoff correction, not a substitute finite-moment inverse problem.

## 1. Fixed physical seed and conventions

Write A=√(4π), T=2π, s=(−15+√(40T²−375))/4,

    x=(−T+√(T²+4s))/2,  y=x+T,  a=x/k,  b=y/k.

The two obstacles are the complete concentric balls B_a,B_b. The auxiliary seed incidence and actual common total field are

    I0(X)=A j0(k|X|),
    U0(r)=A e^(−ix) sin(kr−x)/(kr),
    q_a=A e^(−ix)/a,  q_b=A e^(−ix)/b.

The original unit plane enters as J=p_d−I0 and Iε=I0+εJ. Only the scattered part is outgoing. Let Δ_I(h_a,h_b) be the complete far-field difference F_b−F_a of the real radial graph obstacles r=a+h_a(θ), r=b+h_b(θ), both illuminated by the same I. The angular far-field normalization may be the C087 one; modewise multiplication by its nonzero outgoing factors does not affect the ranks below.

For finite L≥6, h=h^L is precisely R1's real correction with zero resonant parameters. Its zonal Legendre coefficients are

    h_jℓ=−r_j/A [Re(Cℓ)jℓ(kr_j)+Im(Cℓ)yℓ(kr_j)],  ℓ≤L,
    h_jℓ=0, ℓ>L,
    Cℓ=e^(ix)αℓ,
    α0=1−A,  αℓ=(2ℓ+1)i^ℓ for ℓ≥1.                  (1)

R1's complete derivation and finite physical feasibility are in `../R1/FINITE_CUTOFF_COST_ADDENDUM.md`, read in full. No uniform-in-L geometric neighborhood, nonlinear contraction, or right inverse for the complete scattering map is assumed here.

Use any real orthonormal spherical-harmonic basis. Put Hℓ(z)=hℓ^(1)(z)=jℓ(z)+iyℓ(z), with a capital H here reserved for a spherical Hankel function. A resonant degree n satisfies

    det [[jn(x),yn(x)],[jn(y),yn(y)]]=0.

For each such degree define the real nonzero number R_n=H_n(y)/H_n(x). Spherical Hankel functions never vanish for positive real argument by their Wronskian. The ratio is real precisely at shell Dirichlet resonance.

## 2. Actual first variations and the mixed derivative

Let κ=(κ_a,κ_b) be a real shape control in the kernel of the first shape difference L0=D_hΔ_I0(0). In each resonant degree its actual first shape fields coincide outside B_b; their common outgoing continuation is denoted vκ. Let v^h_j be the actual shape derivative for h at fixed I0 and U^J_j the actual total response to J. Set

    v^H_j=v^h_j+U^J_j.

This is the complete first variation for the simultaneous path h=εh^L, I=I0+εJ. It has incident part J and satisfies v^H_j|Γj=−h_jq_j. In all degrees ℓ≤L the two outgoing coefficients agree and

    e^(ix)v^H_ℓ(r)=Re(Cℓ)jℓ(kr)+Im(Cℓ)yℓ(kr),        (2)

a real radial function. Above L, the two actual fields generally differ and are kept as such.

The outgoing mixed derivative w_j representing

    D²_hΔ_I0(0)[h,κ]+D_hΔ_J(0)[κ]

has complete reference-wall data

    B_j=−h_j∂r vκ−κ_j∂r v^H_j−h_jκ_j∂r²U0.         (3)

Both walls appear, with their own actual fields. To derive (3), take the mixed ε,t derivative of the exact boundary condition

    U_j(ε,t)([r_j+εh_j(θ)+tκ_j(θ)]θ)=0,

with incident field I0+εJ. The two chain-rule cross terms and the second spatial derivative give exactly (3). There is no extra normal-variation term in these fixed radial graph coordinates. The mixed derivative is outgoing because the incidence has zero mixed derivative.

This is an actual derivative, not merely a formal boundary prescription. For completeness, its existence for fixed finite smooth h,κ follows directly by extending these graph velocities to a compact smooth collar diffeomorphism, equal to the identity near a fixed enclosing sphere. Pull the exterior problem back to a fixed annulus and impose the fixed outgoing DtN map on that outer sphere. The variational coefficient matrices are det(JΦ)JΦ^−1JΦ^−T and det(JΦ); in the finite parameters ε,t they are smooth (indeed analytic for sufficiently small parameters) as bounded coefficient multipliers. The reference variational operator is invertible by exterior uniqueness and the Fredholm construction. Its inverse near zero is given by the norm-convergent inverse perturbation series, so the pulled-back fields are twice differentiable in H¹. Smooth coefficients, walls and data give the needed higher Sobolev regularity by the usual local elliptic estimates, applied also to the differentiated equations. The chain rule above is then valid in trace spaces. The proof is the second parameter differentiation of the fixed-domain construction in Kirsch's Theorem2.1, whose complete Section2 proof was read locally; it uses no extra spectral assumption on the bounded shell.

## 3. Kernel coordinates, exact cokernel coordinates, and full E

Normalize a common kernel field by W=e^(ix)vκ. It is outgoing and its wall values are real because

    W(r_j,θ)=−Aκ_j(θ)/r_j.

Its imaginary part f=Im W is a real shell Dirichlet eigenfunction. Conversely every real radial Dirichlet function f_n=c1 j_n+c2 y_n is the imaginary part of the outgoing function (c2+ic1)H_n, which has real values on both walls. The controls κ_j=−r_j Re W(r_j)/A then realize it. Thus the real kernel controls are isomorphic to the complete real shell eigenspace, not to a chosen subspace with resonance removed.

For a fixed real resonant radial function f_m, the Wronskian gives

    f_m'(b)/f_m'(a)=a²/(b²R_m).                       (4)

Here primes mean physical r derivatives. Indeed W(r_j) is real and

    Im(W'(r_j))=W(r_j)/(k r_j²|H_m(kr_j)|²),

while W(b)=R_mW(a). Neither endpoint derivative is zero by radial ODE uniqueness.

For an outgoing difference with Hankel coefficient difference δt_m in a real angular mode of degree m, define its real cokernel coordinate by

    C_m(δt_m)=a²f_m'(a) Im[e^(ix)H_m(x)δt_m].         (5)

This functional annihilates every real first-order shape difference in that degree. If the two outgoing fields have Dirichlet wall coefficients B_a,B_b, (4) gives the equivalent complete-wall formula

    C_m= b²f_m'(b)Im(e^(ix)B_b)
          −a²f_m'(a)Im(e^(ix)B_a).                    (6)

One nonzero real functional is the entire cokernel in each resonant angular mode. In a nonresonant mode the two real shape controls map invertibly to the complex outgoing difference, so no cokernel occurs there. Section6 below proves that, for this precise seed, the **complete** resonance set is exactly {0,3}; hence its kernel and modal cokernel each have real dimension eight.

Here “modal cokernel” means the finite set of continuous residual functionals annihilating the range, not a claim that the full smoothing shape map has closed range or a bounded Fredholm inverse. Finite-harmonic real controls realize every finite-harmonic output satisfying these eight constraints, mode by mode. Those outputs are dense in the smooth-angular subspace satisfying the constraints, so its continuous range annihilator is exactly their eight-dimensional span. The actual unclosed range and its inversion costs remain separate.

## 4. Leading projected block and the exact radial cancellation

Choose a kernel coordinate with imaginary normalized field f_n(r)Y_n(θ). In (3), q_j and U0''/q_j are real after the common phase normalization; specifically U0''=−2q_j/r_j on its zero walls. The values W(r_j) and e^(ix)v^H_j(r_j) are real. In all relevant low modes the derivative of the latter field is also real by (2). Consequently

    Im(e^(ix)B_j)=−h_j f_n'(r_j)Y_n                 (7)

after projection against a resonant output of degree at most three. Combining (6) and (7), the leading block is **minus** the real symmetric matrix

    B_mn=∫S² [b²h_b f_m'(b)f_n'(b)
                      −a²h_a f_m'(a)f_n'(a)]Y_mY_n dθ. (8)

It is the actual two-wall normal-product splitting form, obtained here from the physical mixed boundary data. This identification imports no shell eigenvalue-perturbation theorem.

Why high modes have not been removed: every angular product contributing to an output degree m≤3 and a kernel degree n≤3 contains a third degree ℓ≤m+n≤6. The same bound applies to products involving the radial derivatives in (3). Thus for L≥6, the unmatched actual modes above L have exactly zero projection into (8). They persist in the full residual and other blocks. This is an exact spherical-harmonic product selection rule, not finite far-field equality.

Take f0(r)=sin(k(r−a))/r, so f0'(a)=k/a and f0'(b)=k/b. For the radial row against any resonant degree n, orthogonality selects only h_n. Resonance and (1) imply

    h_bn=(b/a)R_n h_an.                              (9)

Using (4), the corresponding radial coefficient in (8) is

    kb h_bn f_n'(b)−ka h_an f_n'(a)
      =kb[(b/a)R_n h_an][a²/(b²R_n)]f_n'(a)
         −ka h_an f_n'(a)=0.                         (10)

For n=0, (1) even gives h_a0=h_b0=0: its real radial combination is (1−A)sin(z−x)/z at each endpoint. Thus the entire radial row is zero. Symmetry of (8) makes the entire radial column zero as well. This is exact and comes from retaining the two real wall conditions and their derivative Wronskian; it is not a small numerical singular value.

In particular, the proposed order-ε inverse of the whole resonant block cannot exist. The radial cokernel has no order-ε sensitivity to any of the eight retained kernel controls. No discarded resonant mode or arbitrary complex load is responsible.

## 5. The remaining degree-three block

For degree three the common radial normal factors are the same for all seven angular modes. Define

    γ=a²/(b²R_3²)=x²/(y²R_3²),
    R_3=[(6y²−15)/(6x²−15)](x/y)^4.                  (11)

The last equality uses H3(z)=e^(iz)(z³+6iz²−15z−15i)/z⁴ and y−x=2π.

Only the even Legendre degrees 0,2,4,6 can enter a product of two degree-three harmonics. Degree zero vanishes. At the endpoints z=x,y, the exact dimensionless controls Eℓ(z)=Ak h_jℓ are

    E2(z)=−15/z,
    E4(z)=−90/z+945/z³,
    E6(z)=−273/z+16380/z³−135135/z⁵.                 (12)

These follow directly from the finite outgoing Hankel polynomial and αℓ=(2ℓ+1)i^ℓ in (1); the factors e^(iz−ix)=1 at both endpoints remove all trigonometric factors. Put Wℓ=γEℓ(y)−Eℓ(x). After division by the positive factor a²f3'(a)²/(Ak), the degree-three block (8) is multiplication by

    W2 P2(μ)+W4 P4(μ)+W6 P6(μ)

compressed to the seven-dimensional degree-three harmonic space, with μ=θ·d. Axial symmetry makes it diagonal in azimuthal order |m|. The exact normalized Gaunt coefficients are

| absolute m | P2 | P4 | P6 | multiplicity |
|---:|---:|---:|---:|---:|
| 0 | 4/15 | 2/11 | 100/429 | 1 |
| 1 | 1/5 | 1/33 | −25/143 | 2 |
| 2 | 0 | −7/33 | 10/143 | 2 |
| 3 | −1/3 | 1/11 | −5/429 | 2 |

They can be reproduced without a special-function package: divide

    ∫_(−1)^1 Pℓ(t)(1−t²)^m [d^mP3(t)/dt^m]²dt

by the same integral without Pℓ, using P3=(5t³−3t)/2 and exact polynomial arithmetic. This is exactly what the supplied script does.

## 6. Finite exact sign certificate and exhaustion of E

`resonant_schur_exact.py` uses Python's standard-library Fraction arithmetic and rigorous outward interval operations. All intermediate intervals are rounded outward to dyadic denominator 2^180. The source is short enough to inspect completely. The interval for π is obtained from Machin's identity π=16 arctan(1/5)−4 arctan(1/239), with alternating-series remainder bounds (38 and 12 terms). The identity follows from the tangent addition formula: tan(4 arctan(1/5))=120/119 and tan(4 arctan(1/5)−arctan(1/239))=1, with the angle in (0,π/2). Square roots use integer square-root enclosures. Decimal displays play no role in any asserted sign.

To check nonresonance, write

    Hℓ(z)=(-i)^(ℓ+1)e^(iz) Sℓ(z)/z,
    Sℓ(z)=Σ_(r=0)^ℓ [(ℓ+r)!/(r!(ℓ−r)!)] (i/(2z))^r.

Since y−x=2π, the sign of the Dirichlet determinant is the sign of

    Dℓ=Re Sℓ(x) Im Sℓ(y)−Im Sℓ(x) Re Sℓ(y).

The exact rational intervals establish

    −2<D1<−1,  −7<D2<−6,
    412<D4<413,  6727<D5<6728,  83336<D6<83337.        (13)

Degrees0 and3 are exactly resonant. Degree0 follows from y−x=2π. For degree3,

    Im[P(y)conjugate(P(x))]
       =−(y−x)[6(xy)²+45xy+225−15(y−x)²]=0

because xy=s and 2s²+15s+75−5T²=0. The script also certifies y²<56; the radial energy identity excludes every ℓ≥7 since ℓ(ℓ+1)≥56>y². Spherical-harmonic completeness now proves that the complete shell E has precisely dimension1+7=8. No unexamined low resonance remains.

For the four normalized eigenvalues β_|m| of (8)'s degree-three block, the same exact computation gives

    165903<β0<165904,
    −129365<β1<−129364,
    55547<β2<55548,
    −9135<β3<−9134.                                  (14)

All seven degree-three eigenvalues are nonzero. Thus B has rank exactly seven and kernel exactly the radial coordinate. Under cokernel convention (5), the physical projected mixed derivative is −B; its nonzero signs are therefore opposite those in (14). Its rank is unchanged.

The first execution hit Python's large-integer string serialization limit after exact Fraction denominators grew. This was a tooling/output failure, not a mathematical sign failure. The rejected script and genuine error log are retained. The repaired script uses outward dyadic rounding rather than changing runtime limits. The actual repaired run exited0, and `RESONANT_SCHUR_EXACT.json` contains all exact rational interval endpoints and the rank certificate.

## 7. Sources, actual derivative boundary, and evidence grade

The primary shape source is Andreas Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems9 (1993),81–96, DOI10.1088/0266-5611/9/1/005, paper_id `Kirsch1993DomainDerivative`, theorem_id `Theorem2.1` and following remarks, no arXiv id. Its complete relevant statement is: for a bounded connected C² sound-soft obstacle in R² or R³, fixed k>0 and incident plane wave, and a real C² boundary deformation field H, the far-field derivative exists and is the far field of the outgoing Helmholtz solution with boundary value −(H·ν)∂νU on the whole reference boundary; the exterior field difference quotients converge locally, and the following remark gives the Fréchet formulation. The complete Section2 proof was read at `../R4/downloads/Kirsch_1993.txt`, including the fixed-domain variational construction. Our base obstacles are smooth connected balls. Angular integration extends the result to the constant Herglotz seed; addition extends it to J. Section2 above explicitly supplies the additional mixed-derivative argument rather than attributing a second-derivative theorem to this source.

The native theorem lookup did not provide a carrying result; its genuine output is retained. The weighted eigenfunction normal-product formula is independently derived from actual two-wall mixed derivatives, so no spectral perturbation paper is imported as a black box. The finite rational computation supports only the finite leading block stated here. Neither first-order finite data matching nor this rank computation solves the full nonlinear inverse problem.

# theorem: exact deficiency of the proposed full resonant Newton block

## statement

At the exact concentric seed in section1, the complete real shell eigenspace and complete modal kernel/cokernel of the real shape difference have dimension eight, comprising degrees0 and3 only. For every fixed finite L≥6, along the actual real graphs h=εh^L of (1) and the common incident family Iε=I0+ε(p_d−I0), the fixed reference resonant cokernel projection of the actual control derivative, restricted to the reference kernel controls, has expansion

    C D_hΔ_(Iε)(εh^L)[κ]=−εBκ+o(ε),                 (15)

where kernel controls are identified with their complete imaginary normalized shell eigenfields. The leading matrix B is (8). It has rank exactly seven, its radial row and column are identically zero, and its degree-three block is invertible with the certified normalized eigenvalues (14).

The statement is about the actual projected derivative of the full physical far field. It does not set any unprojected residual to zero. It establishes a precise failed rank arrow: one cannot invert the full eight-dimensional resonant block at order ε after R1's particular finite correction. It does not show that the exact block at ε≠0 is singular, because a radial coefficient may appear at higher order.

## proof

Section2 establishes the genuine mixed derivative underlying (15). The derivative at ε=0 annihilates κ by its kernel definition. Sections3–4 compute its first ε coefficient as −B, retaining both physical wall fields. Harmonic product selection makes this coefficient independent of unmatched modes above L, without altering those modes. Equations(9)–(10) prove the radial row vanishes exactly, and symmetry gives the radial column. Sections5–6 compute the degree-three block and certify its seven nonzero eigenvalues; equation(13) and the high-degree energy bound exhaust all other possible shell resonances. These facts prove (15) and rank7. QED.

## first unproved arrow and original terminal consequence

The initially suggested next arrow was to compute a higher-order radial coefficient. The follow-through in `RADIAL_OPTICAL_COMPATIBILITY.md` repairs that interpretation: the radial cokernel is the optical normal of the actual residual manifold and is locally redundant when all other complete residual equations hold. Thus rank seven is not a static obstruction to iteration. The exact rank statement remains true, but a full eight-row inverse is unnecessary for the properly reduced physical residual. The pre-optical draft is preserved as `RESONANT_SCHUR_ADDENDUM_PRE_OPTICAL.md`.

The first remaining arrow is to solve the complete projected nonlinear residual with controlled real admissible wall graphs despite the infinite-mode cost. No uniform nonlinear remainder, full right inverse, convergence, admissible endpoint, original uniqueness theorem, or original unit-plane counterpair is established.

Terminal verdict: CHECKPOINT.
