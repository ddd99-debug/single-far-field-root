# Complete author derivation and failed return to the paired physical target

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES. Requested gpt-6-astra/ultra; effective backend UNKNOWN. No verifier, formalization, numerical scattering or additional model session was run by A2.

## 1. Exact physical objects and derivative conventions

Use precisely STATEMENT.md. The complex Hilbert inner product is linear first. Every outgoing DtN Λj uses the normal from material into its own fluid. Fj maps a complete own Dirichlet trace b to the normalized outgoing far field. The exact bilinear reciprocal kernel is

    Fj b(ω)=∫Γj b(x)Kj(ω,x)dSx,
    Kj(ω,x)=∂νj Uj^(-ω)(x),
    ζj(x)=∫S² Kj(ω,x)conjugate(R(ω))dω.

In particular Kj(-d,x)=qj(x). This is a mathematical testing solution, not an extra measured incident wave. Each testing field lives only on its own exterior.

At a fixed base in current normal affine coordinates, a real smooth graph h has first Euler field w with trace -hq and second Euler field v with trace 2hΛ(hq)+Hh²q. Indeed differentiate U_t(x+t hν)=0 twice, obtaining v=-2h∂νw-h²∂ννU, and use ∂ννU=-Hq on a zero wall. Both derivatives are outgoing since p is fixed. C090's complete forward proof supplies actual smooth parameter dependence and admissible ambient diffeomorphisms; no field passes through the other obstacle.

Consequently, with Tj h=Fj(-h qj), the complete Hessian is

    H(h,l)=||T1h-T2l||²
      +Re∫Γ1 ζ1[2hΛ1(hq1)+H1h²q1]
      -Re∫Γ2 ζ2[2lΛ2(lq2)+H2l²q2].                    (1)

Whole-wall stationarity is exactly Re(qjζj)=0. Only then may the curvature terms be removed. Set

    Qj(h)=||Tj h||²+2σj Re∫Γj hζjΛj(hqj),
    C(h,l)=Re<T1h,T2l>.

Thus H=Q1+Q2-2C. Nonnegative full H implies Qj≥0 and C(h,l)²≤Q1(h)Q2(l). Zero diagonal entails zero correlation: this follows from the discriminant of the real polynomial Q1(h)s²-2Cst+Q2(l)t², without division. For any real nonnegative quadratic form Q with polarization B,

    |B(f,g)|²≤Q(f)Q(g).                                (2)

This remains valid if either diagonal is zero by the same real polynomial argument. Formula (2), not deletion of the squared response, is the extra step used below.

## 2. Complete outgoing kernels and normalization

Suppress the wall index temporarily. Outgoing-outgoing bilinear Green identity gives Λ transpose-symmetric. The outgoing Wronskian at infinity cancels in this bilinear identity. In contrast the sesquilinear Green flux is

    Im∫Γ conjugate(b)Λb = c||Fb||², c=k/(16π²).          (3)

All infinity flux is retained. Thus, as forms, Λ_I=(Λ-Λ†)/(2i)=cF†F. Transpose symmetry makes Λ† the entrywise conjugate of Λ; Λ_I therefore has a real symmetric smooth kernel L_I. Define

    G(x,y)=∫S² K(ω,x)conjugate(K(ω,y))dω.

Then G is real symmetric and L_I=cG. This realness is a physical reciprocity identity, not an assumption that individual K are real. In particular

    L_I(x,x)=c||K(·,x)||²>0 whenever q(x)≠0.            (4)

The strict inequality follows from K(-d,x)=q(x), continuity in angle, and q(x)≠0.

For clarity the needed singular structure of the complete L_R=Re Λ is local, but it retains all interactions in its remainder. The outgoing fundamental solution is Φ+=exp(ikr)/(4πr), with (Δ+k²)Φ+=-δ. Its surface single layer S+ has principal symbol 1/(2|ξ|), obtained by tangential Fourier transform of the leading 1/(4πr) kernel; the double-layer boundary K+ has order -1 on a smooth surface. Exterior representation and the trace relation give S+Λ=-I/2+K+. A local elliptic parametrix P for S+ has principal symbol 2|ξ| and PS+=I+smooth. Recursively inverting nonzero homogeneous symbols proves Λ has principal symbol -|ξ|; the parametrix does not require a global single-layer inverse or nonresonance. Incoming/outgoing fundamental-solution differences sin(kr)/r are smooth, so subtracting the two trace equations and applying P makes Λ-conjugate(Λ) smoothing. Bilinear symmetry was already supplied by Green. The leading off-diagonal real kernel in surface geodesic coordinates is therefore

    L_R(x,y)=1/(2π distΓ(x,y)³)
        +O(distΓ(x,y)^-2(1+|log distΓ(x,y)|)).          (5)

The constant and sign can also be obtained by normal differentiation of the half-space Poisson kernel t/[2π(|z|²+t²)^(3/2)]. For the stated remainder, an order-zero symbol localized to dyadic frequency 2^n has kernel bounded by C_N 2^(2n)(1+2^n|z|)^-N; summing gives the displayed bound, with the harmless logarithm allowing exceptional homogeneous terms. Other components and remote cutoffs contribute smooth kernels. These are the complete kernel facts reconstructed in C067, not new physical rigidity claims.

Primary check: E. L. Lakshtanov, *Spectral properties of the Dirichlet-to-Neumann operator for exterior Helmholtz problem and its applications to scattering theory*, paper_id=Lakshtanov2009-DtN, arXiv:0810.3268v3, Theorem 1 proof, equation (6). Its applicable statement is: for a smooth outgoing Helmholtz exterior field with Dirichlet trace b and far field u∞ in the exp(ikr)/r convention, Im∫conjugate(b)∂νu=k||u∞||². The paper's smooth exterior, positive k, outward-body convention and proof via Green's identity were read from the downloaded/extracted primary text. Our f=4πu∞ gives (3). No impedance inverse theorem or spectral estimate from that paper is imported. The explicit Green proof above fixes the normal and normalization independently.

## 3. Full real kernel of Q in physical phase variables

On a patch with q≠0 write q=r exp(iθ), ζ=iβ conjugate(q), and let f=rh be the normalized real control. This is a bijection on smooth controls supported in a smaller patch, not a division at any zero. Put b*=1/(2c)=8π²/k and a=1-σβ/b*.

Expanding and symmetrizing the residual part of Q gives

    σ∫∫ f(x)f(y)(β(y)-β(x))sin(θ(y)-θ(x))L_R(x,y)
    -σ∫∫ f(x)f(y)(β(x)+β(y))cos(θ(y)-θ(x))L_I(x,y).

The exact positive squared response is ∫∫f(x)f(y)cos(θ(y)-θ(x))G(x,y), because G is real. Combining ALL terms yields

    Q(h)=∫∫ f(x)f(y)M(x,y)dSx dSy,
    M(x,y)= (a(x)+a(y))/2 cos(Δθ)G(x,y)
               +b*(a(x)-a(y))sin(Δθ)L_R(x,y),          (6)
    Δθ=θ(y)-θ(x).

The second kernel is locally integrable. There is no missing distribution supported on its diagonal. One way to check this is to put q=u+iv and write the real residual operator as

    σ[M_v[M_β,L_R]M_u-M_u[M_β,L_R]M_v].

It is a double commutator and has order -1. Its off-diagonal numerator vanishes to second order. An additional kernel supported on the diagonal would define a differential operator; a differential operator of negative order is zero. The radiation and squared far-field contributions are smooth. Equation (6) is therefore the full form, not a principal-symbol replacement.

As an independent H4 check, Im⟨MβΛu,u⟩ equals the form of [Mβ,Λ_R]/(2i)+(MβΛ_I+Λ_I Mβ)/2. Multiplication by i in ζ=iβ conjugate(q) changes its real part to minus the imaginary part, giving the minus sign in H4. The constant-β test yields Q=(1-2σcβ)||F(hq)||², consistent with (6). A constant-β patch with nonzero β is not being asserted physically realizable.

## 4. Old critical-phase point concentration, adapted with both signs

Here we spell out the exact old input rather than importing a C068 verdict. The local symbol of the real residual operator is

    σ r² dβ(τ)dθ(τ)/|ξ|, τ perpendicular to ξ.          (7)

Indeed the symbol of [Mβ,L_R], with Fourier phase exp(i(x-y)·ξ), is -i dβ·ξhat. Commuting once more with u and v gives [u dβ·(I-ξhat⊗ξhat)dv-v dβ·(I-ξhat⊗ξhat)du]/|ξ|. Since u dv-v du=r²dθ, this is (7). Real cos(nψ) packets localize any strictly negative symbol; the complete far-field norm and the smooth radiation kernel decrease faster than every n power, while the order -1 residual term has its nonzero n^-1 leading term. Thus Q≥0 for all real supported controls implies

    σ dβ(e)dθ(e)≥0 for every tangent vector e.          (8)

This is C067's local monotone phase-lock test with the actual opposite σ signs; it is preparation only.

At a phase critical point x0, apply (8) on x=te for both signs of t. Its leading term is σt dβ_0(e) Hessθ_0(e,e). Hence dβ_0=0 or Hessθ_0=0: if the linear factor were nonzero, the quadratic polynomial must vanish on an open set and thus everywhere.

Choose an orthonormal chart centered at x0, χ∈C_c∞(R²;R), χ≥0 and ∫χ=1, and fδ=δ^-2χ(x/δ), hδ=fδ/r. Every δ>0 is a finite real smooth control. If dβ_0=0, both |dβ| and |dθ| are O(δ) on its support. If Hessθ_0=0 instead, |dθ|=O(δ²) and |dβ|=O(1). In either case the real residual numerator is bounded by Cδ²|x-y|². From (5), its integral is O(δ²) times an O(δ^-1) integral, hence O(δ); the order-zero remainder tends to zero as well. The smooth terms in (6) converge to the diagonal value. Therefore

    limδ→0 Q(hδ)=a(x0)G(x0,x0).                         (9)

In particular Q≥0 gives a(x0)≥0. This weak conclusion and its proof are the adapted C068 CP1/CP2 test, not the claimed increment.

## 5. New equality-case attack: positivity forces a whole row to vanish

Assume for contradiction that all real smooth controls in some neighborhood of x0 have Q≥0, dθ(x0)=0, q(x0)≠0, and a(x0)=0. Sections 4 and (9) give Q(hδ)→0. For any fixed real smooth g supported away from x0 but inside the same neighborhood, apply (2) to the normalized directions hδ=fδ/r and g/r. The right side tends to zero. The off-diagonal kernel is smooth on their separated supports, so (6) gives

    ∫ M(x0,y)g(y)dSy=0.

Arbitrary such real g imply M(x0,y)=0 for every nearby y≠x0. Using a(x0)=0 and G=2b*L_I, this becomes

    a(y)[cos(θ(y)-θ0)L_I(x0,y)
                -sin(θ(y)-θ0)L_R(x0,y)]=0.             (10)

The set a≠0 is dense on the patch. Otherwise a=0 on an open subpatch, so β=σb* is a nonzero constant there. Then the actual Helmholtz field Z-iσb*conjugate(U) has zero value and normal trace on that wall patch. A local zero-Cauchy extension has no boundary distribution; elliptic regularity and unique continuation imply Z=iσb*conjugate(U) on the connected own exterior. But I_R is a smooth-density Herglotz field, hence I_R=O(1/r), and its scattered part is outgoing O(1/r), so Z=O(1/r). The right side has a coefficient-one plane of nonzero modulus plus O(1/r), a contradiction. This proof uses actual own-domain physics; no constant ratio was extended without Cauchy matching.

Continuity away from x0 and density now remove a(y) from (10). On a sufficiently small punctured patch L_R is positive by (5), while cos(θ-θ0) stays nonzero. Thus

    tan(θ(y)-θ0)=L_I(x0,y)/L_R(x0,y)
         =2π L_I(x0,x0)distΓ(x0,y)³+o(distΓ(x0,y)³).   (11)

The coefficient is strictly positive by (4). Along a signed unit-speed surface geodesic y(t) through x0, smoothness gives

    θ(y(t))-θ0=C|t|³+o(|t|³), C>0.

This is impossible for a C³ real function. Its linear and quadratic Taylor coefficients vanish by the displayed O(|t|³) bound; its cubic Taylor term is Bt³. Positive and negative t would then require B=C and -B=C simultaneously. This contradiction excludes saturation.

If a(x0)<0, (9) already contradicts Q≥0. Thus a(x0)>0 under nonnegative complete Hessian. Since the assumed neighborhood can be arbitrarily small, failure a(x0)≤0 yields a negative finite smooth direction in every such neighborhood. The other wall direction is exactly zero; equation (1) still retains the complete objective norm and all own interactions. C² Taylor expansion at true full stationarity gives E(t)=E(0)+t²H/2+o(t²)<E(0) for every sufficiently small nonzero t of both signs. Pick one finite δ/control before selecting t. No point source or singular shape is physical.

This proves STATEMENT.md at author level.

## 6. Paired concentration and the actual unclosed return

For phase critical points x∈Γ1 and y∈Γ2 where q1,q2≠0, set vj=e^(iθj)Kj(·,xj) and gj=||vj||²>0. Independent point concentrations, using both true own operators and the SAME residual-generated βj, give the necessary matrix

    [ a1(x)g1       -Re<v1,v2> ]
    [ -Re<v1,v2>     a2(y)g2  ]                         (12)

under full semistability. Hence a1a2≥[Re<v1,v2>]²/(g1g2), with the ordinary zero-diagonal convention. Section 5 excludes zero a at these critical points, but it supplies no upper bound forcing a1a2 below this correlation. Cauchy-Schwarz only bounds the normalized correlation by one. The actual residual pairing gives |βj qj|≤||R||||Kj||, which also does not reverse (12). No free K, β, 2-by-2 PSD matrix, or local Cauchy model is a physical realization.

The lead supplied a useful exact time-reversal check. Let α=i b*. For the actual testing response generated by the own fj, matching incoming coefficients and zero walls gives Zj[fj]=α(conjugate(Uj^d)-Uj^(-d)). Indeed both sides have incoming coefficient αconjugate(fj); their difference is outgoing with zero complete wall, hence zero. The plane terms cancel before classifying radiation. Thus

    V1=conjugate(U1)-Z1/α,
    V2=conjugate(U2)+Z2/α

have zero own walls and normal traces a1 conjugate(q1), a2 conjugate(q2). On the unbounded common exterior V1-conjugate(U2) and V2-conjugate(U1) are outgoing. The exact common incoming coefficient is retained. These are standard actual cross-incoming fields, not new measurement data or freely selected adjoints. Neither their existence nor positivity of some aj creates a real positive-volume equation. The full common-residual backward identity remains, but it pairs pζ, not qζ; no real wall control changes one into the other.

An attempted further argument was: determinant equality in (12) would make a combined limiting point packet null, forcing a singular same-wall row to equal a smooth cross-wall row. Finite nonflat Taylor jets would then create a parity obstruction. This was not developed as another theorem: C-infinity flat jets and lack of a forced equality/violation remain, and the lead directed selection of the independent large-translation physical route. No analytic-obstacle narrowing or generic-jet replacement is promoted here.

Exactly one first open arrow for this lane remains: show that the actual nonzero same-residual system forces a violation of the complete paired quadratic inequality after the weak critical-point test has been made strict, or realize a genuine stationary nonnegative-Hessian pair. The present argument does neither. Even closing S would not itself prove the original uniqueness alternative, because distinct R=0 pairs would satisfy S's zero-residual analogue.

## 7. Hostile checks, old/new accounting and reproducibility

1. Actual diagonal pair D1=D2 has R=0, Zj=0, aj=1, and H(h,l)=||T(h-l)||². Common directions h=l are null although the new critical-phase coefficient is strictly positive. Therefore strict aj does not imply strict positivity of the full paired Hessian. This is an exact physical calibration, not a nonzero stationary counterexample.
2. The saturation proof retains the positive norm through G and retains radiation through L_I. Dropping either invalidates (6) and destroys the identified threshold b*.
3. q zeros are untouched. Smooth stationary algebra alone does not justify extending β through them. No chosen local trace pair is called an actual stationary obstacle.
4. C067 supplied the double commutator, local symbol and constant-phase obstruction; C068 supplied CP1 and the weak concentration inequality. Those are reconstructed above only as dependencies. The increment is the equality-case null-row/cubic-parity obstruction. It still does not exploit enough two-wall residual coupling to close the requested S test.
5. C090 supplies physical shape differentiability and current-chart formulas. C091 supplies the correct whole-wall Herglotz scope and shows why pζ versus qζ and positive-weight shortcuts fail. Their prior verdicts are not mathematical premises.
6. No exact nonzero stationary base was supplied or constructed. The lemma is a conditional exclusion of a specified saturation. It should not be renamed a new geometric family exclusion or general physical compatibility theorem.
7. Reproduce by checking the exact algebra in SYMBOLIC_CHECK.py, the Green normalization (3), the local kernel construction (5), the concentration scaling (9), and the signed-geodesic parity contradiction (11). Symbolic checks certify algebra only; the analytic estimates above carry the proof.

No verifier request was made by A2. NOT_FORMALIZED. Original UNRESOLVED.
