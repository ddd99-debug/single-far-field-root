# A nonlinear local rate barrier at the actual radial same-data seed

Version2. The frozen version1 is preserved byte-for-byte. This version supplies the explicit material-to-Eulerian bridge requested independently by the PHYSICS and ANALYSIS reviewers; it changes no statement or quantitative exponent.

AUTHOR_RESEARCH; no independent verification claimed. RH_MODE=RETHLAS_ONLY. This statement concerns an actual auxiliary radial seed and its actual plane perturbation. It does not replace or settle the original arbitrary-obstacle, coefficient-one-plane problem.

## 1. Exact selected statement

Fix the original k>0 and d∈S². Put

    L=2π, σ=(−15+sqrt(40L²−375))/4,
    A=(−L+sqrt(L²+4σ))/2, B=A+L,
    a=A/k, b=B/k, M=√(4π).

For real smooth f_a,f_b on S² define the radial-graph obstacles

    D_j(f_j)={rθ:0≤r<r_j+f_j(θ)},    r_a=a, r_b=b.

Choose a fixed Banach norm X=C^(m,α)(S²;R), m≥5 and 0<α<1, and set δ=||f_a||_X+||f_b||_X. Restrict to a sufficiently small fixed ball δ<δ0 so these are positive, nested, smooth radial graphs with connected exteriors. Use the same physical incidence on both:

    I_ε=(1−ε)I0+εp_d,
    I0(X)=M j0(k|X|),  p_d(X)=exp(ik X·d),    ε real.

Let F_j(f_j,ε) be the complete complex far field of the ACTUAL sound-soft response to I_ε, in the normalization s=exp(ikr)F/(4πr)+O(r^-2).

For every γ>2/3 and every C0<∞ there is ε0>0 such that no 0<|ε|<ε0 and no such real smooth graph pair satisfy simultaneously

    F_a(f_a,ε)=F_b(f_b,ε) on all S²,
    δ≤C0 |ε|^γ.                                             (1.1)

Equivalently, exact same-data pairs cannot approach this seed with graph size O(|ε|^γ) for any γ>2/3. This is a static statement about possible sequences; differentiability, analyticity, or even continuity of f as a function of ε is not assumed.

The complete shell eigenspace is retained. This seed has at least eight real eigenfunctions at k², including the radial and all seven degree-three modes. No conclusion at γ=2/3 or below is asserted. No existence of any exact pair with ε≠0 is asserted.

## 2. Actual reference fields and normalization

The exact physical reference total field is

    U0(r)=M exp(−iA)sin(kr−A)/(kr),
    s0(r)=−M exp(−iA)sin A·exp(ikr)/(kr).

It satisfies U0=I0+s0, is zero at a and b, and only s0 is outgoing. Exterior uniqueness identifies the same U0 for both reference balls. The actual outward material-normal derivatives are

    q_a=M exp(−iA)/a,      q_b=M exp(−iA)/b.                  (2.1)

The inequalities 3<π<22/7 and π²<10 give 0<σ<5, 0<A<5/6 and B<299/42, hence B²<56. Every shell-resonant spherical degree satisfies ℓ≤6 by the radial Dirichlet energy identity. All of those degrees remain in the argument; they are never inverted or discarded. Here is the exact high-multiplicity calibration. The recurrence gives H3(z)=exp(iz)P(z)/z⁴, where P(z)=z³+6iz²−15z−15i. Direct expansion gives Im(P(B)conjugate(P(A)))=−(B−A)[6(AB)²+45AB+225−15(B−A)²]=0, since AB=σ and 2σ²+15σ+75−5L²=0. Also exp(i(B−A))=1. Thus j3(kr)y3(A)−y3(kr)j3(A) vanishes at both a and b. It is nonzero by the radial Wronskian j3 y3'−j3' y3=1/z². Multiplication by all seven real degree-three spherical harmonics gives seven independent shell eigenfunctions, in addition to the radial mode. This is not a numerical eigenvalue claim, and no assertion that these modes exhaust E is made.

Use real orthonormal spherical harmonics. The normalized zonal harmonic is Z_ℓ(θ)=sqrt((2ℓ+1)/(4π))P_ℓ(θ·d). The coefficient of the actual plane in this mode is

    c_ℓ=sqrt(4π(2ℓ+1)) i^ℓ.

Only degree zero is affected by subtracting I0. All selected degrees below are large and therefore use this exact coefficient without any incident truncation.

Write H_ℓ=j_ℓ+i y_ℓ for the outgoing spherical Hankel function, and D_ℓ=(2ℓ−1)!!, with D0=1. A term t_ℓ H_ℓ(kr)Z_ℓ has normalized far-field coefficient (4π/k)(−i)^(ℓ+1)t_ℓ. Every conversion between far field and outgoing coefficient below retains this fixed factor.

## 3. A genuine fixed-chart quadratic remainder

We prove the required remainder in the physical field trace, rather than assume a formal Newton expansion.

Fix R>b+1, enlarged if necessary in physical units, and let Ω_j=B_R\closure(B_(r_j)). Let V_j={u∈H¹(Ω_j):γ_(r_j)u=0}. Extend each graph f_j by a bounded linear real extension E_j f_j to a C¹ vector field supported in a collar of its reference inner sphere, zero near ∂B_R, with E_j f_j(r_jθ)=f_j(θ)θ. For δ0 small, Φ_f=Id+E_j f is a C¹ diffeomorphism from Ω_j to the deformed truncated exterior. Positivity of its Jacobian and preservation of the walls follow from ||E_jf||_(C¹) being small. Smooth f gives a smooth diffeomorphism and the original admissible smooth obstacle.

Let Λ_k be the outgoing exterior DtN map on the fixed sphere ∂B_R with outward radial derivative. Pull the physical TOTAL field back by Φ_f. It belongs to V_j and solves the exact variational problem

    a_f(u,v)=L_ε(v),
    a_f(u,v)=∫_(Ωj)[C_f∇u·∇conjugate(v)−k²J_f u conjugate(v)]
                            −<Λ_k γ_Ru,γ_Rv>,
    L_ε(v)=<∂r I_ε−Λ_kγ_R I_ε,γ_Rv>,                       (3.1)

where J_f=det DΦ_f and C_f=J_f(DΦ_f)^−1(DΦ_f)^−T. The right side is affine in ε and independent of f because Φ_f is the identity near the outer sphere.

Here a_0:V_j→V_j* is a bounded isomorphism. For clarity, its Fredholm foundation is the usual outgoing truncated exterior problem: use the coercive form ∫(|∇u|²+|u|²)−<Λ_iγu,γu>, where Λ_i is the decaying Yukawa DtN on the outer sphere. Its boundary contribution is nonnegative by the exterior Yukawa energy identity. The volume embedding is compact, and Λ_k−Λ_i:H1/2→H−1/2 is compact. The latter follows by subtracting the two exterior solutions with equal Dirichlet trace: the difference has zero boundary value, forcing in H¹, and hence H³ regularity on a smaller smooth collar, so its normal derivative gains regularity and is compact in H−1/2. Thus a_0 is Fredholm of index zero. A vector in its kernel extends across ∂B_R as an outgoing exterior solution with matching value and normal traces. Its complete inner Dirichlet trace is zero. The imaginary flux, Rellich, and connected-exterior continuation give zero. Fredholm index zero gives the stated isomorphism. These are the precise real-frequency exterior foundations also proved in staged C087 REQ3 AppendixA; no shell nonresonance assumption enters.

As maps of f in a sufficiently small X ball, J_f and C_f are real analytic into L∞. Indeed DΦ_f depends bounded-linearly on f, its determinant is polynomial, and the inverse is given by a convergent matrix Neumann series in L∞. Consequently a_f is analytic in bounded-operator norm V_j→V_j*. The operator inverse

    a_f^−1=[I+a_0^−1(a_f−a_0)]^−1 a_0^−1

is analytic in a fixed smaller ball by its Neumann series. Therefore u(f,ε)=a_f^−1 L_ε is analytic in f and affine in ε as a V_j-valued map. Its second f derivatives and its first f derivative for the incident-difference response are uniformly bounded on a smaller fixed ball. Taylor's integral formula proves

    ||u(f,ε)−u(0,0)−D_fu(0,0)f−ε∂εu(0,0)||_(H¹(Ωj))
        ≤C(||f||_X²+|ε| ||f||_X).                           (3.2)

Taking the fixed outer trace yields the SAME bound in H1/2(∂B_R). Because the pullback is the identity there, these are actual physical traces. The incident field is affine in ε, so its trace has zero remainder. Thus the remainder is the trace of an actual outgoing remainder FIELD on r>R, obtained by subtracting the reference scattered field and the two first variations from the actual scattered field.

For the difference of the two obstacles, denote this outgoing remainder by E and its unit-sphere outer trace by e_R(θ)=E(Rθ). Equations(3.2) and trace continuity give

    ||e_R||_(H1/2(S²))≤C(δ²+|ε|δ).                          (3.3)

All constants depend on the fixed reference geometry, k,R and chart, not on spherical degree or on a putative ε-dependent path. In particular the normalized far-field remainder also satisfies ||E∞||_(L²)≤C(δ²+|ε|δ), but (3.3) is the stronger physical estimate used below.

The distinction between material and Eulerian derivatives is essential here. For a fixed real graph direction f_j write V=E_j f_j, Φ_t=Id+tV, and u_t=U_t∘Φ_t, where U_t is the actual physical TOTAL field at fixed reference incidence I0. The analytic derivative dot u=∂_t u_t|_0 belongs to V_j and therefore has ZERO inner trace. The physical, or Eulerian, derivative is instead

    w=dot u−V·∇U0.                                        (3.4)

This identity follows by writing U_t=u_t∘Φ_t^−1 and differentiating on any fixed compact subset of the reference exterior. More explicitly, u_t=U0+t dot u+o(t) in H¹, U0 is smooth, and composition by Φ_t^−1 tends strongly to the identity in H¹ on a smaller compact subset. Differentiating the smooth reference term gives −V·∇U0; the composed t dot u term gives t dot u+o(t). Thus (3.4) is an actual compact-exterior H¹ derivative. Differentiating the physical Helmholtz equation against any fixed compactly supported test function gives (Δ+k²)w=0. On the inner sphere, V=f_jν and the tangential gradient of the identically zero reference trace vanishes. Hence the trace of (3.4) is

    γ_(rj)w=0−f_j ∂νU0=−f_j q_j.                         (3.5)

Near the outer sphere V=0 identically, so w=dot u there, including their outer value and normal traces. Differentiation of the exact transparent condition at fixed incidence consequently gives ∂r w=Λ_k γ_Rw, which identifies the outgoing exterior extension. Exterior Dirichlet uniqueness now identifies w with the physical outgoing solution used for the modal columns in section4. In particular, although (3.2) is first proved for the material pullback, its fixed-outer first variation is EXACTLY the outgoing Eulerian derivative with trace (3.5). This is the bridge that makes the whole-field remainder (3.3) and the modal boundary equations refer to the same physical derivative. The separately linear incident derivative is taken at f=0, where no change-of-coordinates correction is involved. This is also precisely the theorem of Kirsch1993DomainDerivative, Theorem2.1 and following Remarks(a),(b), DOI10.1088/0266-5611/9/1/005: on a bounded connected C² sound-soft obstacle in dimension2 or3, fixed k and plane incidence, every real C² boundary deformation has a far-field derivative equal to the outgoing Helmholtz response with trace −(deformation·ν)∂νU, with compact-exterior field convergence. R1 read that theorem's entire Section2 proof in `../R4/downloads/Kirsch_1993.txt`. Its real-deformation and connected-ball hypotheses hold here; linear integration gives the smooth radial Herglotz seed, and the incidence variation is separately linear. The stronger analytic remainder above is proved directly from (3.1), not imported from a first-derivative theorem.

## 4. Exact high-mode sensitivity of the two REAL controls

Let f_(a,ℓ),f_(b,ℓ) be the real coefficients against Z_ℓ. In an outgoing-coefficient equation, the real shape-derivative columns for the difference a minus b are

    −q_a/H_ℓ(A),       +q_b/H_ℓ(B).                          (4.1)

Indeed a sphere with boundary datum −q_j f_(j,ℓ) has outgoing coefficient −q_j f_(j,ℓ)/H_ℓ(kr_j). Different angular degrees do not mix in this reference derivative. Every nonlinear interaction of the actual deformed obstacles remains in E.

The outgoing coefficient of the reference plane response for sphere r_j is −c_ℓ j_ℓ(kr_j)/H_ℓ(kr_j). After multiplying by exp(iA), the exact full-data equality and its Taylor expansion therefore give, in each ℓ≥1,

    u_ℓ f_(a,ℓ)+v_ℓ f_(b,ℓ)=ε z_ℓ+η_ℓ,
    u_ℓ=−Q_a/H_ℓ(A),  v_ℓ=Q_b/H_ℓ(B),
    Q_a=M/a, Q_b=M/b,
    z_ℓ=exp(iA)c_ℓ[j_ℓ(A)/H_ℓ(A)−j_ℓ(B)/H_ℓ(B)],           (4.2)

where η_ℓ is, up to a sign and the unit phase exp(iA), the outgoing Hankel coefficient of E. Equality of full far fields justifies equality of outgoing coefficients, either by their fixed nonzero far-field multiplier or by Rellich outside R.

Regard (4.2) as a two-by-two REAL system. Put

    Δ_ℓ=j_ℓ(A)y_ℓ(B)−j_ℓ(B)y_ℓ(A).

Its determinant is Im(conjugate(u_ℓ)v_ℓ)=Q_aQ_b Δ_ℓ/(|H_ℓ(A)|²|H_ℓ(B)|²). In this convention Δ_ℓ is POSITIVE for all sufficiently large ℓ. The first-row norm of its inverse is exactly

    d_ℓ=|H_ℓ(A)|²|H_ℓ(B)|/(Q_a|Δ_ℓ|).                     (4.3)

Let f*_(a,ℓ) be the first real coordinate solving the exact unit-plane target (η_ℓ=0,ε=1). The two-wall real calculation gives

    f*_(a,ℓ)=−a sqrt(4π(2ℓ+1))/M
             ·[cos(A+ℓπ/2)j_ℓ(A)+sin(A+ℓπ/2)y_ℓ(A)].      (4.4)

This uses the actual plane coefficient, not an arbitrary residual direction. On one fixed parity and all sufficiently large ℓ,

    |f*_(a,ℓ)|≥sqrt(2ℓ+1)D_ℓ/(8k A^ℓ)≥c D_ℓ.             (4.5)

The cancellation-aware proof of (4.5) is reproduced in section5. The inverse formula implies the exact stability estimate

    |ε| |f*_(a,ℓ)|≤|f_(a,ℓ)|+d_ℓ|η_ℓ|.                    (4.6)

Low shell resonances make some low-degree real systems singular; they have no bearing on a system with sufficiently large ℓ. No uniform inverse on the full angular space, and no removal of the full E, is being assumed.

### Independent unequal-coefficient elimination

Root subsequently supplied the author note `phase_082/ROOT_APPROX_MODE_IDENTITY.md`; R1 read and checked it after deriving (4.2)–(4.6). It gives an equivalent direct audit that no exact-zero substitution is hidden in the inverse estimate. Write C for the phase-normalized incident coefficient, T_a,T_b for the two phase-normalized outgoing coefficients, and ξ_a,ξ_b for the real wall coefficients. Their ACTUAL linear boundary equations are C j_A+T_a H_A=−Q_a ξ_a and C j_B+T_b H_B=−Q_b ξ_b. Put ζ=T_a−T_b and D'=j_B y_A−j_A y_B=−Δ_ℓ. Multiplying their difference by H_B gives

    H_B ζ=C(j_B−j_A H_B/H_A)−Q_a ξ_a H_B/H_A+Q_b ξ_b.

The identities j_B−j_A H_B/H_A=iD'/H_A and Im(H_B/H_A)=−D'/|H_A|² therefore give the exact relation

    Im(H_B ζ)=D'/|H_A|²·[Re(C conjugate(H_A))+Q_a ξ_a].     (4.7)

The outer real control is retained and disappears only from this imaginary part because it is real. Setting C=ε exp(iA)c_ℓ and using the nonzero outgoing discrepancy ζ from the linearized equation yields precisely the bound (4.6), with discrepancy controlled by the actual Taylor remainder, rather than set to zero. This note is acknowledged as root author input; it carried no verification verdict. The physical outer-trace gain in section6 and the2/3 rate are separate R1 derivations.

## 5. Explicit Bessel estimates and determinant sign

The spherical recurrence f_(ℓ+1)=(2ℓ+1)f_ℓ/z−f_(ℓ−1), for f=j,y,H and ℓ≥1, follows from the radial equation and its standard initial functions. For a fixed z>0, set U_ℓ=z^(ℓ+1)|H_ℓ(z)|/D_ℓ. Since U0=1 and U1=sqrt(1+z²), the recurrence and the triangle inequality give

    U_(ℓ+1)≤U_ℓ+z²U_(ℓ−1)/[(2ℓ−1)(2ℓ+1)].

Taking successive maxima and using Σ_(ℓ≥1)1/((2ℓ−1)(2ℓ+1))=1/2 proves

    |H_ℓ(z)|≤K_z D_ℓ/z^(ℓ+1),
    K_z=sqrt(1+z²)exp(z²/2).                                (5.1)

For 0<A<1, the signed normalized recurrence for T_ℓ=A^(ℓ+1)(−y_ℓ(A))/D_ℓ has a minus sign, with T0=cos A and T1=cos A+A sin A. Strong induction using the same telescoping sum gives T_ℓ≥1/4. Hence

    −y_ℓ(A)≥D_ℓ/(4A^(ℓ+1)).                               (5.2)

Rodrigues integration by parts gives

    j_ℓ(z)=z^ℓ/(2^(ℓ+1)ℓ!)∫_(-1)^1 exp(izt)(1−t²)^ℓdt.

Its absolute value is at most z^ℓ/(2ℓ+1)!!. The exact weighted second moment is 1/(2ℓ+3). Since cos(zt)≥1−z²t²/2,

    j_ℓ(z)≥z^ℓ/(2ℓ+1)!!·[1−z²/(2(2ℓ+3))].                (5.3)

In particular j_ℓ(B)≥B^ℓ/[2(2ℓ+1)!!] for all sufficiently large ℓ. Combining (5.2)–(5.3),

    −j_ℓ(B)y_ℓ(A)≥B^ℓ/[8(2ℓ+1)A^(ℓ+1)],
    |j_ℓ(A)y_ℓ(B)|≤K_B A^ℓ/[(2ℓ+1)B^(ℓ+1)].

The ratio of the second bound to the first is at most 8K_B(A/B)^(2ℓ+1), tending to zero. Therefore for every ℓ beyond a fixed threshold,

    Δ_ℓ≥B^ℓ/[16(2ℓ+1)A^(ℓ+1)]>0.                          (5.4)

Substituting (5.1),(5.4) into (4.3) proves

    d_ℓ≤16 K_A²K_B(2ℓ+1)D_ℓ³/[Q_a A^(ℓ+1)B^(2ℓ+1)]
        ≤C C1^ℓ(1+ℓ)^p D_ℓ³                               (5.5)

for fixed positive constants C,C1 and a fixed polynomial power p (p=1 suffices after changing C). This independently verifies the proposed cubic-factorial far-residual sensitivity, including its determinant sign convention.

For (4.5), choose the fixed parity with |sin(A+ℓπ/2)|≥1/√2. The regular term cannot cancel the Neumann growth: for ℓ≥2,

    |cosφ j_ℓ(A)+sinφ y_ℓ(A)|
      ≥[1/(4√2)−A^(2ℓ+1)/((2ℓ+1)!!D_ℓ)]D_ℓ/A^(ℓ+1)
      ≥[1/(4√2)−1/45]D_ℓ/A^(ℓ+1)
      ≥D_ℓ/(8A^(ℓ+1)).                                    (5.6)

Equations(4.4),(5.6), a=A/k and M=√(4π) give exactly (4.5).

## 6. The physical outgoing remainder improves the rate

For every z>0 the exact spherical-Hankel modulus identity is

    z²|H_ℓ(z)|²=Σ_(j=0)^ℓ c_(ℓ,j)z^(−2j),
    c_(ℓ,j)=(ℓ+j)!(2j)!/[(ℓ−j)!(j!)² 2^(2j)]>0.             (6.1)

Here c_(ℓ,0)=1 and c_(ℓ,ℓ)=D_ℓ². For completeness, the finite outgoing polynomial obtained from H0=−i exp(iz)/z and the spherical recurrence makes the left side an even finite polynomial in z^−1 with constant coefficient1. If v=zH_ℓ then v''+(1−ℓ(ℓ+1)/z²)v=0. Thus w=|v|² satisfies

    w'''+4(1−ℓ(ℓ+1)/z²)w'+4ℓ(ℓ+1)w/z³=0.

Substituting that finite polynomial gives

    c_(ℓ,j+1)=(2j+1)(ℓ−j)(ℓ+j+1)c_(ℓ,j)/[2(j+1)],

which proves (6.1), positivity, and its final coefficient. Therefore the nonasymptotic bound

    |H_ℓ(z)|≥D_ℓ/z^(ℓ+1)                                  (6.2)

holds for all ℓ and every positive real z.

Project the actual outgoing remainder E on Z_ℓ outside the fixed sphere R. Its radial coefficient is η'_ℓ H_ℓ(kr). The trace coefficient is η'_ℓ H_ℓ(kR). Since η_ℓ in (4.2) differs from η'_ℓ by at most a unit phase/sign, equations(3.3),(6.2) give

    |η_ℓ|≤C(δ²+|ε|δ)(kR)^(ℓ+1)/D_ℓ.                       (6.3)

This factor 1/D_ℓ is a consequence of the actual outgoing PDE remainder. It would be unavailable for an arbitrary L² far-field error detached from a bounded physical trace. Combining (5.5),(6.3) gives

    d_ℓ|η_ℓ|≤C C2^ℓ(1+ℓ)^p D_ℓ²(δ²+|ε|δ).                 (6.4)

Also |f_(a,ℓ)|≤||f_a||_(L²(S²))≤Cδ. With (4.5)–(4.6), every sufficiently large degree on the selected parity obeys

    c |ε| D_ℓ ≤ Cδ+C C2^ℓ(1+ℓ)^p D_ℓ²(δ²+|ε|δ).            (6.5)

No angular mode has been omitted from the nonlinear remainder. Its bound is uniform in degree before choosing ℓ as a function of ε.

## 7. Exact exponent comparison and proof of the theorem

Suppose (1.1) holds along a sequence with η=|ε|→0 and δ≤C0η^γ, γ>2/3. On the fixed surviving parity choose the largest ℓ for which D_ℓ≤η^(−1/3). For small η this ℓ exceeds every fixed threshold above. The next same-parity degree has

    D_(ℓ+2)=(2ℓ+1)(2ℓ+3)D_ℓ>η^(−1/3),

so

    η^(−1/3)/[(2ℓ+1)(2ℓ+3)]<D_ℓ≤η^(−1/3).                 (7.1)

Moreover D_ℓ≥ℓ!≥(ℓ/e)^ℓ implies ℓ=o(log(1/η)). Consequently every fixed C^ℓ(1+ℓ)^q is η^(−o(1)). This is an elementary estimate of the selected integer degree, not an interchange of infinite series.

Divide (6.5) by ηD_ℓ. Equations(7.1) and δ≤C0η^γ bound its three right-hand contributions by constants times

    η^(γ−2/3−o(1)),
    η^(2γ−4/3−o(1)),
    η^(γ−1/3−o(1)),                                       (7.2)

respectively. All three tend to zero for γ>2/3, contradicting the positive constant on the left. This proves the sequence exclusion. If the asserted uniform ε0 for a fixed C0 failed, choosing a sequence ε→0 from its failures would give that contradiction, so the quantified version in section1 follows.

The originally proposed γ>3/4 calculation is also valid as a weaker result. If only ||E∞||_(L²)≤C(δ²+ηδ) is used, then |η_ℓ| has no 1/D_ℓ gain and (6.5) has D_ℓ³. Choosing D_ℓ≈η^(−1/4) gives the normalized exponents γ−3/4, 2γ−3/2 and γ−1/2, all positive for γ>3/4. The improvement to2/3 is justified specifically by the true outer-trace Taylor bound and outgoing continuation, not by changing the nonlinear remainder assumption silently.

## 8. Hostile checks, limitations, and original endpoint

The reference ε=0 radial same-data pair remains legal and nontrivial; the theorem explicitly requires ε≠0. Arbitrary low-mode resonant motions are allowed and enter δ; they cannot cancel a selected high-degree real system, while their nonlinear interactions are retained in the uniform remainder. Arbitrary nonaxisymmetric smooth graph components are also permitted. The selected zonal coefficient is merely one actual projection of the full data equation.

The result does not assume a path or differentiable return, and therefore goes beyond the preceding C¹ tangent obstruction. It excludes rates such as δ=O(|ε|^(3/4)) and O(|ε|), but not δ=O(|ε|^(1/2)), a critical2/3 rate, or slower approach. Finite-cutoff tangent matching remains possible at large cost; it does not contradict the exact full-data sequence exclusion.

Only a fixed neighborhood of this explicit auxiliary radial pair is considered. No arbitrary original pair is assumed connected to it. No statement about ε=1, a remote path, topology-changing limits, or the original full-class uniqueness alternative follows. The first open physical arrow is to control an exact continuation outside this excluded cusp, or derive a static original-plane obstruction independent of the auxiliary seed.

## 9. Reproducibility and proof status

The proof uses fixed-domain variational inversion, exact real two-wall modal algebra, Rodrigues, a spherical recurrence and its positive modulus polynomial, and an explicit integer-degree selection. The primary shape derivative source is fully stated in section3 and was read with its complete proof. Native theorem search was executed and its raw result is saved; none of its unrelated returns is imported. No numerical campaign, solver, installation, verifier, descendant or formalization was used. Exact symbolic/rational checks of the exponent identities and coefficient recurrences are preserved separately; they support algebra, not a numerical certificate of the theorem.

Terminal verdict for this bounded author result: CHECKPOINT.
