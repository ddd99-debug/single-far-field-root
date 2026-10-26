# Complete collar forcing, cancellation, and the failed weighted estimate

Author derivation; not reviewed and not a fact. This file records the substantial response probe. Its conclusion is **no new carrying estimate on the frozen interval**, not a theorem that the collar fails. The exact metric is proved in ACTUAL_FLOW.md. The historical mathematical interfaces actually consumed are identified in DEPENDENCIES.md.

## 1. Physical comparison and exact whole-fluid secant

Write E1=D_src(1) and E_λ=Ξ_λ(E1), so E_0=E1. B_λ is the old outer comparison family; the actual physical reference remains B_a. Define, using the same complete own-exterior fields and full FF4 observation,

    C_corr(λ)=Obs(U_E1-U_Eλ),
    Q_λ=Obs(U_B0-U_Bλ),
    F_λ=Obs(U_Bλ-U_Eλ),
    Q_tail(λ)=Obs(U_Bλ-U_Ba).

Subtraction of the same four total fields gives

    F_0=ε_1,  F_λ-F_0=C_corr(λ)-Q_λ,
    R_phys(λ)=F_λ-Q_tail(λ),
    F_a=R_phys(a),  F_a-F_0=C_corr(a)-Q.

Here Q=Q_a. Only outgoing differences are observed. At intermediate λ the tail Q_tail is present.

On the **entire** truncated fluid Ω=B_(45/k)\overline(E1), let V be the H1 space with zero trace on every material wall. Pull back the actual total field by Ξ_λ and write u_λ=U_Eλ∘Ξ_λ. The exact bilinear form, with no conjugation in its second argument, is

    𝓑_λ(u,v)=∫_Ω(C_λ∇u·∇v-k^2 j_λ uv)
                  -<Λ_45^+ Tr u,Tr v>.

The equivalent sesquilinear form is 𝓑_λ(u,bar v). Every outgoing spherical multiplier in Λ_45^+ is retained. Since Ξ is the identity near the sphere, the original unit-plane load

    L_p(v)=<∂_r p-Λ_45^+p,Tr v>

does not change. Set D_λ=𝓑_λ-𝓑_0. Its exact expression is the volume integral with coefficients C_λ-I and j_λ-1; it is supported only where the actual collar flow acts. Full Dirichlet scattering uniqueness and the Fredholm formulation give the inverse of 𝓑_λ at each legal smooth body. Subtracting the two weak equations gives

    u_λ-u_0=-𝓑_λ^{-1}D_λ u_0,
    F_λ-F_0=O 𝓑_λ^{-1}D_λ u_0-Q_λ.             (1)

O is the fixed outgoing observation map from the sphere trace. The difference is outgoing, while u_0 is the full plane-loaded field. Formula (1) is valid throughout [0,a]; no small perturbation norm or moment-complement inverse is needed for the identity. For completeness, the full inverse argument of BE009 §4 applies to each of these legal bodies: the gradient energy minus the exterior Laplace sphere DtN controls H1 by compactness and the outer trace. The mass term and outgoing-minus-Laplace sphere operator are compact perturbations, so the complete zero-material operator is Fredholm of index zero. Its kernel has zero sphere radiation by the positive imaginary Hankel multipliers; the complete outgoing expansion vanishes outside the sphere, and unique continuation on the connected own fluid gives zero everywhere. Thus the full inverse exists. This does not give a useful uniform numerical norm or a moment-complement inverse.

For a continuous complex linear functional ζ on Y, define the complete transpose test field z_{λ,ζ} by 𝓑_λ(v,z_{λ,ζ})=ζ(Ov) for every v in V. The invertible symmetric bilinear form supplies it; a Hermitian adjoint formulation would conjugate the test field. Substituting v=𝓑_λ^{-1}D_λ u_0 into this defining equation, (1) reads

    ζ(F_λ-F_0)=D_λ(u_0,z_{λ,ζ})-ζ(Q_λ).     (2)

This is a forced paired test: the perturbation is tested against the actual original total field and the complete observation adjoint. Its norm involves the supremum over all unit Y-dual functionals, not only three far-field components. Small ||F_0||_Y does not control either field on the support of D_λ. No such near-wall bound is inferred.

## 2. Finite complement elimination identifies the correlated forcing

The physical moment region is fixed by the collar, as proved in ACTUAL_FLOW §2. Use the three real moment densities σ_j of the actual E1 construction and moments m_j(v)=∫σ_jv. Their right inverse is inherited from the original physical cavity modes. The common nullspace is W=intersection ker m_j.

The following formulas hold on any interval where the restricted full form 𝓑_λ|_W has a bounded inverse. That inverse is available at 0 from the historical source theorem and hence on some neighborhood of 0 by the coefficient Neumann argument. Its continuation to a is **not** assumed. Define T_λ f in W by

    𝓑_λ(T_λ f,z)=f(z) for every z in W.

Let w_{λ,j} be the complete lifts with m_i(w_{λ,j})=δ_ij and 𝓑_λ(w_{λ,j},z)=0 on W. Let v_λ=T_λ L_p, Z_{λ,ij}=𝓑_λ(w_{λ,i},w_{λ,j}), b_{λ,i}=L_p(w_{λ,i}). Then

    u_λ=w_λα_λ+v_λ,   Z_λα_λ=b_λ.

All three coefficients are physical coefficients. Their third component is not set to zero. The support of the moment forcings remains in the actual fixed cavity; the exterior portions of these lifts and the background are homogeneous separately.

Symmetry of 𝓑_λ and fixed moments give the following exact finite formulas:

    w_λ=w_0-T_λ D_λ w_0,
    v_λ=v_0-T_λ D_λ v_0,
    (Z_λ-Z_0)_ij=D_λ(w_0,i,w_λ,j),
    (b_λ-b_0)_i=-D_λ(w_0,i,v_λ).                (3)

For the first line, subtract the two lift equations and test against W; the lift difference has zero moments. The background equation is identical with load L_p fixed. For the matrix formula, 𝓑_λ(w_λ,i,w_λ,j)=𝓑_λ(w_λ,i,w_0,j), since their difference in the second slot is in W; the analogous 𝓑_0 pairing removes the difference in the first slot. Symmetry identifies the displayed ordering. Finally

    L_p(w_λ,i-w_0,i)
      =𝓑_λ(v_λ,w_λ,i-w_0,i)
      =-D_λ(w_0,i,v_λ),

which proves the fourth line. Thus load and real detuning are not independent input differences.

Set α_0=Z_0^{-1}b_0 and u_0=w_0α_0+v_0. Combining both changes before taking norms gives

    [b_λ-b_0-(Z_λ-Z_0)α_0]_i
       =-D_λ(w_0,i,v_λ+w_λα_0)
       =-D_λ(w_λ,i,u_0).                         (4)

For the second equality, substitute the first two lines of (3). The two correction pairings agree because

    f(T_λ g)=𝓑_λ(T_λ f,T_λ g)=g(T_λ f)

for any two bounded functionals on W. This is a bilinear transpose symmetry, not a positivity assertion.

Keep the original positive normalization t_h=h^3 exp(-μ_ch/h), where μ_ch is the square root of the first Dirichlet eigenvalue of the original unit tube cross-section. Define

    Hhat_λ=w_λ/t_h,  Zhat_λ=Z_λ/t_h^2,
    bhat_λ=b_λ/t_h,  γ_λ=t_hα_λ,
    fcal_λ,i=t_h^{-1}D_λ(w_λ,i,u_0).

Here γ is a three-component physical coefficient vector. Equations (3)–(4) yield

    γ_λ-γ_0=-Zhat_λ^{-1} fcal_λ,
    u_λ-u_0=-T_λ D_λ u_0-Hhat_λ Zhat_λ^{-1}fcal_λ,
    F_λ-F_0=
       O[T_λ D_λ u_0+Hhat_λ Zhat_λ^{-1}fcal_λ]-Q_λ. (5)

This is the full forced version of the loaded secant. The complement/background and moment corrections occur in T_λ D_λ u_0; the linked load and Schur changes combine into the single pairing fcal. There is no independent port load, no omitted third component, and no derivative of a C0 transfer error. Formula (5) is a more explicit forcing problem than merely listing Δbhat-ΔZhat γ_0, but it is not a size estimate.

Let Fh_λ map the three lift coefficients to their complete ordinary far field, meaning FF4 divided by 4π; Fh_λ(-d) is the column of the three values at -d, and the adjoint uses the original L2(S2) inner product. The exact radiation identity continues wherever these lifts exist:

    Z_λ=Re Z_λ-ik Fh_λ^*Fh_λ,
    b_λ=4π Fh_λ(-d).

It follows by applying full outgoing Green identities to the lifts and the plane, with their real moments; the volume forcings cancel in the physical total field. If the **actual** normalized Gram satisfies (Fh_λ/t_h)^*(Fh_λ/t_h)≥gI, imaginary energy gives ||Zhat_λ^{-1}||≤1/(kg). The original g_K/2 reserve is paid only at the old fixed-housing box; it is not asserted on this collar. Full 𝓑_λ invertibility does not itself establish this Gram bound or the chosen complement's invertibility.

## 3. Physical boundary stress: the longitudinal terms do not stand alone

Differentiate the exact fixed-h weak equations, not the source transfer remainder. On an interval with the above complement,

    Z'_ij=𝓑'_λ(w_i,w_j),
    b'_i=-𝓑'_λ(w_i,v_λ),
    b'-Z'α=-[𝓑'_λ(w_i,U_Eλ)]_i.                  (6)

The derivative lift and background terms vanish or combine because they have zero moments, as in the finite calculation. When expressed in the current physical domain, the derivative form is the full strain integral

    ∫ [(div W)(∇u·∇v-k^2uv)
           -(DW∇u)·∇v-(DW∇v)·∇u].

Equivalent transposed placements of DW give the same contracted symmetric tensor. ACTUAL_FLOW §4 expands this tensor explicitly for the prescribed torus-normal field.

On supp W, each lift, the background and the total field solve the homogeneous Helmholtz equation: their volume moment forcings are supported in the fixed, disjoint cavity. For any such field u write q_u=∂_νu on the current complete material wall. For two such fields u,v define

    P=W(∇u·∇v-k^2uv)
       -(W·∇u)∇v-(W·∇v)∇u.

The product rule shows div P equals the strain integrand; the remaining terms are -(W·∇u)(Δv+k^2v)-(W·∇v)(Δu+k^2u), which vanish there. W vanishes near the outer sphere and the volume sources. On the material wall the domain normal is -ν, both fields have zero trace, and ∇u=q_uν, ∇v=q_vν. Hence P·(-ν)=(W·ν)q_uq_v. The divergence theorem gives

    𝓑'_λ(w_i,w_j)=∫_(∂Eλ)(W·ν)q_wi q_wj dS,
    𝓑'_λ(w_i,U_Eλ)=∫_(∂Eλ)(W·ν)q_wi q_Eλ dS. (7)

These are bilinear products, with no conjugate; their real parts can have either sign. Integrals include exposed housing, rounded mouth rims and every channel wall meeting W. Purely tangential components contribute zero to the boundary expression even when their volume coefficient derivative is large. Thus an isolated χ' term, or a large t_h^{-2} coefficient, is not a proof of real physical detuning or failure.

The actual resonant forcing is now explicit:

    γ'=-Zhat_λ^{-1} t_h^{-1}
              [∫_(∂Eλ)(W·ν)q_wi q_Eλ dS]_i.   (8)

This retains correlation with the complete actual load. To obtain the requested paired response, its contribution must still be combined with the complementary response and V_λ, not bounded as an independent chosen coefficient.

## 4. Test for cancellation by normalization

There is an exact full-field test against the inference 'large normalized coefficients imply physical failure.' At any one of these actual domains, change the three moment coordinates by an arbitrary real invertible matrix T. Then

    w_new=wT, Fh_new=Fh T,
    Z_new=T^T ZT, b_new=T^T b,
    w_new Z_new^{-1}b_new=wZ^{-1}b.

The nullspace W and the background field do not change. All plane-load and radiation identities are preserved, and all observation modes are unchanged. For T=e^{τ/h}I with arbitrary real coordinate parameter τ, individual normalized columns, loads and matrices have arbitrarily large coordinate increments at fixed h, while their fully loaded physical contribution is exactly constant. This is an exact change of representation of the original full field, not a scalar replacement scattering model. It refutes only the inference from a large isolated normalization term.

Conversely, a real renormalization removes a deformation only if its complete lift, matrix and load changes satisfy these simultaneous congruence relations (with the corresponding background). It does not grant a different independent scalar normalization to each physical mouth. Even in the old limiting column representation H=Σ_p P_yp r_p, a proposed row rescaling d_p r_p can come from a three-coordinate change only if r_p T=d_p r_p for every p. This is an overdetermined constraint for the m=n^2 original rows, and the actual moving-housing Poisson kernels change as well. No claim is made that the frozen rows violate it, or that violation proves the physical half-block impossible. The point is that the algebraic cancellation has precise hypotheses; kinematic displacement supplies none of them.

## 5. Attempt to transfer the old full weighted receiver estimate

The directly read historical BE009 §6 uses the *entire* receiver, all modes, full exact outer DtN, and a common weight. In dimensionless coordinates its tube weights have slope b_p=μ_ch/r_p-O(1), where r_p=ℓ_p h(1+hβ_p). The positive deficit μ_ch/r_p-b_p≥c_*>0 pays the fixed route curvature, and leaves a positive mass term of order h^{-1}. Section 7 then uses complete entrance/exit cells and a relative Wronskian, not an unweighted polynomial error divided by t_h.

For a real Lipschitz weight ψ constant near the outer sphere and continuous at all cuts, put z=e^ψ u. In the reference Cartesian domain the exact weighted identity is

    Re 𝓑_λ(u,e^{2ψ}bar u)
      =∫ [C_λ∇z·∇bar z
            -(k^2j_λ+∇ψ·C_λ∇ψ)|z|^2]
         -Re<Λ_45^+Tr z,Tr bar z>.                     (9)

Expanding ∇u=e^{-ψ}(∇z-z∇ψ) proves it: the real cross terms cancel. No spectral mode or interface conormal is discarded. Inserting the exact C_λ from ACTUAL_FLOW shows that axial stretch, shear and transverse strain all enter the weight penalty. A change in the axial distance alone is not the operator's full change.

Let ε_λ=max{||C_λ-I||_∞,||j_λ-1||_∞}. Subtracting the two sides of (9), without any unknown solution norm disguised as a constant, gives

    |ΔE_ψ(z)|≤ε_λ ∫_K
           [|∇z|^2+(k^2+|∇ψ|^2)|z|^2].             (10)

K is the actual support of the coefficient change. This inequality is an exact coefficient perturbation estimate for arbitrary admissible z.

There is a concrete scale loss if one tries to absorb (10) with the *old* almost-critical weight. On any old tube portion, use dimensionless coordinates and tests vanishing at its end cuts, so no receiver hypothesis is involved. The old energy calculation, its positive deficit and transverse Poincare give constants c,C depending on the fixed routing/box such that its positive weighted energy controls

    ||∂_s z||^2 + r_p^{-2}(∫|∇_t z|^2-μ_ch^2∫|z|^2)
                  +h^{-1}||z||^2.

The middle term is nonnegative and contains every transverse mode. Since r_p is comparable with h and |∇ψ| is O(h^{-1}), the unweighted gradient and weight-penalty norm on the right of (10) are bounded above by C h^{-1} times this positive energy: restore the ground-state term μ_ch^2r_p^{-2}||z||^2, then use the h^{-1} mass margin. Therefore the direct norm-absorption attempt charges

    |ΔE_ψ(z)|≤ C (ε_λ/h) E_0,ψ(z).              (11)

A sufficient smallness test for this particular absorption step is Cε_λ/h<1/2. This is not a necessary physical condition and does not assert a lower bound on (10). It is the concrete price of applying absolute coefficient perturbation to the old weight.

For L1=||DW||_∞ in Euclidean operator norm, flow differentiation gives ||DΞ_λ||,||DΞ_λ^{-1}||≤e^{λL1}. Thus e^{-3λL1}≤j_λ≤e^{3λL1}, and all eigenvalues of C_λ lie in [e^{-5λL1},e^{5λL1}]. In particular ε_λ≤e^{5λL1}-1. This bound contains no additional factor h. The original selection predicates bound a||f||_∞ by δ/256 and h from above; they do not provide Cε_a<h/2. The retained n and h cannot be reselected to impose that comparison. No numerical assertion that it fails at the actual frozen member is made.

There is a second independent migration gap. BE009 (6.2) is a coercivity statement for **homogeneous** receiver solutions. The difference field in (1) or (5) has the actual volume forcing D_λ u_0 and moment/complement correction. It is not such a homogeneous solution of the old receiver operator. The old compactness proof cannot simply be invoked on it. A forced estimate with the actual source and cut-data norms is required, even if (11) happened to be affordable.

We tried to avoid (11) by adapting the weight to the transported tube. Formula (9) permits this, but the old normalizations μ_ch/h and r_p^3e^{-κ_pℓ_p} then cannot be retained without a new argument. The differential matrix in ACTUAL_FLOW gives noncircular transverse distortion and shear; the changed cuts, full mouth cells, reflected modes and common receiver must be matched together. A first-mode length heuristic omits exactly those terms. There is presently no paid finite-h bound for that forced defect on the required interval. A changed coordinate normalization can cancel only as in §4; neither the physical column relation nor the linked real matrix congruence has been established.

This is the substantive failure of the direct weighted migration, after retaining its full equations. It is not merely the assertion that a smooth dependence constant is unknown.

## 6. Same-root compensation problem exposed by the calculation

Equation (7) identifies a specific term that the existing six controls could address: the full real symmetric detuning

    ∂_λ Re Z = Re[∫_(∂Eλ)(W·ν)q_wi q_wj dS]_ij.

Starting at the actual original endpoint root u_1, define a combined actual geometry Ξ_λ Y_{u(λ)}(E1), with Y_{u_1}=Id. A possible target is a specified real symmetric matrix A_tar(λ) satisfying A_tar(0)=Re Z_0/t_h^2. The same-root equation is

    G(λ,u)=Re Z(λ,u)-t_h^2 A_tar(λ)=0,
    u'=-(D_u Re Z)^{-1}
                   [∂_λ Re Z-t_h^2 A_tar'].             (12)

Choosing A_tar constant would cancel the identified real detuning in the original normalization. It does not enforce the desired field: Fh, linked b, Gram, all lifts and background also change with u. There are no free six response controls. A different target must satisfy the actual linked-load compatibility and be shown realizable; it cannot be set equal to the desired response by definition.

For a justified control neighborhood with remaining radius r_u and inverse bound J_u, a concrete continuation obligation is

    ∫_0^{λ_*} J_u(λ)
        (||∂_λ Re Z||+t_h^2||A_tar'||)dλ < r_u,

together with the complement, control-Jacobian and geometric bounds throughout that neighborhood. No such interval reaching the useful amplitude has been certified here. The historical h^{-2} normalized control-to-trace estimate likewise applies on its original fixed geometry only; extending it to this combined family needs proof.

The total Eulerian speed is W+(Ξ_λ)_*v_Y. Its full pushforward cost is specified in GEOMETRY_AND_COST.md and must enter both the response integral and price. The unaugmented a||W||_Cm is not the cost of (12).

## 7. Exact unpaid output and result of both attempts

At any interval where §2 is valid, the required full-amplitude test is

    ||O[T_a D_a u_0+Hhat_a Zhat_a^{-1}fcal_a]-Q||_Y≤S/48. (13)

Without a verified complement range the unconditional equivalent is

    ||O 𝓑_a^{-1}D_a u_0-Q||_Y≤S/48,               (14)

where 𝓑_a denotes the pulled **inner** weak operator at collar parameter a, not the physical reference body B_a. Formula (14) retains the exact coefficients in ACTUAL_FLOW and the original plane load. A sharper direct test may use an earlier λ and R_phys=F_λ-Q_tail.

Attempt A used the original weighted full tube/receiver argument on the forced secant: the explicit perturbation debit (11) and the forced-receiver estimate are unpaid at frozen h. Attempt B combined the linked load and Schur changes before estimating: this produces (4), (7) and (8), and removes unjustified inferences from isolated detuning. It still needs a full bound for those actual pairings, their complement, and the observation relative to Q on the used amplitude. The exact coordinate countertest in §4 rules out declaring physical failure from the normalization loss alone. No actual counterexample to halving was obtained.

Consequently neither (13), (14), nor an earlier direct half-residual inequality has been proved. The outcome of this probe is NO_NEW_CARRYING_ESTIMATE. A future continuation should first establish an actual forced receiver/cell estimate with a transport-adapted normalization, retaining (4)'s combined forcing, or prove the compensated range in (12) together with its linked field variation. Repeating a scalar eta test, the old formal secant, or fixed-h finiteness would not resolve this failure.
