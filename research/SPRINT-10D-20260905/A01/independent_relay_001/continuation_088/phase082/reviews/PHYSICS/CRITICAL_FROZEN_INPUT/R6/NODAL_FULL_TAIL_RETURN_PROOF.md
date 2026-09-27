# Quantitative full-incidence return from finite real-phase nodal pairs

RH_MODE=RETHLAS_ONLY. History-aware C088 R6 author proof, prepared at root's bounded follow-up request. Terminal lane verdict CHECKPOINT; no independent verification is claimed. The original coefficient-one pure-plane problem remains unresolved.

## 0. Scope, normalization, and contribution boundary

The construction of a finite real-phase Helmholtz field from a truncated plane expansion is reused from `results/c018_original/C018_NATIVE_LEAD_001/JOINT_WALL_DERIVATIONS.md`, §5 (September12), read in full. That section proves exact finite-mode real fields, their finite outgoing corrections and first wall velocities, and the factorial divergence of the infinite outgoing series. The nodal implicit-function consequence below is a routine extension of that existing construction and is not claimed as a new mechanism. The complete old `NONLINEAR_REPAIRS.md` was also read; its spectral neighborhood and quadratic-insertion exclusions do not supply the quantitative bound proved here.

The historical BATCH-02 reuse map was read, together with the complete modulus-cutoff and unbounded-phase arctan proofs in its staged `references/N_circulation_v1/proof.md`. Its phrase 'phase truncation' denotes an amplitude-cutoff test, not angular Legendre truncation. It supplies no premise here. No claim of global literature novelty is made.

The proposed incremental result is the full-response estimate on the **same** actual nodal obstacles after the complete incident tail is restored. It uses an exact outer-sphere forcing norm and both actual exterior response operators. Equality is asserted only for the auxiliary truncated incidence. No nonzero or zero conclusion about the restored full residual is inferred from this upper bound.

Fix k>0, d∈S², A>0, an integer n≥1, a=A/k and b=(A+nπ)/k. Fix a real normalization B>0. Set B=√(4π) to match the current normalized radial seed; B=1 is the unnormalized j0 seed. In all cases the plane remains p(x)=exp(ik x·d), with coefficient one. Fix an integer m≥5 and 0<β<1. Norms of graph heights below are C^{m,β}(S²) norms in physical radial displacement units. All constants may depend on these fixed data and fixed collars, never on the angular cutoff N or activation η.

Put j_l and y_l for the real spherical Bessel and Neumann functions, h_l=j_l+i y_l, P_l for Legendre polynomials, D_l=(2l−1)!! for l≥1 and D_0=1. Far fields are normalized by s(rω)=e^{ikr}F(ω)/r+O(r^{-2}); multiplication by 4π converts to the alternative normalization without changing any conclusion.

## 1. Elementary fixed-radius estimates

On every compact radial interval 0<r_-≤r≤r_+<∞, and for every fixed derivative order q, there are C,K>1 such that

    ||j_l(kr)P_l(d·ω)||_{C^{q,β}} ≤ C K^l/D_l,
    ||y_l(kr)P_l(d·ω)||_{C^{q,β}} ≤ C K^l D_l.                 (1)

For each fixed z>0 and all sufficiently large l,

    |j_l(z)| ≤ C z^l/[(2l+1)D_l],
    |h_l(z)| ≥ |y_l(z)| ≥ D_l/(2 z^{l+1}).                  (2)

Here C^{q,β} in (1) is on the compact annular collar. To justify the estimates, use the convergent series for j_l with leading term z^l/(2l+1)!!; the absolute relative series is bounded by exp(z²/[2(2l+3)]). For y_l, its convergent half-integer series is

    y_l(z) = -D_l z^{-l-1} Σ_{r=0}^∞
       (-1)^r (z²/4)^r Γ(1/2-l)/[r! Γ(r+1/2-l)].            (3)

The terms through r=l in the sum are positive. The first negative term, r=l+1, has modulus (z²/2)^{l+1}/[(l+1)!D_l], which tends uniformly to zero on compact z intervals. The subsequent terms alternate and have ratio at most z²/[6(l+2)] starting at that negative term; for large l this is below one. Thus the sum is at least 1/2, proving the lower bound in (2). The positive part is uniformly bounded: its term ratio is z²/[2(r+1)(2l-2r-1)] for 0≤r<l, at most z²/(2l); hence it is eventually a bounded geometric sum. The remaining alternating tail is bounded by its first term. This proves the matching fixed-interval upper bound for y_l. Derivative recurrences express finitely many radial derivatives in neighboring orders with polynomial-in-l factors; angular derivatives of P_l on the sphere grow at most polynomially in l for every fixed order (e.g. restriction of the degree-l zonal harmonic and repeated differentiation). One extra derivative bounds the Hölder seminorm. All such fixed polynomial factors are absorbed in K^l, giving (1).

The same estimates show that tails of the form Σ_{l>N}(l+1)^q K_0^l/D_l^s, for fixed q,K_0 and s=1 or2, are bounded by C K^N/D_N^s for N large. Indeed the successive factorial denominator ratio is (2l+1)^s, so after a fixed threshold the positive majorant ratios are below1/2. Finitely many smaller N are absorbed in C.

## 2. Exact auxiliary nodal pair and quantitative graph control

Define

    I0(x)=B j0(k|x|),
    U0(r)=B e^{-iA}[cos A j0(kr)+sin A y0(kr)]
         =B e^{-iA} sin(kr-A)/(kr),
    p_N(r,ω)=Σ_{l=0}^N (2l+1)i^l j_l(kr)P_l(d·ω),
    C_l=e^{iA}[(2l+1)i^l-B δ_{l0}],
    V_N(r,ω)=e^{-iA}Σ_{l=0}^N
                [Re C_l j_l(kr)+Im C_l y_l(kr)]P_l(d·ω).

The l=0 term is essential when B≠1. A direct expansion gives

    U0-I0 = -i B e^{-iA} sin A h0,
    V_N-(p_N-I0) = -i e^{-iA}Σ_{l=0}^N Im C_l h_l P_l.     (4)

Thus U_{η,N}=U0+ηV_N solves Helmholtz for r>0, and is the entire incidence

    I_{η,N}=I0+η(p_N-I0)

plus a finite Sommerfeld-outgoing sum, singular only at the origin. For real η, e^{iA}U_{η,N} is real. Its unperturbed radial derivative at a and b equals B/a and (-1)^n B/b, respectively, and is nonzero.

Choose disjoint fixed collars of a and b, lying in r>0. Estimates (1), summed through N, give

    M_N:=||V_N||_{C^{m+1,β}(both collars)} ≤ C K^N D_N.    (5)

There are constants c,C independent of N such that, if η M_N<c, each whole zero surface near r=a or r=b is a unique real C^{m,β} radial graph r=r_j+h_{j,η,N}(ω), and

    ||h_j||_{C^{m,β}} ≤ C η M_N ≤ C η K^N D_N.             (6)

For completeness the uniform implicit argument applies to the real equation e^{iA}U0(r_j+h)+ηe^{iA}V_N(r_j+h,ω)=0 in C^{m,β}. At η=h=0 its h derivative is multiplication by the nonzero constant e^{iA}U0'(r_j). On a fixed small C^{m,β} ball, the derivative differs from this multiplication by at most C(||h||+ηM_N); the norm includes all required collar derivatives. A contraction after division by that constant yields a solution in a ball of radius CηM_N, uniformly in N. Classical finite-dimensional smooth implicit functions in (r,ω) show the graph is actually C∞, since V_N is a finite analytic sum. No uniform C∞ bound is asserted from just the one chosen m norm.

Writing h_j^N=-V_N(r_j,·)/U0'(r_j), the same Taylor equation gives the useful remainder

    ||h_j-ηh_j^N||_{C^{m,β}} ≤ C η² M_N².                 (7)

For small enough graphs the star-shaped solids D_{a,η,N},D_{b,η,N} have smooth boundaries, contain the origin, and are strictly nested; each exterior is connected. The field U_{η,N} is defined throughout each actual exterior and zero on its entire boundary. By uniqueness of sound-soft outgoing scattering, it is the actual total field for I_{η,N} on each obstacle. Their **complete** scattered far fields therefore agree exactly for I_{η,N}. This is an actual auxiliary pair, not finite-mode boundary matching.

## 3. Uniform physical response estimate in the legitimate forcing norm

Choose a fixed R>b with all above graphs inside B_R. Let Λ_R be the exact outgoing DtN operator on S_R. On a spherical harmonic of degree l it has eigenvalue λ_l=k h_l'(kR)/h_l(kR). The Wronskian j_l h_l'-j_l' h_l=i/z² gives the exact identity

    (∂r-Λ_R)[j_l(kr)P_l]_{r=R}
        = -i/[k R² h_l(kR)] P_l.                         (8)

In particular no incoming-density norm appears. The entire plane tail t_N=p-p_N has outer forcing g_N=(∂r-Λ_R)t_N satisfying

    ||g_N||_{H^{-1/2}(S_R)} ≤ C K^N/D_N.                  (9)

Indeed (8) gives every actual coefficient, ||P_l||²_{L²(S²)}=4π/(2l+1), and (2) together with the tail summation after (3) bounds the complete infinite Sobolev sum. The extra factors (2l+1) from the plane coefficients, the surface scale R, and the Sobolev weights are only fixed powers of l and are absorbed in the same majorant. The norm is small even though the plane's incoming angular measure is an atom.

Here is a direct uniform exterior-inverse argument. For either reference radius r_j let X_j={u∈H¹(B_R\overline{B_{r_j}}):u|S_{r_j}=0}. The total-field variational operator has form

    a_0(u,v)=∫(∇u·∇v̄-k²uv̄)-〈Λ_Ru,v〉_{S_R},
    a_0(u,v)=〈g,v〉_{S_R}.                                (10)

It is an isomorphism X_j→X_j*. To recall the complete mechanism, Λ_R is bounded H^{1/2}→H^{-1/2}, since λ_l=O(l+1). Moreover Re λ_l<0. This last fact follows by logarithmically differentiating the elementary finite identity

    |h_l(z)|²=z^{-2}Σ_{r=0}^l
       [(l+r)!/(l-r)!] [(2r)!/(r!)²] (2z)^{-2r}, z>0;

the identity follows by multiplying the finite spherical-Hankel polynomial and its conjugate (equivalently by the three-term recurrence). Thus (10), after adding (k²+1) times the L² pairing, is coercive. Compactness of H¹→L² proves Fredholm index zero. If a_0u=0, its imaginary part and Im λ_l=1/[kR²|h_l(kR)|²]>0 force every outer trace coefficient of u to vanish. The weak equation then gives zero outer normal trace also. Extending by zero through the outer sphere gives a homogeneous Helmholtz field across it, so constant-coefficient unique continuation gives u=0. Fredholm index zero gives invertibility. In particular no interior Dirichlet or Neumann spectral exclusion is used.

Pull a small radial graph back by a fixed collar diffeomorphism equal to the identity near S_R. On X_j the coefficient-matrix and Jacobian estimates give

    ||A_h-A_0||_{X_j→X_j*} ≤ C||h||_{C¹}.                 (11)

The boundary term and forcing on S_R are unchanged. A Neumann series around A_0 therefore yields uniformly bounded inverses and

    ||A_h^{-1}-A_0^{-1}|| ≤ C||h||_{C¹}.                  (12)

The trace at S_R of the difference of total solutions has a unique outgoing extension. Its full far field is a bounded linear map H^{1/2}(S_R)→L²(S²); this also follows immediately by dividing each spherical coefficient by h_l(kR) and using the outgoing asymptotic and (2). The two incidences cancel in this difference. Consequently, for any entire incident t with g=(∂r-Λ_R)t on S_R,

    ||F_{D_{r_j,h}}[t]-F_{B_{r_j}}[t]||_{L²(S²)}
        ≤ C||h||_{C¹} ||g||_{H^{-1/2}(S_R)}.              (13)

The constant is uniform on one small graph neighborhood and independent of the incident t and N. Equations (10)–(13) retain the full operator and both actual obstacle responses; no density is freely chosen.

## 4. Restoring the complete incidence on the same two graphs

Let I_η=I0+η(p-I0), and let F_D[I] denote the actual scattered far field for incidence I. By linearity and the exact equality from §2,

    Δ_{η,N}:=F_{D_{a,η,N}}[I_η]-F_{D_{b,η,N}}[I_η]
        =η(F_{D_{a,η,N}}[t_N]-F_{D_{b,η,N}}[t_N]).        (14)

This is an exact identity with the full restored incidence, not a claim that its tail can be discarded. On the reference ball B_r the tail response is exactly

    F_{B_r}[t_N]=(i/k)Σ_{l>N}(2l+1)
                              j_l(kr)/h_l(kr) P_l.

Estimates (2) give |j_l(z)/h_l(z)|≤C z^{2l+1}/[(2l+1)D_l²]. Orthogonality and the tail ratio estimate therefore give

    ||F_{B_a}[t_N]-F_{B_b}[t_N]||_{L²}≤C K^N/D_N².       (15)

Set δ_{η,N}=max_j||h_j||_{C^{m,β}}. Add and subtract the two actual reference-ball responses in (14), and apply (9),(13),(15):

    ||Δ_{η,N}||_{L²}
      ≤ Cη K_1^N/D_N² + Cη δ_{η,N} K_2^N/D_N
      ≤ Cη K^N/D_N² + Cη² K^N,                           (16)
    δ_{η,N}≤Cη K^N D_N.                                 (17)

The constants K in the final two inequalities may be enlarged to absorb products of earlier fixed constants. They are still independent of η,N. The second term of (16) is the full physical shape feedback of the restored infinite tail. It has not been set to zero.

## 5. Statement and proof of the resulting rate

For each sufficiently small η>0 choose N=N(η) minimally with D_N≥η^{-1/2}. Then

    η^{-1/2}≤D_N<(2N-1)η^{-1/2}.                         (18)

Also N=o(log(1/η)): minimality gives D_{N-1}<η^{-1/2}, whereas D_{N-1}≥(N-1)! and log((N-1)!)≥floor((N-1)/2) log((N-1)/2). As η→0, N→∞; division by log(1/η) gives the claim. Hence for every fixed K>1,

    (2N-1)K^N=η^{-o(1)}.

In particular ηM_N→0, so all nodal graphs and estimates above exist for this growing cutoff.

**Scoped quantitative return statement.** For the fixed k,d,A,n,B,m,β above and every τ>0, there exists η_τ>0 such that, for all 0<η<η_τ, the two distinct nested admissible smooth obstacles constructed in §2 satisfy

    max_j ||h_{j,η,N(η)}||_{C^{m,β}} ≤ η^{1/2-τ},
    ||F_{D_{a,η,N(η)}}[I_η]-F_{D_{b,η,N(η)}}[I_η]||_{L²(S²)}
                                                   ≤ η^{2-τ}. (19)

They have exact equal far fields for I_{η,N(η)}. For I_η only the full upper bound in (19) is asserted. Proof: insert (18) into (16),(17), obtaining δ≤Cη^{1/2}(2N-1)K^N and ||Δ||≤Cη²K^N. The subpower factors are eventually below the required η^{-τ} after absorbing C. This proves (19).

No lower bound for δ was proved or used. Equation (7) only gives a remainder of size Cη²K^{2N}D_N²; at cutoff (18) it is bounded by η^{1-o(1)}, which need not be o(η). Thus a previous exclusion requiring δ²=o(η) cannot be invoked at this cutoff. No nonzero full residual is concluded here, either.

## 6. First remaining physical arrow and reproducibility

This family tends to the auxiliary radial seed as η→0. The growing N does not remain in one finite-dimensional analytic shape chart, and N(η) need not even be continuous. No contradiction with the all-N exact-return obstruction or its finite-dimensional analytic corollary follows. At η=1 the incidence I_η is the original coefficient-one plane, but the smallness and rate proof above gives no information there.

Exactly one first open original arrow: control the coupled physical two-wall continuation all the way to η=1, or prove that no such original pair exists, with the full restored incident tail and both complete actual obstacles retained. The quantitative near-seed upper bound is not that arrow.

`tail_cutoff_check.py` checks (18) using exact integers at nine powers of ten; its actual output is `tail_cutoff_check_output.json`. It is an arithmetic reproducibility check only, not a scattering certificate. The complete mathematical estimates are above. Source-context support for all-positive-k shape regularity is separately audited in `SHAPE_ANALYTICITY_DEPENDENCY.md`; no external theorem beyond standard Sobolev trace/compactness, Lax–Milgram/Fredholm theory, and unique continuation is hidden in (10)–(13).
