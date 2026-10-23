# A quantitative real-dual certificate on the frozen first-H output

execution_backend: PHAROS. Worker closureadjoint, bounded continuation R3.
Status: AUTHOR_UNVERIFIED. This is one complete proof probe, not a fact.
No native submission is authorized. The endpoint problem remains open.

The result below supplies an all-dual modulus and an explicit ordinary
outer control ABOVE an independently calculated physical source-error
floor. It does not prove that this floor or the resulting low-order price
passes an arbitrarily prescribed test on the already frozen instance.
In particular the floor is not claimed to be quadratic in the residual.

## 1. The fixed instance and the actual real operator

Fix k>0 and d in S² before geometry, and keep p(x)=exp(ik d·x), with
coefficient one. A legal CB material is nonempty, bounded, path connected,
with compact connected embedded one-sided C∞ complete boundary and
connected own exterior. For a material E let U_E=p+s_E be its complete
sound-soft total field on G_E=R³\closure(E). Thus (Δ+k²)U_E=0,
U_E=0 on the entire wall, and s_E is outgoing. Material normals point
into their own fluid. FF4 means

 v(Rω)=exp(ikR)F_v(ω)/(4πR)+O(R^-2)

for an outgoing v. Ordinary far field is v∞=F_v/(4π).

Freeze one actual instance and its EXECUTED first path from accepted
fact_id ac6edaca56e3ddfa. No initial parameter is chosen again here.
Its outer B0 is the solid torus of major radius R0=32/k and minor
radius a0=8/k, in coordinates e3=d, parametrized by

 Y0(z)=((R0+a0 cos θ)cos φ,(R0+a0 cos θ)sin φ,a0 sin θ),
 z=(θ,φ) in T², J0(z)=a0(R0+a0 cos θ), Σ0=∂B0.

The inner body D*, its finite even n, s=2π/n, positive h, full channel
design, all three cavity coefficients and all six actual roots are
fixed. The inward parallel housing has minor radius a0-δ, δ>0 fixed;
write Cδ for it, Γδ for its wall, Yδ=Y0-δν0 and
Jδ=(a0-δ)(R0+(a0-δ)cos θ). The accepted original continuation W0
of U_B0 is used only on its paid domain G_Cδ. Set gδ=W0|Γδ.

Let f be the native real trigonometric first-path profile and Ψ_u the
native complete collar map with wall value Y_u=Y0+u fν0. Put

 B_u=Ψ_u B0, Σ_u=∂B_u, q_u=∂ν_u U_Bu,
 v_u(Y_u z)=f(Y0 z)ν0(Y0 z)·ν_u(Y_u z),
 V_u=Obs E_Bu(q_u v_u), R_u=Obs(U_Bu-U_D*), e_u=||R_u||X.

Here E_E is the COMPLETE outgoing Dirichlet solver and P_E,y its
Poisson column per unit physical surface area. Obs includes the full
field and full complex FF4 in the unchanged spaces

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C).

Every Cartesian derivative through order two occurs once; the sphere
norm uses function, covariant gradient and covariant Hessian with
ordinary area. These are real Hilbert spaces when taking duals.
Inner products on the complex spaces are conjugate-linear first.
Restriction Yplus→X has norm at most one.

Write a=t0(R_0,V_0)_R/||V_0||X², t0=1/4, v0=||V_0||X, and
take the ACTUAL first output u=a. Native constants are ell=||Lδ||X,
0<η≤1, M and Lresp. Accepted ac6 supplies

 R_0=s²Lδ+ε0, ||ε0||Yplus≤s²ell η/16,
 dR_u/du=-V_u, ||V_u-V_t||Yplus≤Lresp|u-t|,
 e_0≥(1-η/16)s²ell, a≤t0 e_0/v0,
 e_a≥κe_0, κ=47/64.                                      (1)

The last inequality is also reconstructed in P. Let R=R_a, e=e_a>0.
For an integer r≥4 define the ACTUAL ordinary outer operator

 K_real:H^r(Σ_a;R)→X, K_real F=Obs E_Ba(q_a F).             (2)

H^r is the square-sum physical covariant-derivative norm through r.
The residual derivative is -K_real. For any continuous REAL master-X
functional λ set ρ(λ)=||K_real*λ||H^{-r}. These are all master-X
duals, not just exact annihilators or trial boundary densities.

## 2. An independent physical source and its complete discrepancy

Let z_b=(θ*+π,π) be the frozen native phase point, y0=Y0(z_b),
yδ=Yδ(z_b), Jd=Jδ(z_b)>0. To specify Lδ and its real coefficient,
put c0=(1,i,0)^t, Fδ^0=(E_Cδ(Re gδ,Im gδ,cos φ))∞,
Dδ=Jd P_Cδ,yδ (Re gδ,Im gδ,cos φ)(yδ)^t and
b(H)=4πH∞(-d) for a three-column source H. Then

 rδ={-Im(c0* b(Dδ))-2k Re〈Fδ^0 c0,Dδ∞ c0〉}
                              /(k||Fδ^0 c0||²),
 Lδ=Obs[Dδ c0+rδ E_Cδgδ].                                (3)

The quotient is the native full-load/full-Gram coefficient; it is
real and finite. No third column is removed. Put t=s²δ and define
the REAL signed measures

 μ0=-t[Jd Dirac_y0+rδ dS0],
 μa=(Ψ_a)#μ0-a v_a dS_a,
 H_a=∫Σ_a q_a(y)Obs P_Ba,y dμa(y).                       (4)

These are explicit forward-source formulas, independent of a desired
inverse. A Dirac is integrated against a separated smooth observation
kernel; it is not an H¹ boundary datum. Define

 k_u(z)=q_u(Y_u z)Obs P_Bu,Y_u z in Yplus,
 A_gap=Lδ+δ[Jd k_0(z_b)+rδ Obs E_B0q_0],
 m0=t[Jd+|rδ|area(Σ0)].

The new-wall Jacobian j_u is defined by Y_u*dS_u=j_u J0 dz.
There are finite, explicitly forward constants C_K,C_atom,C_pass with

 ||k_u-k_t||C0(T²;Yplus)≤C_K|u-t|,
 ||A_gap||Yplus≤δ²[Jd C_atom+|rδ|C_pass].                (5)

Their construction is in P; they use the complete outer inverse and
physical source derivatives, not the inner resonant inverse. The exact
source discrepancy, with K_u μ meaning integration of k_u against
the reference measure μ, is

 R-H_a=s² A_gap+ε0+(K_0-K_a)μ0
                       +aV_a-∫_0^a V_u du.             (6)

Thus the following nonnegative, forward-defined number is a valid debit:

 D_raw=s²||A_gap||Yplus+s²ell η/16
                         +C_K a m0+(Lresp/2)a².         (7)

It retains finite grid, complete positive-h source transfer, original
load, full Gram, complementary background, and current-wall transport.
Using the norm of the EXACT signed sum (6) can improve the debit;
no such cancellation is assumed. In particular (7) is not a distance
to a range and not an inverse-defined target norm.

## 3. Optical scalar, with the outer and inner conventions distinguished

Let γ=k/(16π²), m=||q_a||L²(Σ_a)²>0,
Wχ=Obs E_Ba(iq_a), and

 ℓ_E(w)=Im F_w(d)-2γ Re∫S² F_w conjugate(F_E), E=B_a,D*.

All these are continuous real master-X functionals. The current outer
operator has ℓ_Ba(K_real F)=0 for every real F, whereas
ℓ_Ba(R)=-γ||F_R||². Its natural projected target is therefore

 R_Bproj=R+α_B Wχ, α_B=γ||F_R||²/m,
 p_B=α_B||Wχ||Yplus≤C_B e², C_B=γ||Wχ||Yplus/m.         (8)

This projection is an analytical debit, not an extra complex actuator.
It satisfies ℓ_Ba(R_Bproj)=0 exactly. No smallness hypothesis is needed
for its denominator. Define D_B=D_raw+p_B and β_B=D_B/e.

For comparison, the earlier R2 convention used ℓ_D*. Its denominator
is d_D=ℓ_D*(Wχ)=m+2γ Re∫F_Wχ conjugate(F_R). If d_D≠0, set

 R_Dproj=R-α_D Wχ, α_D=γ||F_R||²/d_D,
 p_D=|α_D| ||Wχ||Yplus, D_D=D_raw+p_D, β_D=D_D/e.       (9)

For e≤m/(4γ||F_Wχ||L²), d_D≥m/2 and p_D≤2C_Be².
Without that CHECKED cap, the exact p_D is retained. R_Dproj and
R_Bproj are different targets. The theorem below holds for either,
using its own D_P and β_P; (8) is unconditional on the frozen state.

## 4. All-dual modulus with explicit derivative loss

Choose once a nonnegative EVEN β∈C_c∞(R²), supported in the unit disk,
with integral one, and 0<σ0<1 whose periodic coordinate disk at z_b
is fixed. Let J_a^coord(z)=J0(z)j_a(z). For 0<σ≤σ0 define the REAL
smooth profile on the actual complete wall by

 Fσ(Y_a z)=-t Jd σ^-2 β((z-z_b)/σ)/J_a^coord(z)
                       -t rδ/j_a(z)-a v_a(Y_a z).       (10)

No q is divided out. The Jacobian in the atom term is EXACT, so
integration uses a centered Euclidean bump with unit physical mass.
The compact bump is periodically extended at chart seams.

Let m2=∫R² |x|²β(x)dx and
C2=max{1,(m2/2)sup_z ||D²_z k_a(z)||bilinear→Yplus}.
Let B_r^H and B_j^∞ be the finite explicit chart/product constants
in P(12), formed from derivatives of (J_a^coord)^-1 and β. Set

 d2=t Jd C2,
 P_r=t Jd B_r^H,
 Q_r=t|rδ| ||(j_a^-1)∘Y_a^-1||H^r+a||v_a||H^r,
 T_r=P_r+σ0^(r+1)Q_r,
 P_j∞=t Jd B_j∞,
 Q_j∞=t|rδ| ||(j_a^-1)∘Y_a^-1||Cj+a||v_a||Cj,
 T_j∞=P_j∞+σ0^(j+2)Q_j∞.                               (11)

Here (j_a^-1)∘Y_a^-1 means the function with value 1/j_a(z) at Y_a z;
it is not the inverse coordinate map. All norms are physical wall norms.
Then, for every σ in this range,

 ||K_real Fσ-H_a||Yplus≤d2 σ²,
 ||Fσ||H^r≤T_r σ^(-r-1), ||Fσ||Cj≤T_j∞ σ^(-j-2).       (12)

Consequently for EVERY λ∈X'_R and either projection P=B or D,

 |λ(R_Pproj)|≤T_r σ^(-r-1)ρ(λ)
                             +(D_P+d2σ²)||λ||.         (13)

Put α=2/(r+3), Φ_r(x)=x^α+x for x≥0, and

 A_r=2[T_r^α d2^(1-α)+T_r σ0^(-r-1)].

For every UNIT dual test, the explicit inequality sought is

 |λ(R_Pproj)|≤A_r Φ_r(||K_real*λ||H^{-r})+β_P e.        (14)

For arbitrary nonzero λ its homogeneous version uses
||λ|| Φ_r(ρ(λ)/||λ||). In particular ρ=0 is included by a limit.
The coefficient A_r is bounded by e times finite forward constants:

 t/e≤δ/[κ(1-η/16)ell], a/e≤t0/(κv0).                  (15)

Thus Φ is not defined through an inverse, an optimal control, a
singular-value law, or a target class assumed to be reachable.
The source regularity used is one real finite point mass plus smooth
physical densities, and C² regularity of the complete current kernel.

Equivalently, let M_K≥max(1,||K_real||H^r→X) be any explicit forward
bound and G=M_K^-2 K_real K_real*, using the real Hilbert Riesz
identifications for this composition. For 0≤z≤1, its FULL real spectral
projection satisfies

 ||1_[0,z](G)R_Pproj||X
 ≤A_r(M_K^α+M_K) z^(1/(r+3))+D_P.                     (16)

All zero and small spectral modes are retained. This pays an explicit
version of helper69's proposed spectral test, but with the physical
floor D_P, NOT an unproved O(e²) floor.

## 5. Price, actual physical debit, and unresolved alternatives

For a requested 0<ε<1 satisfying ε>β_P, choose

 σ=min{σ0,sqrt((ε-β_P)e/d2)}.

The concrete (10) satisfies ||K_real Fσ-R_Pproj||X≤εe and

 ||Fσ||Cj≤(T_j∞/e)
  max{σ0^(-j-2),(d2/((ε-β_P)e))^((j+2)/2)} e.          (17)

The same profile approximates the RAW R at least as well under the
upper certificate (7); no optical imaginary control is implemented.
Formula (17) is a finite-Cj approximation price, linear in e for a
fixed positive tolerance margin, with exponent (j+2)/2 in that margin.

P supplies a complete current-wall normal extension Hσ with
|Hσ|_j≤E_a,j||Fσ||Cj in the dimensionless seminorm
|H|_j=max_(i≤j) k^(1-i)||D^iH||∞. The collar width and all extension,
inverse, normal, area and regraph costs are retained. A sufficiently
small straight physical step I+λ_step Hσ has the original raw law

 e_new≤[1-λ_step(1-ε)+Q_a λ_step² B_1² e]e,             (18)

where B_j is the coefficient multiplying e in (17), Q_a is a complete
outer forward constant, and P gives the explicit finite step tests.
An undamped step needs its geometry, full-inverse and Taylor tests;
a positive damped step alone does not prove summable renewal.

For the R31 ADVISORY cumulative allowance η_B, the next comparison is

 spent_B,2+λ_step E_a,2 B_2 e≤η_B.                     (19)

The accepted first-H path belongs in spent_B,2. Neither positivity of
the remaining allowance nor (19) is inferred here. No inner inverse is
charged to this outer-only step; D* and every hidden fluid/channel and
root remain fixed. R31 is not an accepted predecessor or endpoint claim.

At the frozen output, ε≤β_P defeats THIS upper-certificate argument;
it does not prove unattainability. If ε>β_P, (17) is explicit, but the
physical budget comparisons still have to pass. R2's initial refinement
and ac6's one-profile thresholds do not themselves certify those new
comparisons. No change of δ,n,h, no quadratic total source floor, no
invariant update, and no exact distinct equal-FF4 pair is asserted.
