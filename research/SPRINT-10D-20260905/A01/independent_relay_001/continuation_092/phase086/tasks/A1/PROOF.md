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

Starting with any actual fixed admissible nonempty D, compute no truncated field: f is its complete physical far field. Define W,V_e and the exact constants C_1,C_2 from §§4–5. Equations (2.1), (3.1)–(3.3), and three elementary integrations by parts reproduce the entire sign calculation. The first optional script SYMBOLIC_CHECK.py could not run because SymPy is absent; its actual failure log is preserved. The replacement SYMBOLIC_CHECK_STDLIB.py uses only the already installed interpreter's standard-library rational arithmetic and passed 28 exact algebra checks. Its actual log is SYMBOLIC_CHECK_STDLIB.log. These checks concern algebra, not scattering certification; no package or runtime was installed.

C090's complete statement/proof and actual return were read at their exact forward scopes; no old verdict is a premise. The C067/C068 complete relevant phase-symbol/contour/rotation arguments were read for deduplication. C091's complete req1 §§1–9 and its global author attacks were read; neither its small-gradient theorem nor the old stress moments supply the forward-endpoint elimination (5.4). No literature-priority claim is made.

The native searches and source readback are saved separately. The public Colton–Coyle–Monk survey is source context for standard Green/optical methods; the precise optical coefficient and all new signs are proved directly here, so no unexpanded source theorem is a carrying premise. There is no verifier, formalization, numerical scattering, finite-mode equality, installation or external model session in A1.

**First remaining open arrow:** derive an actual signed instability or P exclusion for arbitrary non-diagonal geometry outside this explicit longitudinal-translate subclass while retaining the original plane and full residual-generated own-exterior fields. This proof offers no reduction to that subclass.
