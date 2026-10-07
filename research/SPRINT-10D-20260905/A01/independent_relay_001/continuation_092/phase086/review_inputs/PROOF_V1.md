# Complete A1 author proof of the scoped longitudinal-translate theorem

This proves exactly STATEMENT.md, not the original full inverse-obstacle alternative. No A1 verifier invocation is authorized or made. All normals below point from material to fluid, all far fields use exp(ikr)/(4πr), and the complex inner product is linear in its first argument.

## 1. Exact retained forward foundation

For each fixed original-admissible D and coefficient-one p=exp(ikx·d), the sound-soft exterior problem has one physical total field U=p+s, with s outgoing and U=0 on every component of Γ=∂D. The full far field f is smooth in observation direction and has the usual differentiated outgoing expansion. The field and far field depend C² on any finite smooth real normal-graph parameters about a fixed smooth obstacle, preserving the complete connected exterior and all its wall components.

These facts are used at the exact scopes reconstructed in the staged C090 complete proof §§1–3: compactly supported tubular ambient diffeomorphisms, the complete spherical outgoing operator, its positive imaginary multipliers, Fredholm uniqueness, the pulled-back uniformly invertible form and smooth finite-parameter inverse differentiation. The same proof §4 gives, for a purely outgoing solution w with whole Dirichlet trace b,

    F_D b(θ)=∫Γ b(x)K_D(θ,x)dS_x,
    K_D(θ,x)=∂ν U_D^(-θ)(x).                                (1.1)

The kernel pairing is bilinear. Section 5 supplies the current-normal first Euler trace -h q and the complete second Euler trace 2hΛ(hq)+Hh²q. Its general moving-path version retains tangential and acceleration terms. We do not infer a Hessian sign from that forward theorem, and do not use its critical-norm remainder for the present sign argument.

For completeness, zero far field forces an outgoing solution to vanish: on a sphere enclosing all components, separation into all spherical harmonics identifies the far-field coefficient of each outgoing radial Hankel mode with a nonzero multiple of its sphere trace coefficient. If every far-field coefficient is zero, every such mode vanishes; unique continuation in the connected exterior propagates the zero field. This is the complete Rellich/uniqueness fact, not a truncation. Smoothness of f follows alternatively directly from the full boundary representation

    f(θ)=∫Γ [s ∂ν exp(-ikθ·x)-exp(-ikθ·x)∂νs]dS.          (1.2)

Its smooth compact wall data can be differentiated in θ arbitrarily often.

## 2. Exact translation and the physical residual

For any fixed real vector a define on the OWN translated exterior

    U_a(x)=exp(ik d·a)U(x-a).

This is legitimate because x∈G_(D+a) exactly when x-a∈G_D. The incident part is exp(ikd·a)exp(ikd·(x-a))=p(x), with coefficient exactly one. The translated scattered part is outgoing; the entire translated boundary has zero total trace. Complete exterior uniqueness identifies U_a with the physical field for D+a. Its normalized far field is therefore

    f_a(θ)=exp(ik(d-θ)·a) f(θ).                              (2.1)

Indeed |rθ-a|=r-θ·a+O(r^-1), and the direction at rθ-a tends to θ; substituting the differentiated complete outgoing expansion gives (2.1). No field is continued through either obstacle, and no independent incident or boundary loading is used.

Set w(θ)=|f(θ)|² and N=∫S²w. Taking the norm of the EXACT complete residual gives

    E_D(a)=∫S² w(θ)[1-cos(k(d-θ)·a)]dθ.                    (2.2)

This is a complete physical response formula, not an angular model. Smoothness of w justifies differentiation under the integral to every finite order. For any real vector v,

    ∂_v E_D(a)=k∫S² ((d-θ)·v)w sin(k(d-θ)·a),
    ∂_v²E_D(a)=k²∫S² ((d-θ)·v)²w cos(k(d-θ)·a).           (2.3)

The original obstacle is nonempty. If f=0, the outgoing s vanishes by §1, so its required trace -p would vanish on Γ, impossible because |p|=1. Hence N>0. If a≠0 and the residual were zero, then exp(ik(d-θ)·a)=1 wherever f(θ)≠0. Continuity gives a nonempty open spherical patch where f≠0. The real function θ↦k(d-θ)·a would take values in 2πZ on that patch, hence be locally constant; its tangential gradient is -k[a-(a·θ)θ], which cannot vanish on an open patch unless a=0. Thus every a≠0 gives a nonzero full residual. The same boundedness argument shows D+a≠D: a nonempty bounded set cannot be invariant under a nonzero translation, since iteration would be unbounded.

## 3. The needed forward coefficient is strictly nonzero

We prove the precise normalization rather than import an optical theorem with different constants. Put p=exp(ikx·d), so exp(-ikd·x)=conjugate(p). Equation (1.2) at θ=d and s=-p on Γ gives

    f(d)=∫Γ [s ∂ν conjugate(p)-conjugate(p)∂νs]
        =ik∫Γ d·ν + ∫Γ conjugate(s)∂νs
        =∫Γ conjugate(s)∂νs.                                (3.1)

The integral of d·ν is zero by the divergence theorem, applied to the whole bounded material (or componentwise). No boundary component is deleted.

Green's first identity for s in B_r\closure(D), where r encloses all material, has a real volume integral. The normal of that fluid domain is -ν on Γ and the radial normal on its outer sphere. Taking its imaginary part gives

    Im∫Γ conjugate(s)∂νs
      =Im∫|x|=r conjugate(s)∂r s
      → k N/(16π²).                                          (3.2)

The limit follows from s=exp(ikr)f/(4πr)+O(r^-2) and its radial derivative; the error after sphere integration is o(1). Combining (3.1)–(3.2),

    Im f(d)= k N/(16π²)>0.                                   (3.3)

In particular w(d)>0. This uses only the original one-plane field. It does not use an arbitrary-input operator identity to infer anything about another incidence. There is no assumption on f(-d).

## 4. Smooth latitude averages and all endpoint constants

Fix an orthonormal basis (e_1,e_2,d), and let η_φ=cosφ e_1+sinφ e_2. For 0<u<2 set

    θ(u,φ)=(1-u)d+sqrt(u(2-u))η_φ,
    W(u)=∫_0^(2π) w(θ(u,φ))dφ.

The sphere measure is dθ=du dφ in these coordinates. For a unit e⊥d also set

    M_e(u)=∫_0^(2π)(η_φ·e)² w(θ(u,φ))dφ,
    V_e(u)=u(2-u)M_e(u)
          =∫_0^(2π)(θ(u,φ)·e)²w(θ(u,φ))dφ.                 (4.1)

All W,M_e,V_e extend smoothly to [0,2]. Here is a direct endpoint justification. Near either pole, express the smooth spherical function w in the smooth transverse coordinate y=rη, with the axial coordinate ±sqrt(1-|y|²). The angular averages of its transverse Taylor monomials of odd degree vanish. This remains true with the even angular weight (η·e)². An even-degree monomial averages to a constant times r^(2m). Taylor expansion through arbitrarily high finite order, including derivatives of its remainder, therefore gives smooth functions of r². Since r²=u(2-u), and u is a smooth function of r² near either endpoint, the claimed smoothness follows. This proof needs no symmetry of w or D.

Uniformity over e follows more explicitly by writing e=αe_1+βe_2. Then M_e is a quadratic combination of the three fixed smooth averages weighted by cos²φ, 2sinφcosφ and sin²φ. For α²+β²=1 their C^m norms are uniformly bounded for every finite m.

At the poles w is independent of φ, so

    W(0)=2πw(d)=:W_0>0,       W(2)=2πw(-d)=:W_2≥0,
    M_e(0)=πw(d)=W_0/2,       M_e(2)=πw(-d)=W_2/2.

Differentiating V_e=u(2-u)M_e yields exactly

    V_e(0)=V_e(2)=0,
    V_e'(0)=W_0,             V_e'(2)=-W_2.                  (4.2)

These endpoint derivatives, in particular their factor of π rather than 2π before the factor 2 from u(2-u), are essential. They are uniform in every unit transverse e.

## 5. Exact integration-by-parts remainders

Put K=kt and A(u)=uW(u). Along a=t d, (2.2)–(2.3) become

    E_D(t d)=N-∫_0² W(u)cos(Ku)du,
    ∂_d E_D(t d)=k∫_0² A(u)sin(Ku)du,
    ∂_e² E_D(t d)=k²∫_0² V_e(u)cos(Ku)du.                   (5.1)

For t>0, two integrations by parts in the first derivative give the EXACT formula

    ∂_d E_D(t d)=-2W_2 cos(2K)/t+r_1(t),
    r_1(t)=[A'(2)sin(2K)-∫_0² A''(u)sin(Ku)du]/(k t²).

Consequently

    |r_1(t)|≤C_1/t²,
    C_1=(|A'(2)|+∫_0²|A''(u)|du)/k.                       (5.2)

No division by W_2 has occurred, so W_2=0 is covered.

For the transverse derivative, using (4.2), three integrations by parts give

    ∂_e² E_D(t d)=-(W_2 cos(2K)+W_0)/t²+r_2(t,e),
    r_2(t,e)=[-V_e''(2)sin(2K)
                   +∫_0² V_e'''(u)sin(Ku)du]/(k t³).

The absent lower endpoint sine terms are zero because sin(0)=0. Thus

    |r_2(t,e)|≤C_2/t³,
    C_2=(sup_(|e|=1,e⊥d) [|V_e''(2)|+∫_0²|V_e'''(u)|du])/k<∞.   (5.3)

This is a fixed physical far-field norm, finite by §4. It is not a numerically guessed small constant.

Eliminate the complete backward endpoint term algebraically using (5.2):

    ∂_e² E_D(t d)
      = [∂_d E_D(t d)]/(2t)-W_0/t²-r_1(t)/(2t)+r_2(t,e).

Set C_D=C_1/2+C_2. We have proved, for EVERY t>0,

    |∂_e² E_D(t d)-[∂_d E_D(t d)]/(2t)+W_0/t²|≤C_D/t³.    (5.4)

Although the estimate is valid for every t>0, its sign is useful only beyond a fixed threshold. Choose T_D>max{1,2C_D/W_0} and increase it if necessary beyond the width of D in direction d plus 1. The pair then has disjoint closures and a positive distance for t≥T_D. If ∂_d E_D(t d)=0, (5.4) yields

    ∂_e² E_D(t d)≤-W_0/(2t²)=-π|f(d)|²/t²<0.              (5.5)

This proves (A)–(B), uniformly over the transverse unit circle. The theorem supplies no uniform T_D over a changing family of obstacles.

## 6. Exact attachment to the residual-generated stationary system

Let D_1=D and D_2=D+t d for a fixed finite t≥T_D. Put R=f_1-f_2, which is nonzero by §2. For each OWN exterior, define

    I_R(x)=∫S² exp(-ikθ·x)conjugate(R(θ))dθ,
    Z_j(x)=∫S² U_(D_j)^(-θ)(x)conjugate(R(θ))dθ.

This is the actual complete sound-soft total field: its trace vanishes on every own wall; it solves Helmholtz on its own exterior; and Z_j-I_R is outgoing. Smoothness of the reciprocal kernel permits the integral and wall normal differentiation. Thus

    ζ_j(x)=∫S² K_j(θ,x)conjugate(R(θ))dθ.

From (1.1) and the actual first Euler trace -h_jq_j, differentiating E=||R||²/2 gives for every real smooth whole-wall pair

    DE[h_1,h_2]
      =-∫Γ1 h_1 Re(q_1ζ_1)+∫Γ2 h_2 Re(q_2ζ_2).            (6.1)

Every object here is generated by the same exact physical R from (2.1). No free adjoint or complex boundary speed has been introduced. Equation (6.1) also proves the equivalence between the stated whole-wall condition and vanishing of the full first derivative. There is no division at zeros of q_j, ζ_j, or their product.

Assume this TRUE whole-wall stationarity. Translating only D_2 by s d is a legal real finite-parameter variation, whose first normal speed on all Γ_2 is d·ν_2. Tangential components of a geometric velocity only reparametrize the first boundary derivative, so (6.1) implies

    ∂_d E_D(t d)=0.                                       (6.2)

By §5 every transverse rigid translation of only D_2 has negative objective second derivative.

## 7. Why this is the full normal-graph Hessian, not a path-acceleration artifact

Fix e⊥d, |e|=1. In a tubular neighborhood of the complete current Γ_2, the translated surface Γ_2+s e is, for sufficiently small s, a smooth current-normal graph g_s over Γ_2. To see this, project Γ_2+s e along the current normal fibers. At s=0 this projection is the identity, its derivative is invertible, and compactness of the full smooth wall gives an inverse for all sufficiently small s. No wall is discarded. The same tubular argument used by C090 realizes the graph as a compactly supported ambient diffeomorphism and preserves each component and connected exterior.

This graph satisfies

    g_0=0,      g'_0=h_e=e·ν_2,

and has some smooth real second derivative g''_0=a_e. Its precise acceleration is not silently set to zero. If E_graph denotes the complete objective in current-normal coordinates, the ordinary finite-parameter chain rule is

    d²/ds² E(D_1,D_2+s e)|_(s=0)
      =D²E_graph[(0,h_e),(0,h_e)]+DE_graph[(0,a_e)].          (7.1)

At the true full-wall stationary point (6.1), the LAST term is exactly zero. Only now can it be removed. The left side is exactly ∂_e² E_D(t d), including every positive ||T_1h_1-T_2h_2||² term, the actual residual second response, all complete DtN interactions and radiation. It was computed directly by (2.2), not by dropping any part of a Hessian formula. Combining (5.5) and (7.1) gives

    D²E_graph[(0,e·ν_2),(0,e·ν_2)]
       ≤-π|f(d)|²/t²<0.                                   (7.2)

This contradicts complete semistability. It also forces h_e not to be the zero shape direction; otherwise (7.1) would have zero second derivative at stationarity.

The finite smooth direction h_e yields the actual current-normal affine family g=sh_e. C² physical dependence and DE=0 give

    E_graph(0,sh_e)=E_graph(0,0)
         +(s²/2)D²E_graph[(0,h_e),(0,h_e)]+o(s²).

For every sufficiently small nonzero s of either sign it strictly decreases. The normal graph comes from a diffeomorphism, so all admissibility properties persist; reducing |s| preserves the initial positive geometric separation. This is finite local descent, not uniform cumulative control.

Even absent full wall stationarity, a translation-local minimum at a=t d would have ∇_a E_D=0 and a nonnegative translation Hessian by elementary finite-dimensional calculus. Its axial derivative would therefore vanish, contradicting (5.5). Thus no such local minimum exists at any t≥T_D.

## 8. Hostile checks and exact limitations

**Backward zero.** If f(-d)=0, then W_2=0. Neither (5.2) nor the elimination in (5.4) divides by W_2. Equation (5.3) immediately gives negative transverse curvature for all sufficiently large t, whether or not the axial derivative vanishes. This guards against assuming a nonzero backward pattern.

**Diagonal check.** At a=0, the exact (2.3) gives ∂_v²E_D(0)=k²∫((d-θ)·v)²w≥0, and it is positive for every v≠0 because w is positive on an open spherical patch and the real factor cannot vanish throughout it. Thus the diagonal is a strict translation minimum. The large-t sign does not extend to t=0; the inverse-power estimate is deliberately not a global sign theorem.

**Full gradient versus a finite family.** Vanishing of ∂_dE alone is not whole-wall stationarity, and even vanishing of all three translation derivatives is not whole-wall stationarity. The theorem needs only the weaker axial condition to prove a translation curvature sign, but it uses TRUE whole-wall stationarity separately in (7.1) to identify the current-normal Hessian. No finite-dimensional critical point is promoted to a physical full-wall critical point.

**Common translation.** Moving BOTH obstacles by the same vector multiplies R by a unit angular phase, leaving E unchanged. The negative directions here move ONLY the second obstacle. This agrees with the automatic common-translation null directions and gives no false nonzero derivative along that symmetry.

**Components, q zeros, own domains.** The proof depends on the complete f, not on a single wall component or a divided normal trace. Every field in §2 or §6 is used only in its own exterior. Disjointness for the selected large t is a conclusion of our chosen subclass, not an assumption inserted into the original problem. No claim propagates a field through the other material.

**What has not been proved.** There may be no whole-wall stationary pairs anywhere in this translate subclass; no such pair is supplied. The implication proved is that, if one exists at a sufficiently large longitudinal translation, it is unstable in every transverse translation direction. This is a noncircular physical subclass specified from D,t,d before any stationarity test. It does not establish P, refute P, classify arbitrary relative directions, imply every pair can be deformed to this subclass, or resolve original uniqueness. R=0 distinct pairs outside this subclass remain untouched.

## 9. Reproduction and provenance

Starting with any actual fixed admissible nonempty D, compute no truncated field: f is its complete physical far field. Define W,V_e and the exact constants C_1,C_2 from §§4–5. Equations (2.1), (3.1)–(3.3), and three elementary integrations by parts reproduce the entire sign calculation. Existing exact symbolic tooling checks the identities in SYMBOLIC_CHECK.py and its actual log; those checks concern algebra, not scattering certification.

C090's complete statement/proof and actual return were read at their exact forward scopes; no old verdict is a premise. The C067/C068 complete relevant phase-symbol/contour/rotation arguments were read for deduplication. C091's complete req1 §§1–9 and its global author attacks were read; neither its small-gradient theorem nor the old stress moments supply the forward-endpoint elimination (5.4). No literature-priority claim is made.

The native searches and source readback are saved separately. The public Colton–Coyle–Monk survey is source context for standard Green/optical methods; the precise optical coefficient and all new signs are proved directly here, so no unexpanded source theorem is a carrying premise. There is no verifier, formalization, numerical scattering, finite-mode equality, installation or external model session in A1.

**First remaining open arrow:** derive an actual signed instability or P exclusion for arbitrary non-diagonal geometry outside this explicit longitudinal-translate subclass while retaining the original plane and full residual-generated own-exterior fields. This proof offers no reduction to that subclass.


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
