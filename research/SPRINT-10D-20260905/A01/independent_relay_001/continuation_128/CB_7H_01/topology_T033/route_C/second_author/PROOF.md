# Actual positive bulb cone: annular proof and finite-support boundary

Author C2; AUTHOR_RESEARCH. Independent review NOT_RUN; fresh NOT_SUBMITTED.
This is a proof of the scoped assertions below, not of CB or SC. No numerical
claim, nonlinear inverse or connected geometry construction is made.

## 1. Fixed object, norms and dependencies

Fix k>0, d in S², p(x)=exp(ik d·x), and one lawful smooth bounded CB
material D. Its actual total field is U=p+s on its own connected exterior;
U vanishes on its whole boundary and only s is outgoing. Write

    s(rω)=exp(ikr) A(ω)/(4πr)+O(r^-2),   A=F_D.

Let U_D(x;-θ) be the actual response on this SAME D to exp(-ik θ·x).
It is an auxiliary mathematical response, not a variable physical incidence.
For every x beyond a fixed sphere enclosing D set

    g_x(θ)=-4π U(x) U_D(x;-θ).

The output Hilbert space is H=L²(S²;C), regarded as REAL, with pairing
Re∫conj(f)h. Surface measure has mass4π. A positive packet is a FINITE sum
Σ a_j g_xj with a_j≥0. For R enclosing D let K_R^unb denote its L²-closed
positive cone with all |x|>R. An upper support restriction is explicitly
different and is introduced in section7.

The fixed-background outgoing Dirichlet solver and its smooth separated
Green kernel are the standard physical forward problem already used in
D003. Its full small-ball result, used only in section6, is

    F_(D union B_ε(x))=A+ε g_x+O_C¹(S²)(ε²),   ε>0,

at each fixed true-fluid point and below its actual separation/inverse
threshold. The old-wall return and all sphere modes are in that result.
This proof neither discards those terms nor imports a many-body estimate.
The small-ball proof was read FULL in D003 and C006; its predecessor is
phase065/P_CORE section1. These are author-level dependencies, not accepted
verdicts. Everything involving the arbitrary L² dual is derived below.

The elementary tools used are Gaussian integration, density of spherical
polynomials in L², Cauchy–Schwarz, Green's identity, and real Hilbert-space
separation. Fixed-domain forward continuity and the full outgoing expansion
are needed only in their stated fixed-D form. No bound uniform over changing
materials is assumed.

## 2. A uniform annular Herglotz estimate

For h∈L²(S²), put H_h(x)=∫h(θ)exp(-ik θ·x)dθ and define

    ||V||_AR²=(1/R)∫_R^(2R)∫_S² |V(r,ω)|² dω dr.

Finite measure implies h∈L¹, so Gaussian integration and Fubini give

    ∫_R³ exp(-|x|²/R²)|H_h(x)|² dx
      =π^(3/2)R³ ∫∫h(θ)conj(h(η))
                       exp(-k²R²|θ-η|²/4)dθ dη.

For every θ the integral in η of the nonnegative symmetric kernel is

    2π∫_-1^1 exp[-k²R²(1-t)/2]dt
      =4π(1-exp(-k²R²))/(k²R²).

The Schur bound follows directly by applying
2|h(θ)h(η)|≤|h(θ)|²+|h(η)|² and integrating the symmetric kernel.
Consequently the Gaussian integral is at most
4π^(5/2)R k^-2 ||h||². Since the Gaussian weight is at least exp(-4) on
R≤|x|≤2R, change to spherical coordinates to obtain

    ||rH_h(rω)||_AR² ≤ C_H² ||h||²,
    C_H²=4 exp(4) π^(5/2)/k².                         (2.1)

This is a radial-average estimate, not a uniform estimate on every sphere.

## 3. Radiation asymptotics for EVERY L² density

First suppose h is the restriction of a polynomial on R³. For each ω,
average h around the latitude θ·ω=t. The average m_ω(t) is a polynomial
in t: angular integration kills odd transverse powers and converts even
powers into powers of 1-t². Its endpoint values are h(±ω), and its first
two derivatives are uniformly bounded over ω for this fixed polynomial.
Two integrations by parts in

    H_h(rω)=2π∫_-1^1 exp(-ikr t)m_ω(t)dt

therefore give uniformly in ω

    rH_h(rω)=(2π/(ik))[exp(ikr)h(-ω)-exp(-ikr)h(ω)]+O(1/r). (3.1)

Polynomials restricted to S² are dense in L². The right-hand leading term
in (3.1) has AR norm at most4π||h||/k. Thus (2.1) and a three-term triangle
inequality extend (3.1) to every fixed h∈L² in precisely the sense

    ||rH_h-(2π/(ik))(exp(ikr)h(-ω)-exp(-ikr)h(ω))||_AR→0. (3.2)

Indeed approximate h by one fixed polynomial h_n, take limsup_R first,
and then let ||h-h_n||₂ tend to zero. No pointwise stationary phase for
an L² function or nonuniform spherical-Bessel limit has been invoked.

Now form the COMPLETE actual response

    Z_h(x)=∫h(θ)U_D(x;-θ)dθ=H_h(x)+Z_h^sc(x).

On every compact set, each x-derivative of H_h is bounded by a finite
constant times ||h||₂. Its old-wall trace therefore has the same fixed
Sobolev bounds. Apply the fixed outgoing Dirichlet solver, then the Green
representation on one fixed enclosing sphere. This proves that Z_h^sc has
a smooth far field S_h, depending boundedly on h, and

    rZ_h^sc(rω)=exp(ikr)S_h(ω)/(4π)+O(||h||₂/r)

uniformly in ω. The remainder comes from the uniform fixed-surface kernel
expansion, rather than differentiating an unspecified error. Equivalently
one may integrate the uniformly smooth auxiliary plane-direction family.
Define

    A_h(ω)=2π h(-ω)/(ik)+S_h(ω)/(4π),
    B_h(ω)=-2π h(ω)/(ik).

Both are L²; S_h is the full outgoing return and is not set to zero. With
γ=d·ω and U(rω)=exp(ikrγ)+O(1/r), (2.1)–(3.2) imply

    b_h(r,ω):=r Re[U(rω)Z_h(rω)]=T_h(r,ω)+e_R(r,ω),
    T_h=Re[A_h exp(ikr(1+γ))+B_h exp(ikr(γ-1))],
    ||e_R||_AR→0.                                      (3.3)

For the product error, ||rZ_h||_AR is uniformly bounded and |U-p|≤C/R
on the annulus, so its AR norm is O(1/R). The original plane is a plane
throughout; it is never substituted by an L² angular atom.

## 4. The actual polar has no nonzero L² member

Suppose h≠0. The set where B_h≠0 has positive measure. The exceptional
latitudes γ∈{-1,0,1} have zero surface measure. Hence there is a measurable
set E of positive measure and numbers b_0>0, M<∞, δ>0 such that on E

    |B_h|≥b_0,   |A_h|+|B_h|≤M,
    dist(γ,{-1,0,1})≥δ.

This follows by exhausting the nonzero set by such bounded level sets.
For every frequency λ≠0,

    |(1/R)∫_R^(2R) exp(iλr)dr|≤2/(R|λ|).

Expand T_h and T_h². All their nonconstant frequencies are among
k(1+γ), k(γ-1), twice those, 2kγ and 2k. They stay away from zero on E.
Uniform boundedness of the coefficients therefore gives

    (1/R)∫_R^(2R)∫_E T_h→0,
    (1/R)∫_R^(2R)∫_E T_h²
                  →(1/2)∫_E(|A_h|²+|B_h|²)>0.          (4.1)

If Re(UZ_h)≥0 on the whole sufficiently remote exterior, then b_h≥0
there and (T_h)_-≤|T_h-b_h|. Equation(3.3) makes the averaged L² norm of
(T_h)_- on E tend to zero. Cauchy–Schwarz makes its averaged L¹ norm tend
to zero. The first limit in (4.1) then makes the averaged L¹ norm of
(T_h)_+ tend to zero as well. But |T_h|≤M on E, so the average of T_h²
is at most M times the average of |T_h| and tends to zero, a contradiction.
The same argument applied to -b_h excludes Re(UZ_h)≤0 on a remote tail.

Thus for every nonzero h∈L² the actual smooth function Re(UZ_h) takes
both strict signs beyond every enclosing radius. Smoothness in x follows
from the integral/forward construction, so this is a statement about true
fluid points, not about only a.e. angular representatives.

Let q belong to the real polar of K_R^unb, with convention
Re∫conj(q)g_x≤0 for all |x|>R. Setting h=conj(q) gives

    Re∫conj(q)g_x=-4π Re[U(x)Z_h(x)].

A nonzero q would make Re(UZ_h)≥0 on that entire tail, which was just
excluded. Therefore the polar is {0}.

## 5. Exact meaning of positive-cone closure

A proper closed convex cone in a real Hilbert space has a nonzero polar:
project a point z outside it to y in the cone. The projection inequality
gives ⟨z-y,w-y⟩≤0. Taking w=0 and w=2y gives ⟨z-y,y⟩=0, and hence
⟨z-y,w⟩≤0 for every w in the cone. This contradicts section4. Therefore

    K_R^unb=L²(S²;C) as a real Hilbert space.             (5.1)

Explicitly, for every target H∈L² and η>0 there are a finite N, true-fluid
centers |x_j|>R and positive real a_j such that

    ||Σ_(j=1)^N a_j g_xj-H||₂<η.                        (5.2)

Zero coefficients can be removed and repeated centers combined. Enlarging
R beforehand excludes both actual materials, any fixed protected region,
or any prescribed finite set of old centers. No bound is supplied for N,
the centers, the coefficients, their sum or conditioning, any finite-radius
interaction constant, a physical step size, or connected geometry costs.

The EXACT finite cone is not H: its elements are smooth angular functions.
More significantly, section6 excludes every nonzero ACTUAL same-plane
far-field difference from even the exact real linear span. No equality or
nonlinear root follows from (5.1).

## 6. Optical compatibility: an actual residual is not an exact packet

Put c=k/(16π²). For the present normalization, original-plane flux gives

    Im A(d)=c||A||₂².                                  (6.1)

Here is a direct proof retaining the plane. For a fixed enclosing sphere S,
outgoing Green representation gives

    A(θ)=∫_S[s ∂_n exp(-ik θ·y)-exp(-ik θ·y)∂_n s]dS_y.

Thus B=∫_S[conj(p)∂_n s-s∂_n conj(p)]=-A(d), exactly at finite radius.
The mixed part of the imaginary total flux is Im B, because replacing
conj(s)∂_n p by -s∂_n conj(p) preserves its imaginary part. Incident flux
integrates to zero. The scattered flux tends to c||A||₂². Total flux is
zero since U vanishes on EVERY material wall. This proves (6.1).

Define the real functional on continuous angular functions

    Λ_D(v)=Im v(d)-2c Re∫conj(A)v.

Apply (6.1) also to the actual detached-ball obstacle and substitute the
full C¹ small-ball expansion from section1. Dividing the identity difference
by ε and letting ε↓0 gives

    Λ_D(g_x)=0.                                        (6.2)

This uses a physical positive radius, not a free load or a negative radius.
Hence (6.2) holds for every finite real combination and every positive packet.

For any second actual same-plane material B, set Δ=F_B-A. Subtraction of
its flux identity and (6.1) gives

    Λ_D(Δ)=c||Δ||₂².                                   (6.3)

If Δ≠0, (6.2)–(6.3) prohibit exact finite-packet equality. They also prohibit
convergence in any norm controlling both L² and evaluation at d, including
C⁰ and H^s(S²) for s>1. They do not prohibit L² convergence, because the
evaluation term is not continuous in L². For a nonlinear ACTUAL increment
V=F_new-A, its exact equation is Λ_D(V)=c||V||₂²; thus this argument does
not exclude a nonlinear physical endpoint.

For a packet v and error e=Δ-v with ||e||₂≤η, (6.3) implies

    Im e(d)≥c||Δ||₂²-2c||A||₂ η.                       (6.4)

This is an error at the actual original forward direction, not an invented
dual datum. The norm mismatch is unavoidable for this particular target.

## 7. Reconstructing the bounded-support cap, and an all-target exclusion

The complete fixed-D plane family has, uniformly in θ,

    U(x)=exp(ik d·x)+O(1/|x|),
    U_D(x;-θ)=exp(-ik θ·x)+O(1/|x|).

Choose R_0, enclosing all solids being compared when needed, so the product
differs from exp(ik(d-θ)·x) by at most1/4 for |x|≥R_0. Such a finite R_0
comes from this fixed actual solver. For R≥R_0 set

    a_R=min(1,1/(2kR)).

When R_0≤|x|≤R and |θ-d|≤a_R, the phase has absolute value at most1/2.
Using cos t≥1-t²/2 gives

    Re g_x(θ)≤-4π(7/8-1/4)≤-2π.                      (7.1)

Let ψ_R be any smooth nonnegative cap function of integral1 supported in
|θ-d|<a_R. Then for a positive packet in this annulus, with M=Σa_j,

    2πM≤-Re∫ψ_R v≤||ψ_R||₂ ||v||₂.                    (7.2)

This reproduces D005: ψ_R is a nonzero smooth real L² polar for the
bounded-support cone. The cap radius depends on R; it is not a common
L² polar for the unrestricted cone.

There is a stronger consequence specific to actual residuals. Suppose such
packets v_n converge in L² to Δ. Equation(7.2) bounds all their coefficient
masses. The kernel family g_x for x in the compact annulus is uniformly
bounded in every angular C^m norm, by the fixed forward map. Thus v_n are
equicontinuous and uniformly bounded; some subsequence converges uniformly.
Its limit equals Δ a.e. by L² convergence and hence everywhere, since Δ is
smooth. Equation(6.2) passes to that limit, contradicting (6.3) when Δ≠0.
Therefore EVERY nonzero actual same-plane difference is outside the
L²-CLOSED bounded-support remote positive cone. No sign assumption on
Re∫ψ_R Δ is needed. This is a linear packet exclusion only.

## 8. Explicit packet cost and a positive L² error floor

Here are quantitative versions of that compactness argument. From the
plane derivative k|x| and the full auxiliary scattered-field derivatives,
there is a finite fixed-background C_g such that

    ||∇_S² g_x||_∞≤C_g(1+|x|),   |x|≥R_0.             (8.1)

All θ derivatives of the auxiliary scattering are O(1/|x|), with constants
from the compact old wall and its fixed outgoing inverse. U(x) is bounded
on this remote set. These facts prove (8.1) without a changed-geometry
estimate or a bound on the number of bulbs.

Write N=||Δ||₂>0, L_Δ=||∇_S²Δ||_∞ and δ_0=cN²/2. If

    η≤N²/[4(1+||A||₂)],

(6.4) implies |e(d)|≥δ_0. Let L=||∇e||_∞. On a geodesic cap of radius
ρ=min(1,δ_0/(2L)), with ρ=1 if L=0, |e|≥δ_0/2. Its area is
2π(1-cosρ)≥(π/2)ρ² for 0≤ρ≤1. Therefore

    η≥(δ_0/2) sqrt(π/2) ρ.

If also η<δ_0 sqrt(π/2)/4, then ρ<1 and

    L≥c_* δ_0²/η,   c_*=sqrt(π/2)/4.                  (8.2)

Using (8.1), every positive remote packet approximating Δ that accurately
must pay the necessary weighted coefficient budget

    Σa_j(1+|x_j|)≥[c_*δ_0²/η-L_Δ]/C_g.                (8.3)

This is a lower bound only. It gives no upper cost, count, conditioning or
physical radius. Under b_j=t a_j, the physical weighted-radius sum is t
times this derivative budget; shrinking t can change its implication.

For an explicit bounded-support floor, choose ψ_R as the normalized bump
χ(|θ-d|²/a_R²), where χ(t)=exp[-1/(1-t)] for t<1 and zero for t≥1.
The chordal cap of radius a has area πa². On its inner half-radius cap
χ≥exp(-4/3), while χ≤exp(-1) everywhere. Consequently

    ||ψ_R||₂≤C_ψ/a_R,   C_ψ=4exp(1/3)/sqrt(π).

When η≤N, equations(7.2) and (8.1) give

    L≤L_R:=L_Δ+C_g(1+R) C_ψ N/(π a_R).

The following strictly positive number is therefore a valid error floor:

    ε_R=min{ N,
             N²/[4(1+||A||₂)],
             δ_0 sqrt(π/2)/4,
             c_*δ_0²/(1+L_R) } >0.                    (8.4)

Indeed ||Δ-v||₂<ε_R would satisfy all smallness conditions and would make
(8.2) imply L>1+L_R, a contradiction. By continuity the same lower bound
holds for the L²-closed bounded-support cone. This formula uses actual
fixed-D norm constants; their numerical evaluation is not claimed.

For R≥1/(2k), the estimates also imply, for sufficiently accurate packets,

    c_*δ_0²/η≤L_Δ+(2k C_g C_ψ N/π)R(1+R).             (8.5)

Thus arbitrarily accurate one-background positive packet approximation to
a fixed nonzero actual difference necessarily lets the support radius
escape to infinity, with this explicit necessary rate inequality. This
statement is at a FIXED background and FIXED target. It does not constrain
all changing-background iterations or arbitrary nonlinear geometries.

## 9. A specific two-material use of the sign, and its remaining gap

Let A=F_D1, B=F_D2, F=A-B≠0. Suppose v_1 and v_2 are positive packets
for their OWN actual backgrounds, so their residual derivative is w=v_1-v_2.
Their individual optical tangencies give exactly

    Λ_D1(w)=2c Re∫conj(F)v_2.                          (9.1)

Indeed Λ_D1(v_1)=0 and Λ_D1(v_2)=Λ_D2(v_2)-2c Re∫conj(F)v_2.
For w=-F, (6.3) requires

    Re∫conj(F)v_2=||F||₂²/2.                          (9.2)

Section4, or the smooth actual sign calculation D002 applied to D2 and F,
gives a genuine remote point x with P=Re∫conj(F)g_(2,x)>0. Use the
positive scalar a=||F||₂²/(2P). The single actual derivative v_2=a g_(2,x)
satisfies (9.2) exactly. Then v_(1,target)=v_2-F obeys
Λ_D1(v_(1,target))=0. No arbitrary complex bulb coefficient was used.

This pays one necessary real compatibility coordinate and nothing more.
Realizing v_(1,target) by a positive first-material packet in a sufficiently
strong complete observation norm and with useful finite cost is unproved.
Neither a bounded-support two-material cone characterization nor a full
inverse follows. The positive scalar a may be arbitrarily large. The
one-material mass argument (7.2) cannot be applied to w: its two cap
contributions can cancel. M's finite interaction and geometry analysis
remains a separate unpaid dependency for any physical realization.

## 10. Scoped author theorem and terminal boundary

For the fixed actual D,p,k,d and complete kernels g_x of section1:

1. The real L² polar of the positive cone generated beyond ANY enclosing
   radius is {0}; its L² closure is all complex L² viewed as a real space.
2. Every finite packet obeys the optical tangent identity (6.2). A nonzero
   actual same-plane far-field difference obeys (6.3), so is not in the
   exact real span and cannot be approximated in norms retaining forward
   evaluation by those packets.
3. With the genuinely remote threshold R_0 of section7, every fixed upper
   radius R has a smooth L² polar, and every nonzero actual difference has
   the strictly positive error floor (8.4). Arbitrarily accurate unrestricted
   packets must satisfy the cost and radius inequalities (8.3),(8.5).
4. For two actual materials, one positive second-material bulb derivative
   can satisfy the scalar optical compatibility (9.2); full realization is
   not asserted.

Sections2–9 prove these statements. They preserve the complete incoming
Herglotz field, the original plane atom, the actual outgoing correction,
all angular modes and the true exterior. The first OPEN carrying arrow is
to realize the optically compatible TWO-material full residual correction
with controlled finite positive coefficients/locations and complete actual
nonlinear/connected-geometry costs. No such arrow is supplied here.

Reproduction is analytic: check the Gaussian row integral, the density
limit, the four radial frequency combinations, exact finite-sphere flux,
and the two elementary cap inequalities. No external public theorem is
imported. No verifier or reviewer acceptance is claimed.
