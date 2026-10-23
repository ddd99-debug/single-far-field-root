# Same-body toroidal physical approximation and actual conormal zeros

Worker stage11r2b, continuation round32, 2026-10-22.
execution_backend: PHAROS. **AUTHOR_UNVERIFIED.** This is one complete
author proposition. No fact_submit, gate, independent acceptance, or
original equal-far-field pair is claimed.

## Objects fixed before the accuracy is chosen

Fix k>0 and d in S², and retain the sole incident field
p(x)=exp(ik d·x), with coefficient one. Choose an orthonormal frame
(e1,e2,e3), e3=d. A legal CB material is a nonempty bounded open set
with path-connected material, connected compact embedded one-sided C∞
complete boundary, and connected own exterior. Write U_D=p+s_D for its
actual sound-soft total field. The full complex FF4 convention is
s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

In these coordinates put ρ(x)=sqrt(x1²+x2²), R0=32/k, a=8/k, and

    B={(ρ-R0)²+x3²<a²},        x0=R0 e1.

The actual field U_B has a positive complete inward analytic collar;
fix one width ε_B>0, reduced below the tubular radius of ∂B. Fix
δ=min(ε_B/4,1/(2k)), b=a-δ, and

    C={(ρ-R0)²+x3²<b²},        Ω=B\closure(C).

The complete continuation W of U_B is defined on all of
G_C=R³\closure(C). It is not assumed to extend through the deep
material of C. Set Γ_C=∂C, V=U_C, and g=W|Γ_C. Let P_C be the full
outgoing Dirichlet Poisson operator on G_C, with physical-area kernel
P_y(x), so W=V+P_Cg. For outgoing v, v^∞ denotes its ordinary far field,
namely its FF4 coefficient divided by 4π.

Fix the complete real collar

    K={x:dist(x,∂B)≤δ/4}.

Before choosing any quadrature, choose η>0 so that the full Poisson
kernel and V extend boundedly and single-valuedly to the complex
2η-neighborhood of K, including one source tangential derivative.
The proof constructs such an η from the fixed separation from Γ_C.
Put O_η={z in C³:dist(z,K)<η} and X=H∞(O_η), with sup norm.
For an outgoing v put

    ||v||_Y=max(||v||_X,4π||v^∞||_C0(S²)).

Differences of total fields are outgoing and are measured in Y.
For a complex function of two real chart variables, the C¹ norm below
is the maximum of its sup norm and the sup of the Euclidean operator
norm of its real derivative.
All of B,C,δ,K,η,X and the original k,d,p are fixed as the requested
accuracy changes. In particular this norm contains a fixed positive
complex neighborhood of the entire real observation collar.

Let z1 be the first positive zero of the spherical Bessel function j1,
R=z1/k, and K0=B_R(x0). This closed reference cavity fits inside C
with more than 2/k clearance. Its complete k² Dirichlet kernel is
three dimensional, with real L²(K0)-orthonormal basis

    φ_j(x0+rω)=N j1(kr)Y_j(ω),
    Y_j(ω)=sqrt(3/(4π)) ω_j,  j=1,2,3,
    q0=N k j1'(z1)<0.

Here q0 is a cavity normalization constant, not the actual material
conormal. Each φ_j is extended by zero outside K0.

## Candidate proposition

For every ε>0 there is a finite physical channel design and h_ε>0 such
that, for every 0<h<h_ε, one and the same actual legal CB material D_h
has all the following properties.

1. **Physical complete approximation.** closure(D_h) is contained in B,
   dist(closure(D_h),∂B)≥δ, and B\closure(D_h) is connected. The
   complete original-plane field satisfies

       ||U_Dh-W||_Y<ε.                                      (S1)

   Thus the entire wall residual is small, as is the full complex
   FF4 difference F_Dh-F_B. This is not a free-density or finite-mode
   approximation. B is a fixed genus-one observer, outside the known
   spherical/ellipsoidal graph classes used by c9/536/c20.

2. **Only one degree-one cavity and its required finite routes.**
   Choose finite distinct inner directions ξ_p and physical outer
   points y_p in Γ_C. In z=kx coordinates join kx0+z1ξ_p to ky_p
   by disjoint smooth embedded curves of lengths ℓ_p, straight and
   normal near both ends, with interiors in k(C\closure(K0)). Drill radii

       r_p(h)=ℓ_p h(1+β_p h)

   in dimensionless coordinates, round the corners at dimensionless
   width h²/100, and use only six protected real cavity-wall controls
   u in R⁶. Their actual root u_h is O(h³). The complete boundary has
   genus m when there are m routes. Every channel is present with
   positive radius and the full complement is retained.

3. **Actual rank-two zeros on this D_h.** Put

       q_h=∂_{ν_Dh}U_Dh,      t_h=h³ exp(-μ/h),

   where ν_Dh points from material into its own fluid and μ² is the
   first Dirichlet eigenvalue of the unit disk. The design protects
   two spherical patches about x0±R e3 from every mouth and tuning
   support. There are r_m in (0,1/4) and ρ_m in (1/2,3/2), independent
   of h at this finite design, such that in the charts

       Ψ_±(s)=x0+R(s1,s2,±sqrt(1-|s|²)),  |s|≤2r_m,
       a_m=-q0 ρ_m sqrt(3/(4π))>0,

   one has

       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)→0.        (S2)

   For h small enough that the error in (S2) is ≤a_m r_m/16,
   each chart contains exactly one zero in |s|≤r_m, located in
   |s|<r_m/4. Its real derivative has smallest singular value
   at least a_m/(2t_h) in s coordinates. On the annulus
   r_m/2≤|s|≤r_m,

       |q_h(Ψ_±(s))|≥a_m r_m/(4t_h),
       ∂_θ arg q_h(Ψ_±(r cosθ,r sinθ))≥1/2.                (S3)

   The second formula means the derivative of a local argument;
   its integral around a circle is 2π. No global single-valued angle
   on an annulus is asserted. These are actual U_Dh zeros and phase
   margins, not zeros transferred from the different π/k body of 710.

4. **The quantitative information actually supplied.** For the fixed
   finite design there are positive constants c_m,C_m,h_geo,m and a
   nonnegative modulus e_mass,m(h)→0, defined from its actual complete
   aperture traces. There are nonnegative error functions E_m(h)→0
   and e_c,m(h)→0, and a nonnegative quadrature bias Q_m that can
   first be made arbitrarily small, such that

       ||U_Dh-W||_Y≤Q_m+E_m(h),
       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (S4)

   Simultaneously, for 0<h<h_geo,m, the physical channel radii are
   at least c_m h/k, the rounding scale is h²/(100k), and a complete
   normal tubular radius of ∂D_h is at least c_m h²/k. The outer
   gap is at least δ, and the protected chart radius is Rr_m.
   To obtain (S1)–(S3), first choose Q_m<ε/2, then choose the same
   positive h to satisfy E_m(h)<ε/2, the right side of (S4) less
   than a_m r_m/16, and h<h_geo,m. These finitely many eventual
   conditions have a common positive interval.

No rate for e_mass,m relative to h² is claimed. The finite design,
its route clearances, β bounds, six-control inverse, r_m and constants
may depend on ε. There is no uniform residual/reach, residual/safe-step,
M/real-wall-residual, or changing-body physical-response budget. In
particular this proposition does not authorize a zero-wall iteration,
assert a second exact zero wall, or establish a distinct original CB pair.

## Proof status and provenance

P.md is the complete proof attempt. All new claims are internal to that
one object and are not promoted to verified predecessors. The fixed
outgoing source conventions cite native edce6d1507222d53, part 1.
The n35 target-adapted construction and n36 collar analysis are credited
as author methods and reconstructed, including the receiver conjugation
correction. The actual one-port zeros of native 710f3a7e2925744b are
not an input to (S2). The accepted uniqueness classes are used only to
state their topological nonapplicability, never to infer existence of a
counterpair. External boundary analyticity and its precise reading scope
are recorded in SOURCE_READINGS.md.
