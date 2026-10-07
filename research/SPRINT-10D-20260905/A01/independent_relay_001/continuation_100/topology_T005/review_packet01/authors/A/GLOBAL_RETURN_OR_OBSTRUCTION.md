# Exact source retuning, analytic inverse loss, and a failed complete-plane launch

AUTHOR A / C100 / c018_topology/T005. AUTHOR_RESEARCH, not independently reviewed or accepted. RH_MODE=RETHLAS_ONLY. This is a complete derivation of scoped auxiliary countertests. It is not a CB/SC terminal proof. No verdict from an old manuscript or review is a premise.

## 1. Actual geometry, fields, spaces and unchanged endpoint

Normalize by y=k O^T x, Oe3=d. All formulas below have k=1 and p=e^{ix3}; the final coordinate change back is x=Oy/k and does not change the originally fixed physical k,d or plane coefficient. Set

    T*=(-15+sqrt(160π²-375))/4,
    a=-π+sqrt(π²+T*), b=a+2π, Q=a/b,
    φ_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a), H_l=j_l+i y_l,
    E_l=H_l(b)/H_l(a), M f=P3 f,
    γ=-a^(-2), α=-(ab)^(-1), β=-1/(b²E3).

The exact recurrence and Wronskian give φ0(a)=φ0(b)=φ3(a)=φ3(b)=0, E0=Q real, E3 real and nonzero, φ_l'(a)=γ and φ_l'(b)=-1/(b²E_l) for l=0,3. The degree-three determinant reduces to 2T*²+15T*+75−20π²=0. This is the exact C095 seed identity, not a numerical near-root.

Elementary bounds suffice here without the finite certificate: the quadratic is negative at 0 and positive at 5 because 3<π<22/7 and (22/7)²<10. Thus 0<T*<5, a=T*/b<5/6, and b<299/42, so b²<56. The last inequality implies nonresonance for all l≥7: a nonzero two-endpoint radial Dirichlet solution would satisfy

    0=∫_a^b [r²(φ_l')²+(l(l+1)−r²)φ_l²] dr>0.

No statement about the low-degree eigenspace is needed for the high-mode obstruction below; all low resonances are retained.

For arbitrary complex z0,z3 let

    U=z0 φ0+z3 φ3P3,
    g=-i z0 H0(a)j0-i z3 H3(a)j3P3,
    s=i z0 j0(a)H0+i z3 j3(a)H3P3.

Then U=g+s, s is outgoing on r>a, and U vanishes on BOTH whole spheres. The materials B_a and B_b are distinct strictly nested balls, have smooth connected boundaries and complete connected exteriors, and are SC. Restriction of the SAME outgoing s to r>b solves the second exterior problem. No field is evaluated in the opponent's solid. The sole singularity of the displayed outgoing terms is inside both solids. These are exact AUXILIARY_INCIDENT pairs, not original-p pairs.

Use real Hilbert spaces

    X=A_σ^{1/4}, Y=A_T^{1/4}, T=σ+log(1/Q), σ>0,
    ||f||_{τ,s}²=Σ_l e^{2τl}(l+1)^{2s}|f_l|²,

where f_l are coefficients of the orthonormal Y_l0. Reflection means coefficient reflection. The Legendre P_l coefficients differ by sqrt(4π/(2l+1)); all ensuing boundedness estimates explicitly use the orthonormal basis. Controls are real coefficients of specified complex entire fields. No finite-angular approximation is made.

## 2. Complete radial estimates with explicit constants

Write D_l=(2l−1)!!, D_0=1 and

    K_x=sqrt(1+x²) exp(x²/2), x>0.

For every l≥0,

    D_l x^(−l−1) ≤ |H_l(x)| ≤ K_x D_l x^(−l−1),
    |j_l(x)| ≤ x^l/[(2l+1)D_l].                         (2.1)

Here is a direct all-mode proof. The finite Hankel polynomial follows by induction from H0=−ie^{ix}/x, H1=−e^{ix}(1+i/x)/x and the three-term recurrence. For v=xH_l and w=|v|² its radial equation gives

    w'''+4[1−l(l+1)/x²]w'+4l(l+1)w/x³=0.

The polynomial w is even in x^(-1), with constant coefficient 1. Writing w=Σ_{m=0}^l c_m x^(−2m) and substituting yields

    c_0=1,
    c_{m+1}=(2m+1)(l−m)(l+m+1)c_m/[2(m+1)].

All c_m are nonnegative and c_l=D_l²; this proves the lower Hankel bound. For the upper bound set t_l=x^(l+1)|H_l|/D_l. The recurrence gives t_{l+1}≤t_l+x²t_{l−1}/[(2l−1)(2l+1)]. Starting from t0=1,t1=sqrt(1+x²), take successive maxima and use the product bound by exp of the sum, with Σ_{l≥1}1/[(2l−1)(2l+1)]=1/2. Rodrigues' integral

    j_l(x)=x^l/[2^(l+1)l!] ∫_{−1}^1 e^{ixt}(1−t²)^l dt

gives the stated j bound by taking absolute values and evaluating the elementary beta integral. These proofs do not import an unexamined external theorem.

Consequently the real and imaginary diagonal parts e_r,e_i of E obey

    R:=sup_l Q^(−l)|Re E_l| ≤ Q K_b,
    I:=sup_l Q^(−l)|Im E_l| ≤ Q K_b.                  (2.2)

The exact imaginary identity is

    Im E_l=−φ_l(b)/|H_l(a)|².                        (2.3)

Using |y_l|≤|H_l| in (2.1), without subtracting close decimals, gives the sharper tail bound

    Q^(−l)|Im E_l|
       ≤ η_l:=[a b^(2l)+(K_b/b)a^(2l+2)]/[(2l+1)D_l²]
       →0 superfactorially.                         (2.4)

Indeed the ratio of each factorial majorant at l+1 to that at l tends to zero. Thus e_i:X→Y is a compact diagonal operator: truncate after N and the operator norm of the remainder is at most sup_{l>N}η_l→0. The real part e_r is only bounded on this exact-width scale; (2.2) controls every mode.

Multiplication M=P3 has at most four entries per row and column, degree displacement at most 3, and orthonormal matrix entries of modulus at most one, since |P3|≤1 on the sphere. At polynomial order 1/4, the conjugated weight ratio is at most e^{3τ}4^{1/4}. The elementary row/column Schur estimate therefore gives

    ||M||_{A_τ^{1/4}→A_τ^{1/4}}≤μ_τ:=4^(5/4)e^{3τ}. (2.5)

This explicit bound covers the finite-to-tail and backward couplings as well as forward modes.

## 3. The exact phase operator for changing the source

Fix real u and let v vary, with z0=e^{iχ}, z3=e^{iχ}(u+iv). The normal factors after removing e^{iχ} are

    c_a=γ(1+(u+iv)P3), c_b=α+β(u+iv)P3.

For an actual incident derivative δg and REAL velocities h_a,h_b, exterior uniqueness gives the complete two-wall equation

    −E(c_a h_a)+c_b h_b+e^(−iχ)M_sph δg=0,
    M_sph δg=δg|_b−E δg|_a.                         (3.1)

Only the first term carries the true inner normal source. Eliminate the outer REAL velocity by taking Im(c_b^# times the equation), without dividing by either normal. The inner operator divided by γ is exactly

    A_v=αe_i+v(αe_rM−βMe_r)
        +u(αe_iM+βMe_i)+(u²+v²)βMe_iM.             (3.2)

The order of M and e_r/e_i matters. Every intermediate index of Me_iM is included. At v=0,

    A_0=(α+βuM)e_i(I+uM),
    A_v=A_0+v B+v² C,
    B=αe_rM−βMe_r, C=βMe_iM.                       (3.3)

A0:X→Y is compact by (2.4). Equations (2.2)–(2.5) give concrete, finite constants

    Γ1=QK_b(|α|μ_σ+|β|μ_T),
    Γ2=|β|QK_b μ_σ μ_T,
    ||B||≤Γ1, ||C||≤Γ2.                            (3.4)

These are deliberately coarse analytic constants. No numerical diagonalization or parameter scan is used.

## 4. Quantitative inverse loss, including finite centering and a third control

Let X0 be any closed finite-codimensional subspace of X selected by bounded real centering constraints. Choose a bounded projection P:X→X0 with I−P finite rank. Let Y0=P_{≥1}Y (one may remove any further fixed finite set of output coordinates). For arbitrary finitely many bounded target columns G_j(v) in Y0 form

    T_v:X0×R^m→Y0,
    T_v(h,d)=P_{≥1}A_v h−Σ_j d_j G_j(v).             (4.1)

Use the product norm ||h||_X+|d|. If T_v is a bounded isomorphism, then

    ||T_v^(-1)|| ≥ 1/(Γ1|v|+Γ2v²), v≠0.            (4.2)

At v=0, T0 is not onto. In particular no fixed finite augmentation and finite centering can retain the C095 real inverse at a common-phase seed.

Proof: let e_N=e^(−σN)(N+1)^(−1/4)Y_N0, an orthonormal sequence in X. It converges weakly to zero. Finite-rank bounded I−P implies ||Pe_N−e_N||→0; normalize h_N=Pe_N/||Pe_N||. Then ||h_N||=1 and h_N tends weakly to zero. Compactness gives ||A0 h_N||→0. Set ALL control coordinates to zero in (4.1). If the inverse exists,

    1≤||T_v^(-1)|| (||A0 h_N||+|v|Γ1+v²Γ2).

Take N→∞ to obtain (4.2). At zero the entire map in (4.1) is compact, including its finite-rank control part. A compact map between Banach spaces cannot be onto an infinite-dimensional Banach space: the open mapping theorem would make a ball in Y0 a subset of the image of a bounded ball, hence relatively compact, contradicting the separated normalized harmonic sequence. This is also enough to rule out any bounded right inverse.

For one centering functional ℓ with ℓ(a_tr)=1, P h=h−a_tr ℓ(h) is exactly the finite-rank projection above. Thus the lead's translation centering and an extra bounded G_R column cannot, by themselves, cure THIS independent phase collapse. The conclusion is about (3.2)'s actual spherical auxiliary family; it does not assert that v approaches zero on the lead's nonspherical affine branch. A proof on that branch must identify its true kernel and range rather than assume a single lost direction.

The source's normalization also makes the cost visible. At a seed with variable v,

    ζ−barζ=2iv,
    ζ c_b^#−barζ c_b=2ivα,
    Q_j(v)=e^{iχ}γζ j_jP_j/[αv(j_j(b)−E_jj_j(a))].

For fixed nonzero u the physical control fields have coefficients of size comparable to 1/|v|. Keeping the scalar columns equal to P_j conceals that source cost. Likewise dividing high rows by a denominator proportional to vQ^n rescales the residual norm by 1/|v|; it is not a uniformly equivalent physical residual space as v→0. Rescaling h to vh makes physical displacement h recover a 1/v factor. None of these rescalings supplies bounded actual geometry, bounded source controls or a new endpoint proof.

## 5. An explicit alternative input path and its forced loss

Let

    p03=j0−7i j3P3, p_perp=p−p03,
    g_s=(1−s)q0(λ)+s p03             (0≤s≤1),
    g_s=p03+(s−1)p_perp              (1≤s≤2).        (5.1)

Every g_s is an entire solution, g0=q0 and g2=p with coefficient one. The second line contains the ENTIRE omitted plane tail, not a finite-mode approximation. On the first leg B_a,B_b remain exact zero-control solutions. For an incidence a0j0+a3j3P3 set z0=i a0/H0(a), z3=i a3/H3(a) and Δ=Im(conj(z0)z3). The initial value is v=1/10, independent of χ. The Hankel recurrence gives

    H3(a)/H0(a)=A+iB,
    A=15/a³−6/a>0, B=1−15/a²,
    (z3/z0)|p03=−7i/(A+iB),
    Im(z3/z0)|p03=−7A/(A²+B²)<0.                    (5.2)

The positivity of A follows from a<5/6. Thus Δ is negative at the end of the first leg and crosses zero along it. The same sign argument applies to any continuous resonant-only retuning of the nonzero endpoints, including λ changes and nonzero common phase/amplitude changes. At a crossing where z0,z3 are not both zero, they have a common complex phase: U=e^{iθ}(r0φ0+r3φ3P3), r0,r3 real. If both vanish, the shape response is zero and inverse failure is immediate.

At a nonzero common-phase crossing the imaginary part of the complete shape equation is −e_i(a_real h_a), since the outer normal factor is real after phase removal. This is compact X→Y by (2.4) and finite polynomial multiplication. Finite controls cannot make it onto; if the full complex wall map were onto, its imaginary projection would be onto as well. The argument works when z0=0 too and does not require division by either normal. Equations (3.2)–(4.2) additionally quantify approach in a fixed z0≠0 chart.

Therefore the mechanism “carry the old full inverse along the harmless resonant retuning, then add the plane tail” fails its uniform-inverse gate at an actual exact source state, with fixed good geometry and arbitrarily large fixed analytic widths. The exact first leg ITSELF nevertheless exists through the crossing. It supplies a counterexample to the claim that inverse loss implies no exact continuation. No impossibility of the whole two-leg path, no impossibility of singular continuation, and no obstruction to the original straight q_t are claimed.

## 6. A precise failed complete-plane launch from a mixed common-phase seed

For a stronger direction-specific check, define

    q_s=-i e^{iχ}H0(a)j0
        -i e^{iχ}[u+i(1−s)/10]H3(a)j3P3, 0≤s≤1.

Again the round walls are exact. At s=1 denote the source q_cp; its total field has common phase e^{iχ}. Now prescribe the full second input leg

    g_r=(1−r)q_cp+r p, 0≤r≤1.                       (6.1)

There is no C1 family of smooth real two-wall deformations from those round walls satisfying exact matching along this leg with nonzero initial plane speed, even allowing any derivatives of finitely many regular spherical control modes. The claim is local to this specified launch and uses genuine complete fields.

Suppose otherwise. Smooth exterior shape differentiation, obtained by differentiating the fixed-domain variational inverse as in the C095 appendix, gives (3.1). At common phase θ, put a_real=e^{−iθ}∂rU(a), b_real=e^{−iθ}∂rU(b); these are real polynomials. If velocities or finite control modes are nonaxisymmetric, average the complete equation under axial rotations. The sphere propagator and both normal polynomials commute with this average, and the plane p is invariant. Thus a hypothetical full three-dimensional solution would give an axisymmetric smooth real solution.

For every sufficiently high l the finite regular corrections have no coefficient. The phase-normalized source mismatch equals e^{−iθ}f_l, where

    f_l=(2l+1)i^l[j_l(b)−E_lj_l(a)]
       =(2l+1)i^(l+1) φ_l(b)/H_l(a).                (6.2)

Nonresonance for l≥7 and (2.3) allow cancellation of the scalar φ_l(b), not division by a normal. The imaginary equation forces

    (a_real h_a)_l
       =−(2l+1) Im[e^{−iθ}i^(l+1)conj(H_l(a))].    (6.3)

Let c=cosθ,s=sinθ. For l=0 mod 4 the imaginary expression is cj_l−sy_l; for l=1 mod 4 it is sj_l+cy_l. For l=2,3 mod 4 the respective negatives occur. At least one of |s|,|c| is ≥1/sqrt2. Along the associated infinite parity, the y_l term has that nonzero coefficient. The radial series proved in C095 gives

    −y_l(a)=D_l a^(−l−1)(1+O(l^(-1))),
    j_l(a)=a^l/[(2l+1)D_l](1+O(l^(-1))).

For completeness these asymptotics follow by factoring the leading term from the convergent radial series; on any fixed compact away from zero the successive irregular-series ratio is ≤C/l, and the regular remainder has the same O(1/l) bound. Hence for sufficiently large l in that parity, the absolute value of (6.3) is at least a positive constant times (2l+1)D_l a^(−l−1). It diverges faster than any exponential. But a smooth a_real h_a has rapidly decreasing orthonormal harmonic coefficients, and its P_l coefficients differ only by a square-root polynomial factor. Contradiction.

A nonzero complex plane speed β is handled by replacing θ by θ−argβ and multiplying by |β|. Finite λ derivatives and the ACTUAL Q1,Q2 do not change sufficiently high degrees. No control containing the entire plane itself is allowed in this assertion. No zero of a_real or b_real is divided out; in this example the outer normal can have real zeros and the full smooth-divisibility requirement remains intact.

This is the mixed-resonant version of the established C088 constant-phase/factorial obstruction, explicitly derived here for this chosen path. It must not be rebranded as a general new uniqueness theorem. A flat/nondifferentiable launch, changing geometry before common phase, or activating nonresonant modes earlier is not excluded. The original C095 seed has v=1/10 and is NOT a common-phase state, so (6.3) does not apply there.

## 7. Source re-centering and homogeneous rescaling do not reset the budget

In the exact local coefficient space X_L with ψ_l=(2l+1)!!j_lP_l,

    p=Σ_{l≥0} i^l ψ_l/(2l−1)!!.

All q0(λ) have support {0,3}; the prescribed Q1,Q2 have support {1,2}. Thus for every λ,λ′ and every real c,

    ||(1−t)q0(λ)+tp+c·Q(λ)−q0(λ′)||_L
       ≥ t S_L,
    S_L=Σ_{l≥4} L^l/(2l−1)!! ≥ L^4/105>0.         (7.1)

The sum converges since its successive ratio is L/(2l+1). Moving λ changes no term in this tail. If the chosen old source neighborhood has radius ρ0<S_L, it cannot cover t=1 by these seed charts. This is an exact source-distance statement, NOT a lower bound for the actual deformed-wall residual, and it cannot disprove continuation through new source-specific charts.

There is also an exact homogeneous reparameterization for t<1:

    ε=1−t, s=t/(1−t), q_t=ε(q0+s p).

At fixed geometry, linearity of the full physical exterior problem gives

    Z(Φ,q_t+cQ)=ε Z(Φ,q0+s p+(c/ε)Q).              (7.2)

The corresponding outgoing fields scale by ε; the controls remain REAL because ε is real positive. Equation (7.2) is an exact auxiliary equivalence. However ||q0+s p−q0(λ′)||_L≥s S_L→∞. The local input radius is not preserved. Moreover physical source controls equal ε times the rescaled controls; one must prove their limit vanishes, not assume it. Complex amplitude scaling with unchanged Q_j cannot in general be absorbed into real coefficients; no such claim is used.

Changing Q changes the analytic target width T=σ+log(1/Q). The C095 normalization D_n(Q)=(Q/Qbar)^(n+1)D_n(u) correctly compares these spaces only on a compact positive modulus interval. Comparing Q^n and Qbar^n directly in one unnormalized exponential norm is invalid. Changing an arbitrary exact basepoint also changes its true normals, projected map, complex denominators and physical outgoing transfer; no seed certificate automatically transfers.

## 8. Controlled and unproved exits; first open arrow

For the resonant first legs the actual geometry, separation, ball topology, support size, outgoing source location and finite input bounds are controlled exactly. They have no geometric degeneration and arbitrary fixed analytic widths. Nevertheless the real phase inverse loses its full range at a common-phase state; (4.2) is a quantitative failure of a concrete transport mechanism even after finite centering/control augmentation.

For the original affine branch, none of the following has been proved here beyond the old local neighborhood: positive limiting analytic width, uniform actual projected inverse after the lead's centering, true cokernel dimension, bounded full real wall costs, complex denominator avoidance, modulus bounds, or a t=1 zero-control endpoint. The old torus return is a different multicomponent physical realization.

The single first open arrow for AUTHOR A's assigned route is: obtain a controlled full real inverse on the actual deformed affine solution set beyond the original seed neighborhood, after any justified centering, with physical source/geometry and analytic-width costs that can reach t=1. The countertests identify assumptions that such a proof cannot omit; they do not prove that arrow or its negation on the actual branch.

## 9. Reproduction and evidence boundary

Read REUSE_MAP.md for the full old dependency reconstruction and explicit local losses. EXACT_CHECKS.ps1 and its saved stdout check the finite Laurent, sign and parity algebra by integers/rationals. The Hankel recursion checks at l=0,...,4 are support checks only; the all-l proof is above. The failed Python invocation is separately preserved. No floating scattering, optimization, parameter scans, large interval sweeps, old A code, descendant, verifier, Lean, Goal, Git, service or account actions occurred.

No public search result is an imported theorem in this derivation. Generic literature retrieval returned no directly applicable result. Public full papers were not downloaded or used. No new mathematical acceptance or formalization is claimed.
