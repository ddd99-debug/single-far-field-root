# Improved actual resonant residual after the finite physical correction

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY. This is a new bounded follow-through, separate from the frozen D and E proofs. It concerns the full physical residual at the actual corrected obstacles and fixed reference resonant functionals. It does not claim an exact pair or a new-geometry full inverse.

## 1. Exact geometry, incidence, and selected statement

Fix k>0 and d∈S². As in the frozen proofs, put

    L=2π, σ=(−15+sqrt(40L²−375))/4,
    A=(−L+sqrt(L²+4σ))/2, B=A+L,
    a=A/k, b=B/k, M=√(4π).

The exact reference total field and incident family are

    U0(r)=M exp(−iA)sin(kr−A)/(kr),
    Iε=I0+εJ, I0=M j0(kr), J=p_d−I0.

The complete balls B_a,B_b have the same actual scattered field at ε=0, and their actual outward material-normal derivatives are q_j=M exp(−iA)/r_j, r_a=a,r_b=b. The shell degrees0 and3 are resonant; every such angular mode is retained. The argument below needs those exact resonances but does not assume that they exhaust the shell eigenspace. Their exact resonance, with A<5/6 and B²<56, is proved in `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, section2.

For N≥6, let the real finite normal graph directions be exactly those of `ACTUAL_ONE_STEP_CONTRACTION_PROOF_V3.md`:

    α_l=(2l+1)i^l−M·1_(l=0), C_l=exp(iA)α_l,
    w_l(z)=Re(C_l)j_l(z)+Im(C_l)y_l(z),
    h_j^N(θ)=−r_j/M Σ_(l=0)^N w_l(kr_j)P_l(θ·d).       (1.1)

Let X=C^(m,α)(S²;R), m≥5 and 0<α<1. For η=|ε| choose N=N(η) largest with D_N=(2N−1)!!≤η^(−1/4), and use the ACTUAL real graphs f_j=εh_j^N. Write δ=||f_a||_X+||f_b||_X. These are positive separated complete smooth obstacles with connected exteriors for all sufficiently small η, and

    δ≤C K^N(1+N)^p ηD_N=η^(3/4−o(1)).                 (1.2)

Here and below exponential and polynomial constants depend only on the fixed geometry and chart. This is the already proved true graph-norm upper estimate; no modal L² norm is substituted for X.

In this addendum use the sign convention Δ=F_b−F_a for the complete actual far-field difference, as in R3's Schur calculation. The earlier D and E proofs use the opposite difference; norm conclusions are unchanged. Define the fixed continuous real resonant functionals C_0,C_3 in section2 below, with C_3 taking values in R⁷.

The precise claim is that there are constants C,η0>0, independent of the moving cutoff, such that for 0<η<η0,

    ||C_3 Δ(f(ε),ε)||_(R⁷)≤Cη²,                       (1.3)
    |C_0 Δ(f(ε),ε)|≤C(δ³+ηδ²)=η^(9/4−o(1)).         (1.4)

Thus the proposed O(η^(2−o(1))) degree-three estimate holds in the stronger uniform form O(η²). The radial QUADRATIC coefficient is exactly zero; (1.4) does not assert that the actual radial residual is zero. Both statements concern the full actual outgoing solutions on the deformed geometry. The functionals are fixed at the reference seed; they are not claimed to be cokernel coordinates for the new nonspherical geometry.

## 2. Exact fixed reference cokernel functionals

Let H_n=j_n+iy_n. For n=0 or3 choose a nonzero real radial Dirichlet eigenfunction φ_n on (a,b); choose one real orthonormal degree-n angular basis {Y_nm}. At the endpoints, H_n(B)/H_n(A)=R_n is real and nonzero. The radial Wronskian gives

    φ_n'(b)/φ_n'(a)=a²/(b²R_n).                       (2.1)

Neither endpoint derivative vanishes by uniqueness of the second-order radial initial-value problem. To verify the factor, write φ_n as the imaginary part of T H_n(kr), where T H_n(A) is real; resonance makes T H_n(B)=R_nT H_n(A) real. At an endpoint, Im[(T H_n)'(r)]=T H_n(kr)/(k r²|H_n(kr)|²). Taking the ratio gives (2.1). This follows directly from j_ny_n'−j_n'y_n=1/z².

For an arbitrary full far-field difference, its degree-(n,m) coefficient determines an outgoing Hankel coefficient difference t_nm via

    F_nm=(4π/k)(−i)^(n+1)t_nm.

Define the continuous real functional

    C_nm(F)=a²φ_n'(a) Im[exp(iA)H_n(A)t_nm].           (2.2)

These are fixed finite-dimensional functionals of the actual far field. They annihilate every real first shape derivative at I0 in the corresponding resonant mode. We use C_0 for its single degree-zero coordinate and C_3 for the seven degree-three coordinates. Changing a nonzero φ_n normalization changes only fixed constants.

If two outgoing fields have reference-wall data b_a,b_b, their outgoing coefficient difference in this mode is t_b−t_a=(b_b)_nm/H_n(B)−(b_a)_nm/H_n(A). Equations(2.1)–(2.2) give the complete-wall formula

    C_nm= b²φ_n'(b) Im[exp(iA)(b_b)_nm]
               −a²φ_n'(a) Im[exp(iA)(b_a)_nm].       (2.3)

Both wall terms and their actual phases are retained. R3 supplied the same normalization in `../R3/RESONANT_SCHUR_ADDENDUM.md`, equations(4)–(6); R1 read the complete addendum and independently checked the derivation above. R3's exact rank certificate and exhaustion of the remaining shell modes are not premises of the present estimate.

## 3. Uniform physical cubic remainder in the fixed graph chart

The fixed-domain construction of `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, section3, proves analyticity of the actual pullback TOTAL field in the X graph variables, on a fixed neighborhood of the two reference balls. In detail, extend f to a bounded-linear collar vector field E_jf, zero near one fixed enclosing sphere r=R, and put Φ_f=Id+E_jf. On the fixed truncated exterior the variational coefficients are

    J_f=det DΦ_f, C_f=J_f(DΦ_f)^−1(DΦ_f)^−T,

and the exact outgoing DtN map on r=R is unchanged. The operator is an analytic bounded perturbation of the invertible reference exterior Dirichlet operator. Its inverse has a convergent operator Neumann series in a fixed X ball. Exterior invertibility follows from the coercive Yukawa comparison, compact perturbation, outgoing uniqueness and Fredholm index zero, with no shell nonresonance assumption. All these steps and their assumptions are given in the cited complete proof.

The right-hand side is affine in ε because the actual incidence is I0+εJ. Consequently the pullback and its physical outer trace have the exact form G_0(f)+εG_J(f), where both maps are analytic. The same is true of the full normalized far field, by the bounded linear outgoing trace-to-far-field map. On a smaller fixed ball the third f derivative of G_0 and the second f derivative of G_J are bounded uniformly. Taylor's integral formula therefore gives, for the actual difference,

    Δ(f,ε)=D_fΔ(0,0)f+ε∂εΔ(0,0)
       +(1/2)D_f²Δ(0,0)[f,f]+εD_f∂εΔ(0,0)f+R_3,
    ||R_3||_(L²(S²))≤C(δ³+ηδ²).                        (3.1)

The zero-order difference is zero at the seed. There is no ε²-only term because incidence dependence is exactly linear. Uniformity is in the true fixed Banach chart, before choosing N; differentiability is not being asserted merely along a formal Newton path.

For each fixed finite N set h=h^N and let V=E_jh_j. Let U_t be the actual TOTAL field at graph th_j and incidence I0+tJ. Its first physical derivative is v_j^H, and its second physical derivative is w_j. The pullback u_t=U_t∘(Id+tV) has zero inner trace for every t. Its material and physical derivatives satisfy

    dot u=v_j^H+V·∇U0,
    ddot u=w_j+2V·∇v_j^H+V^T(D²U0)V.                    (3.2)

For fixed finite smooth h these identities follow by differentiating the composition on compact exterior subsets. They hold up to the reference wall in trace spaces: differentiated elliptic equations on the fixed smooth chart give local higher regularity for these fixed smooth directions, and all reference fields and first derivatives here also have the explicit smooth spherical expansions in section4. Equivalently one differentiates the exact zero trace on r_j+th_j twice. Since V=h_jν on a reference sphere and γ_inner dot u=γ_inner ddot u=0, the second physical derivative has exactly

    w_j|_(rj)=B_j=−2h_j∂r v_j^H−h_j²U0''(r_j).       (3.3)

No normal-variation term is missing: these are fixed radial graph coordinates, with boundary position r_j+th_j and zero second boundary acceleration. The collar field vanishes identically near r=R. Thus w_j=ddot u there; differentiating the transparent condition twice gives an outgoing field, since the incidence has zero second derivative. Compact-exterior differentiation of the physical equation gives (Δ+k²)w_j=0, and outgoing exterior uniqueness identifies w_j with the solution having the actual boundary data(3.3). This is the second-order material/Eulerian bridge, not an identification of a zero-trace material derivative with physical boundary data.

The finite-N boundary formula is used only as an exact identity. Its individual norms may grow with N. The uniform remainder(3.1), obtained separately from analytic operator bounds in X, controls all higher physical interactions even when N grows with η.

Writing W_N for the far field of w_b−w_a, substitution f=εh into(3.1) yields

    Δ(εh,ε)=εT_N+(ε²/2)W_N+R_3,                       (3.4)

where T_N is the actual first combined difference. By construction T_N has harmonic support entirely above N. In particular C_0T_N=C_3T_N=0 for N≥6.

## 4. Actual first derivative and the unmatched normal tail

The complete first combined physical derivative is the sum of the shape derivative under I0 and the actual TOTAL response to J. In every retained degree l≤N, the exact common outgoing coefficient is −i exp(−iA)Im C_l, so

    exp(iA)v^H_(j,l)(r)=w_l(kr)
          =Re(C_l)j_l(kr)+Im(C_l)y_l(kr),              (4.1)

a REAL radial function, for both obstacles. Its radial derivative is real as well. This phase statement holds for the entire retained total field, not only its values on the two walls; it uses the specific zero-resonant-parameter choice(1.1).

Above the cutoff h has zero angular coefficients, and the actual first response is the unchanged plane response, with Legendre coefficient α_l'=(2l'+1)i^l'. For z_j=kr_j,

    v^H_(j,l')(r)=α_l'[j_l'(kr)
                   −j_l'(z_j)H_l'(kr)/H_l'(z_j)],
          l'>N.                                     (4.2)

Here l' is an ANGULAR INDEX; H_l' in(4.2) means the Hankel function of that index, not differentiation. To avoid any ambiguity, its physical normal derivative at the reference wall is

    (∂r v_j^H)_(l')
        =−i k α_l' / [z_j² H_(l')(z_j)].              (4.3)

Indeed kα[j'−jH'/H]=ikα(j'y−jy')/H=−ikα/(z_j²H), using the exact Wronskian. A derivative of the Hankel function in the denominator would be incorrect.

The outgoing Hankel bounds proved from the exact recurrence and positive modulus polynomial in D are

    |H_l(z)|≤K_zD_l/z^(l+1),
    |H_l(z)|≥D_l/z^(l+1),
    K_z=sqrt(1+z²)exp(z²/2).                            (4.4)

Consequently, writing h_j^N=Σ_(l≤N) h_jlP_l, for l≥1,

    |h_jl|≤[K_(zj)/(kM)](2l+1)D_l/z_j^l,
    |(∂r v_j^H)_(l')|≤k(2l'+1)z_j^(l'−1)/D_l',
                    l'>N.                           (4.5)

The unmatched normal series converges absolutely with every fixed angular derivative, by the factorial denominator. Thus it may be multiplied by the finite smooth h and projected term by term; no limiting outgoing tail is being silently dropped.

At a zero wall U0''=−2q_j/r_j by the radial equation. Therefore exp(iA)U0''(r_j) is real. Equations(3.3),(4.1) imply the exact identity

    Im[exp(iA)B_j]
      =−2 h_j^N Im[exp(iA) Σ_(l'>N)
                         (∂r v_j^H)_(l')P_l'].        (4.6)

All retained-retained terms and the complete h²U0'' term vanish from this imaginary part, independently of how large their real parts are. The unmatched actual plane normal tail remains in(4.6).

## 5. Exact selection and a uniform quadratic projection bound

All quantities in(4.6) are zonal about the original axis d. Choose the real degree-three basis with its first vector Y_30=sqrt(7/(4π))P3(θ·d). The other six projections vanish by azimuthal integration; the R⁷ norm is basis independent. We nonetheless use a bound valid for projection onto any fixed normalized degree-three harmonic Y.

For a zonal product, the degree-three integral vanishes whenever l'>l+3: the azimuthal average of Y is a multiple of P3, and P_lP3 is a polynomial of degree≤l+3 orthogonal to P_l'. Since l≤N<l', the only possible pairs satisfy

    N−2≤l≤N, N<l'≤N+3, 1≤l'−l≤3.                  (5.1)

There are at most six such pairs. Parity removes the two with even l'−l, leaving the four pairs (N,N+1), (N−2,N+1), (N−1,N+2), (N,N+3). The estimate does not require this last improvement in count.

The Legendre norms give the exact Cauchy bound

    |∫_(S²)P_lP_l'Y|
       ≤4π||Y||∞/sqrt((2l+1)(2l'+1)).                  (5.2)

Combining(4.5),(5.2), the absolute contribution of each pair in(5.1) to the projection of h_j∂r v_j^H is at most

    C_j sqrt((2l+1)(2l'+1)) z_j^(l'−l−1) D_l/D_l'.  (5.3)

For 1≤l'−l≤3, the z_j power is one of 1,z_j,z_j², a fixed bounded set. Also

    D_l'/D_l=∏_(q=l+1)^(l')(2q−1)≥2l+1,
    sqrt((2l+1)(2l'+1))D_l/D_l'
            ≤sqrt((2l'+1)/(2l+1))≤2                 (5.4)

for l≥N−2≥4. Thus every pair is bounded by a fixed constant independent of N. Summing at most six pairs and using(4.6),

    ||projection_degree3 Im[exp(iA)B_j]||_(R⁷)≤C.     (5.5)

The factors in(2.3) are fixed physical constants. Consequently

    ||C_3W_N||_(R⁷)≤C, uniformly for N≥6.             (5.6)

This is a bound on the actual SECOND combined far-field derivative, with its large real retained parts canceled exactly by the resonant real functional. Replacing it by a bound on the full complex wall trace would lose the conclusion.

For degree zero the same projection of (4.6) is exactly zero. Its angular integral contains ∫P_lP_l', which vanishes for every l≤N<l'. Hence separately on both complete walls,

    projection_degree0 Im[exp(iA)B_j]=0,
    C_0W_N=0.                                       (5.7)

This is exact angular orthogonality, not an estimate or a numerical cancellation.

## 6. Actual residual estimate at the moving cutoff

Apply the fixed continuous functionals C_0,C_3 to the TRUE physical Taylor formula(3.4). Their first-order terms vanish because T_N is supported above N. Equations(3.1),(5.6),(5.7) give

    ||C_3Δ(f(ε),ε)||≤Cη²+C(δ³+ηδ²),
    |C_0Δ(f(ε),ε)|≤C(δ³+ηδ²).                         (6.1)

From(1.2), δ³+ηδ²=η^(9/4−o(1))+η^(5/2−o(1)). This is o(η²). For an explicit margin, E's estimate δ≤Cτ η^(3/4−τ) holds for every τ>0; choose τ=1/24. Then δ³≤Cη^(17/8) and ηδ²≤Cη^(29/12), both exponents greater than2. Equation(6.1) proves(1.3), and the unrestricted o(1) form gives(1.4). The constants in the O(η²) statement are fixed after this one choice of τ.

The complete actual far residual is still only known here to satisfy the earlier E estimate O(η^(3/2−o(1))). The improvement concerns the specified seven resonant real components, plus the higher-order radial bound, at the same actual deformed obstacles. The remaining angular components have not been set to zero or assigned an arbitrary error.

## 7. Exact hostile tests and limitations

Real phase on a wall alone does NOT imply the derivative phase cancellation used in(4.1). For a resonant degree n, take the actual outgoing kernel field

    W(r)=conjugate(H_n(A))H_n(kr).

Its wall values are real at both a and b, because H_n(B)/H_n(A) is real. Nevertheless

    Im W'(a)=k[j_n(A)y_n'(A)−y_n(A)j_n'(A)]=k/A²≠0.

Thus a proof based merely on real endpoint values would be false. The present argument uses the stronger explicit global reality of the retained TOTAL combined derivative for the specific zero-kernel choice(1.1). Arbitrary changes to retained resonant parameters are outside the statement.

Likewise, omitting the unmatched modes above N would incorrectly force the degree-three quadratic coefficient to vanish. The four actual crossing-cutoff pairs above can have nonzero Gaunt coefficients; the exact test script verifies these are present for several finite N. The full tail is retained, but its projection is bounded. No exact zero degree-three coefficient is claimed.

The radial quadratic zero is optical-compatible. It is not an obstruction to a correctly projected nonlinear scheme and does not establish that an eighth independent residual equation must be solved. R3's separate `RADIAL_OPTICAL_COMPATIBILITY.md` proves that the radial optical normal is locally redundant if every other complete residual equation holds. Our estimate neither assumes those other equations nor asserts full equality.

The exact first unproved arrow remains to use the finite resonant improvement together with controlled corrections of all other actual modes, with estimates valid at the new nonspherical geometry and an admissible limit. No full inverse, convergence, pure-plane endpoint ε=1, original uniqueness theorem or original counterpair follows from(1.3).

## 8. Dependencies, reproducibility, and status

The carrying local dependencies are the complete D_V2 fixed-chart analytic proof and the complete E_V3 actual finite correction, both frozen before this addendum. Their first-order shape source is Kirsch1993DomainDerivative, Theorem2.1 and following Remarks(a),(b), DOI10.1088/0266-5611/9/1/005: for a bounded connected C² sound-soft obstacle in dimension2 or3, a real C² boundary deformation at fixed k has far-field derivative equal to the outgoing solution with boundary value minus normal displacement times the actual total normal derivative, with compact-exterior field convergence. That entire primary proof was previously read and its hypotheses checked for the balls. Its statement alone is not used as a second- or third-derivative theorem: the necessary higher differentiability, physical identities and uniform remainder are proved in section3 above using the existing fixed-domain operator construction.

The fresh native theorem search was executed and its genuine unrelated returns are preserved under `TOOLS/resonant_residual_search_raw.json`; none is imported. R3's cokernel normalization was read in full and independently reconstructed. The degree-three Gaunt selection, coefficient norm bound, Wronskian, factorial cancellation and exponents are explicit, exact arguments. `resonant_residual_exact_checks.py` and its log check finite rational polynomial identities and exponent arithmetic; they are supporting algebra only, not a numerical scattering certificate.

No numerical PDE campaign, installation, descendant, verifier, Git, Goal or service call was used. All old proof bytes remain unchanged. The original complete problem remains UNRESOLVED.

Terminal verdict: CHECKPOINT.
