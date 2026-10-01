# Complete standalone A1 V2 proof

This proves STATEMENT_V2.md. V1 STATEMENT.md and PROOF.md are preserved unchanged. No independent verification is claimed by A1. The original complete inverse-obstacle alternative remains UNRESOLVED. All normals point from material to fluid and all far fields have the exp(ikr)/(4πr) normalization.

## 1. Exact retained forward facts

For each fixed original-admissible obstacle D, its complete own exterior has a unique unit-plane sound-soft field U=p+s, with all wall traces zero and s outgoing. The far field f is C∞ in observation direction, with the differentiated outgoing expansion. Smooth finite real normal-graph families have C² physical fields and far fields on their current charts, and every wall/component and connected exterior is preserved for sufficiently small graph parameters.

The carrying direct foundation is the staged exact C090 statement and complete proof §§1–5,7–8. Its proof constructs tubular ambient diffeomorphisms, a complete outgoing spherical DtN operator, the Fredholm exterior inverse with no interior-frequency exclusion, uniform local regularity, and smooth finite-parameter inverse differentiation. It also supplies the reciprocal kernel for arbitrary smooth complete outgoing Dirichlet trace b:

    F_D b(θ)=∫Γ b(x)K_D(θ,x)dS_x,
    K_D(θ,x)=∂ν U_D^(-θ)(x).                                (1.1)

The pairing in (1.1) is bilinear. Its exact first current-normal shape trace is -h q, with q=∂νU. The C090 general second trace retains normal/tangential transport and acceleration; no sign is inferred merely from its existence.

The normalized full boundary representation is

    f(θ)=∫Γ[s ∂ν exp(-ikθ·x)-exp(-ikθ·x)∂νs]dS.           (1.2)

Its smooth compact wall data make f smooth. The complete outgoing uniqueness fact can be read directly from the spherical harmonic expansion outside a sphere containing all components: every outgoing Hankel mode has a nonzero far-field coefficient, so zero far field forces all sphere coefficients to zero, followed by unique continuation in the connected exterior. No finite set of modes is substituted.

No previous verifier verdict, old projected-shell inverse theorem, or arbitrary-input scattering-operator conclusion is a premise here.

## 2. Exact physical translation and correlation for two seeds

Let f_j be the COMPLETE actual far fields of the two fixed seeds D_j, j=1,2. For every a∈R³, the field

    U_(2,a)(x)=exp(ik d·a)U_2(x-a),  x∈G_(D_2+a),

is evaluated only where x-a∈G_(D_2). Its incident part is exactly p(x), not a changed amplitude. It vanishes on the complete translated wall and has outgoing scattered part. Complete exterior uniqueness identifies it with the true physical field. Substituting |rθ-a|=r-θ·a+O(r^-1) into its complete outgoing asymptotics gives

    f_(2,a)(θ)=exp(ik(d-θ)·a)f_2(θ).                        (2.1)

Put

    N_j=∫S²|f_j|²,      g(θ)=f_1(θ)conjugate(f_2(θ)),
    B=(N_1+N_2)/2.

The exact complete residual objective, without approximation, is

    E(a)=B-Re∫S²g(θ)exp(-ik(d-θ)·a)dθ.                     (2.2)

The complex density g is NOT replaced by its real part or absolute value inside the integral. It is fixed by the two actual responses to the same original unit plane. Smoothness of g permits every finite parameter derivative under the complete angular integral.

For a=t d and a real unit e⊥d, the exact first and second derivatives are

    E_d(t d)=Re[ik∫S²(1-θ·d)g(θ)exp(-ikt(1-θ·d))dθ],
    E_ee(t d)=Re[k²∫S²(θ·e)²g(θ)exp(-ikt(1-θ·d))dθ].      (2.3)

They are real geometric derivatives, not independent complex controls.

## 3. Nonzero seed scattering and the precise forward optical identity

For any nonempty admissible D, f cannot vanish identically: otherwise the outgoing s vanishes by §1, contradicting s|Γ=-p with |p|=1. Thus N>0 for each seed.

We also need the forward optical identity to prove that the additional seed condition is nonempty; it does not prove that condition for arbitrary different seeds. In (1.2), take θ=d and use s=-p, ∂νconjugate(p)=-ik(d·ν)conjugate(p). Since ∫Γd·ν=0 by the divergence theorem on the whole material,

    f(d)=∫Γ conjugate(s)∂νs.                                (3.1)

Green's first identity for s in B_r\closure(D) has a real volume integral. Its fluid inner normal is -ν, giving

    Im∫Γconjugate(s)∂νs=Im∫|x|=r conjugate(s)∂r s.

The differentiated complete outgoing expansion gives the limit k||f||²/(16π²). Hence

    Im f(d)=k||f||²/(16π²)>0.                               (3.2)

This proof is componentwise valid on every retained wall and uses only the actual one-plane field. In particular f_D(d)≠0. For two different seeds, both imaginary parts are positive, but that alone does NOT imply Re[f_1(d)conjugate(f_2(d))]>0: the real parts may have opposite signs. We retain condition (F) explicitly.

## 4. Complex latitude averages and endpoint derivatives

Choose an orthonormal frame (e_1,e_2,d), write η_φ=cosφ e_1+sinφ e_2, and for 0<u<2 set

    θ(u,φ)=(1-u)d+sqrt(u(2-u))η_φ,
    W(u)=∫_0^(2π)g(θ(u,φ))dφ,
    M_e(u)=∫_0^(2π)(η_φ·e)²g(θ(u,φ))dφ,
    V_e(u)=u(2-u)M_e(u).

The spherical measure is du dφ. These functions are COMPLEX. Their real and imaginary parts are smooth on [0,2], uniformly in unit e⊥d. To justify the endpoints, use transverse coordinates y=rη near a pole. Taylor expand the smooth real and imaginary parts of g(y,±sqrt(1-|y|²)). Odd transverse monomials average to zero, including with the even weight (η·e)²; an even monomial produces a power of r². Taylor expansion through arbitrary finite order with differentiated remainder therefore yields smooth functions of r²=u(2-u), and hence of u near 0 or 2. No rotational symmetry of either seed is required. Uniformity follows by writing e=αe_1+βe_2 and expressing M_e as a quadratic combination of three fixed smooth weighted averages for α²+β²=1.

Define

    W_0=W(0)=2πf_1(d)conjugate(f_2(d)),
    W_2=W(2)=2πf_1(-d)conjugate(f_2(-d)).

Since ∫_0^(2π)(η_φ·e)²dφ=π,

    M_e(0)=W_0/2,       M_e(2)=W_2/2,
    V_e(0)=V_e(2)=0,
    V_e'(0)=W_0,        V_e'(2)=-W_2.                       (4.1)

The positive coefficient used below is

    b_0=Re W_0=2πc_0>0.                                   (4.2)

There is no positivity assumption on the complex backward coefficient W_2 and no nonzero assumption on it.

## 5. Exact complex integration identities and explicit remainders

Put K=kt, z=exp(-2iK), A(u)=uW(u). Equations (2.2)–(2.3) become

    E(t d)=B-Re∫_0²W(u)exp(-iKu)du,
    E_d(t d)=Re[ik∫_0²A(u)exp(-iKu)du],
    E_ee(t d)=Re[k²∫_0²V_e(u)exp(-iKu)du].                 (5.1)

Since an antiderivative of exp(-iKu) is (i/K)exp(-iKu), two integrations by parts give EXACTLY

    E_d(t d)=-(2/t)Re(W_2 z)+r_1(t),
    r_1(t)=(1/(k t²))Re{i[A'(2)z-A'(0)
                            -∫_0²A''(u)exp(-iKu)du]}.

Thus

    |r_1(t)|≤C_1/t²,
    C_1=(|A'(2)|+|A'(0)|+∫_0²|A''(u)|du)/k.               (5.2)

Unlike the real-density V1, the lower endpoint A'(0)=W_0 is complex and its contribution cannot simply be dropped. It is included in both the formula and bound.

Three integrations by parts, using (4.1), give

    E_ee(t d)=-(1/t²)Re(W_2 z+W_0)+r_2(t,e),
    r_2(t,e)=(1/(k t³))Re{-i[V_e''(2)z-V_e''(0)
                              -∫_0²V_e'''(u)exp(-iKu)du]}.

Therefore

    |r_2(t,e)|≤C_2/t³,
    C_2=(sup_(|e|=1,e⊥d)
              [|V_e''(2)|+|V_e''(0)|+∫_0²|V_e'''(u)|du])/k<∞.   (5.3)

The lower endpoint V_e''(0) is also retained. Smoothness and the quadratic dependence on e make this bound uniform over every unit transverse direction. All constants are actual finite complete far-field derivative norms, not numerical certificates.

Eliminating Re(W_2z) without division yields

    E_ee(t d)=E_d(t d)/(2t)-b_0/t²-r_1(t)/(2t)+r_2(t,e).

With C=C_1/2+C_2 this proves for EVERY t>0

    |E_ee(t d)-E_d(t d)/(2t)+b_0/t²|≤C/t³.                 (5.4)

Choose T>2C/b_0. At E_d(t d)=0 and t≥T,

    E_ee(t d)≤-b_0/(2t²)=-πc_0/t²<0                       (5.5)

uniformly in e. No backward phase or radiation term was discarded; its contribution was eliminated by the actual axial derivative equation.

## 6. Exact nonzero residual and legal separation for large finite t

The complex correlation in (5.1) has a simple uniform bound from one integration by parts:

    |∫_0²W(u)exp(-iktu)du|≤C_3/t,
    C_3=(|W_2|+|W_0|+∫_0²|W'(u)|du)/k.

Increase T so that T>4C_3/(N_1+N_2). For every t≥T,

    E(t d)≥(N_1+N_2)/2-C_3/t
           ≥(N_1+N_2)/4>0.                               (6.1)

This proves R≠0 using the exact complete physical fields, not an inverse uniqueness theorem for different seeds. It handles even a hypothetical equal-data seed pair at t=0.

Let M_1=max_(x∈closure D_1)x·d and m_2=min_(x∈closure D_2)x·d. Increase T further beyond max{1,M_1-m_2+1}. Then every x∈closure D_1 and y∈closure(D_2+t d) satisfy (y-x)·d≥m_2+t-M_1>0. Thus the compact materials have positive distance and are distinct. Each own obstacle retains boundedness, smoothness, all components and connected exterior by translation. No common fixed support bound is claimed as t→∞; each selected finite t is an original-admissible comparison pair.

## 7. Residual-generated adjoints and TRUE whole-wall stationarity

Fix one finite t≥T, now denoting the two actual comparison obstacles by D_1 and D_2+t d. Their actual R has just been proved nonzero. On each own exterior define

    Z_j(x)=∫S² U_j^(-θ)(x)conjugate(R(θ))dθ.

The complete reciprocal solutions have uniformly smooth wall traces, so this is the true total response to I_R(x)=∫exp(-ikθ·x)conjugate(R(θ))dθ: it solves Helmholtz, is zero on ALL own walls, and its difference from I_R is outgoing. No independent adjoint or extra measured incidence is chosen. Its own normal trace is

    ζ_j(x)=∫S²K_j(θ,x)conjugate(R(θ))dθ.

The exact real first shape derivative from (1.1), with outgoing Euler trace -h_j q_j, is

    DE[h_1,h_2]
      =-∫Γ1 h_1Re(q_1ζ_1)+∫Γ2 h_2Re(q_2ζ_2).              (7.1)

Consequently the whole-wall condition in the statement is equivalent to vanishing of DE on every real smooth paired complete-wall direction. No q or ζ is divided by, and all possible zeros are included.

At such a TRUE stationary pair, translate only the second obstacle by s d. Its first normal speed is d·ν_2; tangential velocity gives only a first-order reparametrization. Therefore (7.1) implies E_d(t d)=0. Equation (5.5) now gives negative second derivative under every transverse translation of the second obstacle.

## 8. Full Hessian transfer with acceleration retained

For any real unit e⊥d, the complete translated wall Γ_2+s e can be expressed for sufficiently small s as a smooth current-normal graph g_s over Γ_2. The tubular projection is a diffeomorphism at s=0; local inversion and compactness supply a common interval on the complete wall, preserving every component. It satisfies

    g_0=0,       g'_0=h_e=e·ν_2,

and generally g''_0=a_e is not zero. Smooth physical dependence from §1 and the ordinary chain rule give

    d²/ds² E(D_1,D_2+t d+s e)|_(s=0)
      =D²E_graph[(0,h_e),(0,h_e)]+DE_graph[(0,a_e)].         (8.1)

Only at the true complete stationarity (7.1) does the last term vanish. Hence

    D²E_graph[(0,e·ν_2),(0,e·ν_2)]
       =E_ee(t d)≤-πc_0/t²<0.                             (8.2)

This is the FULL objective Hessian. The positive ||T_1h_1-T_2h_2||² contribution and the complete residual second response are already in the exact derivative of (2.2); no field, DtN interaction, radiation term or cross term has been omitted. At stationarity it is legitimate to compare the translation path to the normal affine chart. It would be incorrect to make this comparison before eliminating the acceleration derivative.

Fix h_e and take the current-normal affine graph g=sh_e. Its complete physical Taylor expansion is

    E_graph(0,sh_e)=E_graph(0,0)+(s²/2)D²E_graph[(0,h_e),(0,h_e)]+o(s²).

For all sufficiently small nonzero real s of either sign the actual objective strictly decreases. The entire graph has an ambient diffeomorphism realization; reducing |s| preserves every own connected exterior and initial positive separation. This proves the stated physical S exclusion and local descent, without any cumulative iteration.

A translation-local minimum of E(a) at a=t d would have E_d=0 and nonnegative translation Hessian. Equation (5.5) forbids it even when whole-wall stationarity is not assumed. This finite-dimensional observation is not reversed to assert full-wall stationarity.

## 9. Noncongruent physical seeds satisfying the forward-overlap condition

Fix ANY nonempty original-admissible D, not necessarily symmetric, convex or connected. In a fixed smooth tubular chart, let D_ε be the complete constant normal graph x↦x+εν(x), for sufficiently small positive ε, realized by the C090 compactly supported ambient diffeomorphism. Thus D_ε remains original-admissible with the same component topology and connected exterior.

Its volume derivative is

    d/dε |D_ε| at ε=0 =∫Γ1 dS>0.

This follows by differentiating the ambient change-of-variables determinant and using the divergence theorem; its velocity is ν on Γ. Hence |D_ε|>|D| for every sufficiently small positive ε. In particular D_ε is not congruent to D under any Euclidean isometry, since volume is invariant under those maps.

We must justify POINTWISE forward far-field continuity, not infer it from L² convergence. Choose a fixed outer sphere Σ enclosing all sufficiently small D_ε. The C090 pulled-back inverse makes the scattered field trace b_ε=s_ε|Σ continuous in H^(1/2)(Σ). The exact fixed outgoing sphere DtN map T is bounded H^(1/2)→H^(-1/2), and ∂r s_ε=T b_ε. At any fixed observation direction θ, exterior representation on Σ gives the continuous scalar functional

    f_(D_ε)(θ)=∫Σ[b_ε ∂r exp(-ikθ·x)-exp(-ikθ·x)T b_ε].   (9.1)

The pairings are well-defined Sobolev dualities with smooth fixed plane traces. Therefore f_(D_ε)(d)→f_D(d) as ε→0. No unbounded point evaluation on L²(S²) is used.

By (3.2), f_D(d)≠0, so

    Re[f_D(d)conjugate(f_(D_ε)(d))]→|f_D(d)|²>0.

Condition (F) holds for all sufficiently small positive ε. The final comparison pair (D,D_ε+t d), with fixed such ε and t≥its own T, is far separated and has different-volume seeds. Thus the asserted class contains explicit noncongruent geometric pairs and is not defined by the existence of stationarity. This construction proves nonemptiness of the class, not existence of a stationary member.

## 10. Hostile checks, source scope and exact remaining boundary

1. Setting the two seeds equal reduces g to real |f|², c_0 to |f(d)|², and V2 to preserved V1. The additional lower endpoint remainders correctly vanish after real-part extraction in that special case.
2. A vanishing backward product W_2 causes no division or loss; (5.4) remains valid.
3. The acute-forward condition is NOT silently deduced for arbitrary seeds from Im f_j(d)>0. If c_0≤0, this proof supplies no negative sign. It does not say the physical conclusion is false there.
4. At identical seeds and a=0, the exact formula gives E_vv(0)=k²∫((d-θ)·v)²|f|²>0 for every nonzero v. Thus the distant-pair result is compatible with the diagonal minimum and is not a global correlation-concavity claim.
5. Translating BOTH comparison obstacles together multiplies the complete R by one unit angular phase and leaves E unchanged. Our signed directions translate ONLY the second obstacle.
6. Vanishing of one or three translation derivatives is not full-wall stationarity. Its full strength is used separately in (8.1), and no finite-dimensional critical point is declared a physical full-wall one.
7. No q or ζ is divided by. All old/current material and wall components are retained; every field evaluation stays in its own exterior. Only the exact far fields enter cross-obstacle expressions.
8. The symbolic checks concern finite algebra identities only, not physical scattering. The original unavailable-SymPy script/log are preserved; the executed replacement uses only exact standard-library rational arithmetic. No package was installed. The V2 complex remainder algebra is checked separately in SYMBOLIC_CHECK_V2_STDLIB.py and its actual log.
9. Native theorem searches and public source attempts are archived. Standard translation, Green and shape facts are reused with complete local proofs; no inaccessible public theorem, old verdict or reviewer agreement is a premise. Local download attempts of the background Colton–Coyle–Monk survey failed and are recorded. No worldwide novelty assertion is made.

The precise new physical content is (5.4) with actual complex g=f_1conjugate(f_2), then (8.2) on its explicit nonempty acute-overlap class. It is not a P theorem or a proof of original uniqueness. It gives no whole-wall stationary example, no all-direction spatial-separation theorem, no uniform support/threshold over shapes, no connecting deformation from general geometry, and no legal distinct zero-residual endpoint.

**First remaining open arrow:** derive physically signed instability or P exclusion for arbitrary actual non-diagonal geometry outside this acute-forward-overlap large-longitudinal-separation class while retaining the same original unit plane and complete residual-generated fields.
