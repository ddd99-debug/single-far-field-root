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


---

# Complete carrying dependency: C090 actual forward foundation

# Complete standalone analytic proof: uniform critical-norm physical remainder

Exact standalone proof prepared for independent review and service verification. No acceptance is asserted by this input. This proof uses the original fixed k,d, coefficient-one plane, complete material boundary and full outgoing response. No old verifier verdict is a premise. The direct outgoing foundation is reproduced below, with the moving-base finite-regularity argument supplied explicitly.

## 1. A finite-regularity safe graph neighborhood

Choose a finite smooth atlas on the compact whole Γ0 and a tubular radius r0>0 such that (x,s)↦x+sν0(x), |s|<r0, is injective with nonsingular derivative. Its image is a neighborhood of every boundary component. Choose χ smooth supported in (-r0,r0), χ=1 near0. Define an ambient extension

 Tg(x+sν0(x))=x+[s+χ(s)g(x)]ν0(x),

and Tg=identity outside the tube. The map Tg-Id is linear in g, and its C^{6,1/2} norm is bounded by a fixed multiple of ||g||C^{6,1/2}. Choose ε so small that ||D(Tg-Id)||∞<1/2. Then Tg is globally bi-Lipschitz: |Tg x-Tg y|≥|x-y|/2; it is a proper local diffeomorphism, hence surjective (its image is both open and closed), and injectivity is already proved. For smooth g it is a smooth ambient diffeomorphism. Put Dg=Tg D0. This proves boundedness, smooth one-sided boundary and connected exterior, and preserves all components/topology. The tube and Tg are inside a fixed ball B_R with positive distance from its outer sphere Σ.

Uniform finite chart derivative bounds, positive metric/Jacobian bounds and curvature bounds follow by differentiating Xg and its inverse, using the fixed C6,1/2 bound. There is also a positive uniform reach. To see this without assuming a generic compactness theorem, choose finitely many smaller graph charts covering Γ0. C2-smallness keeps each moved chart a graph with uniformly bounded second derivatives and slope, so its normal coordinate map is uniformly nonsingular for |s| below a common positive number and injective on a still smaller chart by the quantitative inverse estimate. Pairs outside these smaller chart neighborhoods have a positive minimum original distance by compactness; C0-smallness keeps that distance positive. Two normal feet of a point at distance smaller than half this separation must therefore belong to one common chart, where local uniqueness applies. This gives a common tubular radius/reach. The support and every required fluid channel topology are preserved by Tg; no uniform estimate is asserted on arbitrary degenerating geometries.

All Hilbert trace norms below use the fixed atlas/spectral-equivalent H1/2 norm on Γ0 and its ordinary counterpart on Γg. The pullback P_g b=b∘Xg is uniformly bounded with uniformly bounded inverse. In each two-dimensional chart the fractional seminorm is the integral of |b(x)-b(y)|²/|x-y|³. Changing variables multiplies the measures by bounded positive Jacobians and the distance by uniformly comparable factors. Partition functions add only L2 terms, bounded by the same charts. This proves uniform equivalence, rather than an unsupported rough-shape construction. The analogous H1 lifts in the fixed fluid domain are obtained in flattened charts by Fourier extension exp(-t sqrt(1+|ξ|²)) followed by a cutoff and a finite partition. Plancherel bounds the H1 norm by the H1/2 boundary norm. The lift is supported near the inner boundary and zero near Σ. Pulling it forward gives a uniform lift on each moved domain.

## 2. Complete fixed-sphere outgoing inverse

Let Ω0=B_R\closure(D0) and V={v∈H1(Ω0):v|Γ0=0}. This domain is connected: any exterior path can have excursions outside B_R replaced by paths in the obstacle-free spherical collar. On Σ the exact exterior outgoing operator T has multipliers

 T_l=k h_l'(kR)/h_l(kR),
 h_l(z)=e^{iz} sum_(j=0)^l i^{j-l-1}(l+j)!/[2^j j!(l-j)! z^{j+1}].

The formula follows by substitution into the radial Helmholtz equation and its outgoing leading coefficient. Its real/imaginary parts j_l,y_l have Wronskian j_l y_l'-j_l' y_l=1/z², proved at l=0 and preserved by the radial recurrence; hence h_l(kR)≠0 and Im T_l=1/[kR²|h_l(kR)|²]>0. To check all high modes, write

 h_l(z)=-i(2l-1)!! z^{-l-1}e^{iz} B_l(z),
 B_l(z)=sum_(a=0)^l (-iz)^a/a! product_(b=0)^(a-1) 2(l-b)/(2l-b).

For fixed complex |z|≤M, each product is in[0,1], its difference from1 is at most a(a-1)/(2l) for a≤l, and the missing terms a>l are bounded by a²/l. Summing a²M^a/a! gives B_l=e^{-iz}+O_M(l^-1). Cauchy's formula on a slightly larger disk gives the same bound for its first derivative. Thus T_l=-(l+1)/R+O(l^-1). The finite low modes are already nonsingular. Consequently T:H1/2(Σ)→H-1/2(Σ) is bounded and T-T_0 is compact, where T_0 has multipliers -(l+1)/R.

The reference form a_ref(v,v)=∫Ω0|∇v|²+sum_(lm)(l+1)/R |v_lm|² on Σ is coercive on V for its H1 norm. Otherwise normalized v_n would have gradients and outer traces tending0; compact H1→L2 in a bounded smooth domain gives a constant limit with zero outer trace, hence0, a contradiction. The compact embedding is proved by a finite flatten/reflection extension to a box and the Fourier high-frequency bound M^-2||v||H1². Therefore

 A0(v,φ)=∫Ω0(∇v·∇conjφ-k²v conjφ)-<Tγv,γφ>

is a compact perturbation of a coercive isomorphism V→V*, hence Fredholm index0. For a homogeneous solution, the imaginary part gives sum Im T_l |v_lm|²=0. All sphere trace coefficients vanish, and its outgoing extension vanishes outside. Unique continuation in the connected true exterior then gives v=0. One elementary justification is analyticity of constant-coefficient Helmholtz solutions: e^{kt}v(x) is harmonic in an extra real variable. Fredholm index0 now gives a bounded inverse A0^-1. This argument uses every spherical mode and no interior-resonance exclusion. The total plane-plus-scattered field solves A0 U=F_p, where

 F_p(φ)=<∂r p-Tp,γφ> on Σ.

This is the nonhomogeneous actual incident condition. Replacing F_p by0 would change the physical problem. Arbitrary inner Dirichlet data are solved by subtracting the collar lift and applying A0^-1, with zero incident forcing for a purely outgoing solution.

## 3. Uniform outgoing inverse, DtN and finite-order wall regularity

Pull Ωg back by Tg. Put Jg=det DTg and Ag=Jg DTg^-1 DTg^-T. The pulled form is

 a_g(v,φ)=∫Ω0[Ag∇v·∇conjφ-k²Jg v conjφ]-<Tγv,γφ>.

Since Tg is identity near Σ, both T and F_p are UNCHANGED. For ||g||C1 small, ||Ag-I||∞+||Jg-1||∞≤C0||g||C1, hence ||a_g-A0||L(V,V*)≤C1||g||C1. Reduce ε so that ||A0^-1|| C1 ε<1/2. The actual inverse satisfies

 ||a_g^-1||≤2||A0^-1||,
 a_g^-1-a_f^-1=a_g^-1(a_f-a_g)a_f^-1.

This proves uniform invertibility and operator-norm continuity at every basepoint in the chosen neighborhood. It does not assume compactness of a C∞ family or an inverse for shape control. The total U_g has a uniformly bounded pulled H1 norm. The same is true for the reciprocal testing total fields with incident exp(-ikθ·x), uniformly θ∈S², because their complete outer data F_θ are uniformly bounded. These are forward testing solutions only, not extra measured incidences.

For b∈H1/2(Γg), the uniform collar lift and the same inverse give the complete outgoing solution w with ||w∘Tg||H1≤C||b||H1/2. To define its weak physical material-outward normal trace, pair with a lift Lψ supported away from Σ. Green's identity gives

 <Λ_g b,ψ>=-∫Ωg[∇w·∇conj(Lψ)-k²w conj(Lψ)].

The minus sign is because the fluid-domain inner normal is -νg. Thus ||Λ_g||H1/2→H-1/2 is uniformly bounded. This is the full outgoing map, including all wall components and all interactions. At smooth b it is the classical normal derivative.

Here is the finite-order regularity needed for the smooth multipliers. On a fixed collar of Γ0 flatten its fixed smooth boundary, and write the pulled equation in divergence form with coefficients Ag,Jg. Their W^{3,∞} bounds and uniform ellipticity are controlled by the C^{6,1/2} safety ball (indeed fewer derivatives suffice); no derivatives above that fixed order enter. The trace of the pulled total field is homogeneous. Local tangential difference quotients, tested against the negative difference quotient of a cutoff solution, yield the H2 estimate bounded by H1 norm plus L2 forcing. Coefficient commutators use only first derivatives; Cauchy–Schwarz and a small multiple of the leading elliptic energy absorb the highest terms. The equation then solves for the second normal derivative since its normal-normal coefficient is uniformly positive. This gives all second derivatives. Repeat after tangential differentiation: the H3 estimate uses coefficients through order2 and forcing through H1, and H4 uses coefficients through order3 and forcing through H2. Mixed derivatives with two or more normal differentiations are recovered successively by differentiating the equation; the positive normal-normal coefficient again solves for the highest normal derivative. Nested cutoffs in the finite fixed charts keep all constants uniform. The forcing k²Jg u is successively in L2,H1,H2 by the already obtained lower estimates, since Jg has the required bounded derivatives. Interior collar patches use the same difference quotient argument without a boundary. Therefore

 ||U_g∘Tg||H4(collar) + sup_θ ||U_g^(-θ)∘Tg||H4(collar)≤C.

No regularity estimate at the artificial outer sphere is needed for this collar conclusion; its full inverse has already supplied the H1 control. Trace/embedding on fixed three-dimensional half-charts gives H4→C^{2,β}, any fixed0<β<1/2, after bounded reflection extension. The physical normal derivative pulled to Γ0 is a coefficient with bounded C1 norm multiplying the pulled gradient. Hence

 ||q_g||C1(Γg)+sup_θ||K_g(θ,.)||C1(Γg)≤C,

where q_g=∂νg U_g and K_g=∂νg U_g^(-θ). Their C1 norms, surface derivatives and geometry factors are uniformly comparable in the fixed atlas. These finite-order estimates are the required addition to the old fixed-geometry smoothness statement.

The same variational construction gives twice differentiable dependence along every finite smooth parameter family g+t h+s l. Coefficients depend twice differentiably in L∞, their uniformly invertible form has differentiated inverse -A^-1 A' A^-1 and its iterated product rule, and forcing on Σ stays fixed. Applying the local estimates to difference equations justifies the needed classical boundary derivatives for each smooth direction. Far-field differentiation is legitimate because Tg is identity near Σ and the outgoing sphere extension is a fixed bounded smoothing map from the sphere trace to the far field. No uniform bound in ||h||C6 is being substituted for the claimed critical bound.


### 3a. Weighted conormal continuity and the finite-order estimate in detail

Let W_g b0 denote the pulled outgoing solution with fixed pulled inner trace b0. With a fixed collar lift L, it is Lb0-a_g^-1[a_g(Lb0,.)]. The form and inverse differences above prove ||W_g-W_f||H1/2→H1≤C||g-f||C1. Define C_g by <C_g b0,ψ0>=-a_g(W_g b0,Lψ0). This does not depend on the lift, since differences of lifts lie in V. For smooth data the exact identity is C_g=Jsurf P_g Λ_g P_g^-1, where P_g is scalar composition pullback and Jsurf the area density. Thus C_g is uniformly bounded and Lipschitz in C1 as an H1/2→H-1/2 operator. The unweighted pulled normal operator is Jsurf^-1 C_g; the W1,infinity multiplier bound proved in §6 makes it Lipschitz in C2 and uniformly bounded. This spells out the density convention for distributions.

For clarity, the H4 estimate does not use an unbounded number of chart derivatives. For -div(A∇z)-k²Jz=f with homogeneous flat-face trace, test with -δ_(−t,a)(ζ²δ_(t,a)z) in each tangential direction. Discrete integration by parts leaves the positive elliptic integral of ζ²|∇δ_t z|². Coefficient commutators are bounded by ||DA||∞||∇z||2||ζ∇δ_t z||2; cutoff and forcing terms are controlled by (||z||H1+||f||2) times the same highest quantity plus lower squares. Cauchy's inequality absorbs half that quantity. Let t→0 and solve the expanded PDE for ∂33z using A33≥c>0. This proves H2. Tangential differentiation once gives a zero-trace function whose commutator source is in L2 using z∈H2, A∈W2,infinity and f∈H1; the H2 estimate and one normal differentiation of the PDE give H3. Tangential differentiation twice and the same H2 estimate give order4 derivatives with at least two tangential indices using A∈W3,infinity and f∈H2. Differentiate the normal-solving equation once tangentially and once normally to obtain order4 derivatives with exactly one tangential index. Finally differentiate it twice normally for the pure fourth normal derivative; every other highest derivative on its right has just been controlled. Nested cutoffs absorb fixed collar gaps. This proves ||z||H4(smaller collar)≤C(||z||H1+||f||H2(larger collar)) with uniform finite constants. For the homogeneous equation f=0.

The difference Z_g-Z_f of pulled total fields satisfies that equation with source div((A_g-A_f)∇Z_f)+k²(J_g-J_f)Z_f (up to the chosen overall equation sign). Uniform H4 on a slightly larger collar bounds the source H2 norm by C||g-f||C4. The H1 inverse difference was already controlled. The same H4 estimate therefore proves local Lipschitz continuity of q and K in C1 under C4 graph changes, uniformly in θ. Finite θ derivatives obey the same bounds by differentiating only the fixed smooth incident forcing on Σ. These are forward operator bounds; no controllability inverse appears.

The spectral H1/2 norm convention is also uniform: pullback is a uniformly bounded isomorphism at L2 (with Jsurf) and H1 (with induced inverse metric). In a Laplace eigenbasis with μ=1+λ, the quadratic K-functional for the pair (L2,H1) is sum t²μ/(1+t²μ)|u_λ|². Its interpolation integral at exponent1/2 is (π/2)sum μ^{1/2}|u_λ|². Endpoint operator bounds apply to each decomposition and hence to this integral, proving uniform spectral H1/2 equivalence as well as the chart version.

## 4. Exact physical reciprocal kernel

For any smooth complete inner Dirichlet datum b, let w be its actual outgoing solution and f_w its normalized far field. With P_θ=e^{-ikθ·x}, full exterior Green representation gives

 f_w(θ)=∫Γg[b ∂νP_θ-P_θ ∂νw].

Let U_g^(-θ)=P_θ+s_θ be the actual sound-soft testing total field. The bilinear Green identity for the two OUTGOING fields w,s_θ has zero sphere-at-infinity Wronskian and s_θ=-P_θ on every wall, so ∫Γg[b ∂νs_θ+P_θ ∂νw]=0. Addition yields

 F_g b(θ)=∫Γg b K_g(θ,.) dS.

The kernel is not conjugated. The usual complex norm duality remains valid by conjugating the second argument when converting this bilinear pairing to a sesquilinear one. No actual unit-plane density is replaced by a free loading. All components participate in the forward testing solve.

## 5. Complete moving-base second trace

Fix smooth g,h. On Γg put e=ν0∘Xg^-1, η=h∘Xg^-1, a=e·νg, b=e-aνg, w=aη, τ=bη. The affine material graph X_(g+th) has V=ηe=wνg+τ and acceleration d²X/dt²=0. Write v,z for first and second EULER derivatives of the actual total field. Their incident derivatives are zero, so both are outgoing and solve the homogeneous Helmholtz equation on the actual current exterior. Differentiating the zero trace once gives v=-wq. Twice gives

 z=-2 V·∇v-D²U[V,V].

For a nonaffine material path an additional term -q A·νg would appear; here A=0, not an omitted Euler acceleration. Let H=divΓνg and II(ξ,ζ)=ξ·D_ζνg. On a zero wall, U_nunu=-Hq, D²U(τ,ν)=τ·∇Γq, and D²U(τ,τ)=qII(τ,τ), obtained by differentiating U along wall curves. Also ∇Γv=-∇Γ(wq), ∂νv=Λ_g(-wq). Substitution cancels the two terms with τ·∇q exactly and yields

 z=2w Λ_g(wq)+q[H w²+2τ·∇Γw-II(τ,τ)].

Equivalently, with c=Ha²+2b·∇Γa-II(b,b),

 z=2aη Λ_g(qaη)+q[cη²+2aη b·∇Γη].

This is an Euler derivative boundary condition on the WHOLE current wall, not a normal-only formula copied to a different graph chart. q may vanish; none of these identities divides by it.


The material normal and speed transformations provide an independent transport check. For a general material path with V=wν+τ and acceleration A, differentiating orthogonality of ν to wall tangents gives νdot=-∇Γw+(DΓν)τ. It follows that wdot=A·ν-τ·∇Γw+II(τ,τ), and Jdot/J=Hw+divΓτ. Further qdot=Λ(-wq)-Hwq+τ·∇Γq. Differentiating v_t(X_t)=-w_t q_t using these identities gives the same second trace, including the acceleration term. For the affine original-base graph A=0 but νdot and wdot generally do not vanish.

## 6. Critical dual estimate with every area factor

Each component of Γg is a closed surface. Apply section4 and integrate the final transport term exactly:

 ∫Γg 2Kqa η b·∇Γη = -∫Γg divΓ(Kqa b) η².

There is no edge or artificial cap. On pullback to Γ0, if Jsurf is the area Jacobian and b0=(DXg)^-1 b is the pulled tangent vector, this identity is exactly

 ∫Γ0 [((Kqa)∘Xg) Jsurf] b0·∇0(h²)
   =-∫Γ0 div0[Jsurf ((Kqa)∘Xg) b0] h².

Thus Jsurf is INSIDE the divergence, not discarded. Define W=Kq c-divΓ(Kqa b). We obtain the full far-field formula

 D²S(g)[h,h](θ)=2 <Λ_g(qaη),Kaη>_bilinear +∫Γg W η².

For any C1 multiplier m on a two-dimensional compact surface with these uniformly controlled charts,

 ||m f||H1/2≤C_M||m||C1||f||H1/2.

Indeed split |m(x)f(x)-m(y)f(y)| by adding m(x)f(y). The difference of m is at most Lip(m)|x-y|, and the resulting kernel |x-y|^-1 is locally integrable in surface dimension2; the remaining term is the H1/2 seminorm of f. Finite charts and separated pieces add uniformly bounded L2 terms. This proves the multiplier estimate with a uniform C_M.

Let L bound all ||Λ_g||, P bound inverse pullback H1/2, and let Q and K bound q_g and K_g in C1. Geometry bounds make a,b,c and W uniformly controlled (W needs only first derivatives of K,q,a,b and bounded curvature). For each θ, duality therefore bounds the first term by

 2 L C_M² ||qa||C1 ||Ka||C1 ||η||H1/2²,

and the lower term by ||W||∞||η||L2². All these constants are uniform in g and θ. Taking the L2(S²) norm gives a finite constant

 C=√(4π) P² sup_(g,θ)[2L C_M²||qa||C1||Ka||C1+||W||∞]

with ||D²S(g)[h,h]||2≤C||h||H1/2(Γ0)². The supremum is finite by the proved uniform bounds, not compactness of a smooth graph family. Frequencies and unused higher derivatives of h never enter C. Real polarization and rescaling give the bilinear extension to H1/2×H1/2; this is only an extension of the response form, not a rough obstacle assertion.

## 7. Integrating the actual Hessian and physical limitations

For smooth g,h with segment inside the safety neighborhood, the actual response curve is C2. The Banach-valued fundamental theorem of calculus gives

 S(g+h)-S(g)-DS(g)h=∫_0^1(1-t)D²S(g+t h)[h,h]dt.

Section6 bounds this by C||h||H1/2²/2, uniformly for all segment basepoints. At g=0 the formula reduces to 2<Λ(qh),Kh>+∫KHq h², consistent with the old fixed-base derivative. It also allows the previous linearly growing high-frequency Hessians: ||χcos(ns1)||H1/2² is order n, so no contradiction or weaker-norm improvement is claimed.

Apply the theorem separately to two initial physical obstacles. Subtraction gives the stated sum of remainder bounds and each derivative uses its OWN q and complete outgoing F. For arbitrary crossing or hidden parts, neither field is evaluated inside the other obstacle. At current-normal charts the derivative is F1(-h1q1)-F2(-h2q2); original-base coordinates retain their respective a factors. If the initial closed obstacles have Hausdorff distance δ>0, each ambient displacement smaller than δ/4 preserves a positive Hausdorff distance between the two compact sets by the triangle inequality. This is an optional local distinctness restriction, not an original-class reduction.

The theorem says nothing about solving J h=-R. It supplies a finite forward quadratic upper bound, without a numerically useful value, an actual right inverse, affordable C6,1/2 controls, uniform cumulative margin, or a zero-residual endpoint. An objective Hessian is ||DS h||²+Re<R,D²S[h,h]>; the norm estimate or growth of D²S does not give its sign. No stationary-Hessian claim is reproved. The original full uniqueness/counterpair alternative remains unresolved.


## 8. Complete hostile identity checks

### 8.1 Translation of the actual obstacle and its exact unit-plane field

For a constant c∈R³ let D_t=D+tc. The exact solution is

    U_t(x)=exp(ikt c·d)U(x−tc).

Its incident part is exactly p(x), not a rescaled physical incidence. Thus

    w=(ik c·d−c·∇)U,
    z=(ik c·d−c·∇)²U,
    f_t(θ)=exp(ikt c·(d−θ))f(θ).

Let v=c·ν, τ=c−vν. Then ∇_Γv=(D_Γν)τ, so τ·∇v=II(τ,τ), and

    Λ(vq)=−ik(c·d)q−Hvq+τ·∇q.

Substituting into the complete general second-trace formula in section5, with A=0, yields

    z|Γ=−2ik(c·d)vq−Hv²q+2vτ·∇q+qII(τ,τ),

which is exactly the trace of (ik c·d−c·∇)²U by the wall Hessian decomposition in section5. The outgoing uniqueness then gives the exact second far-field derivative −k²[c·(d−θ)]²f. This checks the H and II signs with an actual physical scattering family.

### 8.2 A fixed surface under tangential reparametrization

Let X_t be a diffeomorphic reparametrization of one unchanged Γ, with V=τ tangential. Then v=0 and differentiating ν·V=0 along surface curves gives A·ν=−II(τ,τ). Formula the complete general second-trace formula in section5 gives z=0, as required by an unchanged physical obstacle. Omitting the acceleration would instead produce the generally false nonzero trace −qII(τ,τ). Conversely, the straight map x+tτ(x) has A=0 and genuinely leaves the surface at second order, so its second trace −qII(τ,τ) is correct.

### 8.3 Pure normal affine base and sphere sign check

At g=0, V=hν₀, τ=0 and A=0. Formula the complete general second-trace formula in section5 is exactly 2hΛ(hq)+Hh²q. On an outward sphere H=2/r, matching U_{νν}=−2q/r. This is the inherited C089 formula with its original orientation.

### 8.4 q zeros and disconnected boundaries

Every proof line involves multiplication by q or tangential derivatives of q, never division. At a zero of q, the nonlocal term 2vΛ(vq) need not vanish; it is retained. Thus replacing the Hessian by a local factor q times a scalar would be an additional false simplification. All integration by parts is componentwise on closed surfaces and every Λ is the complete exterior operator, so no disconnected-component feedback is omitted.

### 8.5 The area-weight hostile test

Already on a periodic one-dimensional parameter circle, an identity without the density term fails: let J(t)=2+sin t, A(t)=1, β=∂t and h(t)=1+cos t. Then

    ∫₀^{2π} J A β(h²)dt=−∫₀^{2π}J' h²dt=−2π,

while the incorrect expression −∫J div(Aβ)h²dt is zero. This is an auxiliary exact chart-density test, not a physical obstacle counterexample. It isolates precisely the missing ∇J contribution that the exact pullback identity in section6 retains. The higher-dimensional surface identity follows from the same product rule and divergence theorem.

### 8.6 High-frequency controls and false endpoint claims

The inherited wall-frequency family h_n=χ cos(ns₁) has ||h_n||_{H^{1/2}}² of order n, consistent with an order-n Hessian. It does not contradict the uniform Hessian bound in section6. The inherited exclusion for H^s-squared remainder bounds at s<1/2 therefore remains intact. This proof does not assert a sharper-than-critical bound, an H^{1/2} geometry class, a residual-energy negative direction, or an actual right inverse.


## 9. Exact source and dependency scope

All bearing analytical mechanisms are proved in sections1–7. The complete fixed-domain outgoing argument was read in the supplied C089 SUBMITTED_PROOF_REQ1.md Appendix F and reproduced here. The exact actual second Euler and reciprocal identities in its A1/A3 modules were read in full; current transport, uniformity and critical bounds are supplied here rather than inferred from an old verdict. The old stationary-Hessian results of phase061/062 and their errata were located/read narrowly for scope and are NOT proof premises. C089 later uniform-bound and finite-family notes remain author research and are NOT silently accepted dependencies.

Primary context: Martin Costabel and Frederique Le Louer, Shape derivatives of boundary integral operators in electromagnetic scattering, Part I; paper_id=CLL2012-PartI, arXiv:1105.2474v2, https://arxiv.org/abs/1105.2474v2. Definitions2.1/2.3, Theorem4.5 and Corollary4.6 with their relevant complete proofs were read in the locally downloaded/extracted text. Their pseudo-homogeneous class denotes order of the surface operator, not simply the homogeneity degree of a kernel. Their shape differentiability is in a smooth Frechet deformation topology and retains the surface Jacobian. It is method provenance, not a supplied finite-C6 critical-norm theorem.

Gang Bao, Haoran Ma, Jun Lai and Jingzhi Li, Shape Taylor expansion for wave scattering problems; paper_id=BMLL2025-preprint-v2, arXiv:2501.03719v2, https://arxiv.org/abs/2501.03719v2. Definitions of flow/material derivatives, complete Theorem3.3 Dirichlet recurrence proof and scalar Section5.1 were read. The flow convention is not silently identified with an affine original-base graph; section5 above derives the appropriate acceleration/transport directly. The final published DOI10.1137/25M1723645 full text was not obtained, and identity of versions is not assumed.

Kress–Paivarinta, DOI10.1137/S0036139997332257: bibliographic/abstract context only; full-text access attempt failed. No theorem from that unavailable full text is imported and no priority judgment is made. Native theorem-search returns are preserved; irrelevant hits are not premises.

The fixed-base duality is a standard consequence of known forward/shape tools. The moving-base theorem is a careful finite-regularity synthesis with all transport and density factors, not a claim of new original inverse-scattering rigidity or worldwide novelty. No numerical solve, finite angular truncation, approximation certificate, formal axiom, reviewer agreement or prior verdict is a mathematical premise.

## 10. Final scoped conclusion

Sections1–3 establish an actual admissible C6,1/2-safe smooth graph neighborhood with uniform complete physical forward bounds. Sections4–6 derive and estimate the complete current-coordinate Hessian with every transport/area term. Section7 integrates it and proves the exact stated two-sided forward remainder and local distinctness preservation. This completes the standalone statement; the first original open arrow remains real residual-direction reachability with sufficient cost and safe high-regularity control. Original full-class uniqueness/exact-counterpair problem remains UNRESOLVED; formalization NOT_FORMALIZED.
